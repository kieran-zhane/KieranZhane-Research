#!/usr/bin/env python3
"""A2 -- the composition/frailty covariate is a deterministic function of the offset.

Registered condition (A2):
  OVERTURNED if BOTH (a) the free log(N_soq) placebo attains AIC <= 93.3 (composition
             model's 91.3 + 2.0) AND (b) >= 50 pct of the 37 derived baselines return
             interaction p < 0.05.
  WEAKENED   if exactly one of (a)/(b) holds, or if (iii) returns interaction p > 0.05.
  SURVIVES   only if the placebo is worse than 91.3 by more than 2.0 AIC AND fewer than
             20 pct of the 37 baselines reach interaction p < 0.05.
In the control worlds the absolute AIC 91.3 is replaced by that world's own composition
model AIC (the +2.0 rule is unchanged); on the real data the two coincide.
"""
import json

import numpy as np
import pandas as pd

from common import SEED, load_census, pois_fit, calibrate_intercept, RAW

rng = np.random.default_rng(SEED)
d0 = load_census()
# The paper's own fit() drops rows with a missing term. `entrant_share_soq` is undefined at
# 2016Q1 (entrant_pool_soq is the 2015Q4 shift), so section 6.4's AIC 91.3 is computed on 39
# quarters, not 40. Every A2 model is therefore run on that same frame, without which the
# placebo AICs would not be comparable to the 91.3 the condition is written against.
d = d0[d0["entrant_share_soq"].notna()].reset_index(drop=True)
print(f"A2 estimation frame: {len(d)} quarters ({d['quarter'].min()}..{d['quarter'].max()}), "
      f"{int(d['failures_domestic'].sum())} events "
      f"(dropped {len(d0)-len(d)} quarter with undefined entrant share, "
      f"{int(d0['failures_domestic'].sum() - d['failures_domestic'].sum())} events)")
N = d["active_suppliers_soq"].to_numpy(float)
LOGOFF = np.log(N)
SQ = d["squeeze_500"].to_numpy(float)
CAP = d["cap_in_force"].to_numpy(float)
SHARE = d["entrant_share_soq"].to_numpy(float)          # the paper's covariate
ONE = np.ones(len(d))

# --- (ii) baselines derived from the raw Ofgem census, not listed
act = pd.read_csv(RAW / "ofgem_active_domestic_suppliers.csv")
act.columns = ["label", "gas_only", "elec_only", "dual", "total"]
BASELINES = sorted(act["total"].unique().tolist())
print(f"derived baselines b: {len(BASELINES)} distinct Total values, {min(BASELINES)}-{max(BASELINES)}"
      f"  (the pipeline's own 40 is member #{BASELINES.index(40)+1})")


def pool(b):
    return np.maximum(0.0, N - b) / N * 10.0


# --- (iii) cohort-content comparator: cumulative ENTRIES only, no exit subtraction
ent = d["entries"].fillna(0.0).to_numpy(float)
cum_ent = np.concatenate([[0.0], np.cumsum(ent)[:-1]])   # start-of-quarter, look-ahead-free
COHORT = cum_ent / N * 10.0


def additive_aic(y, c):
    X = np.column_stack([ONE, SQ, CAP, c])
    return pois_fit(X, y, LOGOFF, want_se=False)["aic"]


def interaction_p(y, c):
    if np.std(c) == 0:
        return np.nan, np.nan
    X = np.column_stack([ONE, SQ, c, CAP, SQ * c])
    f = pois_fit(X, y, LOGOFF)
    if not f["converged"]:
        return np.nan, np.nan
    with np.errstate(over="ignore"):
        return float(f["p"][4]), float(np.exp(np.clip(f["beta"][4], -50, 50)))


def run_attack(y, comp):
    """comp = that world's composition covariate. Returns verdict + detail."""
    aic_comp = additive_aic(y, comp)
    aic_logN = additive_aic(y, np.log(N))
    aic_inv = additive_aic(y, -40.0 / N)
    sig, ps = 0, {}
    for b in BASELINES:
        p, _ = interaction_p(y, pool(b))
        ps[b] = p
        if p == p and p < 0.05:
            sig += 1
    frac = sig / len(BASELINES)
    p_coh, _ = interaction_p(y, COHORT)
    a = aic_logN <= aic_comp + 2.0
    b_ = frac >= 0.50
    if a and b_:
        v = "OVERTURNED"
    elif (not a) and frac < 0.20:
        v = "SURVIVES"
    else:
        v = "WEAKENED"
    if v == "SURVIVES" and (p_coh != p_coh or p_coh > 0.05):
        v = "WEAKENED"
    return v, {"aic_comp": aic_comp, "aic_logN": aic_logN, "aic_inv40": aic_inv,
               "cond_a": bool(a), "frac_sig": frac, "n_sig": sig, "p_cohort": p_coh,
               "baseline_p": ps}


