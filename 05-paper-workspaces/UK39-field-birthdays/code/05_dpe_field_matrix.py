"""UK-39 G1: France DPE full-register field x calendar-year population matrices.

Via the ADEME data-fair aggregation API (full-register aggregations, no
sampling, no bulk download), for both generations of the housing register:

1. For EVERY schema field of dpe-france (old register, 22 fields) and
   dpe03existant (new register, 230 fields): populated records by calendar
   year of date_etablissement_dpe, one values_agg call per field with an
   _exists_ filter. This is the per-field x year population matrix.
2. The pre-named G2 demonstration series, monthly 2013-01..2026-06: the naive
   pooled share of certificates carrying surface_habitable_logement (the new
   register's habitable floor area field; absent by name from the old
   register, whose floor-area field is surface_thermique_lot). Naive pooling
   by exact field name manufactures a 0 -> ~1 jump at 2021-07. Witness: share
   carrying a floor-area field under EITHER name, which should be near 1
   throughout.
3. Backfill probe (G2 attack 2): the old register's geocoding fields
   (latitude, longitude, geo_adresse) by year. A flat populated share across
   lodgement years is publication-time enrichment, the DPE analogue of the
   EPC UPRN backfill.

Field names are French; a translation mapping for every field used in the
paper is recorded in the output. Deterministic given the frozen register
copies (old register frozen since 2022-12; new register accretes new months
only). Output: results/dpe_field_matrix.json
"""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
OUT = ROOT / "05-paper-workspaces/UK39-field-birthdays/results"
BASE = "https://data.ademe.fr/data-fair/api/v1/datasets"
RETRIEVED = "2026-07-24"
DATE = "date_etablissement_dpe"

TRANSLATIONS = {
    "date_etablissement_dpe": "date the certificate was established",
    "surface_habitable_logement": "habitable floor area of the dwelling (m2)",
    "surface_thermique_lot": "thermal (heated) floor area of the lot (m2)",
    "numero_dpe": "certificate number",
    "etiquette_dpe": "energy label class",
    "etiquette_ges": "greenhouse-gas label class",
    "classe_consommation_energie": "energy consumption class (old register)",
    "consommation_energie": "energy consumption (old register)",
    "annee_construction": "construction year",
    "geo_adresse": "geocoded address",
    "latitude": "latitude", "longitude": "longitude",
    "nom_methode_dpe": "name of the DPE calculation method",
    "version_methode_dpe": "version of the DPE calculation method",
    "modele_dpe": "DPE model", "version_dpe": "DPE version",
    "numero_dpe_remplace": "number of the certificate replaced",
    "date_reception_dpe": "date the certificate was received",
    "date_visite_diagnostiqueur": "date of the assessor's visit",
    "periode_construction": "construction period",
    "type_batiment": "building type",
}


def get_json(url: str, tries: int = 4, timeout: int = 90):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "UK39-G1"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"failed after {tries} tries: {url}: {last!r}")


def agg(dataset: str, interval: str, qs: str | None, lo: str, hi: str) -> dict:
    q = f"{DATE}:[{lo} TO {hi}]" + (f" AND {qs}" if qs else "")
    url = (f"{BASE}/{dataset}/values_agg?field={DATE}&interval={interval}"
           f"&agg_size=400&size=0&qs={urllib.parse.quote(q)}")
    d = get_json(url)
    klen = 4 if interval == "year" else 7
    return {a["value"][:klen]: int(a["total"]) for a in d["aggs"]
            if a["total"] > 0}


def schema_fields(dataset: str) -> list[str]:
    return [f["key"] for f in get_json(f"{BASE}/{dataset}/schema")]


t0 = time.time()
out = {"api": BASE, "retrieved": RETRIEVED,
       "translation_mapping": TRANSLATIONS}

# 1. per-field x year matrices, both generations
matrices = {}
for ds, lo, hi in (("dpe-france", "2006-01-01", "2026-12-31"),
                   ("dpe03existant", "2021-01-01", "2026-12-31")):
    fields = schema_fields(ds)
    tot = agg(ds, "year", None, lo, hi)
    mat = {}
    for fld in fields:
        try:
            mat[fld] = agg(ds, "year", f"_exists_:{fld}", lo, hi)
        except RuntimeError as e:
            mat[fld] = {"error": str(e)[:120]}
        time.sleep(0.05)
    matrices[ds] = {"n_fields": len(fields), "total_by_year": tot,
                    "populated_by_year": mat}
    print(f"[{ds}] {len(fields)} fields matrixed ({time.time()-t0:.0f}s)",
          flush=True)
out["matrices"] = matrices

# 2. monthly demonstration series (pooled generations incl. dpe02neuf totals)
monthly = {}
for ds, lo, hi in (("dpe-france", "2013-01-01", "2026-12-31"),
                   ("dpe03existant", "2021-01-01", "2026-12-31"),
                   ("dpe02neuf", "2021-01-01", "2026-12-31")):
    monthly[ds] = {"total": agg(ds, "month", None, lo, hi)}
    time.sleep(0.05)
monthly["dpe-france"]["surface_thermique_lot"] = agg(
    "dpe-france", "month", "_exists_:surface_thermique_lot",
    "2013-01-01", "2026-12-31")
monthly["dpe03existant"]["surface_habitable_logement"] = agg(
    "dpe03existant", "month", "_exists_:surface_habitable_logement",
    "2021-01-01", "2026-12-31")
monthly["dpe02neuf"]["surface_habitable_logement"] = agg(
    "dpe02neuf", "month", "_exists_:surface_habitable_logement",
    "2021-01-01", "2026-12-31")
out["monthly_demo"] = {
    "definition": {
        "naive_surface_share": "records with surface_habitable_logement "
            "present over all records, generations pooled by month of "
            "date_etablissement_dpe (exact-name pooling, the naive read)",
        "witness_any_area_share": "records with surface_thermique_lot (old) "
            "or surface_habitable_logement (new) present over all records",
    },
    "series": monthly,
}
print(f"monthly demo done ({time.time()-t0:.0f}s)", flush=True)

# 3. backfill probe on the old register's geocoding fields
probe = {}
for fld in ("latitude", "longitude", "geo_adresse"):
    probe[fld] = matrices["dpe-france"]["populated_by_year"].get(fld, {})
out["backfill_probe_old_register_geo"] = {
    "fields": probe,
    "note": "flat populated share across lodgement years = publication-time "
            "geocoding enrichment (the DPE analogue of the EPC UPRN backfill)",
}

out["elapsed_s"] = round(time.time() - t0, 1)
with open(OUT / "dpe_field_matrix.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"DONE in {out['elapsed_s']}s -> results/dpe_field_matrix.json")
