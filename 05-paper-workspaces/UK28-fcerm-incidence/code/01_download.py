"""UK-28 (SUS-4) G1 downloader.

Pulls the open lead datasets into data/raw/. Endpoints verified live on
2026-07-21. No accounts, no walls, direct open downloads only. Deterministic
and idempotent (skips any target already present and non-empty).

Datasets:
1. EA Asset Management API, capital-project (current-programme active schemes;
   carries easting/northing, governmentInvestment/grantInAid, projectType,
   riskSource, county, notation). Full paged JSON. OGL 3.
2. EA Asset Management API, completed-capital-project (delivered schemes;
   carries easting/northing, homesBetterProtected, notation). Full paged JSON.
   OGL 3.
3. GOV.UK "List of schemes invested in between April 2026 and March 2027"
   (constituency/county-level in-year list; cross-check for the API). OGL 3.
4. MHCLG English Indices of Deprivation 2025, File 7 (LSOA21 ranks, scores,
   deciles, population denominators). OGL 3.
5. ONS LSOA (Dec 2021) EW population-weighted centroids, BNG easting/northing,
   for the scheme-to-LSOA nearest-centroid join (no geopandas in the venv).
6. EA Risk of Flooding from Rivers and Sea (NaFRA2) - Postcodes in Areas at Risk
   (postcode-level properties-at-risk by band; the exposure denominator). OGL 3.

Note on the API: the list endpoints ignore _page; page with _offset. The live
schema does NOT expose the reference-doc fields homesProtected, contributions,
governmentIndicativeInvestment (absent from every record) - see STAGE0.md.
"""
import hashlib
import json
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

UA = {"User-Agent": "Mozilla/5.0 (research; public open data; contact kieranzhane@gmail.com)"}
AM = "https://environment.data.gov.uk/asset-management/id"
ARCGIS = ("https://services1.arcgis.com/ESMARspQHYMw9BZ9/arcgis/rest/services/"
          "LSOA_PopCentroids_EW_2021_V4/FeatureServer/0/query")


def fetch(url, timeout=180, retries=4):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(3 * (i + 1))
    raise RuntimeError(f"failed after {retries} tries: {url}: {last}")


def save(name, data):
    p = RAW / name
    p.write_bytes(data)
    print(f"saved {name}  {len(data):,} bytes  sha256={hashlib.sha256(data).hexdigest()[:16]}...")
    return p


def have(name):
    p = RAW / name
    return p.exists() and p.stat().st_size > 0


def page_am(stub, out_name, limit=1000):
    """Page an Asset Management list endpoint with _offset; save one JSON array."""
    if have(out_name):
        items = json.loads((RAW / out_name).read_bytes())
        print(f"{stub}: {len(items)} records (cached)")
        return len(items)
    items, off = [], 0
    while True:
        url = f"{AM}/{stub}.json?_view=full&_limit={limit}&_offset={off}"
        page = json.loads(fetch(url)).get("items", [])
        items.extend(page)
        if len(page) < limit:
            break
        off += limit
        time.sleep(0.4)
    save(out_name, json.dumps(items).encode())
    print(f"{stub}: {len(items)} records")
    return len(items)


def download_pwc(out_name="lsoa21_pwc_ew.csv", limit=2000):
    if have(out_name):
        print("LSOA21 PWCs (cached)")
        return
    rows, off = [], 0
    while True:
        url = (f"{ARCGIS}?where=1%3D1&outFields=LSOA21CD&returnGeometry=true"
               f"&outSR=27700&f=json&resultOffset={off}&resultRecordCount={limit}")
        d = json.loads(fetch(url))
        feats = d.get("features", [])
        for f in feats:
            a, g = f["attributes"], f.get("geometry") or {}
            rows.append((a["LSOA21CD"], g.get("x"), g.get("y")))
        off += len(feats)
        if not d.get("exceededTransferLimit") and len(feats) < limit:
            break
        if not feats:
            break
    lines = ["lsoa21cd,easting,northing"]
    for r in rows:
        lines.append(f"{r[0]},{r[1]},{r[2]}")
    save(out_name, ("\n".join(lines) + "\n").encode())
    print(f"LSOA21 PWCs: {len(rows)} centroids")


def main():
    # 1-2. FCERM programme (active + completed)
    page_am("capital-project", "capital_project.json")
    page_am("completed-capital-project", "completed_capital_project.json")

    # 3. GOV.UK in-year list 2026-27 (cross-check)
    if not have("govuk_schemes_2026_27.xlsx"):
        save("govuk_schemes_2026_27.xlsx", fetch(
            "https://assets.publishing.service.gov.uk/media/69bd49c913101e99087049ac/"
            "List_of_schemes_invested_in_between_April_2026_and_March_2027_V2.xlsx"))

    # 4. IoD2025 File 7 (LSOA21 deciles + population denominators)
    if not have("iod2025_file7_lsoa.csv"):
        save("iod2025_file7_lsoa.csv", fetch(
            "https://assets.publishing.service.gov.uk/media/691ded56d140bbbaa59a2a7d/"
            "File_7_IoD2025_All_Ranks_Scores_Deciles_Population_Denominators.csv"))

    # 5. LSOA21 population-weighted centroids
    download_pwc()

    # 6. RoFRS (NaFRA2) postcodes in areas at risk
    if not have("RoFRS_Postcodes_in_Areas_at_Risk.zip"):
        save("RoFRS_Postcodes_in_Areas_at_Risk.zip", fetch(
            "https://environment.data.gov.uk/api/file/download"
            "?fileDataSetId=97781741-2982-4802-af2e-313fe3fd8f7e"
            "&fileName=RoFRS_Postcodes_in_Areas_at_Risk.zip", timeout=300))
    with zipfile.ZipFile(RAW / "RoFRS_Postcodes_in_Areas_at_Risk.zip") as z:
        z.extractall(RAW / "rofrs_postcodes")
        print("RoFRS extracted:", [n for n in z.namelist() if n.lower().endswith(".csv")])

    print("download complete")


if __name__ == "__main__":
    sys.exit(main())
