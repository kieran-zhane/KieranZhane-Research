"""A7 against C7. Confound: the permutation p is not degenerate after all.

Registered condition: r = F_observed / F_sorted. OVERTURNED if r < 0.99 for any
of the three step-from-zero registers (certificate, French, Dutch); SURVIVES if
r >= 0.999 for all three. The mortgage-performance register is reported
separately and does not enter the verdict.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402


def ratio(series_months, values):
    y = np.asarray(values, float)
    f_obs, k_obs = lib.supf(y)
    ys = np.sort(y)
    f_srt, k_srt = lib.supf(ys)
    r = f_obs / f_srt if f_srt > 0 else float("nan")
    return {"sup_F_observed": round(float(f_obs), 3),
            "sup_F_sorted": round(float(f_srt), 3),
            "r": round(float(r), 6),
            "argmax_observed": series_months[k_obs] if k_obs is not None else None,
            "argmax_sorted_index": int(k_srt) if k_srt is not None else None,
            "n": len(y)}


def attack(three, extra=None):
    """three: register -> (months, values) for the step-from-zero registers."""
    res = {k: ratio(*v) for k, v in three.items()}
    rs = [res[k]["r"] for k in res]
    if any(r < 0.99 or not np.isfinite(r) for r in rs):
        v = lib.OVERTURNED
    elif all(r >= 0.999 for r in rs):
        v = lib.SURVIVES
    else:
        v = lib.WEAKENED
    out = {"step_registers": res}
    if extra:
        out["reported_separately"] = {k: ratio(*v2) for k, v2 in extra.items()}
    return v, out


# ------------------------------------------------------------------- controls
rng = np.random.default_rng(lib.SEED)
cf = {}
for i, name in enumerate(["certificate", "french", "dutch"]):
    n = 120
    e = rng.normal(0, 1, n)
    y = np.zeros(n)
    for t in range(1, n):
        y[t] = 0.8 * y[t - 1] + e[t]
    resid_sd = float(np.std(y[1:] - 0.8 * y[:-1]))
    y = y + np.where(np.arange(n) >= 60, 2.0 * resid_sd, 0.0)
    cf[name] = ([lib.month_add("2010-01", t) for t in range(n)], y)
cf_v, cf_d = attack(cf)

ct = {}
for name in ["certificate", "french", "dutch"]:
    n = 120
    y = np.where(np.arange(n) >= 60, 1.0, 0.0)
    ct[name] = ([lib.month_add("2010-01", t) for t in range(n)], y)
ct_v, ct_d = attack(ct)

# ------------------------------------------------------------------ real data
epc = json.loads((lib.RES / "v2_prep_epc.json").read_text())
tot = epc["certificates_by_month"]
epc_m = epc["months"]
epc_y = [epc["mains_gas_flag_Y_by_month"][m] / tot[m] for m in epc_m]

nl = json.loads((lib.RES / "v2_prep_nl.json").read_text())
nl_m = nl["months"]
nl_y = [nl["populated_by_month"]["Energiebehoefte"][m] / nl["certificates_by_month"][m]
        for m in nl_m]

dpe = json.loads((lib.RES / "v2_prep_dpe.json").read_text())
DS = list(dpe["spans"])
fr_m = sorted({m for ds in DS for m in dpe["totals_by_month"][ds]})
fr_t = {m: sum(dpe["totals_by_month"][ds].get(m, 0) for ds in DS) for m in fr_m}
fr_n = {m: sum(dpe["populated_by_month"][ds].get("surface_habitable_logement", {}).get(m, 0)
               for ds in DS) for m in fr_m}
fr_m = [m for m in fr_m if fr_t[m]]
fr_y = [fr_n[m] / fr_t[m] for m in fr_m]

fm = json.loads((lib.RES / "freddie_monthly.json").read_text())["monthly"]
fmo = sorted(fm["total"])
fr_assist = [fm["assist_active"][m] / fm["total"][m] for m in fmo]

real_v, real_d = attack(
    {"certificate": (epc_m, epc_y), "french": (fr_m, fr_y), "dutch": (nl_m, nl_y)},
    extra={"mortgage_performance": (fmo, fr_assist)})
real_d["series_spans"] = {"certificate": [epc_m[0], epc_m[-1]],
                          "french": [fr_m[0], fr_m[-1]],
                          "dutch": [nl_m[0], nl_m[-1]],
                          "mortgage_performance": [fmo[0], fmo[-1]]}
lib.report("A7", "C7", cf_v, ct_v, real_d, real_v,
           {"control_false": cf_d, "control_true": ct_d})
