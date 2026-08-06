"""A1: the abstract's marginal-coverage clause, measured on split conformal itself.

Registered condition (A1): m = minimum split-conformal marginal coverage over the
derived candidate set, (1-a) the winning cell's own nominal level.
  OVERTURNED if m < (1 - a) - 0.010
  WEAKENED   if (1 - a) - 0.010 <= m < (1 - a)
  SURVIVES   if m >= (1 - a) for every cell AND the maximum over out-of-time
             cells is at least 0.98.
Candidate set derived at run time: {out-of-time regimes in the panel with >= 200
realised defaults in the test cell} x {alphas the pipeline exposes} x {scores the
conformal module exposes}, plus the in-regime control cell.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import (FEATURES, SEED, derive_alphas, derive_horizons, derive_scores,
                     dump, label_at, load_panel, observed_cutoff, split_qhat,
                     split_set, mx)  # noqa: E402

MIN_DEF = 200


def a1_cells(calib, panels, alphas, scores, seed=SEED):
    """Identical code path for the real run and both controls.

    ``panels`` is a list of (name, is_out_of_time, frame). Returns one cell per
    (name, alpha, score) that carries at least MIN_DEF realised defaults.
    """
    cells = []
    for score in scores:
        for alpha in alphas:
            rng = np.random.default_rng(seed)
            P_cal = np.column_stack([1 - calib["p1"].values, calib["p1"].values])
            qh = split_qhat(P_cal, calib["y"].values, alpha, score, rng)
            for name, is_oot, d in panels:
                nd = int(d["y"].sum())
                if is_oot and nd < MIN_DEF:
                    continue
                P_t = np.column_stack([1 - d["p1"].values, d["p1"].values])
                S = split_set(P_t, qh, score, np.random.default_rng(seed + 1))
                cells.append({"cell": name, "oot": bool(is_oot), "alpha": float(alpha),
                              "score": score, "n": int(len(d)), "defaults": nd,
                              "nominal": 1.0 - alpha,
                              "marginal": mx.marginal_coverage(S, d["y"].values),
                              "cov_default": mx.group_coverage(
                                  S, d["y"].values, d["y"].values).get(1, {}).get("coverage"),
                              "qhat": float(qh)})
    return cells


def a1_verdict(cells):
    if not cells:
        return {"verdict": "WEAKENED", "reason": "empty candidate set"}
    win = min(cells, key=lambda c: c["marginal"])
    m, nom = win["marginal"], win["nominal"]
    all_ok = all(c["marginal"] >= c["nominal"] for c in cells)
    oot = [c["marginal"] for c in cells if c["oot"]]
    max_oot = max(oot) if oot else None
    over_cover_ok = True if max_oot is None else (max_oot >= 0.98)
    if m < nom - 0.010:
        v = "OVERTURNED"
    elif all_ok and over_cover_ok:
        v = "SURVIVES"
    else:
        v = "WEAKENED"
    return {"verdict": v, "m": m, "winning_cut": {k: win[k] for k in
            ("cell", "alpha", "score", "n", "defaults")}, "winning_nominal": nom,
            "all_cells_meet_nominal": all_ok, "max_oot_marginal": max_oot,
            "over_cover_clause": over_cover_ok,
            "max_shortfall": max(c["nominal"] - c["marginal"] for c in cells),
            "n_cells": len(cells)}


# --------------------------------------------------------------------------- #
def build_real(H, alphas, scores):
    df0 = load_panel()
    cutoff = observed_cutoff(H)
    df = df0[df0["date"] <= cutoff].copy()
    df["y"] = label_at(df, H)
    pre = df[df["reg"] == "pre_gfc"].sample(frac=1.0, random_state=SEED)
    train, calib, control = pre.iloc[:300_000], pre.iloc[300_000:360_000], pre.iloc[360_000:410_000]
    model = HistGradientBoostingClassifier(random_state=SEED, max_iter=300).fit(
        train[FEATURES], train["y"])
    regs = [r for r in sorted(df["reg"].unique()) if r != "pre_gfc"]
    panels = [("pre_gfc_control", False, control)]
    for i, r in enumerate(regs):
        d = df[df["reg"] == r]
        if len(d) < 2000 or d["date"].min() > cutoff:
            continue
        panels.append((r, True, d.sample(min(60_000, len(d)), random_state=SEED + i + 1)))
    for _, _, d in panels:
        d["p1"] = model.predict_proba(d[FEATURES])[:, 1]
    calib = calib.copy()
    calib["p1"] = model.predict_proba(calib[FEATURES])[:, 1]
    return calib, panels, model, df, pre


def control_claim_false(calib, pre, model, H, alphas, scores):
    """PD-tilted resample of the pre-crisis held-out test set: marginal coverage
    broken by construction, tuned to land near 0.80 at alpha = 0.1."""
    pool = pre.iloc[410_000:560_000].copy()
    pool["y"] = label_at(pool, H)
    pool["p1"] = model.predict_proba(pool[FEATURES])[:, 1]
    P_cal = np.column_stack([1 - calib["p1"].values, calib["p1"].values])
    qh = split_qhat(P_cal, calib["y"].values, 0.1, "lac")
    rng = np.random.default_rng(SEED)
    best = None
    for power in np.arange(0.5, 12.1, 0.5):
        w = np.power(pool["p1"].values, power)
        w = w / w.sum()
        idx = rng.choice(len(pool), size=60_000, replace=True, p=w)
        d = pool.iloc[idx].copy()
        S = split_set(np.column_stack([1 - d["p1"].values, d["p1"].values]), qh, "lac")
        cov = mx.marginal_coverage(S, d["y"].values)
        if best is None or abs(cov - 0.80) < abs(best[1] - 0.80):
            best = (power, cov, d)
        if cov <= 0.80:
            break
    return best[2], best[0], best[1]


def main():
    alphas, scores, horizons = derive_alphas(), derive_scores(), derive_horizons()
    out = {"alphas": alphas, "scores": scores, "horizons": horizons,
           "min_defaults_per_oot_cell": MIN_DEF, "controls": {}, "real": {}}

    H0 = max(horizons)
    calib, panels, model, df, pre = build_real(H0, alphas, scores)

    # CONTROL, CLAIM TRUE: uniform random split of pre-crisis loans only.
    ct_pool = pre.iloc[410_000:520_000].copy()
    ct_pool["y"] = label_at(ct_pool, H0)
    ct_pool["p1"] = model.predict_proba(ct_pool[FEATURES])[:, 1]
    ct_cal, ct_test = ct_pool.iloc[:60_000], ct_pool.iloc[60_000:]
    ct_cells = a1_cells(ct_cal, [("pre_gfc_uniform_split", False, ct_test)], alphas, scores)
    out["controls"]["claim_true"] = {"cells": ct_cells, **a1_verdict(ct_cells)}

    # CONTROL, CLAIM FALSE: PD-tilted target era.
    cf_d, power, cov = control_claim_false(calib, pre, model, H0, alphas, scores)
    cf_cells = a1_cells(calib, [("pre_gfc_control", False, panels[0][2]),
                                ("pd_tilted_target", True, cf_d)], alphas, scores)
    out["controls"]["claim_false"] = {"tilt_power": float(power), "tuned_marginal": float(cov),
                                      "cells": cf_cells, **a1_verdict(cf_cells)}

    ok = (out["controls"]["claim_true"]["verdict"] == "SURVIVES"
          and out["controls"]["claim_false"]["verdict"] == "OVERTURNED")
    out["admissible"] = bool(ok)

    if ok:
        allc = []
        for H in horizons:
            cal_h, pan_h, _, _, _ = build_real(H, alphas, scores) if H != H0 else (
                calib, panels, model, df, pre)
            cs = a1_cells(cal_h, pan_h, alphas, scores)
            for c in cs:
                c["horizon"] = H
            allc += cs
        out["real"] = {"cells": allc, **a1_verdict(allc)}
    dump("a1", out)
    print(f"A1 admissible={out['admissible']} "
          f"true={out['controls']['claim_true']['verdict']} "
          f"(m={out['controls']['claim_true']['m']:.4f} nom={out['controls']['claim_true']['winning_nominal']}) "
          f"false={out['controls']['claim_false']['verdict']} "
          f"(m={out['controls']['claim_false']['m']:.4f})")
    if out["real"]:
        r = out["real"]
        print(f"  REAL m={r['m']:.4f} at {r['winning_cut']} nominal={r['winning_nominal']} "
              f"maxoot={r['max_oot_marginal']} -> {r['verdict']}")


if __name__ == "__main__":
    main()
