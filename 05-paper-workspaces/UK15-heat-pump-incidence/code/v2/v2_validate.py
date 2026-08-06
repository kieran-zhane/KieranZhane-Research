#!/usr/bin/env python3
"""v2_validate.py - machinery check before any attack is run.

1. boot_draws must reproduce the paper's published headline exactly.
2. poisson_expected must reproduce the paper's own seven standardised indices
   (statsmodels GLM) to four decimal places.
"""
from __future__ import annotations

import json

import numpy as np

from v2common import (RES, boot_draws, load_frame, standardised_index)

f = load_frame()
pt, dr = boot_draws(f["installs"], f["households"], f["imd_rank"])
lo, hi = np.percentile(dr, [2.5, 97.5])
se = float(np.std(dr, ddof=1))
print(f"headline C_IMD  {pt:+.4f} [{lo:+.4f}, {hi:+.4f}] se={se:.4f} "
      f"mde={2.802 * se:.4f}   published +0.0173 [-0.0005, +0.0357] "
      f"se=0.0091 mde=0.0255")

fv = f[f["median_price"].notna()].copy()
pub = json.load(open(RES / "attack.json"))["attack_B_gas_rurality"][
    "indirect_standardisation"]
rows = []
for k, v in pub.items():
    d = fv if k.startswith("value") else f
    rank = "median_price" if k.startswith("value") else "imd_rank"
    got = standardised_index(d, "installs", "households", rank,
                             tuple(v["covariates"]))
    rows.append((k, v["C_standardised"]["ci"], got["C"], got["lsoas"],
                 v["lsoas"]))
    print(f"{k:26s} published {v['C_standardised']['ci']:+.4f}  "
          f"v2 {got['C']:+.4f}  lsoas {got['lsoas']} vs {v['lsoas']}")
mx = max(abs(a - b) for _, a, b, _, _ in rows)
print(f"max |published - v2| over the paper's 7 standardisations: {mx:.4f}")
