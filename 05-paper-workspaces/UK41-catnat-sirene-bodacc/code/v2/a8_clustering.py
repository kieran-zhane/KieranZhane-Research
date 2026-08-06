"""A8 against K2 (the null and its bound), register amendment round 2, Part 2R.

Three resampling schemes on the identical flood-2023 clean S3-matched point
estimate: (a) the frozen commune cluster, which must reproduce -0.70346 to
+0.57610 or the run is void; (b) SIREN cluster; (c) two-way Poisson(1)
multiplier over commune and SIREN. 400 SEED=0 draws each. Both positive
controls run first on the identical attack code.
"""

import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_r2 import (RowArm, V2OUT, REPS, NCELL, SEED, boot_siren,  # noqa: E402
                    boot_twoway, ci_of, excess_cells, sirens)
from lib_v2 import (Panel, boot, cohort_communes, control_communes, lut_of)  # noqa: E402
from uk41_lib import aggregate_cells, point_estimate, win_days  # noqa: E402

FROZEN_CI = [-0.7034588236880305, 0.5760987762870063]
OBS_P1 = 0.00861
OBS_P0 = 0.00865


def scheme_a(exp, ctl, e_lut, ne, c_lut, nc):
    a1 = aggregate_cells(e_lut[exp.commune_code].astype(np.int32), exp.cell,
                         exp.y["y"].astype(np.float64), NCELL, ne)
    a0 = aggregate_cells(c_lut[ctl.commune_code].astype(np.int32), ctl.cell,
                         ctl.y["y"].astype(np.float64), NCELL, nc)
    pe = point_estimate(a1, a0)
    lo, hi, se, _ = boot([(a1, a0)], ne, nc, stat=lambda v: [v[0][0] * 1000])
    return pe, [float(lo[0]), float(hi[0])], float(se[0])


def run(exp, ctl, e_lut, ne, c_lut, nc, tag):
    t0 = time.time()
    pe, ci_a, se_a = scheme_a(exp, ctl, e_lut, ne, c_lut, nc)
    delta = pe["excess_per_1000"]
    vb = boot_siren(exp, [ctl], ["y"], reps=REPS, seed=SEED)[:, 0]
    all_s = np.unique(np.concatenate([exp.u_siren, ctl.u_siren]))
    gid_e = np.searchsorted(all_s, exp.siren)
    gid_c = np.searchsorted(all_s, ctl.siren)
    nv = int(max(exp.commune_code.max(), ctl.commune_code.max()))
    vc = boot_twoway(exp, [ctl], ["y"], nv, len(all_s), gid_e, [gid_c],
                     reps=REPS, seed=SEED)[:, 0]
    ci_b, ci_c = ci_of(vb), ci_of(vc)
    U = {"a_commune": ci_a[1], "b_siren": ci_b[1], "c_twoway": ci_c[1]}
    umax_k = max(U, key=lambda k: U[k])
    umax = U[umax_k]
    if umax > 1.50:
        v = "OVERTURNED"
    elif umax > 0.58:
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    return {"tag": tag, "delta_per_1000": delta,
            "n_exposed_covered": pe["n_exposed_covered"],
            "events_exposed_covered": pe["events_exposed_covered"],
            "cells_used": pe["cells_used"],
            "ci_a_commune": ci_a, "ci_b_siren": ci_b, "ci_c_twoway": ci_c,
            "se_a_commune": se_a, "se_b_siren": float(np.nanstd(vb, ddof=1)),
            "se_c_twoway": float(np.nanstd(vc, ddof=1)),
            "width_a": ci_a[1] - ci_a[0], "width_b": ci_b[1] - ci_b[0],
            "width_c": ci_c[1] - ci_c[0],
            "U_max": umax, "U_max_scheme": umax_k, "verdict": v,
            "seconds": round(time.time() - t0, 1)}


