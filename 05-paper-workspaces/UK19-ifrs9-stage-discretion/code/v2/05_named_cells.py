"""Descriptive supplement, NOT an adjudicated attack.

The register's part-one audit named, before any result was computed, four
directions in which the paper's Table 4 minimum is truncated: the unreported
min-quarter thresholds 18, 20 and 22; the untried upper three quarters of the
size distribution; the never-computed cross of S4 with a sample cut; and the
measured amortised-cost scope gap, never used as a restriction. Each is a single
pre-identified cell, so none carries the multiplicity that makes a grid minimum
uninformative. They are reported here as descriptive evidence.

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
codes, banks = pd.factorize(p.LEI_Code)
y = p.s2_share.to_numpy(float)
Q = {"S3": E.basis(full_design(p, MIX + QUALITY)),
     "S4": E.basis(full_design(p, MIX + QUALITY, nsa=True))}
Ti = p.groupby("LEI_Code").size()
bb = p.groupby("LEI_Code")["gca_tot"].median()
bsc = p.groupby("LEI_Code")["scope_ratio_oth_vs_cre"].median()
lei = p.LEI_Code.to_numpy()
rows = []


def cell(label, keep, spec):
    r_ = np.flatnonzero(np.isin(lei, keep))
    if len(r_) < 100:
        return
    res, k = E.resid_on_basis(Q[spec], y, r_)
    vc = E.vc_fast(codes[r_], res, k)
    rows.append({"cut": label, "spec": spec, "n_banks": vc["n_banks"],
                 "n_obs": vc["n_obs"], "style_share": vc["style_share"],
                 "sd_mu_pp": vc["sd_mu_pp"], "sd_eps_pp": vc["sd_eps_pp"],
                 "F": vc["F"]})


for spec in ("S3", "S4"):
    cell("full panel", Ti.index, spec)
    for t in (4, 16, 18, 20, 22):
        cell(f"T >= {t}", Ti.index[Ti >= t], spec)
    for q in (0.25, 0.50, 0.75, 0.90):
        cell(f"book >= p{int(100*q)} (EUR {bb.quantile(q):,.0f}m)",
             bb.index[bb >= bb.quantile(q)], spec)
    cell("book >= EUR 10bn (the paper's cut)", bb.index[bb >= 10000], spec)
    for q in (0.05, 0.10, 0.25):
        cell(f"scope purity >= p{int(100*q)} ({bsc.quantile(q):.4f})",
             bsc.index[bsc >= bsc.quantile(q)], spec)
    cell("T >= 16 and book >= p50", Ti.index[(Ti >= 16) & (bb >= bb.quantile(0.50))], spec)

df = pd.DataFrame(rows)
pd.set_option("display.width", 200)
print(df.to_string(index=False, float_format=lambda x: f"{x:.4f}"))
with open(os.path.join(HERE, "named_cells.json"), "w") as f:
    json.dump(df.to_dict("records"), f, indent=2, default=float)
print("wrote named_cells.json")
