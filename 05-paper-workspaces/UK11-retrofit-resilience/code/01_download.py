"""
UK-11 "Do Retrofits Pay Their Way?" — step 1: download real data.

Downloads:
  a. DESNZ Household Energy Efficiency Statistics, detailed report editions
     2021-2025 (tables published March 2022-March 2026). Each edition's
     detailed tables include cumulative ECO measures by local authority;
     successive editions are differenced in 02_clean.py to recover annual
     ECO delivery flows by LA, spanning the ECO3 (Dec 2018-Mar 2022) and
     ECO4 (Apr 2022-Mar 2026) scheme phases.
  b. DESNZ sub-regional fuel poverty statistics, editions 2019-2026
     (data years 2017-2024). LIHC metric for data years 2017-2018;
     LILEE metric for data years 2019-2024 (metric change handled
     explicitly in 02_clean.py — series are never spliced).
  c. MoJ Mortgage and Landlord Possession statistics: full CSV bundle
     (county-court level and local-authority level, quarterly, 1999-2026 Q1).
  d. English Indices of Deprivation 2019, File 10 (local authority
     district summaries).
  e. ONS Census 2021 TS041 number of households, by 2023 local authority
     (Nomis API, dataset NM_2059_1, geography TYPE424).
  f. Green Homes Grant voucher statistics, final cumulative release
     (October 2022), which includes measures by local authority.

Writes data/raw/MANIFEST.md with URL, download date, size, sha256.
"""
import hashlib
import os
import sys
from datetime import date, datetime, timezone

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.abspath(os.path.join(HERE, "..", "data", "raw"))
os.makedirs(RAW, exist_ok=True)

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
      "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0 Safari/537.36")

