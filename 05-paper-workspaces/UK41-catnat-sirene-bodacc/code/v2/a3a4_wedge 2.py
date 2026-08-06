"""A3 against C3 (wedge magnitude) and A4 against C4 (wedge sign), as registered.

A3 has two required parts: (a) a paired commune-cluster bootstrap on omega itself
over 400 SEED=0 draws for three cohorts, and (b) a destination-permutation null
giving a two-sided p for flood-2023. A4 reuses the same paired draws.

Both positive controls for each attack run first, on the identical attack code.
"""

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_v2 import (Panel, V2OUT, REPS, N_AGE, N_SIZE, N_SECTION, arm, boot,  # noqa: E402
                    cohort_communes, control_communes, lut_of, pct_ci)
from uk41_lib import win_days, point_estimate  # noqa: E402

SEED = 0
COHORTS = ["flood2023", "flood2022", "drought2022"]
NCELL = N_SECTION * N_AGE * N_SIZE


# ------------------------------------------------------------------ helpers

def pe_cells(n1, e1, n0, e0):
    cov = (n1 > 0) & (n0 > 0)
    N1 = n1[cov].sum()
    if N1 == 0:
        return float("nan")
    p1 = e1[cov].sum() / N1
    p0 = float(np.sum((n1[cov] / N1) * (e0[cov] / n0[cov])))
    return float((p1 - p0) * 1000)


def cell_of(section, age, size):
    return ((section.astype(np.int64) * N_AGE + age.astype(np.int64)) * N_SIZE
            + size.astype(np.int64)).astype(np.int64)


def omega_point(p, seat, e_lut, ne, c_lut, nc, alive, y, age):
    a1e = arm(p, p.commune, e_lut, ne, alive, y, age, N_AGE)
    a0e = arm(p, p.commune, c_lut, nc, alive, y, age, N_AGE)
    a1s = arm(p, seat, e_lut, ne, alive, y, age, N_AGE)
    a0s = arm(p, seat, c_lut, nc, alive, y, age, N_AGE)
    de = point_estimate(a1e, a0e)["excess_per_1000"]
    ds = point_estimate(a1s, a0s)["excess_per_1000"]
    return (a1e, a0e, a1s, a0s), de, ds


def perm_null(p, seat, e_lut, c_lut, alive, y, age, delta_etab, omega_obs,
              reps=REPS, seed=SEED):
    """A3(b): permute destinations across the misassigned exposed rows."""
    E = alive & (e_lut[p.commune] >= 0)
    M = E & (seat != p.commune)
    keep = alive & ~M
    out = {}

    def cells_for(mask, codes):
        size = p.size_lut[codes[mask]]
        c = cell_of(p.section[mask], age[mask], size)
        n = np.bincount(c, minlength=NCELL).astype(np.float64)
        e = np.bincount(c, weights=y[mask].astype(np.float64), minlength=NCELL)
        return n, e

    be = keep & (e_lut[seat] >= 0)
    bc = keep & (c_lut[seat] >= 0)
    n1b, e1b = cells_for(be, seat)
    n0b, e0b = cells_for(bc, seat)

    dest0 = seat[M]
    secM, ageM, yM = p.section[M], age[M], y[M].astype(np.float64)

    def add(dest):
        cM = cell_of(secM, ageM, p.size_lut[dest])
        ine = e_lut[dest] >= 0
        inc = c_lut[dest] >= 0
        n1 = n1b + np.bincount(cM[ine], minlength=NCELL)
        e1 = e1b + np.bincount(cM[ine], weights=yM[ine], minlength=NCELL)
        n0 = n0b + np.bincount(cM[inc], minlength=NCELL)
        e0 = e0b + np.bincount(cM[inc], weights=yM[inc], minlength=NCELL)
        return pe_cells(n1, e1, n0, e0)

    out["n_misassigned_exposed"] = int(M.sum())
    out["delta_siege_reconstructed"] = add(dest0)
    rng = np.random.default_rng(seed)
    vals = np.empty(reps)
    for b in range(reps):
        vals[b] = delta_etab - add(rng.permutation(dest0))
    out["omega_null_mean"] = float(np.mean(vals))
    out["omega_null_ci95"] = pct_ci(vals)
    out["omega_observed"] = float(omega_obs)
    out["p_two_sided"] = float(np.mean(np.abs(vals) >= abs(omega_obs)))
    out["n_distinct_destinations"] = int(len(np.unique(dest0)))
    return out


