#!/usr/bin/env python3
"""A1 -- the abstract's comparative claim on the paper's own AIC criterion.

Registered condition (attacks/ATTACK-REGISTER-V2.md A1):
  OVERTURNED if min AIC over pure price-level covariates <= AIC(cap_squeeze_gbp) on the
             primary cell (SOQ, full sample, matched parameter count).
  WEAKENED   if 0 < dAIC <= 2.0 on the primary cell, or if either condition holds on the
             cap-era cell.
  SURVIVES   only if cap_squeeze_gbp beats every pure price-level covariate by > 2.0 AIC
             in all four cells.
Controls, 2000 draws each, must return the stated verdict in >= 95 per cent of draws.
"""
import json

import numpy as np

from common import SEED, load_census, design, pois_fit, calibrate_intercept, zscore

rng = np.random.default_rng(SEED)
d = load_census()

# ---- covariate space, discovered from the pipeline's own constructed families ----
LEVEL = ["gas_gbp_mwh", "elec_gbp_mwh", "market_wholesale_cost_gbp",
         "spark_central_gbp_mwh", "cap_wholesale_gbp"]
BACKWARD = ["momentum_gap6_gbp", "momentum_gap12_gbp"]
MARGIN = "cap_squeeze_gbp"
PURE_LEVEL = ["gas_gbp_mwh", "elec_gbp_mwh", "market_wholesale_cost_gbp"]  # no allowance
COVS = LEVEL + BACKWARD + [MARGIN]

# the pipeline's own NaN convention: allowance and margin are 0 before the cap
w = d.copy()
w["cap_wholesale_gbp"] = w["cap_wholesale_gbp"].fillna(0.0)
w[MARGIN] = w[MARGIN].fillna(0.0)
assert w[COVS].notna().all().all(), "unexpected NaN in the A1 covariate space"
Z = {c: zscore(w[c].to_numpy(float)) for c in COVS}

CELLS = []
for off in ["active_suppliers_soq", "active_suppliers"]:
    for samp in ["full", "cap_era"]:
        m = np.ones(len(w), bool) if samp == "full" else (w["cap_in_force"] == 1).to_numpy()
        CELLS.append((off, samp, m))
PRIMARY = ("active_suppliers_soq", "full")


def race(y, cell, with_dummy):
    """Return {cov: aic} for one cell, all covariates at identical parameter count.

    DEVIATION (recorded): on the cap-era cells `cap_in_force` is identically 1, so the
    registered "dummy in every model" panel is a singular design there (duplicate of the
    intercept). The closest faithful version omits the constant column; parameter counts
    remain matched WITHIN the cell, which is what the condition requires.
    """
    off, samp, m = cell
    logoff = np.log(w.loc[m, off].to_numpy(float))
    yy = y[m]
    dcol = w.loc[m, "cap_in_force"].to_numpy(float)
    extra = [dcol] if (with_dummy and dcol.std() > 0) else []
    out = {}
    for c in COVS:
        X = np.column_stack([np.ones(m.sum()), Z[c][m]] + extra)
        out[c] = pois_fit(X, yy, logoff, want_se=False)["aic"]
    return out


def verdict(y):
    """Mechanical adjudication of A1 exactly as registered. Returns (v, detail)."""
    res = {}
    for wd in (True, False):
        for cell in CELLS:
            res[(cell[0], cell[1], wd)] = race(y, cell, wd)
    worst = "SURVIVES"
    for wd in (True, False):
        a = res[(PRIMARY[0], PRIMARY[1], wd)]
        dmin = min(a[c] for c in PURE_LEVEL) - a[MARGIN]
        c_era = res[(PRIMARY[0], "cap_era", wd)]
        d_era = min(c_era[c] for c in PURE_LEVEL) - c_era[MARGIN]
        if dmin <= 0.0:
            v = "OVERTURNED"
        elif dmin <= 2.0 or d_era <= 0.0:
            v = "WEAKENED"
        else:
            v = "SURVIVES"
        if v == "SURVIVES":
            for cell in CELLS:  # SURVIVES needs > 2.0 in ALL four cells
                aa = res[(cell[0], cell[1], wd)]
                if min(aa[c] for c in PURE_LEVEL) - aa[MARGIN] <= 2.0:
                    v = "WEAKENED"
                    break
        order = {"OVERTURNED": 0, "WEAKENED": 1, "SURVIVES": 2}
        if order[v] < order[worst]:
            worst = v
    return worst, res


