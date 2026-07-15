#!/usr/bin/env python3
"""
UK-12: Does the Label Lie? The EPC Performance Gap and the Pricing of Green Credit
01_download.py — download all REAL raw data and write data/raw/MANIFEST.md

All sources are open government data (Open Government Licence v3.0 unless noted).
Property-level EPC bulk register (epc.opendatacommunities.org) requires user
registration (GOV.UK One Login) and is deliberately NOT used — see BLOCKERS.md.

Run:  .venv/bin/python code/01_download.py
"""
import hashlib
import io
import json
import re
import sys
import time
import zipfile
from datetime import date
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "UK12-research-pipeline/1.0 (academic research; contact: kieranzhane@gmail.com)"}

# ---------------------------------------------------------------------------
# Source registry: (local filename, URL, description)
# Asset URLs verified via the parent GOV.UK publication pages on 2026-07-15.
# ---------------------------------------------------------------------------
SOURCES = [
    # (a) DESNZ sub-national metered consumption, LSOA level, stacked 2010-2024
    ("elec_domestic_LSOA_stacked_2010-2024.csv",
     "https://assets.publishing.service.gov.uk/media/694295f4fdbd8404f9e1f200/elec_domestic_LSOA_stacked_2010-2024.csv",
     "DESNZ: Domestic electricity consumption by LSOA, 2010-2024 (stacked CSV). "
     "Publication: https://www.gov.uk/government/statistical-data-sets/stacked-electricity-consumption-statistics-data"),
    ("gas_domestic_LSOA_stacked_2010-2024.csv",
     "https://assets.publishing.service.gov.uk/media/69457a1372075a1d4a508995/gas_domestic_LSOA_stacked_2010-2024.csv",
     "DESNZ: Domestic gas consumption by LSOA, 2010-2024 (stacked CSV). "
     "Publication: https://www.gov.uk/government/statistical-data-sets/stacked-gas-consumption-statistics-data"),
    # LA-level totals (all-meter), for context/robustness
    ("elec_LA_stacked_2005-2024.csv",
     "https://assets.publishing.service.gov.uk/media/694295bd9273c48f554cf4ef/elec_LA_stacked_2005-2024.csv",
     "DESNZ: Electricity consumption by local authority, 2005-2024 (stacked CSV)."),
    ("gas_LA_stacked_2005-2024.csv",
     "https://assets.publishing.service.gov.uk/media/69f9c094a40aa2232fede4af/gas_LA_stacked_2005-2024.csv",
     "DESNZ: Gas consumption by local authority, 2005-2024 (stacked CSV)."),
    # (b) MHCLG open EPC statistics (live tables) — NO registration required
    ("EPC_D1_domestic_by_EER_band.ods",
     "https://assets.publishing.service.gov.uk/media/6a0c3221c75cc34a8ff8f4c5/D1-_Domestic_Properties.ods",
     "MHCLG live table D1: Domestic EPCs for all dwellings by energy efficiency rating (band counts), "
     "by local authority and quarter. Publication: "
     "https://www.gov.uk/government/statistical-data-sets/live-tables-on-energy-performance-of-buildings-certificates"),
    ("EPC_D3_domestic_floorarea_energyuse.ods",
     "https://assets.publishing.service.gov.uk/media/6a0c3246c75cc34a8ff8f4c6/D3-_Domestic_Properties.ods",
     "MHCLG live table D3: Domestic EPCs by floor area, size, ENERGY USE (modelled kWh/m2/yr), "
     "CO2 and fuel costs, by local authority and quarter. Same publication as D1."),
    # (d) DESNZ sub-regional fuel poverty (LILEE), 2024 data (published 2026), LSOA tables inside
    ("fuel-poverty-sub-regional-2026-2024-data-tables.xlsx",
     "https://assets.publishing.service.gov.uk/media/6a02febf81a251700a20b42a/fuel-poverty-sub-regional-2026-2024-data-tables.xlsx",
     "DESNZ: Sub-regional fuel poverty in England 2026 report (2024 data), LILEE metric, LSOA/LA tables. "
     "Publication: https://www.gov.uk/government/statistics/sub-regional-fuel-poverty-data-2026-2024-data"),
    # (d) MoJ mortgage & landlord possession statistics — CSV bundle (LA + county court level)
    ("moj_possession_CSVs.zip",
     "https://assets.publishing.service.gov.uk/media/6a0dbe869171ee9f72826ec5/CSVs.zip",
     "MoJ: Mortgage and landlord possession statistics, Jan-Mar 2026 release CSV bundle "
     "(local-authority-level claims/orders/warrants/repossessions, full back-series). Publication: "
     "https://www.gov.uk/government/statistics/mortgage-and-landlord-possession-statistics-january-to-march-2026"),
    # (post-audit) Census 2021 TS054 tenure, bulk zip (contains ltla-level CSV) —
    # tenure-exposure control / alternative possession denominators (audit correction #3)
    ("census2021-ts054.zip",
     "https://www.nomisweb.co.uk/output/census/2021/census2021-ts054.zip",
     "ONS Census 2021 table TS054 (Tenure of household), Nomis bulk product, all geographies "
     "incl. lower-tier local authority. Source: https://www.nomisweb.co.uk/sources/census_2021_bulk"),
    # (post-audit) DESNZ ECUK 2025 end-use tables (Table U3: domestic consumption by end use) —
    # computes the appliances+cooking share for the like-for-like SAP-scope sensitivity
    # (audit correction #1)
    ("ECUK_2025_End_Use_tables.xlsx",
     "https://assets.publishing.service.gov.uk/media/69e6362644a079b27f997f8d/ECUK_2025_End_Use_tables_200426.xlsx",
     "DESNZ: Energy Consumption in the UK (ECUK) 2025, end-use tables (Table U3: domestic energy "
     "consumption by end use). Publication: "
     "https://www.gov.uk/government/statistics/energy-consumption-in-the-uk-2025"),
]

