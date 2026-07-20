"""UK-17 (CR-2) Stage-0 identification checks.

Named checks (from the CR-2 section of NEXT-WAVE-CREDIT.md):
  S0.1 Existence and coverage: monthly counts by instrument (bankruptcy, DRO, IVA),
       NSA and SA, spanning all five dated reforms with adequate pre/post windows.
  S0.2 The April 2024 fee-abolition discontinuity is observable in the real series
       (the design's treatment must be visible, including the fee-only window
       April to June 2024 before the June 2024 ceiling change).
  S0.3 The substitution margin is observable: bankruptcy and IVA monthly series are
       complete over the reform window (no gaps).
  S0.4 Pre-period depth for the ITS / seasonal counterfactual (DRO months pre-treatment).
  S0.5 LA-level long-difference feasibility: DRO counts by local authority for
       2023/2024/2025, suppression audit, and the join to IMD 2019 LAD codes
       (match rate printed; England only).
  S0.6 Provider-level IO: new IVA registrations by firm exist; concentration measured;
       whether firm-level termination outcomes are published is checked, not assumed.
  S0.7 Breathing Space monthly granularity confirmed (the G1 confirmation flagged in
       the proposal) and Scotland/NI comparator tables present.

All numbers printed are computed from the raw files in data/raw/. SEED not needed
(no stochastic step). Output: results/stage0.json.
"""

import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
RAW = BASE / "data" / "raw"
RESULTS = BASE / "results"
RESULTS.mkdir(exist_ok=True)

out = {"candidate": "CR-2 / UK-17", "run_date": "2026-07-20", "checks": {}}


def to_num(x):
    """Insolvency Service shorthand: [z] not applicable, [x] not available,
    [c] confidential, [low] suppressed low count. All -> NaN."""
    if isinstance(x, str):
        x = x.replace(",", "").strip()
        if x.startswith("["):
            return np.nan
        try:
            return float(x)
        except ValueError:
            return np.nan
    return float(x) if pd.notna(x) else np.nan


print("=" * 78)
print("UK-17 (CR-2) STAGE-0: DRO fee abolition / eligibility cliffs")
print("=" * 78)

# ---------------------------------------------------------------- S0.1 coverage
lr = pd.read_csv(RAW / "individual_insolvency_longrun_jun2026.csv")
lr["date"] = pd.PeriodIndex(lr["period"], freq="M")
lr = lr.sort_values("date").reset_index(drop=True)
for c in lr.columns:
    if c.startswith("EW_"):
        lr[c] = lr[c].map(to_num)

n_months = len(lr)
span = (str(lr['date'].iloc[0]), str(lr['date'].iloc[-1]))
full_index = pd.period_range(lr["date"].iloc[0], lr["date"].iloc[-1], freq="M")
gaps = len(full_index) - n_months

dro = lr.set_index("date")["EW_DRO_NSA"]
bank = lr.set_index("date")["EW_bankruptcy_NSA"]
iva = lr.set_index("date")["EW_IVA_NSA"]
dro_first = str(dro.dropna().index[0])

reforms = {
    "2021-06 DRO criteria widening": "2021-06",
    "2023-02 DRO hubs": "2023-02",
    "2023-10 FCA debt-packager referral ban in force": "2023-10",
    "2024-04 fee abolition (6 April 2024)": "2024-04",
    "2024-06 ceiling GBP30k->50k + vehicle limit (28 June 2024)": "2024-06",
}
reform_windows = {}
for name, p in reforms.items():
    p = pd.Period(p, freq="M")
    pre = int(((dro.dropna().index) < p).sum())
    post = int(((dro.dropna().index) >= p).sum())
    reform_windows[name] = {"months_pre": pre, "months_post": post}

s01 = {
    "months": n_months,
    "span": span,
    "calendar_gaps": gaps,
    "instruments": ["bankruptcy", "DRO", "IVA"],
    "sa_and_nsa": bool("EW_DRO_SA" in lr.columns and "EW_DRO_NSA" in lr.columns),
    "dro_series_first_month": dro_first,
    "reform_windows": reform_windows,
}
out["checks"]["S0_1_coverage"] = s01
print(f"\nS0.1 monthly long-run series: {span[0]} to {span[1]} ({n_months} months, "
      f"{gaps} calendar gaps); DRO series starts {dro_first}")
for k, v in reform_windows.items():
    print(f"      {k}: {v['months_pre']} months pre, {v['months_post']} months post")

# ------------------------------------------------- S0.2 April 2024 discontinuity
def w(series, a, b):
    return series.loc[pd.Period(a, "M"):pd.Period(b, "M")]

