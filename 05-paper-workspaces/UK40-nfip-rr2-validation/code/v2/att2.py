"""ATT-2, for K3: partition attack.

Enumerate every geographic level the panel keys support (state, county =
censusGeoid characters 1 to 5, tract), compute the exposure-weighted mean
unit-level delta-AUC at each, and report all six states individually.
OVERTURNED if county-level Dbar > +0.010 or two or more states exceed +0.010;
SURVIVES if Dbar <= 0 at both state and county level and at most one state
exceeds.
"""

import numpy as np

from v2lib import B, MIN_POL, SEED, Panel, bisect, load_w1, rank_blend

STATES6 = ["FL", "NC", "SC", "TX", "MS", "PR"]
CLAIM_FLOOR = 20


def levels_from_keys(df):
    """Derived, not listed: the geographic levels the panel's own key columns
    support."""
    d = df.copy()
    d["tract"] = d["tract"].astype(str)
    d["state"] = d["state"].astype(str)
    d["county"] = d["tract"].str[:5]
    return d, ["state", "county", "tract"]


def unit_stats(p, key, score=None):
    """Per-unit delta-AUC, exposure weight and claim counts for one level."""
    out = {}
    keys = p.df[key].astype(str).to_numpy()
    for u in np.unique(keys):
        m = keys == u
        nr = float(p.pos[m & p.rr2].sum())
        nl = float(p.pos[m & p.leg].sum())
        s = p.score if score is None else score
        a = p.auc(m & p.rr2, score=s)
        b = p.auc(m & p.leg, score=s)
        out[u] = {"d": (a - b) if np.isfinite(a) and np.isfinite(b) else np.nan,
                  "w": float(p.expo[m].sum()), "n_rr2": nr, "n_leg": nl,
                  "auc_rr2": float(a) if np.isfinite(a) else None,
                  "auc_leg": float(b) if np.isfinite(b) else None}
    return out


def level_summary(p, key, score=None):
    st = unit_stats(p, key, score=score)
    q = {u: v for u, v in st.items()
         if v["n_leg"] >= CLAIM_FLOOR and v["n_rr2"] >= CLAIM_FLOOR
         and np.isfinite(v["d"])}
    if not q:
        return {"level": key, "n_units": 0, "dbar": None, "n_pos": 0,
                "expo_share_pos": None, "pooled_d": None}
    w = np.array([v["w"] for v in q.values()])
    d = np.array([v["d"] for v in q.values()])
    pos = d > 0.010
    keys = p.df[key].astype(str).to_numpy()
    inq = np.isin(keys, list(q))
    a = p.auc(inq & p.rr2, score=score)
    b = p.auc(inq & p.leg, score=score)
    return {"level": key, "n_units": int(len(q)),
            "dbar": float((w * d).sum() / w.sum()),
            "n_pos": int(pos.sum()),
            "expo_share_pos": float(w[pos].sum() / w.sum()),
            "pooled_d": float(a - b)}


def per_state(p, score=None, b=B, seed=SEED):
    rows = {}
    keys = p.df["state"].astype(str).to_numpy()
    for s in STATES6:
        m = keys == s
        if not m.any():
            rows[s] = {"estimable": False, "reason": "no cells"}
            continue
        nl = float(p.pos[m & p.leg].sum())
        nr = float(p.pos[m & p.rr2].sum())
        if nl < CLAIM_FLOOR:
            rows[s] = {"estimable": False, "reason": "below 20 legacy claims",
                       "n_leg": nl, "n_rr2": nr}
            continue
        sub = Panel(p.df[m].reset_index(drop=True), min_pol=MIN_POL)
        if score is not None:
            sub.score = score[m]
        ci = sub.boot_delta(b=b, seed=seed)
        rows[s] = {"estimable": True, "d": float(sub.delta()),
                   "ci_lo": ci["lo"], "ci_hi": ci["hi"], "se": ci["se"],
                   "n_leg": nl, "n_rr2": nr}
    return rows


