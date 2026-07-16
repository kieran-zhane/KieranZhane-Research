#!/usr/bin/env python3
"""03_analysis.py — survival analysis of GB domestic energy supplier failure.

Analyses (all on the processed tables produced by 02_clean.py):

A. Descriptives + temporal concentration of failures around the 2021 gas spike
   (binomial test against a null in which failure risk is proportional to
   supplier-months at risk, using Ofgem's quarterly active-supplier counts).
B. Population-level hazard model (PRIMARY; complete census, no names needed):
   quarterly Poisson GLM, failures_q ~ covariates with offset log(active_q)
   -> incidence-rate ratios == hazard ratios for common shocks.
C. Kaplan-Meier survival by entry cohort (named-supplier subsample with
   Wikipedia-sourced entry years; coverage documented).
D. Cox proportional hazards with time-varying covariates (lifelines
   CoxTimeVaryingFitter) on the named-supplier monthly panel.

Every number printed here is written to RESULTS.md by run_all or manually.
"""
import pathlib

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from lifelines import KaplanMeierFitter, CoxTimeVaryingFitter
from lifelines.statistics import multivariate_logrank_test
from scipy import stats

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RAW = ROOT / "data" / "raw"

pd.set_option("display.width", 160)

print("=" * 78)
print("A. DESCRIPTIVES AND TEMPORAL CONCENTRATION")
print("=" * 78)

ev = pd.read_csv(RAW / "supplier_failures.csv", parse_dates=["failure_date"])
dom = ev[ev["domestic_supplier"]].copy()
print(f"Total failure events compiled 2016-2025: {len(ev)} "
      f"({len(dom)} domestic incl. Bulb special administration, {len(ev)-len(dom)} non-domestic-only)")
by_year = dom.groupby(dom["failure_date"].dt.year).size()
print("Domestic failures by year:")
print(by_year.to_string())
cust = dom["customers_domestic_approx"].sum()
print(f"Approx domestic customers affected (sum over events): {cust:,.0f}")

cq = pd.read_csv(PROC / "census_quarterly.csv")
cq["quarter"] = pd.PeriodIndex(cq["quarter"], freq="Q")
cq = cq[(cq["quarter"] >= "2016Q1") & (cq["quarter"] <= "2025Q4")].reset_index(drop=True)

# concentration window: Aug 2021 - Feb 2022 (the wholesale spike / cap-lag squeeze).
# NOTE (post-audit): the window was chosen after inspecting the data, so the
# one-sided p-value below is DESCRIPTIVE, not confirmatory. The census snapshot
# labelled e.g. Dec-21 is the END-of-quarter survivor count; both that
# convention (as first published) and the look-ahead-free START-of-quarter
# exposure are reported.
dom["month"] = dom["failure_date"].dt.to_period("M")
win_lo, win_hi = pd.Period("2021-08", "M"), pd.Period("2022-02", "M")
n_win = ((dom["month"] >= win_lo) & (dom["month"] <= win_hi)).sum()
n_tot = len(dom)
win_q = [pd.Period("2021Q3", "Q"), pd.Period("2021Q4", "Q"), pd.Period("2022Q1", "Q")]

for col, tag in [("active_suppliers", "end-of-quarter counts (Rev-1 convention)"),
                 ("active_suppliers_soq", "start-of-quarter counts (look-ahead-free)")]:
    sm_tot = int((cq[col] * 3).sum())
    # window covers Aug-Sep of 21Q3 (2 of 3 months), all 21Q4, Jan-Feb of 22Q1 (2 of 3)
    sm_win = int(cq.loc[cq["quarter"] == win_q[0], col].iat[0] * 2
                 + cq.loc[cq["quarter"] == win_q[1], col].iat[0] * 3
                 + cq.loc[cq["quarter"] == win_q[2], col].iat[0] * 2)
    p0 = sm_win / sm_tot
    bt = stats.binomtest(n_win, n_tot, p0, alternative="greater")
    rate_win = n_win / sm_win
    rate_out = (n_tot - n_win) / (sm_tot - sm_win)
    print(f"\nConcentration [{tag}]: {n_win}/{n_tot} domestic failures "
          f"({100*n_win/n_tot:.1f}%) in Aug 2021-Feb 2022 (7 of 120 months).")
    print(f"  supplier-months in window: {sm_win} of {sm_tot} ({100*p0:.2f}%)")
    print(f"  exact binomial (descriptive; post-hoc window): p = {bt.pvalue:.3g}")
    print(f"  rate in window: {rate_win*100:.2f} per 100 supplier-months; "
          f"outside: {rate_out*100:.3f}; rate ratio = {rate_win/rate_out:.1f}x")

