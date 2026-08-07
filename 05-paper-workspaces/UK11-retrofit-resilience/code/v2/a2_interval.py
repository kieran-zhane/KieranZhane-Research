"""A2. The headline null and its interval. Target: the abstract.

The claim under test was written in Rev 4 as a "precise null". That
description is WITHDRAWN in Rev 5: it is accurate of the single published
cell and not of the family this file enumerates. The label below therefore
names the cell, not the withdrawn description.

Registered space, enumerated from the panel's own columns:
  PRE_DETERMINED = {region, imd_avg_score, hh_census2021}
  CONTROL_SETS   = non-empty subsets                             7
  TREATMENTS     = columns starting cum_eco or eco_flow          (see note)
  YEARS          = LILEE years                                   6
  WINDOWS        = (a, b) with b - a >= 3                        6
  WEIGHTS        = unweighted, hh_census2021                     2

Both positive controls are built and run BEFORE the real-data sweep.
"""
import itertools
import json
import os

import numpy as np
import pandas as pd

import _common as C
from _sweep import Cell

SEED = 0
SIGMA = 1.0344
NREP = 200
BAND_FLOOR = 0.87
WEAK = 0.60

panel = C.load_panel()
lil = panel[(panel.year >= 2019) & (panel.year <= 2024)].copy()
lil = lil[lil.metric == "LILEE"].copy()
lil["region_year"] = lil["region"].astype(str) + "_" + lil["year"].astype(str)

# ---- derived candidate space ---------------------------------------------
PRE_DETERMINED = [c for c in panel.columns
                  if c in {"region", "imd_avg_score", "hh_census2021"}]
CONTROL_SETS = [s for r in range(1, len(PRE_DETERMINED) + 1)
                for s in itertools.combinations(sorted(PRE_DETERMINED), r)]
RAW_TREATMENTS = [c for c in panel.columns
                  if c.startswith("cum_eco") or c.startswith("eco_flow")]
YEARS = sorted(lil.year.unique())
WINDOWS = [(a, b) for a in YEARS for b in YEARS if b - a >= 3]
WEIGHTS = [None, "hh_census2021"]

# Harmonise every treatment to the claim's unit: 100 measures per 1,000
# households. Rate columns divide by 100; count columns convert with the
# panel's own denominator first. The count columns then coincide exactly
# with their rate counterparts (verified below), so the harmonised set has
# three distinct regressors, which is the cardinality the register states.
harm = {}
for t in RAW_TREATMENTS:
    if t.endswith("per1000") or t.endswith("per1000_lag"):
        harm[t] = lil[t].to_numpy(float) / 100.0
    else:
        harm[t] = lil[t].to_numpy(float) / lil["hh_census2021"].to_numpy(float) \
            * 1000.0 / 100.0
dupes, keep = {}, []
for t in RAW_TREATMENTS:
    match = next((u for u in keep
                  if np.nanmax(np.abs(harm[t] - harm[u])) < 1e-10), None)
    if match:
        dupes[t] = match
    else:
        keep.append(t)
TREATMENTS = keep
print(f"  raw treatment columns {RAW_TREATMENTS}")
print(f"  harmonised duplicates {dupes}; distinct treatments {TREATMENTS}")

for t in RAW_TREATMENTS:
    lil[f"h_{t}"] = harm[t]
lil["hh_scaled"] = lil["hh_census2021"] / lil["hh_census2021"].mean()

CELLS = list(itertools.product(CONTROL_SETS, TREATMENTS, WINDOWS, WEIGHTS))
print(f"  derived cells: {len(CONTROL_SETS)} x {len(TREATMENTS)} x "
      f"{len(WINDOWS)} x {len(WEIGHTS)} = {len(CELLS)}")


def build_cell(cset, treat, window, weight):
    a, b = window
    d = lil[(lil.year >= a) & (lil.year <= b)].copy()
    need = ["fp_rate", f"h_{treat}", "region", "imd_avg_score",
            "hh_census2021", "la_code", "year"]
    d = d.dropna(subset=need)
    yrs = sorted(d.year.unique())[1:]
    ctrls = []
    if "imd_avg_score" in cset:
        for y_ in yrs:
            d[f"imd_x_{y_}"] = d["imd_avg_score"] * (d["year"] == y_)
            ctrls.append(f"imd_x_{y_}")
    if "hh_census2021" in cset:
        for y_ in yrs:
            d[f"hh_x_{y_}"] = d["hh_scaled"] * (d["year"] == y_)
            ctrls.append(f"hh_x_{y_}")
    fes = ["la_code", "region_year"] if "region" in cset else \
        ["la_code", "year"]
    return d, Cell(d, f"h_{treat}", ctrls, fes, weight_col=weight)


