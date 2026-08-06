"""Register item U3, a repair rather than an attack: the split-half correlations
for the restricted samples were never recomputed under the corrected per-half
estimator, yet the abstract quotes 0.257 for the binding 93-bank cut.

Deterministic, SEED = 0.
"""

import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E  # noqa: E402
import v2common as V  # noqa: E402
from a1lib import full_design  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
p = V.load_panel()
MIX, QUALITY = V.control_blocks(p)
PERIODS = sorted(p.Period.unique())
MID = PERIODS[len(PERIODS) // 2]
codes, banks = pd.factorize(p.LEI_Code)
y = p.s2_share.to_numpy(float)
h1r = np.flatnonzero(p.Period.to_numpy() < MID)
h2r = np.flatnonzero(p.Period.to_numpy() >= MID)
Qh = {("S3", 1): E.basis(full_design(p.iloc[h1r], MIX + QUALITY)),
      ("S3", 2): E.basis(full_design(p.iloc[h2r], MIX + QUALITY)),
      ("S4", 1): E.basis(full_design(p.iloc[h1r], MIX + QUALITY, nsa=True)),
      ("S4", 2): E.basis(full_design(p.iloc[h2r], MIX + QUALITY, nsa=True))}
c1, c2 = codes[h1r], codes[h2r]
Ti = p.groupby("LEI_Code").size()
bb = p.groupby("LEI_Code")["gca_tot"].median()
rows = []


def sh(keep, spec, label):
    m = np.isin(banks, keep)
    k1, k2 = np.flatnonzero(m[c1]), np.flatnonzero(m[c2])
    r1, _ = E.resid_on_basis(Qh[(spec, 1)], y[h1r], k1)
    r2, _ = E.resid_on_basis(Qh[(spec, 2)], y[h2r], k2)
    m1, o1, _ = E.bank_means(c1[k1], r1, 3)
    m2, o2, _ = E.bank_means(c2[k2], r2, 3)
    ok = o1 & o2
    rows.append({"sample": label, "spec": spec, "n_banks": int(ok.sum()),
                 "pearson_r": E.pearson(m1[ok], m2[ok])})


for spec in ("S3", "S4"):
    sh(Ti.index, spec, "full panel")
    for t in (16, 18, 20, 22):
        sh(Ti.index[Ti >= t], spec, f"T >= {t}")
    sh(bb.index[bb >= 10000], spec, "book >= EUR 10bn")
    sh(bb.index[(bb >= 10000) & (Ti >= 16)], spec, "book >= EUR 10bn and T >= 16")

df = pd.DataFrame(rows)
print(df.to_string(index=False, float_format=lambda x: f"{x:.4f}"))
print("\nthe abstract and conclusion quote 0.257 for the 93-bank cut, which is the "
      "pooled-first-stage figure the paper documents as carrying a look-ahead leak")
with open(os.path.join(HERE, "repairs.json"), "w") as f:
    json.dump(df.to_dict("records"), f, indent=2, default=float)
print("wrote repairs.json")
