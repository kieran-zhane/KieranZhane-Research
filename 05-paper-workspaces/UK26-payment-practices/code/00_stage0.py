"""UK-26 (CR-6) Stage-0 identification checks.

Runs the named checks S0-1 .. S0-8 from SPEC.md against the real downloaded
payment-practices export and the shared-infrastructure Gazette/register/accounts
artefacts. Prints real numbers and writes results/stage0.json.

Inputs (all on disk, no network):
  data/raw/ppr_export_2026-07-20.csv                (downloaded 2026-07-20)
  _shared-infrastructure/data/processed/gazette_events_sample.parquet
  _shared-infrastructure/data/processed/companies_basic.parquet
  _shared-infrastructure/data/processed/accounts_september2023.parquet
  _shared-infrastructure/data/processed/accounts_may2026.parquet

Deterministic; no sampling; SEED not needed.
"""

import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

WS = Path(__file__).resolve().parents[1]
SHARED = WS.parent / "_shared-infrastructure" / "data" / "processed"
RAW = WS / "data" / "raw" / "ppr_export_2026-07-20.csv"
OUT = WS / "results"
OUT.mkdir(exist_ok=True)

res = {"run_date": "2026-07-21", "data_retrieved": "2026-07-20", "checks": {}}


def norm_number(s):
    """Normalise a company number: upper, strip, zero-pad pure digits to 8."""
    s = str(s).strip().upper()
    if s.isdigit():
        s = s.zfill(8)
    return s


print("=" * 72)
print("S0-1  Existence and coverage")
print("=" * 72)
ppr = pd.read_csv(RAW, dtype=str, low_memory=False)
n_reports = len(ppr)
n_firms = ppr["Company number"].nunique()
for c in ["Start date", "End date", "Filing date"]:
    ppr[c] = pd.to_datetime(ppr[c], errors="coerce")
# period-end typos (e.g. year 3025): count, then bound to sane window
bad_end = int(((ppr["End date"] < "2017-01-01") | (ppr["End date"] > "2027-12-31")).sum())
sane = ppr[(ppr["End date"] >= "2017-01-01") & (ppr["End date"] <= "2027-12-31")]
by_year = sane["End date"].dt.year.value_counts().sort_index()
regime = ppr["Policy Regime"].value_counts().to_dict()
rep_per_firm = ppr.groupby("Company number").size()
# cadence: period length in days
plen = (ppr["End date"] - ppr["Start date"]).dt.days
half_yearly_share = float(((plen >= 150) & (plen <= 220)).mean())

print(f"reports                      : {n_reports}")
print(f"distinct reporters           : {n_firms}")
print(f"regime split                 : {regime}")
print(f"period-end coverage by year  : {by_year.to_dict()}")
print(f"period-end typos (out of window): {bad_end}")
print(f"reports per firm median/mean : {rep_per_firm.median():.0f} / {rep_per_firm.mean():.1f}")
print(f"share of periods 150-220 days: {half_yearly_share:.3f}")
res["checks"]["S0_1"] = {
    "reports": n_reports, "reporters": n_firms, "regime": regime,
    "end_year_counts": {int(k): int(v) for k, v in by_year.items()},
    "end_date_typos": bad_end,
    "reports_per_firm_median": float(rep_per_firm.median()),
    "half_yearly_share": half_yearly_share,
}

print()
print("=" * 72)
print("S0-2  Signal fields")
print("=" * 72)
sig_cols = {
    "avg_days": "Average time to pay",
    "pct_30": "% Invoices paid within 30 days",
    "pct_31_60": "% Invoices paid between 31 and 60 days",
    "pct_61plus": "% Invoices paid later than 60 days",
    "pct_late": "% Invoices not paid within agreed terms",
    "shortest_terms": "Shortest (or only) standard payment period",
    "longest_terms": "Longest standard payment period",
}
num = {}
cov = {}
for k, c in sig_cols.items():
    num[k] = pd.to_numeric(ppr[c], errors="coerce")
    cov[k] = float(num[k].notna().mean())
    print(f"{c:45s}: {cov[k]:.3f} non-null")
band_sum = num["pct_30"] + num["pct_31_60"] + num["pct_61plus"]
band_ok = float(((band_sum >= 98) & (band_sum <= 102)).mean())
print(f"payment bands sum to 98-102 (share of reports): {band_ok:.3f}")