mar24 = float(dro[pd.Period("2024-03", "M")])
apr24 = float(dro[pd.Period("2024-04", "M")])
may24 = float(dro[pd.Period("2024-05", "M")])
jun24 = float(dro[pd.Period("2024-06", "M")])
q1_24 = float(w(dro, "2024-01", "2024-03").mean())
q2_24 = float(w(dro, "2024-04", "2024-06").mean())
pre12 = float(w(dro, "2023-04", "2024-03").mean())
post12 = float(w(dro, "2024-04", "2025-03").mean())
cy2023 = float(w(dro, "2023-01", "2023-12").sum())
cy2024 = float(w(dro, "2024-01", "2024-12").sum())
jump_q = 100 * (q2_24 / q1_24 - 1)
jump_12 = 100 * (post12 / pre12 - 1)
jump_cy = 100 * (cy2024 / cy2023 - 1)
jump_maytomar = 100 * (may24 / mar24 - 1)

s02 = {
    "dro_2024_03": mar24, "dro_2024_04": apr24, "dro_2024_05": may24, "dro_2024_06": jun24,
    "mean_2024Q1": q1_24, "mean_2024Q2_fee_only_window": q2_24,
    "pct_jump_Q2_vs_Q1_2024": jump_q,
    "pct_jump_may24_vs_mar24": jump_maytomar,
    "mean_12m_pre": pre12, "mean_12m_post": post12, "pct_jump_12m": jump_12,
    "dro_cy2023": cy2023, "dro_cy2024": cy2024, "pct_jump_cy2024_vs_cy2023": jump_cy,
    "fee_only_window_months": 3,
}
out["checks"]["S0_2_april2024_discontinuity"] = s02
print(f"\nS0.2 fee abolition (NSA DROs): Mar24={mar24:.0f} Apr24={apr24:.0f} "
      f"May24={may24:.0f} Jun24={jun24:.0f}")
print(f"      2024Q2 (fee-only window) vs 2024Q1 mean: {q1_24:.0f} -> {q2_24:.0f} "
      f"({jump_q:+.1f}%)  |  May24 vs Mar24: {jump_maytomar:+.1f}%")
print(f"      12m post vs 12m pre mean: {pre12:.0f} -> {post12:.0f} ({jump_12:+.1f}%)")
print(f"      calendar 2024 vs 2023: {cy2023:.0f} -> {cy2024:.0f} ({jump_cy:+.1f}%) "
      f"[proposal cross-check: ~45,917, +41%]")

# ---------------------------------------------------- S0.3 substitution margin
win = slice(pd.Period("2019-01", "M"), pd.Period("2026-06", "M"))
s03 = {}
for nm, s in [("bankruptcy", bank), ("IVA", iva)]:
    sw = s.loc[win]
    s03[nm] = {
        "missing_months_2019_2026": int(sw.isna().sum()),
        "mean_12m_pre_apr24": float(w(s, "2023-04", "2024-03").mean()),
        "mean_12m_post_apr24": float(w(s, "2024-04", "2025-03").mean()),
    }
    s03[nm]["pct_change_12m"] = 100 * (
        s03[nm]["mean_12m_post_apr24"] / s03[nm]["mean_12m_pre_apr24"] - 1)
out["checks"]["S0_3_substitution_margin"] = s03
print("\nS0.3 substitution margin (12m pre -> 12m post Apr-2024, NSA):")
for nm, v in s03.items():
    print(f"      {nm}: {v['mean_12m_pre_apr24']:.0f} -> {v['mean_12m_post_apr24']:.0f} "
          f"({v['pct_change_12m']:+.1f}%), missing months 2019-2026: "
          f"{v['missing_months_2019_2026']}")

# ----------------------------------------------------- S0.4 pre-period depth
dro_pre_months = int((dro.dropna().index < pd.Period("2024-04", "M")).sum())
out["checks"]["S0_4_preperiod_depth"] = {"dro_months_before_2024_04": dro_pre_months}
print(f"\nS0.4 ITS pre-period: {dro_pre_months} monthly DRO observations before 2024-04")

# ------------------------------------------------------------- S0.5 LA x IMD
loc_raw = pd.read_excel(RAW / "insolvencies_by_location_2015_2025.xlsx",
                        sheet_name="Table_3a", header=None)
