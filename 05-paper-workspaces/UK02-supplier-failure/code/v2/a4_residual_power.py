#!/usr/bin/env python3
"""A4 -- power of the regulatory-residual null that carries the paper's re-attribution.

Registered condition (A4), minimum detectable HR per 500 GBP/yr at 80 pct power:
  OVERTURNED if MDE HR > 1.50 (the abstract's "no hazard signal" is not licensed).
  WEAKENED   if MDE HR in [1.30, 1.50].
  SURVIVES   if MDE HR < 1.30.
Controls: residual variance /10 must return MDE > 1.50; x10 must return MDE < 1.30.
"""
import json

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

from common import SEED, load_census, pois_fit, calibrate_intercept, PROC

rng = np.random.default_rng(SEED)
d = load_census()

# --- reproduce the paper's own auxiliary regression (06_redteam_analysis.py R8b)
cap_era = d[d["cap_in_force"] == 1].copy()
mp = pd.read_csv(PROC / "monthly_panel.csv")
mp["month"] = pd.PeriodIndex(mp["month"], freq="M")
mp["quarter"] = mp["month"].dt.asfreq("Q")
tq = mp.groupby("quarter")[["trail6_cost_gbp", "trail12_cost_gbp"]].mean().reset_index()
ce = cap_era.merge(tq, on="quarter", how="left").dropna(
    subset=["cap_wholesale_gbp", "trail6_cost_gbp", "active_suppliers_soq"]).copy()
aux = smf.ols("cap_wholesale_gbp ~ trail6_cost_gbp", data=ce).fit()
ce["allow_resid_500"] = aux.resid / 500.0
print(f"auxiliary regression allowance ~ trailing-6m cost: R2 = {aux.rsquared:.3f} "
      f"(RESULTS.md: 0.513); cap-era quarters {len(ce)}, events {int(ce['failures_domestic'].sum())}")

LOGOFF = np.log(ce["active_suppliers_soq"].to_numpy(float))
MOM = ce["mom6_500"].to_numpy(float)
RES0 = ce["allow_resid_500"].to_numpy(float)
YOBS = ce["failures_domestic"].to_numpy(float)
NEV = float(YOBS.sum())
ONE = np.ones(len(ce))

obs = pois_fit(np.column_stack([ONE, MOM, RES0]), YOBS, LOGOFF)
B_MOM = float(obs["beta"][1])
print(f"observed joint model: momentum HR {np.exp(B_MOM):.3f} p {obs['p'][1]:.3g} | "
      f"regulatory residual HR {np.exp(obs['beta'][2]):.3f} "
      f"({obs['lo'][2]:.3f}-{obs['hi'][2]:.3f}) p {obs['p'][2]:.3g}   "
      f"(RESULTS.md: 6.160 and 0.895, p = 0.70)")
GRID = [round(0.1 * i, 1) for i in range(1, 11)]      # derived as deciles of B_MOM
print(f"effect grid (deciles of the momentum coefficient): theta x {B_MOM:.4f}; "
      f"HR range {np.exp(GRID[0]*B_MOM):.3f} to {np.exp(GRID[-1]*B_MOM):.3f}")


def power_curve(res, draws, gen):
    """Rejection rate of the residual term at alpha=0.05, per grid point."""
    out = {}
    for th in GRID:
        b_res = th * B_MOM
        lin = B_MOM * MOM + b_res * gen
        mu = np.exp(LOGOFF + calibrate_intercept(LOGOFF, lin, NEV) + lin)
        rej = 0
        for _ in range(draws):
            y = rng.poisson(mu).astype(float)
            f = pois_fit(np.column_stack([ONE, MOM, res]), y, LOGOFF)
            if f["converged"] and np.isfinite(f["p"][2]) and f["p"][2] < 0.05:
                rej += 1
        out[th] = rej / draws
    return out


def mde(pc):
    for th in GRID:
        if pc[th] >= 0.80:
            return th, float(np.exp(th * B_MOM))
    return None, float("inf")


