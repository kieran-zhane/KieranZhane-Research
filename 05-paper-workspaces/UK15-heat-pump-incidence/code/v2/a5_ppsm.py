#!/usr/bin/env python3
"""A5. Is the value gradient wealth, or dwelling size.

Re-rank the identical frame on median_price / mean_floor_area, identical
estimator and B=1000 bootstrap at SEED=0. OVERTURNED if C_ppsm < +0.0798;
WEAKENED if +0.0798 <= C_ppsm < +0.1277; SURVIVES if C_ppsm >= +0.1277.
Controls: WORLD-SIZE must OVERTURN; WORLD-PPSM must SURVIVE.
"""
from __future__ import annotations

import json

import numpy as np

from v2common import RES, SEED, ci_bootstrap, load_frame, make_world

OVER, WEAK = 0.0798, 0.1277


def run(f) -> dict:
    d = f[f["median_price"].notna() & f["mean_floor_area"].notna()
          & (f["mean_floor_area"] > 0)].copy()
    d["ppsm"] = d["median_price"] / d["mean_floor_area"]
    dv = f[f["median_price"].notna()]
    cval = ci_bootstrap(dv["installs"].to_numpy(), dv["households"].to_numpy(),
                        dv["median_price"].to_numpy(), seed=SEED)
    cpp = ci_bootstrap(d["installs"].to_numpy(), d["households"].to_numpy(),
                       d["ppsm"].to_numpy(), seed=SEED)
    w = d["households"].to_numpy(float)
    rp = d["median_price"].rank().to_numpy()
    rq = d["ppsm"].rank().to_numpy()
    mp, mq = np.average(rp, weights=w), np.average(rq, weights=w)
    cov = np.average((rp - mp) * (rq - mq), weights=w)
    rho = cov / np.sqrt(np.average((rp - mp) ** 2, weights=w)
                        * np.average((rq - mq) ** 2, weights=w))
    x = cpp["ci"]
    v = "OVERTURNED" if x < OVER else ("WEAKENED" if x < WEAK else "SURVIVES")
    return {"C_value": cval, "C_ppsm": cpp, "lsoas_ppsm": int(len(d)),
            "hh_weighted_rank_corr": round(float(rho), 4), "verdict": v}


def main() -> dict:
    f = load_frame()
    out = {"attack": "A5", "thresholds": {"over_lt": OVER, "weak_lt": WEAK}}

    ws = make_world("WORLD-SIZE", f)
    cf = run(ws["frame"])
    cf["pop_C_value"] = ws["pop_C_value"]
    out["control_claim_false"] = {"world": "WORLD-SIZE", **cf}
    print(f"  CONTROL false WORLD-SIZE popCval={ws['pop_C_value']:+.4f} "
          f"C_ppsm={cf['C_ppsm']['ci']:+.4f} -> {cf['verdict']}")

    wp = make_world("WORLD-PPSM", f)
    ct = run(wp["frame"])
    ct["pop_C_value"] = wp["pop_C_value"]
    out["control_claim_true"] = {"world": "WORLD-PPSM", **ct}
    print(f"  CONTROL true  WORLD-PPSM popCval={wp['pop_C_value']:+.4f} "
          f"C_ppsm={ct['C_ppsm']['ci']:+.4f} -> {ct['verdict']}")

    ok = (cf["verdict"] == "OVERTURNED") and (ct["verdict"] == "SURVIVES")
    out["admissible"] = bool(ok)
    if not ok:
        out["result"] = "INADMISSIBLE: claim recorded UNTESTED"
        print("  A5 INADMISSIBLE")
        return out
    r = run(f)
    out["real"] = r
    print(f"  REAL C_value={r['C_value']['ci']:+.4f} "
          f"C_ppsm={r['C_ppsm']['ci']:+.4f} "
          f"[{r['C_ppsm']['lo95']:+.4f},{r['C_ppsm']['hi95']:+.4f}] "
          f"rho={r['hh_weighted_rank_corr']:.3f} -> {r['verdict']}")
    return out


if __name__ == "__main__":
    o = main()
    (RES / "v2_a5.json").write_text(json.dumps(o, indent=2))
