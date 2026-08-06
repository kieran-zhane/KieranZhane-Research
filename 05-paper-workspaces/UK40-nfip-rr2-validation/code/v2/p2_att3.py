"""A3, attacking C3: does neither tariff rank attritional loss?

Register A3. Programmatic factorial over the dimensions the pipeline varies:
geography x cell minimum x premium normalisation x loss year. Attritional
claims are those with a null or blank floodEvent. Report AUC_max, the winning
cell, and the number of loss years in which the factorial maximum reaches 0.70.
OVERTURNED if AUC_max >= 0.70 in two or more loss years; WEAKENED if in exactly
one, or if AUC_max >= 0.65 in three or more. Otherwise SURVIVES.
Controls run first.
"""

import itertools
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p2lib as L  # noqa: E402

SEED = 0
# dimensions the pipeline varies, read off code/03_g1_panel.py (KEY vs KEYB
# geography, calibration leg years), code/g2lib.py (MIN_POL) and
# code/05_g2_attack.py (the min-10 / min-50 sensitivity rows)
DIMS = {"geo": ["tract", "bg"], "min_pol": [5, 10, 20, 50],
        "score": ["rate", "prem", "bldrate", "resid"],
        "year": [2022, 2023, 2024, 2025]}


def panels(pol, clm, mode="real", rng=None):
    """One panel per (geography, loss year) on the core-state calibration leg,
    carrying all four premium normalisations."""
    out = {}
    for geo, y in itertools.product(DIMS["geo"], DIMS["year"]):
        wa = pd.Timestamp(f"{y}-01-01")
        wb = pd.Timestamp(f"{y + 1}-01-01")
        book = pol[pol["state"].isin(L.CORE)
                   & (pol["eff"] >= pd.Timestamp(f"{y - 1}-01-01"))
                   & (pol["eff"] < wb)]
        c = clm[clm["state"].isin(L.CORE) & clm["attritional"]]
        g = L.cell_panel(book, c, geo, wa, wb)
        out[(geo, y)] = g
    return out


def run(P, score_mode="real", rng=None):
    """Maximum attritional AUC over the factorial, per loss year."""
    rows = []
    for geo, y in itertools.product(DIMS["geo"], DIMS["year"]):
        g = P[(geo, y)]
        for mn, sc in itertools.product(DIMS["min_pol"], DIMS["score"]):
            d = g[(g["n_pol"] >= mn) & (g["regime"] == "RR2")]
            if len(d) < 20:
                continue
            expo = d["expo"].to_numpy(float)
            pos = d["clm_n"].to_numpy(float)
            if pos.sum() < 1:
                continue
            key = {"rate": "s_rate", "prem": "s_prem", "bldrate": "s_bldrate",
                   "resid": "s_resid"}[sc]
            s = d[key].to_numpy(float)
            if score_mode == "outcome":
                sig = pos / np.maximum(expo, 1e-9)
                s = sig + rng.normal(0, sig.std() if sig.std() > 0 else 1.0,
                                     len(sig))
            elif score_mode == "noise":
                s = rng.random(len(d))
            ok = np.isfinite(s)
            if ok.sum() < 20:
                continue
            u, code = np.unique(s[ok], return_inverse=True)
            a = L.auc_codes(code, pos[ok], expo[ok], len(u))
            rows.append({"geo": geo, "year": y, "min_pol": mn, "score": sc,
                         "auc": a, "cells": int(ok.sum()),
                         "attritional_claims": float(pos[ok].sum())})
    df = pd.DataFrame(rows)
    per_year = {}
    for y in DIMS["year"]:
        d = df[(df["year"] == y) & np.isfinite(df["auc"])]
        if not len(d):
            continue
        i = d["auc"].idxmax()
        per_year[y] = {"auc_max": float(d.loc[i, "auc"]),
                       "cell": f"{d.loc[i, 'geo']}/min{d.loc[i, 'min_pol']}/"
                               f"{d.loc[i, 'score']}",
                       "cells": int(d.loc[i, "cells"]),
                       "attritional_claims": float(d.loc[i,
                                                         "attritional_claims"])}
    n70 = sum(1 for v in per_year.values() if v["auc_max"] >= 0.70)
    n65 = sum(1 for v in per_year.values() if v["auc_max"] >= 0.65)
    verdict = ("OVERTURNED" if n70 >= 2
               else ("WEAKENED" if (n70 == 1 or n65 >= 3) else "SURVIVES"))
    return {"per_year": per_year, "n_years_ge_070": n70,
            "n_years_ge_065": n65, "n_cells_evaluated": int(len(df)),
            "verdict": verdict}


def main():
    print("=" * 74)
    print("A3 on C3  -  controls first")
    print("=" * 74)
    pol, clm = L.load()
    P = panels(pol, clm)
    n = len(DIMS["geo"]) * len(DIMS["min_pol"]) * len(DIMS["score"]) * len(
        DIMS["year"])
    print(f"  factorial: {n} cells "
          f"({' x '.join(f'{k}:{len(v)}' for k, v in DIMS.items())})")
    res = {"attack": "A3", "claim": "C3", "factorial_cells": n, "dims": DIMS}
    cf = run(P, "outcome", np.random.default_rng(SEED))
    print("  CLAIM-FALSE control (outcome + noise, SNR 1): "
          + " ".join(f"{y}:{v['auc_max']:.3f}"
                     for y, v in cf["per_year"].items())
          + f" -> {cf['verdict']}")
    ct = run(P, "noise", np.random.default_rng(SEED))
    print("  CLAIM-TRUE  control (uniform noise score):    "
          + " ".join(f"{y}:{v['auc_max']:.3f}"
                     for y, v in ct["per_year"].items())
          + f" -> {ct['verdict']}")
    res["control_false"], res["control_true"] = cf, ct
    ok = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    res["admissible"] = bool(ok)
    if not ok:
        res["verdict"] = "INADMISSIBLE"
        print("\n  ADMISSIBILITY FAILED - real data not touched.")
    else:
        r = run(P, "real")
        res["real"] = r
        res["verdict"] = r["verdict"]
        print("\n  REAL: " + "  ".join(
            f"{y}: AUC_max={v['auc_max']:.4f} @ {v['cell']} "
            f"({v['attritional_claims']:.0f} attritional claims)"
            for y, v in r["per_year"].items()))
        print(f"  years >= 0.70: {r['n_years_ge_070']}; "
              f">= 0.65: {r['n_years_ge_065']} -> {r['verdict']}")
    (L.RESULTS / "v2p2_att3.json").write_text(
        json.dumps(res, indent=2, default=float))
    return res


if __name__ == "__main__":
    main()
