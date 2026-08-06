"""A1 against C1 (artefact and universe filter), exactly as registered.

Permissive universe = frozen universe plus every census row excluded ONLY for a
missing creation date, placed in an explicit age-unknown band (fifth age level).
Both positive controls are built from the frozen universe and run first.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_v2 import (Panel, V2OUT, REPS, N_AGE, arm, boot, cohort_communes,  # noqa: E402
                    control_communes, lut_of)
from uk41_lib import (PROC, NA_I32, FAR_FUTURE, date_i, win_days,  # noqa: E402
                      point_estimate)

SEED = 0
VINTAGE_DAY = date_i("2026-07-01")
D_FROZEN = -0.04034103162404469


def est_masked(p, rowmask, alive, y, age, n_age, e_lut, ne, c_lut, nc, reps=0):
    al = alive & rowmask
    a1 = arm(p, p.commune, e_lut, ne, al, y, age, n_age)
    a0 = arm(p, p.commune, c_lut, nc, al, y, age, n_age)
    pe = point_estimate(a1, a0)
    ci = None
    if reps:
        lo, hi, se, _ = boot([(a1, a0)], ne, nc, stat=lambda v: [v[0][0] * 1000],
                             reps=reps)
        ci = [float(lo[0]), float(hi[0])]
    return pe["excess_per_1000"], ci, pe


def attack_a1(p, drop_mask, alive, y, age4, e_lut, ne, c_lut, nc, anchor):
    """Registered A1 statistic. drop_mask marks rows the frozen filter excludes
    and the permissive filter reinstates into the age-unknown band."""
    d_fro, _, pe_f = est_masked(p, ~drop_mask, alive, y, age4, N_AGE,
                                e_lut, ne, c_lut, nc)
    age5 = np.where(drop_mask, np.int8(N_AGE), age4).astype(np.int8)
    allrows = np.ones(len(age4), bool)
    d_perm, ci, pe_p = est_masked(p, allrows, alive, y, age5, N_AGE + 1,
                                  e_lut, ne, c_lut, nc, reps=REPS)
    diff = abs(d_perm - anchor)
    if diff > 0.43 or not (ci[0] <= anchor <= ci[1]):
        verdict = "OVERTURNED"
    elif diff > 0.20:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    return {"delta_frozen_recomputed": d_fro, "anchor": anchor,
            "delta_perm": d_perm, "delta_perm_ci95": ci,
            "abs_diff_vs_anchor": diff,
            "n_exposed_frozen": pe_f["n_exposed"], "n_exposed_perm": pe_p["n_exposed"],
            "n_exposed_covered_frozen": pe_f["n_exposed_covered"],
            "n_exposed_covered_perm": pe_p["n_exposed_covered"],
            "cells_frozen": pe_f["cells_used"], "cells_perm": pe_p["cells_used"],
            "verdict": verdict}


def build_reinstated(p):
    """Census rows excluded only for a missing creation date."""
    ex = pq.read_table(PROC / "etab_extra.parquet",
                       columns=["creation_days", "period_start_days", "section_code"])
    creation = ex.column("creation_days").to_numpy()
    ps = ex.column("period_start_days").to_numpy()
    section = ex.column("section_code").to_numpy()
    del ex
    ce = pq.read_table(PROC / "etab_census.parquet",
                       columns=["siren", "etablissementSiege", "closed", "commune"])
    siren = ce.column("siren").to_numpy()
    siege_flag = ce.column("etablissementSiege").to_numpy(zero_copy_only=False)
    closed = ce.column("closed").to_numpy(zero_copy_only=False)
    col = ce.column("commune").unify_dictionaries().combine_chunks()
    if hasattr(col, "chunk"):
        col = col.chunk(0)
    cats = col.dictionary.to_pylist()
    ccodes = np.asarray(col.indices.to_numpy(zero_copy_only=False)).astype(np.int32)
    del ce, col
    lut = np.full(len(cats) + 1, p.NV, np.int32)
    for i, c in enumerate(cats):
        lut[i] = p.vidx.get(c, p.NV)
    comm = lut[np.where(ccodes >= 0, ccodes, len(cats))].astype(np.int32)

    closure = np.where(closed, ps, FAR_FUTURE).astype(np.int32)
    keep_closed = (~closed) | ((ps != NA_I32) & (ps <= VINTAGE_DAY))
    bad = cats.index("??") if "??" in cats else -1
    ok_comm = ccodes != bad      # the frozen build's step-1 filter
    s1 = ok_comm & (creation == NA_I32)
    s2 = s1 & keep_closed
    reinst = s2 & (closure > date_i("2021-01-01"))
    n = int(reinst.sum())
    funnel = {"census_rows": int(len(comm)),
              "commune_ok_and_creation_missing": int(s1.sum()),
              "also_passing_closed_row_rules": int(s2.sum()),
              "also_alive_after_2021_01_01": n,
              "closed_share_among_creation_missing": float(closed[s1].mean()),
              "closure_date_p50_among_creation_missing":
                  float(np.median(ps[s1 & closed]))}

    # siege commune per siren, from the full census, first occurrence
    smask = siege_flag & ok_comm
    s_siren = siren[smask]
    s_comm = comm[smask]
    uniq, first = np.unique(s_siren, return_index=True)
    s_comm = s_comm[first]
    r_siren = siren[reinst]
    pos = np.searchsorted(uniq, r_siren)
    pos = np.clip(pos, 0, len(uniq) - 1)
    hit = uniq[pos] == r_siren
    r_siege = np.where(hit, s_comm[pos], p.NV).astype(np.int32)

    # opening dates for the reinstated rows
    ev = pq.read_table(PROC / "bodacc_events.parquet",
                       columns=["siren", "event_days", "eclass"]).to_pydict()
    op_by = {}
    for s, d, k in zip(ev["siren"], ev["event_days"], ev["eclass"]):
        if k in ("open_liq", "open_rj", "open_sauv", "open_other"):
            op_by.setdefault(int(s), set()).add(int(d))
    op = np.full((n, 4), NA_I32, np.int32)
    for i, s in enumerate(r_siren):
        d = op_by.get(int(s))
        if d:
            for j, v in enumerate(sorted(d)[:4]):
                op[i, j] = v
    out = {"commune": comm[reinst], "siege": r_siege,
           "creation": creation[reinst].astype(np.int32),
           "closure": closure[reinst], "section": section[reinst].astype(np.int8),
           "op": op}
    return out, n, funnel


def main():
    out = {"attack": "A1", "claim": "C1", "seed": SEED, "reps": REPS}
    p = Panel()
    start, end = win_days("post")
    exp = cohort_communes("flood2023", clean_only=True)
    ctl = control_communes()
    e_lut, ne = lut_of(p.vidx, exp, p.NV)
    c_lut, nc = lut_of(p.vidx, ctl, p.NV)

    # ---------------- positive controls, built from the frozen universe
    alive = p.alive(start)
    y = p.y_open(start, end)
    age4 = p.age(start)
    rng = np.random.default_rng(SEED)
    expmask = alive & (e_lut[p.commune] >= 0)

    cand = np.nonzero(expmask & y)[0]
    pick = rng.choice(cand, size=int(round(0.40 * len(cand))), replace=False)
    dm = np.zeros(len(p.commune), bool)
    dm[pick] = True
    base_anchor, _, _ = est_masked(p, ~dm, alive, y, age4, N_AGE, e_lut, ne, c_lut, nc)
    cf = attack_a1(p, dm, alive, y, age4, e_lut, ne, c_lut, nc, anchor=base_anchor)
    cf["required"] = "OVERTURNED"
    cf["n_moved_to_missing_creation"] = int(len(pick))
    out["control_claim_false"] = cf
    print("A1 control claim false:", cf["verdict"], cf["delta_perm"], cf["anchor"])

    rng = np.random.default_rng(SEED)
    dm2 = rng.random(len(p.commune)) < 0.0784
    base_anchor2, _, _ = est_masked(p, ~dm2, alive, y, age4, N_AGE, e_lut, ne, c_lut, nc)
    ct = attack_a1(p, dm2, alive, y, age4, e_lut, ne, c_lut, nc, anchor=base_anchor2)
    ct["required"] = "SURVIVES"
    ct["n_moved_to_missing_creation"] = int(dm2.sum())
    out["control_claim_true"] = ct
    print("A1 control claim true:", ct["verdict"], ct["delta_perm"], ct["anchor"])
    admissible = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    out["admissible"] = bool(admissible)

    # ---------------- real permissive universe
    extra, n_re, funnel = build_reinstated(p)
    p2 = Panel(extra_rows=extra)
    out["reinstated_rows"] = n_re
    out["reinstatement_funnel"] = funnel
    dm_real = np.zeros(len(p2.commune), bool)
    dm_real[p2.n_frozen:] = True
    alive2 = p2.alive(start)
    y2 = p2.y_open(start, end)
    age4b = p2.age(start)
    e2, ne2 = lut_of(p2.vidx, exp, p2.NV)
    c2, nc2 = lut_of(p2.vidx, ctl, p2.NV)
    real = attack_a1(p2, dm_real, alive2, y2, age4b, e2, ne2, c2, nc2, anchor=D_FROZEN)
    ex_new = alive2 & dm_real & (e2[p2.commune] >= 0)
    ct_new = alive2 & dm_real & (c2[p2.commune] >= 0)
    ex_old = alive2 & ~dm_real & (e2[p2.commune] >= 0)
    ct_old = alive2 & ~dm_real & (c2[p2.commune] >= 0)
    real["reinstated_alive_exposed"] = int(ex_new.sum())
    real["reinstated_alive_control"] = int(ct_new.sum())
    real["reinstated_share_exposed"] = float(ex_new.sum() / (ex_new.sum() + ex_old.sum()))
    real["reinstated_share_control"] = float(ct_new.sum() / (ct_new.sum() + ct_old.sum()))
    real["reinstated_event_rate_exposed_per_1000"] = float(y2[ex_new].mean() * 1000)
    real["reinstated_event_rate_control_per_1000"] = float(y2[ct_new].mean() * 1000)
    out["real"] = real
    out["threshold"] = ("OVERTURNED if |Delta_perm - Delta_frozen| > 0.43 or the 95 pc "
                        "interval on Delta_perm excludes -0.040; WEAKENED if the gap is "
                        "in (0.20, 0.43]; else SURVIVES")
    out["verdict"] = real["verdict"] if admissible else "INADMISSIBLE"
    print(json.dumps(out, indent=1))
    (V2OUT / "a1.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
