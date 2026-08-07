"""A5 CONTROL-T diagnostic: which registered clause fails on the misses.

Changes no criterion; reruns the same seeded control and records the clause
that each replicate breaches.
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import a5_run as A  # noqa: E402

rng = np.random.default_rng(1)
rows = []
for rep in range(A.NREP):
    d = A.synth_cc(rng, 0.20)
    v, m, ci, gap, gci = A.run_attack(d, seed=1000 + rep)[:5]
    rows.append({"rep": rep, "verdict": v, "resid": m, "resid_ci": list(ci),
                 "gap": gap, "gap_ci": list(gci)})

miss = [r for r in rows
        if not (r["verdict"] == "SURVIVES" and r["resid"] >= 15.0
                and not (r["resid_ci"][0] <= 0 <= r["resid_ci"][1]))]
why = {"resid_lt_15": 0, "resid_ci_covers_0": 0, "gap_lt_10": 0,
       "gap_ci_covers_0": 0, "resid_lt_10": 0}
for r in miss:
    if r["resid"] < 15.0:
        why["resid_lt_15"] += 1
    if r["resid"] < 10.0:
        why["resid_lt_10"] += 1
    if r["resid_ci"][0] <= 0 <= r["resid_ci"][1]:
        why["resid_ci_covers_0"] += 1
    if r["gap"] < 10.0:
        why["gap_lt_10"] += 1
    if r["gap_ci"][0] <= 0 <= r["gap_ci"][1]:
        why["gap_ci_covers_0"] += 1
print(f"misses {len(miss)}/{A.NREP}; breach counts {why}")
print("median gap", round(float(np.median([r['gap'] for r in rows])), 2),
      "median resid", round(float(np.median([r['resid'] for r in rows])), 2))
out = {"misses": len(miss), "nrep": A.NREP, "breach_counts": why,
       "median_gap_pp": float(np.median([r["gap"] for r in rows])),
       "median_resid_pp": float(np.median([r["resid"] for r in rows])),
       "miss_rows": miss}
with open(os.path.join(A.V.RESULTS, "v2_a5_ctrlT_diag.json"), "w") as fh:
    json.dump(out, fh, indent=2, default=str)
print("wrote v2_a5_ctrlT_diag.json")
