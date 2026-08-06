"""A12 against C12. Confound: the lifecycle label is a hand-coded judgement.

Registered condition: j = size of the symmetric difference between the derived
lifecycle_mechanical set and the paper's coded set. OVERTURNED if j >= 5;
WEAKENED if 2 <= j <= 4; SURVIVES if j <= 1.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402


def mcode(yyyymm):
    y, m = divmod(int(yyyymm), 100)
    return (y - 1999) * 12 + (m - 1)


def iqr(v):
    if len(v) < 2:
        return 0.0
    return float(np.percentile(v, 75) - np.percentile(v, 25))


def classify(first_by_vintage, orig_m, fields):
    """first_by_vintage: vintage -> field -> first month code or None."""
    out = {}
    for f in fields:
        ages, cals = [], []
        for vk, d in first_by_vintage.items():
            fm = d.get(f)
            if fm is None:
                continue
            cals.append(fm)
            ages.append(fm - orig_m[vk])
        if len(cals) < 4:
            out[f] = {"class": "insufficient", "iqr_age": None, "iqr_cal": None,
                      "n_vintages": len(cals)}
            continue
        ia, ic = iqr(ages), iqr(cals)
        if ia <= 6 and ic >= 24:
            c = "lifecycle_mechanical"
        elif ic <= 6 and ia >= 24:
            c = "calendar_event"
        else:
            c = "ambiguous"
        out[f] = {"class": c, "iqr_age": round(ia, 2), "iqr_cal": round(ic, 2),
                  "n_vintages": len(cals)}
    return out


def attack(first_by_vintage, orig_m, fields, coded_set):
    cls = classify(first_by_vintage, orig_m, fields)
    derived = {f for f, d in cls.items() if d["class"] == "lifecycle_mechanical"}
    coded = set(coded_set)
    sym = derived ^ coded
    j = len(sym)
    if j >= 5:
        v = lib.OVERTURNED
    elif j >= 2:
        v = lib.WEAKENED
    else:
        v = lib.SURVIVES
    return v, {"j": j, "derived_set": sorted(derived), "coded_set": sorted(coded),
               "symmetric_difference": sorted(sym), "per_field": cls}


# ------------------------------------------------------------------- controls
def synth(n_age=14, n_cal=18):
    rng = np.random.default_rng(lib.SEED)
    vint = {f"{y}Q3": mcode(y * 100 + 7) for y in range(1999, 2026)}
    fields = [f"age_{i:02d}" for i in range(n_age)] + [f"cal_{i:02d}" for i in range(n_cal)]
    fb = {}
    for vk, om in vint.items():
        d = {}
        for i in range(n_age):
            d[f"age_{i:02d}"] = om + 60 + int(rng.integers(0, 3))
        for i in range(n_cal):
            d[f"cal_{i:02d}"] = max(om, mcode(201401)) + int(rng.integers(0, 2))
        fb[vk] = d
    return fb, vint, fields


fb, vint, fields = synth()
cf_v, cf_d = attack(fb, vint, fields, [f"cal_{i:02d}" for i in range(14)])
ct_v, ct_d = attack(fb, vint, fields, [f"age_{i:02d}" for i in range(14)])
print("controls:", cf_v, "j=", cf_d["j"], "|", ct_v, "j=", ct_d["j"], flush=True)

# ------------------------------------------------------------------ real data
prep = json.loads((lib.RES / "v2_prep_freddie.json").read_text())
cols = prep["fields"]
orig_m, fb = {}, {}
for k, fm in prep["first_populated_month_by_vintage"].items():
    y, q = int(k[:4]), int(k[5])
    orig_m[k] = mcode(y * 100 + (q - 1) * 3 + 1)
    fb[k] = {c: (mcode(v) if v else None) for c, v in fm.items()}

chron = json.loads((lib.RES / "schema_chronology.json").read_text())
entry = next(c for c in chron["classification"]
             if c.get("class") == "lifecycle_mechanical")
named = [c for c in cols if re.search(r"\b" + re.escape(c) + r"\b", entry["field"])]
lo, hi = entry["population_birth"].split("-")
kin = []
for c in cols:
    yrs = [v // 100 for k, v in
           ((k, int(prep["first_populated_month_by_vintage"][k][c]))
            for k in prep["first_populated_month_by_vintage"]
            if prep["first_populated_month_by_vintage"][k][c])]
    pooled_first = min(yrs) if yrs else None
    if pooled_first is not None and int(lo) <= pooled_first <= int(hi):
        kin.append(c)
coded = sorted(set(named) | set(kin))
real_v, real_d = attack(fb, orig_m, cols, coded)
real_d["coded_set_named_verbatim"] = named
real_d["coded_set_kin_by_population_birth"] = kin
real_d["coded_set_source"] = entry["field"][:120]
real_d["n_vintages"] = len(fb)
lib.report("A12", "C12", cf_v, ct_v, real_d, real_v,
           {"control_false": {k: cf_d[k] for k in ("j", "derived_set", "coded_set")},
            "control_true": {k: ct_d[k] for k in ("j", "derived_set", "coded_set")}})