def verdict_a3(cover, p_val):
    n_cover = sum(cover.values())
    if n_cover >= 2 or p_val > 0.10:
        return "OVERTURNED"
    if n_cover == 1:
        return "WEAKENED"
    return "SURVIVES"


def verdict_a4(ci, disagree):
    if (ci[0] <= 0 <= ci[1]) or disagree < 0.90:
        return "OVERTURNED"
    if disagree < 0.95:
        return "WEAKENED"
    return "SURVIVES"


# ------------------------------------------------------------------- the run

def run(p, seat, alive, y, age, sets, tag):
    """Full A3 (a and b) and A4 on one seat assignment."""
    res = {"tag": tag, "a3": {"cohorts": {}}, "a4": {}}
    ctl_lut, nc = sets["ctl"]
    cover = {}
    for coh in COHORTS:
        e_lut, ne = sets[coh]
        (a1e, a0e, a1s, a0s), de, ds = omega_point(p, seat, e_lut, ne, ctl_lut, nc,
                                                   alive, y, age)
        lo, hi, se, arr = boot([(a1e, a0e), (a1s, a0s)], ne, nc,
                               stat=lambda v: [(v[0][0] - v[1][0]) * 1000])
        ci = [float(lo[0]), float(hi[0])]
        cover[coh] = bool(ci[0] <= 0 <= ci[1])
        res["a3"]["cohorts"][coh] = {
            "delta_etab": de, "delta_siege": ds, "omega": de - ds,
            "omega_paired_ci95": ci, "omega_boot_se": float(se[0]),
            "covers_zero": cover[coh], "n_exp_communes": ne}
        if coh == "flood2023":
            f23 = (arr[:, 0], de, ds, e_lut, ne)
        if coh == "drought2022":
            d22 = (arr[:, 0], de, ds, e_lut, ne)

    # A3(b) permutation null on flood-2023
    e_lut, ne = sets["flood2023"]
    de23, ds23 = f23[1], f23[2]
    res["a3"]["perm_null_flood2023"] = perm_null(p, seat, e_lut, ctl_lut, alive, y,
                                                 age, de23, de23 - ds23)
    res["a3"]["n_cohorts_covering_zero"] = int(sum(cover.values()))
    res["a3"]["verdict"] = verdict_a3(cover, res["a3"]["perm_null_flood2023"]["p_two_sided"])
    res["a3"]["threshold"] = ("OVERTURNED if paired interval covers 0 in >=2 of 3 "
                              "cohorts or p>0.10 for flood-2023")

    # ---- A4 on a shared union exposed index, same 400 draws
    ul, nu, luts = sets["union"]
    pairs = []
    for coh in ("flood2023", "drought2022"):
        lut_c = luts[coh]
        pairs.append((arm(p, p.commune, lut_c, nu, alive, y, age, N_AGE),
                      arm(p, p.commune, ctl_lut, nc, alive, y, age, N_AGE)))
        pairs.append((arm(p, seat, lut_c, nu, alive, y, age, N_AGE),
                      arm(p, seat, ctl_lut, nc, alive, y, age, N_AGE)))

    def stat(v):
        of = (v[0][0] - v[1][0]) * 1000
        od = (v[2][0] - v[3][0]) * 1000
        return [of, od, of - od]

    lo, hi, se, arr = boot(pairs, nu, nc, stat=stat)
    dis = float(np.mean(np.sign(arr[:, 0]) != np.sign(arr[:, 1])))
    ciD = [float(lo[2]), float(hi[2])]
    res["a4"] = {
        "omega_flood2023_union_point": float(np.nanmean(arr[:, 0])),
        "omega_drought2022_union_point": float(np.nanmean(arr[:, 1])),
        "D_ci95": ciD, "D_se": float(se[2]), "sign_disagreement_share": dis,
        "verdict": verdict_a4(ciD, dis),
        "threshold": "OVERTURNED if D covers 0 or sign disagreement < 0.90"}
    return res


