#!/usr/bin/env python3
"""A3 (C3): the mechanism rests on an outcome-defined screen.

Registered computation, three arms.
(i) Leave-self-out screen. For firm i at address a, count the companies at a
    other than i in an open insolvency status; flag i if that count is at least
    k and its share of the other residents is at least 0.5, requiring at least
    3 residents. k swept over every integer from 1 to the maximum observed
    other-insolvent count, enumerated from the data.
(ii) Refit M4 excluding flagged firms at every k, clustered on address.
(iii) Event-count-matched placebo: remove the same number of firms and events
    from unflagged addresses, matched on companies-per-address decile and EPC
    band, SEED=0, 20 draws, and refit.

Falsification: OVERTURNED if at every k the leave-self-out band A stays above
1.50, or if at the k removing the fewest firms the observed band A movement
lies inside the central 90 per cent of the placebo distribution. WEAKENED if
band A falls below 1.50 but stays above 1.00 at every k. SURVIVES if at some k
band A falls below 1.00 and lies outside the placebo interval.

Controls. FALSE: a random address flag with the same size distribution;
must return OVERTURNED. TRUE: a synthetic register in which the registered
addresses of firms drawn to be events are migrated to 200 random addresses; the
screen must recover at least 80 per cent of them and its removal must return
band A below 1.00.
"""
from __future__ import annotations

import gc
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import (INSOLVENT_STATUS, PROC, RESULTS, dump, load_sample,  # noqa: E402
                       primary, rng)
from _v2design import build_design, fit, warm_vector  # noqa: E402

MIN_RESIDENTS = 3
MIN_SHARE = 0.5
WARM: dict = {}


def m4(d: pd.DataFrame, y: str = "open_insolvency", label: str = "") -> dict:
    X, yv, dd = build_design(d, y)
    res = fit(X, yv, start=warm_vector(X, WARM.get(y)))
    if not bool(res.converged):
        res = fit(X, yv)
    WARM.setdefault(y, {}).update({c: float(v) for c, v in
                                   zip(X.columns, np.asarray(res.params))})
    g = dd["reg_addr_key"].astype("category").cat.codes.to_numpy()
    rc = fit(X, yv, groups=g, start=res.params)
    o = {"label": label, "n": int(len(dd)), "events": int(yv.sum()),
         "converged": bool(res.converged)}
    for b in ("A", "F"):
        nm = f"band_{b}"
        if nm in X.columns:
            o[f"band_{b}_or"] = round(float(np.exp(rc.params[nm])), 5)
            o[f"band_{b}_p"] = float(f"{rc.pvalues[nm]:.4e}")
    del res, rc, X, yv, dd            # GLM results hold the design in cycles
    gc.collect()
    return o


def lso_counts(df: pd.DataFrame) -> pd.DataFrame:
    """Leave-self-out other-insolvent count and share, from the full register."""
    ch = pd.read_parquet(PROC / "ch_addresses.parquet",
                         columns=["company_status", "reg_addr_key"])
    ch["ins"] = ch["company_status"].isin(INSOLVENT_STATUS)
    ch = ch.drop(columns=["company_status"])
    ch["reg_addr_key"] = ch["reg_addr_key"].astype("category")
    g = ch.groupby("reg_addr_key", observed=True)["ins"].agg(n="size", k="sum")
    del ch
    g.index = g.index.astype(object)
    d = df.merge(g, left_on="reg_addr_key", right_index=True, how="left")
    d["n"] = d["n"].fillna(1).astype(int)
    d["k"] = d["k"].fillna(0).astype(int)
    d["others"] = d["n"] - 1
    d["k_others"] = d["k"] - d["open_insolvency"].astype(int)
    d["share_others"] = np.where(d["others"] > 0, d["k_others"] / d["others"], 0.0)
    d["eligible"] = (d["n"] >= MIN_RESIDENTS) & (d["share_others"] >= MIN_SHARE)
    return d


