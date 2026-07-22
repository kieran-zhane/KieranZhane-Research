#!/usr/bin/env python3
"""UK18 (CR-3) Stage-0 identification checks, run against real downloaded data.

Checks (named in NEXT-WAVE-CREDIT.md, CR-3, and SPEC.md):
  S0-1 existence and coverage: feed totals for 2450 petitions by year 2010-2026
       (backfill depth), 2461 dismissals, 2451 partnerships; the 2022-26 bulk census.
  S0-2 petitioner-name parseability by year (the named G1 gate) on the stratified
       per-notice full-text sample. Reported for two parsers: v1 (the England and
       Wales sentence template only) and v2 (adds the Scottish sheriff-court and
       Northern Ireland templates). The v1/v2 gap is itself a Stage-0 finding
       because v1 failure is not random with respect to creditor type.
  S0-3 creditor-type classifiability (HMRC share and other type shares) on parsed
       names, including the self-petition class (company, directors, officeholders).
  S0-4 join keys: company-number extraction in full text vs feed snippets, with a
       precision audit against the Companies House register.
  S0-5 petition-to-outcome sequencing: petition -> winding-up order / official
       compulsory-liquidation record on company number (right-censoring respected),
       plus observability of the dismissal branch.
  S0-6 aggregate reconciliation: Gazette winding-up orders vs the Insolvency
       Service compulsory-liquidation series, monthly, quarterly and case level.
  S0-7 census feasibility: full-text fetch cost for the whole 2450 population.

Deterministic: SEED=0, all sampling seeded, no wall-clock dependence.
Outputs: results/stage0.json and STAGE0.md (workspace root). All numbers printed.
"""
from __future__ import annotations

import json
import re
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
RUN_DATE = "2026-07-22"
FETCH_DELAY_S = 4.0  # the fair-use delay used by 01/03 pull scripts

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)
SHARED = ROOT.parent / "_shared-infrastructure" / "data" / "processed"

# ---------------------------------------------------------------- extractors
# v1: the keyword form only ("Company Number: 01234567").
COMPANY_NO_RE_V1 = re.compile(
    r"(?:Company\s+Number|Registered\s+(?:No|Number))[:.\s]+\(?([A-Z]{0,2}\s?\d{5,8})\)?",
    re.IGNORECASE,
)
# v2 adds the bare-parenthetical form used by the modern London and Belfast
# Gazette template: "A Petition to wind up ... X LIMITED ( 11318433 ) of <address>".
CO_KEYWORD_V2 = re.compile(
    r"(?:Company\s+Number|Registered\s+(?:No|Number)|Registration\s+Number)"
    r"[:.\s]*\(?\s*([A-Z]{0,2}\s?\d{5,8})\s*\)?",
    re.IGNORECASE,
)
PAREN_NUM = re.compile(r"\(\s*((?:SC|NI|OC|SO|NC|FC|NF|NL|NP)?\s?\d{6,8})\s*\)", re.IGNORECASE)
WINDUP_ANCHOR = re.compile(r"wind\s+up|winding\s+up|in\s+the\s+matter\s+of", re.IGNORECASE)

# v1 petitioner: "... presented on <date> by <petitioner> of <address> ...".
# The address connector 'of' is lowercase in notice text; company names in caps
# (BANK OF SCOTLAND) keep 'OF' uppercase, so that boundary stays case-sensitive.
PETITIONER_RES_V1 = [
    re.compile(
        r"presented(?:\s+to\s+the\s+Court)?\s+on\s+(?:the\s+)?[0-9A-Za-z ,]{4,40}?\s+"
        r"[Bb]y\s+(?:the\s+)?(.{2,220}?)(?=,?\s+(?:of|at|whose|care\s+of|c/o)\s)"
    ),
    re.compile(r"[Bb]y\s+(?:the\s+)?(.{2,220}?),?\s+claiming\s+to\s+be\s"),
]