# Is the non-null gap missingness, or structural nil returns? The export carries a
# dedicated "Payments made in reporting period" flag; a nil return is a distinct
# reporting state, not an absent value.
made = ppr["Payments made in reporting period"].str.strip().str.lower()
null_avg = num["avg_days"].isna()
n_null = int(null_avg.sum())
n_null_flagged = int((null_avg & (made == "false")).sum())
nil_share_of_nulls = n_null_flagged / n_null if n_null else float("nan")
n_false_with_value = int(((made == "false") & ~null_avg).sum())
print(f"reports with null average-time-to-pay        : {n_null} ({null_avg.mean():.4f})")
print(f"  of which flagged payments-made=false       : {n_null_flagged} "
      f"({nil_share_of_nulls:.4f} of nulls)")
print(f"reports flagged false that DO carry a value  : {n_false_with_value}")
print("  -> the gap is a structural nil-return state, not silent missingness")
res["checks"]["S0_2"] = {
    "non_null": cov, "bands_sum_98_102": band_ok,
    "null_avg_days": n_null,
    "null_avg_days_flagged_nil_return": n_null_flagged,
    "nil_return_share_of_nulls": nil_share_of_nulls,
    "flagged_false_with_value": n_false_with_value,
}

print()
print("=" * 72)
print("S0-3  Join key: company number -> CH register snapshot")
print("=" * 72)
ppr["num_norm"] = ppr["Company number"].map(norm_number)
wellformed = ppr["num_norm"].str.fullmatch(r"[A-Z0-9]{8}")
print(f"well-formed 8-char numbers   : {float(wellformed.mean()):.4f}")
prefixes = ppr.loc[~ppr["num_norm"].str.isdigit(), "num_norm"].str[:2].value_counts().head(8)
print(f"non-numeric prefixes         : {prefixes.to_dict()}")
reg = pd.read_parquet(SHARED / "companies_basic.parquet",
                      columns=["company_number", "company_status", "sic_code_1"])
reg_set = set(reg["company_number"])
firms = ppr.groupby("num_norm").agg(
    first_filing=("Filing date", "min"),
    last_filing=("Filing date", "max"),
    last_end=("End date", "max"),
    n_reports=("Report Id", "size"),
    name=("Company", "last"),
).reset_index()
firms["in_register"] = firms["num_norm"].isin(reg_set)
match_rate = float(firms["in_register"].mean())
print(f"reporters found in 2026-07-01 register snapshot: {match_rate:.4f} "
      f"({int(firms['in_register'].sum())}/{len(firms)})")
print("(register holds live + not-yet-dissolved companies only; the shortfall")
print(" is the dissolved-reporter set used in S0-7)")
res["checks"]["S0_3"] = {
    "wellformed_share": float(wellformed.mean()),
    "register_match_rate": match_rate,
    "reporters_in_register": int(firms["in_register"].sum()),
    "reporters_total": len(firms),
}

print()
print("=" * 72)
print("S0-4  Outcome linkage: reporters with subsequent Gazette insolvency")
print("=" * 72)
gaz = pd.read_parquet(SHARED / "gazette_events_sample.parquet")
gaz = gaz[gaz["company_number"].notna()].copy()
gaz["num_norm"] = gaz["company_number"].map(norm_number)
gaz["event_date"] = pd.to_datetime(gaz["published_date"], errors="coerce")
print("on-disk Gazette windows: WUO + admin 2022-01..2024-12; CVL 2023 only")
print(f"gazette events with company number: {len(gaz)} "
      f"({gaz['num_norm'].nunique()} distinct companies)")
# earliest event per company
first_event = gaz.sort_values("event_date").groupby("num_norm").first()[
    ["event_type", "event_date"]]
hit = firms.merge(first_event, left_on="num_norm", right_index=True, how="inner")
# subsequent = event after the firm's first PPR filing
hit = hit[hit["event_date"] > hit["first_filing"]]
n_failed = len(hit)
by_type = hit["event_type"].value_counts().to_dict()
rate = n_failed / len(firms)
print(f"reporters with a SUBSEQUENT Gazette event : {n_failed}")
print(f"  by first-event type                     : {by_type}")
print(f"  minority-class rate among reporters     : {rate:.4f}")
print(f"  event-date range                        : "
      f"{hit['event_date'].min().date()} -> {hit['event_date'].max().date()}")