# (c) English IMD 2019 File 7 (all scores/ranks/deciles) — canonical attachment URL,
# with a scrape fallback from the publication page.
IMD_FILENAME = "IMD2019_File7_all_scores_ranks_deciles.csv"
IMD_CANDIDATES = [
    "https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/845345/File_7_-_All_IoD2019_Scores__Ranks__Deciles_and_Population_Denominators_3.csv",
]
IMD_PUBLICATION = "https://www.gov.uk/government/statistics/english-indices-of-deprivation-2019"

# (c) ONS Open Geography: LSOA(2011) -> LSOA(2021) -> LAD(2022) best-fit lookup,
# fetched by paging the ArcGIS FeatureServer of the ONS Open Geography portal.
LOOKUP_FILENAME = "LSOA11_LSOA21_LAD22_lookup.csv"
ARCGIS_SERVICES_ROOT = "https://services1.arcgis.com/ESMARspQHYMw9BZ9/ArcGIS/rest/services"

manifest_rows = []


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def record(fname: str, url: str, desc: str, path: Path):
    manifest_rows.append({
        "file": fname, "url": url, "desc": desc,
        "bytes": path.stat().st_size, "sha256": sha256_of(path),
        "date": date.today().isoformat(),
    })
    print(f"  OK {fname}: {path.stat().st_size:,} bytes")


def download(fname: str, url: str, desc: str, retries: int = 3) -> bool:
    out = RAW / fname
    if out.exists() and out.stat().st_size > 0:
        print(f"  cached {fname}")
        record(fname, url, desc, out)
        return True
    for attempt in range(1, retries + 1):
        try:
            with requests.get(url, headers=HEADERS, stream=True, timeout=300) as r:
                r.raise_for_status()
                tmp = out.with_suffix(out.suffix + ".part")
                with open(tmp, "wb") as f:
                    for chunk in r.iter_content(1 << 20):
                        f.write(chunk)
                tmp.rename(out)
            record(fname, url, desc, out)
            return True
        except Exception as e:
            print(f"  attempt {attempt} failed for {fname}: {e}", file=sys.stderr)
            time.sleep(5 * attempt)
    return False


def download_imd() -> bool:
    out = RAW / IMD_FILENAME
    if out.exists() and out.stat().st_size > 0:
        print(f"  cached {IMD_FILENAME}")
        record(IMD_FILENAME, IMD_CANDIDATES[0], "MHCLG: English IMD 2019, File 7 (all IoD2019 scores, ranks, "
               f"deciles, population denominators), LSOA 2011. Publication: {IMD_PUBLICATION}", out)
        return True
    candidates = list(IMD_CANDIDATES)
    # fallback: scrape the publication page for the File 7 CSV link
    try:
        page = requests.get(IMD_PUBLICATION, headers=HEADERS, timeout=60).text
        links = re.findall(r'https://[^\s"\']+File_7[^\s"\']*\.csv', page)
        candidates += [l for l in links if l not in candidates]
    except Exception as e:
        print(f"  IMD page scrape failed: {e}", file=sys.stderr)
    for url in candidates:
        if download(IMD_FILENAME, url,
                    "MHCLG: English IMD 2019, File 7 (all IoD2019 scores, ranks, deciles, population "
                    f"denominators), LSOA 2011. Publication: {IMD_PUBLICATION}"):
            return True
    return False


