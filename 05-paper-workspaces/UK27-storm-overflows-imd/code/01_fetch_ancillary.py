"""UK27 / SUS-3 step 01: fetch the G2 ancillary open datasets.

Closes three of the Stage-0 carry-forward notes:
  (1) LSOA 2011 boundaries, so overflow -> LSOA can be point-in-polygon rather
      than nearest population-weighted centroid;
  (2) a clean bathing-water register, replacing the comma-misaligned CSV;
  (3) a real rainfall series for the hydrological control (HadUK-Grid sits
      behind a CEDA registration wall, which programme rules forbid defeating,
      so the EA's own open gauge network is used instead and said so);
  plus the ONS Rural-Urban Classification 2011, which is the first named
      confound in the G2 attack.

Everything fetched here is open, no account, no key, no wall.

  A. ONS Open Geography, Rural Urban Classification (2011) of LSOAs in EW.
  B. ONS Open Geography, LSOA (Dec 2011) Boundaries EW BGC (V3), EPSG:27700.
  C. ONS Open Geography, LSOA (Dec 2011) population-weighted centroids in
     EPSG:4326, used only to validate code/osgb.py bng_to_wgs84 against a
     published reprojection of the same real points.
  D. Environment Agency Hydrology API, QC'd daily rainfall totals for every
     EA rain gauge, 2024-01-01..2025-12-31.
  E. Environment Agency bathing-water register (linked-data API), sampling
     points and latest revised-Bathing-Waters-Directive classification.

Writes to data/raw/ (gitignored) and prints the bytes/sha256 for MANIFEST.md.
Deterministic given the upstream services; re-running skips files already on
disk unless --force.
"""
import argparse
import hashlib
import io
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from osgb import bng_to_wgs84  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)

ONS = "https://services1.arcgis.com/ESMARspQHYMw9BZ9/arcgis/rest/services"
RUC_SVC = (ONS + "/" + urllib.parse.quote(
    "Rural Urban Classification (2011) of Lower Layer Super Output Areas in "
    "England and Wales_new") + "/FeatureServer/0")
BND_SVC = ONS + "/LSOA_Dec_2011_Boundaries_Generalised_Clipped_BGC_EW_V3/FeatureServer/0"
PWC_SVC = ONS + "/LSOA_Dec_2011_PWC_in_England_and_Wales_2022/FeatureServer/0"
EA_HYD = "https://environment.data.gov.uk/hydrology"
BWQ = "https://environment.data.gov.uk"

YEARS = ("2024-01-01", "2025-12-31")


def http(url, timeout=180, tries=4):
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "UK27-research/1.0"})
            return urllib.request.urlopen(req, timeout=timeout).read()
        except Exception as exc:  # noqa: BLE001
            last = exc
            time.sleep(3 * (k + 1))
    raise RuntimeError(f"GET failed after {tries} tries: {url[:160]} :: {last}")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def report(path):
    print(f"    wrote {path.name}  bytes={path.stat().st_size:,}  sha256={sha256(path)}")


# ---------------------------------------------------------------- A. RUC 2011
def fetch_ruc(force=False):
    out = RAW / "ruc2011_lsoa.csv"
    if out.exists() and not force:
        print(f"[A] RUC 2011 already on disk ({out.stat().st_size:,} bytes)")
        return out
    print("[A] fetching ONS Rural-Urban Classification 2011 (LSOA, E+W)")
    rows, offset = [], 0
    while True:
        u = (f"{RUC_SVC}/query?where=1%3D1&outFields=LSOA11CD,RUC11CD,RUC11"
             f"&returnGeometry=false&resultOffset={offset}&resultRecordCount=2000"
             f"&orderByFields=LSOA11CD&f=json")
        j = json.loads(http(u))
        feats = j.get("features", [])
        if not feats:
            break
        rows.extend(f["attributes"] for f in feats)
        offset += len(feats)
        print(f"    {offset:,} rows", end="\r")
    df = pd.DataFrame(rows).drop_duplicates(subset=["LSOA11CD"])
    df.to_csv(out, index=False)
    print(f"    {len(df):,} LSOAs, {df['RUC11'].nunique()} classes")
    report(out)
    return out


