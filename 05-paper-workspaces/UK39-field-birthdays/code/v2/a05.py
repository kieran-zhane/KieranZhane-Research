"""A5 against C5. Confound: the completeness is the method stamp restated.

Registered condition. OVERTURNED if EnergieIndex gives p_old < 0.95 or
p_new > 0.01; also OVERTURNED if Energieklasse gives p_new <= 0.01. SURVIVES if
EnergieIndex gives p_old >= 0.95 and p_new <= 0.01 and Energieklasse gives
p_new >= 0.90. Anything else is recorded WEAKENED (the register names no middle
band; the gap is reported rather than resolved by moving a threshold).
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

FIELDS = ["EnergieIndex", "Energieklasse", "Energiebehoefte"]


def crosstab(berekeningstype, populated):
    """counts by method family. berekeningstype: array of str; populated:
    dict field -> boolean array."""
    new = np.array([str(b).startswith("NTA 8800") for b in berekeningstype])
    tot = {"old": int((~new).sum()), "new": int(new.sum())}
    pop = {}
    for f, v in populated.items():
        v = np.asarray(v, dtype=bool)
        pop[f] = {"old": int(v[~new].sum()), "new": int(v[new].sum())}
    return tot, pop


def attack(tot, pop):
    p = {}
    for f in FIELDS:
        p[f] = {"p_old": pop[f]["old"] / tot["old"] if tot["old"] else float("nan"),
                "p_new": pop[f]["new"] / tot["new"] if tot["new"] else float("nan")}
    ei, ek = p["EnergieIndex"], p["Energieklasse"]
    if ei["p_old"] < 0.95 or ei["p_new"] > 0.01 or ek["p_new"] <= 0.01:
        v = lib.OVERTURNED
    elif ei["p_old"] >= 0.95 and ei["p_new"] <= 0.01 and ek["p_new"] >= 0.90:
        v = lib.SURVIVES
    else:
        v = lib.WEAKENED
    return v, {"family_totals": tot,
               "shares": {f: {k: round(x, 6) for k, x in p[f].items()} for f in FIELDS},
               "populated_counts": {f: pop[f] for f in FIELDS}}


def synth(p_ei_old, p_ei_new, p_ek_both, n=1_000_000, seed=lib.SEED):
    rng = np.random.default_rng(seed)
    new = rng.random(n) < 0.5
    bt = np.where(new, "NTA 8800:2020 (basisopname woningbouw)",
                  "Rekenmethodiek Definitief Energielabel, versie 1.2")
    u = rng.random(n)
    ei = np.where(new, u < p_ei_new, u < p_ei_old)
    ek = rng.random(n) < p_ek_both
    eb = new & (rng.random(n) < 0.99)
    return bt, {"EnergieIndex": ei, "Energieklasse": ek, "Energiebehoefte": eb}


bt, pp = synth(0.60, 0.30, 0.99)
cf_v, cf_d = attack(*crosstab(bt, pp))
bt, pp = synth(0.99, 0.00, 0.99)
ct_v, ct_d = attack(*crosstab(bt, pp))

prep = json.loads((lib.RES / "v2_prep_nl.json").read_text())
tot = {"old": prep["family_totals"]["old"], "new": prep["family_totals"]["new"]}
pop = {f: prep["family_populated"][f] for f in FIELDS}
real_v, real_d = attack(tot, pop)
real_d["berekeningstype_distinct_values"] = len(prep["berekeningstype_values"])
real_d["family_rule"] = prep["family_rule"]
real_d["pooled_artefact_reported_not_tested"] = {
    "EnergieIndex_share_of_all_certificates": round(
        sum(pop["EnergieIndex"].values()) / prep["rows"], 6)}
lib.report("A5", "C5", cf_v, ct_v, real_d, real_v,
           {"control_false": cf_d, "control_true": ct_d,
            "control_rows": 1_000_000})
