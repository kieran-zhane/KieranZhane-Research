"""A9 against K3 (closure margin as a bounded null), amendment round 2, Part 2R.

Programmatic 2 x 3 grid: outcome {any SIRENE closure in the post window, closure
with the parent legal unit ceased} x control set {primary, 2016-2020 CatNat
purge, department purge}, each with a commune-cluster and a SIREN-cluster
interval, 400 SEED=0 draws, giving 12 intervals. Reference +7.35 per 1,000.
Both positive controls run first on the identical attack code.
"""

import json
import sys
import time
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_r2 import (RowArm, V2OUT, REPS, NCELL, SEED, boot_siren,  # noqa: E402
                    ci_of, sirens)
from lib_v2 import (Panel, boot, cohort_communes, control_communes, lut_of)  # noqa: E402
from uk41_lib import (PANEL, PROC, aggregate_cells, date_i, point_estimate,  # noqa: E402
                      win_days)

REF = 7.35          # 5 per cent of the 146.6 per 1,000 exposed base closure rate
MIN_CTL = 2000      # pre-declared NOT COMPUTABLE escape
OUTCOMES = ["any", "restr"]
CTLSETS = ["primary", "purge1620", "purgedept"]


def build_control_sets(p):
    ctl = sorted(control_communes())
    acts = pq.read_table(PANEL / "catnat_acts.parquet", columns=["commune", "deb_days"])
    ac = np.asarray(acts.column("commune").to_pylist())
    ad = acts.column("deb_days").to_numpy()
    m = (ad >= date_i("2016-01-01")) & (ad <= date_i("2020-12-31"))
    hit = set(ac[m].tolist())
    ctl_b = sorted(set(ctl) - hit)
    # department of each commune, from the dept column of universe.parquet
    tab = pq.read_table(PANEL / "universe.parquet", columns=["commune", "dept"])
    cc = tab.column("commune")
    dd = tab.column("dept")
    if isinstance(cc, pa.ChunkedArray):
        cc = cc.unify_dictionaries().combine_chunks()
        dd = dd.unify_dictionaries().combine_chunks()
    ccat = cc.dictionary.to_pylist()
    dcat = dd.dictionary.to_pylist()
    ci = np.asarray(cc.indices.to_numpy(zero_copy_only=False))
    di = np.asarray(dd.indices.to_numpy(zero_copy_only=False))
    pair = np.unique(ci.astype(np.int64) * 1000 + di.astype(np.int64))
    dept_of_commune = {}
    for v in pair.tolist():
        dept_of_commune[ccat[v // 1000]] = dcat[v % 1000]
    del tab, cc, dd, ci, di
    cert = cohort_communes("flood2023", clean_only=False)
    dep_hit = {dept_of_commune.get(c) for c in cert}
    ctl_c = sorted(c for c in ctl if dept_of_commune.get(c) not in dep_hit)
    return {"primary": ctl, "purge1620": ctl_b, "purgedept": ctl_c}, len(dep_hit)


def grid(p, closure, ceased, age, start, end, e_lut, ne, cluts, sir, reps=REPS):
    t0 = time.time()
    alive = (p.creation <= start) & (closure > start)
    y_any = (closure >= start) & (closure <= end)
    y_restr = y_any & ceased
    yc = {"any": y_any, "restr": y_restr}
    me = alive & (e_lut[p.commune] >= 0)
    exp = RowArm(p, p.commune, e_lut, me, age, sir, yc)
    cells = {}
    arms, order = [], []
    for cs in CTLSETS:
        lut, nc = cluts[cs]
        if nc < MIN_CTL:
            for o in OUTCOMES:
                cells[f"{cs}|{o}"] = {"computable": False, "n_control_communes": nc,
                                      "note": "pre-declared escape below 2,000 controls"}
            continue
        mc = alive & (lut[p.commune] >= 0)
        c = RowArm(p, p.commune, lut, mc, age, sir, yc)
        arms.append(c)
        order.append(cs)
        # commune-cluster: frozen aggregated machinery
        pairs, pes = [], {}
        for o in OUTCOMES:
            a1 = aggregate_cells(e_lut[exp.commune_code].astype(np.int32), exp.cell,
                                 exp.y[o].astype(np.float64), NCELL, ne)
            a0 = aggregate_cells(lut[c.commune_code].astype(np.int32), c.cell,
                                 c.y[o].astype(np.float64), NCELL, nc)
            pairs.append((a1, a0))
            pes[o] = point_estimate(a1, a0)
        lo, hi, se, _ = boot(pairs, ne, nc,
                             stat=lambda v: [v[0][0] * 1000, v[1][0] * 1000], reps=reps)
        for i, o in enumerate(OUTCOMES):
            cells[f"{cs}|{o}"] = {
                "computable": True, "n_control_communes": nc,
                "delta_per_1000": pes[o]["excess_per_1000"],
                "p1_per_1000": pes[o]["p1"] * 1000,
                "p0_per_1000": pes[o]["p0_matched"] * 1000,
                "n_exposed_covered": pes[o]["n_exposed_covered"],
                "events_exposed": pes[o]["events_exposed_covered"],
                "n_control_rows": c.n_rows,
                "ci_commune": [float(lo[i]), float(hi[i])]}
    if arms:
        vs = boot_siren(exp, arms, OUTCOMES, reps=reps, seed=SEED)
        j = 0
        for cs in order:
            for o in OUTCOMES:
                cells[f"{cs}|{o}"]["ci_siren"] = ci_of(vs[:, j])
                j += 1
    comp = {k: v for k, v in cells.items() if v.get("computable")}
    ups = []
    for k, v in comp.items():
        ups += [(v["ci_commune"][1], k + "|commune"), (v["ci_siren"][1], k + "|siren")]
    u_close, u_cell = max(ups) if ups else (float("nan"), "none")
    over, weak = [], []
    for k, v in comp.items():
        if v["delta_per_1000"] > REF:
            both = (not (v["ci_commune"][0] <= 0 <= v["ci_commune"][1])
                    and not (v["ci_siren"][0] <= 0 <= v["ci_siren"][1]))
            (over if both else weak).append(k)
    verdict = "OVERTURNED" if over else ("WEAKENED" if weak else "SURVIVES")
    return {"cells": cells, "U_close": u_close, "U_close_cell": u_cell,
            "cells_over_ref_excluding_zero": over, "cells_over_ref_covering_zero": weak,
            "n_computable": len(comp), "verdict": verdict,
            "all_computable_cells_over_ref": bool(len(comp) > 0 and len(over) == len(comp)),
            "seconds": round(time.time() - t0, 1)}


def main():
    out = {"attack": "A9", "claim": "K3", "seed": SEED, "reps": REPS, "reference": REF,
           "threshold": ("OVERTURNED if any computable cell's point exceeds +7.35 with "
                         "its interval excluding zero under both schemes; WEAKENED if it "
                         "exceeds +7.35 with an interval covering zero; SURVIVES if every "
                         "computable cell is +7.35 or less")}
    p = Panel()
    start, end = win_days("post")
    age = p.age(start)
    sir = sirens()
    e_lut, ne = lut_of(p.vidx, cohort_communes("flood2023", clean_only=True), p.NV)
    csets, ndep = build_control_sets(p)
    cluts = {k: lut_of(p.vidx, v, p.NV) for k, v in csets.items()}
    out["control_set_sizes"] = {k: v[1] for k, v in cluts.items()}
    out["n_departments_with_flood2023"] = ndep
    print("A9 control sets:", out["control_set_sizes"], "dept hit", ndep)

    ul = pq.read_table(PROC / "ul_slim.parquet",
                       columns=["siren", "etatAdministratifUniteLegale"])
    ul_s = ul.column("siren").to_numpy().astype(np.int64)
    ul_st = np.asarray(ul.column("etatAdministratifUniteLegale").to_pylist())
    del ul
    cs_ = np.sort(ul_s[ul_st == "C"])
    pos = np.clip(np.searchsorted(cs_, sir), 0, len(cs_) - 1)
    ceased = cs_[pos] == sir
    out["ceased_legal_units"] = int(len(cs_))
    out["universe_rows_with_ceased_parent"] = int(ceased.sum())
    del ul_s, ul_st, cs_, pos

    closure = p.closure.copy()
    alive0 = (p.creation <= start) & (closure > start)
    survive = alive0 & (closure > end)

    # ---- positive control 1: claim FALSE (+1.5 per cent planted, exposed arm only)
    rng = np.random.default_rng(SEED)
    cand_e = np.nonzero(survive & (e_lut[p.commune] >= 0))[0]
    pick_e = rng.choice(cand_e, size=int(round(0.015 * len(cand_e))), replace=False)
    cf_cl = closure.copy()
    cf_cl[pick_e] = np.int32(end)
    cf = grid(p, cf_cl, ceased, age, start, end, e_lut, ne, cluts, sir)
    cf["required"], cf["n_planted_exposed"] = "OVERTURNED", int(len(pick_e))
    out["control_claim_false"] = cf
    print("A9 CF:", cf["verdict"], "over", cf["cells_over_ref_excluding_zero"],
          "all cells over ref", cf["all_computable_cells_over_ref"])

    # ---- positive control 2: claim TRUE (same 1.5 per cent in both arms)
    rng = np.random.default_rng(SEED)
    lutA = cluts["primary"][0]
    cand_c = np.nonzero(survive & (lutA[p.commune] >= 0))[0]
    pick_e2 = rng.choice(cand_e, size=int(round(0.015 * len(cand_e))), replace=False)
    pick_c2 = rng.choice(cand_c, size=int(round(0.015 * len(cand_c))), replace=False)
    ct_cl = closure.copy()
    ct_cl[pick_e2] = np.int32(end)
    ct_cl[pick_c2] = np.int32(end)
    ct = grid(p, ct_cl, ceased, age, start, end, e_lut, ne, cluts, sir)
    ct["required"] = "SURVIVES"
    ct["n_planted"] = [int(len(pick_e2)), int(len(pick_c2))]
    out["control_claim_true"] = ct
    print("A9 CT:", ct["verdict"], "over", ct["cells_over_ref_excluding_zero"],
          ct["cells_over_ref_covering_zero"])

    admissible = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    out["admissible"] = bool(admissible)

    real = grid(p, closure, ceased, age, start, end, e_lut, ne, cluts, sir)
    out["real"] = real
    out["verdict"] = real["verdict"] if admissible else "INADMISSIBLE"
    print("A9 REAL:", out["verdict"], "U_close", round(real["U_close"], 4),
          real["U_close_cell"])
    for k, v in real["cells"].items():
        if v.get("computable"):
            print("  %-20s d=%8.4f  commune %s  siren %s" %
                  (k, v["delta_per_1000"],
                   [round(z, 3) for z in v["ci_commune"]],
                   [round(z, 3) for z in v["ci_siren"]]))
    (V2OUT / "a9.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
