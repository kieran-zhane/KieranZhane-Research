"""A3: the 60-month arm's fixed-horizon label spill.

Registered condition (A3), c60 = spill-free crisis default-class coverage at
alpha = 0.1, ctrl60 = spill-free in-regime control:
  OVERTURNED if c60 > 0.799 (spill was inflating, not damping, the collapse)
  OVERTURNED if ctrl60 < 0.850 while c60 >= ctrl60 (ordering does not survive)
  WEAKENED   if |c60 - 0.779| > 0.020 in the conservative direction, or ctrl60 < 0.870
  SURVIVES   if c60 <= 0.799 and ctrl60 >= 0.870 and the ordering holds.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, str(Path(__file__).resolve().parent))
import synth  # noqa: E402
from a2_collapse_range import exact_rate_cell  # noqa: E402
from a7_backbone import parse_manuscript_claims  # noqa: E402
from _common import (FEATURES, SEED, add_months, cc_set, cp, derive_alphas,
                     derive_horizons, dump, label_at, load_panel, mx,
                     per_class_qhat, worst)  # noqa: E402

SHARE = 0.30            # register: "a known 30 per cent share"
TAIL_Q = 0.25           # symmetric tail definition, fixed before running


def a3_measure(calib, control, cells, alphas):
    """Identical code path for the real run and both controls. ``calib``,
    ``control`` and every cell frame carry FEATURES, y and p1."""
    out = {}
    for alpha in alphas:
        P_cal = np.column_stack([1 - calib["p1"].values, calib["p1"].values])
        qk = per_class_qhat(P_cal, calib["y"].values, alpha)
        q_split = cp.conformal_quantile(
            cp._lac_true_scores(P_cal, calib["y"].values), alpha)
        row = {"qhat_default_class": float(qk[1]), "qhat_split": float(q_split)}
        for name, d in [("control", control)] + list(cells):
            P_t = np.column_stack([1 - d["p1"].values, d["p1"].values])
            S = cc_set(P_t, qk)
            y = d["y"].values
            row[name] = {"n": int(len(d)), "defaults": int(y.sum()),
                         "default_rate": float(y.mean()),
                         "cov_default": mx.group_coverage(S, y, y).get(1, {}).get("coverage"),
                         "marginal": mx.marginal_coverage(S, y),
                         "auc": mx.auc(d["p1"].values, y),
                         "ece": mx.ece(d["p1"].values, y)}
        out[str(alpha)] = row
    return out


def a3_verdict(meas):
    a = meas["0.1"]
    c60 = a["crisis"]["cov_default"]
    ctrl60 = a["control"]["cov_default"]
    v = []
    if c60 > 0.799:
        v.append("OVERTURNED")
    if ctrl60 < 0.850 and c60 >= ctrl60:
        v.append("OVERTURNED")
    if (0.779 - c60) > 0.020 or ctrl60 < 0.870:
        v.append("WEAKENED")
    if c60 <= 0.799 and ctrl60 >= 0.870 and ctrl60 > c60:
        v.append("SURVIVES")
    if not v:
        v.append("WEAKENED")
    return {"verdict": worst(v), "c60": float(c60), "ctrl60": float(ctrl60),
            "ordering_holds": bool(ctrl60 > c60)}


# --------------------------------------------------------------------------- #
def build_real(K, crisis_start, alphas):
    df0 = load_panel()
    cutoff = add_months(202509, -K)
    df = df0[df0["date"] <= cutoff].copy()
    df["y"] = label_at(df, K)
    pre = df[df["reg"] == "pre_gfc"]
    # spill-free calm: date + K months strictly before the crisis calendar start
    free = pre[pre["date"].map(lambda dt: add_months(int(dt), K)) < crisis_start]
    free = free.sample(frac=1.0, random_state=SEED)
    n = len(free)
    ntr, nca = int(0.60 * n), int(0.20 * n)
    train, calib, control = free.iloc[:ntr], free.iloc[ntr:ntr + nca], free.iloc[ntr + nca:]
    model = HistGradientBoostingClassifier(random_state=SEED, max_iter=300).fit(
        train[FEATURES], train["y"])
    cells = []
    for i, r in enumerate(["gfc", "post_gfc_calm"]):
        d = df[df["reg"] == r]
        if len(d) == 0:
            continue
        cells.append(("crisis" if r == "gfc" else "post_crisis",
                      d.sample(min(60_000, len(d)), random_state=SEED + i + 1)))
    calib, control = calib.copy(), control.copy()
    frames = [calib, control] + [c[1] for c in cells]
    for fr in frames:
        fr["p1"] = model.predict_proba(fr[FEATURES])[:, 1]
    span = [int(free["date"].min()), int(free["date"].max())]
    return calib, control, cells, {"n_spillfree_pre": int(n), "vintage_span": span,
                                   "n_train": int(len(train)), "n_calib": int(len(calib)),
                                   "n_control": int(len(control))}


def build_control(kind, seed, alphas, target_with_spill=0.779):
    """Synthetic 60-month spill panel. ``kind`` = 'easy' (claim FALSE: the spill
    inflates the measured collapse) or 'hard' (claim TRUE: the spill damps it)."""
    env = synth.calm_block(seed=seed, n=200_000, base_rate=0.07)
    model = env["model"]
    ca = env["calib"].copy()
    ctl = env["control"].copy()
    ca["p1"] = synth.p1(model, ca)
    ctl["p1"] = synth.p1(model, ctl)

    ca_def = ca[ca["y"] == 1]
    s = 1.0 - ca_def["p1"].values
    cut = np.quantile(s, TAIL_Q if kind == "easy" else 1.0 - TAIL_Q)
    pool = ca_def[s <= cut] if kind == "easy" else ca_def[s >= cut]
    n_sp = int(round(SHARE / (1.0 - SHARE) * len(ca_def)))
    take = pool.sample(n=n_sp, replace=True, random_state=seed + 4)
    ca_spill = pd.concat([ca, take], ignore_index=True)

    # crisis cell tuned so the WITH-SPILL default-class coverage is exactly the
    # printed 0.779, so the register's absolute thresholds apply.
    P_sp = np.column_stack([1 - ca_spill["p1"].values, ca_spill["p1"].values])
    q_sp = per_class_qhat(P_sp, ca_spill["y"].values, 0.1)[1]
    t = synth.tilted_regime(env, 0.88, n=120_000, name="crisis", date=1, seed=seed + 11)
    crisis = exact_rate_cell(env, t["frame"], q_sp, target_with_spill, seed + 51)
    post = exact_rate_cell(env, synth.tilted_regime(
        env, 0.80, n=120_000, name="post", date=2, seed=seed + 13)["frame"],
        q_sp, 0.64, seed + 53)
    for fr in (crisis, post):
        fr["p1"] = synth.p1(model, fr)
    with_spill = a3_measure(ca_spill, ctl, [("crisis", crisis), ("post_crisis", post)], alphas)
    free = a3_measure(ca, ctl, [("crisis", crisis), ("post_crisis", post)], alphas)
    return {"kind": kind, "n_spill_added": n_sp, "share": SHARE, "tail_q": TAIL_Q,
            "with_spill": with_spill, "spill_free": free, **a3_verdict(free)}


def main():
    alphas, horizons = derive_alphas(), derive_horizons()
    K = max(horizons)
    bins = parse_manuscript_claims()["regime_year_bins"]
    crisis_start = bins["gfc"][0] * 100 + 1          # Section 4.8 crisis vintage start
    out = {"K": K, "crisis_start": crisis_start, "alphas": alphas,
           "share": SHARE, "tail_quartile": TAIL_Q, "controls": {}, "real": {}}

    out["controls"]["claim_false"] = build_control("easy", 301, alphas)
    out["controls"]["claim_true"] = build_control("hard", 302, alphas)
    ok = (out["controls"]["claim_true"]["verdict"] == "SURVIVES"
          and out["controls"]["claim_false"]["verdict"] == "OVERTURNED")
    out["admissible"] = bool(ok)

    # The real leg is computed either way, but it is ADJUDICATED only if the
    # attack is admissible; otherwise it is recorded as a direct measurement.
    out["real_adjudicated"] = bool(ok)
    if True:
        for tag, cs in (("sec4_8_200501", crisis_start), ("paper_200712", 200712)):
            cal, ctl, cells, meta = build_real(K, cs, alphas)
            m = a3_measure(cal, ctl, cells, alphas)
            out["real"][tag] = {"meta": meta, "measured": m, **a3_verdict(m)}
    dump("a3", out)
    ct, cf = out["controls"]["claim_true"], out["controls"]["claim_false"]
    print(f"A3 admissible={out['admissible']} true={ct['verdict']} "
          f"(c60={ct['c60']:.3f} ctrl={ct['ctrl60']:.3f}) false={cf['verdict']} "
          f"(c60={cf['c60']:.3f} ctrl={cf['ctrl60']:.3f})")
    for tag, r in out["real"].items():
        print(f"  REAL[{tag}] c60={r['c60']:.3f} ctrl60={r['ctrl60']:.3f} "
              f"span={r['meta']['vintage_span']} n={r['meta']['n_spillfree_pre']:,} -> {r['verdict']}")


if __name__ == "__main__":
    main()
