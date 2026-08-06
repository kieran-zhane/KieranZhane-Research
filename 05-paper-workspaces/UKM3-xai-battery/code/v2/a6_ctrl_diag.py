"""DIAGNOSTIC for A6's claim-true control. NOT an adjudicated result.

The registered control 2 replaces `credit_score` with "independent noise" so that
"credit_score cannot be rank one". Implemented literally with a standard normal, the
column changes SCALE as well as signal: the scaler is refit on a mean-0 sd-1 column, so
real credit scores of 600 to 800 enter prediction at ~600 to 800 standardised units and
credit_score becomes rank one by scale artefact, defeating the control's own stated
precondition. This diagnostic re-runs the control with scale-matched independent noise (a
random permutation of the column, identical marginal, dependence destroyed) and reports
whether the precondition then holds. A6's registered verdict is unchanged by this file.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS", "XGBOOST_NTHREAD"):
    os.environ[_v] = "1"

import json                                                      # noqa: E402
import multiprocessing as mp                                     # noqa: E402
import time                                                      # noqa: E402

import numpy as np                                               # noqa: E402

import common as C                                               # noqa: E402
import a6_flip as A                                              # noqa: E402

t0 = time.time()
ADJ = ("scorecard", "mlp")


def main():
    st = C.base_state()
    base = st["base"]
    j = base.idx("credit_score")
    rng = np.random.default_rng(C.SEED)
    A.STORE.clear()
    for name in ADJ:
        A.STORE[f"pre|{name}"] = (base, name)
        Xp = st["Xtr_pre"].copy()
        Xp[:, j] = rng.permutation(Xp[:, j])       # scale-matched independent noise
        A.STORE[f"perm|{name}"] = (
            C.fit_single_zoo(name, Xp, st["ytr_pre"], base, seed=C.SEED), name)
    tasks = [(k, s) for k in A.STORE for s in range(A.R)]
    print(f"{len(A.STORE)} models x {A.R} seeds = {len(tasks)} runs", flush=True)
    imps = A.run_pool(tasks, nproc=8)
    out = {"note": "diagnostic only; does not change A6's registered verdict",
           "R": A.R, "models": {}}
    for name in ADJ:
        r1a, _, _ = A.summarise(imps[f"pre|{name}"])
        r1b, gm, gs = A.summarise(imps[f"perm|{name}"])
        p, ma, mb = A.persistence(r1a, r1b)
        out["models"][name] = {
            "modal_from": ma, "modal_to": mb, "persistence": p,
            "precondition_credit_score_not_rank1": bool(mb != "credit_score"),
            "rank1_distribution_noise_model": {f: r1b.count(f) for f in set(r1b)}}
        print(f"{name:10s} {ma} -> {mb}  persistence={p:.3f}  "
              f"precondition_ok={mb != 'credit_score'}")
    out["would_pass_control2"] = bool(
        A.verdict(out["models"]["scorecard"]["persistence"],
                  out["models"]["mlp"]["persistence"]) == "SURVIVES")
    print("scale-matched control 2 would return SURVIVES:", out["would_pass_control2"])
    (C.ATT / "out" / "a6_ctrl_diag.json").write_text(json.dumps(out, indent=2,
                                                               default=float))
    print(f"done {round(time.time()-t0,1)}s")


if __name__ == "__main__":
    mp.freeze_support()
    main()
