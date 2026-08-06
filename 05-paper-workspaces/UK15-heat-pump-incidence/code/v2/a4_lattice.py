#!/usr/bin/env python3
"""A4. The least favourable cut, enumerated instead of listed.

The covariate pool is read from the lsoa_analysis_plus schema at run time; the
lattice is every non-empty subset subject to the register's two mechanical
rules (gas_share2 only with gas_share; lad19cd as an absorbed LA-dummy block).

PRIMARY: OVERTURNED if lattice_max (max over L of C_value*) > +0.0479;
WEAKENED if in (+0.0350, +0.0479]; SURVIVES if <= +0.0350.
SECONDARY (attribution): OVERTURNED if C_value* on lad19cd alone <= +0.0479;
WEAKENED on attribution if C_value* on rural_share alone <= +0.0479.
Controls: WORLD-PRICE must OVERTURN; WORLD-GAS must SURVIVE.
"""
from __future__ import annotations

import json
import time

import numpy as np

from v2common import (RES, covariate_lattice, covariate_pool, load_frame,
                      make_world, standardised_index, verdict)

SURV, OVER = 0.0350, 0.0479


def run(f, lattice, want_imd: bool = False) -> dict:
    dv = f[f["median_price"].notna()].copy()
    rows = []
    for covs in lattice:
        r = standardised_index(dv, "installs", "households", "median_price",
                               covs)
        rows.append((r["C"], covs, r["lsoas"]))
    rows.sort(key=lambda t: -t[0])
    lat_max = rows[0][0]
    out = {"n_specifications": len(rows),
           "lattice_max": lat_max,
           "argmax": list(rows[0][1]), "argmax_lsoas": rows[0][2],
           "top10": [{"C": c, "covariates": list(s)} for c, s, _ in rows[:10]],
           "bottom5": [{"C": c, "covariates": list(s)} for c, s, _ in rows[-5:]],
           "verdict": verdict(lat_max, SURV, OVER)}
    ref = {}
    for nm in [("lad19cd",), ("rural_share",), ("gas_share",)]:
        ref["+".join(nm)] = standardised_index(
            dv, "installs", "households", "median_price", nm)["C"]
    out["reference_rows"] = ref
    out["secondary_attribution"] = {
        "lad19cd_alone": ref["lad19cd"],
        "verdict_attribution": ("OVERTURNED" if ref["lad19cd"] <= OVER
                                else "SURVIVES"),
        "rural_share_alone": ref["rural_share"],
        "verdict_rural_only": ("WEAKENED" if ref["rural_share"] <= OVER
                               else "SURVIVES"),
    }
    if want_imd:
        ir = []
        for covs in lattice:
            ir.append((standardised_index(f, "installs", "households",
                                          "imd_rank", covs)["C"], covs))
        ir.sort(key=lambda t: t[0])
        out["imd_lattice_min"] = ir[0][0]
        out["imd_argmin"] = list(ir[0][1])
        out["imd_lattice_max"] = ir[-1][0]
        out["imd_argmax"] = list(ir[-1][1])
    return out


def main() -> dict:
    f = load_frame()
    pool = covariate_pool()
    lattice = covariate_lattice(pool)
    print(f"  pool (from schema): {pool}")
    print(f"  lattice size: {len(lattice)}")
    out = {"attack": "A4", "pool": pool, "lattice_size": len(lattice),
           "thresholds": {"surv_le": SURV, "over_gt": OVER}}

    for tag, world, want in [("control_claim_false", "WORLD-PRICE",
                              "OVERTURNED"),
                             ("control_claim_true", "WORLD-GAS", "SURVIVES")]:
        t0 = time.time()
        w = make_world(world, f)
        r = run(w["frame"], lattice)
        out[tag] = {"world": world, "want": want,
                    "pop_C_value": w["pop_C_value"], **r}
        print(f"  CONTROL {world:12s} popCval={w['pop_C_value']:+.4f} "
              f"lattice_max={r['lattice_max']:+.4f} at {r['argmax']} "
              f"-> {r['verdict']}  ({time.time() - t0:.0f}s)")

    ok = (out["control_claim_false"]["verdict"] == "OVERTURNED"
          and out["control_claim_true"]["verdict"] == "SURVIVES")
    out["admissible"] = bool(ok)
    if not ok:
        out["result"] = "INADMISSIBLE: claim recorded UNTESTED"
        print("  A4 INADMISSIBLE")
        return out
    r = run(f, lattice, want_imd=True)
    out["real"] = r
    print(f"  REAL lattice_max={r['lattice_max']:+.4f} at {r['argmax']} "
          f"-> {r['verdict']}")
    print(f"  REAL reference rows: {r['reference_rows']}")
    return out


if __name__ == "__main__":
    o = main()
    (RES / "v2_a4.json").write_text(json.dumps(o, indent=2))