def adjudicate(hr):
    return "OVERTURNED" if hr > 1.50 else ("WEAKENED" if hr >= 1.30 else "SURVIVES")


# ------------------------------------------------------------------ CONTROLS FIRST
# DEVIATION (recorded): the register asks for 2,000 repetitions of the whole MDE
# computation, each itself 2,000 draws x 10 grid points = 4e7 fits per control. The closest
# faithful version keeps the statistic and the thresholds unchanged and characterises its
# repetition-to-repetition distribution with REPS repetitions of DRAWS draws per grid point.
REPS, DRAWS = 200, 500
print("\n" + "=" * 90)
print(f"A4 CONTROLS ({REPS} repetitions x {DRAWS} draws per grid point)")
print("=" * 90)
ctrl = {}
for tag, scale, want in [("OVERTURNED", 1.0 / np.sqrt(10.0), "OVERTURNED"),
                         ("SURVIVES", np.sqrt(10.0), "SURVIVES")]:
    r = RES0 * scale
    hrs, vs = [], []
    for _ in range(REPS):
        pc = power_curve(r, DRAWS, r)
        th, hr = mde(pc)
        hrs.append(hr)
        vs.append(adjudicate(hr))
    rate = float(np.mean([v == want for v in vs]))
    ctrl[tag] = {"rate": rate, "reps": REPS, "draws_per_point": DRAWS,
                 "median_mde_hr": float(np.median(hrs)),
                 "counts": {v: int(vs.count(v)) for v in set(vs)},
                 "dgp": f"regulatory residual scaled by {scale:.4f} (variance x{scale**2:.2f})"}
    print(f"  control {tag:11s} variance x{scale**2:5.2f}  median MDE HR "
          f"{np.median(hrs):.3f}  returns {want} in {rate:.1%} of {REPS}  "
          f"{ctrl[tag]['counts']}")

admissible = ctrl["OVERTURNED"]["rate"] >= 0.95 and ctrl["SURVIVES"]["rate"] >= 0.95
print(f"\n  A4 ADMISSIBLE: {admissible}")

# ------------------------------------------------------------------ REAL DATA
print("\n" + "=" * 90)
print("A4 ON THE REAL DESIGN (2,000 draws per grid point, as registered)")
print("=" * 90)
pc = power_curve(RES0, 2000, RES0)
for th in GRID:
    print(f"    theta {th:.1f}  ->  true HR per 500 GBP/yr {np.exp(th*B_MOM):7.3f}   "
          f"power {pc[th]:.3f}{'   <-- first point at 80%' if pc[th] >= 0.80 and mde(pc)[0] == th else ''}")
th, hr = mde(pc)
v = adjudicate(hr)
print(f"\n  minimum detectable HR at 80 pct power: {hr:.3f} (theta = {th})")
print(f"  power at theta = 0.5 (the register's equivalent reading): {pc[0.5]:.3f} "
      f"-> below 0.80: {pc[0.5] < 0.80}")
print(f"  the paper's observed residual estimate: HR {np.exp(obs['beta'][2]):.3f} "
      f"({obs['lo'][2]:.3f}-{obs['hi'][2]:.3f}), p {obs['p'][2]:.3g}")
print(f"\nA4 VERDICT: {v}")

json.dump({"attack": "A4", "admissible": bool(admissible), "controls": ctrl, "verdict": v,
           "aux_r2": float(aux.rsquared), "beta_mom": B_MOM,
           "observed_residual_hr": float(np.exp(obs["beta"][2])),
           "observed_residual_ci": [float(obs["lo"][2]), float(obs["hi"][2])],
           "observed_residual_p": float(obs["p"][2]),
           "power_curve": {str(k): v2 for k, v2 in pc.items()},
           "mde_theta": th, "mde_hr": hr},
          open("a4_out.json", "w"), indent=1)
print("wrote a4_out.json")