def download_lsoa_lookup() -> bool:
    """Page through the ONS Open Geography ArcGIS FeatureServer for the
    LSOA(2011)->LSOA(2021)->LAD(2022) best-fit lookup and save as CSV."""
    out = RAW / LOOKUP_FILENAME
    svc_url_used = ARCGIS_SERVICES_ROOT
    if out.exists() and out.stat().st_size > 0:
        print(f"  cached {LOOKUP_FILENAME}")
        record(LOOKUP_FILENAME, svc_url_used, "ONS Open Geography: LSOA (2011) to LSOA (2021) to LAD (2022) "
               "Best Fit Lookup for EW (ArcGIS FeatureServer export).", out)
        return True
    try:
        services = requests.get(ARCGIS_SERVICES_ROOT, params={"f": "json"}, headers=HEADERS, timeout=120).json()
        names = [s["name"] for s in services.get("services", [])]
    except Exception as e:
        print(f"  ArcGIS service listing failed: {e}", file=sys.stderr)
        return False
    pat = re.compile(r"LSOA(_?\(?20)?11.*(20)?21.*LAD_?22", re.I)
    cands = [n for n in names if pat.search(n)]
    # prefer best-fit ("BF"/"best") and latest version suffix
    cands.sort(key=lambda n: ("BF" in n.upper() or "BEST" in n.upper(), n), reverse=True)
    if not cands:
        print("  no matching lookup service found; candidate LSOA services:",
              [n for n in names if "LSOA" in n.upper() and "LAD" in n.upper()][:20], file=sys.stderr)
        return False
    for name in cands:
        svc = f"{ARCGIS_SERVICES_ROOT}/{name}/FeatureServer/0/query"
        try:
            rows, offset = [], 0
            while True:
                r = requests.get(svc, params={
                    "where": "1=1", "outFields": "*", "returnGeometry": "false",
                    "f": "json", "resultOffset": offset, "resultRecordCount": 2000,
                }, headers=HEADERS, timeout=120)
                r.raise_for_status()
                js = r.json()
                if "error" in js:
                    raise RuntimeError(js["error"])
                feats = js.get("features", [])
                rows += [f["attributes"] for f in feats]
                if not js.get("exceededTransferLimit") and len(feats) < 2000:
                    break
                offset += len(feats)
                if not feats:
                    break
            if len(rows) < 30000:  # sanity: expect ~34,753 LSOA11s
                raise RuntimeError(f"only {len(rows)} rows from {name}")
            import csv
            keys = list(rows[0].keys())
            with open(out, "w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=keys)
                w.writeheader()
                w.writerows(rows)
            record(LOOKUP_FILENAME, svc, f"ONS Open Geography: {name} (LSOA 2011 -> LSOA 2021 -> LAD 2022 "
                   "lookup, England & Wales), exported via ArcGIS FeatureServer query API.", out)
            return True
        except Exception as e:
            print(f"  lookup service {name} failed: {e}", file=sys.stderr)
    return False


def unzip_moj():
    z = RAW / "moj_possession_CSVs.zip"
    dest = RAW / "moj_possession_csvs"
    if not z.exists():
        return
    dest.mkdir(exist_ok=True)
    with zipfile.ZipFile(z) as zf:
        zf.extractall(dest)
    print("  unzipped MoJ CSVs ->", [p.name for p in sorted(dest.rglob('*.csv'))])


def unzip_census():
    z = RAW / "census2021-ts054.zip"
    dest = RAW / "census2021_ts054"
    if not z.exists():
        return
    dest.mkdir(exist_ok=True)
    with zipfile.ZipFile(z) as zf:
        # only the local-authority-level members are needed
        members = [n for n in zf.namelist() if "ltla" in n.lower() or "utla" in n.lower()]
        zf.extractall(dest, members=members or None)
    print("  unzipped census TS054 ->", [p.name for p in sorted(dest.rglob('*.csv'))])


def write_manifest(failures):
    lines = [
        "# UK-12 data/raw MANIFEST",
        "",
        f"Downloaded by `code/01_download.py` on {date.today().isoformat()}. "
        "All files are open data (Open Government Licence v3.0). "
        "Raw payloads are gitignored; this manifest is the provenance record.",
        "",
        "| file | bytes | sha256 | source URL | date |",
        "|---|---|---|---|---|",
    ]
    for m in manifest_rows:
        lines.append(f"| {m['file']} | {m['bytes']:,} | {m['sha256'][:16]}… | {m['url']} | {m['date']} |")
    lines += ["", "## Descriptions", ""]
    for m in manifest_rows:
        lines.append(f"- **{m['file']}** — {m['desc']} (full sha256: `{m['sha256']}`)")
    if failures:
        lines += ["", "## FAILURES", ""] + [f"- {f}" for f in failures]
    (RAW / "MANIFEST.md").write_text("\n".join(lines) + "\n")
    print("wrote", RAW / "MANIFEST.md")


def main():
    failures = []
    for fname, url, desc in SOURCES:
        print(f"downloading {fname} ...")
        if not download(fname, url, desc):
            failures.append(f"{fname} <- {url}")
    print("downloading IMD 2019 File 7 ...")
    if not download_imd():
        failures.append(IMD_FILENAME)
    print("downloading LSOA lookup from ONS Open Geography ...")
    if not download_lsoa_lookup():
        failures.append(LOOKUP_FILENAME)
    unzip_moj()
    unzip_census()
    write_manifest(failures)
    if failures:
        print("FAILURES:", failures, file=sys.stderr)
        sys.exit(1)
    print("all downloads complete")


if __name__ == "__main__":
    main()