# ------------------------------------------------------------------ CONTROLS FIRST
B = 2000
print("\n" + "=" * 90)
print("A2 CONTROLS (run before any real-data adjudication)")
print("=" * 90)

# calibration coefficients taken from the paper's own fits
b1_m2a = float(np.log(2.7299))                       # M2a squeeze
fi = pois_fit(np.column_stack([ONE, SQ, SHARE, CAP, SQ * SHARE]),
              d["failures_domestic"].to_numpy(float), LOGOFF)
b1_int, b2_int = float(fi["beta"][1]), float(fi["beta"][2])
print(f"  calibration: M2a margin beta {b1_m2a:+.4f}; interaction-model margin {b1_int:+.4f}, "
      f"share {b2_int:+.4f}; registered b3 = log(1.651) = {np.log(1.651):+.4f}")

ctrl = {}
# OVERTURNED control: exposure-elasticity misspecification, NO cohort structure
lin = b1_m2a * SQ + 0.5 * LOGOFF
mu_o = np.exp(LOGOFF + calibrate_intercept(LOGOFF, lin, 51.0) + lin)
vs = []
for i in range(B):
    y = rng.poisson(mu_o).astype(float)
    vs.append(run_attack(y, SHARE)[0])
rate_o = float(np.mean([v == "OVERTURNED" for v in vs]))
ctrl["OVERTURNED"] = {"rate": rate_o, "draws": B,
                      "counts": {v: int(vs.count(v)) for v in set(vs)},
                      "dgp": "log mu = log N + b0 + 1.0043*margin + 0.5*log N, no cohort"}
print(f"  control OVERTURNED  returns OVERTURNED in {rate_o:.1%} of {B}  "
      f"breakdown={ctrl['OVERTURNED']['counts']}")

# SURVIVES control: genuine frailty, marginal preserved, association with N destroyed
b3 = float(np.log(1.651))
vs = []
for i in range(B):
    f = rng.permutation(SHARE)
    lin = b1_int * SQ + b2_int * f + b3 * SQ * f
    mu = np.exp(LOGOFF + calibrate_intercept(LOGOFF, lin, 51.0) + lin)
    y = rng.poisson(mu).astype(float)
    vs.append(run_attack(y, f)[0])
rate_s = float(np.mean([v == "SURVIVES" for v in vs]))
ctrl["SURVIVES"] = {"rate": rate_s, "draws": B,
                    "counts": {v: int(vs.count(v)) for v in set(vs)},
                    "dgp": "permuted frailty f, b3 = log(1.651)"}
print(f"  control SURVIVES    returns SURVIVES   in {rate_s:.1%} of {B}  "
      f"breakdown={ctrl['SURVIVES']['counts']}")

admissible = rate_o >= 0.95 and rate_s >= 0.95
print(f"\n  A2 ADMISSIBLE: {admissible}")

# ------------------------------------------------------------------ REAL DATA
print("\n" + "=" * 90)
print("A2 ON THE REAL DATA")
print("=" * 90)
y = d["failures_domestic"].to_numpy(float)
v, det = run_attack(y, SHARE)
print(f"  (i)  additive AIC: composition (paper) {det['aic_comp']:.3f} | free log(N_soq) placebo "
      f"{det['aic_logN']:.3f} | -40/N placebo {det['aic_inv40']:.3f}")
print(f"       condition (a) placebo AIC <= {det['aic_comp']+2.0:.3f}: {det['cond_a']}")
pi, hi = interaction_p(y, np.log(N))
pv, hv = interaction_p(y, -40.0 / N)
print(f"       interaction with log(N_soq): HR {hi:.3f} p {pi:.3g} | with -40/N: HR {hv:.3f} p {pv:.3g}")
print(f"  (ii) baselines with interaction p < 0.05: {det['n_sig']}/{len(BASELINES)} = "
      f"{det['frac_sig']:.1%}  -> condition (b) (>=50%): {det['frac_sig']>=0.50}")
ok = {b: p for b, p in det["baseline_p"].items() if p == p and p < 0.05}
bad = {b: p for b, p in det["baseline_p"].items() if not (p == p and p < 0.05)}
print(f"       WINNING baselines (p<0.05): {sorted(ok)}")
print(f"       LOSING  baselines: {sorted(bad)}")
print(f"       paper's own b=40: p = {det['baseline_p'][40]:.3g}")
print(f"  (iii) cohort-content comparator (cumulative entries/N): interaction p = {det['p_cohort']:.3g}"
      f"  -> > 0.05: {not (det['p_cohort']==det['p_cohort'] and det['p_cohort']<=0.05)}")
print(f"\nA2 VERDICT: {v}")

json.dump({"attack": "A2", "admissible": bool(admissible), "controls": ctrl, "verdict": v,
           "detail": {k: (v2 if k != "baseline_p" else {str(a): b for a, b in v2.items()})
                      for k, v2 in det.items()},
           "n_baselines": len(BASELINES)},
          open("a2_out.json", "w"), indent=1)
print("wrote a2_out.json")
