"""A6. "Delivery is strongly targeted, r = 0.70". Target: the abstract.

Candidate space enumerated from the raw MHCLG File 10 workbook: every IMD or
Scale summary it publishes, crossed with every delivery snapshot, rate and
count, Pearson and Spearman.
"""
import ast
import itertools
import json
import os

import numpy as np
import pandas as pd
from scipy import stats

import _common as C

SEED = 0
NDRAW = 200
QUINTILE_MEANS = [57.0, 76.5, 88.4, 119.0, 198.9]   # RESULTS section A

# reuse the pipeline's own boundary map rather than rewriting it
src = open(os.path.join(C.WS, "code", "02_clean.py")).read()
tree = ast.parse(src)
SUCCESSOR = next(ast.literal_eval(n.value) for n in tree.body
                 if isinstance(n, ast.Assign)
                 and getattr(n.targets[0], "id", "") == "SUCCESSOR")
print(f"  SUCCESSOR map reused from 02_clean.py: {len(SUCCESSOR)} entries")

panel = C.load_panel()
static = panel.groupby("la_code")[["imd_avg_score", "hh_census2021"]].first()
SNAPSHOTS = sorted(panel.loc[panel["cum_eco_dec"].notna(), "year"].unique())
print(f"  delivery snapshots: {SNAPSHOTS}")

# ---- IMD measures, derived from the workbook ------------------------------
xl = pd.ExcelFile(os.path.join(C.RAW, "imd2019_file10_la_summaries.xlsx"))
measures = {}
for sheet in xl.sheet_names:
    if sheet == "Notes":
        continue
    df = pd.read_excel(xl, sheet_name=sheet)
    code = [c for c in df.columns if "code" in c.lower()][0]
    df["la_code"] = df[code].map(lambda c: SUCCESSOR.get(c, c))
    for col in df.columns:
        if ("imd" in col.lower() or "scale" in col.lower()) and \
                pd.api.types.is_numeric_dtype(df[col]):
            s = df.groupby("la_code")[col].mean()   # the paper's own rule
            measures[f"{sheet}::{col.strip()}"] = s.reindex(static.index)
IMD_MEASURES = sorted(measures)
print(f"  IMD_MEASURES derived from File 10: {len(IMD_MEASURES)}")
for m in IMD_MEASURES:
    print(f"    {m}")

ref = static["imd_avg_score"]
ORIENT = {}
for m in IMD_MEASURES:
    v = measures[m]
    ok = v.notna() & ref.notna()
    ORIENT[m] = float(np.sign(np.corrcoef(v[ok], ref[ok])[0, 1]))
print(f"  orientation flips applied: "
      f"{sum(1 for v in ORIENT.values() if v < 0)} of {len(ORIENT)}")

INTENSITY = ["cum_eco_per1000", "cum_eco_dec"]
METHODS = ["pearson", "spearman"]
CELLS = list(itertools.product(IMD_MEASURES, SNAPSHOTS, INTENSITY, METHODS))
print(f"  cells: {len(IMD_MEASURES)} x {len(SNAPSHOTS)} x {len(INTENSITY)} "
      f"x {len(METHODS)} = {len(CELLS)}")

DELIV = {(y, i): panel[panel.year == y].set_index("la_code")[i]
         .reindex(static.index)
         for y in SNAPSHOTS for i in INTENSITY}


def corr(a, b, method):
    ok = pd.notna(a) & pd.notna(b)
    if ok.sum() < 10:
        return np.nan
    if method == "pearson":
        return float(np.corrcoef(a[ok], b[ok])[0, 1])
    return float(stats.spearmanr(a[ok], b[ok]).statistic)


def sweep(meas_map, deliv_map):
    rows = []
    for m, y, i, meth in CELLS:
        v = meas_map[m] * ORIENT[m]
        r = corr(v.to_numpy(float), deliv_map[(y, i)].to_numpy(float), meth)
        rows.append({"measure": m, "snapshot": int(y), "intensity": i,
                     "method": meth, "r": r})
    return pd.DataFrame(rows)


# ==========================================================================
# Positive controls
# ==========================================================================
rng = np.random.default_rng(SEED)
idx = static.index.to_numpy()
maxes = []
for _ in range(NDRAW):
    perm = rng.permutation(len(idx))
    pm = {m: pd.Series(measures[m].to_numpy()[perm], index=idx)
          for m in IMD_MEASURES}
    s = sweep(pm, DELIV)
    maxes.append(float(s.loc[s.intensity == "cum_eco_per1000", "r"].abs().max()))
maxes = np.array(maxes)
ctrl_false = {"n_draws": NDRAW, "mean_max_abs_r": float(maxes.mean()),
              "share_draws_all_cells_below_0.30": float((maxes < 0.30).mean())}
ctrl_false["passes"] = bool(ctrl_false["share_draws_all_cells_below_0.30"] >= 0.95)
print(f"\n  A6 control FALSE (permuted IMD, {NDRAW} draws): mean max |r| "
      f"{maxes.mean():.3f}; share of draws with every rate cell below 0.30 = "
      f"{ctrl_false['share_draws_all_cells_below_0.30']:.3f} -> "
      f"passes = {ctrl_false['passes']}")