# ------------------------------------------------------- B. LSOA 2011 polygons
def fetch_boundaries(force=False):
    out = RAW / "lsoa2011_bgc_27700.geojson"
    if out.exists() and not force:
        print(f"[B] LSOA 2011 BGC boundaries already on disk ({out.stat().st_size:,} bytes)")
        return out
    print("[B] fetching ONS LSOA (Dec 2011) Boundaries EW BGC V3 in EPSG:27700")
    feats, offset = [], 0
    while True:
        u = (f"{BND_SVC}/query?where=1%3D1&outFields=LSOA11CD&returnGeometry=true"
             f"&outSR=27700&geometryPrecision=0&resultOffset={offset}"
             f"&resultRecordCount=1000&orderByFields=LSOA11CD&f=geojson")
        j = json.loads(http(u, timeout=300))
        fs = j.get("features", [])
        if not fs:
            break
        feats.extend(fs)
        offset += len(fs)
        print(f"    {offset:,} polygons", end="\r")
    gj = {"type": "FeatureCollection", "features": feats}
    with open(out, "w") as fh:
        json.dump(gj, fh)
    print(f"    {len(feats):,} polygons")
    report(out)
    return out


# ------------------------------------------------ C. geodesy validation points
def validate_geodesy(force=False):
    out = RESULTS / "geodesy_check.json"
    if out.exists() and not force:
        print(f"[C] geodesy check already on disk")
        return out
    print("[C] validating code/osgb.py bng_to_wgs84 against the ONS PWC service")
    u = (f"{PWC_SVC}/query?where=1%3D1&outFields=lsoa11cd&returnGeometry=true"
         f"&outSR=4326&resultRecordCount=2000&orderByFields=lsoa11cd&f=geojson")
    j = json.loads(http(u, timeout=300))
    ref = {}
    for f in j["features"]:
        props = {k.lower(): v for k, v in f["properties"].items()}
        ref[props["lsoa11cd"]] = f["geometry"]["coordinates"]
    pwc = pd.read_csv(RAW / "LSOA11_PWC.csv").set_index("LSOA11CD")
    keys = [k for k in sorted(ref) if k in pwc.index]
    e = pwc.loc[keys, "easting"].to_numpy()
    n = pwc.loc[keys, "northing"].to_numpy()
    lat, lon = bng_to_wgs84(e, n)
    ref_lon = np.array([ref[k][0] for k in keys])
    ref_lat = np.array([ref[k][1] for k in keys])
    # great-circle error in metres
    dlat = np.radians(lat - ref_lat)
    dlon = np.radians(lon - ref_lon)
    mlat = np.radians((lat + ref_lat) / 2)
    err = 6371008.8 * np.sqrt(dlat ** 2 + (np.cos(mlat) * dlon) ** 2)
    res = {
        "n_points": int(len(keys)),
        "median_error_m": round(float(np.median(err)), 3),
        "p95_error_m": round(float(np.percentile(err, 95)), 3),
        "max_error_m": round(float(err.max()), 3),
        "source": "ONS Open Geography LSOA Dec 2011 PWC served in EPSG:4326",
    }
    with open(out, "w") as fh:
        json.dump(res, fh, indent=2)
    print(f"    n={res['n_points']:,}  median err={res['median_error_m']} m  "
          f"p95={res['p95_error_m']} m  max={res['max_error_m']} m")
    return out


