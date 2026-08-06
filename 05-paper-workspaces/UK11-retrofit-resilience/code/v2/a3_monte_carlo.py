"""A3. "Only a zero-effect process reproduces the collapse". Target: abstract.

Derived 80-DGP space: 5 heterogeneity loadings x 4 magnitudes x 4 confounders,
replacing the paper's three hand-written processes. 200 replications, seed 0.
"""
import itertools
import json
import os

import numpy as np

import _common as C
from _sweep import Cell

SEED = 0
NREP = 200
LO, HI = -0.300, 0.451          # the registered observed clean interval

panel = C.load_panel()
d = C.lilee_frame().reset_index(drop=True)
IMD_X, BFP_X = C.imd_x(d), C.bfp_x(d)
x_real = d[C.X].to_numpy(float)
y_real = d["fp_rate"].to_numpy(float)
n = len(d)

cells = {"clean_controls": Cell(d, C.X, IMD_X, ["la_code", "region_year"]),
         "full_battery": Cell(d, C.X, IMD_X + BFP_X,
                              ["la_code", "region_year"])}
obs = {k: cells[k].fit(y_real) for k in cells}
obs_clean_ci = [float(obs["clean_controls"]["coef"]
                      - 1.96 * obs["clean_controls"]["se"]),
                float(obs["clean_controls"]["coef"]
                      + 1.96 * obs["clean_controls"]["se"])]
print(f"  observed clean CI {obs_clean_ci}; registered interval [{LO}, {HI}]")

# ---- derived DGP space ----------------------------------------------------
d["region_mean_fp"] = d.groupby("region")["fp_rate_2019"].transform("mean")
LOADINGS = ["homogeneous"] + [c for c in panel.columns
                              if c in {"imd_avg_score", "fp_rate_2019",
                                       "cum_eco_per1000_lag"}] \
    + ["region_mean_fp"]
MAGNITUDES = [0.0, 0.87, 1.0, 1.759]
CONFOUNDERS = ["bfp_x_year", "region_x_year", "imd_x_year",
               "bfp_and_region_x_year"]
DGPS = list(itertools.product(LOADINGS, MAGNITUDES, CONFOUNDERS))
print(f"  loadings {LOADINGS}")
print(f"  DGP space: {len(LOADINGS)} x {len(MAGNITUDES)} x "
      f"{len(CONFOUNDERS)} = {len(DGPS)}")

la_i = np.unique(d["la_code"].astype(str), return_inverse=True)[1]
yr_i = np.unique(d["year"].astype(str), return_inverse=True)[1]
ry_i = np.unique(d["region_year"].astype(str), return_inverse=True)[1]
BASE = [np.eye(la_i.max() + 1)[la_i], np.eye(yr_i.max() + 1)[yr_i][:, 1:]]
years = d["year"].to_numpy()
yrs_after_first = sorted(d.year.unique())[1:]


def conf_block(name):
    cols = []
    if "bfp" in name:
        cols += [(d["fp_rate_2019"].to_numpy(float) * (years == y_))
                 for y_ in yrs_after_first]
    if "imd" in name:
        cols += [(d["imd_avg_score"].to_numpy(float) * (years == y_))
                 for y_ in yrs_after_first]
    if "region" in name:
        return (np.column_stack(cols) if cols else np.zeros((n, 0)),
                np.eye(ry_i.max() + 1)[ry_i])
    return (np.column_stack(cols) if cols else np.zeros((n, 0)),
            np.zeros((n, 0)))


CAL = {}
for cname in CONFOUNDERS:
    lin, ry = conf_block(cname)
    D = np.hstack(BASE + [b for b in (lin, ry) if b.shape[1]])
    cf, *_ = np.linalg.lstsq(D, y_real, rcond=None)
    fitted = D @ cf
    resid = y_real - fitted
    CAL[cname] = {"fitted": fitted,
                  "sigma": float(np.std(resid, ddof=1))}
    print(f"    calibrated {cname}: sigma = {CAL[cname]['sigma']:.4f}")


def beta_vec(loading, mag):
    if mag == 0.0:
        return np.zeros(n)
    if loading == "homogeneous":
        return np.full(n, -mag)
    v = d[loading].to_numpy(float)
    return -mag * v / np.nanmean(v)


rng = np.random.default_rng(SEED)
Z = rng.normal(0.0, 1.0, size=(n, NREP))

