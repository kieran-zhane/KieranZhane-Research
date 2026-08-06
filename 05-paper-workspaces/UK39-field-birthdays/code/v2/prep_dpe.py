"""UK-39 v2 prep: France DPE population history by month, both generations.

Serves the French legs of A1, A3, A4 and A11 part 1.

Field sets are read from the ADEME data-fair schema endpoint for each dataset
(no hand-written list). Monthly populated counts come from one values_agg call
per field with an _exists_ filter, on the month of date_etablissement_dpe.
For A4 the same is repeated inside the modal value of type_batiment, which is
itself derived from a values_agg on that field.

Output: results/v2_prep_dpe.json
"""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
OUT = ROOT / "05-paper-workspaces/UK39-field-birthdays/results"
BASE = "https://data.ademe.fr/data-fair/api/v1/datasets"
DATE = "date_etablissement_dpe"
SPANS = {"dpe-france": ("2006-01-01", "2026-12-31"),
         "dpe03existant": ("2021-01-01", "2026-12-31"),
         "dpe02neuf": ("2021-01-01", "2026-12-31")}


def get_json(url, tries=5, timeout=120):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "UK39-v2"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2.0 * (i + 1))
    raise RuntimeError(f"failed: {url}: {last!r}")


def agg_month(dataset, qs, lo, hi):
    q = f"{DATE}:[{lo} TO {hi}]" + (f" AND {qs}" if qs else "")
    url = (f"{BASE}/{dataset}/values_agg?field={DATE}&interval=month"
           f"&agg_size=400&size=0&qs={urllib.parse.quote(q)}")
    d = get_json(url)
    return {a["value"][:7]: int(a["total"]) for a in d["aggs"] if a["total"] > 0}


def schema_fields(dataset):
    """Queryable fields, derived from the API schema listing: a field is
    queryable if the register has not disabled exact-value filtering on it
    (x-capabilities.index false), which is what _exists_ requires."""
    out, skipped = [], []
    for f in get_json(f"{BASE}/{dataset}/schema"):
        k = f["key"]
        if k.startswith("_"):
            continue
        if f.get("x-capabilities", {}).get("index") is False:
            skipped.append(k)
            continue
        out.append(k)
    SKIPPED[dataset] = skipped
    return out


SKIPPED = {}


t0 = time.time()
out = {"api": BASE, "spans": SPANS, "seed": 0}
fields = {ds: schema_fields(ds) for ds in SPANS}
out["schema_fields"] = fields
out["non_queryable_fields"] = SKIPPED
out["schema_sizes"] = {ds: len(v) for ds, v in fields.items()}
print("schema sizes", out["schema_sizes"], flush=True)

totals, popmon = {}, {}
for ds, (lo, hi) in SPANS.items():
    totals[ds] = agg_month(ds, None, lo, hi)
    pm, errs = {}, {}
    for i, f in enumerate(fields[ds]):
        try:
            pm[f] = agg_month(ds, f"_exists_:{f}", lo, hi)
        except RuntimeError as e:
            errs[f] = str(e)[:100]
        time.sleep(0.05)
    out.setdefault("query_errors", {})[ds] = errs
    popmon[ds] = pm
    print(f"[{ds}] {len(pm)} fields ({time.time()-t0:.0f}s)", flush=True)
out["totals_by_month"] = totals
out["populated_by_month"] = popmon

# modal type_batiment in the post-2021 existing-buildings register, derived
tb = get_json(f"{BASE}/dpe03existant/values_agg?field=type_batiment"
              f"&agg_size=50&size=0")
tb_counts = {a["value"]: int(a["total"]) for a in tb["aggs"]}
modal = max(tb_counts, key=tb_counts.get)
out["type_batiment_counts"] = tb_counts
out["modal_type_batiment"] = modal
print("modal type_batiment", modal, flush=True)

lo, hi = SPANS["dpe03existant"]
qs_mod = f'type_batiment:"{modal}"'
out["totals_by_month_modal"] = agg_month("dpe03existant", qs_mod, lo, hi)
pm = {}
for f in fields["dpe03existant"]:
    try:
        pm[f] = agg_month("dpe03existant", f"{qs_mod} AND _exists_:{f}", lo, hi)
    except RuntimeError as e:
        out.setdefault("query_errors_modal", {})[f] = str(e)[:100]
    time.sleep(0.05)
out["populated_by_month_modal"] = pm
print(f"modal-subpopulation matrix done ({time.time()-t0:.0f}s)", flush=True)

out["elapsed_s"] = round(time.time() - t0, 1)
with open(OUT / "v2_prep_dpe.json", "w") as f:
    json.dump(out, f)
print("DONE", out["elapsed_s"], flush=True)
