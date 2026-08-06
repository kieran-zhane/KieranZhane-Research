"""A11 against C11. Confound: the union is a false repair, different constructs.

Registered condition: OVERTURNED if |D1_union| > 5.0 pp or rel_med > 0.15;
WEAKENED if |D1_union| <= 5.0 and 0.10 < rel_med <= 0.15; SURVIVES if
|D1_union| <= 5.0 and rel_med <= 0.10.
"""
import calendar
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

BASE = "https://data.ademe.fr/data-fair/api/v1/datasets"
DATE = "date_etablissement_dpe"
MONTHS = ["2021-06", "2021-07", "2021-08", "2021-09", "2021-10"]
EVENT = "2021-07"
CAP = 400_000


def get_json(url, tries=5, timeout=180):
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


def fetch_values(dataset, field, month):
    y, m = int(month[:4]), int(month[5:7])
    last = calendar.monthrange(y, m)[1]
    q = f"{DATE}:[{month}-01 TO {month}-{last:02d}] AND _exists_:{field}"
    url = (f"{BASE}/{dataset}/lines?select={field}&size=10000"
           f"&qs={urllib.parse.quote(q)}")
    vals = []
    while url and len(vals) < CAP:
        d = get_json(url)
        for r in d.get("results", []):
            v = r.get(field)
            if v is not None:
                vals.append(float(v))
        url = d.get("next")
    return np.array(vals)


def attack(union_series, med_old, med_new):
    d1u = lib.d1(union_series, EVENT)
    rels = {}
    for m in MONTHS:
        a, b = med_old.get(m), med_new.get(m)
        if a is None or b is None or not np.isfinite(a) or a == 0:
            continue
        rels[m] = abs(b - a) / a
    rel_med = max(rels.values()) if rels else float("nan")
    if abs(d1u["d1_pp"]) > 5.0 or not np.isfinite(rel_med) or rel_med > 0.15:
        v = lib.OVERTURNED
    elif rel_med > 0.10:
        v = lib.WEAKENED
    else:
        v = lib.SURVIVES
    return v, {"D1_union": d1u, "rel_med": None if not np.isfinite(rel_med)
               else round(float(rel_med), 5),
               "relative_median_difference_by_month":
                   {k: round(float(x), 5) for k, x in rels.items()},
               "median_old": {k: (None if v2 is None else round(float(v2), 3))
                              for k, v2 in med_old.items()},
               "median_new": {k: (None if v2 is None else round(float(v2), 3))
                              for k, v2 in med_new.items()}}


# ------------------------------------------------------------------ real data
dpe = json.loads((lib.RES / "v2_prep_dpe.json").read_text())
DS = list(dpe["spans"])
months = sorted({m for ds in DS for m in dpe["totals_by_month"][ds]})
tot = {m: sum(dpe["totals_by_month"][ds].get(m, 0) for ds in DS) for m in months}
new = {m: sum(dpe["populated_by_month"][ds].get("surface_habitable_logement", {}).get(m, 0)
              for ds in DS) for m in months}
old = {m: sum(dpe["populated_by_month"][ds].get("surface_thermique_lot", {}).get(m, 0)
              for ds in DS) for m in months}
union = {m: (new[m] + old[m]) / tot[m] for m in months if tot[m]}

vals_new = {m: fetch_values("dpe03existant", "surface_habitable_logement", m)
            for m in MONTHS}
vals_old = {m: fetch_values("dpe-france", "surface_thermique_lot", m)
            for m in MONTHS}
vals_hsp = {m: fetch_values("dpe03existant", "hauteur_sous_plafond", m)
            for m in MONTHS}
med = lambda a: (float(np.median(a)) if len(a) else None)
med_old = {m: med(vals_old[m]) for m in MONTHS}
med_new = {m: med(vals_new[m]) for m in MONTHS}

# CONTROL-FALSE: ceiling height standing in for floor area in part 2.
cf_v, cf_d = attack(union, med_old, {m: med(vals_hsp[m]) for m in MONTHS})

# CONTROL-TRUE: the new field against itself on a random half-split at SEED 0,
# and a synthetic union in which the two names are one field renamed at the seam.
rng = np.random.default_rng(lib.SEED)
ct_a, ct_b = {}, {}
for m in MONTHS:
    a = vals_new[m]
    if len(a) < 2:
        ct_a[m], ct_b[m] = None, None
        continue
    p = rng.permutation(len(a))
    h = len(a) // 2
    ct_a[m], ct_b[m] = med(a[p[:h]]), med(a[p[h:]])
synth_union = {m: 0.97 for m in months}
ct_v, ct_d = attack(synth_union, ct_a, ct_b)

real_v, real_d = attack(union, med_old, med_new)
real_d["n_values_old"] = {m: int(len(vals_old[m])) for m in MONTHS}
real_d["n_values_new"] = {m: int(len(vals_new[m])) for m in MONTHS}
lib.report("A11", "C11", cf_v, ct_v, real_d, real_v,
           {"control_false": {k: cf_d[k] for k in
                              ("rel_med", "relative_median_difference_by_month")},
            "control_true": {k: ct_d[k] for k in
                             ("rel_med", "relative_median_difference_by_month")},
            "control_true_D1_union": ct_d["D1_union"]["d1_pp"]})
