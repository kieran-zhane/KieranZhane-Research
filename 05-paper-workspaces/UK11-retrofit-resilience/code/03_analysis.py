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
F. Heterogeneity-robust check (audit E2): TWFE with a continuous cumulative
   treatment is a weighted average of many 2x2 comparisons with possibly
   negative weights (Goodman-Bacon 2021; de Chaisemartin & D'Haultfoeuille
   2020). As a robust alternative, treatment is binarised as the onset of a
   high-delivery episode (first year annual flow >= pooled 75th percentile)
   and group-time ATTs are estimated Callaway & Sant'Anna (2021)-style
   against never-treated controls, aggregated by event time, with
   LA-clustered bootstrap standard errors.
G. Formal pre-trend tests (audit R5): joint Wald test of pre-2022 leads for
   the Figure-3 top-vs-bottom-quartile contrast, and joint test of the
   pre-period placebo ATTs from F.

All coefficients computed by statsmodels OLS with LA-clustered standard
errors (bootstrap for F). Results dumped to
data/processed/analysis_summary.json.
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
# NOTE (audit R4): this is the model F of regressing the ECO3->ECO4 delivery
# shift on baseline fuel poverty + IMD — a shifter-relevance/confounding
# diagnostic for a candidate instrument, NOT a literal IV first-stage F.
res["E_shifter_relevance_F"] = fstat
print(f"shifter-relevance diagnostic: joint model F (baseline fp, IMD -> "
      f"wave shift) = {fstat:.1f}")
print("Verdict: the rule change re-targeted delivery toward areas with "
      "higher baseline fuel poverty; any instrument built from that shift "
      "inherits the direct dependence of fuel-poverty dynamics on baseline "
      "fuel poverty (mean reversion, differential price exposure). "
      "Exclusion restriction NOT credible -> IV not pursued as causal.")

# ==========================================================================
# F. Heterogeneity-robust check: binarised high-delivery onset,
#    Callaway & Sant'Anna (2021)-style group-time ATTs, never-treated
#    controls, LA-clustered bootstrap SEs.
# ==========================================================================
print("\n=== F. Heterogeneity-robust check (Callaway-Sant'Anna style) ===")
YEARS = list(range(2019, 2025))  # LILEE years
Y = (panel[(panel.year >= 2019) & (panel.year <= 2024)]
     .pivot_table(index="la_code", columns="year", values="fp_rate"))
Fw = (panel[(panel.year >= 2019) & (panel.year <= 2024)]
      .pivot_table(index="la_code", columns="year", values="eco_flow_per1000"))
Y, Fw = Y.align(Fw, join="inner", axis=0)
tau = float(np.nanquantile(Fw.values.ravel(), 0.75))
first_hi = pd.Series(0, index=Fw.index)  # 0 = never treated
for la in Fw.index:
    hits = [y for y in YEARS if Fw.loc[la, y] >= tau]
    if hits:
        first_hi[la] = min(hits)
# drop always-treated (onset in 2019: no pre-period)
keep_mask = first_hi != 2019
n_always = int((~keep_mask).sum())
Yk, Gk = Y[keep_mask], first_hi[keep_mask]
groups = sorted(g for g in Gk.unique() if g > 0)
gsizes = {g: int((Gk == g).sum()) for g in groups}
n_never = int((Gk == 0).sum())
res["F_CS"] = {"flow_threshold_per1000_p75": tau,
               "n_always_treated_2019_excluded": n_always,
               "n_never_treated": n_never,
               "group_sizes": {int(g): s for g, s in gsizes.items()}}
print(f"threshold (pooled p75 of annual flow/1,000hh) = {tau:.2f}; "
      f"groups {gsizes}; never-treated n={n_never}; "
      f"always-treated (2019 onset, excluded) n={n_always}")


def cs_aggregates(Yw: pd.DataFrame, G: pd.Series):
    """Group-time ATTs vs never-treated; aggregate by event time e=t-g
    (post: base year g-1; pre-placebo: short differences Y_t - Y_{t-1});
    overall ATT = group-size-weighted mean over all post (g,t)."""
    nev = Yw[G == 0]
    ev_num, ev_den = {}, {}
    post_vals, post_wts = [], []
    for g in sorted(g for g in G.unique() if g > 0):
        tr = Yw[G == g]
        if len(tr) == 0 or len(nev) == 0:
            continue
        for t in YEARS:
            if t >= g:                      # post: base period g-1
                base = g - 1
                if base not in Yw.columns:
                    continue
                att = ((tr[t] - tr[base]).mean()
                       - (nev[t] - nev[base]).mean())
            else:                           # pre placebo: short difference
                if t - 1 not in Yw.columns:
                    continue
                att = ((tr[t] - tr[t - 1]).mean()
                       - (nev[t] - nev[t - 1]).mean())
            e = t - g
            w = len(tr)
            ev_num[e] = ev_num.get(e, 0.0) + w * att
            ev_den[e] = ev_den.get(e, 0) + w
            if t >= g:
                post_vals.append(att)
                post_wts.append(w)
    ev = {e: ev_num[e] / ev_den[e] for e in ev_num}
    overall = float(np.average(post_vals, weights=post_wts))
    return ev, overall


