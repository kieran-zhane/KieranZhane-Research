"""A4. RANK-ONE REASON CHANGE RATE. Targets C3 ("one in seven")."""
import json
import time
from itertools import product

import numpy as np

import common as C
import explainers as E

t0 = time.time()
B = C.B_RETRAIN                      # released stability-arm B = 8
LO, HI = 0.10, 0.19


def rank1(A):
    return np.asarray(E.topk_indices(A, k=1, by="signed"))[:, 0]


def change_rate(A_ref, A_other):
    return float(np.mean(rank1(A_ref) != rank1(A_other)))


def dist_outside(r):
    return max(LO - r, r - HI, 0.0)


def main():
    st = C.base_state()
    base = st["base"]
    # DERIVED grid: models from the released zoo constructor, methods from the
    # explainer registry, k from the released constants.
    models = list(C.MODELS)
    methods = [m for m in C.METHODS if m in E.ALL_PERINSTANCE_METHODS]
    ks = [C.TOPK, C.TOPK_ALT]
    grid = list(product(models, methods, ks))
    print(f"DERIVED grid ({len(grid)} cells): models={models} methods={methods} k={ks}")
    res = {"grid": [{"model": a, "method": b, "k": c} for a, b, c in grid],
           "B": B, "interval": [LO, HI], "cells": {},
           "note_k_inert": "rank-1 change is k-invariant by definition; the k axis "
                           "is enumerated as registered and reported for every cell",
           "control1_claim_false": {}, "control2_claim_true": {}}

    for name in models:
        Xs = C.rejected_instances(base, name, C.N_STABILITY, seed=C.SEED + 1)
        A_pre = E.compute_attributions(base, name, Xs, methods=C.METHODS, seed=C.SEED)
        z_gfc = C.fit_single_zoo(name, st["Xtr_gfc"], st["ytr_gfc"], base, seed=C.SEED)
        A_gfc = E.compute_attributions(z_gfc, name, Xs, methods=C.METHODS, seed=C.SEED)
        z_boot = C.bootstrap_zoos(name, base, B, seed0=C.BOOT_SEED0)
        A_boot = [E.compute_attributions(zb, name, Xs, methods=C.METHODS, seed=C.SEED)
                  for zb in z_boot]
        for meth in methods:
            f_reg = change_rate(A_pre[meth], A_gfc[meth])
            f_b = [change_rate(A_pre[meth], Ab[meth]) for Ab in A_boot]
            R = f_reg - float(np.mean(f_b))
            for k in ks:
                res["cells"][f"{name}|{meth}|k{k}"] = {
                    "f_regime": f_reg, "f_boot_mean": float(np.mean(f_b)),
                    "f_boot_sd": float(np.std(f_b)), "net_rate_R": R,
                    "in_interval": bool(LO <= R <= HI)}
            print(f"  {name:10s} {meth:9s} f_regime={f_reg:.4f} f_boot={np.mean(f_b):.4f}"
                  f" R={R:+.4f} in[{LO},{HI}]={LO <= R <= HI}", flush=True)

            # CONTROL 1 (claim FALSE): crisis model := the pre-crisis model.
            if name == "scorecard":
                f0 = change_rate(A_pre[meth], A_pre[meth])
                res["control1_claim_false"][meth] = {
                    "f_regime": f0, "net_rate_R": f0 - float(np.mean(f_b)),
                    "in_interval": bool(LO <= f0 - float(np.mean(f_b)) <= HI)}

        # CONTROL 2 (claim TRUE): rank1/rank2 swapped for 14.3% of applicants.
        if name == "scorecard":
            for meth in methods:
                A = np.asarray(A_pre[meth], float)
                Ap = A.copy()
                n = len(A)
                rng = np.random.default_rng(C.SEED)
                m = int(round(0.143 * n))
                sel = rng.choice(n, size=m, replace=False)
                ordr = np.argsort(-A, axis=1)
                for i in sel:
                    j1, j2 = ordr[i, 0], ordr[i, 1]
                    Ap[i, j1], Ap[i, j2] = A[i, j2], A[i, j1]
                r = change_rate(A, Ap)
                res["control2_claim_true"][meth] = {
                    "n": int(n), "n_swapped": int(m), "observed_rate": r,
                    "within_0.143_pm_0.02": bool(abs(r - 0.143) <= 0.02),
                    "in_interval": bool(LO <= r <= HI)}
                print(f"  CTRL2 {meth:9s} swapped {m}/{n} -> rate={r:.4f} "
                      f"ok={abs(r-0.143) <= 0.02}")

    c1 = res["control1_claim_false"]
    c2 = res["control2_claim_true"]
    res["control1_pass"] = all(not v["in_interval"] for v in c1.values())
    res["control2_pass"] = all(v["within_0.143_pm_0.02"] and v["in_interval"]
                               for v in c2.values())
    res["admissible"] = bool(res["control1_pass"] and res["control2_pass"])
    print(f"CONTROL1 pass={res['control1_pass']}  CONTROL2 pass={res['control2_pass']}")

    if res["admissible"]:
        sc = {m: res["cells"][f"scorecard|{m}|k{C.TOPK}"]["net_rate_R"] for m in methods}
        lf = max(sc, key=lambda m: (dist_outside(sc[m]),
                                    -min(sc[m] - LO, HI - sc[m])))
        res["scorecard_R_by_method"] = sc
        res["least_favourable_method"] = lf
        res["R_least_favourable"] = sc[lf]
        n_in = sum(LO <= v <= HI for v in sc.values())
        if not (LO <= sc[lf] <= HI):
            res["verdict"] = "OVERTURNED"
        elif n_in < len(methods):
            res["verdict"] = "WEAKENED"
        else:
            res["verdict"] = "SURVIVES"
        print(f"scorecard R by method: {sc}; least favourable = {lf} ({sc[lf]:+.4f})")
        print("A4 VERDICT:", res["verdict"])
    else:
        res["verdict"] = "INADMISSIBLE"
        print("A4 INADMISSIBLE")
    (C.ATT / "out").mkdir(exist_ok=True)
    (C.ATT / "out" / "a4.json").write_text(json.dumps(res, indent=2, default=float))
    print(f"done {round(time.time()-t0,1)}s")


if __name__ == "__main__":
    main()