# ------------------------------------------------------------------ CONTROLS FIRST
def sim_counts(cov, n_draws):
    """Poisson panels, observed SOQ offsets, log hazard linear in standardised `cov`,
    coefficient taken from the observed single-covariate fit, calibrated to 51 events."""
    logoff = np.log(w["active_suppliers_soq"].to_numpy(float))
    yobs = w["failures_domestic"].to_numpy(float)
    X = np.column_stack([np.ones(len(w)), Z[cov]])
    b = pois_fit(X, yobs, logoff, want_se=False)["beta"][1]
    lin = b * Z[cov]
    b0 = calibrate_intercept(logoff, lin, 51.0)
    mu = np.exp(logoff + b0 + lin)
    return rng.poisson(mu, size=(n_draws, len(mu))).astype(float), b


B = 2000
print("=" * 90)
print("A1 CONTROLS (run before any real-data adjudication)")
print("=" * 90)
ctrl = {}
for tag, cov, want in [("OVERTURNED", "market_wholesale_cost_gbp", "OVERTURNED"),
                       ("SURVIVES", MARGIN, "SURVIVES")]:
    Y, b = sim_counts(cov, B)
    vs = [verdict(Y[i])[0] for i in range(B)]
    rate = float(np.mean([v == want for v in vs]))
    counts = {v: int(sum(1 for x in vs if x == v)) for v in set(vs)}
    ctrl[tag] = {"dgp_covariate": cov, "dgp_beta": float(b), "target": want,
                 "rate": rate, "counts": counts, "draws": B}
    print(f"  control {tag:11s} DGP={cov:28s} beta={b:+.4f}  "
          f"returns {want} in {rate:.1%} of {B}  breakdown={counts}")

admissible = ctrl["OVERTURNED"]["rate"] >= 0.95 and ctrl["SURVIVES"]["rate"] >= 0.95
print(f"\n  A1 ADMISSIBLE: {admissible}")

# ------------------------------------------------------------------ REAL DATA
print("\n" + "=" * 90)
print("A1 ON THE REAL DATA (winning and losing cell printed beside every number)")
print("=" * 90)
yreal = w["failures_domestic"].to_numpy(float)
v_real, res_real = verdict(yreal)
table = {}
for wd in (True, False):
    lab = "with cap-in-force dummy in EVERY model" if wd else "with the dummy in NONE"
    print(f"\n--- panel: {lab} (parameter count {'3' if wd else '2'} everywhere)")
    for cell in CELLS:
        a = res_real[(cell[0], cell[1], wd)]
        best_level = min(PURE_LEVEL, key=lambda c: a[c])
        best_any = min(a, key=lambda c: a[c])
        dA = a[best_level] - a[MARGIN]
        key = f"{cell[0]}|{cell[1]}|dummy={wd}"
        table[key] = {"aic": {c: round(a[c], 3) for c in COVS},
                      "best_pure_level": best_level, "delta_aic_level_minus_margin": round(dA, 3),
                      "argmin_overall": best_any, "n": int(cell[2].sum())}
        print(f"  [{cell[0]:20s} {cell[1]:7s} n={cell[2].sum():2d}]  AIC margin={a[MARGIN]:7.2f} | "
              f"best pure level={best_level:26s} {a[best_level]:7.2f} | dAIC={dA:+7.2f} | "
              f"overall argmin={best_any} ({a[best_any]:.2f})")
print(f"\nA1 VERDICT (registered rule, worse of the two matched-parameter panels): {v_real}")

hr = {}
logoff = np.log(w["active_suppliers_soq"].to_numpy(float))
for c in COVS:
    X = np.column_stack([np.ones(len(w)), Z[c], w["cap_in_force"].to_numpy(float)])
    f = pois_fit(X, yreal, logoff)
    hr[c] = {"hr_per_sd": round(float(np.exp(f["beta"][1])), 4), "p": float(f["p"][1]),
             "aic": round(f["aic"], 3)}
print("\nprimary cell, per-SD hazard ratios (dummy panel):")
for c, v in sorted(hr.items(), key=lambda kv: kv[1]["aic"]):
    print(f"    {c:28s} HR/SD {v['hr_per_sd']:8.3f}  p {v['p']:.3g}  AIC {v['aic']:7.2f}")

json.dump({"attack": "A1", "admissible": bool(admissible), "controls": ctrl,
           "verdict": v_real, "cells": table, "primary_cell_hr_per_sd": hr},
          open("a1_out.json", "w"), indent=1)
print("\nwrote a1_out.json")
