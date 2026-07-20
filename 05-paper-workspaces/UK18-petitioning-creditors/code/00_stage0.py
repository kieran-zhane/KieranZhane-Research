#!/usr/bin/env python3
"""UK18 (CR-3) Stage-0 identification checks, run against real downloaded data.

Checks (named in NEXT-WAVE-CREDIT.md, CR-3, and SPEC.md):
  S0-1 existence and coverage: feed totals for 2450 petitions by year 2010-2026
       (backfill depth), 2461 dismissals, 2451 partnerships; the 2022-26 bulk census.
  S0-2 petitioner-name parseability by year (the named G1 gate) on the stratified
       per-notice full-text sample.
  S0-3 creditor-type classifiability (HMRC share and other type shares) on parsed names.
  S0-4 join keys: company-number extraction in full text vs feed snippets.
  S0-5 petition-to-outcome sequencing: petition -> winding-up order / official
       compulsory-liquidation record on company number (right-censoring respected).
  S0-6 aggregate reconciliation: Gazette monthly winding-up orders vs the Insolvency
       Service compulsory-liquidation series.

Outputs: results/stage0.json and STAGE0.md (workspace root). All numbers printed.
"""
from __future__ import annotations

import json
import re
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)
SHARED = ROOT.parent / "_shared-infrastructure" / "data" / "processed"

COMPANY_NO_RE = re.compile(
    r"(?:Company\s+Number|Registered\s+(?:No|Number))[:.\s]+\(?([A-Z]{0,2}\s?\d{5,8})\)?",
    re.IGNORECASE,
)

# Petitioner: "... presented on <date> by <petitioner> of <address> ..."
# The address connector 'of' is lowercase in notice text; company names in caps
# (BANK OF SCOTLAND) keep 'OF' uppercase, so the boundary match is case-sensitive.
PETITIONER_RES = [
    re.compile(
        r"presented(?:\s+to\s+the\s+Court)?\s+on\s+(?:the\s+)?[0-9A-Za-z ,]{4,40}?\s+"
        r"[Bb]y\s+(?:the\s+)?(.{2,220}?)(?=,?\s+(?:of|at|whose|care\s+of|c/o)\s)"
    ),
    re.compile(r"[Bb]y\s+(?:the\s+)?(.{2,220}?),?\s+claiming\s+to\s+be\s"),
]

TYPE_PATTERNS = [
    ("hmrc", re.compile(r"HM\s*REVENUE|H\.?\s*M\.?\s*REVENUE|HIS\s+MAJESTY|HER\s+MAJESTY|COMMISSIONERS\s+(?:FOR|OF)|INLAND\s+REVENUE|CUSTOMS\s+AND\s+EXCISE", re.I)),
    ("government_other", re.compile(r"SECRETARY\s+OF\s+STATE|FINANCIAL\s+CONDUCT\s+AUTHORITY|PENSIONS\s+REGULATOR", re.I)),
    ("local_authority", re.compile(r"\bCOUNCIL\b|BOROUGH\s+OF|\bCITY\s+OF\b", re.I)),
    ("bank_or_lender", re.compile(r"\bBANKS?\b|HSBC|BARCLAYS|LLOYDS|NATWEST|NATIONAL\s+WESTMINSTER|SANTANDER|CLYDESDALE|HANDELSBANKEN|CLOSE\s+BROTHERS|FUNDING\s+CIRCLE|IWOCA|ALLICA|OAKNORTH|SHAWBROOK|ALDERMORE|PARAGON|METRO\s+BANK|STARLING|BIBBY|ULTIMATE\s+FINANCE|INVESTEC|TRIPLE\s+POINT|LEUMI|ARBUTHNOT|CYNERGY|RECOGNISE|LENDING|FINANCE\s+(?:LTD|LIMITED|PLC|LLP)|CAPITAL\s+(?:LTD|LIMITED|PLC)", re.I)),
]


def extract_company_number(text: str) -> str | None:
    m = COMPANY_NO_RE.search(text)
    if not m:
        return None
    n = m.group(1).replace(" ", "").upper()
    return n.zfill(8) if n.isdigit() else n


def extract_petitioner(text: str) -> str | None:
    for rx in PETITIONER_RES:
        m = rx.search(text)
        if m:
            name = m.group(1).strip(" ,.;")
            name = re.sub(r"\s+", " ", name)
            if len(name) >= 3:
                return name
    return None


def classify(name: str) -> str:
    for label, rx in TYPE_PATTERNS:
        if rx.search(name):
            return label
    return "other_trade_landlord_individual"