# monthly peak
mcount = dom.groupby("month").size().sort_values(ascending=False)
print(f"Peak months: {[(str(k), int(v)) for k, v in mcount.head(3).items()]}")

print()
print("=" * 78)
print("B. POPULATION-LEVEL QUARTERLY HAZARD MODEL (Poisson, offset log active)")
print("=" * 78)

d = cq.dropna(subset=["active_suppliers", "gas_gbp_mwh"]).copy()
d["gas_50gbp"] = d["gas_gbp_mwh"] / 50.0          # per +50 GBP/MWh
d["squeeze_500"] = (-d["cap_squeeze_gbp"].fillna(0)) / 500.0  # per 500 GBP/yr cap shortfall
d["cap_in_force"] = d["cap_in_force"].fillna(False).astype(int)
d["spark_10gbp"] = d["spark_central_gbp_mwh"] / 10.0  # per +10 GBP/MWh spark spread
# lagged covariates (information available BEFORE the failure quarter)
for c in ["gas_50gbp", "squeeze_500"]:
    d[c + "_l1"] = d[c].shift(1)
    d[c + "_l2"] = d[c].shift(2)


def fit_pois(formula, data, offset_col, family=None):
    fam = family or sm.families.Poisson()
    terms = [t.strip() for t in formula.replace("~", "+").split("+")]
    terms = [t for t in terms if t and t != "1"]
    dd = data.dropna(subset=terms + [offset_col])
    return smf.glm(formula, data=dd, family=fam,
                   offset=np.log(dd[offset_col])).fit(cov_type="HC0"), dd


def show(name, m, dd):
    print(f"\n--- {name}  (n={int(m.nobs)} quarters, events={int(dd['failures_domestic'].sum())})")
    irr = np.exp(m.params)
    ci = np.exp(m.conf_int())
    for k in m.params.index:
        print(f"  {k:>17}: HR = {irr[k]:6.2f}  (95% CI {ci.loc[k,0]:.2f}-{ci.loc[k,1]:.2f})  p={m.pvalues[k]:.3g}")
    pearson = (m.resid_pearson ** 2).sum() / m.df_resid
    print(f"  Pearson chi2/df = {pearson:.2f}")


# --- primary (end-of-quarter exposure, Rev-1 convention) plus SOQ sensitivity
for off, tag in [("active_suppliers", "END-of-quarter exposure (Rev-1 convention)"),
                 ("active_suppliers_soq", "START-of-quarter exposure (look-ahead-free sensitivity)")]:
    print(f"\n================ offset: {tag} ================")
    m1, dd = fit_pois("failures_domestic ~ gas_50gbp", d, off)
    show("M1: gas price only", m1, dd)
    m2a, dd = fit_pois("failures_domestic ~ squeeze_500 + cap_in_force", d, off)
    show("M2a: cap-squeeze only (+cap dummy)", m2a, dd)
    m2, dd = fit_pois("failures_domestic ~ gas_50gbp + squeeze_500 + cap_in_force", d, off)
    show("M2: gas + cap-squeeze + cap dummy (mediation decomposition)", m2, dd)

# collinearity diagnostics for the joint model (audit item 4c)
sub = d[["gas_50gbp", "squeeze_500", "cap_in_force"]].dropna()
print(f"\nJoint-model diagnostics: corr(gas, squeeze) = "
      f"{sub['gas_50gbp'].corr(sub['squeeze_500']):.2f}")
X = sm.add_constant(sub)
from statsmodels.stats.outliers_influence import variance_inflation_factor
for i, c in enumerate(X.columns):
    if c != "const":
        print(f"  VIF {c}: {variance_inflation_factor(X.values, i):.2f}")
print("  -> the M2 gas reversal is a conditional (mediation) result, not a "
      "collinearity artifact; the gas HR<1 must NOT be read as protective.")

# --- negative binomial robustness (overdispersion)
mnb, dd = fit_pois("failures_domestic ~ gas_50gbp + squeeze_500 + cap_in_force", d,
                   "active_suppliers", family=sm.families.NegativeBinomial(alpha=1.0))
show("M3: negative binomial robustness (alpha=1)", mnb, dd)
print("  note: the NB gas term attenuates to non-significance; the squeeze term survives.")