def relabel(p, seat, exp_lut, alive, y, ctl_arr, mode, rng, share=0.124):
    """Positive-control relabelling. seat is modified in place on a copy."""
    E = np.nonzero(alive & (exp_lut[p.commune] >= 0))[0]
    k = int(round(share * len(E)))
    if mode == "random":
        pick = rng.choice(E, size=k, replace=False)
    elif mode == "events_first":
        ev = E[y[E]]
        rest = E[~y[E]]
        extra = rng.choice(rest, size=max(k - len(ev), 0), replace=False)
        pick = np.concatenate([ev, extra])
    elif mode == "eventfree_only":
        rest = E[~y[E]]
        pick = rng.choice(rest, size=min(k, len(rest)), replace=False)
    dest = rng.choice(ctl_arr, size=len(pick))
    seat[pick] = dest
    return int(len(pick))


def main():
    p = Panel()
    start, end = win_days("post")
    alive = p.alive(start)
    y = p.y_open(start, end)
    age = p.age(start)
    ctl = control_communes()
    ctl_lut, nc = lut_of(p.vidx, ctl, p.NV)
    ctl_arr = np.asarray([p.vidx[c] for c in sorted(ctl) if c in p.vidx], np.int32)
    sets = {"ctl": (ctl_lut, nc)}
    csets = {}
    for coh in COHORTS:
        s = cohort_communes(coh, clean_only=True)
        csets[coh] = s
        sets[coh] = lut_of(p.vidx, s, p.NV)
    union = sorted(csets["flood2023"] | csets["drought2022"])
    uidx = {c: i for i, c in enumerate(union)}
    luts = {}
    for coh in ("flood2023", "drought2022"):
        lut = np.full(p.NV + 1, -1, np.int32)
        for c in csets[coh]:
            if c in p.vidx:
                lut[p.vidx[c]] = uidx[c]
        luts[coh] = lut
    sets["union"] = (union, len(union), luts)

    out = {"seed": SEED, "reps": REPS,
           "union_exposed_communes": len(union),
           "overlap_flood2023_drought2022": len(csets["flood2023"] & csets["drought2022"]),
           "bootstrap_note": ("A4 resamples one multinomial over the union of the two "
                              "cohorts' exposed commune sets, so shared communes carry "
                              "an identical weight in both cohorts and non-shared "
                              "communes carry independent weights; the control arm is "
                              "the same 22,910 communes resampled once per draw")}

    # ---- positive control 1: claim FALSE
    rng = np.random.default_rng(SEED)
    seat_cf = p.commune.copy()
    nrl = {}
    for coh in COHORTS:
        nrl[coh] = relabel(p, seat_cf, sets[coh][0], alive, y, ctl_arr, "random", rng)
    out["control_claim_false"] = run(p, seat_cf, alive, y, age, sets, "claim_false")
    out["control_claim_false"]["n_relabelled"] = nrl
    print("CF a3", out["control_claim_false"]["a3"]["verdict"],
          "a4", out["control_claim_false"]["a4"]["verdict"])

    # ---- positive control 2: claim TRUE
    rng = np.random.default_rng(SEED)
    seat_ct = p.commune.copy()
    nrl2 = {}
    for coh in COHORTS:
        mode = "eventfree_only" if coh == "drought2022" else "events_first"
        nrl2[coh] = relabel(p, seat_ct, sets[coh][0], alive, y, ctl_arr, mode, rng)
    out["control_claim_true"] = run(p, seat_ct, alive, y, age, sets, "claim_true")
    out["control_claim_true"]["n_relabelled"] = nrl2
    print("CT a3", out["control_claim_true"]["a3"]["verdict"],
          "a4", out["control_claim_true"]["a4"]["verdict"])

    a3_ok = (out["control_claim_false"]["a3"]["verdict"] == "OVERTURNED"
             and out["control_claim_true"]["a3"]["verdict"] == "SURVIVES")
    a4_ok = (out["control_claim_false"]["a4"]["verdict"] == "OVERTURNED"
             and out["control_claim_true"]["a4"]["verdict"] == "SURVIVES")
    out["a3_admissible"], out["a4_admissible"] = bool(a3_ok), bool(a4_ok)

    # ---- real data
    out["real"] = run(p, p.siege, alive, y, age, sets, "real")
    out["a3_verdict"] = out["real"]["a3"]["verdict"] if a3_ok else "INADMISSIBLE"
    out["a4_verdict"] = out["real"]["a4"]["verdict"] if a4_ok else "INADMISSIBLE"
    print("REAL a3", out["a3_verdict"], "a4", out["a4_verdict"])
    (V2OUT / "a3a4.json").write_text(json.dumps(out, indent=2))
    print(json.dumps(out["real"], indent=1))


if __name__ == "__main__":
    main()
