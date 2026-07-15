#!/usr/bin/env python3
"""Link Gazette insolvency events to the Companies House register on company number.

Inputs : data/processed/gazette_events_sample.parquet
         data/processed/companies_basic.parquet
Output : data/processed/gazette_events_linked.parquet
         + printed REAL match-rate report (per event type).

Join key: 8-character company number (zero-padded digits; alpha prefixes NI/SC/
OC etc. kept as-is). The Basic Company Data snapshot contains LIVE companies
plus recently dissolved ones only - insolvent companies from 2022-2024 that
have since been dissolved and dropped from the snapshot will NOT match. The
unmatched rate therefore mixes (a) extraction failures and (b) register
attrition; both are reported, separately where possible.

Run:  .venv/bin/python code/link_gazette_companies.py
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"


def main() -> None:
    events = pd.read_parquet(PROC / "gazette_events_sample.parquet")
    companies = pd.read_parquet(
        PROC / "companies_basic.parquet",
        columns=[
            "company_number", "company_name", "company_status", "postcode",
            "sic_code_1", "incorporation_date", "dissolution_date",
            "accounts_category",
        ],
    )

    n = len(events)
    has_no = events["company_number"].notna()
    print(f"Gazette events: {n:,}; with extracted company number: {has_no.sum():,} ({has_no.mean():.1%})")

    linked = events.merge(
        companies,
        on="company_number",
        how="left",
        suffixes=("_gazette", "_register"),
    )
    linked["matched_register"] = linked["company_status"].notna()
    linked.to_parquet(PROC / "gazette_events_linked.parquet", index=False)

    print("\nMatch rates (vs Basic Company Data snapshot 2026-07-01):")
    rep = (
        linked.groupby("event_type")
        .agg(
            events=("notice_id", "size"),
            with_company_number=("company_number", lambda s: s.notna().sum()),
            matched=("matched_register", "sum"),
        )
    )
    rep["extract_rate"] = rep.with_company_number / rep.events
    rep["match_rate_all"] = rep.matched / rep.events
    rep["match_rate_given_number"] = rep.matched / rep.with_company_number
    print(rep.to_string(float_format=lambda x: f"{x:.1%}" if x <= 1 else f"{x:,.0f}"))

    tot = len(linked)
    m = linked["matched_register"].sum()
    wn = linked["company_number"].notna().sum()
    print(f"\nOverall: {m:,}/{tot:,} events matched ({m/tot:.1%}); "
          f"conditional on extracted number: {m:,}/{wn:,} ({m/wn:.1%})")
    print("\nStatus of matched companies (register attrition check):")
    print(linked.loc[linked.matched_register, "company_status"].value_counts().head(10).to_string())


if __name__ == "__main__":
    main()
