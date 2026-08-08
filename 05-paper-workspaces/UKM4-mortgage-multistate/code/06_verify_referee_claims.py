"""Adversarial verification of the three most damaging referee claims against UK-M4.

R3-1  the borrower-assistance trigger is unpopulated before 2014 and the deferral
      trigger before 2016, so the 'composition inversion' is an instrument change.
R1-1  in the calibration era the forbearance state has a degenerate one-month
      sojourn, so the headline is a covariate-support/extrapolation failure.
R2-3  the models have no discriminative power (AUC ~ 0.5) on the transitions the
      paper is about.
R1-3  transition-specific calibration already fails in the held-out calm control,
      so the out-of-regime deterioration is smaller than the paper implies.
R1-2  'all three families reproduce this pattern' is false for the sign flip
      (the quoted claim is withdrawn from the manuscript).
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

PANEL = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/ukm4_parts_v3/panel.parquet")
RES = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research/05-paper-workspaces/UKM4-mortgage-multistate/results")

# ---- R3-1: first calendar year each trigger is populated ---------------------
print("=" * 78)
print("R3-1  first appearance of each FORB_MOD trigger, by calendar year")
pf = pq.ParquetFile(PANEL)
rows = []
for b in pf.iter_batches(batch_size=3_000_000,
                         columns=["month", "from_state", "from_fsrc"]):
    d = b.to_pandas()
    d = d[d["from_state"] == 3]
    if not len(d):
        continue
    d["yr"] = (d["month"] // 100).astype(int)
    d["mod"] = (d["from_fsrc"] & 1) > 0
    d["ast"] = (d["from_fsrc"] & 2) > 0
    d["dfr"] = (d["from_fsrc"] & 4) > 0
    rows.append(d.groupby("yr")[["mod", "ast", "dfr"]].sum())
by_yr = pd.concat(rows).groupby(level=0).sum().astype(int)
print(by_yr.to_string())
for c, lab in (("mod", "modification"), ("ast", "assistance"), ("dfr", "deferral")):
    nz = by_yr.index[by_yr[c] > 0]
    print(f"  {lab:13}: first year with any = {nz.min() if len(nz) else 'NEVER'}")

# ---- R1-1: sojourn distribution of state 3 in the calm era -------------------
print("=" * 78)
print("R1-1  duration-in-state distribution for FORB_MOD, calm era vs later")
dur = {"calm_pre": [], "covid": [], "rate_shock": []}
for b in pf.iter_batches(batch_size=3_000_000,
                         columns=["from_state", "duration", "regime"]):
    d = b.to_pandas()
    d = d[d["from_state"] == 3]
    for r in dur:
        s = d.loc[d["regime"] == r, "duration"]
        if len(s):
            dur[r].append(s.to_numpy())
for r, parts in dur.items():
    if not parts:
        print(f"  {r:11}: no rows")
        continue
    a = np.concatenate(parts)
    print(f"  {r:11}: n={len(a):>7,}  max={a.max():>4}  mean={a.mean():.2f}  "
          f"share duration==1: {(a == 1).mean():.4f}  p95={np.percentile(a, 95):.0f}")

# ---- R2-3 / R1-3 / R1-2: read straight off the committed JSON ---------------
cal = json.loads((RES / "calibration_by_regime.json").read_text())
g = cal["models"]["gbm"]
print("=" * 78)
print("R2-3  AUC on the transitions the paper is about (GBM)")
for key in ("3->0", "2->3", "2->5", "2->0", "0->1"):
    line = f"  {key:6}"
    for r in ("calm_control", "gfc", "post_gfc", "covid", "rate_shock", "post"):
        e = g.get(r, {}).get(key)
        line += f"  {r[:9]}={('%.3f' % e['auc']) if e and 'auc' in e else '  -  '}"
    print(line)

print("=" * 78)
print("R1-3  ICI in the held-out CALM CONTROL vs each regime (GBM): is the")
print("      out-of-regime failure actually a deterioration?")
for key in ("0->1", "2->0", "2->5", "3->0", "2->3"):
    base = g.get("calm_control", {}).get(key, {}).get("ici")
    line = f"  {key:6} calm={('%.4f' % base) if base is not None else '  n.a.'}   deltas:"
    for r in ("gfc", "post_gfc", "covid", "rate_shock"):
        e = g.get(r, {}).get(key)
        if e and e.get("ici") is not None and base is not None:
            line += f"  {r[:9]}={e['ici'] - base:+.4f}"
        else:
            line += f"  {r[:9]}=   n.a."
    print(line)

print("=" * 78)
print("R1-2  sign of (mean_pred - freq) on 2->5, ALL THREE families")
print("      (paper claims all three show under-predict then over-predict)")
for m in ("mnl_hazard", "gbm", "mlp_hazard"):
    line = f"  {m:12}"
    for r in ("calm_control", "gfc", "post_gfc", "covid", "rate_shock", "post"):
        e = cal["models"][m].get(r, {}).get("2->5")
        line += f"  {r[:9]}={(e['mean_pred'] - e['freq']):+.4f}" if e else f"  {r[:9]}=  -  "
    print(line)
print("      (positive = OVER-predicts. A sign flip requires negative then positive.)")

# ---- R2-4: training-cell size for the headline transition -------------------
print("=" * 78)
print("R2-4  calm TRAINING rows with from_state==3 (the headline cell)")
n3 = 0
for b in pf.iter_batches(batch_size=3_000_000,
                         columns=["loan_id", "from_state", "to_state", "regime"]):
    d = b.to_pandas()
    d = d[(d["regime"] == "calm_pre") & (d["to_state"] <= 5) & (d["from_state"] == 3)]
    if len(d):
        h = pd.util.hash_pandas_object(d["loan_id"], index=False).to_numpy() % np.uint64(5)
        n3 += int((h != 0).sum())
print(f"  calm-era person-months in state 3 available to TRAINING: {n3:,}")
