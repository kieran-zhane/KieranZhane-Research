#!/usr/bin/env python3
"""A4 -- power of the regulatory-residual null that carries the paper's re-attribution.

Registered condition (A4), minimum detectable HR per 500 GBP/yr at 80 pct power:
  OVERTURNED if MDE HR > 1.50 (the abstract's "no hazard signal" is not licensed), or
             equivalently if power at theta = 0.5 is below 0.80.
  WEAKENED   if MDE HR in [1.30, 1.50].
  SURVIVES   if MDE HR < 1.30.
Controls: the residual series replaced by one of a tenth its variance must return
OVERTURNED in >= 95 pct of 2,000 repetitions; ten times its variance must return SURVIVES
in >= 95 pct. Each repetition is itself 10 grid points x 2,000 simulated panels, as
registered. The fits use `pois_fit_batch`, shown equal to the paper's own estimator to
7.4e-14 in `00b_validate_batch.py`.
"""
import json
import time

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

from common import SEED, load_census, pois_fit, pois_fit_batch, calibrate_intercept, PROC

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
print(f"residual SD {RES0.std(ddof=1):.4f} per 500 GBP/yr; momentum SD {MOM.std(ddof=1):.4f}; "
      f"corr(momentum, residual) = {np.corrcoef(MOM, RES0)[0,1]:+.4f}")


def power_curve(res, draws, gen):
    """Rejection rate of the residual term at alpha = 0.05, per grid point."""
    X = np.column_stack([ONE, MOM, res])
    out = {}
    for th in GRID:
        lin = B_MOM * MOM + th * B_MOM * gen
        mu = np.exp(LOGOFF + calibrate_intercept(LOGOFF, lin, NEV) + lin)
        Y = rng.poisson(mu, size=(draws, len(mu))).astype(float)
        f = pois_fit_batch(X, Y, LOGOFF)
        ok = f["converged"] & np.isfinite(f["p"][:, 2])
        out[th] = float(np.sum(ok & (f["p"][:, 2] < 0.05)) / draws)
    return out


def mde(pc):
    for th in GRID:
        if pc[th] >= 0.80:
            return th, float(np.exp(th * B_MOM))
    return None, float("inf")


def adjudicate(hr):
    return "OVERTURNED" if hr > 1.50 else ("WEAKENED" if hr >= 1.30 else "SURVIVES")


# ------------------------------------------------------------------ CONTROLS FIRST
REPS, DRAWS = 2000, 2000              # exactly as registered
print("\n" + "=" * 90)
print(f"A4 CONTROLS ({REPS} repetitions, each 10 grid points x {DRAWS} draws)")
print("=" * 90)
ctrl = {}
for tag, scale, want in [("OVERTURNED", 1.0 / np.sqrt(10.0), "OVERTURNED"),
                         ("SURVIVES", np.sqrt(10.0), "SURVIVES")]:
    r = RES0 * scale
    hrs, vs = [], []
    t0 = time.time()
    for i in range(REPS):
        th, hr = mde(power_curve(r, DRAWS, r))
        hrs.append(hr)
        vs.append(adjudicate(hr))
        if (i + 1) % 200 == 0:
            print(f"    {tag} rep {i+1}/{REPS}  running rate "
                  f"{np.mean([v == want for v in vs]):.3f}  ({time.time()-t0:.0f}s)", flush=True)
    rate = float(np.mean([v == want for v in vs]))
    fin = [h for h in hrs if np.isfinite(h)]
    ctrl[tag] = {"rate": rate, "reps": REPS, "draws_per_point": DRAWS,
                 "median_mde_hr": float(np.median(hrs)) if fin and len(fin) > REPS / 2 else None,
                 "n_no_grid_point_reaches_80pct": int(sum(1 for h in hrs if not np.isfinite(h))),
                 "counts": {v: int(vs.count(v)) for v in set(vs)},
                 "dgp": f"regulatory residual scaled by {scale:.4f} (variance x{scale**2:.2f})"}
    print(f"  control {tag:11s} variance x{scale**2:5.2f}  returns {want} in {rate:.1%} of "
          f"{REPS}  {ctrl[tag]['counts']}")

admissible = ctrl["OVERTURNED"]["rate"] >= 0.95 and ctrl["SURVIVES"]["rate"] >= 0.95
print(f"\n  A4 ADMISSIBLE: {admissible}")

# ------------------------------------------------------------------ REAL DATA
print("\n" + "=" * 90)
print("A4 ON THE REAL DESIGN (2,000 draws per grid point, as registered)")
print("=" * 90)
pc = power_curve(RES0, 2000, RES0)
th, hr = mde(pc)
for t_ in GRID:
    mark = "   <-- first point at 80%" if th == t_ else ""
    print(f"    theta {t_:.1f}  ->  true HR per 500 GBP/yr {np.exp(t_*B_MOM):7.3f}   "
          f"power {pc[t_]:.3f}{mark}")
v = adjudicate(hr)
print(f"\n  minimum detectable HR at 80 pct power: {hr:.3f} (theta = {th})")
print(f"  power at theta = 0.5 (the register's equivalent reading): {pc[0.5]:.3f} "
      f"-> below 0.80: {pc[0.5] < 0.80}")
print(f"  the paper's observed residual estimate: HR {np.exp(obs['beta'][2]):.3f} "
      f"({obs['lo'][2]:.3f}-{obs['hi'][2]:.3f}), p {obs['p'][2]:.3g}")
print(f"\nA4 VERDICT: {v}")

json.dump({"attack": "A4", "admissible": bool(admissible), "controls": ctrl, "verdict": v,
           "aux_r2": float(aux.rsquared), "beta_mom": B_MOM,
           "n_quarters": int(len(ce)), "n_events": int(NEV),
           "observed_residual_hr": float(np.exp(obs["beta"][2])),
           "observed_residual_ci": [float(obs["lo"][2]), float(obs["hi"][2])],
           "observed_residual_p": float(obs["p"][2]),
           "power_curve": {str(k): v2 for k, v2 in pc.items()},
           "mde_theta": th, "mde_hr": hr},
          open("a4_out.json", "w"), indent=1)
print("wrote a4_out.json")
