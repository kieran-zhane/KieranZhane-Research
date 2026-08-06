"""A7. "The tenure hypothesis is refuted". Target: section 6.5 / RESULTS P2.

The register makes the positive control the admissibility test: unless
private-rented-share x year can absorb a coefficient built to be pure tenure,
"it moves by 0.001" is not evidence about the real coefficient.
"""
import json
import os

import numpy as np
import pandas as pd

import _common as C
from _sweep import Cell

SEED = 0
NREP = 200
TARGET = 0.3436109224          # the paper's full-battery s.21 coefficient
Y = "accel_claims_per1000"

pos = C.possessions_frame()
tw = C.tenure_shares()
ten_raw = pd.read_csv(os.path.join(C.RAW, "ons_census2021_ts054_tenure_la.csv"))
cats = (ten_raw[["C2021_TENURE_9", "C2021_TENURE_9_NAME"]]
        .drop_duplicates().sort_values("C2021_TENURE_9"))
CATS = list(zip(cats["C2021_TENURE_9"], cats["C2021_TENURE_9_NAME"]))
print(f"  derived TS054 tenure regressors: {CATS}")

piv = (ten_raw.pivot_table(index="GEOGRAPHY_CODE",
                           columns="C2021_TENURE_9_NAME",
                           values="OBS_VALUE", aggfunc="sum"))
CODE_MAP = {"E08000038": "E08000016", "E08000039": "E08000019"}
piv.index = [CODE_MAP.get(i, i) for i in piv.index]
piv = piv.groupby(level=0).mean()
shares = {}
for code, name in CATS:
    shares[name] = (piv[name] / piv["Total: All households"] if
                    name != "Total: All households" else
                    piv[name] / piv[name].mean())

for name, s in shares.items():
    pos[f"share::{name}"] = pos["la_code"].map(s)
pos = pos.merge(tw[["private_rented_share", "social_rented_share"]],
                left_on="la_code", right_index=True, how="left")
d = pos.dropna(subset=[Y, C.X, "region", "imd_avg_score", "fp_rate_2019",
                       "private_rented_share"]).reset_index(drop=True)
yrs = sorted(d.year.unique())[1:]
for y_ in yrs:
    d[f"imd_x_{y_}"] = d["imd_avg_score"] * (d["year"] == y_)
    d[f"bfp_x_{y_}"] = d["fp_rate_2019"] * (d["year"] == y_)
    d[f"prs_x_{y_}"] = d["private_rented_share"] * (d["year"] == y_)
    for name in shares:
        d[f"t{name}_x_{y_}"] = d[f"share::{name}"] * (d["year"] == y_)
IMD_X = [f"imd_x_{y_}" for y_ in yrs]
BFP_X = [f"bfp_x_{y_}" for y_ in yrs]
PRS_X = [f"prs_x_{y_}" for y_ in yrs]
FE = ["la_code", "region_year"]
n = len(d)
print(f"  panel for A7: N = {n}, LAs = {d.la_code.nunique()}")

base = Cell(d, C.X, IMD_X + BFP_X, FE)
plus_prs = Cell(d, C.X, IMD_X + BFP_X + PRS_X, FE)
y_real = d[Y].to_numpy(float)
real_base = float(base.fit(y_real)["coef"])
real_prs = float(plus_prs.fit(y_real)["coef"])
print(f"  real: full battery {real_base:+.4f} -> + PRS x year "
      f"{real_prs:+.4f} (movement {abs(real_prs - real_base):.4f})")

# ---- calibrate the tenure-generated outcome -------------------------------
la_i = np.unique(d["la_code"].astype(str), return_inverse=True)[1]
yr_i = np.unique(d["year"].astype(str), return_inverse=True)[1]
PRSv = d["private_rented_share"].to_numpy(float)
years = d["year"].to_numpy()
kap = np.column_stack([PRSv * (years == y_) for y_ in yrs])
D_fe = np.hstack([np.eye(la_i.max() + 1)[la_i],
                  np.eye(yr_i.max() + 1)[yr_i][:, 1:]])