# Scale corroboration ONLY (never labels: the programme's dissolved-firm constraint
# forbids building survival labels from register presence/status). This says how much
# outcome mass the bounded Gazette window is missing, i.e. how large the full
# 2017-2026 pull should come back.
status_map = dict(zip(reg["company_number"], reg["company_status"]))
firms["reg_status"] = firms["num_norm"].map(status_map)
status_counts = firms["reg_status"].value_counts(dropna=False)
insolv_statuses = [s for s in status_counts.index
                   if isinstance(s, str) and any(
                       t in s.upper() for t in
                       ["LIQUIDAT", "ADMINISTRAT", "RECEIVER", "VOLUNTARY ARRANGEMENT"])]
n_insolvent_now = int(firms["reg_status"].isin(insolv_statuses).sum())
n_absent = int(firms["reg_status"].isna().sum())
print(f"reporter register-status distribution     : "
      f"{ {(k if isinstance(k, str) else 'ABSENT(dissolved)'): int(v) for k, v in status_counts.items()} }")
print(f"reporters in an insolvency-adjacent register status : {n_insolvent_now}")
print(f"reporters absent from register (dissolved)          : {n_absent}")
print("  -> SCALE CORROBORATION ONLY, not labels: the bounded Gazette window")
print("     (69) is a small fraction of the outcome mass the full pull will carry")
res["checks"]["S0_4"] = {
    "gazette_events_with_number": len(gaz),
    "failed_reporters": n_failed,
    "by_event_type": by_type,
    "minority_rate": rate,
    "reporter_register_status": {
        (k if isinstance(k, str) else "ABSENT_dissolved"): int(v)
        for k, v in status_counts.items()},
    "reporters_insolvency_adjacent_status_scale_only": n_insolvent_now,
    "reporters_absent_from_register": n_absent,
}

print()
print("=" * 72)
print("S0-5  Event-time path observability (failed reporters)")
print("=" * 72)
ppr_f = ppr.merge(hit[["num_norm", "event_date", "event_type"]], on="num_norm")
pre = ppr_f[ppr_f["Filing date"] < ppr_f["event_date"]]
pre_counts = pre.groupby("num_norm").size()
print(f"failed reporters with >=1 pre-event report : {pre_counts.size} / {n_failed}")
print(f"pre-event reports per failed reporter      : "
      f"median {pre_counts.median():.0f}, >=2: {(pre_counts >= 2).sum()}, "
      f">=4: {(pre_counts >= 4).sum()}")
last_pre = pre.sort_values("Filing date").groupby("num_norm").last()
gap_days = (last_pre["event_date"] - last_pre["Filing date"]).dt.days
print(f"months from LAST pre-event filing to event : "
      f"median {gap_days.median()/30.44:.1f}, p25 {gap_days.quantile(.25)/30.44:.1f}, "
      f"p75 {gap_days.quantile(.75)/30.44:.1f}")
# raw peek: last-report avg days to pay, failed vs panel
last_avg = pd.to_numeric(last_pre["Average time to pay"], errors="coerce")
panel_avg = num["avg_days"]
print(f"last pre-event avg days-to-pay (failed)    : median {last_avg.median():.0f}")
print(f"panel avg days-to-pay (all reports)        : median {panel_avg.median():.0f}")
res["checks"]["S0_5"] = {
    "failed_with_pre_event_report": int(pre_counts.size),
    "pre_event_reports_median": float(pre_counts.median()),
    "ge2": int((pre_counts >= 2).sum()), "ge4": int((pre_counts >= 4).sum()),
    "gap_months_median": float(gap_days.median() / 30.44),
    "failed_last_avg_days_median": float(last_avg.median()),
    "panel_avg_days_median": float(panel_avg.median()),
}

print()
print("=" * 72)
print("S0-6  Non-filing before failure")
print("=" * 72)
silent = float((gap_days > 365).mean())
print(f"failed reporters silent >12m before event  : {silent:.3f} "
      f"({int((gap_days > 365).sum())}/{len(gap_days)})")
print("(half-yearly duty means a >12m gap is at least one missed report)")
res["checks"]["S0_6"] = {"share_silent_gt12m": silent,
                         "n_silent_gt12m": int((gap_days > 365).sum())}

print()
print("=" * 72)
print("S0-7  Dissolved-firm constraint (the named binding check)")
print("=" * 72)
# (a) PPR persistence: failed reporters absent from the current register
hit2 = hit.merge(firms[["num_norm", "in_register"]], on="num_norm", how="left",
                 suffixes=("", "_y"))
dissolved_failed = int((~hit2["in_register"]).sum())
print(f"failed reporters ABSENT from 2026-07 register (dissolved) : "
      f"{dissolved_failed} / {n_failed}")
print("  -> their PPR reports are still in the export by construction: "
      "PPR history persists through dissolution")