# ------------------------------------------------- D. EA gauge daily rainfall
#
# The first attempt used the Open-Meteo ERA5 archive; it is open and needs no
# account, but its free rate limit (weight = locations x days) makes a 10 km
# national lattice for two years impossible (HTTP 429 after ~3 calls). The
# Environment Agency Hydrology API serves QC'd DAILY totals for the same rain
# gauges the Stage-0 register listed, at ~995 points and ~12 km mean spacing,
# open and unmetered. That is the better instrument anyway: real gauges, EA
# quality codes, and the same publisher as the spill data.
def fetch_rain(force=False):
    out_raw = RAW / "ea_rainfall_daily_2024_2025.csv.gz"
    out_agg = RAW / "ea_rainfall_station_year.csv"
    if out_agg.exists() and not force:
        print(f"[D] EA daily rainfall already on disk ({out_agg.stat().st_size:,} bytes)")
        return out_agg
    print("[D] fetching EA Hydrology daily rainfall totals 2024-2025")
    j = json.loads(http(f"{EA_HYD}/id/stations.json?observedProperty=rainfall&_limit=5000",
                        timeout=180))
    stations = []
    for s in j["items"]:
        mid = None
        for m in s.get("measures", []):
            if m.get("parameter") == "rainfall" and m.get("period") == 86400:
                mid = m["@id"].rsplit("/", 1)[-1]
                break
        if mid and s.get("easting") is not None:
            stations.append((s["notation"], float(s["easting"]), float(s["northing"]), mid))
    print(f"    {len(stations):,} rainfall stations with a daily total measure")

    frames, agg = [], []
    for i, (notation, e, n, mid) in enumerate(stations):
        u = (f"{EA_HYD}/data/readings.csv?measure={mid}"
             f"&mineq-date={YEARS[0]}&maxeq-date={YEARS[1]}&_limit=2000")
        try:
            b = http(u, timeout=120, tries=3)
        except RuntimeError:
            continue
        try:
            d = pd.read_csv(io.BytesIO(b))
        except Exception:  # noqa: BLE001  (station with no readings in window)
            continue
        if not len(d) or "value" not in d.columns:
            continue
        d["date"] = pd.to_datetime(d["date"], errors="coerce")
        d = d.dropna(subset=["date"])
        d["value"] = pd.to_numeric(d["value"], errors="coerce")
        d["station"] = notation
        frames.append(d[["station", "date", "value", "completeness", "quality"]])
        for y in (2024, 2025):
            v = d.loc[d["date"].dt.year == y, "value"].dropna()
            if len(v) == 0:
                continue
            agg.append({
                "station": notation, "easting": e, "northing": n, "year": y,
                "n_days": int(len(v)),
                "rain_mm": round(float(v.sum()), 2),
                "wetdays1": int((v >= 1.0).sum()),
                "wetdays10": int((v >= 10.0).sum()),
                "max_day_mm": round(float(v.max()), 2),
            })
        if (i + 1) % 25 == 0:
            print(f"    {i + 1:,}/{len(stations):,} stations", end="\r")
    raw = pd.concat(frames, ignore_index=True)
    raw.to_csv(out_raw, index=False, compression="gzip")
    a = pd.DataFrame(agg)
    a.to_csv(out_agg, index=False)
    full = a[a["n_days"] >= 330]
    print(f"    {len(raw):,} daily readings; {len(a):,} station-years "
          f"({len(full):,} with >=330 days)")
    for y in (2024, 2025):
        s = full[full["year"] == y]
        print(f"      {y}: n={len(s):,} mean annual rainfall {s['rain_mm'].mean():.0f} mm "
              f"(p10 {s['rain_mm'].quantile(.1):.0f}, p90 {s['rain_mm'].quantile(.9):.0f})")
    report(out_raw)
    report(out_agg)
    return out_agg


# ------------------------------------------- E. bathing-water register, clean
#
# Stage-0 carry-forward note 2: data/raw/bathing_waters.csv has embedded-comma
# misalignment that silently drops rows (only 200 of ~450 geocoded). The EA
# linked-data API serves the same register cleanly, with the sampling-point
# coordinates and the latest revised-Bathing-Waters-Directive classification.
def fetch_bathing(force=False):
    out = RAW / "bathing_waters_clean.csv"
    if out.exists() and not force:
        print(f"[E] clean bathing-water register already on disk ({out.stat().st_size:,} bytes)")
        return out
    print("[E] fetching EA bathing-water register (linked-data API)")
    rows, page = [], 0
    while True:
        u = f"{BWQ}/doc/bathing-water.json?_pageSize=500&_page={page}"
        j = json.loads(http(u, timeout=180))
        items = j["result"]["items"]
        if not items:
            break
        for it in items:
            sp = it.get("samplingPoint") or {}
            if "easting" not in sp:
                continue
            cls = ((it.get("latestComplianceAssessment") or {})
                   .get("complianceClassification") or {}).get("name", {})
            und = (it.get("appointedSewerageUndertaker") or {}).get("name", {})
            rows.append({
                "eubwid": it.get("eubwidNotation"),
                "name": (it.get("name") or {}).get("_value"),
                "country": ((it.get("country") or {}).get("name") or {}).get("_value"),
                "easting": sp.get("easting"), "northing": sp.get("northing"),
                "lat": sp.get("lat"), "lon": sp.get("long"),
                "classification": cls.get("_value") if isinstance(cls, dict) else None,
                "sewerage_undertaker": und.get("_value") if isinstance(und, dict) else None,
                "year_designated": it.get("yearDesignated"),
            })
        page += 1
        print(f"    page {page}, {len(rows):,} rows", end="\r")
    df = pd.DataFrame(rows).drop_duplicates(subset=["eubwid"])
    df.to_csv(out, index=False)
    eng = df[df["country"] == "England"]
    print(f"    {len(df):,} bathing waters ({len(eng):,} England); "
          f"classification present {int(df['classification'].notna().sum()):,}")
    print("    classification counts:", df["classification"].value_counts().to_dict())
    report(out)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    only = set(a.only.upper()) if a.only else set("ABCDE")
    if "A" in only:
        fetch_ruc(a.force)
    if "B" in only:
        fetch_boundaries(a.force)
    if "C" in only:
        validate_geodesy(a.force)
    if "D" in only:
        fetch_rain(a.force)
    if "E" in only:
        fetch_bathing(a.force)


if __name__ == "__main__":
    main()
