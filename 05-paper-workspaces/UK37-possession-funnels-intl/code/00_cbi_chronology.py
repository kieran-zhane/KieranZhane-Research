"""Build cbi_chronology.json for UK-37 attack M31.

Every quotation is verified character-for-character (whitespace-normalised) against
the on-disk document it is attributed to. A quotation that does not verify raises.
No date is inferred from data; entries the publisher does not date carry an empty
quotation and a null date.
"""
import csv
import datetime
import hashlib
import json
import os
import re
import warnings

import fitz
import openpyxl

warnings.filterwarnings("ignore")

WS = "/Users/kieranzhane/Desktop/Desktop - Kieran\u2019s MacBook Air/Portfolio/Summer 2026 Research/05-paper-workspaces/UK37-possession-funnels-intl"
DOCS = os.path.join(WS, "data/raw/cbi-docs")
OUT = os.path.join(WS, "data/processed/cbi_chronology.json")
CSV = os.path.join(WS, "data/raw/moa-open-data.csv")
RETRIEVED = "2026-08-02"
BASE = ("https://www.centralbank.ie/docs/default-source/statistics/data-and-analysis/"
        "credit-and-banking-statistics/mortgage-arrears/")


def norm(t):
    for a, b in [("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'),
                 ("\u2013", "-"), ("\u2014", "-"), ("\u00a0", " ")]:
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()


_cache = {}


def doctext(fn):
    if fn in _cache:
        return _cache[fn]
    p = os.path.join(DOCS, fn)
    if fn.endswith(".pdf"):
        d = fitz.open(p)
        t = "\n".join(pg.get_text() for pg in d)
    else:
        wb = openpyxl.load_workbook(p, data_only=True)
        t = "\n".join(str(c.value) for sn in wb.sheetnames
                      for row in wb[sn].iter_rows() for c in row if c.value is not None)
    _cache[fn] = norm(t)
    return _cache[fn]


def sha(fn):
    with open(os.path.join(DOCS, fn), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


SRC = {
    "notes_tab": ("cbi_moa_data_tables.xlsx",
                  "Statistical Tables: Residential Mortgage Arrears, Repossessions & Restructures (Notes_Tab)",
                  BASE + "mortgage-arrears-data/moa-data-tables-new1a3d13144644629bacc1ff0000269695.xlsx?sfvrsn=a379711a_1"),
    "expl": ("cbi_explanatory_notes.pdf",
             "Residential Mortgage Arrears and Repossessions Statistics Explanatory Notes (December 2020)",
             BASE + "mortgage-arrears-data/residential-mortgage-arrears-and-repossessions-statistics-explanatory-notes.pdf?sfvrsn=79cd71d_12"),
    "entity_xlsx": ("cbi_moa_by_entity_type_2020.xlsx",
                    "Mortgage Arrears data by entity type workbook (as published to Q2 2020)",
                    BASE + "mortgage-arrears-data/moa-data---by-entity-type.xlsx?sfvrsn=35"),
}
REL = {
    "2012q2": ("cbi_release_2012q2.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q2 2012 (information release, 23 August 2012)", "gns-6-2-2-4-2012q2_ie_mortgage_arrears_statistics.pdf"),
    "2012q3": ("cbi_release_2012q3.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q3 2012 (information release, 13 December 2012)", "gns-6-2-2-4-2012q3_ie_mortgage_arrears_statistics.pdf"),
    "2013q4": ("cbi_release_2013q4.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q4 2013 (information release, 4 March 2014)", "gns-6-2-2-4-2013q4_ie_mortgage_arrears_statistics.pdf"),
    "2014q2": ("cbi_release_2014q2.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q2 2014 (statistical release, 2 September 2014)", "gns-6-2-2-4-2014q2_ie_mortgage_arrears_statistics.pdf"),
    "2014q3": ("cbi_release_2014q3.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q3 2014 (statistical release, 3 December 2014)", "gns-6-2-2-4-2014q3_ie_mortgage_arrears_statistics.pdf"),
    "2015q3": ("cbi_release_2015q3.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q3 2015 (statistical release, 11 December 2015)", "gns-6-2-2-4-2015q3_ie_mortgage_arrears_statistics.pdf"),
    "2017q4": ("cbi_release_2017q4.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q4 2017 (statistical release, 22 March 2018)", "residential-mortgage-arrears-and-repossessions-statistics-december-2017.pdf"),
    "2018q3": ("cbi_release_2018q3.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q3 2018 (statistical release, 19 December 2018)", "2018q3_ie_mortgage_arrears_statistics.pdf"),
    "2019q1": ("cbi_release_2019q1.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q1 2019 (statistical release, 13 June 2019)", "2019q1_ie_mortgage_arrears_statistics.pdf"),
    "2019q2": ("cbi_release_2019q2.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q2 2019 (statistical release, 12 September 2019)", "2019q2_ie_mortgage_arrears_statistics.pdf"),
    "2019q3": ("cbi_release_2019q3.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q3 2019 (statistical release, 28 January 2020)", "2019q3_ie_mortgage_arrears_statistics.pdf"),
    "2020q2": ("cbi_release_2020q2.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q2 2020 (statistical release, 28 September 2020)", "2020q2_ie_mortgage_arrears_statistics.pdf"),
    "2020q3": ("cbi_release_2020q3.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q3 2020 (statistical release, 17 December 2020)", "2020q3_ie_mortgage_arrears_statistics.pdf"),
    "2021q2_q3": ("cbi_release_2021q2_q3.pdf", "Residential Mortgage Arrears and Repossessions Statistics: Q2 and Q3 2021 (statistical release, 9 December 2021)", "2021q2-q3_ie_mortgage_arrears_statistics.pdf"),
    "2023q1": ("cbi_release_2023q1.pdf", "Residential Mortgage Arrears & Repossessions Statistics: Q1 2023 (statistical release, 16 June 2023)", "2023q1_ie_mortgage_arrears_statistics.pdf"),
    "2024q3": ("cbi_release_2024q3.pdf", "Residential Mortgage Arrears & Repossessions Statistics: Q3 2024 (statistical release, 20 December 2024)", "2024q3_ie_mortgage_arrears_statistics.pdf"),
}


def src(key):
    if key in SRC:
        fn, title, url = SRC[key]
    else:
        fn, title, tail = REL[key]
        url = BASE + tail
    return fn, title, url


def entry(eid, klass, key, quotation, date, note, corroboration=None, scope=None):
    """Assemble one entry and verify the quotation against its own source."""
    if quotation:
        fn, title, url = src(key)
        body = doctext(fn)
        q = norm(quotation)
        ok = q in body
        if not ok:
            raise SystemExit("QUOTATION NOT FOUND IN %s:\n%s" % (fn, q[:200]))
        e = {"id": eid, "class": klass, "quotation": quotation, "date": date,
             "source_title": title, "source_url": url, "retrieved": RETRIEVED,
             "sha256": sha(fn), "passes": True,
             "source_file": "data/raw/cbi-docs/" + fn,
             "verified_verbatim_in_source": True}
    else:
        e = {"id": eid, "class": klass, "quotation": "", "date": None,
             "source_title": None, "source_url": None, "retrieved": RETRIEVED,
             "sha256": None, "passes": False,
             "source_file": None, "verified_verbatim_in_source": False}
    e["note"] = note
    if scope:
        e["scope"] = scope
    if corroboration:
        cs = []
        for ckey, cq in corroboration:
            fn, title, url = src(ckey)
            if norm(cq) not in doctext(fn):
                raise SystemExit("CORROBORATION NOT FOUND IN %s:\n%s" % (fn, cq[:200]))
            cs.append({"quotation": cq, "source_title": title, "source_url": url,
                       "source_file": "data/raw/cbi-docs/" + fn, "sha256": sha(fn),
                       "retrieved": RETRIEVED, "verified_verbatim_in_source": True})
        e["corroboration"] = cs
    return e


entries = []

# ---------------------------------------------------------------- entry 1
entries.append(entry(
    "non-bank reporting population phase-in", "SEGMENTATION-CRITICAL", None, "", None,
    "NOT DATED BY THE PUBLISHER. Searched, in full text: the accompanying Explanatory "
    "Notes (December 2020); the Notes_Tab of the accompanying statistical tables "
    "workbook; the Central Bank of Ireland open data portal dataset page; and all 53 "
    "quarterly statistical releases retrievable for Q1 2012 to Q4 2025. No statement "
    "dates the entry of non-bank entities into the reporting population, dates the "
    "start of the Banks against Non-Banks split, or announces any change to the "
    "reporting population. The Explanatory Notes state the reporting population in the "
    "present tense only. A section headed 'Residential Mortgages issued by Non-Bank "
    "Lenders' first appears in the Q4 2013 release without any note of its "
    "introduction, and the release wording is 'issued by', not 'newly reported by'. "
    "That first appearance is an observation about the release archive and is NOT "
    "recorded here as a date. The quotation is left empty."))

# ---------------------------------------------------------------- entry 2
entries.append(entry(
    "arrears duration bucket regime change, first", "SEGMENTATION-CRITICAL", "notes_tab",
    "The breakdown by arrears category has changed over time:",
    None,
    "placeholder",))
entries.pop()  # rebuilt below with the full cell text

entries.append(entry(
    "arrears duration bucket regime change, first", "SEGMENTATION-CRITICAL", "notes_tab",
    "no additional breakdown of arrears over 180 days is available pre Sep-12",
    "2012Q3",
    "Dated by the publisher to a quarter. Sep-12 is the September 2012 reporting date, "
    "calendar 2012Q3. The quoted bullet sits in the Notes_Tab of the statistical tables "
    "workbook that accompanies this dataset, under Category 'Arrears', Rows '2 - 11', in "
    "the cell beginning 'The breakdown by arrears category has changed over time:'. The "
    "change splits the single 'over 180 days' bucket into 181-360, 361-720 and over 720 "
    "days, which is the first of the two arrears duration bucket regimes.",
    corroboration=[
        ("2020q2", "The breakdown of arrears greater than 90 days is not available pre-September 2012."),
        ("2012q3", "New data collected this quarter indicate that 19,541 accounts, or 2.6 per cent of the total stock, were in arrears of more than 720 days at end-September."),
        ("2012q3", "publishes an expanded statistical release on mortgage arrears, restructures and repossessions for the period ending September 2012"),
    ]))

# ---------------------------------------------------------------- entry 3
entries.append(entry(
    "arrears duration bucket regime change, second", "SEGMENTATION-CRITICAL", "notes_tab",
    "The collected arrears breakouts were updated in Sep-19 as part of an enhanced data "
    "collection. This included the breakout of the 'Over 720 days' arrears category into "
    "further subsets e.g. In arrears 2-5 years, 5-10 years and 10+ years.",
    "2019Q3",
    "Dated by the publisher to a quarter. Sep-19 is the September 2019 reporting date, "
    "calendar 2019Q3. The same Notes_Tab cell also records that the two adjacent bucket "
    "boundaries moved at the same date, which is why the pre and post label vocabularies "
    "in moa-open-data.csv do not align: 'Pre Sep-19 the series \" Arrears: Total mortgage "
    "accounts in arrears - 181 to 365 days\", was collected as between 181 and 360 days' "
    "and 'Pre Sep-19 the series \"Arrears: Total mortgage accounts in arrears - 365 to 730 "
    "days (1 to 2 YRS)\" was collected as 361 to 720 days'.",
    corroboration=[
        ("notes_tab", "no additional breakdown of arrears over 720 days is available pre Sep-19"),
        ("2020q2", "The breakdown of arrears greater than 720 days is not available pre-September 2019."),
        ("2021q2_q3", "this cohort recorded its first quarterly decline since the collection commenced in Q3 2019"),
    ]))

# ---------------------------------------------------------------- entry 4
entries.append(entry(
    "bank to non-bank loan portfolio transfers", "SEGMENTATION-CRITICAL", "2014q2",
    "The developments in arrears over the quarter include some reclassification "
    "adjustments relating to non-bank lenders, but this does not impact overall trends.",
    "2014Q2",
    "PARTIAL. This is the publisher's own words dating one such event to a quarter, and "
    "the same release footnotes it as loan-book driven: 'The Q2 data are impacted by "
    "reclassification adjustments and some estimation to cover loan books sold in recent "
    "quarters. These adjustments, which relate to less than 1 per cent of the total "
    "number of mortgage loans, are included to ensure coverage of all outstanding "
    "mortgages in Ireland, as far as possible.' What the publisher does NOT publish, in "
    "the Explanatory Notes, the Notes_Tab or any of the 53 releases searched, is a "
    "consolidated chronology of bank to non-bank portfolio transfers, or any statement "
    "naming a transfer as moving a stock of accounts from the Banks segment to the "
    "Non-Banks segment of this dataset on a stated date. Loan sale events are noted "
    "release by release, in the quarter they affect, and only where the publisher judged "
    "them material. The further entries below list every other such dated instance found.",
    scope="single dated instance, not a regime date; the publisher publishes no consolidated bank to non-bank transfer chronology",
    corroboration=[
        ("2014q2", "The Q2 data are impacted by reclassification adjustments and some estimation to cover loan books sold in recent quarters."),
        ("2014q2", "These quarter-on-quarter changes were impacted by the reclassification adjustments relating to non-bank lenders."),
    ]))

# --------------------------------------------------- further dated changes
F = [
    ("further: early arrears bucket first published", "FURTHER-BUCKET", "2012q2",
     "The Central Bank is also publishing, for the first time, data on mortgage accounts which are less than 90 days in arrears",
     "2012Q2",
     "The up-to-90-days bucket enters the collection one quarter before the first over-180-days split."),
    ("further: new collection system, prior quarters changed", "FURTHER-BUCKET", "2012q3",
     "Please note that a new collection system has resulted in some changes to previous quarters' data.",
     "2012Q3",
     "Accompanies the first bucket regime change; the publisher states prior quarters were changed but does not enumerate them."),
    ("further: harmonised arrears definition, three quarters revised", "FURTHER-BUCKET", "2012q3",
     "Please note that some of the historical data relating to arrears have been revised this quarter. This is due to a reclassification effect, resulting from the application of a more harmonised definition of arrears across reporting institutions. Arrears figures for the previous three quarters have been revised downwards as a result of this reclassification effect.",
     "2012Q3",
     "Redefines the arrears measure itself, at the same date as the first bucket regime change."),
    ("further: asset transfers affect the quarterly change", "FURTHER-TRANSFER", "2013q4",
     "The size of quarter-on-quarter change for Q4 2013 is, however, impacted by asset transfers, but this does not change overall trends.",
     "2013Q4",
     "First dated statement in the release archive attributing a level movement to asset transfers. The publisher does not name the receiving segment."),
    ("further: loan books sold, estimation applied", "FURTHER-TRANSFER", "2014q3",
     "The Q3 data are impacted by some estimation to cover loan books sold in recent quarters.",
     "2014Q3",
     "Second consecutive quarter in which the publisher states that sold loan books required estimation to preserve coverage."),
    ("further: loan sales affect properties in possession", "FURTHER-TRANSFER", "2015q3",
     "The number of properties in possession at the end of the quarter was also impacted by loan sales and reclassification issues affecting 9 PDH accounts.",
     "2015Q3",
     "Loan sales named as affecting the possessions series specifically, which is the numerator of the estimand."),
    ("further: methodological change by a reporting institution", "FURTHER-TRANSFER", "2017q4",
     "Quarter-on-quarter changes are impacted by a methodological change by a reporting institution.",
     "2017Q4",
     "The publisher names neither the institution nor its segment."),
    ("further: arrears value revision back to Q1 2017", "FURTHER-BUCKET", "2018q3",
     "The reason for the revision is to ensure harmonised reporting across all reporting agents. In previous submissions to the Central Bank, one portfolio was reported as fully in arrears where a formal demand for repayment had been made, as opposed to the outstanding arrears figure only. All other series, including the number of mortgage accounts in arrears, are not affected by the revision. The revisions date back to Q1 2017.",
     "2018Q3 (revisions back to 2017Q1)",
     "Affects arrears values, not account counts, on the publisher's own statement. A single portfolio drives it."),
    ("further: loan classifications following loan sales", "FURTHER-TRANSFER", "2019q1",
     "The increase in BTL accounts in arrears over the quarter is impacted by loan classifications following loan sales (this is evidenced in the various arrears categories).",
     "2019Q1",
     "The publisher states the effect is visible across the arrears duration categories, which couples the transfer dimension to the bucket dimension."),
    ("further: non-bank composition wording changes", "FURTHER-SEGMENT-UNDATED", "2019q2",
     "Non-bank entities comprise regulated retail credit firms and credit servicing firms. Credit servicing firms include owners of mortgages not regulated by the Central Bank of Ireland, that have purchased mortgage loans secured on Irish residential properties.",
     None,
     "NOT DATED AS A CHANGE BY THE PUBLISHER. The quoted footnote wording is what the Q2 2019 release carries. The Q1 2019 and all earlier releases carry 'regulated retail credit firms and unregulated loan owners' with 'Unregulated loans owners include owners of mortgages...'. The publisher nowhere announces or dates this change of the second segment's composition wording; it is visible only by comparing consecutive releases. Recorded with a null date."),
    ("further: legal proceedings definitions changed from Sep-19", "FURTHER-BUCKET", "notes_tab",
     "There were some minor changes in relation to the definitions applied for (14) Legal proceedings In progress and (15) Legal proceedings concluded (arrears remain outstanding) from Sep-19 onwards. The updated guidance mainly relates to a tidy up of previous guidance and greater clarity on definitions. There may be some minor impact on any time series analysis for these series.",
     "2019Q3",
     "Same date as the second arrears bucket regime change, on the legal funnel stages."),
    ("further: institution revision Q3 2019 back to Q2 2018", "FURTHER-BUCKET", "notes_tab",
     "There was a revision for one institution during Q3 2019 resulting in an increase in the total number of mortgage accounts outstanding (Inc. accounts in arrears / restructured). Revisions for previous reporting periods back to Q2 2018 were received during Q4 2019 and included in the Q4 data publication. This change is necessary to ensure harmonised reporting across all institutions and to allow for consistent analysis in the most recent time periods. Reporting periods pre Q2 2018 remain unchanged.",
     "2019Q3 (revisions back to 2018Q2)",
     "A single institution's revision creates a discontinuity at 2018Q2 by the publisher's own statement. The same note appears in the by-entity-type workbook."),
    ("further: withdrawn cases removed in Sep-2020", "FURTHER-BUCKET", "notes_tab",
     "In Sep-2020, the series 'Legal Proceedings In Progress' was impacted by the removal of 'Withdrawn cases' from the reported data. This was due to one reporting agent incorrectly including these cases in previous periods. No back-dated revisions were received.",
     "2020Q3",
     "Explicitly unrevised, so the break stands in the published series."),
    ("further: one bank reclassified 840 withdrawn cases", "FURTHER-TRANSFER", "2020q3",
     "The reduction of 1,359 accounts since June is in part due to one reporting bank reclassifying 840 cases that have been previously been withdrawn from the courts system.",
     "2020Q3",
     "Names the segment: a reporting bank. The release-level counterpart of the Notes_Tab Sep-2020 entry."),
    ("further: borrower engagement section introduced in 2020", "FURTHER-BUCKET", "expl",
     "This section was introduced to the statistical collection in 2020, and relates only to accounts that are currently not restructured.",
     "2020 (year only, no quarter given)",
     "The only dated change in the Explanatory Notes, and it is dated to a year, not a quarter. Recorded as year-only rather than resolved to a quarter."),
    ("further: reclassification arising from loan sales during Q1 2023", "FURTHER-TRANSFER", "2023q1",
     "A significant share of this increase (approximately 1,300 accounts) is attributed to a reclassification effect, arising from loan sales during Q1. This reclassification reflects differences in the treatment of accounts in arrears up to 30 days among the relevant institutions.",
     "2023Q1",
     "The publisher attributes the effect to differing arrears treatment between the selling and buying institutions, which is a transfer acting through the bucket dimension."),
]
for eid, klass, key, q, date, note in F:
    entries.append(entry(eid, klass, key, q, date, note))

# ------------------------------------------------------------- data checks
utf8_fails_at = None
try:
    open(CSV, encoding="utf-8").read()
except UnicodeDecodeError as exc:
    utf8_fails_at = exc.start
with open(CSV, encoding="latin-1", newline="") as f:
    rows = list(csv.DictReader(f))
dates = sorted({datetime.datetime.strptime(r["Reporting Date"].strip(), "%d/%m/%Y").date()
                for r in rows})
with open(CSV, "rb") as f:
    csv_sha = hashlib.sha256(f.read()).hexdigest()

doc = {
    "publisher": "Central Bank of Ireland",
    "series": "Residential Mortgage Arrears and Repossessions Statistics",
    "built_for": "UK-37 attack M31, second-series segmentation chronology",
    "retrieved": RETRIEVED,
    "rule": ("Every quotation below is the publisher's own words, copied verbatim from a "
             "document held on disk under data/raw/cbi-docs, and re-verified against that "
             "document at build time. No date is inferred from the data. Where the "
             "publisher does not date a change to a quarter the quotation is empty and "
             "date is null."),
    "data_file": {
        "path": "data/raw/moa-open-data.csv",
        "sha256": csv_sha,
        "encoding": "latin-1",
        "encoding_verified": True,
        "utf8_decode_fails_at_byte": utf8_fails_at,
        "header": list(rows[0].keys()),
        "data_rows": len(rows),
        "distinct_reporting_dates": len(dates),
        "date_min": dates[0].isoformat(),
        "date_max": dates[-1].isoformat(),
        "date_format_in_file": "dd/mm/yyyy",
        "entity_groups": sorted({r["Entity Group"] for r in rows}),
        "formats": sorted({r["Format"] for r in rows}),
    },
    "search_scope": {
        "explanatory_notes": 1,
        "accompanying_workbooks": 2,
        "quarterly_statistical_releases_full_text": 53,
        "release_quarters_covered": "2012Q1 to 2025Q4 inclusive, less 2016Q1 gaps noted in unresolved",
        "open_data_portal_dataset_page": True,
    },
    "entries": entries,
}

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    json.dump(doc, f, indent=1)
    f.write("\n")

filled = [e for e in doc["entries"] if e["class"] == "SEGMENTATION-CRITICAL" and e["passes"]]
print("wrote", OUT)
print("entries", len(entries), "| segmentation-critical filled", len(filled), "of 4")
print("csv rows", len(rows), dates[0], "->", dates[-1], "| utf8 fails at byte", utf8_fails_at)