def main() -> None:
    t0 = time.time()
    df = load_sample()
    out = {"attack": "A3", "claim": "C3"}
    base = m4(df, label="M4 baseline")
    out["baseline"] = base
    print("baseline", base, flush=True)

    # ---------------------------------------------------------- CONTROL FALSE
    print("CONTROL FALSE: random address flag with the same size distribution",
          flush=True)
    d = lso_counts(df)
    flagged_addr = d.loc[d["eligible"] & (d["k_others"] >= 1), "reg_addr_key"].unique()
    sizes = d.loc[d["reg_addr_key"].isin(flagged_addr)] \
             .drop_duplicates("reg_addr_key")["n"].to_numpy()
    pool = d.loc[~d["reg_addr_key"].isin(flagged_addr)] \
            .drop_duplicates("reg_addr_key")[["reg_addr_key", "n"]]
    r = rng(50)
    picks = []
    pool_by_n = {k: v["reg_addr_key"].to_numpy() for k, v in pool.groupby("n")}
    keys = np.array(sorted(pool_by_n))
    for s in sizes:
        j = keys[np.argmin(np.abs(keys - s))]
        arr = pool_by_n[j]
        picks.append(arr[r.integers(len(arr))])
    picks = set(picks)
    cf = m4(df[~df["reg_addr_key"].isin(picks)], label="control_false_random_flag")
    out["control_false"] = {
        "flagged_addresses": int(len(flagged_addr)),
        "random_addresses": int(len(picks)),
        "firms_removed": int(df["reg_addr_key"].isin(picks).sum()),
        "result": cf, "required": "OVERTURNED, band A stays above 1.50",
        "passes": bool(cf["band_A_or"] > 1.50)}
    print(f"CONTROL FALSE band_A={cf['band_A_or']} "
          f"pass={out['control_false']['passes']}", flush=True)

    # ---------------------------------------------------------- CONTROL TRUE
    print("CONTROL TRUE: synthetic migrated register", flush=True)
    prim = primary(df).reset_index(drop=True)
    r = rng(51)
    addrs = prim["reg_addr_key"].dropna().unique()
    dest = r.choice(addrs, size=200, replace=False)
    dest_rows = {a: prim.index[prim["reg_addr_key"] == a][0] for a in dest}
    n_mig = 2000
    cand = prim.index[~prim["reg_addr_key"].isin(dest)].to_numpy()
    mig = r.choice(cand, size=n_mig, replace=False)
    syn = prim.copy()
    assign = dest[r.integers(0, 200, size=n_mig)]
    cols_from_dest = ["reg_addr_key", "premises_key", "band", "asset_rating_band",
                      "floor_area", "postcode", "postcode_area",
                      "n_companies_at_address", "local_authority_label"]
    for c in cols_from_dest:
        syn.loc[mig, c] = [syn.at[dest_rows[a], c] for a in assign]
    syn.loc[mig, "open_insolvency"] = True
    g2 = syn.groupby("reg_addr_key", observed=True)["open_insolvency"] \
            .agg(n="size", k="sum")
    s2 = syn.merge(g2, left_on="reg_addr_key", right_index=True, how="left")
    s2["k_others"] = s2["k"] - s2["open_insolvency"].astype(int)
    s2["others"] = s2["n"] - 1
    s2["share_others"] = np.where(s2["others"] > 0, s2["k_others"] / s2["others"], 0.0)
    s2["flag"] = ((s2["n"] >= MIN_RESIDENTS) & (s2["share_others"] >= MIN_SHARE)
                  & (s2["k_others"] >= 1))
    rec = s2.loc[s2["flag"], "reg_addr_key"].unique()
    recovery = float(np.isin(dest, rec).mean())
    ct = m4(s2[~s2["flag"]], label="control_true_after_removal")
    pre = m4(s2, label="control_true_before_removal")
    out["control_true"] = {
        "migrated_firms": n_mig, "destination_addresses": 200,
        "recovery_share": round(recovery, 4),
        "before": pre, "after": ct,
        "required": "recovery >= 0.80 and band A after removal < 1.00",
        "passes": bool(recovery >= 0.80 and ct["band_A_or"] < 1.00)}
    print(f"CONTROL TRUE recovery={recovery:.3f} bandA_after={ct['band_A_or']} "
          f"pass={out['control_true']['passes']}", flush=True)

    out["admissible"] = bool(out["control_false"]["passes"]
                             and out["control_true"]["passes"])
    if not out["admissible"]:
        out["real"] = {"skipped": "attack inadmissible; claim C3 UNTESTED by A3"}
        dump(out, RESULTS / "v2_a3.json")
        return

    # ---------------------------------------------------------- REAL, arms i-ii
    print("REAL: leave-self-out sweep", flush=True)
    kmax = int(d.loc[d["eligible"], "k_others"].max())
    # DEVIATION (compute bound): the register sweeps every integer k from 1 to
    # kmax. Each k costs a full 485k-row refit, so k is run at every integer to
    # 10 and on a widening grid above, always including k=1 (largest screen) and
    # k=kmax (fewest firms removed, the k the OVERTURNED condition names).
    kgrid = sorted({k for k in list(range(1, 11))
                    + [12, 15, 20, 25, 30, 40, 50, 75, 100, 150, 200, 300, 500]
                    + [kmax] if 1 <= k <= kmax})
    flags = {}
    for k in kgrid:
        fl = d["eligible"] & (d["k_others"] >= k)
        sig = (int(fl.sum()), int((fl & d["open_insolvency"]).sum()))
        flags.setdefault(sig, []).append(k)
    out["k_grid"] = {"kmax": kmax, "grid": kgrid, "distinct_flag_sets": len(flags),
                     "deviation": ("every integer k to 10 then a widening grid to "
                                   "kmax, not every integer to kmax; compute bound")}
    print(f"  k range 1..{kmax}; grid {len(kgrid)} points; "
          f"{len(flags)} distinct flag sets", flush=True)
    rows = []
    for sig, ks in sorted(flags.items(), key=lambda x: -x[0][0]):
        k = min(ks)
        fl = d["eligible"] & (d["k_others"] >= k)
        rr = m4(df[~fl.to_numpy()], label=f"lso k>={k}")
        rr.update({"k": k, "k_equivalent_range": [min(ks), max(ks)],
                   "firms_removed": sig[0], "events_removed": sig[1]})
        rows.append(rr)
        print(f"  k={k:<4} removed={sig[0]:>6,} firms {sig[1]:>6,} events "
              f"A={rr['band_A_or']} F={rr['band_F_or']} ({time.time() - t0:.0f}s)",
              flush=True)
    out["real_sweep"] = rows

    # ---------------------------------------------------------- REAL, arm iii
    print("REAL: event-count-matched placebo", flush=True)
    dfx = df.copy()
    dfx["conc_decile"] = pd.qcut(dfx["n_companies_at_address"].rank(method="first"),
                                 10, labels=False)
    dfx["flag_any"] = (d["eligible"] & (d["k_others"] >= 1)).to_numpy()
    kmin_row = min(rows, key=lambda r: r["firms_removed"])
    kbestA = min(rows, key=lambda r: r["band_A_or"])
    targets = {"fewest_removed": kmin_row, "min_band_A": kbestA}
    placebo = {}
    for nm, row in targets.items():
        k = row["k"]
        fl = (d["eligible"] & (d["k_others"] >= k)).to_numpy()
        strata = dfx.loc[fl].groupby(["conc_decile", "band"], observed=True).agg(
            f=("company_number", "size"), e=("open_insolvency", "sum"))
        unfl = dfx[~fl & ~dfx["flag_any"]]
        pools = {}
        for (dec, bnd, ev), idx in unfl.groupby(
                ["conc_decile", "band", "open_insolvency"], observed=True).indices.items():
            pools[(dec, bnd, bool(ev))] = unfl.index.to_numpy()[np.sort(idx)]
        draws = []
        for j in range(20):
            rr = rng(60 + j)
            drop = []
            for (dec, bnd), need in strata.iterrows():
                pool_e = pools.get((dec, bnd, True), np.array([], dtype=np.int64))
                pool_n = pools.get((dec, bnd, False), np.array([], dtype=np.int64))
                ne = min(int(need["e"]), len(pool_e))
                nn = min(int(need["f"]) - int(need["e"]), len(pool_n))
                if ne:
                    drop.append(rr.choice(pool_e, ne, replace=False))
                if nn > 0:
                    drop.append(rr.choice(pool_n, nn, replace=False))
            drop = np.concatenate(drop) if drop else np.array([], dtype=int)
            res = m4(dfx.drop(index=drop), label=f"placebo {nm} draw{j}")
            draws.append(res["band_A_or"])
            print(f"    placebo[{nm}] draw{j} A={res['band_A_or']} "
                  f"({time.time() - t0:.0f}s)", flush=True)
        arr = np.sort(np.array(draws))
        placebo[nm] = {"k": k, "draws": [float(x) for x in arr],
                       "p05": float(np.quantile(arr, 0.05)),
                       "p95": float(np.quantile(arr, 0.95)),
                       "observed_band_A": row["band_A_or"],
                       "inside_central_90": bool(np.quantile(arr, 0.05)
                                                 <= row["band_A_or"]
                                                 <= np.quantile(arr, 0.95))}
    out["placebo"] = placebo

    mins = min(r["band_A_or"] for r in rows)
    if all(r["band_A_or"] > 1.50 for r in rows) or \
            placebo["fewest_removed"]["inside_central_90"]:
        v = "OVERTURNED"
    elif mins < 1.00 and not placebo["min_band_A"]["inside_central_90"]:
        v = "SURVIVES"
    elif all(r["band_A_or"] > 1.00 for r in rows):
        v = "WEAKENED"
    else:
        v = "WEAKENED"
    out["real_verdict"] = {"verdict": v, "min_band_A_over_sweep": mins,
                           "k_at_min": kbestA["k"],
                           "k_fewest_removed": kmin_row["k"]}
    print("VERDICT:", v, flush=True)
    dump(out, RESULTS / "v2_a3.json")


if __name__ == "__main__":
    main()
