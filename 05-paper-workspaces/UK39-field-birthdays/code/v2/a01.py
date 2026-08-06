"""A1 against C1. Confound: the shift is the phenomenon, not the instrument.

Registered condition, per register: OVERTURNED if |D1_witness| >= 20.0 pp or
G < 40.0 pp; WEAKENED if 40.0 <= G < 55.0 with |D1_witness| < 20.0; SURVIVES if
G >= 55.0 and |D1_witness| < 20.0. C1 is OVERTURNED if any one of the three
registers is OVERTURNED, WEAKENED if any is WEAKENED and none OVERTURNED.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

EVENTS = {"certificate": "2014-12", "french": "2021-07", "dutch": "2021-01"}


def attack(panels):
    """panels: register -> (field series, witness series, event month)."""
    per = {}
    for reg, (fs, ws, ev) in panels.items():
        df = lib.d1(fs, ev)
        dw = lib.d1(ws, ev)
        g = abs(df["d1_pp"]) - abs(dw["d1_pp"])
        if abs(dw["d1_pp"]) >= 20.0 or g < 40.0:
            v = lib.OVERTURNED
        elif g < 55.0:
            v = lib.WEAKENED
        else:
            v = lib.SURVIVES
        per[reg] = {"D1_field_pp": df["d1_pp"], "D1_witness_pp": dw["d1_pp"],
                    "G_pp": round(g, 4), "verdict": v,
                    "field_window": df["window"], "n_pre": df["n_pre"],
                    "n_post": df["n_post"]}
    vs = [p["verdict"] for p in per.values()]
    overall = (lib.OVERTURNED if lib.OVERTURNED in vs
               else lib.WEAKENED if lib.WEAKENED in vs else lib.SURVIVES)
    return overall, {"per_register": per}


def synth(kind, seed=lib.SEED, n_months=120, n_rows=200_000, ev_i=60):
    rng = np.random.default_rng(seed)
    months = [lib.month_add("2010-01", i) for i in range(n_months)]
    ev = months[ev_i]
    phen = np.where(np.arange(n_months) < ev_i, 0.10, 0.85)
    if kind == "false":
        f_p = phen
        w_p = np.clip(phen + rng.normal(0, 0.005, n_months), 0, 1)
    else:
        f_p = np.where(np.arange(n_months) < ev_i, 0.0, 0.850)
        drift = np.linspace(0.0, -0.02, n_months)
        w_p = np.clip(0.820 + drift + rng.normal(0, 0.005, n_months), 0, 1)
    fs = {m: rng.binomial(n_rows, p) / n_rows for m, p in zip(months, f_p)}
    ws = {m: rng.binomial(n_rows, p) / n_rows for m, p in zip(months, w_p)}
    return {r: (fs, ws, ev) for r in EVENTS}


cf_v, cf_d = attack(synth("false"))
ct_v, ct_d = attack(synth("true"))

# ------------------------------------------------------------------ real data
epc = json.loads((lib.RES / "v2_prep_epc.json").read_text())
tot = epc["certificates_by_month"]
epc_field = {m: epc["mains_gas_flag_Y_by_month"][m] / tot[m] for m in epc["months"]}
epc_wit = {m: epc["witness_mainheat_by_month"][m] / tot[m] for m in epc["months"]}

nl = json.loads((lib.RES / "v2_prep_nl.json").read_text())
ntot = nl["certificates_by_month"]
nl_field = {m: nl["populated_by_month"]["Energiebehoefte"][m] / ntot[m]
            for m in nl["months"]}
nl_wit = {m: nl["populated_by_month"]["Energieklasse"][m] / ntot[m]
          for m in nl["months"]}

dpe = json.loads((lib.RES / "v2_prep_dpe.json").read_text())
DS = list(dpe["spans"])
fr_months = sorted({m for ds in DS for m in dpe["totals_by_month"][ds]})
fr_tot = {m: sum(dpe["totals_by_month"][ds].get(m, 0) for ds in DS)
          for m in fr_months}
fr_new = {m: sum(dpe["populated_by_month"][ds].get(
    "surface_habitable_logement", {}).get(m, 0) for ds in DS) for m in fr_months}
fr_old = {m: sum(dpe["populated_by_month"][ds].get(
    "surface_thermique_lot", {}).get(m, 0) for ds in DS) for m in fr_months}
fr_field = {m: fr_new[m] / fr_tot[m] for m in fr_months if fr_tot[m]}
fr_wit = {m: (fr_new[m] + fr_old[m]) / fr_tot[m] for m in fr_months if fr_tot[m]}

panels = {"certificate": (epc_field, epc_wit, EVENTS["certificate"]),
          "french": (fr_field, fr_wit, EVENTS["french"]),
          "dutch": (nl_field, nl_wit, EVENTS["dutch"])}
real_v, real_d = attack(panels)
real_d["definitions"] = {
    "certificate": "mains_gas_flag == 'Y' share; witness mainheat_description "
                   "matching r'mains\\s*gas|main\\s*gas'",
    "french": "surface_habitable_logement populated share pooled by exact name "
              "over dpe-france, dpe03existant, dpe02neuf; witness either name",
    "dutch": "Energiebehoefte populated share; witness Energieklasse populated share",
}
lib.report("A1", "C1", cf_v, ct_v, real_d, real_v,
           {"control_false": cf_d, "control_true": ct_d})
