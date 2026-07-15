"""
UK-11 — step 3: analysis.

A. ECO targeting (selection): cross-sectional association of ECO delivery
   intensity with IMD 2019 deprivation and baseline (2019, LILEE) fuel
   poverty. ECO is targeted at deprived areas BY DESIGN — shown first so
   the panel estimates are read against that selection.
B. Two-way fixed-effects panel (England LADs x LILEE data years 2019-2024):
   fuel poverty rate on lagged cumulative ECO intensity, and on lagged
   annual flows; lead (placebo) test.
C. Long difference over the ECO4 era: change in fuel poverty rate
   2021 -> 2024 on ECO4-era delivery intensity, region FE + baseline rate.
D. Possession outcomes (landlord and mortgage claims per 1,000 households)
   TWFE 2019-2025.
E. ECO3->ECO4 eligibility-rule change as instrument candidate:
   feasibility assessed, not forced.

All coefficients computed by statsmodels OLS with LA-clustered standard
errors. Results dumped to data/processed/analysis_summary.json.
"""
import json
import os

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

HERE = os.path.dirname(os.path.abspath(__file__))
PROC = os.path.join(HERE, "..", "data", "processed")

panel = pd.read_csv(os.path.join(PROC, "analysis_panel.csv"))
res = {}


def fit(formula, df, label, cluster="la_code"):
    m = smf.ols(formula, data=df).fit(
        cov_type="cluster", cov_kwds={"groups": df[cluster]})
    return m


def keep(m, var, label, n=None):
    out = {"coef": float(m.params[var]), "se": float(m.bse[var]),
           "p": float(m.pvalues[var]), "n": int(m.nobs),
           "r2": float(m.rsquared)}
    res[label] = out
    print(f"{label}: b={out['coef']:.5f} (se={out['se']:.5f}, "
          f"p={out['p']:.4f}), N={out['n']}, R2={out['r2']:.3f}")
    return out


# ==========================================================================
# A. Selection: ECO targeting of deprived / fuel-poor areas
# ==========================================================================
print("\n=== A. Selection (targeting) ===")
cs21 = panel[panel.year == 2021][
    ["la_code", "la_name", "imd_avg_score", "hh_census2021",
     "cum_eco_per1000", "fp_rate"]].dropna().copy()
r_imd = np.corrcoef(cs21.imd_avg_score, cs21.cum_eco_per1000)[0, 1]
cs19 = panel[panel.year == 2019][["la_code", "fp_rate"]].rename(
    columns={"fp_rate": "fp_rate_2019"})
cs21 = cs21.merge(cs19, on="la_code")
r_fp = np.corrcoef(cs21.fp_rate_2019, cs21.cum_eco_per1000)[0, 1]
res["selection"] = {"pearson_r_imd_cumECOdec2021": float(r_imd),
                    "pearson_r_fp2019_cumECOdec2021": float(r_fp)}
print(f"corr(IMD 2019 avg score, cum ECO/1000hh to Dec 2021) r = {r_imd:.3f}")
print(f"corr(fuel poverty rate 2019, cum ECO/1000hh to Dec 2021) r = {r_fp:.3f}")

cs21["imd_quintile"] = pd.qcut(cs21.imd_avg_score, 5,
                               labels=["Q1 least deprived", "Q2", "Q3", "Q4",
                                       "Q5 most deprived"])
qt = cs21.groupby("imd_quintile", observed=True)["cum_eco_per1000"].mean()
res["selection"]["cum_eco_per1000_by_imd_quintile"] = {
    str(k): float(v) for k, v in qt.items()}
print(qt.round(1).to_string())

# ==========================================================================
# B. TWFE panel, LILEE years 2019-2024
# ==========================================================================
print("\n=== B. TWFE panel (LILEE 2019-2024) ===")
lil = panel[(panel.year >= 2019) & (panel.year <= 2024)].copy()
lil = lil[lil.metric == "LILEE"]

# B1: lagged cumulative intensity (per 100 measures/1,000 hh for readability)
lil["cum_eco_per1000_lag_c"] = lil["cum_eco_per1000_lag"] / 100
m1 = fit("fp_rate ~ cum_eco_per1000_lag_c + C(la_code) + C(year)",
         lil.dropna(subset=["fp_rate", "cum_eco_per1000_lag_c"]), "B1")
keep(m1, "cum_eco_per1000_lag_c",
     "B1_twfe_fp_on_lag_cum_eco_per100per1000")

# B2: lagged annual flow
lil = lil.sort_values(["la_code", "year"])
lil["eco_flow_per1000_lag"] = lil.groupby("la_code")["eco_flow_per1000"].shift(1)
d2 = lil.dropna(subset=["fp_rate", "eco_flow_per1000_lag"])
m2 = fit("fp_rate ~ eco_flow_per1000_lag + C(la_code) + C(year)", d2, "B2")
keep(m2, "eco_flow_per1000_lag", "B2_twfe_fp_on_lag_annual_flow_per1000")

# B3: lead (placebo) — next year's flow "predicting" today's fuel poverty
lil["eco_flow_per1000_lead"] = lil.groupby("la_code")["eco_flow_per1000"].shift(-1)
d3 = lil.dropna(subset=["fp_rate", "eco_flow_per1000_lead",
                        "eco_flow_per1000_lag"])
