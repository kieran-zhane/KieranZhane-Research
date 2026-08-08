"""Build and run BOTH controls for A3 to A6, gate them, then run the real attacks.

Nothing about the real grid is looked at before the gate is decided.
"""
from __future__ import annotations

import json
import pickle
import sys
import time
from pathlib import Path

import numpy as np
from sklearn.isotonic import IsotonicRegression

sys.path.insert(0, str(Path(__file__).resolve().parent))
import attacks_a3_a6 as A  # noqa: E402
import grid_core as G  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "results"
# the 233 MB regenerable grid pickle lives OUTSIDE results/ (large-intermediate rule)
GRID_DIR = Path(__file__).resolve().parents[2] / "data" / "processed"
SEED = 0
t0 = time.time()
CTRL = "calm_control"


def log(*a):
    print(*a, f"({time.time()-t0:.0f}s)", flush=True)


# --------------------------------------------------------------------------- #
def ici_of(c):
    return G.ici_binned(c["rep"], c["pos"], c["neg"])


def _recell(c, newrep):
    o = np.argsort(newrep, kind="mergesort")
    rep = newrep[o]
    pos, neg = c["pos"][o], c["neg"][o]
    w = (pos + neg).astype(np.float64)
    return dict(idx=c["idx"][o], pos=pos, neg=neg, rep=rep, n=c["n"], ev=c["ev"],
                sum_p=float(np.sum(rep * w)))


def scale_probs(c, k):
    """Multiply every predicted probability in the cell by k."""
    return _recell(c, np.clip(np.asarray(c["rep"]) * k, 1e-12, 1 - 1e-12))


def iso_pull(c_out, c_ctrl, target, seed, frac=0.8):
    """Isotonic anchor plus a bisected perturbation: p' = iso(p) + s*(p - iso(p)).

    s = 0 gives a perfectly in-cell-calibrated prediction (index ~ 0); s = 1 gives
    the raw prediction back. Bisection puts the cell's index at the control's index
    plus 0.8 * target, so the cell's index CHANGE is inside `target` by
    construction. Operates on the binned sufficient statistic, which is exact.
    """
    base = ici_of(c_ctrl)
    rep = np.asarray(c_out["rep"], float)
    pos, neg = c_out["pos"], c_out["neg"]
    w = (pos + neg).astype(np.float64)
    iso = IsotonicRegression(y_min=0, y_max=1, out_of_bounds="clip")
    iso.fit(rep, pos / w, sample_weight=w)
    q = np.clip(iso.predict(rep), 1e-12, 1 - 1e-12)
    goal = base + frac * target

    def ici_s(s):
        nr = np.clip(q + s * (rep - q), 1e-12, 1 - 1e-12)
        o = np.argsort(nr, kind="mergesort")
        return G.ici_binned(nr[o], pos[o], neg[o])
    lo, hi = 0.0, 40.0
    if (ici_s(hi) or 0.0) < goal:
        s = hi
    else:
        for _ in range(45):
            mid = 0.5 * (lo + hi)
            if (ici_s(mid) or 0.0) < goal:
                lo = mid
            else:
                hi = mid
        s = 0.5 * (lo + hi)
    _ = seed
    return _recell(c_out, np.clip(q + s * (rep - q), 1e-12, 1 - 1e-12))


def synth_a5(base_rate, factor, n, seed):
    rng = np.random.default_rng(seed)
    y = rng.random(n) < base_rate
    z = rng.normal(size=n)
    p0 = base_rate * np.exp(0.5 * z - 0.125)          # mean about base_rate
    return A.rebin(np.clip(p0 * factor, 1e-9, 1 - 1e-9), y)