print("  building 252 designs ...")
DESIGNS = []
for cset, treat, window, weight in CELLS:
    d, cell = build_cell(cset, treat, window, weight)
    DESIGNS.append({"cset": "+".join(cset), "treat": treat,
                    "window": f"{window[0]}-{window[1]}",
                    "weight": weight or "unweighted",
                    "rows": d.index.to_numpy(), "cell": cell,
                    "frame": d})
print(f"  built {len(DESIGNS)} designs")


def sweep(y_map):
    """y_map: callable(frame) -> (n,) or (n, R) outcomes for that design."""
    rows = []
    for des in DESIGNS:
        est = des["cell"].fit(y_map(des))
        rows.append({"cset": des["cset"], "treat": des["treat"],
                     "window": des["window"], "weight": des["weight"],
                     "coef": est["coef"], "se": est["se"], "p": est["p"],
                     "n": des["cell"].n, "clusters": des["cell"].G,
                     "n_fe_components": des["cell"].n_comp,
                     "n_absorbed": des["cell"].n_absorbed})
    return rows


# ==========================================================================
# Positive controls, built and run FIRST
# ==========================================================================
full = lil.dropna(subset=["fp_rate", "h_cum_eco_per1000_lag", "region",
                          "imd_avg_score", "fp_rate_2019"]).copy()
la_i = np.unique(full["la_code"].astype(str), return_inverse=True)[1]
yr_i = np.unique(full["year"].astype(str), return_inverse=True)[1]
D = np.hstack([np.eye(la_i.max() + 1)[la_i],
               np.eye(yr_i.max() + 1)[yr_i][:, 1:]])
coef, *_ = np.linalg.lstsq(D, full["fp_rate"].to_numpy(float), rcond=None)
yhat = pd.Series(D @ coef, index=full.index)
x_head = full["h_cum_eco_per1000_lag"]

rng = np.random.default_rng(SEED)
EPS = rng.normal(0.0, SIGMA, size=(len(full), NREP))


def synth(beta):
    base = (yhat.to_numpy()[:, None] + beta * x_head.to_numpy()[:, None]
            + EPS)
    return pd.DataFrame(base, index=full.index)


def y_from(SY):
    def f(des):
        return SY.reindex(des["rows"]).to_numpy(float)
    return f


def summarise(rows, tag):
    """Per replication: max negative lower limit and the significant-negative
    share; then the register's two conditions."""
    R = np.atleast_2d(rows[0]["coef"]).shape[-1] if \
        np.ndim(rows[0]["coef"]) else 1
    coef = np.array([np.atleast_1d(r["coef"]) for r in rows])   # cells x reps
    se = np.array([np.atleast_1d(r["se"]) for r in rows])
    p = np.array([np.atleast_1d(r["p"]) for r in rows])
    L = coef - 1.96 * se
    deep = np.nanmax(np.where(L < 0, -L, 0.0), axis=0)          # per rep
    lit = np.nanmax(np.abs(L), axis=0)
    fired = ((coef <= -BAND_FLOOR) & (p < 0.05)).mean(axis=0)
    signeg = ((p < 0.05) & (coef < 0)).mean(axis=0)
    winner = int(np.argmax(np.where(L < 0, -L, 0.0)[:, 0]))
    out = {"n_reps": int(R),
           "mean_max_negative_lower_limit": float(np.mean(deep)),
           "min_max_negative_lower_limit": float(np.min(deep)),
           "mean_literal_max_abs_L": float(np.mean(lit)),
           "mean_share_cells_b_le_-0.87_and_p<0.05": float(np.mean(fired)),
           "share_reps_with_>=5pct_cells_firing": float(np.mean(fired >= 0.05)),
           "mean_share_cells_significant_negative": float(np.mean(signeg)),
           "share_reps_meeting_SURVIVES": float(
               np.mean((deep < WEAK) & (signeg < 0.05))),
           "deepest_cell_rep0": {k: rows[winner][k]
                                 for k in ["cset", "treat", "window",
                                           "weight"]}}
    print(f"    [{tag}] max(-L) {out['mean_max_negative_lower_limit']:.3f}; "
          f"share cells b<=-0.87 & p<.05 "
          f"{out['mean_share_cells_b_le_-0.87_and_p<0.05']:.4f}; "
          f"sig-neg share {out['mean_share_cells_significant_negative']:.4f}")
    return out


print("\n  A2 positive control, claim FALSE (true effect -1.759):")
ctrl_false = summarise(sweep(y_from(synth(-1.759))), "FALSE")
ctrl_false["fires_overturn_condition"] = bool(
    ctrl_false["mean_share_cells_b_le_-0.87_and_p<0.05"] >= 0.05)

print("  A2 positive control, claim TRUE (true effect 0):")
ctrl_true = summarise(sweep(y_from(synth(0.0))), "TRUE")
ctrl_true["returns_survives"] = bool(
    ctrl_true["mean_max_negative_lower_limit"] < WEAK
    and ctrl_true["mean_share_cells_significant_negative"] < 0.05)

