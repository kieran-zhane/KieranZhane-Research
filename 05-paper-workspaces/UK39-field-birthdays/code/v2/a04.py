"""A4 against C4. Confound: the silent births are composition or accretion.

Registered condition: k = surviving silent-birth candidates. OVERTURNED if
k <= 2; WEAKENED if k is 3 or 4; SURVIVES if k >= 5.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

CUTOFF_Q = "2021Q4"

_chron = json.loads((lib.RES / "schema_chronology.json").read_text())["chronology"]
_MON = {m: i + 1 for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august",
     "september", "october", "november", "december"])}


def _dates(text):
    import re
    out = []
    for w, y in re.findall(r"([A-Za-z]+)\s+((?:19|20)\d{2})", text):
        if w.lower() in _MON:
            out.append(f"{y}-{_MON[w.lower()]:02d}")
    for y, m in re.findall(r"((?:19|20)\d{2})-(0[1-9]|1[0-2])", text):
        out.append(f"{y}-{m}")
    return out


CHRON_MONTHS = sorted({d for e in _chron["fr_dpe"]["events"]
                       for d in _dates(e["event"])})


def quarter(month):
    y, m = int(month[:4]), int(month[5:7])
    return f"{y}Q{(m - 1) // 3 + 1}"


def q_first_month(q):
    y, i = int(q[:4]), int(q[5])
    return f"{y:04d}-{3 * (i - 1) + 1:02d}"


def to_quarters(pop_by_month, tot_by_month):
    qs = sorted({quarter(m) for m in tot_by_month})
    out = {}
    for q in qs:
        t = sum(v for m, v in tot_by_month.items() if quarter(m) == q)
        p = sum(v for m, v in pop_by_month.items() if quarter(m) == q)
        if t > 0:
            out[q] = p / t
    return out


def is_candidate(shares, quarters):
    pre = [q for q in quarters if q <= CUTOFF_Q]
    post = [q for q in quarters if q > CUTOFF_Q]
    if any(shares.get(q, 0.0) >= 0.005 for q in pre):
        return None
    run, start = 0, None
    for q in post:
        if shares.get(q, 0.0) >= 0.01:
            run += 1
            if run == 1:
                start = q
            if run >= 3:
                return start
        else:
            run, start = 0, None
    return None


def attack(raw, modal, quarters):
    """raw / modal: field -> {quarter: share}."""
    cands, survivors = {}, []
    for f, sh in raw.items():
        st = is_candidate(sh, quarters)
        if st is None:
            continue
        bm = q_first_month(st)
        if any(abs(lib.month_diff(bm, c)) <= 3 for c in CHRON_MONTHS):
            cands[f] = {"birth_quarter": st, "verdict": "documented_within_3_months"}
            continue
        st_mod = is_candidate(modal.get(f, {}), quarters)
        ok = st_mod is not None
        cands[f] = {"birth_quarter": st, "birth_quarter_in_modal": st_mod,
                    "survives_composition_control": ok}
        if ok:
            survivors.append(f)
    k = len(survivors)
    if k <= 2:
        v = lib.OVERTURNED
    elif k <= 4:
        v = lib.WEAKENED
    else:
        v = lib.SURVIVES
    return v, {"k": k, "survivors": survivors, "candidates": cands,
               "n_fields_screened": len(raw)}


# ------------------------------------------------------------------- controls
QS = [f"{y}Q{i}" for y in range(2021, 2027) for i in range(1, 5)][:22]
rng = np.random.default_rng(lib.SEED)


def synth(n_fields=200, births=0):
    raw, modal = {}, {}
    for i in range(n_fields):
        f = f"f{i:03d}"
        if i % 2 == 0:
            sh = {q: 0.6 if q >= "2021Q3" else 0.0 for q in QS}
        else:
            sh = {q: 0.001 for q in QS}
        raw[f], modal[f] = sh, dict(sh)
    for j in range(births):
        f = f"silent{j:02d}"
        sh = {q: (0.0 if q <= CUTOFF_Q else 0.4) for q in QS}
        raw[f], modal[f] = sh, dict(sh)
    return raw, modal


cf_v, cf_d = attack(*synth(births=0), QS)
ct_v, ct_d = attack(*synth(births=6), QS)

# ------------------------------------------------------------------ real data
dpe = json.loads((lib.RES / "v2_prep_dpe.json").read_text())
tot = dpe["totals_by_month"]["dpe03existant"]
tot_mod = dpe["totals_by_month_modal"]
raw = {f: to_quarters(v, tot) for f, v in dpe["populated_by_month"]["dpe03existant"].items()}
modal = {f: to_quarters(v, tot_mod) for f, v in dpe["populated_by_month_modal"].items()}
quarters = sorted({q for sh in raw.values() for q in sh})
real_v, real_d = attack(raw, modal, quarters)
real_d["modal_type_batiment"] = dpe["modal_type_batiment"]
real_d["non_queryable_fields_excluded"] = len(
    dpe.get("non_queryable_fields", {}).get("dpe03existant", []))
real_d["quarters"] = quarters
lib.report("A4", "C4", cf_v, ct_v, real_d, real_v,
           {"control_false": {k: cf_d[k] for k in ("k", "survivors", "n_fields_screened")},
            "control_true": {k: ct_d[k] for k in ("k", "survivors", "n_fields_screened")}})