D_all = np.hstack([D_fe, kap])
cf, *_ = np.linalg.lstsq(D_all, y_real, rcond=None)
fe_part = D_fe @ cf[:D_fe.shape[1]]
ten_part = kap @ cf[D_fe.shape[1]:]
sigma = float(np.std(y_real - (fe_part + ten_part), ddof=1))
b_fe_only = float(base.fit(fe_part)["coef"])
b_ten_unit = float(base.fit(fe_part + ten_part)["coef"]) - b_fe_only
lam = (TARGET - b_fe_only) / b_ten_unit if b_ten_unit != 0 else np.nan
print(f"  calibration: sigma {sigma:.4f}; induced coefficient from the "
      f"tenure component at lambda = 1 is {b_ten_unit:+.4f}; "
      f"lambda* = {lam:.3f}")

rng = np.random.default_rng(SEED)
EPS = rng.normal(0.0, sigma, size=(n, NREP))
Y_TEN = (fe_part + lam * ten_part)[:, None] + EPS
b0 = base.fit(Y_TEN)["coef"]
b1 = plus_prs.fit(Y_TEN)["coef"]
mean_b0 = float(np.mean(b0))
move_syn = float(np.mean(np.abs(b1 - b0)))
calibrated = bool(abs(mean_b0 - TARGET) <= 0.02)
print(f"  synthetic tenure-generated outcome: induced coefficient "
      f"{mean_b0:+.4f} (target {TARGET:+.4f}, within 0.02 = {calibrated}); "
      f"adding PRS x year moves it by {move_syn:.4f}")

admissible = bool(move_syn >= 0.10)

# ---- positive control, claim TRUE: treatment-generated outcome ------------
x_real = d[C.X].to_numpy(float)
Y_TRT = (fe_part + TARGET * x_real)[:, None] + EPS
t0 = base.fit(Y_TRT)["coef"]
t1 = plus_prs.fit(Y_TRT)["coef"]
move_trt = float(np.mean(np.abs(t1 - t0)))
ctrl_true_passes = bool(move_trt < 0.02)
print(f"  control TRUE (treatment-generated outcome): induced coefficient "
      f"{np.mean(t0):+.4f}; PRS x year moves it by {move_trt:.4f} -> "
      f"passes = {ctrl_true_passes}")

# ---- derived grid of tenure regressors ------------------------------------
grid = {}
for name in shares:
    cols = [f"t{name}_x_{y_}" for y_ in yrs]
    if d[cols].std().max() < 1e-12:
        grid[name] = {"degenerate": True}
        continue
    cell = Cell(d, C.X, IMD_X + BFP_X + cols, FE)
    g_syn = cell.fit(Y_TEN)["coef"]
    g_real = float(cell.fit(y_real)["coef"])
    grid[name] = {"degenerate": False,
                  "synthetic_absorption": float(np.mean(np.abs(g_syn - b0))),
                  "real_movement": abs(g_real - real_base),
                  "real_coef_with_control": g_real}
    print(f"    {name} x year: absorbs synthetic by "
          f"{grid[name]['synthetic_absorption']:.4f}; moves the real "
          f"coefficient by {grid[name]['real_movement']:.4f}")

real_move = abs(real_prs - real_base)
if not admissible or not ctrl_true_passes:
    verdict = "UNTESTED (attack inadmissible)"
elif move_syn > 0.25 and real_move < 0.01:
    verdict = "SURVIVES (register labels this configuration both OVERTURNED and SURVIVES)"
else:
    verdict = "UNTESTED"
print(f"\n  A7: synthetic absorption {move_syn:.4f} (gate 0.10, "
      f"configuration threshold 0.25); real movement {real_move:.4f} "
      f"(threshold 0.01)")
print(f"  A7 VERDICT: {verdict}")

out = {"attack": "A7 the tenure hypothesis is refuted",
       "n": n, "sigma": sigma, "lambda_star": float(lam),
       "induced_coefficient_on_synthetic": mean_b0,
       "calibration_within_0.02": calibrated,
       "synthetic_absorption_by_prs_x_year": move_syn,
       "admissibility_gate_0.10_met": admissible,
       "positive_control_true_movement": move_trt,
       "positive_control_true_passes": ctrl_true_passes,
       "real_full_battery": real_base, "real_plus_prs": real_prs,
       "real_movement": real_move,
       "derived_tenure_grid": grid,
       "verdict": verdict}
json.dump(out, open(os.path.join(C.RESULTS, "v2_a7.json"), "w"), indent=1)
print("  written results/v2_a7.json")
