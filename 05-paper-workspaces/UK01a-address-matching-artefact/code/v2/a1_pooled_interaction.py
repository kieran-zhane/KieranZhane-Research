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

Implementation note. The first attempt held the design as a pandas frame and was
killed by the OS at 485,112 x 144 float64 with three live copies. The design is
therefore materialised once as a single float64 array and the S column and its
six interactions are overwritten in place between draws. The covariate block and
the retained row set do not depend on S -- nothing build_design drops on is a
function of S, and on this sample it drops no rows at all -- so this is
arithmetically identical to rebuilding the design per draw, and reproduces the
first attempt's surviving draws (perm0 p=0.3947, perm5 p=0.15034) exactly.
"""
from __future__ import annotations

import gc
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import PROC, RESULTS, dump, rng  # noqa: E402
from _v2design import build_design  # noqa: E402

EVENT_RATE = 0.02258   # the paper's own pooled T1 event rate (Table 10)
COLS = ["open_insolvency", "band", "sic_section", "floor_area", "age_years",
        "postcode_area", "reg_addr_key", "n_companies_at_address"]


def fit_np(Xa, yv, groups=None, start=None):
    kw = {}
    if groups is not None:
        kw = {"cov_type": "cluster", "cov_kwds": {"groups": groups}}
    m = sm.GLM(yv, Xa, family=sm.families.Binomial())
    if start is not None:
        return m.fit(maxiter=200, start_params=start, **kw)
    return m.fit(maxiter=200, **kw)


class Base:
    """The pooled M1 design plus S and the band x S interaction slots."""

    def __init__(self, df: pd.DataFrame, y: str):
        X, yv, d = build_design(df, y)
        cols = list(X.columns)
        band_cols = [c for c in cols if c.startswith("band_")]
        self.names = cols + ["S"] + [f"{b}_x_S" for b in band_cols]
        self.n = X.shape[0]
        self.k0 = len(cols)
        self.band_pos = [cols.index(b) for b in band_cols]
        self.ix = [self.names.index(f"{b}_x_S") for b in band_cols]
        self.s_pos = self.k0
        self.A = np.empty((self.n, len(self.names)), dtype=np.float64, order="F")
        for j, c in enumerate(cols):            # column-wise: no full-frame copy
            self.A[:, j] = X[c].to_numpy(dtype=np.float64)
        self.y = yv
        self.rows_dropped = int(len(df) - self.n)
        self.groups = d["reg_addr_key"].astype("category").cat.codes.to_numpy()
        self.S_obs = d["S"].to_numpy(np.float64) if "S" in d.columns else None
        self.index = d.index
        del X, d
        gc.collect()

    def set_S(self, s: np.ndarray) -> None:
        s = np.asarray(s, np.float64)
        self.A[:, self.s_pos] = s
        for p, j in zip(self.band_pos, self.ix):
            np.multiply(self.A[:, p], s, out=self.A[:, j])
        sd = self.A[:, self.k0:].std(axis=0)
        if float(sd.min()) <= 0:
            raise RuntimeError(f"degenerate S term: {np.array(self.names)[self.k0:][sd <= 0]}")


def run(base: Base, s: np.ndarray, label: str) -> dict:
    """One fit pair. GLM results hold the design in reference cycles, so each is
    torn down explicitly: without this the run is SIGKILLed around draw seven."""
    t0 = time.time()
    base.set_S(s)
    res = fit_np(base.A, base.y)
    start = np.asarray(res.params, dtype=float).copy()
    del res
    gc.collect()
    rc = fit_np(base.A, base.y, groups=base.groups, start=start)
    R = np.zeros((len(base.ix), base.A.shape[1]))
    for i, j in enumerate(base.ix):
        R[i, j] = 1.0
    w = rc.wald_test(R, scalar=True)
    ci = np.asarray(rc.conf_int())
    par = np.asarray(rc.params, dtype=float).copy()
    pv = np.asarray(rc.pvalues, dtype=float).copy()
    chi2, wp = float(w.statistic), float(w.pvalue)
    del rc, w, R
    gc.collect()
    out = {"label": label, "n": int(base.n), "events": int(base.y.sum()),
           "n_clusters": int(len(np.unique(base.groups))),
           "joint_wald_chi2": round(chi2, 4),
           "joint_wald_df": int(len(base.ix)),
           "joint_wald_p": float(f"{wp:.4e}"),
           "interactions": {}, "secs": round(time.time() - t0, 1)}
    for j in base.ix:
        out["interactions"][base.names[j]] = {
            "or": round(float(np.exp(par[j])), 5),
            "ci_low": round(float(np.exp(ci[j, 0])), 5),
            "ci_high": round(float(np.exp(ci[j, 1])), 5),
            "p": float(f"{pv[j]:.4e}")}
    out["verdict"] = verdict(out)
    print(f"  {label}: joint p={out['joint_wald_p']} -> {out['verdict']} "
          f"({out['secs']}s)", flush=True)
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


def load() -> pd.DataFrame:
    df = pd.read_parquet(PROC / "analysis_sample.parquet", columns=COLS)
    df["S"] = (df["n_companies_at_address"] > 5).astype(int)
    return df


def main() -> None:
    df = load()
    print(f"pooled n={len(df):,}  S=1 share={df['S'].mean():.4f}", flush=True)
    out = {"attack": "A1", "claim": "C1"}

    base = Base(df, "open_insolvency")
    print(f"  base design {base.n:,} x {base.A.shape[1]} "
          f"({base.rows_dropped} rows dropped), "
          f"{len(np.unique(base.groups)):,} address clusters", flush=True)

    # ---------------------------------------------------------- CONTROL FALSE
    print("CONTROL FALSE: 20 permutations of S with marginal fixed", flush=True)
    cf = []
    r = rng(0)
    for i in range(20):
        s = df["S"].to_numpy().copy()
        r.shuffle(s)
        cf.append(run(base, s, f"perm{i}"))
    n_over = sum(1 for c in cf if c["verdict"] == "OVERTURNED")
    out["control_false"] = {"draws": 20, "n_overturned": n_over, "required": ">=19",
                            "passes": bool(n_over >= 19),
                            "joint_p": [c["joint_wald_p"] for c in cf]}
    print(f"CONTROL FALSE overturned {n_over}/20 -> "
          f"pass={out['control_false']['passes']}", flush=True)

    # ---------------------------------------------------------- CONTROL TRUE
    print("CONTROL TRUE: S=1 outcomes redrawn with a distorted band gradient",
          flush=True)
    prim = df[df["n_companies_at_address"] <= 5]
    Xp, yp, dp = build_design(prim, "open_insolvency")
    m1 = fit_np(Xp.to_numpy(np.float64), yp)
    m1b = {c: float(v) for c, v in zip(Xp.columns, np.asarray(m1.params))}
    del Xp, dp, prim, m1
    gc.collect()

    base.set_S(base.S_obs)
    beta_alt = np.zeros(base.A.shape[1])
    for j, c in enumerate(base.names):
        if c in m1b and not c.endswith("_x_S") and c != "S":
            beta_alt[j] = m1b[c]
    for c, mult in (("band_A", 4.0), ("band_F", 1.0 / 3.0)):
        if c in base.names:
            beta_alt[base.names.index(c)] += np.log(mult)
    s1 = base.S_obs > 0
    eta = (base.A @ beta_alt)[s1]
    lo, hi = -20.0, 20.0
    for _ in range(200):                       # calibrate intercept to 2.258%
        mid = (lo + hi) / 2
        if float(np.mean(1 / (1 + np.exp(-(eta + mid))))) > EVENT_RATE:
            hi = mid
        else:
            lo = mid
    shift = (lo + hi) / 2
    ynew = base.y.copy()
    ynew[s1] = (rng(1).random(int(s1.sum()))
                < 1 / (1 + np.exp(-(eta + shift)))).astype(int)
    del eta
    gc.collect()

    dfc = df.copy()
    dfc["y_ct"] = ynew
    base_ct = Base(dfc, "y_ct")
    del dfc
    gc.collect()
    ct = run(base_ct, base_ct.S_obs, "control_true")
    out["control_true"] = {"s1_event_rate": round(float(ynew[s1].mean()), 5),
                           "s0_event_rate": round(float(ynew[~s1].mean()), 5),
                           "intercept_shift": round(shift, 4), "result": ct,
                           "required": "SURVIVES with joint p < 0.001",
                           "passes": bool(ct["verdict"] == "SURVIVES"
                                          and ct["joint_wald_p"] < 0.001)}
    print(f"CONTROL TRUE pass={out['control_true']['passes']}", flush=True)
    del base_ct
    gc.collect()

    out["admissible"] = bool(out["control_false"]["passes"]
                             and out["control_true"]["passes"])
    # ---------------------------------------------------------- REAL
    if out["admissible"]:
        print("REAL RUN", flush=True)
        out["real"] = run(base, base.S_obs, "A1 real")
    else:
        out["real"] = {"skipped": "attack inadmissible; claim C1 UNTESTED"}
    dump(out, RESULTS / "v2_a1.json")


if __name__ == "__main__":
    main()