def main():
    out = {"attack": "A8", "claim": "K2", "seed": SEED, "reps": REPS,
           "threshold": ("OVERTURNED if U_max > +1.50 per 1,000; WEAKENED if U_max in "
                         "(+0.58, +1.50]; SURVIVES if U_max <= +0.58")}
    p = Panel()
    start, end = win_days("post")
    alive = p.alive(start)
    y = p.y_open(start, end)
    age = p.age(start)
    sir = sirens()
    exp_c = cohort_communes("flood2023", clean_only=True)
    ctl_c = control_communes()
    e_lut, ne = lut_of(p.vidx, exp_c, p.NV)
    c_lut, nc = lut_of(p.vidx, ctl_c, p.NV)
    me = alive & (e_lut[p.commune] >= 0)
    mc = alive & (c_lut[p.commune] >= 0)

    # ---- 1. firm geometry
    key = sir.astype(np.int64) * np.int64(p.NV + 2) + p.commune.astype(np.int64)
    u = np.unique(key)
    su = u // np.int64(p.NV + 2)
    us, cnt = np.unique(su, return_counts=True)
    multi = us[cnt > 1]
    del key, u, su
    is_multi_e = np.isin(sir[me], multi)
    ye = y[me]
    ue_, ie_ = np.unique(sir[me], return_inverse=True)
    rows_per = np.bincount(ie_)
    out["firm_geometry"] = {
        "f_share_exposed_rows_multicommune_siren": float(is_multi_e.mean()),
        "g_share_exposed_openings_from_multicommune_siren":
            float(is_multi_e[ye].mean()) if ye.sum() else float("nan"),
        "n_exposed_rows": int(me.sum()), "n_exposed_openings": int(ye.sum()),
        "n_distinct_exposed_sirens": int(len(ue_)),
        "mean_exposed_rows_per_siren": float(rows_per.mean()),
        "max_exposed_rows_per_siren": int(rows_per.max()),
        "n_sirens_universe_multicommune": int(len(multi)),
        "definition": ("multi-commune SIREN = more than one distinct commune among "
                       "its establishments anywhere in the frozen universe")}
    print("A8 geometry:", json.dumps(out["firm_geometry"]))
    del is_multi_e, ue_, ie_, rows_per

    ycols = {"y": y}
    exp = RowArm(p, p.commune, e_lut, me, age, sir, ycols)
    ctl = RowArm(p, p.commune, c_lut, mc, age, sir, ycols)

    # ---- positive control 1: claim FALSE (500 firms spanning communes carry all)
    rng = np.random.default_rng(SEED)
    n_e = exp.n_rows
    exp_codes_arr = np.asarray([p.vidx[c] for c in sorted(exp_c) if c in p.vidx],
                               dtype=np.int32)
    cf_comm = rng.choice(exp_codes_arr, size=n_e)
    cf_sid = rng.integers(0, 500, size=n_e)
    firm_hit = rng.random(500) < 0.03
    cf_y = firm_hit[cf_sid]
    # rebuild the exposed arm from the synthetic columns, same row count
    cf_exp = _synthetic_arm(p, me, age, cf_comm, np.int64(10**12) + cf_sid, cf_y)
    cf = run(cf_exp, ctl, e_lut, ne, c_lut, nc, "claim_false")
    cf["required"] = "OVERTURNED"
    cf["n_firms"], cf["n_firms_hit"] = 500, int(firm_hit.sum())
    out["control_claim_false"] = cf
    print("A8 CF:", cf["verdict"], "U_max", round(cf["U_max"], 4),
          "widths a/b/c", [round(cf[k], 3) for k in ("width_a", "width_b", "width_c")])

    # ---- positive control 2: claim TRUE (every row its own SIREN, iid outcomes)
    rng = np.random.default_rng(SEED)
    ct_ye = rng.random(exp.n_rows) < OBS_P1
    ct_yc = rng.random(ctl.n_rows) < OBS_P0
    ct_exp = _synthetic_arm(p, me, age, exp.commune_code,
                            np.int64(2 * 10**12) + np.arange(exp.n_rows), ct_ye,
                            cell=exp.cell)
    ct_ctl = _synthetic_arm(p, mc, age, ctl.commune_code,
                            np.int64(3 * 10**12) + np.arange(ctl.n_rows), ct_yc,
                            cell=ctl.cell)
    ct = run(ct_exp, ct_ctl, e_lut, ne, c_lut, nc, "claim_true")
    ct["required"] = "SURVIVES"
    out["control_claim_true"] = ct
    print("A8 CT:", ct["verdict"], "U_max", round(ct["U_max"], 4),
          "delta", round(ct["delta_per_1000"], 4))

    admissible = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    out["admissible"] = bool(admissible)

    # ---- real data
    real = run(exp, ctl, e_lut, ne, c_lut, nc, "real")
    ok = (abs(real["ci_a_commune"][0] - FROZEN_CI[0]) < 5e-4
          and abs(real["ci_a_commune"][1] - FROZEN_CI[1]) < 5e-4)
    real["scheme_a_reproduces_frozen"] = bool(ok)
    real["frozen_ci"] = FROZEN_CI
    out["real"] = real
    out["void"] = bool(not ok)
    out["verdict"] = ("VOID" if not ok else
                      (real["verdict"] if admissible else "INADMISSIBLE"))
    print("A8 REAL:", out["verdict"], "delta", round(real["delta_per_1000"], 5),
          "U", [round(real[k][1], 5) for k in
                ("ci_a_commune", "ci_b_siren", "ci_c_twoway")],
          "U_max", round(real["U_max"], 5), real["U_max_scheme"])
    (V2OUT / "a8.json").write_text(json.dumps(out, indent=2))


def _synthetic_arm(p, mask, age, commune_code, siren_ids, yvals, cell=None):
    """Assemble a RowArm-shaped object from explicit columns (same row count)."""
    class _A:
        pass
    a = _A()
    if cell is None:
        size = p.size_lut[commune_code]
        cell = (((p.section[mask].astype(np.int64) * 4 + age[mask].astype(np.int64))
                 * 4) + size.astype(np.int64)).astype(np.int32)
    order = np.argsort(siren_ids, kind="stable")
    a.cell = cell[order]
    a.siren = siren_ids[order]
    a.commune_code = commune_code[order].astype(np.int32)
    a.y = {"y": yvals[order]}
    a.n_rows = int(a.cell.size)
    a.u_siren, inv = np.unique(a.siren, return_inverse=True)
    a.sid = inv.astype(np.int64)
    a.n_siren = int(a.u_siren.size)
    a.counts = np.bincount(a.sid, minlength=a.n_siren).astype(np.float64)
    a.ev = {"y": np.nonzero(a.y["y"])[0]}
    a.ev_cell = {"y": a.cell[a.ev["y"]]}
    a.ev_sid = {"y": a.sid[a.ev["y"]]}
    a.ev_comm = {"y": a.commune_code[a.ev["y"]]}
    a.agg = RowArm.agg.__get__(a, type(a))
    a.w_siren = RowArm.w_siren.__get__(a, type(a))
    return a


if __name__ == "__main__":
    main()