def main() -> None:
    out: dict = {"paper": "UK18", "candidate": "CR-3", "run_date": "2026-07-20"}

    # ---------- S0-1 existence and coverage ----------
    yt = pd.read_csv(RAW / "gazette_year_totals.csv")
    pet_years = yt[yt.notice_code == 2450].set_index("year")["feed_total"]
    dis_years = yt[yt.notice_code == 2461].set_index("year")["feed_total"]
    feed = pd.read_parquet(RAW / "gazette_feed_uk18.parquet")
    feed["year"] = feed["published_date"].str[:4].astype(int)
    pet_bulk = feed[feed.notice_code == "2450"]
    dis_bulk = feed[feed.notice_code == "2461"]
    ord_new = feed[feed.notice_code == "2452"]

    out["s0_1"] = {
        "feed_total_2450_by_year": {int(k): int(v) for k, v in pet_years.items()},
        "feed_total_2461_by_year": {int(k): int(v) for k, v in dis_years.items()},
        "petitions_2450_2010_2019_backfill_depth": int(pet_years.loc[2010:2019].sum()),
        "bulk_census_2450_2022_2026": int(len(pet_bulk)),
        "bulk_census_2461_2022_2026": int(len(dis_bulk)),
        "bulk_orders_2452_2025_2026_topup": int(len(ord_new)),
        "ciga_signature_2021_over_2019": round(float(pet_years.loc[2021] / pet_years.loc[2019]), 3),
        "resumption_2025_over_2019": round(float(pet_years.loc[2025] / pet_years.loc[2019]), 3),
    }
    print("S0-1 existence/coverage")
    print(f"  2450 petitions by year (feed totals): {dict(pet_years)}")
    print(f"  backfill depth 2010-2019: {out['s0_1']['petitions_2450_2010_2019_backfill_depth']:,} petitions")
    print(f"  bulk census pulled 2022-2026: 2450={len(pet_bulk):,}  2461={len(dis_bulk):,}  2452 top-up={len(ord_new):,}")
    print(f"  CIGA signature (2021/2019): {out['s0_1']['ciga_signature_2021_over_2019']}")

    # ---------- S0-2 petitioner parseability (named G1 gate) ----------
    smp = pd.read_parquet(RAW / "notice_sample_fulltext.parquet")
    smp = smp[smp.fetch_ok & smp.full_text.notna()].copy()
    pets = smp[smp.notice_code == "2450"].copy()
    pets["petitioner"] = pets.full_text.map(extract_petitioner)
    pets["parse_ok"] = pets.petitioner.notna()
    by_stratum = pets.groupby("stratum").agg(n=("parse_ok", "size"), parsed=("parse_ok", "sum"))
    by_stratum["rate"] = (by_stratum.parsed / by_stratum.n).round(3)
    core = pets[~pets.stratum.str.contains("backfill")]
    back = pets[pets.stratum.str.contains("backfill")]
    out["s0_2"] = {
        "parse_rate_by_stratum": {k: {"n": int(v.n), "rate": float(v.rate)} for k, v in by_stratum.iterrows()},
        "parse_rate_2022_2026": round(float(core.parse_ok.mean()), 3),
        "parse_n_2022_2026": int(len(core)),
        "parse_rate_backfill": round(float(back.parse_ok.mean()), 3) if len(back) else None,
    }
    print("\nS0-2 petitioner-name parseability (per-notice full text, seeded sample)")
    print(by_stratum.to_string())
    print(f"  2022-2026 pooled: {core.parse_ok.sum()}/{len(core)} = {core.parse_ok.mean():.1%}")
    if len(back):
        print(f"  backfill (2016+2019): {back.parse_ok.sum()}/{len(back)} = {back.parse_ok.mean():.1%}")
    fails = pets[~pets.parse_ok]
    for t in fails.full_text.head(3):
        print(f"  unparsed example: ...{t[300:520]}...")

    # ---------- S0-3 creditor-type classifiability ----------
    parsed = pets[pets.parse_ok].copy()
    parsed["ctype"] = parsed.petitioner.map(classify)
    shares = parsed.ctype.value_counts(normalize=True).round(3)
    core_parsed = parsed[~parsed.stratum.str.contains("backfill")]
    hmrc_by_year = (
        core_parsed.assign(year=core_parsed.published_date.str[:4])
        .groupby("year")["ctype"].apply(lambda s: (s == "hmrc").mean()).round(3)
    )
    out["s0_3"] = {
        "type_shares_all_parsed": {k: float(v) for k, v in shares.items()},
        "hmrc_share_by_year_2022_2026": {k: float(v) for k, v in hmrc_by_year.items()},
    }
    print("\nS0-3 creditor-type classifiability (on parsed petitioners)")
    print(f"  type shares: {dict(shares)}")
    print(f"  HMRC share by year (2022-2026 sample): {dict(hmrc_by_year)}")
    print("  example petitioners:", parsed.petitioner.sample(n=min(6, len(parsed)), random_state=0).tolist())

    # ---------- S0-4 join keys ----------
    pets["co_no_fulltext"] = pets.full_text.map(extract_company_number)
    ft_rate = pets.co_no_fulltext.notna().mean()
    snip_rate = pet_bulk.company_number.notna().mean()
    out["s0_4"] = {
        "company_number_rate_fulltext_sample": round(float(ft_rate), 3),
        "company_number_rate_feed_snippet_bulk": round(float(snip_rate), 3),
    }
    print("\nS0-4 join keys")
    print(f"  company-number extraction, full text (sample n={len(pets)}): {ft_rate:.1%}")
    print(f"  company-number extraction, feed snippet (bulk n={len(pet_bulk):,}): {snip_rate:.1%}")

    # ---------- S0-5 petition -> outcome sequencing ----------
    orders_old = pd.read_parquet(SHARED / "gazette_events_sample.parquet")
    orders_old = orders_old[orders_old.event_type == "winding_up_order"]
    order_numbers = set(orders_old.company_number.dropna()) | set(ord_new.company_number.dropna())

    z = zipfile.ZipFile(RAW / "insolvency_service" / "record_level_ews_jun2026.zip")
    rl = pd.read_csv(z.open("record-level-data.csv"), dtype=str, encoding="latin-1")
    compulsory = rl[rl.case_type == "Compulsory Liquidation"].copy()
    compulsory["company_number"] = compulsory.company_number.str.strip().str.upper().str.zfill(8)
    comp_numbers = set(compulsory.company_number.dropna())

    seq = pets[(pets.co_no_fulltext.notna()) & (pets.published_date <= "2024-06-30") & (pets.published_date >= "2022-01-01")].copy()
    seq["order_match"] = seq.co_no_fulltext.isin(order_numbers)
    seq["official_cl_match"] = seq.co_no_fulltext.isin(comp_numbers)
    dis_smp = smp[smp.notice_code == "2461"].copy()
    dis_smp["co_no"] = dis_smp.full_text.map(extract_company_number)

    # bulk-level counterpart on the snippet-numbered subset
    bulk_seq = pet_bulk[(pet_bulk.company_number.notna()) & (pet_bulk.published_date <= "2024-06-30")]
    bulk_order_rate = bulk_seq.company_number.isin(order_numbers).mean() if len(bulk_seq) else np.nan
    bulk_official_rate = bulk_seq.company_number.isin(comp_numbers).mean() if len(bulk_seq) else np.nan

    out["s0_5"] = {
        "sample_petitions_2022_2024H1_with_number": int(len(seq)),
        "sample_petition_to_order_rate": round(float(seq.order_match.mean()), 3) if len(seq) else None,
        "sample_petition_to_official_cl_rate": round(float(seq.official_cl_match.mean()), 3) if len(seq) else None,
        "bulk_petitions_2022_2024H1_with_number": int(len(bulk_seq)),
        "bulk_petition_to_order_rate": round(float(bulk_order_rate), 3),
        "bulk_petition_to_official_cl_rate": round(float(bulk_official_rate), 3),
        "dismissal_sample_with_number": int(dis_smp.co_no.notna().sum()),
        "dismissal_sample_n": int(len(dis_smp)),
    }
    print("\nS0-5 petition -> outcome sequencing (petitions 2022-01..2024-06, outcomes to 2026-07)")
    print(f"  sample (full-text numbers, n={len(seq)}): -> Gazette order {seq.order_match.mean():.1%}, -> official compulsory liquidation {seq.official_cl_match.mean():.1%}")
    print(f"  bulk (snippet numbers, n={len(bulk_seq):,}): -> Gazette order {bulk_order_rate:.1%}, -> official CL {bulk_official_rate:.1%}")
    print(f"  dismissal notices carrying company number: {dis_smp.co_no.notna().sum()}/{len(dis_smp)}")

    # ---------- S0-6 aggregate reconciliation ----------
    ords = pd.concat(
        [
            orders_old[["company_number", "published_date"]],
            ord_new[["company_number", "published_date"]],
        ]
    )
    ords["month"] = ords.published_date.str[:7]
    gaz_m = ords.groupby("month").size().rename("gazette_orders")
    compulsory["month"] = compulsory.month_registered
    off_m = compulsory.groupby("month").size().rename("official_cl")
    lr = pd.read_csv(RAW / "insolvency_service" / "long_run_series_jun2026.csv")
    lr_m = lr.set_index("period")["compliq_ew_nsa"]
    lr_m = pd.to_numeric(lr_m, errors="coerce").rename("official_cl_ew_longrun")

    joined = pd.concat([gaz_m, off_m, lr_m], axis=1).loc["2022-01":"2026-06"].dropna()
    r_official = joined.gazette_orders.corr(joined.official_cl)
    r_longrun = joined.gazette_orders.corr(joined.official_cl_ew_longrun)
    ratio = (joined.gazette_orders / joined.official_cl).mean()
    q = joined.copy()
    q.index = pd.PeriodIndex(q.index, freq="M").asfreq("Q")
    qq = q.groupby(level=0).sum()
    r_quarterly = qq.gazette_orders.corr(qq.official_cl)
    # Case-level reconciliation: the strongest test. Publication-timing noise makes
    # monthly correlation an understatement; the case-level overlap is the census claim.
    gaz_numbers = set(ords.company_number.dropna())
    case_overlap = np.mean([n in comp_numbers for n in gaz_numbers]) if gaz_numbers else np.nan
    out["s0_6"] = {
        "months_compared": int(len(joined)),
        "pearson_r_monthly_gazette_vs_official_recordlevel": round(float(r_official), 3),
        "pearson_r_monthly_gazette_vs_official_ew_longrun": round(float(r_longrun), 3),
        "pearson_r_quarterly_gazette_vs_official_recordlevel": round(float(r_quarterly), 3),
        "mean_ratio_gazette_over_official": round(float(ratio), 3),
        "case_level_gazette_orders_in_official_cl": round(float(case_overlap), 3),
        "n_gazette_order_numbers": int(len(gaz_numbers)),
    }
    print("\nS0-6 aggregate reconciliation (2022-01..2026-06)")
    print(f"  months: {len(joined)}; monthly r vs record-level CL: {r_official:.3f}; vs long-run E&W CL: {r_longrun:.3f}")
    print(f"  quarterly r vs record-level CL: {r_quarterly:.3f}; mean Gazette/official ratio: {ratio:.3f}")
    print(f"  case-level: {len(gaz_numbers):,} Gazette order numbers, {case_overlap:.1%} found in official compulsory-liquidation records")

    # ---------- verdict ----------
    parse_rate = out["s0_2"]["parse_rate_2022_2026"]
    number_rate = out["s0_4"]["company_number_rate_fulltext_sample"]
    recon_case = out["s0_6"]["case_level_gazette_orders_in_official_cl"]
    recon_q = out["s0_6"]["pearson_r_quarterly_gazette_vs_official_recordlevel"]
    seq_n = out["s0_5"]["sample_petitions_2022_2024H1_with_number"]
    hmrc_seen = out["s0_3"]["type_shares_all_parsed"].get("hmrc", 0) > 0

    reasons = []
    if parse_rate >= 0.90:
        reasons.append(f"petitioner parse rate {parse_rate:.0%} (>=90%)")
        parse_grade = "pass"
    elif parse_rate >= 0.70:
        reasons.append(f"petitioner parse rate {parse_rate:.0%} (70-90%: thin)")
        parse_grade = "marginal"
    else:
        reasons.append(f"petitioner parse rate {parse_rate:.0%} (<70%: design not observable at scale)")
        parse_grade = "fail"
    number_grade = "pass" if number_rate >= 0.90 else ("marginal" if number_rate >= 0.75 else "fail")
    reasons.append(f"company-number rate in full text {number_rate:.0%}")
    recon_grade = (
        "pass" if (recon_case >= 0.90 and recon_q >= 0.90)
        else ("marginal" if (recon_case >= 0.75 or recon_q >= 0.75) else "fail")
    )
    reasons.append(f"reconciliation: case-level overlap {recon_case:.0%}, quarterly r {recon_q:.2f}")
    seq_grade = "pass" if seq_n >= 50 else ("marginal" if seq_n >= 25 else "fail")
    reasons.append(f"sequencing sample n {seq_n}")
    class_grade = "pass" if hmrc_seen else "fail"
    reasons.append("HMRC classifiable" if hmrc_seen else "HMRC not identifiable in parsed names")

    grades = [parse_grade, number_grade, recon_grade, seq_grade, class_grade]
    if "fail" in grades:
        verdict = "FAIL"
    elif "marginal" in grades:
        verdict = "MARGINAL"
    else:
        verdict = "PASS"
    out["verdict"] = verdict
    out["verdict_reasons"] = reasons

    (RESULTS / "stage0.json").write_text(json.dumps(out, indent=2))
    print(f"\nVERDICT: {verdict}")
    for r in reasons:
        print(f"  - {r}")
    print(f"\nWrote {RESULTS / 'stage0.json'}")


if __name__ == "__main__":
    main()
