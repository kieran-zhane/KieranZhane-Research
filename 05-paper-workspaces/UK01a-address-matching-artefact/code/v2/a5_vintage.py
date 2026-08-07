#!/usr/bin/env python3
"""A5 (C5): the headline estimate is uncontrolled for certificate vintage.

Registered computation. Refit M1, premises-clustered, in three variants:
(a) lodgement-year fixed effects, years enumerated from the data;
(b) restricted to premises whose latest certificate was lodged 2019 or later;
(c) transaction-type fixed effects, levels enumerated from the register field.
Report band A and band F odds ratios, clustered intervals and p in all three,
plus the joint test of band by lodgement-decade interactions.

Falsification: OVERTURNED if band F's clustered interval covers 1.0 in any of
(a), (b), (c). WEAKENED if band F's point estimate falls below 1.380 in any of
them, or if the band by decade joint test returns p < 0.01. SURVIVES if band F
stays above 1.380 with clustered p < 0.05 in all three.

Controls. FALSE: band replaced by a deterministic function of lodgement year
alone; must return OVERTURNED. TRUE: outcomes simulated from a band effect
independent of lodgement year, with lodgement year balanced across bands by
construction and the observed event rate; must return SURVIVES.
"""
from __future__ import annotations

import gc
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import PROC, RESULTS, dump, load_sample, primary, rng  # noqa: E402
from _v2design import build_design, fit, keep_varying  # noqa: E402


