"""UK-17 envelope check, step 0: independent rebuild of the primary cell.

Reproduces the abstract-carrying statistic WITHOUT importing common.py,
02_headline.py, 03_attack.py, 9x_redteam_fixes.py or code/v2. The Poisson GLM
is fitted here by a hand-written IRLS loop on numpy alone, so agreement with
the paper's recorded 9,090.907 / 24.6807 per cent is a genuine independent
reproduction of the arithmetic, not a re-run of the same functions.

Primary specification, restated from the paper:
  outcome DRO_NSA; fit 2015-01..2024-03 with 2020-03..2021-05 removed;
  log link, linear trend in months since 2015-01, eleven month dummies,
  log working days, steps at 2021-06, 2023-02, 2023-10, announcement
  indicator for 2024-03; evaluate 2024-04..2025-03.

Point excess and per cent excess are deterministic (no bootstrap needed):
  excess = sum(actual) - sum(exp(X_post beta_hat)).
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parents[2]
PROC = BASE / "data" / "processed"
RESULTS = BASE / "results"

RECORDED_EXCESS = 9090.907034103577          # results/headline.json headline_surviving
RECORDED_PCT = 24.68068656535285

ew = pd.read_csv(PROC / "monthly_ew.csv")
ew["period_m"] = pd.PeriodIndex(ew["period_m"], freq="M")
ew = ew.sort_values("period_m").reset_index(drop=True)

T0 = pd.Period("2015-01", "M")
FIT_A, FIT_B = pd.Period("2015-01", "M"), pd.Period("2024-03", "M")
COV_A, COV_B = pd.Period("2020-03", "M"), pd.Period("2021-05", "M")
POST_A, POST_B = pd.Period("2024-04", "M"), pd.Period("2025-03", "M")
STEPS = {"step_2021_06": pd.Period("2021-06", "M"),
         "step_2023_02": pd.Period("2023-02", "M"),
         "step_2023_10": pd.Period("2023-10", "M")}

p = ew["period_m"]
X = pd.DataFrame(index=ew.index)
X["const"] = 1.0
X["t"] = [(q - T0).n for q in p]
for k in range(2, 13):
    X[f"m{k:02d}"] = (p.dt.month == k).astype(float)
X["log_wd"] = np.log(ew["working_days"].to_numpy(dtype=float))
for nm, d in STEPS.items():
    X[nm] = (p >= d).astype(float)
X["announce_2024_03"] = (p == pd.Period("2024-03", "M")).astype(float)

y = ew["DRO_NSA"].to_numpy(dtype=float)
fit = ((p >= FIT_A) & (p <= FIT_B) & ~((p >= COV_A) & (p <= COV_B))
       & ew["DRO_NSA"].notna()).to_numpy()
post = ((p >= POST_A) & (p <= POST_B)).to_numpy()

Xf = X.loc[fit].to_numpy(dtype=float)
yf = y[fit]
n, k = Xf.shape

# ---- Poisson IRLS, numpy only -------------------------------------------
beta = np.zeros(k)
beta[0] = np.log(yf.mean())
for it in range(200):
    eta = Xf @ beta
    mu = np.exp(eta)
    W = mu                                   # Poisson working weights
    z = eta + (yf - mu) / mu                 # working response
    XtW = Xf.T * W
    beta_new = np.linalg.solve(XtW @ Xf, XtW @ z)
    if np.max(np.abs(beta_new - beta)) < 1e-12:
        beta = beta_new
        break
    beta = beta_new
n_iter = it + 1

mu_fit = np.exp(Xf @ beta)
pearson = (yf - mu_fit) / np.sqrt(mu_fit)
phi = float((pearson ** 2).sum() / (n - k))

cf = float(np.exp(X.loc[post].to_numpy(dtype=float) @ beta).sum())
actual = float(y[post].sum())
excess = actual - cf
pct = 100.0 * (actual / cf - 1.0)

print("independent primary-cell rebuild (numpy IRLS, no paper code imported)")
print(f"  n_fit {n}  params {k}  IRLS iterations {n_iter}  phi {phi:.4f}")
print(f"  actual 2024-04..2025-03      : {actual:,.1f}")
print(f"  counterfactual (point)       : {cf:,.4f}")
print(f"  excess orders                : {excess:,.4f}   recorded {RECORDED_EXCESS:,.4f}")
print(f"  per cent above counterfactual: {pct:.6f}       recorded {RECORDED_PCT:.6f}")
d_ex = abs(excess - RECORDED_EXCESS)
d_pc = abs(pct - RECORDED_PCT)
print(f"  |diff| excess {d_ex:.6g}  |diff| pct {d_pc:.6g}")
ok = d_ex < 0.05 and d_pc < 0.0005
print(f"  MATCH: {ok}")

out = {"n_fit": n, "n_params": k, "phi": phi, "actual": actual,
       "counterfactual_point": cf, "excess_point": excess,
       "pct_excess_point": pct, "recorded_excess": RECORDED_EXCESS,
       "recorded_pct": RECORDED_PCT, "abs_diff_excess": d_ex,
       "abs_diff_pct": d_pc, "match": bool(ok),
       "method": "pure-numpy Poisson IRLS; no paper module imported"}
(RESULTS / "envelope").mkdir(exist_ok=True)
(RESULTS / "envelope" / "e0_primary_rebuild.json").write_text(
    json.dumps(out, indent=2))
print(f"written: {RESULTS / 'envelope' / 'e0_primary_rebuild.json'}")
