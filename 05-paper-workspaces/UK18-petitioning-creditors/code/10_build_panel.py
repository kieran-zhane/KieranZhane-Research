#!/usr/bin/env python3
"""UK18 (CR-3) step 1: build the G1 analysis panel from what is on disk.

Inputs, all local, all listed in data/raw/DATA-MANIFEST.md:
  gazette_feed_uk18.parquet       24,688 petition (2450) feed rows 2022-01-01..2026-07-19,
                                  1,018 dismissals (2461), 5,740 winding-up orders (2452)
  notice_sample_fulltext.parquet  385 per-notice full texts (SEED=0 stratified sample)
  gazette_backfill_ids.csv        one feed page of 2450 ids for each of 2016 and 2019
  gazette_year_totals.csv         feed year totals 2010-2026
  insolvency_service/             June 2026 release (long-run CSV, record-level zip)
  _shared-infrastructure          winding-up orders 2022-2024, Companies House register

Outputs:
  data/processed/census_petitions.parquet   L1: the 24,688-notice census, feed level,
                                            with census-observable strata
  data/processed/labelled_sample.parquet    L2: the 360 petition full texts with the
                                            petitioner name, creditor type and the same strata
  results/panel.json                        coverage, strata and the honest statement of
                                            what fraction of the census is labelled

The paper's whole measurement problem is here: the petitioner's name exists only
in per-notice full text, and full text has been fetched for 360 of 24,688
petitions (1.5%). Everything downstream is a survey estimate off that sample,
carried onto census counts. This script states that coverage in numbers before
any estimate is computed.
"""
from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uk18lib as L  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
SHARED = ROOT.parent / "_shared-infrastructure" / "data" / "processed"
PROC.mkdir(parents=True, exist_ok=True)
RESULTS.mkdir(exist_ok=True)

WINDOW_START, WINDOW_END = "2022-01-01", "2026-07-19"