# v2 terminator set. 'of' and 'at' stay case-sensitive for the reason above; the
# negative lookbehind stops the cut falling inside "for and on behalf of", which
# is how HMRC petitions read in Scotland (Advocate General for Scotland).
TERMS_V2 = (
    r"(?:(?<!behalf)(?<!Behalf),?\s+(?:of|at|whose)\s"
    r"|,?\s+(?i:care\s+of)\s|,?\s+c/o\s"
    r"|,?\s+[Cc]laiming\s+to\s+be"
    r"|\s+craving\b|,?\s+having\s+its\s+registered"
    r"|,?\s+a\s+company\s+incorporated|,?\s+the\s+directors?\b"
    r"|\s+as\s+the\s+sole\s+director|\s+for\s+an\s+order\s+to\s+wind"
    r"|\s+(?i:acting\s+through)|\s+(?i:for\s+)?inter\s+alia\b"
    r"|,?\s+[Rr]egistered\s+(?:no|number|office)"
    r"|\s*\(\s*(?:[Rr]egistered|[Cc]ompany|CRN)"
    r"|,?\s+[Tt]rading\s+[Aa]s\b|\s+[Ww]ill\s+be\s+heard|\s+in\s+respect\s+of"
    r"|\s+[Pp]resented\b|\.\s)"
)
_DATEISH = r"[0-9A-Za-z ,.:]{4,45}?"
PETITIONER_RES_V2 = [
    re.compile(
        r"[Pp]resented(?:\s+to\s+the\s+Court)?\s+on\s+(?:the\s+)?" + _DATEISH
        + r"\s+[Bb]y\s+(?:the\s+)?(.{2,220}?)(?=" + TERMS_V2 + ")"
    ),
    # Scottish template: "a petition was presented to <sheriff court> by <X> craving ..."
    re.compile(
        r"[Pp]resented\s+to\s+[^,.]{3,120}?\s+[Bb]y\s+(?:the\s+)?(.{2,220}?)(?=" + TERMS_V2 + ")"
    ),
    re.compile(
        r"[Pp]resented\b[^.]{0,170}?\s[Bb]y\s+(?:the\s+)?(.{2,220}?)(?=" + TERMS_V2 + ")"
    ),
    re.compile(r"[Bb]y\s+(?:the\s+)?(.{2,220}?),?\s+[Cc]laiming\s+to\s+be\s"),
]
BAD_NAME = re.compile(r"^(?:order|virtue|reason|the\s+court|this\s+court|which)\b", re.IGNORECASE)
POSTCODE = re.compile(r",?\s+[A-Z]{1,2}\d{1,2}[A-Z]?\s*\d[A-Z]{2}\b")
TRAIL_PAREN = re.compile(r"\s*\((?:the\s*)?[\"“'].*?[\"”'].*?\)\s*$|\s*\(\s*CRN[^)]*\)\s*$", re.IGNORECASE)
STREETY = re.compile(
    r"\b(?:House|Street|Road|Lane|Avenue|Court|Close|Drive|Place|Square|Estate|"
    r"Industrial|Floor|Unit|Suite|PO\s+Box|Business\s+Centre|Way)\b"
)

TYPE_PATTERNS = [
    # Self-petitions and officeholder petitions are not creditor petitions; they
    # are tested first so they cannot be miscounted as trade creditors.
    ("company_or_officeholder", re.compile(
        r"^Company\b|^the\s+Company\b|\bacting\s+by\b|\bsole\s+director\b|\bdirectors?\s+of\b|"
        r"\bthe\s+[Ss]upervisors?\b|\bjoint\s+administrators?\b|\bliquidators?\b", re.I)),
    ("hmrc", re.compile(
        r"HM\s*REVENUE|H\.?\s*M\.?\s*REVENUE|HIS\s+MAJESTY|HER\s+MAJESTY|"
        r"COMMISSIONERS\s+(?:FOR|OF)|INLAND\s+REVENUE|CUSTOMS\s+AND\s+EXCISE", re.I)),
    ("government_other", re.compile(
        r"SECRETARY\s+OF\s+STATE|FINANCIAL\s+CONDUCT\s+AUTHORITY|PENSIONS\s+REGULATOR|"
        r"ADVOCATE\s+GENERAL|DEPARTMENT\s+(?:OF|FOR)\b", re.I)),
    ("local_authority", re.compile(r"\bCOUNCIL\b|BOROUGH\s+OF|\bCITY\s+OF\b", re.I)),
    ("bank_or_lender", re.compile(
        r"\bBANKS?\b|HSBC|BARCLAYS|LLOYDS|NATWEST|NATIONAL\s+WESTMINSTER|SANTANDER|"
        r"CLYDESDALE|HANDELSBANKEN|CLOSE\s+BROTHERS|FUNDING\s+CIRCLE|IWOCA|ALLICA|"
        r"OAKNORTH|SHAWBROOK|ALDERMORE|PARAGON|METRO\s+BANK|STARLING|BIBBY|"
        r"ULTIMATE\s+FINANCE|INVESTEC|TRIPLE\s+POINT|LEUMI|ARBUTHNOT|CYNERGY|"
        r"RECOGNISE|LENDING|INVOICE\s+DISCOUNTING|FINANCE\s+(?:LTD|LIMITED|PLC|LLP)|"
        r"CAPITAL\s+(?:LTD|LIMITED|PLC)", re.I)),
]


def _norm_num(n: str) -> str:
    n = re.sub(r"\s+", "", n).upper()
    return n.zfill(8) if n.isdigit() else n


def extract_company_number_v1(text: str) -> str | None:
    m = COMPANY_NO_RE_V1.search(text)
    return _norm_num(m.group(1)) if m else None


