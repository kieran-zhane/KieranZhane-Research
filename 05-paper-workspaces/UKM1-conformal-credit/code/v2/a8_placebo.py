"""A8. WITHIN-REGIME PLACEBO for UK-M1 (orchestrator-mandated, not in the v2 register).

Question. Every regime boundary in this paper is ALSO a vintage displacement,
because assign_regime maps origination year to the regime label. If a vintage
boundary INSIDE the calm pre_gfc regime produces the same default-class coverage
collapse as the real regime boundaries, the mechanism is out-of-time vintage
displacement, not macroeconomic regime.

Design, mirroring the paper's own headline pipeline (run_multiregime_coverage.py)
exactly: HistGradientBoostingClassifier(random_state=0, max_iter=300), per-class
LAC thresholds, alpha 0.1 and 0.2.

  36m arm (primary, spill-free by the paper's own crisis start 200712):
    early block  = pre_gfc vintages 1999-2001 -> train 300k / calib 60k /
                   control 50k / exchangeable OOT 60k (machinery control)
    placebo OOT  = 60k from pre_gfc vintages 2002-2004 (NO regime boundary)
    real leg     = 60k from gfc (machinery power control: must show a collapse)
  60m arm (spill-guarded): early = 1999-2000, placebo OOT = 2002 vintages only,
    so every outcome window closes by 200710 < 200712.

Also a per-vintage decay curve at alpha=0.1 (test each origination year against
the same early-block calibration) to show WHERE coverage is lost: smoothly with
displacement, or at the regime boundary.

Decision rule adopted from UK-M2's registered A1 for cross-paper comparability:
T_placebo = cov_default(control) - cov_default(placebo OOT); compare against
D_min = the smallest real regime-boundary decay measured against the same
nominal design (batch A, A2 table: gfc 36m = 14.93pp vs control). tol =
2*hw(control) + 2*hw(placebo), Wilson half-widths.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, str(Path(__file__).parent))
from _common import (PAPER, SEED, FEATURES, load_panel, label_at,  # noqa: E402
                     observed_cutoff, per_class_qhat, cc_set, wilson, dump)
import metrics as mx  # noqa: E402

t0 = time.time()
df = load_panel()
print(f"panel {len(df):,} rows; regimes "
      f"{df['reg'].value_counts().to_dict()}", flush=True)

CRISIS_CAL_START = 200712     # the manuscript's own spill sentence (Section 5.1)


def hw(cov, n):
    lo, hi = wilson(int(round(cov * n)), n)
    return (hi - lo) / 2.0


def eval_cell(model, qk_by_alpha, d, name):
    p1 = model.predict_proba(d[FEATURES])[:, 1]
    P = np.column_stack([1.0 - p1, p1])
    y = d["y"].values
    out = {"n": int(len(d)), "n_def": int(y.sum()),
           "default_rate": float(y.mean()),
           "auc": mx.auc(p1, y),
           "max_default_period": int(pd.to_numeric(
               d.loc[y == 1, "default_period"], errors="coerce").max())
           if y.sum() else None}
    for alpha, qk in qk_by_alpha.items():
        S = cc_set(P, qk)
        cc = mx.group_coverage(S, y, y)
        cd = cc.get(1, {}).get("coverage")
        out[f"a{alpha}"] = {
            "cov_default": cd,
            "cov_nondefault": cc.get(0, {}).get("coverage"),
            "marginal": mx.marginal_coverage(S, y),
            "wilson_default": wilson(int(round(cd * y.sum())), int(y.sum()))
            if cd is not None else None}
    print(f"  cell {name:22} n={out['n']:>6,} n_def={out['n_def']:>5,} "
          f"covD@.1={out['a0.1']['cov_default']:.3f} "
          f"covD@.2={out['a0.2']['cov_default']:.3f} "
          f"maxDP={out['max_default_period']}", flush=True)
    return out


results = {"seed": SEED, "crisis_calendar_start": CRISIS_CAL_START, "arms": {}}

for H, early_hi, late_lo, late_hi, sizes in (
        (36, 200112, 200201, 200412, dict(train=300_000, calib=60_000,
                                          control=50_000, exch=60_000)),
        (60, 200012, 200201, 200212, dict(train=250_000, calib=50_000,
                                          control=50_000, exch=50_000))):
    cutoff = observed_cutoff(H)
    dh = df[df["date"] <= cutoff].copy()
    dh["y"] = label_at(dh, H)

    pre = dh[dh["reg"] == "pre_gfc"]
    early = pre[pre["date"] <= early_hi].sample(frac=1.0, random_state=SEED)
    late = pre[(pre["date"] >= late_lo) & (pre["date"] <= late_hi)]
    gfc = dh[dh["reg"] == "gfc"]

    i0 = 0
    blocks = {}
    for part in ("train", "calib", "control", "exch"):
        blocks[part] = early.iloc[i0:i0 + sizes[part]]
        i0 += sizes[part]
    placebo = late.sample(min(60_000, len(late)), random_state=SEED + 1)
    gfc_leg = gfc.sample(min(60_000, len(gfc)), random_state=SEED + 2)

    print(f"\n[H={H}m] early block {early_hi}: {len(early):,} rows "
          f"(rate {early['y'].mean():.3%}); late {late_lo}-{late_hi}: "
          f"{len(late):,} rows (rate {late['y'].mean():.3%})", flush=True)

    model = HistGradientBoostingClassifier(random_state=SEED, max_iter=300)
    model.fit(blocks["train"][FEATURES], blocks["train"]["y"])
    p1c = model.predict_proba(blocks["calib"][FEATURES])[:, 1]
    Pc = np.column_stack([1.0 - p1c, p1c])
    yc = blocks["calib"]["y"].values
    qk_by_alpha = {a: per_class_qhat(Pc, yc, a, score="lac")
                   for a in (0.1, 0.2)}

    arm = {"H": H, "early_max_date": early_hi,
           "late_span": [late_lo, late_hi],
           "n_blocks": {k: len(v) for k, v in blocks.items()},
           "cal_default_rate": float(yc.mean()), "cells": {}}
    for name, d in [("pre_control", blocks["control"]),
                    ("exchangeable_oot", blocks["exch"]),
                    ("placebo_vintage_oot", placebo),
                    ("real_gfc_boundary", gfc_leg)]:
        arm["cells"][name] = eval_cell(model, qk_by_alpha, d, name)

    # spill audit: fraction of calibration defaults with event in crisis calendar
    cal_def_dp = pd.to_numeric(
        blocks["calib"].loc[yc == 1, "default_period"], errors="coerce")
    arm["calib_defaults_in_crisis_calendar"] = float(
        (cal_def_dp >= CRISIS_CAL_START).mean())
    pl_def_dp = pd.to_numeric(
        placebo.loc[placebo["y"] == 1, "default_period"], errors="coerce")
    arm["placebo_defaults_in_crisis_calendar"] = float(
        (pl_def_dp >= CRISIS_CAL_START).mean())

    # T statistics at each alpha, with UK-M2's tolerance
    arm["T"] = {}
    for a in (0.1, 0.2):
        c = arm["cells"]
        ctrl, plc = c["pre_control"][f"a{a}"], c["placebo_vintage_oot"][f"a{a}"]
        exch, real = c["exchangeable_oot"][f"a{a}"], c["real_gfc_boundary"][f"a{a}"]
        tol = 2 * hw(ctrl["cov_default"], c["pre_control"]["n_def"]) + \
            2 * hw(plc["cov_default"], c["placebo_vintage_oot"]["n_def"])
        arm["T"][str(a)] = {
            "T_placebo_pp": 100 * (ctrl["cov_default"] - plc["cov_default"]),
            "T_exchangeable_pp": 100 * (ctrl["cov_default"] - exch["cov_default"]),
            "T_real_gfc_pp": 100 * (ctrl["cov_default"] - real["cov_default"]),
            "tol_pp": 100 * tol}
        print(f"  [a={a}] T_placebo={arm['T'][str(a)]['T_placebo_pp']:+.2f}pp "
              f"T_exch={arm['T'][str(a)]['T_exchangeable_pp']:+.2f}pp "
              f"T_real_gfc={arm['T'][str(a)]['T_real_gfc_pp']:+.2f}pp "
              f"tol={arm['T'][str(a)]['tol_pp']:.2f}pp", flush=True)

    # per-vintage decay curve at alpha 0.1 (36m arm only; 60m years truncate)
    if H == 36:
        used = set(blocks["train"].index) | set(blocks["calib"].index)
        curve = []
        for yr in range(1999, 2009):
            cell = dh[(dh["orig_year"] == yr) & (~dh.index.isin(used))]
            if len(cell) > 60_000:
                cell = cell.sample(60_000, random_state=SEED + 3)
            if cell["y"].sum() < 30:
                continue
            p1 = model.predict_proba(cell[FEATURES])[:, 1]
            P = np.column_stack([1.0 - p1, p1])
            S = cc_set(P, qk_by_alpha[0.1])
            y = cell["y"].values
            cd = mx.group_coverage(S, y, y).get(1, {}).get("coverage")
            curve.append({"orig_year": yr, "regime": str(cell["reg"].iloc[0]),
                          "n": int(len(cell)), "n_def": int(y.sum()),
                          "cov_default_a0.1": cd,
                          "wilson": wilson(int(round(cd * y.sum())), int(y.sum()))})
            print(f"  vintage {yr} ({curve[-1]['regime']:8}) n_def="
                  f"{curve[-1]['n_def']:>5,} covD={cd:.3f}", flush=True)
        arm["vintage_curve_a0.1"] = curve

    results["arms"][str(H)] = arm
    del dh

# batch A real-boundary reference (same headline design, calibrated on ALL pre_gfc)
results["reference_batchA_a2"] = {
    "control_36m": 0.918429003021148, "gfc_36m": 0.7691542288557214,
    "D_min_pp_36m_vs_control": 14.927477416542667,
    "control_60m": 0.9159212880143113, "gfc_60m": 0.7704643370033509,
    "D_min_pp_60m_vs_control": 14.545695101096035}

with open(PAPER / "results/placebo_within_regime.json", "w") as f:
    json.dump(results, f, indent=2, default=float)
dump("a8_placebo", results)
print(f"\nDONE in {round(time.time() - t0, 1)}s -> "
      f"results/placebo_within_regime.json", flush=True)