hdr_row = loc_raw.index[loc_raw[0].astype(str).str.strip() == "Code"][0]
cols = loc_raw.iloc[hdr_row].tolist()
la = loc_raw.iloc[hdr_row + 1:].copy()
la.columns = [str(c).replace(".0", "") if not isinstance(c, str) else c for c in cols]
la = la.rename(columns=lambda c: c.strip() if isinstance(c, str) else c)
la = la[la["Code"].notna() & la["Code"].astype(str).str.match(r"^[EW]\d{8}")]
geo_counts = la["Geography"].value_counts().to_dict()
lad_mask = la["Code"].astype(str).str.match(r"^(E0[6789]|W06)")
lads = la[lad_mask].copy()
for y in ["2023", "2024", "2025"]:
    lads[y] = lads[y].map(to_num)
supp = {y: int(lads[y].isna().sum()) for y in ["2023", "2024", "2025"]}
n_lads = len(lads)
eng_lads = lads[lads["Code"].astype(str).str.startswith("E")]

imd = pd.read_excel(RAW / "imd2019_file10_la_summaries.xlsx", sheet_name="IMD")
imd_codes = set(imd["Local Authority District code (2019)"].astype(str))
eng_codes = set(eng_lads["Code"].astype(str))
matched = eng_codes & imd_codes
match_rate_loc = 100 * len(matched) / len(eng_codes)
match_rate_imd = 100 * len(matched) / len(imd_codes)

la_total_2024 = float(eng_lads["2024"].sum() + lads[lads["Code"].astype(str).str.startswith("W")]["2024"].sum())
coherence = 100 * la_total_2024 / cy2024

s05 = {
    "geography_rows": geo_counts,
    "n_lads_EW": n_lads,
    "n_english_lads": len(eng_lads),
    "suppressed_or_na_dro_cells": supp,
    "imd_2019_lads": len(imd_codes),
    "join_matched": len(matched),
    "match_rate_pct_of_location_english_lads": match_rate_loc,
    "match_rate_pct_of_imd_lads": match_rate_imd,
    "la_dro_2024_sum_EW": la_total_2024,
    "longrun_dro_cy2024": cy2024,
    "coherence_pct": coherence,
}
out["checks"]["S0_5_la_imd_join"] = s05
print(f"\nS0.5 LA-level DROs (Table 3a): {n_lads} E&W lower-tier LADs "
      f"({len(eng_lads)} English); suppressed/NA DRO cells 2023/24/25: "
      f"{supp['2023']}/{supp['2024']}/{supp['2025']}")
print(f"      IMD 2019 join: {len(matched)}/{len(eng_codes)} English LADs matched "
      f"({match_rate_loc:.1f}%); covers {match_rate_imd:.1f}% of IMD's {len(imd_codes)} LADs")
print(f"      coherence: LA-table 2024 DRO sum {la_total_2024:.0f} = "
      f"{coherence:.1f}% of long-run CSV calendar-2024 total {cy2024:.0f}")

# --------------------------------------------------------- S0.6 provider table
pr_raw = pd.read_excel(RAW / "iva_outcomes_providers_2025.xlsx",
                       sheet_name="Table_3", header=None)
hdr_idx = pr_raw.index[pr_raw[0].astype(str).str.strip() == "Firm"][0]
hdr_vals = [str(v).replace(".0", "") for v in pr_raw.iloc[hdr_idx].tolist()]
term_cols = [v for v in hdr_vals if "terminat" in v.lower()]
pr = pr_raw.iloc[hdr_idx + 1:].copy()
pr.columns = hdr_vals
pr = pr[pr["Firm"].notna() & ~pr["Firm"].astype(str).str.lower().str.contains(
    "total|all firms|source|note|nan")]
n_firms = len(pr)

annual_cols = [c for c in pr.columns if re.match(r"^20(1[5-9]|2[0-5])$", c)]
monthly_cols = [c for c in pr.columns if re.match(r"^[A-Z][a-z]{2} 20\d\d$", c)]
conc = {}
if annual_cols:
    for c in annual_cols + monthly_cols:
        pr[c] = pr[c].map(to_num)
    recent = [c for c in annual_cols if c in ("2023", "2024", "2025")]
    tot = pr[recent].sum().sum()
    by_firm = pr[recent].sum(axis=1).sort_values(ascending=False)
    conc = {
        "registrations_2023_2025_total": float(tot),
        "top5_share_pct": float(100 * by_firm.head(5).sum() / tot),
        "top1_share_pct": float(100 * by_firm.head(1).sum() / tot),
    }

