"""A10 against K4 (the wedge is arm reassignment, not seat information).

Register amendment round 2, Part 2R. (a) is round-1 A3(a) re-registered unchanged
and is imported from a3a4_wedge.py rather than rewritten. (b) is the
destination-permutation null with the round-2 statistic R = mean(omega_null) /
omega_observed. Both positive controls run first, on constructions the register
specifies and which are NOT round 1's A3 controls.
"""

import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from a3a4_wedge import omega_point, perm_null  # noqa: E402  (part (a) unchanged)
from lib_v2 import (Panel, V2OUT, REPS, boot, cohort_communes,  # noqa: E402
                    control_communes, lut_of)
from uk41_lib import win_days  # noqa: E402

SEED = 0
COHORTS = ["flood2023", "flood2022", "drought2022"]
SHARE = 0.124


def verdict_a10(R, covers):
    n_cover = sum(covers.values())
    if (not np.isfinite(R)) or R < 0.50 or n_cover == 0:
        return "OVERTURNED"
    if R < 0.70:
        return "WEAKENED"
    return "SURVIVES" if n_cover >= 2 else "WEAKENED"


def run(p, seat, alive, y, age, sets, tag):
    t0 = time.time()
    res = {"tag": tag, "cohorts": {}}
    ctl_lut, nc = sets["ctl"]
    covers = {}
    for coh in COHORTS:
        e_lut, ne = sets[coh]
        (a1e, a0e, a1s, a0s), de, ds = omega_point(p, seat, e_lut, ne, ctl_lut, nc,
                                                   alive, y, age)
        lo, hi, se, _ = boot([(a1e, a0e), (a1s, a0s)], ne, nc,
                             stat=lambda v: [(v[0][0] - v[1][0]) * 1000])
        ci = [float(lo[0]), float(hi[0])]
        covers[coh] = bool(ci[0] <= 0 <= ci[1])
        res["cohorts"][coh] = {"delta_etab": de, "delta_siege": ds, "omega": de - ds,
                               "omega_paired_ci95": ci, "omega_boot_se": float(se[0]),
                               "covers_zero": covers[coh]}
        if coh == "flood2023":
            de23, ds23 = de, ds
    e_lut, ne = sets["flood2023"]
    pn = perm_null(p, seat, e_lut, ctl_lut, alive, y, age, de23, de23 - ds23,
                   reps=REPS, seed=SEED)
    om = pn["omega_observed"]
    R = float(pn["omega_null_mean"] / om) if om != 0 else float("nan")
    pn["R_mean_null_over_observed"] = R
    res["perm_null_flood2023"] = pn
    res["n_cohorts_covering_zero"] = int(sum(covers.values()))
    res["R"] = R
    res["verdict"] = verdict_a10(R, covers)
    res["seconds"] = round(time.time() - t0, 1)
    return res


def build_seat(p, alive, y, sets, exp_pools, ctl_arr, mode, rng):
    """Register-specified positive-control seat columns. mode in {false, true}."""
    seat = p.commune.copy()
    meta = {}
    for coh in COHORTS:
        lut = sets[coh][0]
        E = np.nonzero(alive & (lut[p.commune] >= 0))[0]
        k = int(round(SHARE * len(E)))
        pick = rng.choice(E, size=k, replace=False)          # outcome-independent
        pool_e = exp_pools[coh]
        if mode == "false":
            ev = pick[y[pick]]
            nev = pick[~y[pick]]
            seat[ev] = rng.choice(ctl_arr, size=len(ev))
            d = rng.choice(pool_e, size=len(nev))
            for _ in range(8):
                bad = d == p.commune[nev]
                if not bad.any():
                    break
                d = np.where(bad, rng.choice(pool_e, size=len(nev)), d)
            seat[nev] = d
            meta[coh] = {"n_selected": int(k), "n_event_rows_to_control": int(len(ev)),
                         "n_eventfree_rows_to_exposed": int(len(nev))}
        else:
            pool = np.concatenate([ctl_arr, pool_e])
            seat[pick] = rng.choice(pool, size=k)
            meta[coh] = {"n_selected": int(k), "n_destinations": int(len(pool))}
    return seat, meta


def main():
    out = {"attack": "A10", "claim": "K4", "seed": SEED, "reps": REPS,
           "threshold": ("OVERTURNED if R < 0.50 or the paired interval excludes zero "
                         "in all three cohorts; WEAKENED if R in [0.50,0.70); SURVIVES "
                         "if R >= 0.70 and the interval covers zero in at least two "
                         "cohorts")}
    p = Panel()
    start, end = win_days("post")
    alive = p.alive(start)
    y = p.y_open(start, end)
    age = p.age(start)
    ctl = control_communes()
    ctl_lut, nc = lut_of(p.vidx, ctl, p.NV)
    ctl_arr = np.asarray([p.vidx[c] for c in sorted(ctl) if c in p.vidx], np.int32)
    sets = {"ctl": (ctl_lut, nc)}
    exp_pools = {}
    for coh in COHORTS:
        s = cohort_communes(coh, clean_only=True)
        sets[coh] = lut_of(p.vidx, s, p.NV)
        exp_pools[coh] = np.asarray([p.vidx[c] for c in sorted(s) if c in p.vidx],
                                    np.int32)
    out["exposed_communes"] = {c: int(sets[c][1]) for c in COHORTS}

    # ---- positive control 1: claim FALSE (destination, not selection, drives it)
    rng = np.random.default_rng(SEED)
    seat_cf, meta_cf = build_seat(p, alive, y, sets, exp_pools, ctl_arr, "false", rng)
    cf = run(p, seat_cf, alive, y, age, sets, "claim_false")
    cf["required"], cf["construction"] = "OVERTURNED", meta_cf
    out["control_claim_false"] = cf
    print("A10 CF:", cf["verdict"], "R", round(cf["R"], 4), "covers",
          cf["n_cohorts_covering_zero"])

    # ---- positive control 2: claim TRUE (purely mechanical reassignment)
    rng = np.random.default_rng(SEED)
    seat_ct, meta_ct = build_seat(p, alive, y, sets, exp_pools, ctl_arr, "true", rng)
    ct = run(p, seat_ct, alive, y, age, sets, "claim_true")
    ct["required"], ct["construction"] = "SURVIVES", meta_ct
    out["control_claim_true"] = ct
    print("A10 CT:", ct["verdict"], "R", round(ct["R"], 4), "covers",
          ct["n_cohorts_covering_zero"])

    admissible = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    out["admissible"] = bool(admissible)

    real = run(p, p.siege, alive, y, age, sets, "real")
    out["real"] = real
    out["verdict"] = real["verdict"] if admissible else "INADMISSIBLE"
    print("A10 REAL:", out["verdict"], "R", round(real["R"], 4), "omega",
          round(real["perm_null_flood2023"]["omega_observed"], 5), "null mean",
          round(real["perm_null_flood2023"]["omega_null_mean"], 5), "covers",
          real["n_cohorts_covering_zero"])
    (V2OUT / "a10.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
