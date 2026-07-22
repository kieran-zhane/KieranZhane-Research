"""UK-26 G1: panel assembly.

Builds the report-level analysis panel from the raw PPR export, links the
bounded Gazette event record and the register snapshot, and writes
data/processed/ppr_panel.parquet, data/processed/firms.parquet and
results/panel.json. Deterministic, no sampling.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (PROC, OUT, RAW, SHARED, jdump, norm_number, sic_section)

PROC.mkdir(exist_ok=True, parents=True)
OUT.mkdir(exist_ok=True)

print("loading raw PPR export ...")
ppr = pd.read_csv(RAW, dtype=str, low_memory=False)
n_raw = len(ppr)
for c in ["Start date", "End date", "Filing date"]:
    ppr[c] = pd.to_datetime(ppr[c], format="%Y-%m-%d", errors="coerce")

# bound the one period-end typo (year 3025) out of the panel
in_window = (ppr["End date"] >= "2017-01-01") & (ppr["End date"] <= "2027-12-31")
n_typo = int((~in_window).sum())
ppr = ppr[in_window].copy()

ppr["num_norm"] = ppr["Company number"].map(norm_number)

# numeric signal fields
ppr["avg_days"] = pd.to_numeric(ppr["Average time to pay"], errors="coerce")
ppr["pct_late"] = pd.to_numeric(ppr["% Invoices not paid within agreed terms"],
                                errors="coerce")
ppr["pct_61plus"] = pd.to_numeric(ppr["% Invoices paid later than 60 days"],
                                  errors="coerce")
ppr["shortest_terms"] = pd.to_numeric(
    ppr["Shortest (or only) standard payment period"], errors="coerce")
ppr["longest_terms"] = pd.to_numeric(ppr["Longest standard payment period"],
                                     errors="coerce")
ppr["nil"] = ppr["Payments made in reporting period"].str.strip().str.lower() == "false"
ppr["regime"] = ppr["Policy Regime"].str.strip()

# duplicate reports for the same firm-period: keep the latest filing
dup_key = ["num_norm", "Start date", "End date"]
n_dup = int(ppr.duplicated(dup_key, keep=False).sum() -
            ppr.duplicated(dup_key, keep="first").sum())
n_dropped_dup = int(ppr.duplicated(dup_key, keep="last").sum())
ppr = ppr.sort_values(["num_norm", "Start date", "End date", "Filing date"])
ppr = ppr.drop_duplicates(dup_key, keep="last")

panel = ppr[["Report Id", "num_norm", "Company", "Start date", "End date",
             "Filing date", "avg_days", "pct_late", "pct_61plus",
             "shortest_terms", "longest_terms", "nil", "regime"]].rename(
    columns={"Report Id": "report_id", "Company": "name",
             "Start date": "start", "End date": "end",
             "Filing date": "filing"})

# a valid signal report carries both headline fields
panel["valid"] = panel["avg_days"].notna() & panel["pct_late"].notna()

# calendar half-year of the period end, and panel-median demeaned values
panel["half"] = (panel["end"].dt.year.astype(str) + "H" +
                 np.where(panel["end"].dt.month <= 6, "1", "2"))
half_med = (panel[panel["valid"]]
            .groupby("half")[["avg_days", "pct_late"]].median()
            .rename(columns=lambda c: c + "_med"))
panel = panel.merge(half_med, left_on="half", right_index=True, how="left")
panel["avg_days_dm"] = panel["avg_days"] - panel["avg_days_med"]
panel["pct_late_dm"] = panel["pct_late"] - panel["pct_late_med"]

# filing lag sanity
lag = (panel["filing"] - panel["end"]).dt.days
print(f"filing lag days: median {lag.median():.0f}, p90 {lag.quantile(.9):.0f}")

# ---------------------------------------------------------------- firm level
print("building firm level ...")
firms = panel.groupby("num_norm").agg(
    name=("name", "last"),
    first_filing=("filing", "min"),
    last_filing=("filing", "max"),
    first_end=("end", "min"),
    last_end=("end", "max"),
    n_reports=("report_id", "size"),
    n_valid=("valid", "sum"),
    n_nil=("nil", "sum"),
).reset_index()

fv = (panel[panel["valid"]].groupby("num_norm")
      .agg(first_valid_end=("end", "min"), last_valid_end=("end", "max"),
           first_valid_filing=("filing", "min")).reset_index())
firms = firms.merge(fv, on="num_norm", how="left")

# register snapshot: status and sector
reg = pd.read_parquet(SHARED / "companies_basic.parquet",
                      columns=["company_number", "company_status", "sic_code_1"])
reg = reg.drop_duplicates("company_number")
firms = firms.merge(reg, left_on="num_norm", right_on="company_number",
                    how="left").drop(columns=["company_number"])
firms["sic_section"] = firms["sic_code_1"].map(sic_section)
firms["in_register"] = firms["company_status"].notna()

# Gazette: first event per company, subsequent to first PPR filing
gaz = pd.read_parquet(SHARED / "gazette_events_sample.parquet")
gaz = gaz[gaz["company_number"].notna()].copy()
gaz["num_norm"] = gaz["company_number"].map(norm_number)
gaz["event_date"] = pd.to_datetime(gaz["published_date"], errors="coerce")
first_event = (gaz.sort_values(["event_date", "notice_id"])
               .groupby("num_norm").first()[["event_type", "event_date"]])
firms = firms.merge(first_event, left_on="num_norm", right_index=True,
                    how="left")
has_event = firms["event_date"].notna()
subsequent = has_event & (firms["event_date"] > firms["first_filing"])
firms["failed"] = subsequent
# firms with an event that is NOT subsequent to first filing (event before or
# on first filing) are excluded from the control pool as well: they are not
# survivors. Mark them.
firms["event_any"] = has_event
n_event_not_subsequent = int((has_event & ~subsequent).sum())

print(f"firms: {len(firms)}; failed (subsequent event): {int(firms['failed'].sum())}; "
      f"event but not subsequent: {n_event_not_subsequent}")

# control pool flag: no Gazette event at all
firms["control_pool"] = ~firms["event_any"]

panel.to_parquet(PROC / "ppr_panel.parquet", index=False)
firms.to_parquet(PROC / "firms.parquet", index=False)
print(f"written: {PROC / 'ppr_panel.parquet'} ({len(panel)} reports)")
print(f"written: {PROC / 'firms.parquet'} ({len(firms)} firms)")

failed = firms[firms["failed"]]
res = {
    "raw_reports": n_raw,
    "typo_rows_dropped": n_typo,
    "duplicate_period_rows_dropped": n_dropped_dup,
    "panel_reports": len(panel),
    "valid_reports": int(panel["valid"].sum()),
    "nil_reports": int(panel["nil"].sum()),
    "firms": len(firms),
    "failed_reporters": int(firms["failed"].sum()),
    "failed_by_type": failed["event_type"].value_counts().to_dict(),
    "event_not_subsequent_excluded_from_pool": n_event_not_subsequent,
    "control_pool": int(firms["control_pool"].sum()),
    "firms_with_sic_section": int(firms["sic_section"].notna().sum()),
    "failed_with_sic_section": int(failed["sic_section"].notna().sum()),
    "failed_sections": failed["sic_section"].value_counts(dropna=False)
                        .rename(index=lambda x: x if isinstance(x, str) else "UNKNOWN")
                        .to_dict(),
    "filing_lag_days_median": float(lag.median()),
    "half_year_medians": {h: {"avg_days": float(r["avg_days_med"]),
                              "pct_late": float(r["pct_late_med"])}
                          for h, r in half_med.iterrows()},
}
jdump(res, OUT / "panel.json")
