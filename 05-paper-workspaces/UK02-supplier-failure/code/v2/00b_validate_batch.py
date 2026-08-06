#!/usr/bin/env python3
"""00b_validate_batch.py -- prove `pois_fit_batch` equals `pois_fit` fit for fit.

A4's controls are 2,000 repetitions of a computation that is itself 10 grid points x 2,000
draws. At the scalar fitter's 157 us per fit that is 3.5 hours per control. The batched
fitter is the same IRLS and the same HC0 sandwich, evaluated over many y-vectors at once.
This script shows the two agree on the A4 design itself, on 4,000 simulated count vectors.
"""
import time

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

from common import SEED, load_census, pois_fit, pois_fit_batch, calibrate_intercept, PROC

rng = np.random.default_rng(SEED)
d = load_census()
cap_era = d[d["cap_in_force"] == 1].copy()
mp = pd.read_csv(PROC / "monthly_panel.csv")
mp["month"] = pd.PeriodIndex(mp["month"], freq="M")
mp["quarter"] = mp["month"].dt.asfreq("Q")
tq = mp.groupby("quarter")[["trail6_cost_gbp", "trail12_cost_gbp"]].mean().reset_index()
ce = cap_era.merge(tq, on="quarter", how="left").dropna(
    subset=["cap_wholesale_gbp", "trail6_cost_gbp", "active_suppliers_soq"]).copy()
aux = smf.ols("cap_wholesale_gbp ~ trail6_cost_gbp", data=ce).fit()
ce["allow_resid_500"] = aux.resid / 500.0

LOGOFF = np.log(ce["active_suppliers_soq"].to_numpy(float))
X = np.column_stack([np.ones(len(ce)), ce["mom6_500"].to_numpy(float),
                     ce["allow_resid_500"].to_numpy(float)])
YOBS = ce["failures_domestic"].to_numpy(float)

# a spread of worlds: null, weak and strong residual effect
b_mom = float(pois_fit(X, YOBS, LOGOFF)["beta"][1])
mx = {"p_res": 0.0, "beta_res": 0.0, "aic": 0.0, "se_res": 0.0}
NB = 1000
t0 = time.time()
for th in (0.0, 0.3, 0.7, 1.0):
    lin = b_mom * X[:, 1] + th * b_mom * X[:, 2]
    mu = np.exp(LOGOFF + calibrate_intercept(LOGOFF, lin, float(YOBS.sum())) + lin)
    Y = rng.poisson(mu, size=(NB, len(mu))).astype(float)
    fb = pois_fit_batch(X, Y, LOGOFF)
    for i in range(NB):
        fs = pois_fit(X, Y[i], LOGOFF)
        mx["beta_res"] = max(mx["beta_res"], abs(fs["beta"][2] - fb["beta"][i, 2]))
        mx["se_res"] = max(mx["se_res"], abs(fs["se"][2] - fb["se"][i, 2]))
        mx["p_res"] = max(mx["p_res"], abs(fs["p"][2] - fb["p"][i, 2]))
        mx["aic"] = max(mx["aic"], abs(fs["aic"] - fb["aic"][i]))
print(f"compared {4 * NB} fits on the A4 design in {time.time() - t0:.1f}s")
for k, v in mx.items():
    print(f"  max abs diff {k:9s} {v:.3e}")
worst = max(mx.values())
print(f"MAX ABS DIFFERENCE scalar vs batched: {worst:.3e}")
assert worst < 1e-8, "batched fitter does not reproduce the scalar fitter"

# and the p<0.05 decision, which is what A4 actually counts
dis = 0
for th in (0.0, 0.5, 1.0):
    lin = b_mom * X[:, 1] + th * b_mom * X[:, 2]
    mu = np.exp(LOGOFF + calibrate_intercept(LOGOFF, lin, float(YOBS.sum())) + lin)
    Y = rng.poisson(mu, size=(NB, len(mu))).astype(float)
    fb = pois_fit_batch(X, Y, LOGOFF)
    for i in range(NB):
        fs = pois_fit(X, Y[i], LOGOFF)
        a = bool(fs["converged"] and np.isfinite(fs["p"][2]) and fs["p"][2] < 0.05)
        b = bool(fb["converged"][i] and np.isfinite(fb["p"][i, 2]) and fb["p"][i, 2] < 0.05)
        dis += int(a != b)
print(f"rejection decisions disagreeing over {3 * NB} fits: {dis}")
assert dis == 0

t0 = time.time()
Y = rng.poisson(np.exp(LOGOFF + calibrate_intercept(LOGOFF, 0 * LOGOFF, 43.0)),
                size=(20000, len(LOGOFF))).astype(float)
pois_fit_batch(X, Y, LOGOFF)
print(f"batched throughput: {(time.time() - t0) / 20000 * 1e6:.2f} us per fit")