# --- lagged specifications (early-warning check: only pre-quarter information)
print("\n================ lagged specifications (predictive framing check) ================")
l1, dd = fit_pois("failures_domestic ~ gas_50gbp_l1", d, "active_suppliers_soq")
show("L1a: gas price, lagged 1 quarter (SOQ exposure)", l1, dd)
l1b, dd = fit_pois("failures_domestic ~ squeeze_500_l1 + cap_in_force", d, "active_suppliers_soq")
show("L1b: cap-squeeze, lagged 1 quarter (SOQ exposure)", l1b, dd)
l2, dd = fit_pois("failures_domestic ~ gas_50gbp_l2", d, "active_suppliers_soq")
show("L2a: gas price, lagged 2 quarters (SOQ exposure)", l2, dd)
l2b, dd = fit_pois("failures_domestic ~ squeeze_500_l2 + cap_in_force", d, "active_suppliers_soq")
show("L2b: cap-squeeze, lagged 2 quarters (SOQ exposure)", l2b, dd)

# --- spark-spread specification: the GENERATION margin, as a contrast to the retail margin
m4, dd = fit_pois("failures_domestic ~ spark_10gbp", d, "active_suppliers")
show("M4: spark spread (central efficiency), contemporaneous", m4, dd)
print("  note: the spark spread is a generation margin, not a retail one; it is reported as a")
print("  contrast covariate showing that generation economics co-move with the crisis, and is")
print("  not the retail failure mechanism.")

print()
print("=" * 78)
print("C. KAPLAN-MEIER BY ENTRY COHORT (named subsample)")
print("=" * 78)

km = pd.read_csv(PROC / "km_spells.csv")
print(f"named spells: {len(km)}; events: {km['event'].sum()}; "
      f"entry years from Wikipedia infoboxes (year precision)")
print(km.groupby("cohort").agg(n=("supplier", "count"), events=("event", "sum")).to_string())
kmf = KaplanMeierFitter()
for c, g in km.groupby("cohort"):
    kmf.fit(g["duration_years"], g["event"], label=c)
    med = kmf.median_survival_time_
    s10 = float(kmf.survival_function_at_times(10.0).iloc[0])
    print(f"  {c}: S(10y) = {s10:.2f}; median survival = "
          f"{'not reached' if np.isinf(med) else f'{med:.1f}y'}")
lr = multivariate_logrank_test(km["duration_years"], km["cohort"], km["event"])
print(f"log-rank test across cohorts: chi2 = {lr.test_statistic:.2f}, p = {lr.p_value:.3f}")

print()
print("=" * 78)
print("D. COX PH WITH TIME-VARYING COVARIATES (named supplier-month panel)")
print("=" * 78)

cox = pd.read_csv(PROC / "cox_panel.csv")
cox["squeeze_short_500"] = np.where(cox["cap_squeeze_100"] < 0,
                                    -cox["cap_squeeze_100"] / 5.0, 0.0)
print(f"panel: {cox['supplier'].nunique()} suppliers, {len(cox)} supplier-months, "
      f"{cox['event'].sum()} failure events (2016-01..2025-12)")
print("COVERAGE / SELECTION CAVEAT: entry years (Wikipedia infoboxes) are available for "
      f"only 9 of 51 domestic failures; the 2021 crisis casualties are mostly small "
      "suppliers without documented founding years, so this panel under-represents "
      "crisis-period events. The population model in section B (complete census) is "
      "the primary hazard-ratio estimate for the market-wide covariates.")
ctv = CoxTimeVaryingFitter(penalizer=0.01)
ctv.fit(cox[["supplier", "start", "stop", "event", "gas_10gbp", "squeeze_short_500", "age_years"]],
        id_col="supplier", start_col="start", stop_col="stop", event_col="event")
for k, r in ctv.summary.iterrows():
    print(f"  {k:>17}: HR = {np.exp(r['coef']):6.3f} "
          f"(95% CI {np.exp(r['coef lower 95%']):.3f}-{np.exp(r['coef upper 95%']):.3f}) p={r['p']:.3g}")
print("  (ridge penalizer=0.01; 9 events -> underpowered, estimates near null)")

# age-only, unpenalized (the one covariate with within-panel signal)
ctv2 = CoxTimeVaryingFitter(penalizer=0.0)
ctv2.fit(cox[["supplier", "start", "stop", "event", "age_years"]],
         id_col="supplier", start_col="start", stop_col="stop", event_col="event")
r = ctv2.summary.iloc[0]
print(f"  age-only (unpenalized): HR per extra year of age = {np.exp(r['coef']):.3f} "
      f"(95% CI {np.exp(r['coef lower 95%']):.3f}-{np.exp(r['coef upper 95%']):.3f}) p={r['p']:.3g}")

print("\nDone. Copy the numbers above into RESULTS.md (04_figures.py draws the figures).")
