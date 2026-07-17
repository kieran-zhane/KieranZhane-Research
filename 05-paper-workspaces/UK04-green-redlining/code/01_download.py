#!/usr/bin/env python3
"""
UK-4 "Priced Out by the Meter" -- Stage 1: download real data.

Downloads (all open data unless noted in BLOCKERS.md):
  1. MHCLG Live Table D1: domestic EPCs lodged by energy-efficiency band,
     by local authority and quarter (ODS).  gov.uk, Open Government Licence v3.
  2. HM Land Registry Price Paid Data, yearly CSVs 2015-2026 (partial 2026).
     OGL v3 (address data subject to HMLR conditions; used here only in
     aggregate: LA x month counts and median prices).
  3. English Indices of Deprivation 2019: File 7 (LSOA CSV) and File 10
     (LA district summaries, xlsx).  OGL v3.
  4. MoJ Mortgage & Landlord Possession statistics Q1 2026 CSV bundle
     (county-court / LA level time series).  OGL v3.
  5. Census 2021 TS054 tenure by LA (private-rented share -- the PRS margin
     on which the 2026 mandate binds).

  UK Finance postcode-sector lending was DROPPED at Rev 3 (user decision):
  reuse terms could not be confirmed in writing, the series is discontinued
  at 2021Q4, and it covers only ~73% of lender balances.  See BLOCKERS.md.

Every file is logged to data/raw/MANIFEST.md with URL, download timestamp,
size and sha256.
"""
import hashlib
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)
MANIFEST = RAW / "MANIFEST.md"

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) research-download/UK04"}

DOWNLOADS = [
    # (filename, url, note)
    ("D1_domestic_EPCs_by_band_LA.ods",
     "https://assets.publishing.service.gov.uk/media/6a0c3221c75cc34a8ff8f4c5/D1-_Domestic_Properties.ods",
     "MHCLG Live Table D1, domestic EPCs lodged by energy-efficiency rating; OGL v3"),
    ("EB1_existing_domestic_EPCs_by_band_LA.ods",
     "https://assets.publishing.service.gov.uk/media/6a0c3316279ebb7d24f8f474/EB1-_Existing_Domestic_Properties.ods",
     "MHCLG Live Table EB1, existing dwellings only; OGL v3"),
    ("IoD2019_File7_all_scores_ranks_deciles_LSOA.csv",
     "https://assets.publishing.service.gov.uk/media/5dc407b440f0b6379a7acc8d/File_7_-_All_IoD2019_Scores__Ranks__Deciles_and_Population_Denominators_3.csv",
     "English Indices of Deprivation 2019, File 7 (LSOA level); OGL v3"),
    ("IoD2019_File10_LA_district_summaries.xlsx",
     "https://assets.publishing.service.gov.uk/media/5d8b3cfbe5274a08be69aa91/File_10_-_IoD2019_Local_Authority_District_Summaries__lower-tier__.xlsx",
     "English IoD 2019, File 10 LA summaries (lower tier); OGL v3"),
    ("MoJ_possessions_CSVs_Q1_2026.zip",
     "https://assets.publishing.service.gov.uk/media/6a0dbe869171ee9f72826ec5/CSVs.zip",
     "MoJ Mortgage & Landlord Possession stats, Q1 2026 release CSV bundle; OGL v3"),
    ("ONSPD_FEB_2026.zip",
     "https://www.arcgis.com/sharing/rest/content/items/3080229224424c9cb53c0b48f5a64d27/data",
     "ONS Postcode Directory Feb 2026 (postcode -> LAD lookup); OGL v3, "
     "contains OS data (c) Crown copyright and Royal Mail data (c) Royal Mail"),
    ("TS054_2021_tenure_LA.csv",
     "https://download.ons.gov.uk/downloads/datasets/TS054/editions/2021/versions/4.csv",
     "Census 2021 TS054 tenure by lower-tier LA (England & Wales), ONS "
     "version 4 (released 2023-03-28); OGL v3. NOTE: the shared copy at "
     "02-datasets/data/raw/census/ is unreadable (encrypted-at-rest S3 "
     "artefact); re-downloaded from the public ONS href here."),
]

