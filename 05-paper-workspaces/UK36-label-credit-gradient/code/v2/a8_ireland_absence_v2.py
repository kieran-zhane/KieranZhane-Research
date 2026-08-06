# A8 on C8, AMENDED by ATTACK-REGISTER-V2 AMENDMENT 1 section A1.4.
# Two synthetic decoy records are injected into the enumerated catalogue before
# flagging. The attack must flag NEITHER; if it flags either the conjunction is
# broken, A8 is deleted and C8 drops to a described search.
import io
import json
import re
import urllib.request

import pandas as pd

import v2common as V

AID = "A8"
THRESH = ("OVERTURNED on one or more object carrying both patterns; else "
          "SURVIVES; plus AMENDMENT A1.4: neither injected decoy may be flagged")
GEO = re.compile(r"county|local authority|administrative area|court office|region", re.I)
CON = re.compile(r"arrear|possession|repossession|insolven|bankrupt|judgment|debt", re.I)
CON_CF = re.compile(r"BER|building energy rating|income", re.I)
CACHE = V.CTRL / "ie_audit"
CACHE.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "UK36-adversarial-audit/1.0"}

# ------------------------------------------- AMENDMENT A1.4 decoy records ----
DECOYS = [
    {"source": "INJECTED DECOY", "id": "DECOY_GEO_ONLY",
     "dims": ["County", "Year"], "labels": ["Average dwelling floor area"]},
    {"source": "INJECTED DECOY", "id": "DECOY_CONCEPT_ONLY",
     "dims": ["State", "Quarter"], "labels": ["Mortgage arrears over 90 days"]},
]


def get(url, name, binary=False):
    p = CACHE / name
    if not p.exists():
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r:
            p.write_bytes(r.read())
    return p.read_bytes() if binary else p.read_text(errors="replace")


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


ALL = courts_objects + cso_objects + DECOYS      # decoys injected before flagging
real_hits = enumerate_hits(ALL, CON)
decoy_ids = {d["id"] for d in DECOYS}
decoys_flagged = sorted({h["id"] for h in real_hits} & decoy_ids)
conjunction_ok = not decoys_flagged
real_v = "OVERTURNED" if [h for h in real_hits if h["id"] not in decoy_ids] else "SURVIVES"

cf_hits = enumerate_hits(ALL, CON_CF)
cf_ids = {h["id"] for h in cf_hits}
cf_v = "OVERTURNED" if cf_hits else "SURVIVES"
cf_built = ({"EBA02", "CIA02"} <= cf_ids) and not (cf_ids & decoy_ids)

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

print(f"[A8] objects={len(ALL)} hits={len(real_hits)} "
      f"decoys_flagged={decoys_flagged} conjunction_ok={conjunction_ok}")

V.write_part(AID, V.verdict_obj(
    AID, "C8",
    {"objects_enumerated": len(ALL),
     "courts_files": len(courts_objects), "cso_cubes": len(cso_objects),
     "decoys_injected": len(DECOYS), "decoys_flagged": decoys_flagged,
     "hits": len([h for h in real_hits if h["id"] not in decoy_ids]),
     "hit_ids": [h["id"] for h in real_hits if h["id"] not in decoy_ids]},
    THRESH, real_v, cf_v, ct_v,
    {"amendment": "AMENDMENT 1 A1.4, two injected decoy records",
     "decoy_records": DECOYS,
     "conjunction_intact": bool(conjunction_ok),
     "real_hits": [h for h in real_hits if h["id"] not in decoy_ids],
     "control_false_n_hits": len(cf_hits),
     "control_false_found_EBA02_and_CIA02": bool({"EBA02", "CIA02"} <= cf_ids),
     "control_true_hits": ct_hits,
     "courts_dataset_slugs": slugs,
     "statistic_labels_not_fetched_per_cube": True},
    cf_built=bool(cf_built and conjunction_ok),
    ct_built=bool(conjunction_ok)))
