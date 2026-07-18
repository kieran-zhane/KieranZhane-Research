"""
UK-8 "The First Backtest, UK Edition" — step 1: download real data.

Downloads:
  a. Insolvency Service company insolvency statistics (May 2026 release):
     - record-level data ZIP (England & Wales + Scotland, 2016- , with SIC)
     - data tables XLSX (incl. Table 1c industry series)
     - long-run series CSV + metadata
  b. Bank of England, Results of the 2021 Climate Biennial Exploratory
     Scenario (CBES), May 2022 — results PDF (sectoral projections are
     PDF/webpage-only; no machine-readable annex is published).
  c. ONS UK Environmental Accounts: energy intensity by industry
     (SIC 2007 groups, 1990-2024).
  d. DESNZ Quarterly Energy Prices tables 3.4.1/3.4.2: prices of fuels
     purchased by non-domestic consumers (gas & electricity, quarterly).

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
    # (local name, url, source page, notes)
    ("insolvency_record_level_may2026.zip",
     "https://assets.publishing.service.gov.uk/media/6a315c2245124bc4cb61e1d9/Record-level_data_for_England_Wales_and_Scotland_-_Company_Insolvency_Statistics_May_2026.zip",
     "https://www.gov.uk/government/statistics/company-insolvencies-may-2026",
     "Insolvency Service record-level company insolvency data, England & Wales and Scotland, 2016 onwards, incl. SIC industry."),
    ("insolvency_data_tables_may2026.xlsx",
     "https://assets.publishing.service.gov.uk/media/6a33c90c0bea238415c9a20e/Data_Tables_in_Excel__xlsx__Format_-_Company_Insolvency_Statistics_May_2026.xlsx",
     "https://www.gov.uk/government/statistics/company-insolvencies-may-2026",
     "Published data tables incl. Table 1c: E&W company insolvencies by industry (SIC 2007 section), monthly."),
    ("insolvency_longrun_series_may2026.csv",
     "https://assets.publishing.service.gov.uk/media/6a31576a3d2655c2bf5fa427/Long-Run_Series_in_CSV_Format_-_Company_Insolvency_Statistics_May_2026.csv",
     "https://www.gov.uk/government/statistics/company-insolvencies-may-2026",
     "Long-run monthly/quarterly aggregate insolvency series."),
    ("insolvency_longrun_metadata_may2026.csv",
     "https://assets.publishing.service.gov.uk/media/6a31598f3d2655c2bf5fa42b/Metadata_for_Long-Run_Series_in_CSV_Format_-_Company_Insolvency_Statistics_May_2026.csv",
     "https://www.gov.uk/government/statistics/company-insolvencies-may-2026",
     "Metadata for long-run CSV."),
    ("boe_cbes_2021_results_may2022.pdf",
     "https://www.bankofengland.co.uk/-/media/boe/files/stress-testing/2022/results-of-the-2021-climate-biennial-exploratory-scenario.pdf",
     "https://www.bankofengland.co.uk/stress-testing/2022/results-of-the-2021-climate-biennial-exploratory-scenario",
     "BoE CBES results publication (24 May 2022). Sectoral loss/impairment projections are published only as charts in this PDF; no data annex exists. "
     "Key extraction: Chart 4.4, page 43 (percentage-point changes in cumulative 30-year bank impairment rates for 7 climate-vulnerable sectors, "
     "Early/Late/No Additional Action), digitised by colour-segmentation of the rendered page in code/02_clean.py (gridline-calibrated; Rev 2 "
     "calibration fix removes a spurious top-edge line; agrees with an independent audit re-digitisation to <=0.2pp, stated precision ±0.5pp). "
     "NOTE LICENCE: this PDF is (c) Bank of England, NOT OGL — do not commit/redistribute the file; manifest entry only. "
     "Scenario basis: p. 21 states CBES scenarios take the NGFS Net Zero 2050, Delayed Transition (= Late Action) and Current Policies scenarios as their starting point. "
     "Supporting aggregates: pp. 13, 41-42."),
    ("ons_energy_intensity_by_industry.xlsx",
     "https://www.ons.gov.uk/file?uri=/economy/environmentalaccounts/datasets/ukenvironmentalaccountsenergyreallocatedenergyconsumptionandenergyintensityunitedkingdom/current/12energyintensitybyindustry.xlsx",
     "https://www.ons.gov.uk/economy/environmentalaccounts/datasets/ukenvironmentalaccountsenergyreallocatedenergyconsumptionandenergyintensityunitedkingdom",
     "ONS Environmental Accounts: energy use reallocated to final consumer and energy intensity by industry (SIC 2007 groups), 1990-2024."),
    ("desnz_qep_341_nondomestic_fuel_prices.xlsx",
     "https://assets.publishing.service.gov.uk/media/6a4247b8db380b085e94aaeb/table_341__2_.xlsx",
     "https://www.gov.uk/government/statistical-data-sets/gas-and-electricity-prices-in-the-non-domestic-sector",
     "DESNZ QEP tables 3.4.1/3.4.2: quarterly gas & electricity prices paid by non-domestic (industrial) consumers, incl./excl. CCL."),
]


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# Rev 4 (post-red-team): active-company denominator for insolvency RATES.
# ONS UK Business Counts via the Nomis API (dataset NM_142_1): count of
# enterprises with LEGAL_STATUS = 1 "Company (including building society)",
# geography = England and Wales (2092957703), by SIC 2007 division, 2016-2024.
# This is the denominator referee 3 (MAJOR 4) requires: excess insolvency
# counts otherwise conflate growth in the company population with distress.
# ---------------------------------------------------------------------------
NOMIS_DEF = "https://www.nomisweb.co.uk/api/v01/dataset/NM_142_1/industry.def.sdmx.json"
NOMIS_GEO = "2092957703"          # England and Wales
NOMIS_DATA = (
    "https://www.nomisweb.co.uk/api/v01/dataset/NM_142_1.data.csv"
    "?geography={geo}&industry={ind}&employment_sizeband=0&legal_status=1"
    "&measures=20100&time=2016,2024"
    "&select=date_name,industry_name,obs_value"
)


def download_nomis_denominator(rows: list, failures: list) -> None:
    """Fetch division-level active-company counts (E&W) from Nomis."""
    import re as _re
    name = "nomis_active_companies_by_division_ew.csv"
    dest = os.path.join(RAW, name)
    try:
        r = requests.get(NOMIS_DEF, headers={"User-Agent": UA}, timeout=120)
        r.raise_for_status()
        codes = r.json()["structure"]["codelists"]["codelist"][0]["code"]
        divs = [str(c["value"]) for c in codes
                if _re.match(r"^\d{2}\s*:", str(c["description"]["value"]))]
        if len(divs) < 80:
            raise RuntimeError(f"only {len(divs)} division codes found")
        url = NOMIS_DATA.format(geo=NOMIS_GEO, ind=",".join(divs))
        r = requests.get(url, headers={"User-Agent": UA}, timeout=180)
        r.raise_for_status()
        if not r.text.lstrip().startswith('"DATE_NAME"'):
            raise RuntimeError("unexpected Nomis payload header")
        with open(dest, "wb") as f:
            f.write(r.content)
        size = os.path.getsize(dest)
        rows.append((name, url, "https://www.nomisweb.co.uk/datasets/idbrent",
                     size, sha256(dest),
                     "ONS UK Business Counts (NM_142_1) via Nomis API: active enterprises with legal status "
                     "'Company (including building society)', England and Wales, by SIC 2007 division, 2016-2024. "
                     "Denominator for insolvency rates per active company (Rev 4). Crown copyright, Open Government Licence v3. "
                     f"{len(divs)} divisions requested."))
        print(f"OK   {name}  {size:,} bytes  ({len(divs)} divisions)")
    except Exception as e:  # noqa: BLE001
        failures.append((name, NOMIS_DATA.format(geo=NOMIS_GEO, ind="<88 division codes>"), str(e)))
        print(f"FAIL {name}: {e}", file=sys.stderr)


def main() -> int:
    rows = []
    failures = []
    for name, url, page, notes in FILES:
        dest = os.path.join(RAW, name)
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=180)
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

    download_nomis_denominator(rows, failures)

    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    with open(os.path.join(RAW, "MANIFEST.md"), "w") as f:
        f.write("# Data manifest — UK-8 scenario backtest\n\n")
        f.write(f"Downloaded by `code/01_download.py` on {stamp} (local date {date.today()}).\n\n")
        f.write("| file | bytes | sha256 (first 16) | source URL | landing page |\n")
        f.write("|---|---|---|---|---|\n")
        for name, url, page, size, digest, notes in rows:
            f.write(f"| {name} | {size:,} | `{digest[:16]}` | {url} | {page} |\n")
        f.write("\n## Notes\n\n")
        for name, url, page, size, digest, notes in rows:
            f.write(f"- **{name}**: {notes}\n")
        if failures:
            f.write("\n## Failures\n\n")
            for name, url, err in failures:
                f.write(f"- {name}: {url} — {err}\n")
    print(f"\nManifest written to {os.path.join(RAW, 'MANIFEST.md')}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