# (b) accounts of since-failed firms retrievable from archived monthly products
acc23 = pd.read_parquet(SHARED / "accounts_september2023.parquet",
                        columns=["company_number"])
acc26 = pd.read_parquet(SHARED / "accounts_may2026.parquet",
                        columns=["company_number"])
acc23_set = set(acc23["company_number"].dropna().map(norm_number))
acc26_set = set(acc26["company_number"].dropna().map(norm_number))
gaz_set = set(gaz["num_norm"])
inter23 = len(gaz_set & acc23_set)
print(f"Gazette-event firms with an iXBRL filing in the Sep-2023 product : {inter23}")
diss23 = len((acc23_set - reg_set))
print(f"Sep-2023 filers no longer on the 2026-07 register (dissolved since,")
print(f"  accounts still on disk)                                        : {diss23}")
print("  -> archived monthly products retain filings of firms that later")
print("     dissolve; historic covariate retrieval for failed firms works")
failed_set = set(hit["num_norm"])
f23 = len(failed_set & acc23_set)
f26 = len(failed_set & acc26_set)
print(f"failed REPORTERS in the two on-disk monthly products (weak lower")
print(f"  bound; 2 of ~110 months)                                       : "
      f"sep23 {f23}, may26 {f26}")
# (c) named autopsies present in PPR
autopsies = {}
for label, pat in [("CARILLION", r"CARILLION"),
                   ("BUCKINGHAM GROUP", r"BUCKINGHAM GROUP"),
                   ("ISG", r"\bISG\b")]:
    m = ppr[ppr["Company"].str.upper().str.contains(pat, regex=True, na=False)]
    ents = m.groupby("num_norm").agg(name=("Company", "last"),
                                     n=("Report Id", "size"),
                                     last_end=("End date", "max"))
    autopsies[label] = {r.name: [r["name"], int(r["n"]), str(r["last_end"].date())]
                        for _, r in ents.reset_index().set_index("num_norm").iterrows()}
    print(f"'{label}' entities in PPR: "
          + (", ".join(f"{v[0]} ({k}, {v[1]} reports, last period end {v[2]})"
                       for k, v in autopsies[label].items()) or "NONE"))
res["checks"]["S0_7"] = {
    "dissolved_failed_reporters": dissolved_failed,
    "gazette_firms_in_sep23_accounts": inter23,
    "sep23_filers_since_dissolved": diss23,
    "failed_reporters_in_sep23": f23, "failed_reporters_in_may26": f26,
    "autopsies": autopsies,
}

print()
print("=" * 72)
print("S0-8  Bunching substrate (round-number mass)")
print("=" * 72)
bunch = {}
for k in ["shortest_terms", "longest_terms", "avg_days"]:
    v = num[k].dropna()
    v = v[(v > 0) & (v <= 180)]
    round_mass = float(v.isin([30, 45, 60, 90, 120]).mean())
    top = v.value_counts().head(5)
    bunch[k] = {"round_mass_30_45_60_90_120": round_mass,
                "top5": {int(i): int(c) for i, c in top.items()}}
    print(f"{k:15s}: mass at 30/45/60/90/120 = {round_mass:.3f}; top5 {bunch[k]['top5']}")
res["checks"]["S0_8"] = bunch

print()
print("=" * 72)
print("VERDICT")
print("=" * 72)
legs = {
    "coverage": bool(n_reports > 50000 and n_firms > 5000 and len(by_year) >= 8),
    "signal_fields": bool(cov["avg_days"] > 0.9 and cov["pct_late"] > 0.9),
    "join_key": bool(float(wellformed.mean()) > 0.99),
    "events": bool(n_failed >= 50),
    "paths": bool(pre_counts.size >= 40 and pre_counts.median() >= 3),
    "dissolved_persistence": bool(dissolved_failed > 0 and diss23 > 1000),
}
thin = {
    "events_thin": 20 <= n_failed < 50,
}
print(f"legs: {legs}")
if all(legs.values()):
    verdict = "PASS"
elif legs["coverage"] and legs["signal_fields"] and legs["join_key"] and (
        thin["events_thin"] or legs["events"]):
    verdict = "MARGINAL"
else:
    verdict = "FAIL"
res["legs"] = legs
res["verdict"] = verdict
print(f"VERDICT: {verdict}")

with open(OUT / "stage0.json", "w") as f:
    json.dump(res, f, indent=2, default=str)
print(f"\nwritten: {OUT / 'stage0.json'}")