def main() -> None:
    out: dict = {"paper": "UK18", "step": "10_build_panel", "seed": L.SEED,
                 "window": [WINDOW_START, WINDOW_END]}

    # ---------------------------------------------------------------- L1 census
    feed = pd.read_parquet(RAW / "gazette_feed_uk18.parquet")
    pet = feed[feed.notice_code == "2450"].copy()
    pet["year"] = pet.published_date.str[:4]
    pet["month"] = pet.published_date.str[:7]
    pet["template"] = pet.content_snippet.map(L.census_template)
    nums = [L.extract_company_number_v2(s, n) for s, n in
            zip(pet.content_snippet, pet.company_name)]
    pet["company_number_snip"] = [a for a, _ in nums]
    pet["number_source"] = [b for _, b in nums]
    pet["jurisdiction"] = [L.census_jurisdiction(s, n) for s, n in
                           zip(pet.content_snippet, pet.company_number_snip)]
    pet["snippet_len"] = pet.content_snippet.str.len()

    assert len(pet) == 24688, len(pet)
    assert pet.published_date.min() >= WINDOW_START and pet.published_date.max() <= WINDOW_END

    yr_counts = pet.groupby("year").size()
    mo_counts = pet.groupby("month").size()
    tmpl_by_year = pd.crosstab(pet.template, pet.year)

    # --------------------------------------------------------------- L2 sample
    smp = pd.read_parquet(RAW / "notice_sample_fulltext.parquet")
    smp = smp[smp.fetch_ok & smp.full_text.notna()].copy()
    lab = smp[smp.notice_code == "2450"].copy()
    lab["pet_v1"] = lab.full_text.map(L.extract_petitioner_v1)
    v2 = [L.extract_petitioner_v2(t) for t in lab.full_text]
    lab["pet_v2"] = [a for a, _ in v2]
    lab["pet_rx"] = [b for _, b in v2]
    lab["ctype_v1"] = lab.pet_v1.map(L.classify)
    lab["ctype_v2"] = lab.pet_v2.map(L.classify)
    lab["hmrc_v2"] = lab.ctype_v2 == "hmrc"
    lab["hmrc_v1"] = lab.ctype_v1 == "hmrc"
    lab["edition"] = lab.full_text.str.extract(r"Edition:\s*(The [A-Za-z]+ Gazette)")
    lab["presented_date_raw"] = lab.full_text.str.extract(
        r"[Pp]resented(?:\s+to\s+[^,.]{3,120}?)?\s+on\s+(?:the\s+)?"
        r"(\d{1,2}(?:st|nd|rd|th)?\s+\w+\s+\d{4})")
    lab["year"] = lab.published_date.str[:4]
    ft = [L.extract_company_number_v2(t, n) for t, n in zip(lab.full_text, lab.company_name)]
    lab["company_number_ft"] = [a for a, _ in ft]

    # attach the census-observable strata to the sampled notices, from the SAME
    # feed snippet the census uses, so post-stratification is exact
    core_keys = pet[["notice_id", "template", "jurisdiction", "company_number_snip",
                     "month", "snippet_len"]]
    back = pd.read_csv(RAW / "gazette_backfill_ids.csv", dtype={"notice_id": str})
    back["template"] = back.content_snippet.map(L.census_template)
    back_keys = back[["notice_id", "template"]].assign(
        jurisdiction=None, company_number_snip=None,
        month=back.published_date.str[:7], snippet_len=back.content_snippet.str.len())
    keys = pd.concat([core_keys, back_keys], ignore_index=True)
    lab = lab.merge(keys, on="notice_id", how="left", suffixes=("", "_k"))
    assert lab.template.notna().all(), "a sampled notice has no census-observable template"

    core = lab[~lab.stratum.str.contains("backfill")].copy()
    bfill = lab[lab.stratum.str.contains("backfill")].copy()

    # ------------------------------------------------- 2016/2019 backfill frames
    back["year"] = back.backfill_year.astype(str)
    back_tmpl = pd.crosstab(back.template, back.year)

    # ------------------------------------------------------- outcome key stocks
    orders_old = pd.read_parquet(SHARED / "gazette_events_sample.parquet")
    orders_old = orders_old[orders_old.event_type == "winding_up_order"]
    orders_new = feed[feed.notice_code == "2452"]
    orders = pd.concat([
        orders_old[["company_number", "company_name", "published_date"]],
        orders_new[["company_number", "company_name", "published_date"]]], ignore_index=True)
    orders.to_parquet(PROC / "orders_census.parquet", index=False)

    z = zipfile.ZipFile(RAW / "insolvency_service" / "record_level_ews_jun2026.zip")
    rl = pd.read_csv(z.open("record-level-data.csv"), dtype=str, encoding="latin-1")
    comp = rl[rl.case_type == "Compulsory Liquidation"].copy()
    comp["company_number"] = comp.company_number.str.strip().str.upper().str.zfill(8)
    comp[["company_number", "month_registered"]].to_parquet(
        PROC / "official_compulsory.parquet", index=False)

    # ---------------------------------------------------- dissolved-firm constraint
    reg = pd.read_parquet(SHARED / "companies_basic.parquet",
                          columns=["company_name", "company_number"])
    reg_nums = set(reg.company_number)
    have = pet[pet.company_number_snip.notna()]
    resolve_rate = float(have.company_number_snip.isin(reg_nums).mean())
    resolve_by_year = have.groupby("year").company_number_snip.apply(
        lambda s: float(s.isin(reg_nums).mean())).round(4)

    pet.to_parquet(PROC / "census_petitions.parquet", index=False)
    lab.to_parquet(PROC / "labelled_sample.parquet", index=False)

    out["census"] = {
        "n_petitions_2450": int(len(pet)),
        "n_months": int(len(mo_counts)),
        "min_month_count": int(mo_counts.min()),
        "max_month_count": int(mo_counts.max()),
        "by_year": {k: int(v) for k, v in yr_counts.items()},
        "by_month": {k: int(v) for k, v in mo_counts.items()},
        "template_counts_by_year": {t: {y: int(tmpl_by_year.loc[t, y]) for y in tmpl_by_year.columns}
                                    for t in tmpl_by_year.index},
        "template_share_overall": {k: round(float(v), 4)
                                   for k, v in pet.template.value_counts(normalize=True).items()},
        "jurisdiction_share_by_year": {
            j: {y: round(float(v), 4) for y, v in row.items()}
            for j, row in (pd.crosstab(pet.jurisdiction, pet.year, normalize="columns")).iterrows()},
        "snippet_company_number_rate": round(float(pet.company_number_snip.notna().mean()), 4),
        "snippet_company_number_rate_by_template": {
            k: round(float(v), 4) for k, v in
            pet.groupby("template").company_number_snip.apply(lambda s: s.notna().mean()).items()},
        "snippet_max_len": int(pet.snippet_len.max()),
        "snippet_contains_petitioner_cue_rate": round(
            float(pet.content_snippet.str.contains("presented", case=False, na=False).mean()), 4),
        "snippet_contains_hmrc_string_rate": round(
            float(pet.content_snippet.str.contains("REVENUE", case=False, na=False).mean()), 4),
    }
    out["labelled_sample"] = {
        "n_full_texts_fetched": int(len(smp)),
        "n_petitions_labelled": int(len(lab)),
        "n_core_2022_2026": int(len(core)),
        "n_backfill_2016_2019": int(len(bfill)),
        "labelled_share_of_census": round(float(len(core) / len(pet)), 5),
        "by_year_core": {k: int(v) for k, v in core.groupby("year").size().items()},
        "parse_rate_v2_core": round(float(core.pet_v2.notna().mean()), 4),
        "parse_rate_v1_core": round(float(core.pet_v1.notna().mean()), 4),
        "parse_rate_v2_by_year": {k: round(float(v), 4) for k, v in
                                  core.groupby("year").pet_v2.apply(lambda s: s.notna().mean()).items()},
        "unparsed_by_year": {k: int(v) for k, v in
                             core.groupby("year").pet_v2.apply(lambda s: s.isna().sum()).items()},
        "edition_by_year": {e: {y: int(v) for y, v in row.items()} for e, row in
                            pd.crosstab(core.edition, core.year).iterrows()},
        "presented_date_recovered": round(float(core.presented_date_raw.notna().mean()), 4),
    }
    out["backfill_frames"] = {
        "n_ids_per_year": {k: int(v) for k, v in back.groupby("year").size().items()},
        "date_range": {k: [str(g.published_date.min()), str(g.published_date.max())]
                       for k, g in back.groupby("year")},
        "template_counts": {t: {y: int(back_tmpl.loc[t, y]) for y in back_tmpl.columns}
                            for t in back_tmpl.index},
        "n_labelled_per_year": {k: int(v) for k, v in bfill.groupby("year").size().items()},
    }
    out["outcome_stocks"] = {
        "gazette_winding_up_orders_2022_2026": int(len(orders)),
        "orders_with_company_number": round(float(orders.company_number.notna().mean()), 4),
        "official_compulsory_liquidation_records": int(len(comp)),
        "official_records_numbered": round(float(comp.company_number.notna().mean()), 4),
    }
    out["dissolved_firm_constraint"] = {
        "census_numbers_resolving_to_live_ch_record": round(resolve_rate, 4),
        "by_year": {k: float(v) for k, v in resolve_by_year.items()},
        "n_numbers_tested": int(len(have)),
    }

    (RESULTS / "panel.json").write_text(json.dumps(out, indent=2))

    print("UK18 step 10: panel build")
    print(f"  L1 census: {len(pet):,} petitions, {len(mo_counts)} months "
          f"({mo_counts.min()}-{mo_counts.max()} per month), no empty month")
    print(f"     by year: {dict(yr_counts)}")
    print(f"     feed snippet max length {pet.snippet_len.max()} chars; the string 'REVENUE' "
          f"appears in {out['census']['snippet_contains_hmrc_string_rate']:.1%} of snippets, so the "
          f"petitioner is NOT observable at census level")
    print(f"  L2 labelled: {len(core)} petitions 2022-2026 = "
          f"{100 * len(core) / len(pet):.2f}% of the census, plus {len(bfill)} backfill (2016, 2019)")
    print(f"     v2 parse rate {core.pet_v2.notna().mean():.1%}, v1 {core.pet_v1.notna().mean():.1%}")
    print("  census-observable template mix by year (%):")
    print((pd.crosstab(pet.template, pet.year, normalize="columns") * 100).round(2).to_string())
    print(f"  snippet company number: {pet.company_number_snip.notna().mean():.1%} overall, "
          f"strongly uneven across templates (see results/panel.json)")
    print(f"  dissolved-firm constraint: {resolve_rate:.1%} of census company numbers resolve "
          f"to a live Companies House record")
    print(f"  wrote {PROC/'census_petitions.parquet'}, {PROC/'labelled_sample.parquet'}, "
          f"{RESULTS/'panel.json'}")


if __name__ == "__main__":
    main()