def run(p, tag, score=None):
    rec = {"tag": tag, "levels": {}}
    for key in ("state", "county", "tract"):
        rec["levels"][key] = level_summary(p, key, score=score)
        r = rec["levels"][key]
        print(f"  [{tag}] level={key:<7} units={r['n_units']:<5} "
              f"Dbar={r['dbar'] if r['dbar'] is None else round(r['dbar'], 4)} "
              f"n(D>+0.010)={r['n_pos']} pooled_D="
              f"{r['pooled_d'] if r['pooled_d'] is None else round(r['pooled_d'], 4)}",
              flush=True)
    rec["states"] = per_state(p, score=score)
    n_exceed = sum(1 for v in rec["states"].values()
                   if v.get("estimable") and v["d"] > 0.010)
    rec["n_states_exceeding"] = n_exceed
    for s, v in rec["states"].items():
        if v.get("estimable"):
            print(f"      {s}: D={v['d']:+.4f} CI [{v['ci_lo']:+.4f}, "
                  f"{v['ci_hi']:+.4f}] claims {v['n_rr2']:,.0f}/{v['n_leg']:,.0f}")
        else:
            print(f"      {s}: NOT ESTIMABLE ({v['reason']})")
    dbar_c = rec["levels"]["county"]["dbar"]
    dbar_s = rec["levels"]["state"]["dbar"]
    rec["pooled_d_all"] = float(p.delta(score=score))
    if (dbar_c is not None and dbar_c > 0.010) or n_exceed >= 2:
        v = "OVERTURNED"
    elif (dbar_s is not None and dbar_s <= 0.0
          and dbar_c is not None and dbar_c <= 0.0 and n_exceed <= 1):
        v = "SURVIVES"
    else:
        v = "WEAKENED"
    rec["verdict"] = v
    print(f"  [{tag}] pooled D (all cells) = {rec['pooled_d_all']:+.4f}; "
          f"states exceeding +0.010 = {n_exceed}; VERDICT {v}")
    return rec


def state_boost(p, target):
    """Within-state rank boost on the RR2.0 arm, solved by bisection per state
    so that the state's own delta-AUC equals `target`.  The quantile transform
    is taken within state, so each state's RR2.0 score marginal and therefore
    the cross-state composition are untouched."""
    s = p.score0.copy()
    keys = p.df["state"].astype(str).to_numpy()
    lams = {}
    for st in np.unique(keys):
        m = keys == st
        mr = m & p.rr2
        if not mr.any() or not (m & p.leg).any():
            continue
        rate = np.divide(p.pos[mr], p.expo[mr], out=np.zeros(int(mr.sum())),
                         where=p.expo[mr] > 0)
        base_r, base_e = p.score0[mr], p.expo[mr]

        def f(lam, mr=mr, m=m, rate=rate, base_r=base_r, base_e=base_e):
            t = s.copy()
            t[mr] = rank_blend(base_r, rate, base_e, lam)
            a = p.auc(mr, score=t)
            b = p.auc(m & p.leg, score=t)
            return (a - b) if np.isfinite(a) and np.isfinite(b) else np.nan

        lam, got, ok = bisect(f, target, -1.0, 1.0, tol=0.002)
        s[mr] = rank_blend(base_r, rate, base_e, lam)
        lams[st] = {"lambda": float(lam), "d_achieved": float(got),
                    "solved": bool(ok)}
    return s, lams


def main():
    df, _ = levels_from_keys(load_w1())
    p = Panel(df, min_pol=MIN_POL)
    print("ATT-2 (K3) partition attack")
    print(" CONTROL-FALSE: per-state boost to D = +0.040 (must OVERTURN)")
    sf, lf = state_boost(p, +0.040)
    cf = run(p, "control_false", score=sf)
    print(" CONTROL-TRUE: per-state boost to D = -0.020 (must SURVIVE)")
    stt, lt = state_boost(p, -0.020)
    ct = run(p, "control_true", score=stt)
    admissible = (cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES")
    print(f" ADMISSIBLE: {admissible}")
    out = {"attack": "ATT-2", "claim": "K3",
           "control_false_verdict": cf["verdict"],
           "control_true_verdict": ct["verdict"],
           "attack_admissible": admissible,
           "control_false": {**cf, "lambdas": lf},
           "control_true": {**ct, "lambdas": lt}}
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