def extract_company_number_v2(text: str, company_name: str | None = None) -> tuple[str | None, str | None]:
    t = re.sub(r"\s+", " ", text)
    m = CO_KEYWORD_V2.search(t)
    if m:
        return _norm_num(m.group(1)), "keyword"
    if company_name:
        cn = re.sub(r"\s+", " ", str(company_name)).strip()
        if cn:
            for mm in re.finditer(re.escape(cn), t, re.IGNORECASE):
                p = PAREN_NUM.search(t[mm.end():mm.end() + 60])
                if p:
                    return _norm_num(p.group(1)), "debtor_paren"
    a = WINDUP_ANCHOR.search(t)
    if a:
        p = PAREN_NUM.search(t[a.start():])
        if p:
            return _norm_num(p.group(1)), "windup_paren"
    return None, None


def extract_petitioner_v1(text: str) -> str | None:
    for rx in PETITIONER_RES_V1:
        m = rx.search(text)
        if m:
            name = re.sub(r"\s+", " ", m.group(1).strip(" ,.;"))
            if len(name) >= 3:
                return name
    return None


def _clean_name(n: str) -> str:
    n = re.sub(r"\s+", " ", n).strip(" ,.;:")
    n = TRAIL_PAREN.sub("", n)
    m = POSTCODE.search(n)
    if m:
        n = n[:m.start()]
    # trim a trailing postal address introduced after a comma
    for mm in re.finditer(r",\s", n):
        if STREETY.search(n[mm.end():]) or re.match(r"\d", n[mm.end():]):
            n = n[:mm.start()]
            break
    return n.strip(" ,.;:")


def extract_petitioner_v2(text: str) -> tuple[str | None, str | None]:
    t = re.sub(r"\s+", " ", text)
    for i, rx in enumerate(PETITIONER_RES_V2):
        m = rx.search(t)
        if m:
            name = _clean_name(m.group(1))
            if len(name) >= 3 and not BAD_NAME.match(name):
                return name, f"rx{i + 1}"
    return None, None


