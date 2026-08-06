"""A6 against C6 (closure margin), exactly as registered.

(i) bulk-dating signature: 1 January and month-start shares among post-window
closures, exposed arm versus matched control arm; (ii) restricted closure outcome
requiring the parent legal unit to be ceased in ul_slim. Both controls first.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_v2 import (Panel, V2OUT, REPS, N_AGE, N_SIZE, N_SECTION, arm, boot,  # noqa: E402
                    cohort_communes, control_communes, lut_of)
from uk41_lib import PANEL, PROC, win_days, point_estimate  # noqa: E402

SEED = 0
FROZEN_CI = [-7.172030426825327, 1.8723024307615839]
FROZEN_DELTA = -2.454716422322284
NCELL = N_SECTION * N_AGE * N_SIZE


def date_parts(days):
    d = days.astype("datetime64[D]")
    m = d.astype("datetime64[M]")
    dom = (d - m).astype(int) + 1
    mon = m.astype(int) % 12 + 1
    return mon, dom


def shares(days, mask):
    if mask.sum() == 0:
        return float("nan"), float("nan"), 0
    mon, dom = date_parts(days[mask].astype("int64"))
    return (float(np.mean((mon == 1) & (dom == 1))), float(np.mean(dom == 1)),
            int(mask.sum()))


def run(p, closure, ceased, age, start, end, e_lut, ne, c_lut, nc):
    alive = (p.creation <= start) & (closure > start)
    yc = (closure >= start) & (closure <= end)
    ycr = yc & ceased
    res = {}
    # ---- (ii) restricted closure outcome
    a1 = arm(p, p.commune, e_lut, ne, alive, ycr.astype(float), age, N_AGE)
    a0 = arm(p, p.commune, c_lut, nc, alive, ycr.astype(float), age, N_AGE)
    pe = point_estimate(a1, a0)
    lo, hi, se, _ = boot([(a1, a0)], ne, nc, stat=lambda v: [v[0][0] * 1000])
    res["delta_restricted"] = pe["excess_per_1000"]
    res["delta_restricted_ci95"] = [float(lo[0]), float(hi[0])]
    res["p1_restricted_per_1000"] = pe["p1"] * 1000
    res["p0_restricted_per_1000"] = pe["p0_matched"] * 1000
    res["n_exposed"] = pe["n_exposed"]
    res["events_exposed"] = pe["events_exposed_covered"]
    # unrestricted, for the side-by-side
    a1u = arm(p, p.commune, e_lut, ne, alive, yc.astype(float), age, N_AGE)
    a0u = arm(p, p.commune, c_lut, nc, alive, yc.astype(float), age, N_AGE)
    peu = point_estimate(a1u, a0u)
    res["delta_unrestricted"] = peu["excess_per_1000"]
    res["p1_unrestricted_per_1000"] = peu["p1"] * 1000
    res["p0_unrestricted_per_1000"] = peu["p0_matched"] * 1000

    # ---- (i) bulk-dating signature on the matched-cell arms
    size_e = p.size_lut[p.commune]
    cell = ((p.section.astype(np.int64) * N_AGE + age.astype(np.int64)) * N_SIZE
            + size_e.astype(np.int64))
    me = alive & (e_lut[p.commune] >= 0)
    mc = alive & (c_lut[p.commune] >= 0)
    n1c = np.bincount(cell[me], minlength=NCELL)
    n0c = np.bincount(cell[mc], minlength=NCELL)
    cov = (n1c > 0) & (n0c > 0)
    covrow = cov[cell]
    j1e, mse, ne_cl = shares(closure, me & covrow & yc)
    j1c, msc, nc_cl = shares(closure, mc & covrow & yc)
    # cell-standardised control shares, exposed cell weights
    wj, wm, wsum = 0.0, 0.0, 0.0
    cclos = mc & covrow & yc
    cc = cell[cclos]
    mon, dom = date_parts(closure[cclos].astype("int64"))
    tot = np.bincount(cc, minlength=NCELL)
    j1 = np.bincount(cc, weights=((mon == 1) & (dom == 1)).astype(float), minlength=NCELL)
    m1 = np.bincount(cc, weights=(dom == 1).astype(float), minlength=NCELL)
    ok = cov & (tot > 0)
    w = n1c[ok].astype(float)
    wsum = w.sum()
    wj = float(np.sum(w * (j1[ok] / tot[ok])) / wsum)
    wm = float(np.sum(w * (m1[ok] / tot[ok])) / wsum)
    res["jan1_share_exposed"] = j1e
    res["jan1_share_control"] = j1c
    res["jan1_share_control_cellstandardised"] = wj
    res["jan1_gap_points"] = (j1e - j1c) * 100
    res["jan1_gap_points_cellstandardised"] = (j1e - wj) * 100
    res["monthstart_share_exposed"] = mse
    res["monthstart_share_control"] = msc
    res["monthstart_share_control_cellstandardised"] = wm
    res["monthstart_gap_points"] = (mse - msc) * 100
    res["n_closures_exposed"] = ne_cl
    res["n_closures_control"] = nc_cl

    d = res["delta_restricted"]
    ci = res["delta_restricted_ci95"]
    if (d < FROZEN_CI[0] or d > FROZEN_CI[1]) or abs(res["jan1_gap_points"]) > 5.0:
        v = "OVERTURNED"
    elif not (ci[0] <= FROZEN_DELTA <= ci[1]):
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    res["verdict"] = v
    return res


def main():
    out = {"attack": "A6", "claim": "C6", "seed": SEED, "reps": REPS,
           "threshold": ("OVERTURNED if Delta_restricted outside [-7.17, +1.87] or the "
                         "1 January share differs by more than 5.0 points; WEAKENED if "
                         "inside but its own interval excludes -2.46; else SURVIVES")}
    p = Panel()
    start, end = win_days("post")
    age = p.age(start)
    exp = cohort_communes("flood2023", clean_only=True)
    ctl = control_communes()
    e_lut, ne = lut_of(p.vidx, exp, p.NV)
    c_lut, nc = lut_of(p.vidx, ctl, p.NV)

    siren = pq.read_table(PANEL / "universe.parquet", columns=["siren"]) \
        .column("siren").to_numpy().astype(np.int64)
    ul = pq.read_table(PROC / "ul_slim.parquet",
                       columns=["siren", "etatAdministratifUniteLegale"])
    ul_s = ul.column("siren").to_numpy().astype(np.int64)
    ul_st = np.asarray(ul.column("etatAdministratifUniteLegale").to_pylist())
    del ul
    ceased_sirens = np.sort(ul_s[ul_st == "C"])
    pos = np.searchsorted(ceased_sirens, siren)
    pos = np.clip(pos, 0, len(ceased_sirens) - 1)
    ceased = ceased_sirens[pos] == siren
    out["ul_rows"] = int(len(ul_s))
    out["ceased_legal_units"] = int(len(ceased_sirens))
    out["universe_rows_with_ceased_parent"] = int(ceased.sum())
    del ul_s, ul_st, ceased_sirens

    closure = p.closure.copy()
    alive0 = (p.creation <= start) & (closure > start)
    yc0 = (closure >= start) & (closure <= end)

    # ---- control 1: claim FALSE (20 pc of exposed post-window closures re-dated back)
    rng = np.random.default_rng(SEED)
    cand = np.nonzero(alive0 & yc0 & (e_lut[p.commune] >= 0))[0]
    pick = rng.choice(cand, size=int(round(0.20 * len(cand))), replace=False)
    cf_cl = closure.copy()
    cf_cl[pick] = np.int32(start - 1)
    cf = run(p, cf_cl, ceased, age, start, end, e_lut, ne, c_lut, nc)
    cf["required"], cf["n_redated"] = "OVERTURNED", int(len(pick))
    out["control_claim_false"] = cf
    print("A6 CF:", cf["verdict"], cf["delta_restricted"], cf["jan1_gap_points"])

    # ---- control 2: claim TRUE (same share re-dated in both arms)
    rng = np.random.default_rng(SEED)
    cand_c = np.nonzero(alive0 & yc0 & (c_lut[p.commune] >= 0))[0]
    pick2 = rng.choice(cand, size=int(round(0.20 * len(cand))), replace=False)
    pick3 = rng.choice(cand_c, size=int(round(0.20 * len(cand_c))), replace=False)
    ct_cl = closure.copy()
    ct_cl[pick2] = np.int32(start - 1)
    ct_cl[pick3] = np.int32(start - 1)
    ct = run(p, ct_cl, ceased, age, start, end, e_lut, ne, c_lut, nc)
    ct["required"], ct["n_redated"] = "SURVIVES", int(len(pick2) + len(pick3))
    out["control_claim_true"] = ct
    print("A6 CT:", ct["verdict"], ct["delta_restricted"], ct["jan1_gap_points"])
    admissible = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    out["admissible"] = bool(admissible)

    # ---- real
    real = run(p, closure, ceased, age, start, end, e_lut, ne, c_lut, nc)
    out["real"] = real
    out["frozen_delta_closure"] = FROZEN_DELTA
    out["frozen_ci"] = FROZEN_CI
    out["verdict"] = real["verdict"] if admissible else "INADMISSIBLE"
    print("A6 REAL:", json.dumps(real, indent=1))
    (V2OUT / "a6.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