q = pd.qcut(ref, 5, labels=False)
synth = {}
rng2 = np.random.default_rng(SEED)
for y in SNAPSHOTS:
    real = DELIV[(y, "cum_eco_per1000")]
    resid_sd = float(real.groupby(q).transform(lambda s: s - s.mean()).std())
    base = pd.Series([QUINTILE_MEANS[int(k)] for k in q], index=idx)
    scale = base.mean() / np.mean(QUINTILE_MEANS)
    sv = base + rng2.normal(0.0, resid_sd / max(scale, 1e-9), size=len(idx))
    synth[(y, "cum_eco_per1000")] = sv
    synth[(y, "cum_eco_dec")] = sv * static["hh_census2021"] / 1000.0
s_true = sweep(measures, synth)
rate_true = s_true[s_true.intensity == "cum_eco_per1000"]
NAMED7 = [m for m in IMD_MEASURES if "Rank of" not in m and
          "Rank of" not in m.split("::")[1]]
NO_SCALE = [m for m in NAMED7 if "scale" not in m.lower()]
ctrl_true = {"min_abs_r": float(rate_true["r"].abs().min()),
             "max_abs_r": float(rate_true["r"].abs().max()),
             "worst_cell": rate_true.loc[rate_true["r"].abs().idxmin(),
                                         "measure"],
             "min_abs_r_seven_named_summaries": float(
                 rate_true[rate_true.measure.isin(NAMED7)]["r"].abs().min()),
             "min_abs_r_excluding_scale_measures": float(
                 rate_true[rate_true.measure.isin(NO_SCALE)]["r"].abs().min()),
             "seven_named_summaries": NAMED7}
ctrl_true["passes"] = bool(ctrl_true["min_abs_r"] >= 0.50)
print(f"  A6 control TRUE (synthetic quintile gradient): min |r| over rate "
      f"cells {ctrl_true['min_abs_r']:.3f} -> passes = {ctrl_true['passes']}")

admissible = bool(ctrl_false["passes"] and ctrl_true["passes"])
print(f"  A6 controls -> admissible = {admissible}")

# ==========================================================================
# Real sweep
# ==========================================================================
real = sweep(measures, DELIV)
rate = real[real.intensity == "cum_eco_per1000"].copy()
count = real[real.intensity == "cum_eco_dec"].copy()
lo = rate.loc[rate["r"].abs().idxmin()]
hi = rate.loc[rate["r"].abs().idxmax()]
min_abs = float(rate["r"].abs().min())
n_below30 = int((rate["r"].abs() < 0.30).sum())
n_flip = int((rate["r"] < 0).sum())
print(f"\n  REAL: {len(rate)} rate-based cells; min |r| = {min_abs:.3f} at "
      f"{lo['measure']} / {lo['snapshot']} / {lo['method']}; max |r| = "
      f"{abs(hi['r']):.3f} at {hi['measure']} / {hi['snapshot']} / "
      f"{hi['method']}")
print(f"    rate cells with |r| < 0.30: {n_below30}; sign reversals: {n_flip}")
print(f"    count-based cells (reported separately): min |r| "
      f"{count['r'].abs().min():.3f}, max |r| {count['r'].abs().max():.3f}")

paper = rate[(rate.measure.str.endswith("IMD - Average score")) &
             (rate.snapshot == 2021) & (rate.method == "pearson")]
if len(paper):
    print(f"    reproduction of the paper's cell (average score, Dec 2021, "
          f"Pearson): r = {float(paper.iloc[0]['r']):.4f}")

if admissible:
    verdict = ("OVERTURNED" if (n_below30 > 0 or n_flip > 0) else
               "WEAKENED" if min_abs < 0.50 else "SURVIVES")
else:
    verdict = "UNTESTED (attack inadmissible)"
print(f"    A6 VERDICT: {verdict}")

out = {"attack": "A6 delivery is strongly targeted r = 0.70",
       "imd_measures": IMD_MEASURES, "snapshots": [int(y) for y in SNAPSHOTS],
       "orientation_flips": {k: v for k, v in ORIENT.items() if v < 0},
       "n_cells": len(CELLS),
       "positive_control_false": ctrl_false,
       "positive_control_true": ctrl_true,
       "admissible": admissible,
       "rate_min_abs_r": min_abs,
       "rate_min_cell": {k: (lo[k].item() if isinstance(lo[k], np.generic)
                             else lo[k]) for k in lo.index},
       "rate_max_abs_r": float(abs(hi["r"])),
       "rate_max_cell": {k: (hi[k].item() if isinstance(hi[k], np.generic)
                             else hi[k]) for k in hi.index},
       "n_rate_cells_below_0.30": n_below30,
       "n_rate_cells_sign_reversed": n_flip,
       "count_min_abs_r": float(count["r"].abs().min()),
       "count_max_abs_r": float(count["r"].abs().max()),
       "paper_cell_r": (float(paper.iloc[0]["r"]) if len(paper) else None),
       "verdict": verdict}
json.dump(out, open(os.path.join(C.RESULTS, "v2_a6.json"), "w"), indent=1)
real.to_csv(os.path.join(C.RESULTS, "v2_a6_cells.csv"), index=False)
print("  written results/v2_a6.json")