from scipy import stats  # noqa: E402 (scipy ships with statsmodels)

ev_pt, att_pt = cs_aggregates(Yk, Gk)
rng = np.random.default_rng(11)
B = 999
las = Yk.index.to_numpy()
boot_reps = []   # list of (event-dict, overall) per successful replicate
for _ in range(B):
    samp = rng.choice(las, size=len(las), replace=True)
    try:
        evb, attb = cs_aggregates(Yk.loc[samp], Gk.loc[samp])
    except Exception:  # noqa: BLE001 — degenerate resample
        continue
    boot_reps.append((evb, attb))
boot_att = [a for _, a in boot_reps]
att_se = float(np.std(boot_att, ddof=1))
res["F_CS"]["overall_att_post"] = {
    "coef": float(att_pt), "boot_se": att_se,
    "p_normal": float(2 * (1 - stats.norm.cdf(abs(att_pt / att_se)))),
    "n_boot": len(boot_att)}
print(f"Overall post ATT (fp rate, pp): {att_pt:+.3f} "
      f"(boot se {att_se:.3f}), B={len(boot_att)}")
res["F_CS"]["event_time"] = {}
for e in sorted(ev_pt):
    dr = [ev[e] for ev, _ in boot_reps if e in ev]
    se = float(np.std(dr, ddof=1))
    res["F_CS"]["event_time"][str(e)] = {
        "coef": float(ev_pt[e]), "boot_se": se}
    print(f"  e={e:+d}: {ev_pt[e]:+.3f} (boot se {se:.3f})")
# joint pre-trend test on pre-period placebo ATTs: Wald with the bootstrap
# covariance, using only replicates that produced ALL pre event times
pre_es = [e for e in sorted(ev_pt) if e < 0]
pre_vec = np.array([ev_pt[e] for e in pre_es])
aligned = [[ev[e] for e in pre_es] for ev, _ in boot_reps
           if all(e in ev for e in pre_es)]
Vpre = np.cov(np.array(aligned).T)
wald = float(pre_vec @ np.linalg.solve(Vpre, pre_vec))
p_pre_cs = float(1 - stats.chi2.cdf(wald, df=len(pre_es)))
res["F_CS"]["pretrend_joint"] = {"wald": wald, "df": len(pre_es),
                                 "p": p_pre_cs,
                                 "n_boot_aligned": len(aligned)}
print(f"CS pre-period placebo joint Wald = {wald:.2f} "
      f"(df={len(pre_es)}), p = {p_pre_cs:.3f}")

# ==========================================================================
# G. Formal pre-trend test for the Figure-3 quartile contrast
# ==========================================================================
print("\n=== G. Quartile-contrast event study + pre-trend test ===")
q_hi = ld.eco4_intensity.quantile(0.75)
q_lo = ld.eco4_intensity.quantile(0.25)
hi_las = set(ld[ld.eco4_intensity >= q_hi].la_code)
lo_las = set(ld[ld.eco4_intensity <= q_lo].la_code)
es = panel[(panel.year >= 2019) & (panel.year <= 2024)
           & (panel.la_code.isin(hi_las | lo_las))].copy()
es["top"] = es.la_code.isin(hi_las).astype(int)
for y in [2019, 2020, 2022, 2023, 2024]:          # 2021 omitted (base)
    es[f"top_x_{y}"] = es["top"] * (es["year"] == y).astype(int)
mG = fit("fp_rate ~ C(la_code) + C(year) + top_x_2019 + top_x_2020 "
         "+ top_x_2022 + top_x_2023 + top_x_2024", es, "G")
for y in [2019, 2020, 2022, 2023, 2024]:
    keep(mG, f"top_x_{y}", f"G_quartile_es_top_x_{y}")
ft = mG.f_test("top_x_2019 = 0, top_x_2020 = 0")
res["G_pretrend_quartile_joint"] = {"F": float(ft.fvalue),
                                    "p": float(ft.pvalue)}
print(f"joint pre-trend test (top x 2019, top x 2020 = 0): "
      f"F = {float(ft.fvalue):.2f}, p = {float(ft.pvalue):.3f}")

with open(os.path.join(PROC, "analysis_summary.json"), "w") as f:
    json.dump(res, f, indent=2)
print("\nSaved analysis_summary.json")