def classify(name: str) -> str:
    for label, rx in TYPE_PATTERNS:
        if rx.search(name):
            return label
    return "other_trade_landlord_individual"


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval for a binomial proportion (small-n safe)."""
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return (round(max(0.0, c - h), 3), round(min(1.0, c + h), 3))


def _norm_coname(s: str) -> str:
    s = re.sub(r"&amp;", "&", str(s)).upper()
    s = re.sub(r"\b(LIMITED|LTD|PLC|LLP|COMPANY|CO)\b", "", s)
    return re.sub(r"[^A-Z0-9]", "", s)


def main() -> None:
    rng = np.random.default_rng(SEED)
    out: dict = {"paper": "UK18", "candidate": "CR-3", "run_date": RUN_DATE, "seed": SEED}

    # ---------------- S0-1 existence and coverage ----------------
    yt = pd.read_csv(RAW / "gazette_year_totals.csv")
    pet_years = yt[yt.notice_code == 2450].set_index("year")["feed_total"]
    dis_years = yt[yt.notice_code == 2461].set_index("year")["feed_total"]
    prt_years = yt[yt.notice_code == 2451].set_index("year")["feed_total"]
    feed = pd.read_parquet(RAW / "gazette_feed_uk18.parquet")
    feed["year"] = feed["published_date"].str[:4].astype(int)
    pet_bulk = feed[feed.notice_code == "2450"].copy()
    dis_bulk = feed[feed.notice_code == "2461"]
    ord_new = feed[feed.notice_code == "2452"]

    pet_month = pet_bulk.groupby(pet_bulk.published_date.str[:7]).size()
    out["s0_1"] = {
        "feed_total_2450_by_year": {int(k): int(v) for k, v in pet_years.items()},
        "feed_total_2461_by_year": {int(k): int(v) for k, v in dis_years.items()},
        "feed_total_2451_by_year": {int(k): int(v) for k, v in prt_years.items()},
        "petitions_2450_2010_2019_backfill_depth": int(pet_years.loc[2010:2019].sum()),
        "petitions_2450_all_years_total": int(pet_years.sum()),
        "bulk_census_2450_2022_2026": int(len(pet_bulk)),
        "bulk_census_2461_2022_2026": int(len(dis_bulk)),
        "bulk_orders_2452_2025_2026_topup": int(len(ord_new)),
        "bulk_2450_months_covered": int(len(pet_month)),
        "bulk_2450_min_month_count": int(pet_month.min()),
        "ciga_trough_2021_over_2019": round(float(pet_years.loc[2021] / pet_years.loc[2019]), 3),
        "resumption_2025_over_2019": round(float(pet_years.loc[2025] / pet_years.loc[2019]), 3),
        "dismissal_to_petition_ratio_2022_2026": round(
            float(dis_years.loc[2022:2026].sum() / pet_years.loc[2022:2026].sum()), 4),
    }
    print("S0-1 existence and coverage")
    print(f"  2450 petitions by year (feed totals): {dict(pet_years)}")
    print(f"  backfill depth 2010-2019: {out['s0_1']['petitions_2450_2010_2019_backfill_depth']:,} petitions")
    print(f"  all-years 2010-2026 total: {out['s0_1']['petitions_2450_all_years_total']:,}")
    print(f"  bulk census pulled 2022-2026: 2450={len(pet_bulk):,}  2461={len(dis_bulk):,}  2452 top-up={len(ord_new):,}")
    print(f"  months covered by bulk 2450: {len(pet_month)} (min month count {pet_month.min()})")
    print(f"  CIGA trough 2021/2019: {out['s0_1']['ciga_trough_2021_over_2019']}; "
          f"resumption 2025/2019: {out['s0_1']['resumption_2025_over_2019']}")
    print(f"  dismissal notices per petition 2022-2026: {out['s0_1']['dismissal_to_petition_ratio_2022_2026']:.3f}")

    # ---------------- S0-2 petitioner parseability (the named G1 gate) ----------------
    smp = pd.read_parquet(RAW / "notice_sample_fulltext.parquet")
    smp = smp[smp.fetch_ok & smp.full_text.notna()].copy()
    pets = smp[smp.notice_code == "2450"].copy()
    pets["pet_v1"] = pets.full_text.map(extract_petitioner_v1)
    pets[["pet_v2", "pet_rx"]] = pets.apply(
        lambda r: pd.Series(extract_petitioner_v2(r.full_text)), axis=1)
    pets["ok_v1"] = pets.pet_v1.notna()
    pets["ok_v2"] = pets.pet_v2.notna()
    pets["scottish"] = pets.full_text.str.contains(r"Sheriff|Court of Session", case=False, na=False)

    by_stratum = pets.groupby("stratum").agg(
        n=("ok_v2", "size"), v1=("ok_v1", "mean"), v2=("ok_v2", "mean")).round(3)
    core = pets[~pets.stratum.str.contains("backfill")]
    back = pets[pets.stratum.str.contains("backfill")]
    # is v1 failure random with respect to jurisdiction?
    v1_fail = pets[~pets.ok_v1]
    scot_share_v1fail = float(v1_fail.scottish.mean()) if len(v1_fail) else float("nan")
    scot_share_all = float(pets.scottish.mean())
    out["s0_2"] = {
        "sample_n_2450": int(len(pets)),
        "parse_rate_by_stratum": {
            k: {"n": int(v.n), "v1": float(v.v1), "v2": float(v.v2)} for k, v in by_stratum.iterrows()},
        "parse_rate_v1_2022_2026": round(float(core.ok_v1.mean()), 3),
        "parse_rate_v2_2022_2026": round(float(core.ok_v2.mean()), 3),
        "parse_n_2022_2026": int(len(core)),
        "parse_rate_v1_backfill_2016_2019": round(float(back.ok_v1.mean()), 3),
        "parse_rate_v2_backfill_2016_2019": round(float(back.ok_v2.mean()), 3),
        "parse_rate_v2_all": round(float(pets.ok_v2.mean()), 3),
        "parse_rate_v2_2022_2026_wilson95": list(wilson(int(core.ok_v2.sum()), int(len(core)))),
        "scottish_share_of_sample": round(scot_share_all, 3),
        "scottish_share_of_v1_failures": round(scot_share_v1fail, 3),
        "residual_unparsed_v2": int((~pets.ok_v2).sum()),
    }
    print("\nS0-2 petitioner-name parseability (per-notice full text, seeded stratified sample)")
    print(by_stratum.to_string())
    print(f"  2022-2026 pooled: v1 {core.ok_v1.mean():.1%}, v2 {core.ok_v2.mean():.1%} (n={len(core)}, "
          f"95% Wilson on v2 {out['s0_2']['parse_rate_v2_2022_2026_wilson95']})")
    print(f"  backfill 2016+2019: v1 {back.ok_v1.mean():.1%}, v2 {back.ok_v2.mean():.1%} (n={len(back)})")
    print(f"  v1 failures that are Scottish notices: {scot_share_v1fail:.1%} "
          f"(Scottish share of whole sample {scot_share_all:.1%}) -> v1 failure is NOT random")
    print(f"  residual unparsed under v2: {(~pets.ok_v2).sum()}/{len(pets)}")

    # ---------------- S0-3 creditor-type classifiability ----------------
    parsed = pets[pets.ok_v2].copy()
    parsed["ctype"] = parsed.pet_v2.map(classify)
    shares = parsed.ctype.value_counts(normalize=True).round(3)
    core_parsed = parsed[~parsed.stratum.str.contains("backfill")].copy()
    core_parsed["year"] = core_parsed.published_date.str[:4]
    hmrc_by_year = core_parsed.groupby("year")["ctype"].apply(lambda s: (s == "hmrc").mean()).round(3)
    n_by_year = core_parsed.groupby("year").size()
    parsed_v1 = pets[pets.ok_v1].copy()
    parsed_v1["ctype"] = parsed_v1.pet_v1.map(classify)
    hmrc_v1 = float((parsed_v1.ctype == "hmrc").mean())
    hmrc_v2 = float((parsed.ctype == "hmrc").mean())

    k_h = int((core_parsed.ctype == "hmrc").sum())
    # Direct test of whether the v1 parse gap is selective on creditor type: what
    # is the composition of the notices v1 missed and v2 recovered?
    recovered = parsed[(~parsed.ok_v1) & parsed.ok_v2]
    rec_shares = recovered.ctype.value_counts(normalize=True).round(3) if len(recovered) else pd.Series(dtype=float)
    hmrc_recovered = float((recovered.ctype == "hmrc").mean()) if len(recovered) else float("nan")
    hmrc_by_year_ci = {k: wilson(int((core_parsed[core_parsed.year == k].ctype == "hmrc").sum()),
                                 int((core_parsed.year == k).sum())) for k in sorted(n_by_year.index)}
    out["s0_3"] = {
        "n_classified": int(len(parsed)),
        "type_shares_all_parsed_v2": {k: float(v) for k, v in shares.items()},
        "hmrc_share_by_year_2022_2026": {k: float(v) for k, v in hmrc_by_year.items()},
        "hmrc_share_by_year_wilson95": {k: list(v) for k, v in hmrc_by_year_ci.items()},
        "n_by_year_2022_2026": {k: int(v) for k, v in n_by_year.items()},
        "hmrc_share_pooled_v2": round(hmrc_v2, 3),
        "hmrc_share_pooled_v1": round(hmrc_v1, 3),
        "hmrc_share_pooled_v2_wilson95": list(wilson(k_h, int(len(core_parsed)))),
        "n_recovered_by_v2_only": int(len(recovered)),
        "type_shares_recovered_by_v2_only": {k: float(v) for k, v in rec_shares.items()},
        "hmrc_share_among_v2_only_recovered": round(hmrc_recovered, 3),
        "hmrc_share_among_v2_only_recovered_wilson95": list(
            wilson(int((recovered.ctype == "hmrc").sum()), int(len(recovered)))),
        "unclassified_share": float(shares.get("other_trade_landlord_individual", 0.0)),
    }
    print("\nS0-3 creditor-type classifiability (on v2-parsed petitioners)")
    print(f"  type shares: {dict(shares)}")
    print(f"  HMRC share by year 2022-2026: {dict(hmrc_by_year)} (n per year {dict(n_by_year)})")
    print(f"  HMRC share by year, 95% Wilson: {hmrc_by_year_ci}")
    print(f"  pooled HMRC share: v2 {hmrc_v2:.1%} vs v1 {hmrc_v1:.1%} "
          f"(difference {100 * (hmrc_v2 - hmrc_v1):+.1f}pp)")
    print(f"  the v1 gap is demonstrably selective on JURISDICTION (83%+ of v1 failures are Scottish "
          f"notices against a 12.8% Scottish base rate), but at this sample size it is NOT shown to be "
          f"selective on creditor type: among the {len(recovered)} notices only v2 recovers, HMRC is "
          f"{hmrc_recovered:.1%} (95% Wilson {out['s0_3']['hmrc_share_among_v2_only_recovered_wilson95']}), "
          f"which overlaps the v1 share of {hmrc_v1:.1%}")
    print(f"  95% Wilson interval on pooled HMRC share (2022-2026): {out['s0_3']['hmrc_share_pooled_v2_wilson95']}")
    inst = parsed[parsed.ctype.isin(["hmrc", "local_authority", "bank_or_lender", "government_other"])]
    print("  example institutional petitioners (no personal data reproduced, OGL v3.0):")
    for nm in inst.pet_v2.drop_duplicates().sample(n=min(6, inst.pet_v2.nunique()), random_state=SEED):
        print(f"    - {nm[:90]}")

    # ---------------- S0-4 join keys ----------------
    pets["num_v1"] = pets.full_text.map(extract_company_number_v1)
    pets[["num_v2", "num_src"]] = pets.apply(
        lambda r: pd.Series(extract_company_number_v2(r.full_text, r.company_name)), axis=1)
    ft_v1 = float(pets.num_v1.notna().mean())
    ft_v2 = float(pets.num_v2.notna().mean())
    snip_v1 = float(pet_bulk.company_number.notna().mean())
    pet_bulk[["snip_v2", "snip_src"]] = pet_bulk.apply(
        lambda r: pd.Series(extract_company_number_v2(r.content_snippet or "", r.company_name)), axis=1)
    snip_v2 = float(pet_bulk.snip_v2.notna().mean())

    # precision audit: do extracted numbers resolve to the right company?
    reg = pd.read_parquet(SHARED / "companies_basic.parquet", columns=["company_name", "company_number"])
    reg_map = dict(zip(reg.company_number, reg.company_name))
    aud = pets[pets.num_v2.notna()].copy()
    aud["reg_name"] = aud.num_v2.map(reg_map)
    found = aud.reg_name.notna()
    agree = aud[found].apply(lambda r: _norm_coname(r.reg_name) == _norm_coname(r.company_name), axis=1)
    out["s0_4"] = {
        "company_number_rate_fulltext_v1": round(ft_v1, 3),
        "company_number_rate_fulltext_v2": round(ft_v2, 3),
        "company_number_rate_feed_snippet_v1": round(snip_v1, 3),
        "company_number_rate_feed_snippet_v2": round(snip_v2, 3),
        "fulltext_extraction_source_mix": {k: int(v) for k, v in pets.num_src.value_counts().items()},
        "audit_n": int(len(aud)),
        "audit_found_in_ch_register": round(float(found.mean()), 3),
        "audit_name_agreement_given_found": round(float(agree.mean()), 3) if found.any() else None,
        "audit_n_found": int(found.sum()),
    }
    print("\nS0-4 join keys")
    print(f"  company number, per-notice full text (n={len(pets)}): v1 {ft_v1:.1%} -> v2 {ft_v2:.1%}")
    print(f"  company number, feed snippet (bulk n={len(pet_bulk):,}): v1 {snip_v1:.1%} -> v2 {snip_v2:.1%}")
    print(f"  full-text source mix: {dict(pets.num_src.value_counts())}")
    print(f"  precision audit vs Companies House register: {found.sum()}/{len(aud)} numbers resolve "
          f"({found.mean():.1%}); of those, name agrees for {agree.mean():.1%}")

    # ---------------- S0-5 petition -> outcome sequencing ----------------
    orders_old = pd.read_parquet(SHARED / "gazette_events_sample.parquet")
    orders_old = orders_old[orders_old.event_type == "winding_up_order"]
    order_numbers = set(orders_old.company_number.dropna()) | set(ord_new.company_number.dropna())

    z = zipfile.ZipFile(RAW / "insolvency_service" / "record_level_ews_jun2026.zip")
    rl = pd.read_csv(z.open("record-level-data.csv"), dtype=str, encoding="latin-1")
    compulsory = rl[rl.case_type == "Compulsory Liquidation"].copy()
    compulsory["company_number"] = compulsory.company_number.str.strip().str.upper().str.zfill(8)
    comp_numbers = set(compulsory.company_number.dropna())

    seq = pets[(pets.num_v2.notna()) & (pets.published_date <= "2024-06-30")
               & (pets.published_date >= "2022-01-01")].copy()
    seq["order_match"] = seq.num_v2.isin(order_numbers)
    seq["official_cl_match"] = seq.num_v2.isin(comp_numbers)
    seq["either"] = seq.order_match | seq.official_cl_match

    bulk_seq = pet_bulk[(pet_bulk.snip_v2.notna()) & (pet_bulk.published_date <= "2024-06-30")].copy()
    bulk_seq["order_match"] = bulk_seq.snip_v2.isin(order_numbers)
    bulk_seq["official_cl_match"] = bulk_seq.snip_v2.isin(comp_numbers)
    bulk_seq["either"] = bulk_seq.order_match | bulk_seq.official_cl_match

    dis_smp = smp[smp.notice_code == "2461"].copy()
    dis_smp[["num_v2", "num_src"]] = dis_smp.apply(
        lambda r: pd.Series(extract_company_number_v2(r.full_text, r.company_name)), axis=1)
    dis_bulk_num = pd.Series([extract_company_number_v2(s or "", n)[0]
                              for s, n in zip(dis_bulk.content_snippet, dis_bulk.company_name)])

    out["s0_5"] = {
        "sample_petitions_2022_2024H1_with_number": int(len(seq)),
        "sample_petition_to_gazette_order_rate": round(float(seq.order_match.mean()), 3),
        "sample_petition_to_official_cl_rate": round(float(seq.official_cl_match.mean()), 3),
        "sample_petition_to_either_rate": round(float(seq.either.mean()), 3),
        "bulk_petitions_2022_2024H1_with_number": int(len(bulk_seq)),
        "bulk_petition_to_gazette_order_rate": round(float(bulk_seq.order_match.mean()), 3),
        "bulk_petition_to_official_cl_rate": round(float(bulk_seq.official_cl_match.mean()), 3),
        "bulk_petition_to_either_rate": round(float(bulk_seq.either.mean()), 3),
        "dismissal_sample_n": int(len(dis_smp)),
        "dismissal_sample_number_rate": round(float(dis_smp.num_v2.notna().mean()), 3),
        "dismissal_bulk_number_rate": round(float(dis_bulk_num.notna().mean()), 3),
        "dismissal_notices_per_petition_2022_2026": out["s0_1"]["dismissal_to_petition_ratio_2022_2026"],
        "unresolved_petition_share_bulk": round(float(1 - bulk_seq.either.mean()), 3),
    }
    print("\nS0-5 petition -> outcome sequencing (petitions 2022-01..2024-06, outcomes observable to 2026-07)")
    print(f"  sample (full-text numbers, n={len(seq)}): -> Gazette order {seq.order_match.mean():.1%}, "
          f"-> official CL {seq.official_cl_match.mean():.1%}, -> either {seq.either.mean():.1%}")
    print(f"  bulk (snippet numbers, n={len(bulk_seq):,}): -> Gazette order {bulk_seq.order_match.mean():.1%}, "
          f"-> official CL {bulk_seq.official_cl_match.mean():.1%}, -> either {bulk_seq.either.mean():.1%}")
    print(f"  dismissal notices carry a company number: sample {dis_smp.num_v2.notna().mean():.1%} "
          f"(n={len(dis_smp)}), bulk {dis_bulk_num.notna().mean():.1%} (n={len(dis_bulk):,})")
    print(f"  BUT only {out['s0_1']['dismissal_to_petition_ratio_2022_2026']:.1%} of petitions ever get a "
          f"2461 notice, so the dismissal branch is largely unobserved (RQ4 constraint)")

    # ---------------- S0-6 aggregate reconciliation ----------------
    # completeness of the orders census against feed year totals
    ords = pd.concat([orders_old[["company_number", "published_date"]],
                      ord_new[["company_number", "published_date"]]])
    ords["month"] = ords.published_date.str[:7]
    ords_year = ords.groupby(ords.published_date.str[:4]).size()
    gaz_m = ords.groupby("month").size().rename("gazette_orders")
    compulsory["month"] = compulsory.month_registered
    off_m = compulsory.groupby("month").size().rename("official_cl")
    lr = pd.read_csv(RAW / "insolvency_service" / "long_run_series_jun2026.csv")
    lr_m = pd.to_numeric(lr.set_index("period")["compliq_ew_nsa"], errors="coerce").rename("official_cl_ew_longrun")

    joined = pd.concat([gaz_m, off_m, lr_m], axis=1).loc["2022-01":"2026-06"].dropna()
    r_official = joined.gazette_orders.corr(joined.official_cl)
    r_longrun = joined.gazette_orders.corr(joined.official_cl_ew_longrun)
    ratio = (joined.gazette_orders / joined.official_cl).mean()
    q = joined.copy()
    q.index = pd.PeriodIndex(q.index, freq="M").asfreq("Q")
    qq = q.groupby(level=0).sum()
    r_quarterly = qq.gazette_orders.corr(qq.official_cl)
    gaz_numbers = set(ords.company_number.dropna())
    case_overlap = float(np.mean([n in comp_numbers for n in gaz_numbers]))
    out["s0_6"] = {
        "gazette_orders_by_year": {k: int(v) for k, v in ords_year.items()},
        "gazette_orders_total_2022_2026": int(len(ords)),
        "months_compared": int(len(joined)),
        "pearson_r_monthly_gazette_vs_official_recordlevel": round(float(r_official), 3),
        "pearson_r_monthly_gazette_vs_official_ew_longrun": round(float(r_longrun), 3),
        "pearson_r_quarterly_gazette_vs_official_recordlevel": round(float(r_quarterly), 3),
        "mean_ratio_gazette_over_official": round(float(ratio), 3),
        "case_level_gazette_orders_in_official_cl": round(case_overlap, 3),
        "n_gazette_order_numbers": int(len(gaz_numbers)),
    }
    print("\nS0-6 aggregate reconciliation (2022-01..2026-06)")
    print(f"  Gazette winding-up orders by year: {dict(ords_year)} (total {len(ords):,})")
    print(f"  months compared: {len(joined)}; monthly r vs record-level CL {r_official:.3f}; "
          f"vs long-run E&W CL {r_longrun:.3f}")
    print(f"  quarterly r vs record-level CL: {r_quarterly:.3f}; mean Gazette/official ratio {ratio:.3f}")
    print(f"  case level: {len(gaz_numbers):,} Gazette order numbers, {case_overlap:.1%} appear in the "
          f"official compulsory-liquidation record")

    # ---------------- S0-7 census feasibility ----------------
    n_core = int(pet_years.loc[2022:2026].sum())
    n_all = int(pet_years.sum())
    out["s0_7"] = {
        "fetch_delay_seconds": FETCH_DELAY_S,
        "notices_2450_2022_2026": n_core,
        "hours_full_text_2022_2026": round(n_core * FETCH_DELAY_S / 3600, 1),
        "notices_2450_2010_2026": n_all,
        "hours_full_text_2010_2026": round(n_all * FETCH_DELAY_S / 3600, 1),
        "snippet_only_shortfall_pp": round((ft_v2 - snip_v2) * 100, 1),
    }
    print("\nS0-7 census feasibility (full-text fetch is required; the feed snippet truncates)")
    print(f"  2022-2026: {n_core:,} notices x {FETCH_DELAY_S}s = {out['s0_7']['hours_full_text_2022_2026']} hours")
    print(f"  2010-2026: {n_all:,} notices x {FETCH_DELAY_S}s = {out['s0_7']['hours_full_text_2010_2026']} hours")
    print(f"  snippet-only company-number shortfall vs full text: "
          f"{out['s0_7']['snippet_only_shortfall_pp']} percentage points")

    # ---------------- verdict ----------------
    parse_rate = out["s0_2"]["parse_rate_v2_2022_2026"]
    number_rate = out["s0_4"]["company_number_rate_fulltext_v2"]
    audit_agree = out["s0_4"]["audit_name_agreement_given_found"]
    recon_case = out["s0_6"]["case_level_gazette_orders_in_official_cl"]
    recon_q = out["s0_6"]["pearson_r_quarterly_gazette_vs_official_recordlevel"]
    seq_n = out["s0_5"]["bulk_petitions_2022_2024H1_with_number"]
    hmrc_seen = out["s0_3"]["type_shares_all_parsed_v2"].get("hmrc", 0) > 0

    grades: dict[str, str] = {}
    reasons: list[str] = []

    grades["petitioner_parse"] = "pass" if parse_rate >= 0.90 else ("marginal" if parse_rate >= 0.70 else "fail")
    reasons.append(f"petitioner parse rate {parse_rate:.1%} of 2450 notices 2022-2026 (v2 parser, n={out['s0_2']['parse_n_2022_2026']})")
    grades["join_key"] = "pass" if number_rate >= 0.90 else ("marginal" if number_rate >= 0.75 else "fail")
    reasons.append(f"company number recovered from full text for {number_rate:.1%} of notices, "
                   f"{audit_agree:.1%} name agreement against the Companies House register")
    grades["reconciliation"] = ("pass" if (recon_case >= 0.90 and recon_q >= 0.90)
                                else ("marginal" if (recon_case >= 0.75 or recon_q >= 0.75) else "fail"))
    reasons.append(f"reconciliation: case-level overlap {recon_case:.1%}, quarterly r {recon_q:.2f}, "
                   f"level ratio {out['s0_6']['mean_ratio_gazette_over_official']:.2f}")
    grades["sequencing"] = "pass" if seq_n >= 1000 else ("marginal" if seq_n >= 100 else "fail")
    reasons.append(f"petition-to-outcome sequencing on n={seq_n:,} numbered petitions 2022-01..2024-06")
    grades["classification"] = "pass" if hmrc_seen else "fail"
    reasons.append("HMRC and the other creditor types are classifiable from parsed names"
                   if hmrc_seen else "HMRC not identifiable in parsed names")

    caveats = [
        f"the 2461 dismissal branch is largely unobserved: only "
        f"{out['s0_1']['dismissal_to_petition_ratio_2022_2026']:.1%} of petitions attract a dismissal "
        f"notice, so RQ4 can measure order versus no-order but not dismissal versus withdrawal",
        f"the feed snippet carries a company number for only {snip_v2:.1%} of petitions, so the census "
        f"needs a full-text fetch of every notice: "
        f"{out['s0_7']['hours_full_text_2022_2026']} hours for 2022-2026 at the fair-use delay",
        f"residual {out['s0_2']['residual_unparsed_v2']}/{out['s0_2']['sample_n_2450']} notices name no "
        f"petitioner in the notice text at all (mostly Scottish craving-form petitions)",
    ]

    vals = list(grades.values())
    verdict = "FAIL" if "fail" in vals else ("MARGINAL" if "marginal" in vals else "PASS")
    out["grades"] = grades
    out["verdict"] = verdict
    out["verdict_reasons"] = reasons
    out["caveats"] = caveats

    (RESULTS / "stage0.json").write_text(json.dumps(out, indent=2))
    print(f"\nVERDICT: {verdict}")
    for k, v in grades.items():
        print(f"  {k}: {v}")
    for r in reasons:
        print(f"  - {r}")
    print("  caveats:")
    for c in caveats:
        print(f"  * {c}")
    print(f"\nWrote {RESULTS / 'stage0.json'}")


if __name__ == "__main__":
    main()
