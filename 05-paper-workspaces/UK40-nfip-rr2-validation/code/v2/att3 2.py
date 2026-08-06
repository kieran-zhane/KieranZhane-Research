"""ATT-3, for K4: population versus skill.

Is the AUC collapse without Ian a loss of skill or a change of population?
Compute AUC on non-Ian claims INSIDE Ian's own tracts.  OVERTURNED if
AUC(RR2.0) there is at or above 0.750; SURVIVES if at or below 0.680.
"""

import numpy as np

from v2lib import MIN_POL, SEED, Panel, load_w1, rank_replace

OVERTURN_AT = 0.750
SURVIVE_AT = 0.680


def build(df):
    d = df.copy()
    d["tract"] = d["tract"].astype(str)
    d["clm_ian_n"] = d["clm_n"] - d["clm_noian_n"]
    ian_tracts = set(d.loc[d["clm_ian_n"] > 0, "tract"].unique())
    d["in_I"] = d["tract"].isin(ian_tracts)
    return d, ian_tracts


def cuts(p, score=None):
    """(a) all claims outside I; (b) non-Ian claims inside I; (c) non-Ian
    everywhere.  Same estimator, same exposure weights, each time."""
    inI = p.df["in_I"].to_numpy(bool)
    allc = p.df["clm_n"].to_numpy(float)
    noian = p.df["clm_noian_n"].to_numpy(float)
    res = {}
    for tag, mask, pos in (("a_outside_I_all", ~inI, allc),
                           ("b_inside_I_nonIan", inI, noian),
                           ("c_nonIan_everywhere", np.ones(p.n, bool), noian)):
        old = p.pos
        p.set_pos(pos)
        a = p.auc(mask & p.rr2, score=score)
        b = p.auc(mask & p.leg, score=score)
        res[tag] = {
            "auc_rr2": float(a) if np.isfinite(a) else None,
            "auc_legacy": float(b) if np.isfinite(b) else None,
            "delta": float(a - b) if np.isfinite(a) and np.isfinite(b) else None,
            "claims_rr2": float(pos[mask & p.rr2].sum()),
            "claims_legacy": float(pos[mask & p.leg].sum()),
            "cells": int(mask.sum())}
        p.set_pos(old)
    return res


def run(p, tag, score=None):
    r = cuts(p, score=score)
    for k, v in r.items():
        print(f"  [{tag}] {k:<22} AUC RR2={v['auc_rr2']:.4f} "
              f"legacy={v['auc_legacy']:.4f} delta="
              f"{v['delta']:+.4f} claims {v['claims_rr2']:,.0f}"
              f"/{v['claims_legacy']:,.0f}")
    b = r["b_inside_I_nonIan"]["auc_rr2"]
    v = ("OVERTURNED" if b >= OVERTURN_AT
         else ("SURVIVES" if b <= SURVIVE_AT else "WEAKENED"))
    print(f"  [{tag}] AUC(RR2) on cut (b) = {b:.4f}; VERDICT {v}")
    return {"tag": tag, "cuts": r, "auc_b_rr2": b, "verdict": v}


def replace_score(p, rate, jitter_zero=False):
    """Replace s_c on the RR2.0 arm by `rate`, rank-transformed onto the
    observed score distribution."""
    s = p.score0.copy()
    m = p.rr2
    t = rate[m].astype(float).copy()
    if jitter_zero:
        rng = np.random.default_rng(SEED)
        z = t == 0
        t[z] = -1e-9 * (1.0 + rng.random(int(z.sum())))
    s[m] = rank_replace(t, p.score0[m], p.expo[m])
    return s


def main():
    d, ian_tracts = build(load_w1())
    p = Panel(d, min_pol=MIN_POL)
    expo = p.expo
    noian_rate = np.divide(p.df["clm_noian_n"].to_numpy(float), expo,
                           out=np.zeros(p.n), where=expo > 0)
    ian_rate = np.divide(p.df["clm_ian_n"].to_numpy(float), expo,
                         out=np.zeros(p.n), where=expo > 0)
    print(f"ATT-3 (K4) population versus skill; |I| = {len(ian_tracts):,} "
          f"Ian tracts, {int(p.df['in_I'].sum()):,} cells inside I")
    print(" CONTROL-FALSE: score = realised non-Ian rate (must OVERTURN)")
    cf = run(p, "control_false", score=replace_score(p, noian_rate))
    print(" CONTROL-TRUE: score = realised Ian rate, zero-Ian ties randomised "
          "(must SURVIVE)")
    ct = run(p, "control_true",
             score=replace_score(p, ian_rate, jitter_zero=True))
    admissible = (cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES")
    print(f" ADMISSIBLE: {admissible}")
    out = {"attack": "ATT-3", "claim": "K4",
           "ian_tracts": int(len(ian_tracts)),
           "control_false_verdict": cf["verdict"],
           "control_true_verdict": ct["verdict"],
           "attack_admissible": admissible,
           "control_false": cf, "control_true": ct}
    if admissible:
        print(" REAL RUN")
        out["real"] = run(p, "real")
        out["verdict"] = out["real"]["verdict"]
    else:
        out["real"] = None
        out["verdict"] = "INADMISSIBLE"
    return out


if __name__ == "__main__":
    main()