def attach_vintage(df: pd.DataFrame) -> pd.DataFrame:
    prem = pd.read_parquet(PROC / "epc_premises.parquet",
                           columns=["premises_key", "lodgement_date"])
    prem["lodgement_year"] = prem["lodgement_date"].dt.year
    d = df.merge(prem[["premises_key", "lodgement_year"]], on="premises_key",
                 how="left")
    d["lodgement_decade"] = (d["lodgement_year"] // 10 * 10)
    return d


def variant(d: pd.DataFrame, y: str, label: str, fe: str | None = None,
            extra_terms: list[str] | None = None, band_col: str = "band") -> dict:
    X, yv, dd = build_design(d, y, band_col=band_col)
    if fe is not None:
        lev = dd[fe].astype("object").fillna("MISSING").astype(str)
        D = pd.get_dummies(lev, prefix=fe, drop_first=True).astype(float)
        D.index = X.index
        X = pd.concat([X, D], axis=1)
        X = keep_varying(X)
    if extra_terms:
        for t in extra_terms:
            X[t[0]] = t[1]
        X = keep_varying(X)
    res = fit(X, yv)
    g = dd["premises_key"].astype("category").cat.codes.to_numpy()
    rc = fit(X, yv, groups=g, start=res.params)
    ci = rc.conf_int()
    o = {"label": label, "n": int(len(dd)), "events": int(yv.sum()),
         "n_fe_levels": int(sum(c.startswith(f"{fe}_") for c in X.columns)) if fe else 0}
    for b in ("A", "F"):
        nm = f"band_{b}"
        if nm in X.columns:
            o[b] = {"or": round(float(np.exp(rc.params[nm])), 5),
                    "p": float(f"{rc.pvalues[nm]:.4e}"),
                    "ci_low": round(float(np.exp(ci.loc[nm, 0])), 5),
                    "ci_high": round(float(np.exp(ci.loc[nm, 1])), 5)}
    print(f"  {label}: n={o['n']:,} ev={o['events']} "
          f"F={o.get('F', {}).get('or')} [{o.get('F', {}).get('ci_low')},"
          f"{o.get('F', {}).get('ci_high')}] p={o.get('F', {}).get('p')}", flush=True)
    del res, rc, X, yv, dd, ci
    gc.collect()
    return o


def decade_interaction(d: pd.DataFrame, y: str, band_col: str = "band") -> dict:
    X, yv, dd = build_design(d, y, band_col=band_col)
    dec = dd["lodgement_decade"].astype("object").fillna(-1).astype(int)
    levels = sorted(dec.unique())
    ref = levels[0]
    band_cols = [c for c in X.columns if c.startswith("band_")]
    added = []
    for lv in levels[1:]:
        ind = (dec == lv).to_numpy(float)
        X[f"dec_{lv}"] = ind
        for b in band_cols:
            nm = f"{b}_x_dec{lv}"
            X[nm] = X[b].to_numpy(float) * ind
            added.append(nm)
    X = keep_varying(X)
    added = [a for a in added if a in X.columns]
    res = fit(X, yv)
    g = dd["premises_key"].astype("category").cat.codes.to_numpy()
    rc = fit(X, yv, groups=g, start=res.params)
    cols = list(X.columns)
    R = np.zeros((len(added), len(cols)))
    for i, nm in enumerate(added):
        R[i, cols.index(nm)] = 1.0
    w = rc.wald_test(R, scalar=True)
    o = {"decades": [int(x) for x in levels], "reference": int(ref),
         "n_interactions": len(added),
         "chi2": round(float(w.statistic), 4),
         "p": float(f"{float(w.pvalue):.4e}")}
    del res, rc, X, yv, dd, R, w
    gc.collect()
    return o


def run_all(d: pd.DataFrame, y: str, tag: str, band_col: str = "band") -> dict:
    o = {"a_lodgement_year_FE": variant(d, y, f"{tag} (a) year FE",
                                        fe="lodgement_year", band_col=band_col),
         "b_2019_onward": variant(d[d["lodgement_year"] >= 2019], y,
                                  f"{tag} (b) 2019+", band_col=band_col),
         "c_transaction_type_FE": variant(d, y, f"{tag} (c) txn FE",
                                          fe="transaction_type", band_col=band_col),
         "band_x_decade": decade_interaction(d, y, band_col=band_col)}
    o["verdict"] = verdict(o)
    print(f"  {tag} -> {o['verdict']}  (decade joint p={o['band_x_decade']['p']})",
          flush=True)
    return o


def verdict(o: dict) -> str:
    arms = [o["a_lodgement_year_FE"], o["b_2019_onward"], o["c_transaction_type_FE"]]
    for a in arms:
        f = a.get("F")
        if f is None or (f["ci_low"] <= 1.0 <= f["ci_high"]):
            return "OVERTURNED"
    weak = any(a["F"]["or"] < 1.380 for a in arms) or o["band_x_decade"]["p"] < 0.01
    if weak:
        return "WEAKENED"
    return "SURVIVES" if all(a["F"]["p"] < 0.05 for a in arms) else "WEAKENED"


def main() -> None:
    df = attach_vintage(load_sample())
    prim = primary(df)
    print(f"lodgement years {int(prim['lodgement_year'].min())}-"
          f"{int(prim['lodgement_year'].max())}, "
          f"2019+ share {(prim['lodgement_year'] >= 2019).mean():.4f}", flush=True)
    out = {"attack": "A5", "claim": "C5",
           "lodgement_year_levels": sorted(int(x) for x in
                                           prim["lodgement_year"].dropna().unique()),
           "transaction_type_levels": sorted(
               str(x) for x in prim["transaction_type"].dropna().unique())}

    # ---------------------------------------------------------- CONTROL FALSE
    print("CONTROL FALSE: synthetic band = deterministic function of lodgement year",
          flush=True)
    p2 = prim.copy()
    marg = p2["band"].astype("object").value_counts(normalize=True).sort_index()
    yrs = p2["lodgement_year"].fillna(-1)
    order = np.argsort(yrs.to_numpy(), kind="stable")
    q = np.empty(len(p2))
    q[order] = np.arange(len(p2)) / len(p2)
    cuts, acc, lab = [], 0.0, []
    for b, s in marg.items():
        acc += s
        cuts.append(acc)
        lab.append(b)
    syn = np.array(lab, dtype=object)[np.searchsorted(cuts, q, side="left").clip(0, len(lab) - 1)]
    p2["band_syn"] = pd.Categorical(syn, categories=list(prim["band"].cat.categories),
                                    ordered=True)
    cf = run_all(p2, "open_insolvency", "control_false", band_col="band_syn")
    out["control_false"] = {"result": cf, "required": "OVERTURNED",
                            "passes": bool(cf["verdict"] == "OVERTURNED"),
                            "band_year_crosstab_head": {
                                str(k): int(v) for k, v in
                                pd.crosstab(p2["lodgement_year"],
                                            p2["band_syn"]).sum(axis=1).head(5).items()}}
    print(f"CONTROL FALSE pass={out['control_false']['passes']}", flush=True)

    # ---------------------------------------------------------- CONTROL TRUE
    print("CONTROL TRUE: band effect independent of vintage, years permuted", flush=True)
    p3 = prim.copy()
    r = rng(40)
    yv_perm = p3["lodgement_year"].to_numpy().copy()
    r.shuffle(yv_perm)
    p3["lodgement_year"] = yv_perm
    p3["lodgement_decade"] = (p3["lodgement_year"] // 10 * 10)
    X, yv, dd = build_design(p3, "open_insolvency")
    m1 = fit(X, yv)
    eta = X.to_numpy(float) @ np.array([float(m1.params[c]) for c in X.columns])
    p3s = dd.copy()
    p3s["y_sim"] = (rng(41).random(len(eta)) < 1 / (1 + np.exp(-eta))).astype(int)
    ct = run_all(p3s, "y_sim", "control_true")
    out["control_true"] = {"result": ct, "required": "SURVIVES",
                           "sim_event_rate": round(float(p3s["y_sim"].mean()), 5),
                           "passes": bool(ct["verdict"] == "SURVIVES")}
    print(f"CONTROL TRUE pass={out['control_true']['passes']}", flush=True)

    out["admissible"] = bool(out["control_false"]["passes"]
                             and out["control_true"]["passes"])
    if out["admissible"]:
        print("REAL RUN", flush=True)
        out["real"] = run_all(prim, "open_insolvency", "A5 real")
    else:
        out["real"] = {"skipped": "attack inadmissible; claim C5 UNTESTED by A5"}
    dump(out, RESULTS / "v2_a5.json")


if __name__ == "__main__":
    main()