admissible = bool(ctrl_false["fires_overturn_condition"]
                  and ctrl_true["returns_survives"])
print(f"\n  A2 controls: FALSE fires = "
      f"{ctrl_false['fires_overturn_condition']}, TRUE survives = "
      f"{ctrl_true['returns_survives']} -> admissible = {admissible}")

# ==========================================================================
# Real data sweep
# ==========================================================================
real = sweep(lambda des: des["frame"]["fp_rate"].to_numpy(float))
df = pd.DataFrame([{k: v for k, v in r.items()} for r in real])
df["L"] = df["coef"] - 1.96 * df["se"]
df["U"] = df["coef"] + 1.96 * df["se"]
df = df.sort_values("L")
worst = df.iloc[0]
max_neg_L = float(max(0.0, -df["L"].min()))
literal_max_absL = float(df["L"].abs().max())
lit_row = df.loc[df["L"].abs().idxmax()]
share_fire = float(((df["coef"] <= -BAND_FLOOR) & (df["p"] < 0.05)).mean())
share_signeg = float(((df["p"] < 0.05) & (df["coef"] < 0)).mean())

print(f"\n  REAL SWEEP over {len(df)} cells")
print(f"    deepest lower limit L = {df['L'].min():+.4f} at "
      f"cset={worst['cset']} treat={worst['treat']} window={worst['window']} "
      f"weight={worst['weight']} (b={worst['coef']:+.4f}, se={worst['se']:.4f})")
print(f"    literal max |L| = {literal_max_absL:.4f} at cset={lit_row['cset']} "
      f"treat={lit_row['treat']} window={lit_row['window']} "
      f"weight={lit_row['weight']} (b={lit_row['coef']:+.4f})")
print(f"    share of cells with b <= -0.87 and p < 0.05: {share_fire:.4f}")
print(f"    share of cells significant negative: {share_signeg:.4f}")

if admissible:
    if share_fire >= 0.05 or max_neg_L >= BAND_FLOOR:
        verdict = "OVERTURNED"
    elif max_neg_L >= WEAK:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
else:
    verdict = "UNTESTED (attack inadmissible)"
print(f"    A2 VERDICT: {verdict}")

out = {
    "attack": "A2 the headline null and its interval",
    "derived_space": {
        "pre_determined": PRE_DETERMINED,
        "control_sets": len(CONTROL_SETS),
        "raw_treatment_columns": RAW_TREATMENTS,
        "harmonised_duplicates": dupes,
        "distinct_treatments": TREATMENTS,
        "windows": [f"{a}-{b}" for a, b in WINDOWS],
        "weights": ["unweighted", "hh_census2021"],
        "n_cells": len(CELLS)},
    "positive_control_false": ctrl_false,
    "positive_control_true": ctrl_true,
    "admissible": admissible,
    "real": {
        "n_cells": int(len(df)),
        "min_L": float(df["L"].min()),
        "max_negative_lower_limit": max_neg_L,
        "winning_cell": {k: (worst[k] if not isinstance(worst[k], np.generic)
                             else worst[k].item())
                         for k in ["cset", "treat", "window", "weight",
                                   "coef", "se", "p", "n", "clusters",
                                   "n_fe_components", "L", "U"]},
        "literal_max_abs_L": literal_max_absL,
        "literal_max_abs_L_cell": {k: (lit_row[k]
                                       if not isinstance(lit_row[k],
                                                         np.generic)
                                       else lit_row[k].item())
                                   for k in ["cset", "treat", "window",
                                             "weight", "coef", "se", "p",
                                             "L", "U"]},
        "share_cells_b_le_-0.87_and_p<0.05": share_fire,
        "share_cells_significant_negative": share_signeg,
        "reported_cell": None},
    "verdict": verdict,
}
rep = df[(df.cset == "imd_avg_score+region") &
         (df.treat == "cum_eco_per1000_lag") & (df.window == "2019-2024") &
         (df.weight == "unweighted")]
if len(rep):
    r = rep.iloc[0]
    out["real"]["reported_cell"] = {"coef": float(r["coef"]),
                                    "se": float(r["se"]), "p": float(r["p"]),
                                    "L": float(r["L"]), "U": float(r["U"])}
    print(f"    reproduction of the abstract's cell: b={r['coef']:+.4f} "
          f"(se {r['se']:.4f}, p={r['p']:.4f}), CI "
          f"[{r['L']:+.3f}, {r['U']:+.3f}]")

os.makedirs(C.RESULTS, exist_ok=True)
json.dump(out, open(os.path.join(C.RESULTS, "v2_a2.json"), "w"), indent=1)
df.to_csv(os.path.join(C.RESULTS, "v2_a2_cells.csv"), index=False)
print("  written results/v2_a2.json")
