#!/usr/bin/env python3
"""
UK-4 -- Stage 3: analysis on the LA x quarter / LA x month panels.

(i)   MEES diff-in-diff and event study around April 2018 (E-floor, new
      tenancies) and April 2020 (E-floor, all tenancies), treatment
      intensity = pre-policy F/G share of the certified stock.
(ii)  Event study around the 21 January 2026 Warm Homes Plan announcement
      (EPC C by 1 Oct 2030 for the PRS), treatment = share of certified
      stock rated D or below at 2025Q4.  SHORT POST-WINDOW: PPD to May 2026
      only, and the last ~2 months are provisional (registration lag).
(iii) Descriptive gradient: EPC band composition x IMD, possessions x EPC,
      lending x EPC.

All coefficients/SEs written to data/processed/analysis_results.txt and
event-study coefficient CSVs for 04_figures.py.  SEs clustered by LA
unless stated.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
OUT = open(PROC / "analysis_results.txt", "w")

BANDS = ["A", "B", "C", "D", "E", "F", "G"]


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.write(s + "\n")


def zscore(s):
    return (s - s.mean()) / s.std()


def event_study(df, dv, treat_col, time_col, base, group="la_code"):
    """Two-way FE event study with manually-built treat x period dummies
    (base period omitted -> coefficients identified relative to base;
    avoids patsy full-rank interaction expansion, which would be collinear
    with the unit FE and silently pinv'd)."""
    d = df.dropna(subset=[dv]).copy()
    periods = [p for p in sorted(d[time_col].unique()) if p != base]
    cols = {}
    for p in periods:
        cn = "es_" + str(p).replace("-", "_")
        d[cn] = d[treat_col] * (d[time_col] == p)
        cols[cn] = p
    f = f"{dv} ~ {' + '.join(cols)} + C({group}) + C({time_col})"
    m = smf.ols(f, data=d).fit(cov_type="cluster",
                               cov_kwds={"groups": d[group]})
    cf = pd.DataFrame({"period": [cols[c] for c in cols],
                       "beta": [m.params[c] for c in cols],
                       "se": [m.bse[c] for c in cols]}).sort_values("period")
    return m, cf


def cluster_ols(formula, df, group):
    m = smf.ols(formula, data=df).fit(
        cov_type="cluster", cov_kwds={"groups": df[group]})
    return m


# ==========================================================================
panel = pd.read_parquet(PROC / "panel_la_quarter.parquet")
# single-letter band columns shadow patsy's C() -- drop (cum_* kept)
panel = panel.drop(columns=[b for b in BANDS if b in panel.columns])
panel["qstr"] = panel["quarter"].astype(str)
pm = pd.read_parquet(PROC / "panel_la_month.parquet")

log("=" * 70)
log("UK-4 analysis run  (code/03_analysis.py)")
log("=" * 70)
log(f"quarterly panel: {len(panel):,} rows, {panel.la_code.nunique()} LAs, "
    f"{panel.quarter.min()}..{panel.quarter.max()}")
log(f"monthly panel:   {len(pm):,} rows, {pm.la_code.nunique()} LAs, "
    f"{pm.month.min()}..{pm.month.max()}")

# --------------------------------------------------------------------------
# Treatment intensities
# --------------------------------------------------------------------------
t17 = panel.loc[panel.qstr == "2017Q4",
                ["la_code", "share_FG", "share_D_below", "cum_total"]]
t17 = t17.rename(columns={"share_FG": "fg17", "share_D_below": "db17"})
t17["fg17_z"] = zscore(t17["fg17"])
t17["fg17_top"] = (t17["fg17"] >= t17["fg17"].quantile(0.75)).astype(int)
log(f"\nTreatment (2017Q4 certified stock): share F/G mean="
    f"{t17.fg17.mean():.4f} p25={t17.fg17.quantile(.25):.4f} "
    f"p75={t17.fg17.quantile(.75):.4f} max={t17.fg17.max():.4f}")

q = panel.merge(t17[["la_code", "fg17", "fg17_z", "fg17_top"]], on="la_code")
q["log_trans"] = np.log(q["n_trans"].where(q["n_trans"] > 0))
q["log_price"] = np.log(q["median_price"])
q["log_lend"] = np.log(q["lending_gbp"].where(q["lending_gbp"] > 0))

# ==========================================================================
# (i) MEES 2018 DiD  (window 2015Q1-2019Q4, post = 2018Q2+, pre-COVID)
# ==========================================================================
log("\n" + "=" * 70)
log("(i) MEES diff-in-diff -- continuous treatment = z(F/G share 2017Q4)")
log("=" * 70)
w18 = q[(q.quarter >= pd.Period("2015Q1")) & (q.quarter <= pd.Period("2019Q4"))].copy()
w18["post"] = (w18.quarter >= pd.Period("2018Q2")).astype(int)

for dv, lab in [("log_trans", "log transactions"),
                ("log_price", "log median price"),
                ("log_lend", "log mortgage stock (UKF)")]:
    d = w18.dropna(subset=[dv])
    m = cluster_ols(f"{dv} ~ fg17_z:post + C(la_code) + C(qstr)", d, "la_code")
    log(f"\n--- MEES-2018 DiD, {lab} ---  N={int(m.nobs):,}, "
        f"LAs={d.la_code.nunique()}, R2={m.rsquared:.3f}")
    p = "fg17_z:post"
    log(f"    beta(fg17_z x post18)={m.params[p]: .4f}  se={m.bse[p]:.4f}  "
        f"t={m.tvalues[p]: .2f}  p={m.pvalues[p]:.4f}")

# MEES 2020 DiD (window 2019Q1-2021Q4, post = 2020Q2+) -- COVID-CONFOUNDED
log("\nNOTE: April-2020 phase coincides exactly with the first COVID-19 "
    "lockdown (HMLR transactions collapse 2020Q2); the 2020 DiD below is "
    "reported for completeness but is NOT interpretable as a clean MEES effect.")
w20 = q[(q.quarter >= pd.Period("2019Q1")) & (q.quarter <= pd.Period("2021Q4"))].copy()
w20["post"] = (w20.quarter >= pd.Period("2020Q2")).astype(int)
for dv, lab in [("log_trans", "log transactions"),
                ("log_price", "log median price"),
                ("log_lend", "log mortgage stock (UKF)")]:
    d = w20.dropna(subset=[dv])
    m = cluster_ols(f"{dv} ~ fg17_z:post + C(la_code) + C(qstr)", d, "la_code")
    p = "fg17_z:post"
    log(f"--- MEES-2020 DiD (COVID-confounded), {lab} ---  N={int(m.nobs):,}  "
        f"beta={m.params[p]: .4f}  se={m.bse[p]:.4f}  p={m.pvalues[p]:.4f}")

# --------------------------------------------------------------------------
# MEES event study (top-quartile F/G LAs vs rest), base 2018Q1
# --------------------------------------------------------------------------
log("\n--- MEES event study: top-quartile F/G share (2017Q4) x quarter, "
    "base 2018Q1, 2016Q1-2019Q4 ---")
es = q[(q.quarter >= pd.Period("2016Q1")) & (q.quarter <= pd.Period("2019Q4"))].copy()
base = "2018Q1"
rows = {}
for dv in ["log_trans", "log_price", "log_lend"]:
    m, cf = event_study(es, dv, "fg17_top", "qstr", base)
    cf = cf.rename(columns={"period": "quarter"})
    rows[dv] = cf
    sig = cf[cf.beta.abs() > 1.96 * cf.se]
    log(f"    {dv}: {len(cf)} coefficients, N={int(m.nobs):,}; "
        f"significant at 5%: {list(sig.quarter)}")
cf_all = pd.concat([c.assign(outcome=k) for k, c in rows.items()])
cf_all.to_csv(PROC / "es_mees_coefs.csv", index=False)

# extended lending event study through 2021Q4 (captures April-2020 phase,
# COVID caveat applies from 2020Q2)
ext = q[(q.quarter >= pd.Period("2016Q1")) & (q.quarter <= pd.Period("2021Q4"))]
m, cf = event_study(ext, "log_lend", "fg17_top", "qstr", base)
cf.rename(columns={"period": "quarter"}).to_csv(
    PROC / "es_mees_lending_ext.csv", index=False)
log(f"    extended lending ES (2016Q1-2021Q4): N={int(m.nobs):,} saved")

# ==========================================================================
# (ii) Jan-2026 announcement event study (monthly, short window)
# ==========================================================================
log("\n" + "=" * 70)
log("(ii) 21 Jan 2026 Warm Homes Plan announcement -- monthly event study")
log("=" * 70)
pm["log_trans"] = np.log(pm["n_trans"].where(pm["n_trans"] > 0))
pm["log_price"] = np.log(pm["median_price"])
pm["db25_z"] = zscore(pm["share_D_below_2025q4"])
pm["db25_top"] = (pm["share_D_below_2025q4"]
                  >= pm["share_D_below_2025q4"].quantile(0.75)).astype(int)
pm["mstr"] = pm["month"].astype(str)

w26 = pm[(pm.month >= pd.Period("2025-01", freq="M"))
         & (pm.month <= pd.Period("2026-05", freq="M"))].copy()
national = w26.groupby("mstr")["n_trans"].sum()
log("\nNational monthly category-A transaction counts (registration lag "
    "makes the final ~2 months provisional):")
for k, v in national.items():
    log(f"    {k}: {v:,.0f}")

base_m = "2025-12"
rows = {}
for dv in ["log_trans", "log_price"]:
    m, cf = event_study(w26, dv, "db25_z", "mstr", base_m)
    cf = cf.rename(columns={"period": "month"})
    rows[dv] = cf
    log(f"\n--- 2026 announcement ES, {dv}, z(share D-or-below 2025Q4), "
        f"base {base_m} ---  N={int(m.nobs):,}, "
        f"LAs={w26.dropna(subset=[dv]).la_code.nunique()}")
    for _, r in cf.iterrows():
        star = "*" if abs(r.beta) > 1.96 * r.se else " "
        log(f"    {r.month}: beta={r.beta: .4f}  se={r.se:.4f} {star}")
cf_all = pd.concat([c.assign(outcome=k) for k, c in rows.items()])
cf_all.to_csv(PROC / "es_2026_coefs.csv", index=False)

# simple post-announcement DiD on the same window (post = Feb-May 2026)
w26["post"] = (w26.month >= pd.Period("2026-02", freq="M")).astype(int)
for dv in ["log_trans", "log_price"]:
    d = w26.dropna(subset=[dv])
    m = cluster_ols(f"{dv} ~ db25_z:post + C(la_code) + C(mstr)", d, "la_code")
    p = "db25_z:post"
    log(f"--- 2026 announcement DiD, {dv} ---  N={int(m.nobs):,}  "
        f"beta={m.params[p]: .4f}  se={m.bse[p]:.4f}  p={m.pvalues[p]:.4f}")

# ==========================================================================
# (iii) Distributional descriptives
# ==========================================================================
log("\n" + "=" * 70)
log("(iii) EPC x IMD gradient and related descriptives")
log("=" * 70)
snap = panel[panel.qstr == "2025Q4"].dropna(subset=["imd_decile_la"]).copy()
comp = (snap.assign(imd_decile_la=snap.imd_decile_la.astype(int))
        .groupby("imd_decile_la")[[f"cum_{b}" for b in BANDS]].sum())
shares = comp.div(comp.sum(axis=1), axis=0)
shares.columns = BANDS
shares.to_csv(PROC / "fig1_epc_by_imd_decile.csv")
log("\nEPC band shares of certified stock (2025Q4 cumulative) by LA IMD "
    "decile (England; 10 = most deprived LAs):")
log(shares.round(4).to_string())
db = shares[["D", "E", "F", "G"]].sum(axis=1)
efg = shares[["E", "F", "G"]].sum(axis=1)
log(f"\nshare D-or-below: decile 1 (least deprived)={db.loc[1]:.4f}  "
    f"decile 10 (most deprived)={db.loc[10]:.4f}  gap={db.loc[10]-db.loc[1]: .4f}")
log(f"share E/F/G:      decile 1={efg.loc[1]:.4f}  decile 10={efg.loc[10]:.4f}")

snap["imd_z"] = zscore(snap["imd_score"])
m = smf.ols("share_D_below ~ imd_z", data=snap).fit(cov_type="HC1")
log(f"\nOLS cross-LA (2025Q4): share_D_below ~ z(IMD score): "
    f"beta={m.params['imd_z']:.4f} se={m.bse['imd_z']:.4f} "
    f"p={m.pvalues['imd_z']:.4g} N={int(m.nobs)} R2={m.rsquared:.3f}")
m = smf.ols("share_FG ~ imd_z", data=snap).fit(cov_type="HC1")
log(f"OLS cross-LA (2025Q4): share_FG ~ z(IMD score): "
    f"beta={m.params['imd_z']:.4f} se={m.bse['imd_z']:.4f} "
    f"p={m.pvalues['imd_z']:.4g} N={int(m.nobs)}")

# possessions gradient (2019, pre-COVID year): mortgage claims per 1,000
# certified dwellings vs F/G share
p19 = panel[panel.qstr.isin(["2019Q1", "2019Q2", "2019Q3", "2019Q4"])]
pg = (p19.groupby("la_code")
      .agg(claims=("mortgage_claims", "sum"),
           cum_total=("cum_total", "last"),
           share_FG=("share_FG", "last"),
           imd_score=("imd_score", "last")).dropna())
pg["claims_rate"] = 1000 * pg["claims"] / pg["cum_total"]
pg["fg_z"] = zscore(pg["share_FG"])
pg["imd_z"] = zscore(pg["imd_score"])
m = smf.ols("claims_rate ~ fg_z + imd_z", data=pg).fit(cov_type="HC1")
log(f"\nMortgage possession claims per 1,000 certified dwellings (2019) ~ "
    f"z(F/G share) + z(IMD): beta_FG={m.params['fg_z']:.4f} "
    f"se={m.bse['fg_z']:.4f} p={m.pvalues['fg_z']:.4g}; "
    f"beta_IMD={m.params['imd_z']:.4f} se={m.bse['imd_z']:.4f} "
    f"p={m.pvalues['imd_z']:.4g}; N={int(m.nobs)}")

# lending gradient (2021Q4 cross-section): mortgage stock per certified
# dwelling vs share D-or-below, IMD control
l21 = panel[panel.qstr == "2021Q4"].dropna(
    subset=["lending_gbp", "imd_score"]).copy()
l21["lend_per_dwe"] = l21["lending_gbp"] / l21["cum_total"]
l21["db_z"] = zscore(l21["share_D_below"])
l21["imd_z"] = zscore(l21["imd_score"])
m = smf.ols("np.log(lend_per_dwe) ~ db_z + imd_z", data=l21).fit(cov_type="HC1")
log(f"\nlog(mortgage stock per certified dwelling, 2021Q4) ~ z(share D-) + "
    f"z(IMD): beta_D={m.params['db_z']:.4f} se={m.bse['db_z']:.4f} "
    f"p={m.pvalues['db_z']:.4g}; beta_IMD={m.params['imd_z']:.4f} "
    f"se={m.bse['imd_z']:.4f} p={m.pvalues['imd_z']:.4g}; N={int(m.nobs)}")
l21[["la_code", "la_name", "lend_per_dwe", "share_D_below", "imd_score"]].to_csv(
    PROC / "lending_cross_section_2021q4.csv", index=False)

# Wales-only descriptive: WIMD 2019 rank (not comparable to English IMD)
import zipfile
with zipfile.ZipFile(ROOT / "data" / "raw" / "ONSPD_FEB_2026.zip") as z:
    with z.open("Documents/IMD lookup WA as at 12_19.csv") as f:
        wimd = pd.read_csv(f)
wla = (wimd.groupby("ladcd")["wimd_2019"].mean().rename("mean_wimd_rank")
       .reset_index().rename(columns={"ladcd": "la_code"}))
wsnap = (panel[(panel.qstr == "2025Q4")
               & panel.la_code.str.startswith("W")]
         .merge(wla, on="la_code"))
rho = wsnap[["mean_wimd_rank", "share_D_below"]].corr(method="spearman").iloc[0, 1]
log(f"\nWales (22 LAs, 2025Q4): Spearman corr of mean WIMD-2019 LSOA rank "
    f"(low rank = more deprived) with share D-or-below: rho={rho:.3f} "
    f"(negative = more deprived Welsh LAs have more D-or-below stock); "
    f"N={len(wsnap)}")

OUT.close()
print("\nDONE -> data/processed/analysis_results.txt")
