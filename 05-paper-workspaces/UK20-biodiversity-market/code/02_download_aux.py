"""UK20 / SUS-1  G2 auxiliary data pull.

Downloads the open join targets named in the SPEC.  No key, no login, no wall
bypassed; every endpoint is the public one the ONS / gov.uk pages themselves call.

  1. Local Authority Districts (December 2024) Boundaries UK BGC, ONS Open
     Geography, pulled as Esri JSON in EPSG:27700 so no reprojection library is
     needed.  Used for point-in-polygon of gain sites and of LSOA centroids.
  2. LSOA (December 2011) Population Weighted Centroids, England and Wales, ONS,
     EPSG:27700.  Carries IoD2019 to the 2024 district geography.
  3. LAD (2024) to Rural Urban Classification (2021) lookup, ONS.
  4. LAD (2024) to Local Planning Authority (2024) lookup, ONS.  This is the
     authoritative harmonisation table between the register's "X LPA" strings
     and district geography.
  5. English Indices of Deprivation 2019, File 7 (all scores, ranks, deciles and
     population denominators at LSOA 2011), MHCLG.
  6. The Statutory Biodiversity Metric calculation tool (macro-disabled .xlsx),
     Defra / Natural England, for the habitat-type to distinctiveness-band map.

Writes to data/raw/ and prints bytes + sha256 for the manifest.
"""
import hashlib
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

UA = {"User-Agent": "UK20-BNG-audit/1.0 (research; public-data)"}
ONS = "https://services1.arcgis.com/ESMARspQHYMw9BZ9/arcgis/rest/services"


def get(url, retries=4, timeout=180):
    for k in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except (urllib.error.URLError, TimeoutError, ConnectionResetError) as e:
            if k == retries - 1:
                raise
            time.sleep(3 * (k + 1))


def get_json(url, **kw):
    return json.loads(get(url, **kw).decode())


def arcgis_all(service, out_sr=None, layer=0, page=1000):
    """Page a whole FeatureServer layer as Esri JSON.  Deterministic order by
    the layer's own object-id ordering (orderByFields on the OID field)."""
    meta = get_json(f"{ONS}/{service}/FeatureServer/{layer}?f=json")
    oid = meta.get("objectIdField") or "OBJECTID"
    feats, offset = [], 0
    while True:
        u = (f"{ONS}/{service}/FeatureServer/{layer}/query?where=1%3D1"
             f"&outFields=*&returnGeometry={'true' if meta.get('geometryType') else 'false'}"
             f"&orderByFields={oid}&resultOffset={offset}&resultRecordCount={page}&f=json")
        if out_sr:
            u += f"&outSR={out_sr}"
        d = get_json(u)
        if "error" in d:
            raise RuntimeError(d["error"])
        got = d.get("features", [])
        feats.extend(got)
        print(f"    {service}: {len(feats)} features", flush=True)
        if len(got) < page:
            break
        offset += page
    return {"service": service, "outSR": out_sr,
            "geometryType": meta.get("geometryType"), "features": feats}


def stamp(path):
    b = path.stat().st_size
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    print(f"    wrote {path.name}: {b} bytes  sha256={sha}")
    return {"file": f"data/raw/{path.name}", "bytes": b, "sha256": sha}


def main():
    man = []

    print("[1] LAD (Dec 2024) UK BGC boundaries, EPSG:27700 ...", flush=True)
    p = RAW / "lad24_bgc_27700.json"
    if not p.exists():
        d = arcgis_all("Local_Authority_Districts_December_2024_Boundaries_UK_BGC",
                       out_sr=27700, page=50)
        p.write_text(json.dumps(d))
    man.append(stamp(p))

    print("[2] LSOA (Dec 2011) population weighted centroids EW, EPSG:27700 ...", flush=True)
    p = RAW / "lsoa11_pwc_27700.json"
    if not p.exists():
        d = arcgis_all("LSOA_Dec_2011_PWC_in_England_and_Wales_2022",
                       out_sr=27700, page=2000)
        p.write_text(json.dumps(d))
    man.append(stamp(p))

    print("[3] LAD24 -> RUC21 lookup ...", flush=True)
    p = RAW / "lad24_ruc21.json"
    if not p.exists():
        p.write_text(json.dumps(arcgis_all("LAD24_RUC21_EW_LU", page=1000)))
    man.append(stamp(p))

    print("[4] LAD24 -> LPA24 lookup ...", flush=True)
    p = RAW / "lad24_lpa24.json"
    if not p.exists():
        p.write_text(json.dumps(arcgis_all("LAD24_LPA24_UK_LU", page=1000)))
    man.append(stamp(p))

    print("[4b] LAD24 -> CTY24 lookup (county minerals and waste planning authorities) ...",
          flush=True)
    p = RAW / "lad24_cty24.json"
    if not p.exists():
        p.write_text(json.dumps(arcgis_all("LAD24_CTY24_EN_LU", page=1000)))
    man.append(stamp(p))

    print("[5] IoD2019 File 7 (LSOA scores, ranks, deciles, populations) ...", flush=True)
    p = RAW / "iod2019_file7.csv"
    if not p.exists():
        u = ("https://assets.publishing.service.gov.uk/government/uploads/system/"
             "uploads/attachment_data/file/845345/File_7_-_All_IoD2019_Scores__"
             "Ranks__Deciles_and_Population_Denominators_3.csv")
        p.write_bytes(get(u))
    man.append(stamp(p))

    print("[6] Statutory Biodiversity Metric calculation tool (macro disabled) ...", flush=True)
    p = RAW / "statutory_biodiversity_metric_1_0_4.xlsx"
    if not p.exists():
        u = ("https://assets.publishing.service.gov.uk/media/6867e62810d550c668de3b4e/"
             "The_Statutory_Metric_Macro_Disabled_1.0.4.xlsx")
        try:
            p.write_bytes(get(u))
        except Exception as e:  # documented, not fatal: RQ3 falls back to type/condition
            print(f"    BLOCKED: {type(e).__name__} {e}", file=sys.stderr)
    if p.exists():
        man.append(stamp(p))

    (RAW / "aux_manifest.json").write_text(json.dumps(man, indent=1))
    print("\nmanifest:")
    for m in man:
        print(f"  {m['file']:52s} {m['bytes']:>10d}  {m['sha256'][:16]}...")


if __name__ == "__main__":
    main()
