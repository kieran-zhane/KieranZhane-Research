#!/usr/bin/env python3
"""UK-10 BritCredit: build the labelled benchmark table.

Unit of analysis: one filed set of accounts (company_number, balance-sheet
date t). Label: 1 if the company has a Gazette insolvency event strictly
after t and within 365 days (t, t+365]; else 0.

Event set (the "default" definition):
  winding_up_order           (compulsory liquidation, Gazette G405010311)
  administrator_appointment  (administration,          Gazette G405010102)
  cvl_liquidator_appointment (creditors' voluntary liq, Gazette G405010202)
cvl_resolution notices are NOT used for labels (company-number extraction
13.1% due to feed snippet truncation — shared BLOCKERS.md §2); the paired
liquidator-appointment notices carry the same liquidation events at 99.1%
extraction. The resolution→appointment publication lag is quantified in
06_measurement.py and reported as label-timing noise.

Anti-leakage / anti-attrition design decisions (documented, measured):
  * Labels are matched accounts→Gazette DIRECTLY on company number. The 2026
    register snapshot is NOT in the label path, so register attrition
    (dissolved companies leaving the snapshot — INFRASTRUCTURE.md §4) cannot
    bias labels.
  * Register covariates (SIC, postcode) are join-able only for companies
    still on the 2026-07-01 snapshot. That missingness is label-correlated
    (failed companies dissolve). We therefore (a) report register match
    rates by label class, (b) provide an accounts-only feature ablation in
    05_baselines.py, and (c) impute company AGE for unmatched rows from the
    company number itself: Companies House allocates numbers sequentially,
    so incorporation date is interpolable from the register's
    number→incorporation mapping (validated in-script on held-out rows).
  * Rows whose company has any observed event ON or BEFORE t are excluded
    (already insolvent at the balance-sheet date); counted in the funnel.

Inputs : _shared-infrastructure/data/processed/accounts_<month>.parquet (6)
         _shared-infrastructure/data/processed/gazette_events_sample.parquet
         data/processed/gazette_cvl_liq_2022_2024.parquet
         _shared-infrastructure/data/processed/companies_basic.parquet
Outputs: data/processed/benchmark.parquet
         data/processed/funnel.json   (real Ns at every stage, for Figure 1)

Run: .venv/bin/python code/03_build_benchmark.py
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT.parent / "_shared-infrastructure"
SP = SHARED / "data" / "processed"
OUT = ROOT / "data" / "processed"

MONTHS = ["december2022", "march2023", "september2023",
          "december2023", "march2024", "september2024"]

T_MIN, T_MAX = pd.Timestamp("2022-01-01"), pd.Timestamp("2023-12-31")
WINDOW_DAYS = 365
EVENT_TYPES = ["winding_up_order", "administrator_appointment",
               "cvl_liquidator_appointment"]

ACCT_FIELDS = ["net_assets_equity", "current_assets", "creditors_within_1y",
               "cash", "net_current_assets", "total_assets_less_cl",
               "fixed_assets", "employees"]

# SIC 2007 division -> section letter (standard ONS classification structure)
SIC_SECTIONS = [
    (1, 3, "A"), (5, 9, "B"), (10, 33, "C"), (35, 35, "D"), (36, 39, "E"),
    (41, 43, "F"), (45, 47, "G"), (49, 53, "H"), (55, 56, "I"), (58, 63, "J"),
    (64, 66, "K"), (68, 68, "L"), (69, 75, "M"), (77, 82, "N"), (84, 84, "O"),
    (85, 85, "P"), (86, 88, "Q"), (90, 93, "R"), (94, 96, "S"), (97, 98, "T"),
    (99, 99, "U"),
]

funnel: dict = {}


def log(k: str, v) -> None:
    funnel[k] = v
    print(f"  {k}: {v:,}" if isinstance(v, int) else f"  {k}: {v}", flush=True)


def load_accounts() -> pd.DataFrame:
    frames = []
    per_month = {}
    for m in MONTHS:
        p = SP / f"accounts_{m}.parquet"
        df = pd.read_parquet(p, columns=[
            "company_number", "balance_sheet_date", "parse_error", "file_name",
            "total_assets", "fixed_assets", "current_assets", "net_current_assets",
            "total_assets_less_cl", "net_assets", "equity", "cash", "employees",
            "creditors_within_1y"])
        df["source_month"] = m
        per_month[m] = len(df)
        frames.append(df)
    acc = pd.concat(frames, ignore_index=True)
    funnel["filings_per_month"] = per_month
    log("filings_read_total", len(acc))

    ok = acc["parse_error"].isna()
    log("dropped_parse_error", int((~ok).sum()))
    acc = acc[ok].drop(columns=["parse_error"])

    has_id = acc["company_number"].notna()
    log("dropped_no_company_number", int((~has_id).sum()))
    acc = acc[has_id]

    acc["t"] = pd.to_datetime(acc["balance_sheet_date"], format="%Y-%m-%d", errors="coerce")
    bad_date = acc["t"].isna()
    log("dropped_unparseable_bs_date", int(bad_date.sum()))
    acc = acc[~bad_date]

    in_win = acc["t"].between(T_MIN, T_MAX)
    log("dropped_t_outside_2022_2023", int((~in_win).sum()))
    acc = acc[in_win]

    # one row per (company, t): keep the filing with most non-null fields
    raw_fields = ["total_assets", "fixed_assets", "current_assets",
                  "net_current_assets", "total_assets_less_cl", "net_assets",
                  "equity", "cash", "employees", "creditors_within_1y"]
    acc["_nnz"] = acc[raw_fields].notna().sum(axis=1)
    acc = acc.sort_values(["company_number", "t", "_nnz", "file_name"],
                          ascending=[True, True, False, True])
    dup = acc.duplicated(subset=["company_number", "t"], keep="first")
    log("dropped_duplicate_company_t", int(dup.sum()))
    acc = acc[~dup].drop(columns=["_nnz"])
    log("panel_rows_after_dedup", len(acc))
    return acc


def load_events() -> pd.DataFrame:
    g1 = pd.read_parquet(SP / "gazette_events_sample.parquet")
    g2 = pd.read_parquet(OUT / "gazette_cvl_liq_2022_2024.parquet")
    g = pd.concat([g1, g2], ignore_index=True).drop_duplicates(subset="notice_id")
    funnel["gazette_notices_total"] = len(g)
    ev = g[g["event_type"].isin(EVENT_TYPES)].copy()
    funnel["gazette_default_event_notices"] = len(ev)
    ev = ev[ev["company_number"].notna()].copy()
    funnel["gazette_default_event_notices_with_number"] = len(ev)
    ev["event_date"] = pd.to_datetime(ev["published_date"])
    # one row per (company, event_date, type)
    ev = (ev.sort_values("event_date")
            .drop_duplicates(subset=["company_number", "event_type", "event_date"])
            [["company_number", "event_type", "event_date"]])
    funnel["gazette_unique_company_events"] = len(ev)
    funnel["gazette_unique_event_companies"] = int(ev["company_number"].nunique())
    return ev


def attach_labels(acc: pd.DataFrame, ev: pd.DataFrame) -> pd.DataFrame:
    acc = acc.reset_index(drop=True).reset_index(names="row_id")
    m = acc[["row_id", "company_number", "t"]].merge(ev, on="company_number", how="inner")

    prior = m[m["event_date"] <= m["t"]]["row_id"].unique()
    log("dropped_event_on_or_before_t", len(prior))

    in_window = m[(m["event_date"] > m["t"]) &
                  (m["event_date"] <= m["t"] + pd.Timedelta(days=WINDOW_DAYS))]
    first = (in_window.sort_values("event_date")
                      .drop_duplicates(subset="row_id", keep="first")
                      .set_index("row_id"))

    acc = acc[~acc["row_id"].isin(prior)].copy()
    acc["label"] = acc["row_id"].isin(first.index).astype("int8")
    acc["event_type_first"] = acc["row_id"].map(first["event_type"])
    acc["event_date_first"] = acc["row_id"].map(first["event_date"])
    acc["days_to_event"] = (acc["event_date_first"] - acc["t"]).dt.days
    log("panel_rows_final", len(acc))
    log("unique_companies_final", int(acc["company_number"].nunique()))
    log("positives_total", int(acc["label"].sum()))
    return acc


def sic_to_section(code: pd.Series) -> pd.Series:
    div = pd.to_numeric(code.str[:2], errors="coerce")
    out = pd.Series("MISSING", index=code.index, dtype="object")
    for lo, hi, letter in SIC_SECTIONS:
        out[(div >= lo) & (div <= hi)] = letter
    return out


def add_register_covariates(acc: pd.DataFrame) -> pd.DataFrame:
    reg = pd.read_parquet(SP / "companies_basic.parquet",
                          columns=["company_number", "incorporation_date",
                                   "postcode", "sic_code_1", "accounts_category"])
    reg["incorporation_date"] = pd.to_datetime(
        reg["incorporation_date"], format="%d/%m/%Y", errors="coerce")

    acc = acc.merge(reg, on="company_number", how="left", indicator=True)
    acc["register_matched"] = (acc["_merge"] == "both").astype("int8")
    acc = acc.drop(columns=["_merge"])
    log("register_matched_rows", int(acc["register_matched"].sum()))
    for lab in (0, 1):
        sub = acc[acc["label"] == lab]
        funnel[f"register_match_rate_label{lab}"] = round(
            float(sub["register_matched"].mean()), 4)
    print(f"  register match rate: label0={funnel['register_match_rate_label0']:.2%} "
          f"label1={funnel['register_match_rate_label1']:.2%}  <-- attrition differential",
          flush=True)

    acc["sic_section"] = sic_to_section(acc["sic_code_1"].astype("string").fillna(""))
    acc["postcode_area"] = (acc["postcode"].astype("string").str.strip().str.upper()
                            .str.extract(r"^([A-Z]{1,2})", expand=False).fillna("MISSING"))

    # ---- age: register where available, sequential-number interpolation else
    numpart = reg["company_number"].str.extract(r"([0-9]{5,8})$", expand=False)
    prefix = reg["company_number"].str.replace(r"[0-9]+$", "", regex=True)
    ok = numpart.notna() & reg["incorporation_date"].notna()
    lut = pd.DataFrame({
        "prefix": prefix[ok], "num": numpart[ok].astype("int64"),
        "ord": reg.loc[ok, "incorporation_date"].map(pd.Timestamp.toordinal),
    })

    interp_tables: dict[str, tuple[np.ndarray, np.ndarray]] = {}
    for pfx, gdf in lut.groupby("prefix"):
        if len(gdf) < 1000:
            continue
        g_sorted = gdf.groupby("num", as_index=False)["ord"].median().sort_values("num")
        interp_tables[pfx] = (g_sorted["num"].to_numpy(dtype="float64"),
                              g_sorted["ord"].to_numpy(dtype="float64"))

    def interp_ord(numbers: pd.Series) -> pd.Series:
        npart = numbers.str.extract(r"([0-9]{5,8})$", expand=False)
        pfx = numbers.str.replace(r"[0-9]+$", "", regex=True)
        res = pd.Series(np.nan, index=numbers.index)
        for p, tab in interp_tables.items():
            mask = (pfx == p) & npart.notna()
            if mask.any():
                res[mask] = np.interp(npart[mask].astype("int64").to_numpy(dtype="float64"),
                                      tab[0], tab[1])
        return res

    # validation on 100k held-out register rows (rebuild tables without them)
    rng = np.random.default_rng(42)
    val_idx = lut.sample(n=min(100_000, len(lut)), random_state=42).index
    val = lut.loc[val_idx]
    hold = lut.drop(index=val_idx)
    hold_tables = {}
    for pfx, gdf in hold.groupby("prefix"):
        if len(gdf) < 1000:
            continue
        g_sorted = gdf.groupby("num", as_index=False)["ord"].median().sort_values("num")
        hold_tables[pfx] = (g_sorted["num"].to_numpy(dtype="float64"),
                            g_sorted["ord"].to_numpy(dtype="float64"))
    errs = []
    for pfx, gdf in val.groupby("prefix"):
        if pfx in hold_tables:
            pred = np.interp(gdf["num"].to_numpy(dtype="float64"), *hold_tables[pfx])
            errs.append(np.abs(pred - gdf["ord"].to_numpy()))
    err = np.concatenate(errs)
    funnel["age_interp_validation_n"] = int(len(err))
    funnel["age_interp_mae_days"] = round(float(err.mean()), 1)
    funnel["age_interp_median_ae_days"] = round(float(np.median(err)), 1)
    funnel["age_interp_p95_ae_days"] = round(float(np.quantile(err, 0.95)), 1)
    print(f"  age interpolation held-out error: median {funnel['age_interp_median_ae_days']}d, "
          f"mean {funnel['age_interp_mae_days']}d, p95 {funnel['age_interp_p95_ae_days']}d "
          f"(n={len(err):,})", flush=True)

    t_ord = acc["t"].map(pd.Timestamp.toordinal).astype("float64")
    reg_ord = acc["incorporation_date"].map(
        lambda d: d.toordinal() if pd.notna(d) else np.nan).astype("float64")
    # pure number-interpolated age for ALL rows: register-attrition-free,
    # used by the accounts-only ablation (no 2026-snapshot dependence)
    interp_all = interp_ord(acc["company_number"]).to_numpy()
    acc["age_years_interp"] = (t_ord - interp_all) / 365.25
    acc.loc[acc["age_years_interp"] < 0, "age_years_interp"] = np.nan

    need = np.isnan(reg_ord)
    inc_ord = reg_ord.copy()
    inc_ord[need] = interp_all[need]
    acc["age_years"] = (t_ord - inc_ord) / 365.25
    acc.loc[acc["age_years"] < 0, "age_years"] = np.nan  # future incorporation = interp artefact
    acc["age_source"] = np.where(~need, "register",
                                 np.where(~np.isnan(inc_ord), "number_interp", "missing"))
    funnel["age_source_counts"] = acc["age_source"].value_counts().to_dict()
    return acc


def finalize_features(acc: pd.DataFrame) -> pd.DataFrame:
    acc["net_assets_equity"] = acc["net_assets"].fillna(acc["equity"])

    # employee scale-error rule (shared INFRASTRUCTURE.md §2): 0<v<1 => x100
    emp = acc["employees"]
    scale_err = (emp > 0) & (emp < 1)
    acc["employees_scale_fixed"] = scale_err.astype("int8")
    acc.loc[scale_err, "employees"] = emp[scale_err] * 100
    funnel["employee_scale_errors_fixed"] = int(scale_err.sum())
    funnel["employee_facts_nonnull"] = int(emp.notna().sum())

    for f in ACCT_FIELDS:
        acc[f"miss_{f}"] = acc[f].isna().astype("int8")
    acc["n_missing_fields"] = acc[[f"miss_{f}" for f in ACCT_FIELDS]].sum(axis=1).astype("int8")

    acc["bs_month"] = acc["t"].dt.month.astype("int8")
    acc["split"] = np.where(acc["t"].dt.year == 2022, "train", "test")

    for split in ("train", "test"):
        sub = acc[acc["split"] == split]
        funnel[f"{split}_rows"] = int(len(sub))
        funnel[f"{split}_positives"] = int(sub["label"].sum())
        funnel[f"{split}_base_rate"] = round(float(sub["label"].mean()), 6)
        print(f"  {split}: {len(sub):,} rows, {sub['label'].sum():,} positives "
              f"({sub['label'].mean():.4%})", flush=True)

    cols = (["company_number", "t", "source_month", "file_name", "split",
             "label", "event_type_first", "event_date_first", "days_to_event"]
            + ACCT_FIELDS + [f"miss_{f}" for f in ACCT_FIELDS]
            + ["employees_scale_fixed", "n_missing_fields", "bs_month",
               "age_years", "age_years_interp", "age_source", "sic_section",
               "postcode_area", "register_matched", "accounts_category",
               "total_assets", "net_assets", "equity"])
    return acc[cols]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    print("Loading accounts panels...", flush=True)
    acc = load_accounts()
    print("Loading Gazette events...", flush=True)
    ev = load_events()
    print("Attaching labels...", flush=True)
    acc = attach_labels(acc, ev)
    print("Register covariates + age...", flush=True)
    acc = add_register_covariates(acc)
    print("Finalizing features & splits...", flush=True)
    acc = finalize_features(acc)

    out = OUT / "benchmark.parquet"
    acc.to_parquet(out, index=False)
    print(f"Wrote {len(acc):,} rows to {out}", flush=True)
    with open(OUT / "funnel.json", "w") as f:
        json.dump(funnel, f, indent=2, default=str)
    print("Funnel written to funnel.json", flush=True)

    print("\nLabel mix by event type (final panel):")
    print(acc[acc["label"] == 1]["event_type_first"].value_counts())


if __name__ == "__main__":
    main()
