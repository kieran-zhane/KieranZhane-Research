# A11 on C10. Share of enumerated cells whose interval lies entirely above one.
# ATTACK-REGISTER-V2 AMENDMENT 1, section A11. Cells come from A9's enumerator,
# unchanged; the only new statistic is the share f.
import json

import numpy as np

import a9_enum as E
import v2common as V

AID = "A11"
THRESH = ("OVERTURNED if f >= 0.50 in England and Wales; WEAKENED if f in "
          "[0.35, 0.50) in England and Wales; SURVIVES if f < 0.35 in every "
          "country")
A9_NCELLS = {"england_wales": 168, "scotland": 128, "france": 120,
             "netherlands": 156}          # counts recorded by the A9 run
COUNTRIES = ["england_wales", "scotland", "france", "netherlands"]
EW = V.COUNTRIES["england_wales"]


def share(res):
    out = {}
    for c, r in res.items():
        n = len(r["cells"])
        k = sum(1 for v in r["cells"].values() if v["ci95"][0] > 1.000)
        out[c] = {"n_cells": n, "n_excluding_one": k,
                  "f": round(k / n, 4) if n else None}
    return out


def verdict(f):
    ew = f.get("england_wales", {}).get("f")
    if ew is not None and ew >= 0.50:
        return "OVERTURNED"
    if ew is not None and ew >= 0.35:
        return "WEAKENED"
    if all(v["f"] is not None and v["f"] < 0.35 for v in f.values()):
        return "SURVIVES"
    return "WEAKENED"          # residual: E&W below 0.35, another country above


real = {c: E.enumerate_country(c, V.load(c), V.COUNTRIES[c]["y"])
        for c in COUNTRIES}
f_real = share(real)
real_v = verdict(f_real)
cells_match = {c: (real[c]["n_cells"] == A9_NCELLS[c]) for c in COUNTRIES}
print("[A11] real f:", json.dumps(f_real), "cells match A9:", cells_match)


def synth(rr):
    ew = V.load("england_wales")
    r0 = V.year_effects(ew, EW["y"], EW["off"])
    x10 = ew[EW["expo"]].values * V.EXPO_MULT
    ew["y_syn"] = V.poisson_draw(
        ew[EW["off"]].values * r0 * np.exp(np.log(rr) * x10), V.rng())
    return ew


cf_d = synth(1.40)
cf_d.to_csv(V.CTRL / "a11_control_false_ew.csv", index=False)
cf = {"england_wales": E.enumerate_country("england_wales", cf_d, "y_syn")}
f_cf = share(cf)
cf_v = verdict(f_cf)

ct_d = synth(1.00)
ct_d.to_csv(V.CTRL / "a11_control_true_ew.csv", index=False)
ct = {"england_wales": E.enumerate_country("england_wales", ct_d, "y_syn")}
f_ct = share(ct)
ct_v = verdict(f_ct)

cf_built = f_cf["england_wales"]["f"] > 0.90
ct_built = f_ct["england_wales"]["f"] < 0.10


def cell_list(res):
    return {c: sorted([{"cell": list(k), "rr": round(v["rr"], 4),
                        "ci95": [round(x, 4) for x in v["ci95"]],
                        "excludes_one": bool(v["ci95"][0] > 1.000)}
                       for k, v in r["cells"].items()],
                      key=lambda d: d["rr"])
            for c, r in res.items()}


V.write_part(AID, V.verdict_obj(
    AID, "C10", f_real, THRESH, real_v, cf_v, ct_v,
    {"amendment": "AMENDMENT 1 A11, new claim C10",
     "cell_counts_match_A9": cells_match,
     "control_false_f": f_cf, "control_false_requires_f_above_0.90": cf_built,
     "control_true_f": f_ct, "control_true_requires_f_below_0.10": ct_built,
     "cells": cell_list(real)},
    cf_built=bool(cf_built), ct_built=bool(ct_built)))
