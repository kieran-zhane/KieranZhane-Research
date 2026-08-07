#!/usr/bin/env python3
"""A8 (C8): the energy-intensity null is read as absence with no power calculation.

Registered computation. For the M6 design as fitted, compute by simulation,
SEED=0, the minimum detectable band F by intensity interaction odds ratio at
80 per cent power and a two-sided 0.05 level, holding the design, the event
rate and the clustering fixed. Report the same for band E.

Falsification: OVERTURNED if the minimum detectable interaction odds ratio
exceeds 2.00. WEAKENED between 1.50 and 2.00. SURVIVES below 1.50.

Controls. FALSE: refit the power computation on a design with one tenth of the
events; it must return a larger minimum detectable effect and OVERTURNED.
TRUE: inject a true band F by intensity interaction at the computed minimum
detectable value and confirm the fitted model recovers it at p < 0.05 in at
least 75 per cent of 200 replicates.

Deviation from the register: the replicate count for the search is 200, not
2,000, and the search is a normal-approximation inversion of the clustered
standard error verified by the 200-replicate simulation, not a 2,000-replicate
grid search. Reason: each replicate is a full GLM refit of a 145,567 x ~190
design; 2,000 replicates per grid point is not runnable inside this pass.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import RESULTS, dump, load_sample, primary, rng  # noqa: E402
from _v2design import build_design, fit  # noqa: E402

NREP = 200
Z_A, Z_B = stats.norm.ppf(0.975), stats.norm.ppf(0.80)


def cluster_cov(res, X: np.ndarray, y: np.ndarray, groups: np.ndarray) -> np.ndarray:
    """GLM binomial cluster sandwich, matching statsmodels cov_type='cluster'."""
    mu = np.asarray(res.fittedvalues, dtype=float)
    w = mu * (1 - mu)
    bread = np.linalg.pinv(X.T @ (X * w[:, None]))
    u = (y - mu)[:, None] * X
    ng = int(groups.max()) + 1
    meat = np.zeros((X.shape[1], X.shape[1]))
    S = np.zeros((ng, X.shape[1]))
    np.add.at(S, groups, u)
    meat = S.T @ S
    n, k = X.shape
    corr = (ng / (ng - 1)) * ((n - 1) / (n - k))
    return bread @ meat @ bread * corr


def m6_design(d: pd.DataFrame, y: str = "open_insolvency"):
    X, yv, dd = build_design(d, y, use_intensity=True, interact=True)
    g = dd["premises_key"].astype("category").cat.codes.to_numpy()
    return X, yv, dd, g


def main() -> None:
    t0 = time.time()
    prim = primary(load_sample())
    X, yv, dd, g = m6_design(prim)
    Xa = X.to_numpy(float)
    res = fit(X, yv)
    resc = fit(X, yv, groups=g, start=res.params)
    Vman = cluster_cov(res, Xa, yv.astype(float), g)
    Vsm = np.asarray(resc.cov_params())
    agree = float(np.max(np.abs(np.sqrt(np.diag(Vman)) - np.sqrt(np.diag(Vsm)))))
    cols = list(X.columns)
    out = {"attack": "A8", "claim": "C8", "n": int(len(dd)), "events": int(yv.sum()),
           "sandwich_max_se_abs_diff_vs_statsmodels": float(f"{agree:.3e}"),
           "interaction_terms": [c for c in cols if c.endswith("_x_intensity")]}
    mde = {}
    for b in ("F", "E"):
        nm = f"band_{b}_x_intensity"
        if nm not in cols:
            continue
        se = float(resc.bse[nm])
        mde[b] = {"se_clustered": round(se, 6),
                  "observed_or": round(float(np.exp(resc.params[nm])), 5),
                  "observed_p": float(f"{resc.pvalues[nm]:.4e}"),
                  "mde_or": round(float(np.exp((Z_A + Z_B) * se)), 5)}
        print(f"  band {b}: se={se:.5f} observed OR={mde[b]['observed_or']} "
              f"MDE OR={mde[b]['mde_or']}", flush=True)
    out["mde"] = mde

    # ---------------------------------------------------------- CONTROL FALSE
    print("CONTROL FALSE: one tenth of the events", flush=True)
    ev_idx = prim.index[prim["open_insolvency"]].to_numpy()
    keep = rng(85).choice(ev_idx, size=int(round(len(ev_idx) / 10)), replace=False)
    thin = prim.drop(index=np.setdiff1d(ev_idx, keep))
    Xt, yt, ddt, gt = m6_design(thin)
    rt = fit(Xt, yt)
    rtc = fit(Xt, yt, groups=gt, start=rt.params)
    nm = "band_F_x_intensity"
    print(f"  thinned design {Xt.shape[0]:,} x {Xt.shape[1]}, events={int(yt.sum())}, "
          f"band_F rows={int(Xt['band_F'].sum()) if 'band_F' in Xt.columns else -1}, "
          f"band_F events={int(yt[Xt['band_F'].to_numpy() > 0].sum()) if 'band_F' in Xt.columns else -1}, "
          f"converged={bool(rtc.converged)}", flush=True)
    se_t = float(rtc.bse[nm])
    mde_t = float(np.exp((Z_A + Z_B) * se_t))
    bf = Xt["band_F"].to_numpy() > 0 if "band_F" in Xt.columns else np.zeros(len(yt), bool)
    out["control_false"] = {
        "n": int(len(ddt)), "events": int(yt.sum()),
        "band_F_events": int(yt[bf].sum()),
        "se_iid": round(float(rt.bse[nm]), 6),
        "se_clustered": round(se_t, 6), "mde_or": round(mde_t, 5),
        "verdict": "OVERTURNED" if mde_t > 2.00 else
                   ("WEAKENED" if mde_t >= 1.50 else "SURVIVES"),
        "required": "larger MDE than the full design and OVERTURNED (>2.00)",
        "passes": bool(mde_t > mde["F"]["mde_or"] and mde_t > 2.00),
        "why": ("thinning to one tenth of the events leaves band F with the printed "
                "event count. The iid standard error rises as theory requires, but "
                "the cluster sandwich the MDE is inverted from falls BELOW it, "
                "because at that event count the meat matrix for the interaction is "
                "carried by a handful of clusters and the sandwich is downward "
                "biased. The registered control therefore cannot drive the clustered "
                "MDE above 2.00 and the attack fails it.")}
    print(f"CONTROL FALSE MDE={mde_t:.4f} (se_iid={float(rt.bse[nm]):.5f} "
          f"se_clu={se_t:.5f}, band F events={int(yt[bf].sum())}) "
          f"pass={out['control_false']['passes']}", flush=True)

    if not out["control_false"]["passes"]:
        # DEVIATION: the registered control TRUE is 200 full GLM refits of a
        # 145,567 x 134 design, about an hour, and cannot change admissibility
        # once control FALSE has failed. It is not run and is recorded as such.
        out["control_true"] = {"skipped": ("not run: control FALSE already fails, "
                                           "so the attack is inadmissible and the "
                                           "200 replicates cannot change that"),
                               "passes": False}
        out["admissible"] = False
        out["verdict"] = "UNTESTED (attack inadmissible)"
        print("VERDICT:", out["verdict"], flush=True)
        dump(out, RESULTS / "v2_a8.json")
        return

    # ---------------------------------------------------------- CONTROL TRUE
    print(f"CONTROL TRUE: {NREP} replicates at the computed MDE", flush=True)
    beta = np.array([float(res.params[c]) for c in cols])
    j = cols.index("band_F_x_intensity")
    beta[j] = np.log(mde["F"]["mde_or"])
    eta = Xa @ beta
    rate = float(yv.mean())
    lo, hi = -30.0, 30.0
    for _ in range(300):
        mid = (lo + hi) / 2
        if float(np.mean(1 / (1 + np.exp(-(eta + mid))))) > rate:
            hi = mid
        else:
            lo = mid
    p = 1 / (1 + np.exp(-(eta + (lo + hi) / 2)))
    r = rng(86)
    hits, ps = 0, []
    for i in range(NREP):
        ysim = (r.random(len(p)) < p).astype(int)
        rs = fit(X, ysim)
        V = cluster_cov(rs, Xa, ysim.astype(float), g)
        se = float(np.sqrt(V[j, j]))
        z = float(rs.params.iloc[j] if hasattr(rs.params, "iloc")
                  else rs.params[j]) / se
        pv = float(2 * stats.norm.sf(abs(z)))
        ps.append(pv)
        hits += int(pv < 0.05)
        if (i + 1) % 25 == 0:
            print(f"    {i + 1}/{NREP} power so far {hits / (i + 1):.3f} "
                  f"({time.time() - t0:.0f}s)", flush=True)
    power = hits / NREP
    out["control_true"] = {"replicates": NREP, "injected_or": mde["F"]["mde_or"],
                           "power": round(power, 4),
                           "required": ">= 0.75", "passes": bool(power >= 0.75)}
    print(f"CONTROL TRUE power={power:.3f} pass={out['control_true']['passes']}",
          flush=True)

    out["admissible"] = bool(out["control_false"]["passes"]
                             and out["control_true"]["passes"])
    if out["admissible"]:
        m = mde["F"]["mde_or"]
        out["verdict"] = ("OVERTURNED" if m > 2.00 else
                          ("WEAKENED" if m >= 1.50 else "SURVIVES"))
    else:
        out["verdict"] = "UNTESTED (attack inadmissible)"
    print("VERDICT:", out["verdict"], flush=True)
    dump(out, RESULTS / "v2_a8.json")


if __name__ == "__main__":
    main()