# HM Land Registry Price Paid Data, yearly files (prod2 S3 endpoint; the
# prod endpoint 301-redirects here).  ~150-175 MB per full year.
PPD_URL = "http://prod2.publicdata.landregistry.gov.uk.s3-website-eu-west-1.amazonaws.com/pp-{y}.csv"
PPD_YEARS = list(range(2015, 2027))


def sha256(path: Path, chunk=1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def fetch(name: str, url: str, note: str, entries: list) -> None:
    dest = RAW / name
    if dest.exists() and dest.stat().st_size > 0:
        print(f"[skip] {name} already present ({dest.stat().st_size:,} bytes)")
    else:
        print(f"[get ] {name} <- {url}")
        t0 = time.time()
        with requests.get(url, headers=UA, stream=True, timeout=600) as r:
            r.raise_for_status()
            tmp = dest.with_suffix(dest.suffix + ".part")
            with open(tmp, "wb") as f:
                for chunk in r.iter_content(1 << 20):
                    f.write(chunk)
            tmp.rename(dest)
        print(f"       {dest.stat().st_size:,} bytes in {time.time()-t0:.1f}s")
    entries.append((name, url, dest.stat().st_size, sha256(dest), note))


def main():
    entries = []
    failures = []
    for name, url, note in DOWNLOADS:
        try:
            fetch(name, url, note, entries)
        except Exception as e:
            print(f"[FAIL] {name}: {e}", file=sys.stderr)
            failures.append((name, url, str(e)))
    for y in PPD_YEARS:
        name = f"pp-{y}.csv"
        note = ("HM Land Registry Price Paid Data, yearly file; OGL v3 + HMLR "
                "address-data conditions (used in aggregate only)")
        try:
            fetch(name, PPD_URL.format(y=y), note, entries)
        except Exception as e:
            print(f"[FAIL] {name}: {e}", file=sys.stderr)
            failures.append((name, PPD_URL.format(y=y), str(e)))

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    with open(MANIFEST, "w") as f:
        f.write("# Data manifest — UK-4 (generated by code/01_download.py)\n\n")
        f.write(f"Last run: {now}\n\n")
        f.write("| file | bytes | sha256 (first 16) | source URL | note |\n")
        f.write("|---|---|---|---|---|\n")
        for name, url, size, digest, note in entries:
            f.write(f"| {name} | {size:,} | `{digest[:16]}` | {url} | {note} |\n")
        if failures:
            f.write("\n## Failures\n\n")
            for name, url, err in failures:
                f.write(f"- **{name}** ({url}): {err}\n")
        f.write(
            "\n## Attribution statements (required in any output using "
            "these data)\n\n"
            "- Contains HM Land Registry data © Crown copyright and database "
            "right 2026. This data is licensed under the Open Government "
            "Licence v3.0.\n"
            "- Office for National Statistics licensed under the Open "
            "Government Licence v3.0 (ONS Postcode Directory).\n"
            "- Contains OS data © Crown copyright and database right 2026 "
            "(ONS Postcode Directory).\n"
            "- Contains Royal Mail data © Royal Mail copyright and database "
            "right 2026 (ONS Postcode Directory).\n"
            "- MHCLG EPC live tables (revised vintage 19 May 2026), the "
            "property-level EPC register (Energy Performance of Buildings "
            "Register, England & Wales), English Indices of Deprivation 2019 "
            "and MoJ Mortgage & Landlord Possession statistics: © Crown "
            "copyright, Open Government Licence v3.0.\n"
            "- Census 2021 TS054 tenure: Office for National Statistics, "
            "Open Government Licence v3.0.\n"
            "- UK Finance postcode-sector lending data: DROPPED at Rev 3 "
            "(user decision) — reuse terms unconfirmable, series discontinued "
            "at 2021Q4, ~73% lender coverage. Not used in the paper.\n")
    print(f"\nManifest written to {MANIFEST}")
    if failures:
        print(f"{len(failures)} download(s) FAILED — see MANIFEST.md / BLOCKERS.md",
              file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