FILES = [
    # ---- a. DESNZ Household Energy Efficiency detailed tables (annual editions) ----
    ("hee_detailed_tables_2025ed_mar2026.xlsx",
     "https://assets.publishing.service.gov.uk/media/69ba6d03a564b64fbe35abba/Detailed_HEE_tables_March_2026.xlsx",
     "https://www.gov.uk/government/statistics/household-energy-efficiency-statistics-detailed-report-2025",
     "HEE detailed report 2025 tables: ECO/GBIS measures incl. cumulative by local authority to end-Dec 2025."),
    ("hee_detailed_tables_2024ed_mar2025.xlsx",
     "https://assets.publishing.service.gov.uk/media/67e2d16474e40de685195b77/Detailed_HEE_tables_-_March_2025.xlsx",
     "https://www.gov.uk/government/statistics/household-energy-efficiency-statistics-detailed-report-2024",
     "HEE detailed report 2024 tables: cumulative ECO measures by LA to end-Dec 2024."),
    ("hee_detailed_tables_2023ed_mar2024.xlsx",
     "https://assets.publishing.service.gov.uk/media/66043da4f9ab410011eea40c/Detailed_HEE_tables_-_March_2024.xlsx",
     "https://www.gov.uk/government/statistics/household-energy-efficiency-statistics-detailed-report-2023",
     "HEE detailed report 2023 tables: cumulative ECO measures by LA to end-Dec 2023."),
    ("hee_detailed_tables_2022ed_mar2023.xlsx",
     "https://assets.publishing.service.gov.uk/media/64230bc33d885d000fdadd3c/Detailed_HEE_tables_-_Mar_2023.xlsx",
     "https://www.gov.uk/government/statistics/household-energy-efficiency-statistics-detailed-report-2022",
     "HEE detailed report 2022 tables: cumulative ECO measures by LA to end-Dec 2022."),
    ("hee_detailed_tables_2021ed_mar2022.xlsx",
     "https://assets.publishing.service.gov.uk/media/6239cc7ad3bf7f6ab5710756/Detailed_HEE_tables_March_2022.xlsx",
     "https://www.gov.uk/government/statistics/household-energy-efficiency-statistics-detailed-report-2021",
     "HEE detailed report 2021 tables: cumulative ECO measures by LA to end-Dec 2021 (pre-ECO4 baseline)."),
    ("hee_detailed_tables_2020ed_mar2021.xlsx",
     "https://assets.publishing.service.gov.uk/media/6050d412d3bf7f0457c90d99/Detailed_HEE_tables_18_MAR_2021_FINAL.xlsx",
     "https://www.gov.uk/government/statistics/household-energy-efficiency-statistics-detailed-report-2020",
     "HEE detailed report 2020 tables: cumulative ECO measures by LA to end-Dec 2020."),
    ("hee_detailed_tables_2019ed_mar2020.xlsx",
     "https://assets.publishing.service.gov.uk/media/5e7106a3d3bf7f2694bb896e/Detailed_HEE_tables_19_MAR_2020_FINAL_ANNUAL.xlsx",
     "https://www.gov.uk/government/statistics/household-energy-efficiency-statistics-detailed-report-2019",
     "HEE detailed report 2019 tables: cumulative ECO measures by LA to end-Dec 2019."),
    ("hee_detailed_tables_2018ed_apr2019.xlsx",
     "https://assets.publishing.service.gov.uk/media/5cb5e4c0ed915d3f52088068/Detailed_HEE_tables_18_Apr_2019_FINAL.xlsx",
     "https://www.gov.uk/government/statistics/household-energy-efficiency-statistics-detailed-report-2018",
     "HEE detailed report 2018 tables: cumulative ECO measures by LA to end-Dec 2018."),
    # ---- b. Sub-regional fuel poverty (data year in parentheses) ----
    ("fuel_poverty_subregional_2026ed_2024data.xlsx",
     "https://assets.publishing.service.gov.uk/media/6a02febf81a251700a20b42a/fuel-poverty-sub-regional-2026-2024-data-tables.xlsx",
     "https://www.gov.uk/government/statistics/sub-regional-fuel-poverty-data-2026-2024-data",
     "Sub-regional fuel poverty 2026 edition (2024 data, LILEE)."),
    ("fuel_poverty_subregional_2025ed_2023data.xlsx",
     "https://assets.publishing.service.gov.uk/media/680f90d511d566056bcae988/Sub-regional_fuel_poverty_statistics_2023.xlsx",
     "https://www.gov.uk/government/statistics/sub-regional-fuel-poverty-data-2025-2023-data",
     "Sub-regional fuel poverty 2025 edition (2023 data, LILEE)."),
    ("fuel_poverty_subregional_2024ed_2022data.xlsx",
     "https://assets.publishing.service.gov.uk/media/674da97aeb52380f5456af5d/fuel-poverty-sub-regional-statistics-5-december-2024-update.xlsx",
     "https://www.gov.uk/government/statistics/sub-regional-fuel-poverty-data-2024-2022-data",
     "Sub-regional fuel poverty 2024 edition (2022 data, LILEE; 5 Dec 2024 corrected update)."),
    ("fuel_poverty_subregional_2023ed_2021data.xlsx",
     "https://assets.publishing.service.gov.uk/media/64492ac8814c66000c8d070f/sub-regional-fuel-poverty-tables-2023-2021-data.xlsx",
     "https://www.gov.uk/government/statistics/sub-regional-fuel-poverty-data-2023-2021-data",
     "Sub-regional fuel poverty 2023 edition (2021 data, LILEE)."),
    ("fuel_poverty_subregional_2022ed_2020data.xlsx",
     "https://assets.publishing.service.gov.uk/media/62a06811e90e07039ba54ed4/sub-regional-fuel-poverty-2022-tables.xlsx",
     "https://www.gov.uk/government/statistics/sub-regional-fuel-poverty-data-2022",
     "Sub-regional fuel poverty 2022 edition (2020 data, LILEE)."),
    ("fuel_poverty_subregional_2021ed_2019data.xlsx",
     "https://assets.publishing.service.gov.uk/media/608969d0e90e076ab34f6f28/2021-sub-regional-fuel-poverty-tables.xlsx",
     "https://www.gov.uk/government/statistics/sub-regional-fuel-poverty-data-2021",
     "Sub-regional fuel poverty 2021 edition (2019 data, first LILEE edition)."),
    ("fuel_poverty_subregional_2020ed_2018data.xlsx",
     "https://assets.publishing.service.gov.uk/media/5ea9740ae90e0723bca955ae/fuel-poverty-sub-regional-tables-2020-2018-data.xlsx",
     "https://www.gov.uk/government/statistics/sub-regional-fuel-poverty-data-2020",
     "Sub-regional fuel poverty 2020 edition (2018 data, LIHC — pre-metric-change)."),
    ("fuel_poverty_subregional_2019ed_2017data.xlsx",
     "https://assets.publishing.service.gov.uk/media/5d00a988ed915d09a2eb037a/Fuel_poverty_sub-regional_tables_2019.xlsx",
     "https://www.gov.uk/government/statistics/sub-regional-fuel-poverty-data-2019",
     "Sub-regional fuel poverty 2019 edition (2017 data, LIHC — pre-metric-change)."),
    # ---- c. MoJ possession statistics ----
    ("moj_possession_csvs_2026q1.zip",
     "https://assets.publishing.service.gov.uk/media/6a0dbe869171ee9f72826ec5/CSVs.zip",
     "https://www.gov.uk/government/statistics/mortgage-and-landlord-possession-statistics-january-to-march-2026",
     "MoJ Mortgage & Landlord Possession statistics CSV bundle incl. actions by local authority, quarterly to 2026 Q1."),
    # ---- d. IMD 2019 ----
    ("imd2019_file10_la_summaries.xlsx",
     "https://assets.publishing.service.gov.uk/media/5d8b3cfbe5274a08be69aa91/File_10_-_IoD2019_Local_Authority_District_Summaries__lower-tier__.xlsx",
     "https://www.gov.uk/government/statistics/english-indices-of-deprivation-2019",
     "English IMD 2019 File 10: lower-tier local authority district summaries (average score, rank)."),
    # ---- e. ONS Census 2021 households by LA (Nomis) ----
    ("ons_census2021_ts041_households_la.csv",
     "https://www.nomisweb.co.uk/api/v01/dataset/NM_2059_1.data.csv?date=latest&geography=TYPE424&measures=20100",
     "https://www.nomisweb.co.uk/datasets/c2021ts041",
     "ONS Census 2021 TS041 number of households, local authorities district/unitary (April 2023), Nomis API."),
    # ---- f. Green Homes Grant vouchers, final release ----
    ("ghg_vouchers_release_oct2022.xlsx",
     "https://assets.publishing.service.gov.uk/media/6346bd9f8fa8f534695f39ae/GHG_Vouchers_Release_-_October_2022.xlsx",
     "https://www.gov.uk/government/statistics/green-homes-grant-voucher-release-october-2022",
     "Green Homes Grant Voucher Scheme final statistics release (Oct 2022) incl. measures by local authority."),
    # ---- g. Census 2021 TS054 tenure by LA (Rev 4: tenure-channel test) ----
    # ADJUDICATIONS A6.3 / round-2 R1 MAJOR 4: the battery controls IMD x year
    # and baseline-FP x year but NOT tenure composition. ECO targets
    # private-rented stock and s.21 exists only there, so the private-rented
    # share is the obvious residual confounder for the surviving positive
    # possession coefficients. This is the control that tests it.
    ("ons_census2021_ts054_tenure_la.csv",
     "https://www.nomisweb.co.uk/api/v01/dataset/NM_2072_1.data.csv?date=latest&geography=TYPE424&c2021_tenure_9=0,1001,1002,1003,1004,8&measures=20100",
     "https://www.nomisweb.co.uk/datasets/c2021ts054",
     "ONS Census 2021 TS054 tenure of household, local authorities district/unitary (April 2023), Nomis API. Rev 4: private-rented share for the tenure-channel test."),
    # ---- h. ONS Family Spending (Rev 4: levy incidence by income decile) ----
    # Round-2 R1 MAJOR 6: the published decile tables are OGL and permit a
    # first-order incidence calculation without microdata access.
    ("ons_family_spending_wb1_fye2025.xlsx",
     "https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/personalandhouseholdfinances/expenditure/datasets/familyspendingworkbook1detailedexpenditureandtrends/fye2025/workbook1detailedexpenditureandtrends.xlsx",
     "https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/expenditure/datasets/familyspendingworkbook1detailedexpenditureandtrends",
     "ONS Family Spending workbook 1 (FYE 2025), Table 3.1: detailed household expenditure by disposable income decile group. Rev 4: levy incidence."),
    # ---- i. Sub-regional fuel poverty METHODOLOGY, all six panel editions ----
    # Round-2 R1 MAJOR 8: the static-predictor claim underpinning §5.1 was
    # verified only against the 2026 edition, but the panel spans 2021-2026
    # editions (data years 2019-2024). Editions 2021-2025 are superseded on
    # gov.uk (the publication page holds only the current edition), so the
    # earlier PDFs are retrieved from the UK Government Web Archive.
    ("fp_subregional_methodology_2026ed.pdf",
     "https://assets.publishing.service.gov.uk/media/6a0300e04fb0713aa63ea793/fuel-poverty-sub-regional-2026-methodology.pdf",
     "https://www.gov.uk/government/publications/fuel-poverty-sub-regional-methodology-and-documentation",
     "Sub-regional fuel poverty methodology, 2026 edition (2024 data) — current edition on gov.uk."),
    ("fp_subregional_methodology_2025ed.pdf",
     "https://webarchive.nationalarchives.gov.uk/ukgwa/20250701095318mp_/https://assets.publishing.service.gov.uk/media/681097dbb32979621447bf23/sub-regional-fuel-poverty-methodology-handbook-2025.pdf",
     "https://webarchive.nationalarchives.gov.uk/ukgwa/20250701120000mp_/https://www.gov.uk/government/publications/fuel-poverty-sub-regional-methodology-and-documentation",
     "Sub-regional fuel poverty methodology, 2025 edition (2023 data), via UKGWA snapshot 2025-07-01."),
    ("fp_subregional_methodology_2024ed.pdf",
     "https://webarchive.nationalarchives.gov.uk/ukgwa/20240803035505mp_/https://assets.publishing.service.gov.uk/media/662a0c3655e1582b6ca7e517/fuel-poverty-sub-regional-methodology-2024.pdf",
     "https://webarchive.nationalarchives.gov.uk/ukgwa/20240801120000mp_/https://www.gov.uk/government/publications/fuel-poverty-sub-regional-methodology-and-documentation",
     "Sub-regional fuel poverty methodology, 2024 edition (2022 data), via UKGWA snapshot 2024-08-03."),
    ("fp_subregional_methodology_2023ed.pdf",
     "https://webarchive.nationalarchives.gov.uk/ukgwa/20230802144445mp_/https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/1153192/fuel-poverty-sub-regional-2023-methodology.pdf",
     "https://webarchive.nationalarchives.gov.uk/ukgwa/20230801120000mp_/https://www.gov.uk/government/publications/fuel-poverty-sub-regional-methodology-and-documentation",
     "Sub-regional fuel poverty methodology, 2023 edition (2021 data), via UKGWA snapshot 2023-08-02."),
    ("fp_subregional_methodology_2022ed.pdf",
     "https://webarchive.nationalarchives.gov.uk/ukgwa/20220701233218mp_/https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/1071474/fuel-poverty-sub-regional-2022-methodology.pdf",
     "https://webarchive.nationalarchives.gov.uk/ukgwa/20220701120000mp_/https://www.gov.uk/government/publications/fuel-poverty-sub-regional-methodology-and-documentation",
     "Sub-regional fuel poverty methodology, 2022 edition (2020 data), via UKGWA snapshot 2022-07-01."),
    ("fp_subregional_methodology_2021ed.pdf",
     "https://webarchive.nationalarchives.gov.uk/ukgwa/20210701155405mp_/https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/981817/sub-regional-fuel-poverty-subregional-2021-methodology.pdf",
     "https://webarchive.nationalarchives.gov.uk/ukgwa/20210701120000mp_/https://www.gov.uk/government/publications/fuel-poverty-sub-regional-methodology-and-documentation",
     "Sub-regional fuel poverty methodology, 2021 edition (2019 data, first LILEE edition), via UKGWA snapshot 2021-07-01."),
]


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    rows = []
    failures = []
    for name, url, page, notes in FILES:
        dest = os.path.join(RAW, name)
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=300)
            r.raise_for_status()
            ct = r.headers.get("Content-Type", "")
            if "text/html" in ct and not name.endswith(".html"):
                raise RuntimeError(f"got HTML instead of data (Content-Type={ct})")
            with open(dest, "wb") as f:
                f.write(r.content)
            size = os.path.getsize(dest)
            rows.append((name, url, page, size, sha256(dest), notes))
            print(f"OK   {name}  {size:,} bytes")
        except Exception as e:  # noqa: BLE001
            failures.append((name, url, str(e)))
            print(f"FAIL {name}: {e}", file=sys.stderr)

    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    with open(os.path.join(RAW, "MANIFEST.md"), "w") as f:
        f.write("# Data manifest — UK-11 retrofit resilience\n\n")
        f.write(f"Downloaded by `code/01_download.py` on {stamp} (local date {date.today()}).\n\n")
        f.write("| file | bytes | sha256 (first 16) | source URL | landing page |\n")
        f.write("|---|---|---|---|---|\n")
        for name, url, page, size, digest, notes in rows:
            f.write(f"| {name} | {size:,} | `{digest[:16]}` | {url} | {page} |\n")
        f.write("\n## Notes\n\n")
        for name, url, page, size, digest, notes in rows:
            f.write(f"- **{name}**: {notes}\n")
        f.write("\n## Licence and attribution\n\n")
        f.write("- DESNZ Household Energy Efficiency statistics, DESNZ "
                "sub-regional fuel poverty statistics, MoJ Mortgage and "
                "Landlord Possession statistics, MHCLG English Indices of "
                "Deprivation 2019, and DESNZ Green Homes Grant voucher "
                "statistics: contains public sector information licensed "
                "under the Open Government Licence v3.0.\n")
        f.write("- Census 2021 TS041 (via Nomis): Source: Office for "
                "National Statistics licensed under the Open Government "
                "Licence v.3.0. Contains OS data (c) Crown copyright and "
                "database right 2026.\n")
        if failures:
            f.write("\n## Failures\n\n")
            for name, url, err in failures:
                f.write(f"- {name}: {url} — {err}\n")
    print(f"\nManifest written to {os.path.join(RAW, 'MANIFEST.md')}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
