#!/usr/bin/env python3
"""A1 (C1): the abstract's claim is never tested as a difference.

Registered computation. Pool all 485,112 T1 matched firms. S_i = 1[c(a_i) > 5]
from the same concentration object the filter uses. Fit the M1 specification
with band, S and band x S interactions plus every M1 control, errors clustered
on the registered address key. Joint clustered Wald test of the band x S
interactions, and per-band interaction odds ratios with clustered intervals.

Falsification: OVERTURNED if joint clustered Wald p > 0.05. WEAKENED if joint
p < 0.05 but the band F x S or band A x S interval covers 1.0. SURVIVES if
joint p < 0.01 and both the band A and band F interaction intervals exclude 1.0.

Controls run FIRST. FALSE: permute S with its marginal fixed, 20 draws, must
return OVERTURNED on at least 19 of 20. TRUE: for S=1 firms redraw the outcome
from a logit with M1's band coefficients, band A x4 in odds and band F /3,
event rate held at 2.258 per cent; must return SURVIVES with joint p < 0.001.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import RESULTS, dump, load_sample, primary, rng  # noqa: E402
from _v2design import build_design, fit, keep_varying  # noqa: E402

EVENT_RATE = 0.02258   # the paper's own pooled T1 event rate (Table 10)


def build_pooled(df: pd.DataFrame, y: str, s_vals: np.ndarray | None = None):
    """M1 design on the pooled sample, plus S and the band x S interactions."""
    X, yv, d = build_design(df, y)
    s = d["S"].to_numpy(float) if s_vals is None else s_vals.astype(float)
    band_cols = [c for c in X.columns if c.startswith("band_")]
    X = X.copy()
    X["S"] = s
    for b in band_cols:
        X[f"{b}_x_S"] = X[b].to_numpy(float) * s
    X = keep_varying(X)
    return X, yv, d, [f"{b}_x_S" for b in band_cols if f"{b}_x_S" in X.columns]


def run(df: pd.DataFrame, y: str, s_vals=None, label: str = "") -> dict:
    t0 = time.time()
    X, yv, d, ix = build_pooled(df, y, s_vals)
    res = fit(X, yv)
    groups = d["reg_addr_key"].astype("category").cat.codes.to_numpy()
    rc = fit(X, yv, groups=groups, start=res.params)
    R = np.zeros((len(ix), X.shape[1]))
    cols = list(X.columns)
    for i, nm in enumerate(ix):
        R[i, cols.index(nm)] = 1.0
    w = rc.wald_test(R, scalar=True)
    out = {
        "label": label, "n": int(len(d)), "events": int(yv.sum()),
        "n_clusters": int(len(np.unique(groups))),
        "joint_wald_chi2": round(float(w.statistic), 4),
        "joint_wald_df": int(len(ix)),
        "joint_wald_p": float(f"{float(w.pvalue):.4e}"),
        "interactions": {}, "secs": round(time.time() - t0, 1),
    }
    ci = rc.conf_int()
    for nm in ix:
        out["interactions"][nm] = {
            "or": round(float(np.exp(rc.params[nm])), 5),
            "ci_low": round(float(np.exp(ci.loc[nm, 0])), 5),
            "ci_high": round(float(np.exp(ci.loc[nm, 1])), 5),
            "p": float(f"{rc.pvalues[nm]:.4e}"),
        }
    out["verdict"] = verdict(out)
    print(f"  {label}: joint p={out['joint_wald_p']} -> {out['verdict']}", flush=True)
    return out


def verdict(o: dict) -> str:
    p = o["joint_wald_p"]
    if p > 0.05:
        return "OVERTURNED"
    a = o["interactions"].get("band_A_x_S")
    f = o["interactions"].get("band_F_x_S")
    covers = [t for t in (a, f) if t is not None and t["ci_low"] <= 1.0 <= t["ci_high"]]
    if covers:
        return "WEAKENED"
    return "SURVIVES" if p < 0.01 else "WEAKENED"


def main() -> None:
    df = load_sample()
    df["S"] = (df["n_companies_at_address"] > 5).astype(int)
    print(f"pooled n={len(df):,}  S=1 share={df['S'].mean():.4f}", flush=True)
    out = {"attack": "A1", "claim": "C1"}

    # ---------------------------------------------------------- CONTROL FALSE
    print("CONTROL FALSE: 20 permutations of S with marginal fixed", flush=True)
    cf = []
    r = rng(0)
    for i in range(20):
        s = df["S"].to_numpy().copy()
        r.shuffle(s)
        d2 = df.copy()
        d2["S"] = s
        res = run(d2, "open_insolvency", label=f"perm{i}")
        cf.append(res)
    n_over = sum(1 for c in cf if c["verdict"] == "OVERTURNED")
    out["control_false"] = {
        "draws": 20, "n_overturned": n_over, "required": ">=19",
        "passes": bool(n_over >= 19),
        "joint_p": [c["joint_wald_p"] for c in cf],
    }
    print(f"CONTROL FALSE overturned {n_over}/20 -> pass={out['control_false']['passes']}",
          flush=True)

    # ---------------------------------------------------------- CONTROL TRUE
    print("CONTROL TRUE: S=1 outcomes redrawn with a distorted band gradient",
          flush=True)
    prim = primary(df)
    Xp, yp, dp = build_design(prim, "open_insolvency")
    m1 = fit(Xp, yp)
    m1b = {c: float(m1.params[c]) for c in Xp.columns}
    X, yv, d, _ = build_pooled(df, "open_insolvency")
    beta = np.zeros(X.shape[1])
    cols = list(X.columns)
    for j, c in enumerate(cols):
        if c in m1b and not c.endswith("_x_S") and c != "S":
            beta[j] = m1b[c]
    beta_alt = beta.copy()
    for c, mult in (("band_A", 4.0), ("band_F", 1.0 / 3.0)):
        if c in cols:
            beta_alt[cols.index(c)] = beta[cols.index(c)] + np.log(mult)
    s1 = d["S"].to_numpy(bool)
    Xa = X.to_numpy(float)
    eta = Xa[s1] @ beta_alt
    lo, hi = -20.0, 20.0
    for _ in range(200):                      # calibrate intercept to 2.258%
        mid = (lo + hi) / 2
        pmean = float(np.mean(1 / (1 + np.exp(-(eta + mid)))))
        if pmean > EVENT_RATE:
            hi = mid
        else:
            lo = mid
    shift = (lo + hi) / 2
    p1 = 1 / (1 + np.exp(-(eta + shift)))
    ynew = yv.copy()
    ynew[s1] = (rng(1).random(s1.sum()) < p1).astype(int)
    d_ct = d.copy()
    d_ct["y_ct"] = ynew
    ct = run(d_ct, "y_ct", label="control_true")
    out["control_true"] = {
        "s1_event_rate": round(float(ynew[s1].mean()), 5),
        "s0_event_rate": round(float(ynew[~s1].mean()), 5),
        "intercept_shift": round(shift, 4), "result": ct,
        "required": "SURVIVES with joint p < 0.001",
        "passes": bool(ct["verdict"] == "SURVIVES" and ct["joint_wald_p"] < 0.001),
    }
    print(f"CONTROL TRUE pass={out['control_true']['passes']}", flush=True)

    out["admissible"] = bool(out["control_false"]["passes"]
                             and out["control_true"]["passes"])
    # ---------------------------------------------------------- REAL
    if out["admissible"]:
        print("REAL RUN", flush=True)
        out["real"] = run(df, "open_insolvency", label="A1 real")
    else:
        out["real"] = {"skipped": "attack inadmissible; claim C1 UNTESTED"}
    dump(out, RESULTS / "v2_a1.json")


if __name__ == "__main__":
    main()
