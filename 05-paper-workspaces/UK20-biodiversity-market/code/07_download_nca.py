"""UK20 / SUS-1  G2 redesign: National Character Area boundaries.

The statutory spatial risk multiplier in the Biodiversity Metric is defined on
the National Character Area as well as the local planning authority (workbook
sheet G-3, cells S4:T6):

    compensation inside the LPA boundary or NCA of the impact site      1.00
    outside the LPA or NCA of the impact site, but in a neighbouring one 0.75
    outside the LPA or NCA of the impact site and its neighbours         0.50

NCA polygons are needed to test the recovered multiplier against the statutory
rule.  Natural England publishes them as an open ArcGIS FeatureServer under the
Open Government Licence; no key, no login, no wall bypassed.  Requested in
EPSG:27700 so no reprojection library is needed, generalised to 100 m, which is
far finer than the areas themselves (mean area about 800 sq km).

Writes data/raw/nca_england_27700.json and appends to data/raw/aux_manifest.json.
"""
import hashlib
import json
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

UA = {"User-Agent": "UK20-BNG-audit/1.0 (research; public-data)"}
NE = ("https://services.arcgis.com/JJzESW51TqeY9uat/ArcGIS/rest/services/"
      "National_Character_Areas_England/FeatureServer/0")


def get(url, retries=4, timeout=300):
    for k in range(retries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA),
                                        timeout=timeout) as r:
                return r.read()
        except (urllib.error.URLError, TimeoutError, ConnectionResetError):
            if k == retries - 1:
                raise
            time.sleep(3 * (k + 1))


def get_json(url, **kw):
    return json.loads(get(url, **kw).decode())


print("[1] paging National Character Areas (England), EPSG:27700 ...", flush=True)
feats, offset = [], 0
while True:
    q = (f"{NE}/query?where=1%3D1&outFields=JCACODE,JCANAME,NCA_Name,Area_SqKM"
         f"&returnGeometry=true&outSR=27700&maxAllowableOffset=100"
         f"&orderByFields=OBJECTID&resultOffset={offset}&resultRecordCount=200&f=json")
    j = get_json(q)
    if "error" in j:
        raise SystemExit(f"arcgis error: {j['error']}")
    b = j.get("features", [])
    feats.extend(b)
    print(f"    +{len(b)} (total {len(feats)})", flush=True)
    if not j.get("exceededTransferLimit") and len(b) < 200:
        break
    offset += len(b)
    if not b:
        break

doc = {"geometryType": "esriGeometryPolygon",
       "spatialReference": {"wkid": 27700}, "features": feats}
p = RAW / "nca_england_27700.json"
blob = json.dumps(doc).encode()
p.write_bytes(blob)
sha = hashlib.sha256(blob).hexdigest()
print(f"[2] wrote {p.name}: {len(feats)} areas, {len(blob)} bytes, sha256 {sha}")

names = sorted({f["attributes"]["JCANAME"] for f in feats})
print(f"    distinct JCANAME: {len(names)}; first three: {names[:3]}")

mp = RAW / "aux_manifest.json"
man = json.loads(mp.read_text()) if mp.exists() else []
man = [e for e in man if e.get("file") != "data/raw/nca_england_27700.json"]
man.append({
    "file": "data/raw/nca_england_27700.json",
    "source": "Natural England, National Character Areas (England)",
    "url": NE,
    "query": "where=1=1&outSR=27700&maxAllowableOffset=100",
    "retrieved": time.strftime("%Y-%m-%d", time.gmtime()),
    "bytes": len(blob), "sha256": sha, "features": len(feats),
    "licence": "Open Government Licence v3.0",
})
mp.write_text(json.dumps(man, indent=1))
print(f"    manifest updated: {mp}")