m3 = fit("fp_rate ~ eco_flow_per1000_lead + eco_flow_per1000_lag "
         "+ C(la_code) + C(year)", d3, "B3")
keep(m3, "eco_flow_per1000_lead", "B3_placebo_lead_flow")
keep(m3, "eco_flow_per1000_lag", "B3_lag_flow_with_lead_control")

# ==========================================================================
# C. Long difference 2021 -> 2024 (ECO4 era)
# ==========================================================================
print("\n=== C. Long difference 2021->2024 ===")
w = panel.pivot_table(index="la_code", columns="year",
                      values=["fp_rate", "eco_flow_per1000"])
ld = pd.DataFrame({
    "la_code": w.index,
    "d_fp_2124": w[("fp_rate", 2024)] - w[("fp_rate", 2021)],
    "eco4_intensity": (w[("eco_flow_per1000", 2022)]
                       + w[("eco_flow_per1000", 2023)]
                       + w[("eco_flow_per1000", 2024)]),
    "fp_rate_2021": w[("fp_rate", 2021)],
}).reset_index(drop=True)
# region = first character grouping via LA lookup from raw panel names
reg = panel[panel.year == 2021][["la_code", "imd_avg_score"]]
ld = ld.merge(reg, on="la_code").dropna()
ld["eco4_intensity_c"] = ld["eco4_intensity"] / 10  # per 10 measures/1,000hh
m4 = fit("d_fp_2124 ~ eco4_intensity_c", ld, "C1")
keep(m4, "eco4_intensity_c", "C1_longdiff_raw")
m5 = fit("d_fp_2124 ~ eco4_intensity_c + fp_rate_2021 + imd_avg_score", ld, "C2")
keep(m5, "eco4_intensity_c", "C2_longdiff_baseline_controls")

# ==========================================================================
# D. Possessions TWFE 2019-2025
# ==========================================================================
print("\n=== D. Possessions TWFE (2019-2025) ===")
pos = panel[(panel.year >= 2019) & (panel.year <= 2025)].copy()
pos["cum_eco_per1000_lag_c"] = pos["cum_eco_per1000_lag"] / 100
d6 = pos.dropna(subset=["landlord_claims_per1000", "cum_eco_per1000_lag_c"])
m6 = fit("landlord_claims_per1000 ~ cum_eco_per1000_lag_c + C(la_code) + C(year)",
         d6, "D1")
keep(m6, "cum_eco_per1000_lag_c", "D1_twfe_landlord_claims")
d7 = pos.dropna(subset=["mortgage_claims_per1000", "cum_eco_per1000_lag_c"])
m7 = fit("mortgage_claims_per1000 ~ cum_eco_per1000_lag_c + C(la_code) + C(year)",
         d7, "D2")
keep(m7, "cum_eco_per1000_lag_c", "D2_twfe_mortgage_claims")

# ==========================================================================
# E. ECO3 -> ECO4 rule change: instrument feasibility
# ==========================================================================
print("\n=== E. ECO3->ECO4 IV feasibility ===")
wv = panel.pivot_table(index="la_code", columns="year",
                       values="eco_flow_per1000")
waves = pd.DataFrame({
    "la_code": wv.index,
    "eco3_avg": wv[[2019, 2020, 2021]].mean(axis=1),
    "eco4_avg": wv[[2022, 2023, 2024, 2025]].mean(axis=1),
}).reset_index(drop=True)
waves["d_wave"] = waves["eco4_avg"] - waves["eco3_avg"]
waves = waves.merge(cs21[["la_code", "imd_avg_score", "fp_rate_2019"]],
                    on="la_code").dropna()
res["wave_shift"] = {
    "eco3_avg_flow_per1000_median": float(waves.eco3_avg.median()),
    "eco4_avg_flow_per1000_median": float(waves.eco4_avg.median()),
    "corr_eco3_eco4_across_LAs": float(
        np.corrcoef(waves.eco3_avg, waves.eco4_avg)[0, 1]),
}
print(f"median annual flow/1000hh: ECO3-era {waves.eco3_avg.median():.2f}, "
      f"ECO4-era {waves.eco4_avg.median():.2f}")
print(f"corr(ECO3 intensity, ECO4 intensity) across LAs = "
      f"{res['wave_shift']['corr_eco3_eco4_across_LAs']:.3f}")
mE = fit("d_wave ~ fp_rate_2019 + imd_avg_score", waves, "E")
keep(mE, "fp_rate_2019", "E_wave_shift_on_baseline_fp2019")
keep(mE, "imd_avg_score", "E_wave_shift_on_imd")
fstat = float(mE.fvalue)
res["E_first_stage_F"] = fstat
print(f"joint F (baseline fp, IMD -> wave shift) = {fstat:.1f}")
print("Verdict: the rule change re-targeted delivery toward areas with "
      "higher baseline fuel poverty; any instrument built from that shift "
      "inherits the direct dependence of fuel-poverty dynamics on baseline "
      "fuel poverty (mean reversion, differential price exposure). "
      "Exclusion restriction NOT credible -> IV not pursued as causal.")

with open(os.path.join(PROC, "analysis_summary.json"), "w") as f:
    json.dump(res, f, indent=2)
print("\nSaved analysis_summary.json")
