#!/usr/bin/env python3
"""A1. The exclusion claim is not the power claim.

delta_min = max(|L90|,|U90|) from the same B=1000 LSOA bootstrap at SEED=0.
OVERTURNED if delta_min > 0.02805; WEAKENED if 0.02601 < delta_min <= 0.02805;
SURVIVES if delta_min <= 0.02601.
Controls: WORLD-D bisected to a true C_IMD of +0.0255 must OVERTURN;
WORLD-NULL (true C_IMD = 0, same n and household weights) must SURVIVE.
"""
from __future__ import annotations

import json

import numpy as np

from v2common import RES, boot_draws, load_frame, make_world, verdict

SURV, OVER = 0.02601, 0.02805


def run(f) -> dict:
    pt, dr = boot_draws(f["installs"], f["households"], f["imd_rank"])
    l90, u90, u95, l95 = np.percentile(dr, [5, 95, 97.5, 2.5])
    se = float(np.std(dr, ddof=1))
    dmin = float(max(abs(l90), abs(u90)))
    return {"C": round(float(pt), 4), "se": round(se, 4),
            "mde_80": round(2.802 * se, 4),
            "ci95": [round(float(l95), 4), round(float(u95), 4)],
            "L90": round(float(l90), 4), "U90": round(float(u90), 4),
            "U97_5": round(float(u95), 4),
            "delta_min": round(dmin, 4),
            "verdict": verdict(dmin, SURV, OVER)}


def main() -> dict:
    f = load_frame()
    out = {"attack": "A1", "thresholds": {"surv_le": SURV, "over_gt": OVER}}

    wf = make_world("WORLD-D", f, target=0.0255)
    cf = run(wf["frame"])
    cf["pop_C_IMD"] = wf["pop_C_IMD"]
    out["control_claim_false"] = {"world": "WORLD-D@+0.0255", **cf}
    print(f"  CONTROL false WORLD-D pop_C={wf['pop_C_IMD']:+.4f} "
          f"delta_min={cf['delta_min']:.4f} -> {cf['verdict']}")

    wn = make_world("WORLD-NULL", f)
    ct = run(wn["frame"])
    ct["pop_C_IMD"] = wn["pop_C_IMD"]
    out["control_claim_true"] = {"world": "WORLD-NULL", **ct}
    print(f"  CONTROL true  WORLD-NULL pop_C={wn['pop_C_IMD']:+.4f} "
          f"delta_min={ct['delta_min']:.4f} -> {ct['verdict']}")

    ok = (cf["verdict"] == "OVERTURNED") and (ct["verdict"] == "SURVIVES")
    out["admissible"] = bool(ok)
    if not ok:
        out["result"] = "INADMISSIBLE: claim recorded UNTESTED"
        print("  A1 INADMISSIBLE")
        return out
    r = run(f)
    out["real"] = r
    out["claimed_mde"] = 0.0255
    print(f"  REAL C={r['C']:+.4f} se={r['se']:.4f} mde={r['mde_80']:.4f} "
          f"L90={r['L90']:+.4f} U90={r['U90']:+.4f} "
          f"delta_min={r['delta_min']:.4f} -> {r['verdict']}")
    return out


if __name__ == "__main__":
    o = main()
    (RES / "v2_a1.json").write_text(json.dumps(o, indent=2))
