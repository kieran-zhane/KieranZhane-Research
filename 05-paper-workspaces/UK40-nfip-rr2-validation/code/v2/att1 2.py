"""ATT-1, for K2: dead-instrument test by injection.

Registered in attacks/ATTACK-REGISTER-V2.md section 4.  Solve lambda so an
injected RR2.0 rank-blend gives a point delta-AUC of exactly D*, then rerun the
identical tract-cluster bootstrap and ask whether the interval excludes zero.
OVERTURNED if it fails to exclude zero at D* = 0.10; WEAKENED if it excludes at
0.10 but not 0.05; SURVIVES if it excludes at 0.05.
"""

import numpy as np
import pandas as pd

from v2lib import (B, MIN_POL, SEED, Panel, bisect, excludes_zero, load_w1,
                   rank_blend)

TARGETS = [0.033, 0.05, 0.10]


def inject(p, lam):
    """RR2.0 arm only: blend the score's within-arm exposure-weighted rank with
    the realised claim-rate rank, then map back onto the observed within-arm
    score distribution."""
    s = p.score0.copy()
    m = p.rr2
    rate = np.divide(p.pos[m], p.expo[m], out=np.zeros(int(m.sum())),
                     where=p.expo[m] > 0)
    s[m] = rank_blend(p.score0[m], rate, p.expo[m], lam)
    return s


def run(df, tag, b=B, seed=SEED):
    p = Panel(df, min_pol=MIN_POL)
    base = p.delta()
    rec = {"tag": tag, "cells": p.n, "tracts": p.n_clusters,
           "baseline_delta": float(base), "targets": {}}

    def f(lam):
        return p.delta(score=inject(p, lam))

    for d_star in TARGETS:
        lam, got, ok = bisect(f, d_star, 0.0, 1.0, tol=0.002)
        sc = inject(p, lam)
        ci = p.boot_delta(b=b, seed=seed, score=sc)
        rec["targets"][str(d_star)] = {
            "lambda": float(lam), "delta_achieved": float(got),
            "solved": bool(ok), "ci_lo": ci["lo"], "ci_hi": ci["hi"],
            "se": ci["se"], "excludes_zero": excludes_zero(ci)}
        print(f"  [{tag}] D*={d_star:.3f} lambda={lam:.4f} "
              f"delta={got:+.4f} CI [{ci['lo']:+.4f}, {ci['hi']:+.4f}] "
              f"se={ci['se']:.4f} excl0={excludes_zero(ci)}"
              f"{'' if ok else '  (BISECTION UNSOLVED)'}", flush=True)

    e05 = rec["targets"]["0.05"]["excludes_zero"]
    e10 = rec["targets"]["0.1"]["excludes_zero"]
    rec["verdict"] = ("OVERTURNED" if not e10
                      else ("SURVIVES" if e05 else "WEAKENED"))
    print(f"  [{tag}] VERDICT {rec['verdict']}")
    return rec


def control_false_panel(df):
    """Claim false: the design has no power.  5 per cent seeded subsample of
    tracts, default_rng(0), both arms subsampled together."""
    rng = np.random.default_rng(SEED)
    tr = np.unique(df["tract"].astype(str).to_numpy())
    keep = set(rng.choice(tr, size=max(1, int(round(0.05 * len(tr)))),
                          replace=False).tolist())
    return df[df["tract"].astype(str).isin(keep)].reset_index(drop=True)


def control_true_panel(df):
    """Claim true: the design has power and there is no difference.  Resample
    the real tracts with replacement to ten times the tract count, each copy
    given a distinct tract identifier."""
    rng = np.random.default_rng(SEED)
    d = df.copy()
    d["tract"] = d["tract"].astype(str)
    groups = {t: g for t, g in d.groupby("tract", sort=True)}
    tr = np.array(sorted(groups))
    pick = rng.integers(0, len(tr), 10 * len(tr))
    parts = []
    for j, k in enumerate(pick):
        g = groups[tr[k]].copy()
        g["tract"] = g["tract"] + f"#{j}"
        parts.append(g)
    return pd.concat(parts, ignore_index=True)


def main():
    df = load_w1()
    print("ATT-1 (K2) dead-instrument test by injection")
    print(" CONTROL-FALSE: 5 per cent tract subsample (must OVERTURN)")
    cf = run(control_false_panel(df), "control_false")
    print(" CONTROL-TRUE: ten-times-resampled panel (must SURVIVE)")
    ct = run(control_true_panel(df), "control_true")
    admissible = (cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES")
    print(f" ADMISSIBLE: {admissible}")
    out = {"attack": "ATT-1", "claim": "K2",
           "control_false_verdict": cf["verdict"],
           "control_true_verdict": ct["verdict"],
           "attack_admissible": admissible,
           "control_false": cf, "control_true": ct}
    if admissible:
        print(" REAL RUN")
        real = run(df, "real")
        out["real"] = real
        out["verdict"] = real["verdict"]
    else:
        out["real"] = None
        out["verdict"] = "INADMISSIBLE"
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(main()["verdict"]))