# --------------------------------------------------------------------------- #
def main() -> None:
    with open(GRID_DIR / "v2_grid.pkl", "rb") as fh:
        D = pickle.load(fh)
    fams, S, TR, GR = D["families"], D["S"], D["transitions"], D["groups"]
    EVAL = [g for g in GR if g != "calm_train"]
    t01 = (S["CUR"], S["D30"])
    t25 = (S["D90"], D["states"].index("CREDIT_EVENT"))
    t23 = (S["D90"], S["FMOD"])
    log(f"[grid] families={fams} groups={GR} eval={EVAL} t01={t01} "
        f"t25={t25} t23={t23} transitions={len(TR)}")
    grid01 = {(f, g): D["cells"][(f, g, *t01)] for f in fams for g in EVAL
              if (f, g, *t01) in D["cells"]}
    grid25 = {(f, g): D["cells"][(f, g, *t25)] for f in fams for g in EVAL
              if (f, g, *t25) in D["cells"]}
    res = {"grid_shape": {"families": fams, "eval_groups": EVAL,
                          "n_cells_01": len(grid01), "n_cells_25": len(grid25)}}

    # ---- reproduction check against the SHIPPED results file --------------- #
    ship = json.loads((OUT / "calibration_by_regime.SHIPPED.json").read_text())
    rep, worst = {}, 0.0
    for (f, g, ff, tt), a in D["res"].items():
        e = ship["models"].get(f, {}).get(g, {}).get(f"{ff}->{tt}")
        mine = a.get("auc_reservoir")
        if not e or e.get("auc") is None or mine is None:
            continue
        rep[f"{f}|{g}|{ff}->{tt}"] = [e["auc"], mine, mine - e["auc"]]
        worst = max(worst, abs(mine - e["auc"]))
    res["reproduction"] = {"max_abs_auc_diff_vs_shipped": worst,
                           "n_compared": len(rep), "cells": rep}
    log(f"[repro] {len(rep)} shipped AUC cells, max |diff| = {worst:.5f}")

    # =============== A3 CONTROLS ========================================== #
    keys = sorted(grid01, key=lambda k: (k[0], k[1]))
    cf = dict(grid01)
    cf[keys[0]] = A.blend_to(grid01[keys[0]], 0.675, 0.685, SEED)
    r_cf = A.a3_attack(cf)
    log(f"[A3 ctrl FALSE] {r_cf['verdict']} m={r_cf['m']:.4f} at {r_cf['argmin']}")
    ct = {k: A.blend_to(c, 0.760, 0.830, SEED + i)
          for i, (k, c) in enumerate(sorted(grid01.items()))}
    r_ct = A.a3_attack(ct)
    log(f"[A3 ctrl TRUE ] {r_ct['verdict']} m={r_ct['m']:.4f} M={r_ct['M']:.4f}")
    a3_ok = r_cf["verdict"] == "OVERTURNED" and r_ct["verdict"] == "SURVIVES"
    res["A3_control"] = {"claim_false": r_cf["verdict"], "claim_true": r_ct["verdict"],
                         "cf_m": r_cf["m"], "ct_m": r_ct["m"], "ct_M": r_ct["M"],
                         "gate": "ADMISSIBLE" if a3_ok else "INADMISSIBLE"}

    # =============== A4 CONTROLS ========================================== #
    og = [g for g in EVAL if g != CTRL]
    cf4 = dict(grid01)
    k4 = ("gbm", sorted(og)[0])
    if k4 in cf4:
        cf4[k4] = scale_probs(grid01[k4], 1.5)
    r4cf = A.a4_attack(cf4, CTRL)
    log(f"[A4 ctrl FALSE] {r4cf['verdict']} d_b={r4cf['d_boosted']}")
    TARGETS = {"gbm": 0.0001, "mlp_hazard": 0.0002, "mnl_hazard": 0.0003}
    STATED = {"gbm": 0.0008, "mlp_hazard": 0.0020, "mnl_hazard": 0.0094}
    ct4a, ct4b = dict(grid01), dict(grid01)
    for i, f in enumerate(fams):
        if (f, CTRL) not in grid01:
            continue
        for j, g in enumerate(og):
            if (f, g) not in grid01:
                continue
            ct4a[(f, g)] = iso_pull(grid01[(f, g)], grid01[(f, CTRL)],
                                    TARGETS[f], SEED + 100 * i + j)
            ct4b[(f, g)] = iso_pull(grid01[(f, g)], grid01[(f, CTRL)],
                                    STATED[f], SEED + 200 * i + j, frac=0.99)
    r4a = A.a4_attack(ct4a, CTRL)
    r4b = A.a4_attack(ct4b, CTRL)
    log(f"[A4 ctrl TRUE-a<0.0004] {r4a['verdict']} "
        f"d=({r4a['d_boosted']},{r4a['d_neural']},{r4a['d_multinomial']})")
    log(f"[A4 ctrl TRUE-b=stated] {r4b['verdict']} "
        f"d=({r4b['d_boosted']},{r4b['d_neural']},{r4b['d_multinomial']})")
    a4_ok = r4cf["verdict"] == "OVERTURNED" and (
        r4a["verdict"] == "SURVIVES" or r4b["verdict"] == "SURVIVES")
    res["A4_control"] = {"claim_false": r4cf["verdict"],
                         "claim_true_below0004": r4a["verdict"],
                         "claim_true_at_stated": r4b["verdict"],
                         "d_true_a": [r4a["d_boosted"], r4a["d_neural"],
                                      r4a["d_multinomial"]],
                         "d_true_b": [r4b["d_boosted"], r4b["d_neural"],
                                      r4b["d_multinomial"]],
                         "gate": "ADMISSIBLE" if a4_ok else "INADMISSIBLE"}

    # =============== A5 CONTROLS ========================================== #
    N5 = 200_000
    g_false = {("gbm", CTRL): synth_a5(0.04, 1.3, N5, SEED)}
    g_true = {("gbm", CTRL): synth_a5(0.04, 1.3, N5, SEED)}
    for j, g in enumerate(og):
        g_false[("gbm", g)] = synth_a5(0.006, 4.0, N5, SEED + 10 + j)
        g_true[("gbm", g)] = synth_a5(0.006, 1.1, N5, SEED + 10 + j)
    r5cf = A.a5_attack(g_false, CTRL, {})
    r5ct = A.a5_attack(g_true, CTRL, {})
    log(f"[A5 ctrl FALSE] {r5cf['verdict']} worse={r5cf['n_worse']}")
    log(f"[A5 ctrl TRUE ] {r5ct['verdict']} worse={r5ct['n_worse']}")
    a5_ok = r5cf["verdict"] == "OVERTURNED" and r5ct["verdict"] == "SURVIVES"
    res["A5_control"] = {"claim_false": r5cf["verdict"], "claim_true": r5ct["verdict"],
                         "gate": "ADMISSIBLE" if a5_ok else "INADMISSIBLE"}

    # =============== A6 CONTROLS ========================================== #
    rl = D["rowlvl"]
    ce = D["states"].index("CREDIT_EVENT")
    store_ctrl_true, store_cf1, store_cf2 = {}, {}, {}
    rng = np.random.default_rng(SEED)
    for r in EVAL:
        mk = rl["grp"] == r
        if mk.sum() < 500:
            continue
        ids = rl["rid"][mk]
        age = rl["age"][mk]
        y = (rl["to"][mk] == ce)
        if y.sum() < 20 or (~y).sum() < 20:
            continue
        # claim-true: one shared index array, synthetic scores at 0.495/0.600/0.700
        # (the register's three targets, matched to families by the abstract's own
        # family-to-range assignment, which A.ABS_RANGES holds)
        A6_TGT = {"gbm": 0.495, "mnl_hazard": 0.600, "mlp_hazard": 0.700}
        for f in fams:
            tgt = A6_TGT[f]
            lo, hi = -30.0, 30.0
            z = rng.normal(size=len(y))
            for _ in range(40):
                mid = 0.5 * (lo + hi)
                a = A._auc(z + mid * y, y)
                if a is None:
                    break
                if a < tgt:
                    lo = mid
                else:
                    hi = mid
            sc = z + 0.5 * (lo + hi) * y
            store_ctrl_true[(f, r, t25)] = {"ids": ids, "p": sc, "y": y}
            if f == "mlp_hazard":
                store_ctrl_true[(f, r, t25)]["nocorr"] = sc
        # claim-false 1: disjoint loan-age fifths for neural vs boosted
        q20, q80 = np.quantile(age, 0.2), np.quantile(age, 0.8)
        for f in fams:
            sel = (age <= q20) if f == "gbm" else ((age >= q80) if f == "mlp_hazard"
                                                   else np.ones(len(age), bool))
            d = {"ids": ids[sel], "p": rl[f][mk][sel, ce], "y": y[sel]}
            if f == "mlp_hazard":
                d["nocorr"] = rl["mlp_hazard__nocorr"][mk][sel, ce]
            store_cf1[(f, r, t25)] = d
        # claim-false 2: labels permuted in every cell, identical rows retained
        rr = np.random.default_rng(SEED + 7)
        yp = rr.permutation(y)
        for f in fams:
            d = {"ids": ids, "p": rl[f][mk][:, ce], "y": yp}
            if f == "mlp_hazard":
                d["nocorr"] = rl["mlp_hazard__nocorr"][mk][:, ce]
            store_cf2[(f, r, t25)] = d
    r6ct = A.a6_attack(store_ctrl_true, B=200, range_trans=t25)
    r6f1 = A.a6_attack(store_cf1, B=200, range_trans=t25)
    r6f2 = A.a6_attack(store_cf2, B=200, range_trans=t25)
    log(f"[A6 ctrl TRUE ] {r6ct['verdict']} inter={r6ct['intersection_min']:.4f} "
        f"ranges={r6ct['ranges']}")
    log(f"[A6 ctrl FALSE-rows] {r6f1['verdict']} inter={r6f1['intersection_min']:.4f}")
    log(f"[A6 ctrl FALSE-perm] {r6f2['verdict']} legs={r6f2['legs']}")
    a6_ok = (r6ct["verdict"] == "SURVIVES" and r6f1["verdict"] == "OVERTURNED"
             and r6f2["verdict"] == "OVERTURNED")
    res["A6_control"] = {"claim_true": r6ct["verdict"],
                         "claim_false_rowsets": r6f1["verdict"],
                         "claim_false_permutation": r6f2["verdict"],
                         "ct_ranges": r6ct["ranges"],
                         "gate": "ADMISSIBLE" if a6_ok else "INADMISSIBLE"}

    log("GATES: " + json.dumps({k: res[k]["gate"] for k in
                                ("A3_control", "A4_control", "A5_control",
                                 "A6_control")}))

    # =============== REAL RUNS (only for attacks that passed the gate) ==== #
    if a3_ok:
        evs = sorted({int(c["ev"]) for c in grid01.values()})
        floors = sorted({int(x) for x in np.quantile(
            [e for e in evs if e > 0], [0.0, 0.25, 0.5, 0.75, 1.0])}
            | {10, 20, 30, 40})
        floors = [f for f in floors if 5 < f < 50] or [10, 20, 30, 40]
        res["A3"] = A.a3_attack(grid01, floors=floors)
        log(f"[A3 REAL] {res['A3']['verdict']} m={res['A3']['m']:.4f}"
            f"@{res['A3']['argmin']} M={res['A3']['M']:.4f}@{res['A3']['argmax']}")
    if a4_ok:
        res["A4"] = A.a4_attack(grid01, CTRL)
        log(f"[A4 REAL] {res['A4']['verdict']} d_b={res['A4']['d_boosted']:.5f} "
            f"d_n={res['A4']['d_neural']:.5f} d_m={res['A4']['d_multinomial']:.5f} "
            f"cuts={res['A4']['winning_cut']}")
    if a5_ok:
        comp = {}
        for (f, t) in TR:
            for fam in fams:
                kc = (fam, CTRL, f, t)
                if kc not in D["cells"]:
                    continue
                cc = D["cells"][kc]
                i0 = ici_of(cc)
                f0 = cc["ev"] / cc["n"] if cc["n"] else None
                for g in og:
                    kk = (fam, g, f, t)
                    if kk not in D["cells"]:
                        continue
                    c2 = D["cells"][kk]
                    i1 = ici_of(c2)
                    f1 = c2["ev"] / c2["n"] if c2["n"] else None
                    if None in (i0, i1, f0, f1):
                        continue
                    comp[f"{fam}|{g}|{f}->{t}"] = (i1 - i0, f1 - f0)
        res["A5"] = A.a5_attack(grid25, CTRL, comp)
        log(f"[A5 REAL] {res['A5']['verdict']} s_ctrl={res['A5']['s_ctrl']} "
            f"worse={res['A5']['worse_cells']} rho={res['A5']['rank_corr']}")
    if a6_ok:
        store = {}
        for tr, tt in ((t25, ce), (t23, S["FMOD"])):
            for r in EVAL:
                mk = rl["grp"] == r
                if not mk.any():
                    continue
                y = (rl["to"][mk] == tt)
                for f in fams:
                    key = (f, r, tr)
                    rk = (f, r, *tr)
                    ids = (D["res"][rk]["ids"] if rk in D["res"]
                           else rl["rid"][mk])
                    if len(ids) == 0:
                        continue
                    sel = np.isin(rl["rid"][mk], ids)
                    d = {"ids": rl["rid"][mk][sel], "p": rl[f][mk][sel, tt],
                         "y": y[sel]}
                    if f == "mlp_hazard":
                        d["nocorr"] = rl["mlp_hazard__nocorr"][mk][sel, tt]
                    store[key] = d
        ev6 = sorted({int(v["y"].sum()) for v in store.values()})
        fl6 = sorted({int(x) for x in np.quantile(
            [e for e in ev6 if e > 0], [0.0, 0.25, 0.5, 0.75, 1.0])}
            | {10, 20, 30, 40})
        fl6 = [f for f in fl6 if 5 < f < 50] or [10, 20, 30, 40]
        res["A6"] = A.a6_attack(store, B=200, range_trans=t25, floors=fl6)
        log(f"[A6 REAL] {res['A6']['verdict']} inter={res['A6']['intersection_min']} "
            f"ranges={res['A6']['ranges']} gaps={res['A6']['range_gap_vs_abstract']}")

    (OUT / "v2_a3_a6.json").write_text(json.dumps(res, indent=1, default=float))
    log("wrote results/v2_a3_a6.json")


if __name__ == "__main__":
    main()
