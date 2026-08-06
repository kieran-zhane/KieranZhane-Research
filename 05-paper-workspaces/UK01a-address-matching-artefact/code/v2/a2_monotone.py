#!/usr/bin/env python3
"""A2 (C2): "restores a monotone gradient" is a point-estimate statement.

Registered computation. From M1's clustered coefficient vector and clustered
covariance draw 10,000 multivariate normal replicates, SEED=0, and report the
share in which b_A < b_B < 0 < b_D < b_E < b_F. Repeat on M1x and M1s. Report
how many of the five adjacent contrasts A-B, B-C, C-D, D-E, E-F have clustered
intervals excluding zero.

Falsification: OVERTURNED if M1's monotone probability is below 0.50 or fewer
than 2 of 5 adjacent contrasts are significant at 0.05. WEAKENED at 0.50-0.80.
SURVIVES at >= 0.80 with at least 3 adjacent contrasts significant.

Controls. FALSE: band shuffled within postcode area, SEED=0, refit; monotone
probability must be below 0.05. TRUE: outcomes simulated on the real covariates
from band odds ratios 0.30, 0.55, 1.00, 1.45, 2.00, 3.00 at the observed event
rate; monotone probability must be at least 0.80.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import RESULTS, dump, load_sample, primary, rng  # noqa: E402
from _v2design import build_design, fit  # noqa: E402

NDRAW = 10_000
ORDER = ["A", "B", "D", "E", "F"]        # C is the reference, coefficient 0
TRUE_OR = {"A": 0.30, "B": 0.55, "D": 1.45, "E": 2.00, "F": 3.00, "G": 1.00}


def monotone_share(params: pd.Series, cov: np.ndarray, cols: list[str],
                   seed_off: int) -> tuple[float, dict]:
    names = [f"band_{b}" for b in ORDER]
    idx = [cols.index(n) for n in names]
    mu = np.array([float(params[n]) for n in names])
    V = cov[np.ix_(idx, idx)]
    draws = rng(seed_off).multivariate_normal(mu, V, size=NDRAW, method="svd")
    a, b, dd, e, f = draws.T
    ok = (a < b) & (b < 0) & (0 < dd) & (dd < e) & (e < f)
    parts = {
        "A<B": float((a < b).mean()), "B<0": float((b < 0).mean()),
        "0<D": float((dd > 0).mean()), "D<E": float((dd < e).mean()),
        "E<F": float((e < f).mean()),
    }
    return float(ok.mean()), parts


def adjacent_contrasts(params: pd.Series, cov: np.ndarray, cols: list[str]) -> dict:
    """A-B, B-C, C-D, D-E, E-F with clustered z tests. C's coefficient is 0."""
    from scipy import stats
    def vec(pos: dict) -> np.ndarray:
        v = np.zeros(len(cols))
        for k, w in pos.items():
            v[cols.index(k)] = w
        return v
    contrasts = {
        "A_to_B": vec({"band_B": 1, "band_A": -1}),
        "B_to_C": vec({"band_B": -1}),
        "C_to_D": vec({"band_D": 1}),
        "D_to_E": vec({"band_E": 1, "band_D": -1}),
        "E_to_F": vec({"band_F": 1, "band_E": -1}),
    }
    p = np.array([float(params[c]) for c in cols])
    out = {}
    for nm, L in contrasts.items():
        est = float(L @ p)
        se = float(np.sqrt(L @ cov @ L))
        z = est / se
        out[nm] = {"est": round(est, 5), "se": round(se, 5), "z": round(z, 4),
                   "p": float(f"{2 * stats.norm.sf(abs(z)):.4e}"),
                   "significant": bool(2 * stats.norm.sf(abs(z)) < 0.05)}
    out["n_significant"] = int(sum(v["significant"] for k, v in out.items()
                                   if k != "n_significant"))
    return out


