# A8 on C8: is the Irish absence a fact about the world or about the search?
# Register section 4, A8. Programmatic enumeration, no hand list.
import io
import json
import re
import urllib.request
from pathlib import Path

import pandas as pd

import v2common as V

AID = "A8"
THRESH = "OVERTURNED on one or more object carrying both patterns; else SURVIVES"
GEO = re.compile(r"county|local authority|administrative area|court office|region", re.I)
CON = re.compile(r"arrear|possession|repossession|insolven|bankrupt|judgment|debt", re.I)
CON_CF = re.compile(r"BER|building energy rating|income", re.I)
CACHE = V.CTRL / "ie_audit"
CACHE.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "UK36-adversarial-audit/1.0"}


def get(url, name, binary=False):
    p = CACHE / name
    if not p.exists():
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r:
            p.write_bytes(r.read())
    return p.read_bytes() if binary else p.read_text(errors="replace")


# ---------------------------------------------------- data.courts.ie index ---
idx = get("https://data.courts.ie/en/datasets", "courts_datasets_index.html")
slugs = sorted(set(re.findall(r'href="/en/datasets/([^"/]+)"', idx)))
courts_files, courts_objects = [], []
for s in slugs:
    page = get(f"https://data.courts.ie/en/datasets/{s}", f"courts_ds_{s}.html")
    for href in sorted(set(re.findall(r'href="(/files/[^"]+\.(?:csv|json|xlsx|xls))"',
                                      page))):
        courts_files.append(href)
        fn = "courts_" + href.strip("/").replace("/", "_")
        raw = get("https://data.courts.ie" + href, fn, binary=True)
        cols, labels = [], set()
        if href.endswith(".csv"):
            df = pd.read_csv(io.BytesIO(raw), low_memory=False,
                             encoding="utf-8", encoding_errors="replace")
            cols = [str(c) for c in df.columns]
            for c in df.columns:
                if df[c].dtype == object:
                    labels |= {str(x) for x in df[c].dropna().unique()[:5000]}
        elif href.endswith(".json"):
            try:
                j = json.loads(raw.decode("utf-8-sig", errors="replace"))
            except Exception:
                j = None
            rows = j if isinstance(j, list) else (j.get("data") if isinstance(j, dict) else None)
            if isinstance(rows, list) and rows and isinstance(rows[0], dict):
                cols = sorted({k for r in rows[:5000] for k in r})
                labels = {str(v) for r in rows[:5000] for v in r.values()
                          if isinstance(v, str)}
        courts_objects.append({"source": "data.courts.ie", "id": href,
                               "dims": cols, "labels": sorted(labels)[:20000]})

# ------------------------------------------------------ CSO PxStat catalogue -
col = json.loads(get("https://ws.cso.ie/public/api.restful/"
                     "PxStat.Data.Cube_API.ReadCollection", "cso_readcollection.json"))
cso_objects = []
for it in col["link"]["item"]:
    dims = [str(v.get("label", "")) for v in it["dimension"].values()]
    cso_objects.append({"source": "CSO PxStat", "id": it["extension"]["matrix"],
                        "dims": dims, "labels": [str(it.get("label", ""))]})


def enumerate_hits(objs, concept):
    hits = []
    for o in objs:
        geo = [x for x in o["dims"] + o["labels"] if GEO.search(x)]
        con = [x for x in o["dims"] + o["labels"] if concept.search(x)]
        if geo and con:
            hits.append({"source": o["source"], "id": o["id"],
                         "geo_match": geo[:3], "concept_match": con[:3]})
    return hits


ALL = courts_objects + cso_objects
real_hits = enumerate_hits(ALL, CON)
real_v = "OVERTURNED" if real_hits else "SURVIVES"

cf_hits = enumerate_hits(ALL, CON_CF)
cf_ids = {h["id"] for h in cf_hits}
cf_v = "OVERTURNED" if cf_hits else "SURVIVES"
cf_built = {"EBA02", "CIA02"} <= cf_ids

cbi = pd.read_csv(V.W / "data/raw/ireland/cbi_moa_open_data.csv",
                  low_memory=False, encoding="utf-8", encoding_errors="replace")
labels = set()
for c in cbi.columns:
    if cbi[c].dtype == object:
        labels |= {str(x) for x in cbi[c].dropna().unique()[:5000]}
ct_obj = [{"source": "CBI mortgage arrears open data", "id": "cbi_moa_open_data.csv",
           "dims": [str(c) for c in cbi.columns], "labels": sorted(labels)}]
ct_hits = enumerate_hits(ct_obj, CON)
ct_v = "OVERTURNED" if ct_hits else "SURVIVES"

V.write_part(AID, V.verdict_obj(
    AID, "C8",
    {"objects_enumerated": len(ALL),
     "courts_files": len(courts_objects), "cso_cubes": len(cso_objects),
     "hits": len(real_hits),
     "hit_ids": [h["id"] for h in real_hits]},
    THRESH, real_v, cf_v, ct_v,
    {"real_hits": real_hits,
     "control_false_n_hits": len(cf_hits),
     "control_false_found_EBA02_and_CIA02": bool(cf_built),
     "control_true_hits": ct_hits,
     "courts_dataset_slugs": slugs, "courts_files_enumerated": courts_files,
     "statistic_labels_not_fetched_per_cube": True},
    cf_built=bool(cf_built)))