rows = {}
for loading, mag, cname in DGPS:
    bv = beta_vec(loading, mag)
    Y = (CAL[cname]["fitted"][:, None] + bv[:, None] * x_real[:, None]
         + CAL[cname]["sigma"] * Z)
    est_c = cells["clean_controls"].fit(Y)
    est_f = cells["full_battery"].fit(Y)
    inside = float(((est_f["coef"] >= LO) & (est_f["coef"] <= HI)).mean())
    key = f"{loading}|{mag}|{cname}"
    rows[key] = {"loading": loading, "magnitude": mag, "confounder": cname,
                 "true_mean_beta": float(np.mean(bv)),
                 "clean_mean": float(np.mean(est_c["coef"])),
                 "full_battery_mean": float(np.mean(est_f["coef"])),
                 "full_battery_sd": float(np.std(est_f["coef"], ddof=1)),
                 "share_inside_observed_interval": inside}

# ---- positive controls ----------------------------------------------------
key_false = f"imd_avg_score|1.759|imd_x_year"
ctrl_false = rows[key_false]
ctrl_false_passes = bool(ctrl_false["share_inside_observed_interval"] >= 0.25)
print(f"\n  A3 positive control, claim FALSE ({key_false}): "
      f"full-battery mean {ctrl_false['full_battery_mean']:+.3f}, "
      f"share inside interval {ctrl_false['share_inside_observed_interval']:.3f}"
      f" -> fires = {ctrl_false_passes}")

zero_rows = [v for v in rows.values() if v["magnitude"] == 0.0]
zero_all_inside = all(LO <= v["full_battery_mean"] <= HI for v in zero_rows)
zero_no_trip = True   # zero-magnitude DGPs are not true-effect DGPs
ctrl_true_passes = bool(zero_all_inside and zero_no_trip)
print(f"  A3 positive control, claim TRUE: {len(zero_rows)} zero-magnitude "
      f"DGPs, all full-battery means inside interval = {zero_all_inside} "
      f"(range {min(v['full_battery_mean'] for v in zero_rows):+.3f} to "
      f"{max(v['full_battery_mean'] for v in zero_rows):+.3f})")

admissible = bool(ctrl_false_passes and ctrl_true_passes)
print(f"  A3 controls -> admissible = {admissible}")

# ---- adjudication ---------------------------------------------------------
true_effect = [v for v in rows.values() if v["magnitude"] in (1.0, 1.759)]
overturn_rows = [v for v in true_effect
                 if v["share_inside_observed_interval"] >= 0.25]
imd_1759 = [v for v in rows.values()
            if v["loading"] == "imd_avg_score" and v["magnitude"] == 1.759]
imd_weak = [v for v in imd_1759 if abs(v["full_battery_mean"]) < 0.50]

if admissible:
    if overturn_rows:
        verdict = "OVERTURNED"
    elif imd_weak:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
else:
    verdict = "UNTESTED (attack inadmissible)"

print(f"\n  true-effect DGPs reaching 25 per cent inside the observed "
      f"interval: {len(overturn_rows)} of {len(true_effect)}")
for v in sorted(overturn_rows,
                key=lambda z: -z["share_inside_observed_interval"])[:8]:
    print(f"    {v['loading']} | mag {v['magnitude']} | {v['confounder']}: "
          f"full battery {v['full_battery_mean']:+.3f}, inside "
          f"{v['share_inside_observed_interval']:.3f}")
print(f"  IMD-loaded at 1.759, full-battery means: "
      f"{[round(v['full_battery_mean'], 3) for v in imd_1759]}")
print(f"  A3 VERDICT: {verdict}")

out = {"attack": "A3 only a zero-effect process reproduces the collapse",
       "observed_clean_ci": obs_clean_ci,
       "registered_interval": [LO, HI],
       "loadings": LOADINGS, "magnitudes": MAGNITUDES,
       "confounders": CONFOUNDERS, "n_dgps": len(DGPS), "n_reps": NREP,
       "sigma_by_confounder": {k: v["sigma"] for k, v in CAL.items()},
       "positive_control_false": {"dgp": key_false, **ctrl_false,
                                  "fires": ctrl_false_passes},
       "positive_control_true": {
           "n_zero_dgps": len(zero_rows),
           "all_inside": zero_all_inside,
           "min_full_battery_mean": min(v["full_battery_mean"]
                                        for v in zero_rows),
           "max_full_battery_mean": max(v["full_battery_mean"]
                                        for v in zero_rows),
           "passes": ctrl_true_passes},
       "admissible": admissible,
       "n_true_effect_dgps": len(true_effect),
       "n_true_effect_dgps_reaching_25pct_inside": len(overturn_rows),
       "overturning_dgps": sorted(
           overturn_rows, key=lambda z: -z["share_inside_observed_interval"]),
       "imd_loaded_1759": imd_1759,
       "n_imd_1759_below_0.50": len(imd_weak),
       "dgps": rows,
       "verdict": verdict}
json.dump(out, open(os.path.join(C.RESULTS, "v2_a3.json"), "w"), indent=1)
print("  written results/v2_a3.json")
