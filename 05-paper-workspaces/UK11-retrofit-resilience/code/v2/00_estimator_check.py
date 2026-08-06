"""Register Part 4: pre-adjudication estimator check on hdfe().

hdfe() sits under A1, A2, A3, A4 and A7. Re-estimate one cell of each with
full-dummy numpy.linalg.lstsq and exact matrix_rank, LA-clustered, and record
agreement to six decimals on the coefficient. If any disagreement exceeds
1e-4 on a coefficient, all five attacks are suspended.

Also checks fast_hdfe() against hdfe(), because the sweeps use it.
"""
import json
import os

import numpy as np

import _common as C

out = {}
d = C.lilee_frame()
IMD_X, BFP_X = C.imd_x(d), C.bfp_x(d)
pos = C.possessions_frame()
tw = C.tenure_shares()
pos = pos.merge(tw[["private_rented_share", "social_rented_share"]],
                left_on="la_code", right_index=True, how="left")
posf = pos.dropna(subset=["region", "imd_avg_score", "fp_rate_2019",
                          "private_rented_share"]).copy()
for y_ in sorted(posf.year.unique())[1:]:
    posf[f"imd_x_{y_}"] = posf["imd_avg_score"] * (posf["year"] == y_)
    posf[f"bfp_x_{y_}"] = posf["fp_rate_2019"] * (posf["year"] == y_)
    posf[f"prs_x_{y_}"] = posf["private_rented_share"] * (posf["year"] == y_)
PIX = [c for c in posf.columns if c.startswith("imd_x_")]
PBX = [c for c in posf.columns if c.startswith("bfp_x_")]
PRS = [c for c in posf.columns if c.startswith("prs_x_")]

cells = [
    ("A1_A2_clean_controls", d, "fp_rate", IMD_X, ["la_code", "region_year"]),
    ("A3_full_battery", d, "fp_rate", IMD_X + BFP_X,
     ["la_code", "region_year"]),
    ("A4_s21_full_battery", posf, "accel_claims_per1000", PIX + PBX,
     ["la_code", "region_year"]),
    ("A7_s21_battery_plus_prs", posf, "accel_claims_per1000",
     PIX + PBX + PRS, ["la_code", "region_year"]),
]

worst = 0.0
for tag, frame, y, ctrls, fes in cells:
    a = C.hdfe(frame, y, [C.X] + ctrls, fes)[C.X]
    b = C.lsq_full_dummy(frame, y, [C.X] + ctrls, fes)[C.X]
    diff = abs(a["coef"] - b["coef"])
    worst = max(worst, diff)
    out[tag] = {"hdfe_coef": round(a["coef"], 10),
                "lstsq_coef": round(b["coef"], 10),
                "abs_diff": diff, "hdfe_se": a["se"], "lstsq_se": b["se"],
                "hdfe_absorbed": a["n_absorbed_params"],
                "lstsq_rank": b["rank"], "n": a["n"],
                "agree_to_1e-4": bool(diff < 1e-4)}
    print(f"  {tag}: hdfe {a['coef']:+.10f} vs lstsq {b['coef']:+.10f} "
          f"|diff| {diff:.2e}; se {a['se']:.4f} vs {b['se']:.4f}")

# fast_hdfe against hdfe on the clean-controls cell
codes = C.codes_of(d, ["la_code", "region_year"])
n_abs = sum(int(c_.max() + 1) for c_ in codes) - C.n_fe_components(codes)
cl = np.unique(d["la_code"].astype(str).to_numpy(), return_inverse=True)[1]
f = C.fast_hdfe(d["fp_rate"].to_numpy(float), d[C.X].to_numpy(float), codes,
                d[IMD_X].to_numpy(float), cl, n_abs)
h = C.hdfe(d, "fp_rate", [C.X] + IMD_X, ["la_code", "region_year"])[C.X]
out["fast_hdfe_vs_hdfe_clean_controls"] = {
    "fast_coef": f["coef"], "hdfe_coef": h["coef"],
    "abs_diff_coef": abs(f["coef"] - h["coef"]),
    "fast_se": f["se"], "hdfe_se": h["se"],
    "abs_diff_se": abs(f["se"] - h["se"])}
print(f"  fast_hdfe vs hdfe: b {f['coef']:+.10f} / {h['coef']:+.10f}; "
      f"se {f['se']:.6f} / {h['se']:.6f}")

out["worst_abs_coef_diff"] = worst
out["attacks_suspended"] = bool(worst >= 1e-4)
os.makedirs(C.RESULTS, exist_ok=True)
json.dump(out, open(os.path.join(C.RESULTS, "v2_estimator_check.json"), "w"),
          indent=1)
print(f"\nworst |diff| = {worst:.3e}; suspended = {out['attacks_suspended']}")
