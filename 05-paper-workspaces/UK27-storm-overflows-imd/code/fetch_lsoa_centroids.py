"""Fetch LSOA 2011 population-weighted centroids (England and Wales) from the
ONS Open Geography ArcGIS FeatureServer, in British National Grid (EPSG:27700),
and save to data/raw/LSOA11_PWC.csv. Open data (OGL v3)."""
import json
import time
import urllib.request
import urllib.parse
from pathlib import Path

BASE = ("https://services1.arcgis.com/ESMARspQHYMw9BZ9/arcgis/rest/services/"
        "LSOA_Dec_2011_PWC_in_England_and_Wales_2022/FeatureServer/0/query")
RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
OUT = RAW / "LSOA11_PWC.csv"


def fetch(params):
    url = BASE + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.loads(r.read().decode())


def main():
    meta = fetch({"where": "1=1", "returnCountOnly": "true", "f": "json"})
    total = meta["count"]
    print(f"feature count: {total}")
    rows = []
    offset = 0
    while offset < total:
        d = fetch({
            "where": "1=1",
            "outFields": "*",
            "returnGeometry": "true",
            "outSR": "27700",
            "resultOffset": str(offset),
            "resultRecordCount": "2000",
            "f": "json",
        })
        feats = d.get("features", [])
        if not feats:
            break
        for f in feats:
            a = f["attributes"]
            g = f.get("geometry", {})
            code = a.get("LSOA11CD") or a.get("lsoa11cd")
            name = a.get("LSOA11NM") or a.get("lsoa11nm") or ""
            rows.append((code, name, g.get("x"), g.get("y")))
        offset += len(feats)
        print(f"  fetched {offset}/{total}")
        time.sleep(0.2)
    with open(OUT, "w") as fh:
        fh.write("LSOA11CD,LSOA11NM,easting,northing\n")
        for code, name, x, y in rows:
            name = (name or "").replace(",", ";")
            fh.write(f"{code},{name},{x},{y}\n")
    print(f"wrote {len(rows)} rows -> {OUT}")


if __name__ == "__main__":
    main()