def procedure(d: pd.DataFrame, y: str, label: str, seed_off: int,
              band_col: str = "band") -> dict:
    X, yv, dd = build_design(d, y, band_col=band_col)
    res = fit(X, yv)
    groups = dd["premises_key"].astype("category").cat.codes.to_numpy()
    rc = fit(X, yv, groups=groups, start=res.params)
    cols = list(X.columns)
    cov = np.asarray(rc.cov_params())
    share, parts = monotone_share(rc.params, cov, cols, seed_off)
    ac = adjacent_contrasts(rc.params, cov, cols)
    o = {"label": label, "n": int(len(dd)), "events": int(yv.sum()),
         "monotone_prob": round(share, 4), "components": {k: round(v, 4)
                                                          for k, v in parts.items()},
         "adjacent": ac,
         "band_or": {b: round(float(np.exp(rc.params[f"band_{b}"])), 5)
                     for b in ORDER + ["G"] if f"band_{b}" in cols}}
    print(f"  {label}: monotone={o['monotone_prob']} "
          f"adj_sig={ac['n_significant']}/5", flush=True)
    return o


def verdict(o: dict) -> str:
    p, k = o["monotone_prob"], o["adjacent"]["n_significant"]
    if p < 0.50 or k < 2:
        return "OVERTURNED"
    if p >= 0.80 and k >= 3:
        return "SURVIVES"
    return "WEAKENED"


def main() -> None:
    df = load_sample()
    prim = primary(df)
    out = {"attack": "A2", "claim": "C2"}

    # ---------------------------------------------------------- CONTROL FALSE
    print("CONTROL FALSE: band shuffled within postcode area", flush=True)
    p2 = prim.copy()
    r = rng(10)
    b = p2["band"].astype("object").to_numpy().copy()
    for _, idx in p2.groupby("postcode_area", observed=True).indices.items():
        sub = b[idx].copy()
        r.shuffle(sub)
        b[idx] = sub
    p2["band_shuf"] = pd.Categorical(b, categories=list(p2["band"].cat.categories),
                                     ordered=True)
    cf = procedure(p2, "open_insolvency", "control_false_shuffled_band", 20,
                   band_col="band_shuf")
    out["control_false"] = {"result": cf, "required": "monotone prob < 0.05",
                            "passes": bool(cf["monotone_prob"] < 0.05)}
    print(f"CONTROL FALSE pass={out['control_false']['passes']}", flush=True)

    # ---------------------------------------------------------- CONTROL TRUE
    print("CONTROL TRUE: simulated ladder 0.30/0.55/1.00/1.45/2.00/3.00", flush=True)
    X, yv, dd = build_design(prim, "open_insolvency")
    m1 = fit(X, yv)
    beta = np.array([float(m1.params[c]) for c in X.columns])
    cols = list(X.columns)
    for bnd, o_r in TRUE_OR.items():
        c = f"band_{bnd}"
        if c in cols:
            beta[cols.index(c)] = np.log(o_r)
    Xa = X.to_numpy(float)
    icept = cols.index("const")
    beta[icept] = 0.0
    eta = Xa @ beta
    rate = float(yv.mean())
    lo, hi = -30.0, 30.0
    for _ in range(300):
        mid = (lo + hi) / 2
        if float(np.mean(1 / (1 + np.exp(-(eta + mid))))) > rate:
            hi = mid
        else:
            lo = mid
    eta = eta + (lo + hi) / 2
    ysim = (rng(11).random(len(eta)) < 1 / (1 + np.exp(-eta))).astype(int)
    d3 = dd.copy()
    d3["y_sim"] = ysim
    ct = procedure(d3, "y_sim", "control_true_simulated_ladder", 21)
    out["control_true"] = {"result": ct, "sim_event_rate": round(float(ysim.mean()), 5),
                           "required": "monotone prob >= 0.80",
                           "passes": bool(ct["monotone_prob"] >= 0.80)}
    print(f"CONTROL TRUE pass={out['control_true']['passes']}", flush=True)

    out["admissible"] = bool(out["control_false"]["passes"]
                             and out["control_true"]["passes"])

    # ---------------------------------------------------------- REAL
    if out["admissible"]:
        print("REAL RUN", flush=True)
        real = {}
        real["M1"] = procedure(prim, "open_insolvency", "M1", 30)
        real["M1s"] = procedure(prim, "open_insolvency_strict", "M1s", 31)
        real["M1x"] = procedure(prim[~prim["at_ip_address"]], "open_insolvency",
                                "M1x", 32)
        real["verdict"] = verdict(real["M1"])
        out["real"] = real
        print("VERDICT:", real["verdict"], flush=True)
    else:
        out["real"] = {"skipped": "attack inadmissible; claim C2 UNTESTED"}
    dump(out, RESULTS / "v2_a2.json")


if __name__ == "__main__":
    main()
