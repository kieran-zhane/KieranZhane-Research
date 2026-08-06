#!/usr/bin/env python3
"""00_validate_fitter.py -- prove the fast fitter reproduces the paper's own estimates.

Cross-checks pois_fit against statsmodels smf.glm(...).fit(cov_type='HC0') on the four
specifications whose numbers appear in RESULTS.md and the abstract, and re-derives the
structural fact Part 2 of the attack register rests on.
"""
import numpy as np
import pandas as pd

from common import load_census, design, pois_fit, sm_fit, RAW

d = load_census()
print(f"census rows 2016Q1-2025Q4: {len(d)}; events {int(d['failures_domestic'].sum())}")

SPECS = [
    ("M2a SOQ (abstract 2.73)", "failures_domestic ~ squeeze_500 + cap_in_force",
     ["squeeze_500", "cap_in_force"], "active_suppliers_soq", d),
    ("M2a EOQ", "failures_domestic ~ squeeze_500 + cap_in_force",
     ["squeeze_500", "cap_in_force"], "active_suppliers", d),
    ("M2a+composition SOQ (AIC 91.3)",
     "failures_domestic ~ squeeze_500 + cap_in_force + entrant_share_soq",
     ["squeeze_500", "cap_in_force", "entrant_share_soq"], "active_suppliers_soq", d),
    ("mom6 only SOQ (AIC 100.5)", "failures_domestic ~ mom6_500",
     ["mom6_500"], "active_suppliers_soq", d),
]
maxdiff = 0.0
for name, formula, cols, off, data in SPECS:
    res, dd = sm_fit(formula, data, off)
    fast = pois_fit(design(dd, cols), dd["failures_domestic"].to_numpy(float),
                    np.log(dd[off].to_numpy(float)))
    hr_sm = float(np.exp(res.params[cols[0]]))
    hr_fa = float(np.exp(fast["beta"][1]))
    p_sm = float(res.pvalues[cols[0]])
    p_fa = float(fast["p"][1])
    dif = max(abs(hr_sm - hr_fa), abs(res.aic - fast["aic"]), abs(p_sm - p_fa))
    maxdiff = max(maxdiff, dif)
    print(f"  {name:36s} HR {hr_sm:8.4f}/{hr_fa:8.4f}  p {p_sm:.4g}/{p_fa:.4g}  "
          f"AIC {res.aic:8.3f}/{fast['aic']:8.3f}   maxabsdiff {dif:.2e}")
print(f"MAX ABS DIFFERENCE statsmodels vs fast fitter: {maxdiff:.3e}")
assert maxdiff < 1e-6, "fast fitter does not reproduce the paper's estimator"

# interaction model (abstract 1.2e-4)
res, dd = sm_fit("failures_domestic ~ squeeze_500 * entrant_share_soq + cap_in_force",
                 d, "active_suppliers_soq")
print("\ninteraction model, paper's spec (SOQ):")
for t in res.params.index:
    if t != "Intercept":
        print(f"    {t:38s} HR {np.exp(res.params[t]):7.3f}  p {res.pvalues[t]:.4g}")
print(f"    AIC {res.aic:.3f}")

# --- register Part 2: entrant_pool == max(0, N - 40)?
raw = pd.read_csv(RAW / "census_quarterly.csv") if False else d
dev1 = (raw["entrant_pool"] - np.maximum(0.0, raw["active_suppliers"] - 40)).abs().max()
dev2 = (raw["entrant_pool_soq"] - np.maximum(0.0, raw["active_suppliers_soq"] - 40)).abs().max()
print(f"\nregister Part 2 re-derived: max|entrant_pool - max(0,N-40)|      = {dev1:.10f}")
print(f"                            max|entrant_pool_soq - max(0,Nsoq-40)| = {dev2:.10f}")
print(f"   quarters with entrant_pool_soq == 0: "
      f"{int((raw['entrant_pool_soq'] == 0).sum())} of {len(raw)}")
act = pd.read_csv(RAW / "ofgem_active_domestic_suppliers.csv")
act.columns = ["label", "gas_only", "elec_only", "dual", "total"]
print(f"   distinct Total values in raw Ofgem census: {act['total'].nunique()} "
      f"(range {act['total'].min()}-{act['total'].max()})")