s06 = {
    "header_row_index": int(hdr_idx),
    "n_firms": n_firms,
    "annual_registration_columns": annual_cols,
    "monthly_registration_columns_span": (
        [monthly_cols[0], monthly_cols[-1]] if monthly_cols else None),
    "n_monthly_registration_columns": len(monthly_cols),
    "firm_level_termination_columns": term_cols,
    "firm_level_terminations_published": bool(term_cols),
    "concentration": conc,
}
out["checks"]["S0_6_provider_io"] = s06
print(f"\nS0.6 IVA providers (Table 3): {n_firms} firms; annual registration columns "
      f"{annual_cols[0]}-{annual_cols[-1]}; monthly firm-level registrations "
      f"{monthly_cols[0]} to {monthly_cols[-1]} ({len(monthly_cols)} months)")
print(f"      firm-level termination columns: "
      f"{term_cols if term_cols else 'NONE (aggregate Table 2 cohort rates only)'}")
if conc:
    print(f"      2023-2025 registrations total {conc['registrations_2023_2025_total']:.0f}; "
          f"top-5 share {conc['top5_share_pct']:.1f}%, top-1 {conc['top1_share_pct']:.1f}%")

# ---------------------------------------- S0.7 breathing space + comparators
bs = lr.set_index("date")["EW_total_breathing_space_NSA"].dropna()
mx = pd.read_excel(RAW / "individual_insolvency_tables_jun2026.xlsx",
                   sheet_name="Contents", header=None)
contents_txt = " | ".join(mx.fillna("").astype(str).values.ravel())
has_scot = "Scotland" in contents_txt
has_ni = "Northern Ireland" in contents_txt
ward = pd.read_csv(RAW / "insolvencies_by_ward_timeseries_2015_2025.csv")
s07 = {
    "breathing_space_first_month": str(bs.index[0]),
    "breathing_space_last_month": str(bs.index[-1]),
    "breathing_space_months": int(len(bs)),
    "breathing_space_mean_2026H1": float(w(bs, "2026-01", "2026-06").mean()),
    "scotland_tables_in_monthly_workbook": has_scot,
    "ni_tables_in_monthly_workbook": has_ni,
    "ward_csv_rows": int(len(ward)),
    "ward_csv_cols": int(ward.shape[1]),
}
out["checks"]["S0_7_breathing_space_comparators"] = s07
print(f"\nS0.7 Breathing Space monthly: {s07['breathing_space_first_month']} to "
      f"{s07['breathing_space_last_month']} ({s07['breathing_space_months']} months; "
      f"2026H1 mean {s07['breathing_space_mean_2026H1']:.0f}/month)")
print(f"      Scotland tables in monthly workbook: {has_scot}; NI tables: {has_ni}; "
      f"ward CSV loads: {len(ward)} rows x {ward.shape[1]} cols")

# ------------------------------------------------------------------- verdict
conditions = {
    "monthly_series_complete_no_gaps": gaps == 0,
    "all_five_reforms_inside_coverage_with_12m_windows": all(
        v["months_pre"] >= 12 and v["months_post"] >= 12 for v in reform_windows.values()),
    "april2024_jump_observable": jump_q > 25,
    "substitution_series_complete": all(
        v["missing_months_2019_2026"] == 0 for v in s03.values()),
    "preperiod_depth_60m_plus": dro_pre_months >= 60,
    "la_imd_join_above_90pct": match_rate_loc > 90,
    "la_coherence_within_10pct": abs(coherence - 100) < 10,
    "provider_table_usable": n_firms >= 10 and bool(annual_cols),
}
all_pass = all(conditions.values())
verdict = "PASS" if all_pass else "MARGINAL"
out["conditions"] = conditions
out["verdict"] = verdict
out["notes"] = [
    "Fee-only identification window is 2024-04 to 2024-06 (3 months) before the "
    "2024-06-28 ceiling change; both reforms otherwise pool. This is a design fact, "
    "not a blocker: the ITS uses both dated steps.",
    "Firm-level termination outcomes: " + (
        "published in Table 3 alongside registrations." if term_cols else
        "NOT published at firm level in the 2025 edition; RQ3 provider-outcome analysis "
        "scopes to registration concentration + aggregate termination cohorts (Table 2), "
        "or earlier editions if they carry firm-level outcomes."),
    "IMD 2019 uses 2019 LAD boundaries; unmatched current LADs are the post-2019 "
    "mergers; aggregation crosswalk needed at G1 (standard, deterministic).",
]

print("\n" + "=" * 78)
for k, v in conditions.items():
    print(f"  {'PASS' if v else 'FLAG'}  {k}")
print(f"\nSTAGE-0 VERDICT: {verdict}")
print("=" * 78)

with open(RESULTS / "stage0.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print(f"\nWritten: {RESULTS / 'stage0.json'}")
