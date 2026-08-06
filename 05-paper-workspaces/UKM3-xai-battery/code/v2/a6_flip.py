"""A6. TOP-DRIVER FLIP UNDER PERMUTATION NOISE. Targets C4."""
import os

# Single-threaded BLAS/OpenMP, set BEFORE numpy/sklearn/xgboost are imported. The
# parent must never spawn OpenMP threads, because the worker pool forks from it and
# a fork inheriting OpenMP locks deadlocks on macOS.
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS", "XGBOOST_NTHREAD"):
    os.environ[_v] = "1"

import inspect                                                   # noqa: E402
import json                                                      # noqa: E402
import multiprocessing as mp                                     # noqa: E402
import time                                                      # noqa: E402

import numpy as np                                               # noqa: E402

import common as C
from explainers import permutation_importance_global as gimp

t0 = time.time()
N_REPEATS = inspect.signature(gimp).parameters["n_repeats"].default  # released call
R = max(30, 10 * N_REPEATS)
STORE = {}


def _init():
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
              "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
        os.environ[v] = "1"


def _task(arg):
    key, seed = arg
    z, name = STORE[key]
    return key, seed, gimp(z, name, seed=seed).tolist()


def run_pool(tasks, nproc=8):
    ctx = mp.get_context("fork")
    out, done, t = {}, 0, time.time()
    with ctx.Pool(nproc, initializer=_init) as p:
        for key, seed, imp in p.imap_unordered(_task, tasks, chunksize=1):
            out.setdefault(key, {})[seed] = np.asarray(imp, float)
            done += 1
            if done % 25 == 0:
                print(f"    {done}/{len(tasks)} runs, {round(time.time()-t)}s",
                      flush=True)
    return out


def summarise(imps):
    """rank-1 feature per seed, and the rank1-rank2 gap."""
    r1, gaps = [], []
    for s in sorted(imps):
        v = imps[s]
        o = np.argsort(-v)
        r1.append(C.FEATURES[int(o[0])])
        gaps.append(float(v[o[0]] - v[o[1]]))
    return r1, float(np.mean(gaps)), float(np.std(gaps))


def persistence(r1_a, r1_b):
    """Fraction of seeds showing the pair's modal rank-1 transition."""
    ma = max(set(r1_a), key=r1_a.count)
    mb = max(set(r1_b), key=r1_b.count)
    if ma == mb:
        return 0.0, ma, mb
    hits = sum(1 for a, b in zip(r1_a, r1_b) if a == ma and b == mb)
    return hits / len(r1_a), ma, mb


def literal(r1_a, r1_b, f_from="credit_score", f_to="original_interest_rate"):
    return sum(1 for a, b in zip(r1_a, r1_b)
               if a == f_from and b == f_to) / len(r1_a)


def verdict(p_sc, p_mlp):
    lo = min(p_sc, p_mlp)
    if lo < 0.80:
        return "OVERTURNED"
    if lo < 0.95:
        return "WEAKENED"
    return "SURVIVES"


def main():
    st = C.base_state()
    base = st["base"]
    ADJ = ("scorecard", "mlp")          # the two models C4 says flip
    print(f"n_repeats(released)={N_REPEATS} -> R={R} independent permutation seeds")
    rng = np.random.default_rng(C.SEED)
    n_tr = len(st["ytr_pre"])
    for name in C.MODELS:
        STORE[f"pre|{name}"] = (base, name)
        STORE[f"gfc|{name}"] = (C.fit_single_zoo(name, st["Xtr_gfc"], st["ytr_gfc"],
                                                 base, seed=C.SEED), name)
    for name in ADJ:
        idx = rng.integers(0, n_tr, size=n_tr)
        STORE[f"boot|{name}"] = (C.fit_single_zoo(name, st["Xtr_pre"][idx],
                                                  st["ytr_pre"][idx], base,
                                                  seed=C.BOOT_SEED0), name)
        Xn = st["Xtr_pre"].copy()
        Xn[:, base.idx("credit_score")] = rng.normal(size=n_tr)
        STORE[f"noise|{name}"] = (C.fit_single_zoo(name, Xn, st["ytr_pre"], base,
                                                   seed=C.SEED), name)
    tasks = [(k, s) for k in STORE for s in range(R)]
    print(f"{len(STORE)} fitted models x {R} seeds = {len(tasks)} importance runs",
          flush=True)
    imps = run_pool(tasks)
    print(f"pool done {round(time.time()-t0,1)}s", flush=True)

    res = {"R": R, "n_repeats_released": N_REPEATS, "models": {}, "gaps": {}}
    r1 = {}
    for k in STORE:
        r1[k], gm, gs = summarise(imps[k])
        res["gaps"][k] = {"rank1_minus_rank2_mean": gm, "rank1_minus_rank2_sd": gs,
                          "modal_rank1": max(set(r1[k]), key=r1[k].count),
                          "rank1_distribution": {f: r1[k].count(f)
                                                 for f in set(r1[k])}}
    p_att = {}
    for name in C.MODELS:
        p, ma, mb = persistence(r1[f"pre|{name}"], r1[f"gfc|{name}"])
        lit = literal(r1[f"pre|{name}"], r1[f"gfc|{name}"])
        p_att[name] = lit
        res["models"][name] = {"modal_from": ma, "modal_to": mb,
                               "persistence_modal": p,
                               "persistence_credit_score_to_rate": lit}
        print(f"{name:10s} modal {ma} -> {mb}  persistence(modal)={p:.3f} "
              f"persistence(cs->rate)={lit:.3f}")

    c1, c2 = {}, {}
    for name in ADJ:
        p1, a1, b1 = persistence(r1[f"pre|{name}"], r1[f"boot|{name}"])
        p2, a2, b2 = persistence(r1[f"pre|{name}"], r1[f"noise|{name}"])
        c1[name] = {"persistence": p1, "from": a1, "to": b1}
        c2[name] = {"persistence": p2, "from": a2, "to": b2}
        print(f"CTRL1 {name:10s} pre vs bootstrap-retrain: {a1}->{b1} p={p1:.3f}")
        print(f"CTRL2 {name:10s} pre vs noise-credit_score: {a2}->{b2} p={p2:.3f}")
    res["control1_claim_false"] = c1
    res["control2_claim_true"] = c2
    res["control1_pass"] = bool(verdict(c1["scorecard"]["persistence"],
                                        c1["mlp"]["persistence"]) == "OVERTURNED")
    res["control2_pass"] = bool(verdict(c2["scorecard"]["persistence"],
                                        c2["mlp"]["persistence"]) == "SURVIVES")
    res["admissible"] = bool(res["control1_pass"] and res["control2_pass"])
    print(f"CONTROL1 pass={res['control1_pass']}  CONTROL2 pass={res['control2_pass']}")
    res["verdict"] = (verdict(p_att["scorecard"], p_att["mlp"])
                      if res["admissible"] else "INADMISSIBLE")
    print("A6 VERDICT:", res["verdict"])
    (C.ATT / "out").mkdir(exist_ok=True)
    (C.ATT / "out" / "a6.json").write_text(json.dumps(res, indent=2, default=float))
    print(f"done {round(time.time()-t0,1)}s")


if __name__ == "__main__":
    main()
