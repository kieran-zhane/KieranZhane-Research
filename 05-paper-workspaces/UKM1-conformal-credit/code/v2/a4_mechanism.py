"""A4: the mechanism claim has no negative arm.

Registered condition (A4):
  OVERTURNED if the placebo weighting lifts crisis default-class coverage above
    0.850 at alpha = 0.1, OR the weighted arm's abstention rate exceeds the
    in-regime arm's by more than 0.100, OR ESS < 0.100 of the defaulter
    calibration count.
  WEAKENED   if the +inf quantile fraction exceeds 0.020, or the abstention gap
    lies in (0.050, 0.100], or ESS lies in [0.100, 0.200).
  SURVIVES   if placebo < 0.850, ESS >= 0.200, abstention gap <= 0.050 and the
    +inf fraction <= 0.020.

The weighted-defaulter arm reuses the paper's own construction
(``run_referee_response.py``): a pooled weighted quantile of the calm defaulter
scores under DomainClassifier likelihood-ratio weights.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import (FEATURES, SEED, SHARED, cp, derive_alphas, dump, label_at,
                     load_panel, mx, observed_cutoff, worst)  # noqa: E402
sys.path.insert(0, str(SHARED / "code"))
from data import generate_regime_panel  # noqa: E402
from models import DomainClassifier  # noqa: E402

H = 36


def weighted_quantile(scores, weights, q):
    """The paper's own pooled weighted quantile (run_referee_response.py)."""
    order = np.argsort(scores)
    s, w = np.asarray(scores)[order], np.asarray(weights)[order]
    cw = np.cumsum(w) / w.sum()
    idx = int(np.searchsorted(cw, q, side="left"))
    return s[min(idx, len(s) - 1)]


def a4_run(calib, crisis_cal, crisis_test, feats, model, alphas, seed=SEED):
    """Identical code path for the real run and both controls."""
    med = calib[feats].median()

    def p1(d):
        return model.predict_proba(d[feats])[:, 1]

    res = {}
    for alpha in alphas:
        cd = calib[calib["y"] == 1]
        cnd = calib[calib["y"] == 0]
        s_cd = 1.0 - p1(cd)
        q_split = cp.conformal_quantile(s_cd, alpha)
        q0 = cp.conformal_quantile(1.0 - (1.0 - p1(cnd)), alpha)
        q0 = cp.conformal_quantile(p1(cnd), alpha)

        gcd = crisis_cal[crisis_cal["y"] == 1]
        Xs = cd[feats].fillna(med).values
        Xt = gcd[feats].fillna(med).values
        dom = DomainClassifier(seed=seed).fit(Xs, Xt)
        w = dom.weights(Xs)
        q_weighted = weighted_quantile(s_cd, w, 1.0 - alpha)
        q_inreg = cp.conformal_quantile(1.0 - p1(gcd), alpha)

        # PLACEBO: same classifier, two random halves of the calm defaulters.
        rs = np.random.default_rng(seed + 99)
        perm = rs.permutation(len(cd))
        ha, hb = Xs[perm[:len(cd) // 2]], Xs[perm[len(cd) // 2:]]
        dom_pl = DomainClassifier(seed=seed).fit(ha, hb)
        w_pl = dom_pl.weights(Xs)
        q_placebo = weighted_quantile(s_cd, w_pl, 1.0 - alpha)

        gt = crisis_test
        gt_def = gt[gt["y"] == 1]
        s_gt = 1.0 - p1(gt_def)
        p_all = p1(gt)

        def sets(q1):
            S = np.zeros((len(gt), 2), bool)
            S[:, 0] = p_all <= q0
            S[:, 1] = (1.0 - p_all) <= q1
            return S

        def stats(q1):
            S = sets(q1)
            return {"mean_set_size": mx.average_set_size(S),
                    "abstention_rate": float(np.mean(S.sum(axis=1) == 2)),
                    "empty_rate": float(np.mean(S.sum(axis=1) == 0))}

        # ESS of the weighted calibration and the max normalised weight
        ess = float((w.sum() ** 2) / (w ** 2).sum())
        ess_frac = ess / len(cd)
        # +inf fraction under the per-test-point Tibshirani quantile, closed form:
        # the residual mass sits on the test atom iff w_test > alpha/(1-alpha) * sum(w)
        w_test = dom.weights(gt[feats].fillna(med).values)
        inf_frac = float(np.mean(w_test > (alpha / (1.0 - alpha)) * w.sum()))

        res[str(alpha)] = {
            "n_crisis_test_defaults": int(len(gt_def)),
            "n_calm_calib_defaults": int(len(cd)),
            "split_defcov": float(np.mean(s_gt <= q_split)),
            "weighted_defcov": float(np.mean(s_gt <= q_weighted)),
            "inregime_defcov": float(np.mean(s_gt <= q_inreg)),
            "placebo_defcov": float(np.mean(s_gt <= q_placebo)),
            "ess": ess, "ess_frac": ess_frac,
            "max_norm_weight": float(w.max() / w.sum()),
            "plus_inf_fraction": inf_frac,
            "weighted": stats(q_weighted), "inregime": stats(q_inreg),
            "split": stats(q_split)}
        r = res[str(alpha)]
        r["abstention_gap"] = r["weighted"]["abstention_rate"] - r["inregime"]["abstention_rate"]
    return res


def a4_verdict(res):
    r = res["0.1"]
    v = []
    if r["placebo_defcov"] > 0.850 or r["abstention_gap"] > 0.100 or r["ess_frac"] < 0.100:
        v.append("OVERTURNED")
    if (r["plus_inf_fraction"] > 0.020 or 0.050 < r["abstention_gap"] <= 0.100
            or 0.100 <= r["ess_frac"] < 0.200):
        v.append("WEAKENED")
    if (r["placebo_defcov"] < 0.850 and r["ess_frac"] >= 0.200
            and r["abstention_gap"] <= 0.050 and r["plus_inf_fraction"] <= 0.020):
        v.append("SURVIVES")
    if not v:
        v.append("WEAKENED")
    return {"verdict": worst(v), "placebo_defcov": r["placebo_defcov"],
            "ess_frac": r["ess_frac"], "abstention_gap": r["abstention_gap"],
            "plus_inf_fraction": r["plus_inf_fraction"],
            "split_defcov": r["split_defcov"], "weighted_defcov": r["weighted_defcov"],
            "inregime_defcov": r["inregime_defcov"]}


# --------------------------------------------------------------------------- #
def synth_env(kind, seed=SEED, n_per=150_000):
    """generate_regime_panel with the two components switched independently:
    'concept' = covariate component OFF, macro-shock concept component ON;
    'covariate' = covariate component ON, concept component OFF."""
    ss = 0.0 if kind == "concept" else 0.45
    bump = 1.2 if kind == "concept" else 0.0
    pan = generate_regime_panel(seed=seed, n_per_regime=n_per, shift_strength=ss,
                                crisis_logit_bump=bump, n_features=len(FEATURES),
                                base_default_rate=0.07)
    pan = pan.rename(columns={f"feat_{j}": FEATURES[j] for j in range(len(FEATURES))})
    pan["y"] = pan["default"].astype(int)
    pan["reg"] = pan["regime"].astype(str)
    calm = pan[pan["date"] == 0].sample(frac=1.0, random_state=seed)
    crisis = pan[pan["date"] == pan["date"].max()].sample(frac=1.0, random_state=seed + 1)
    n = len(calm)
    train, calib = calm.iloc[:n // 2], calm.iloc[n // 2:]
    m = len(crisis)
    crisis_cal, crisis_test = crisis.iloc[:m // 4], crisis.iloc[m // 4:]
    model = HistGradientBoostingClassifier(random_state=seed, max_iter=200).fit(
        train[FEATURES], train["y"])
    return calib, crisis_cal, crisis_test, model


def main():
    alphas = derive_alphas()
    out = {"horizon": H, "alphas": alphas, "controls": {}, "real": {}}

    for tag, kind in (("claim_false", "concept"), ("claim_true", "covariate")):
        cal, ccal, ctest, mdl = synth_env(kind, seed=SEED)
        r = a4_run(cal, ccal, ctest, FEATURES, mdl, alphas)
        out["controls"][tag] = {"kind": kind, "detail": r, **a4_verdict(r)}

    ok = (out["controls"]["claim_true"]["verdict"] == "SURVIVES"
          and out["controls"]["claim_false"]["verdict"] == "OVERTURNED")
    out["admissible"] = bool(ok)

    if ok:
        df0 = load_panel()
        df = df0[df0["date"] <= observed_cutoff(H)].copy()
        df["y"] = label_at(df, H)
        pre = df[df["reg"] == "pre_gfc"].sample(frac=1.0, random_state=SEED)
        train, calib = pre.iloc[:300_000], pre.iloc[300_000:360_000]
        gfc = df[df["reg"] == "gfc"].sample(80_000, random_state=1)
        gcal, gtest = gfc.iloc[:20_000], gfc.iloc[20_000:]
        model = HistGradientBoostingClassifier(random_state=SEED, max_iter=300).fit(
            train[FEATURES], train["y"])
        r = a4_run(calib, gcal, gtest, FEATURES, model, alphas)
        out["real"] = {"detail": r, **a4_verdict(r)}
    dump("a4", out)
    ct, cf = out["controls"]["claim_true"], out["controls"]["claim_false"]
    print(f"A4 admissible={out['admissible']} true={ct['verdict']} "
          f"(split={ct['split_defcov']:.3f} wt={ct['weighted_defcov']:.3f} "
          f"placebo={ct['placebo_defcov']:.3f} ess={ct['ess_frac']:.3f}) "
          f"false={cf['verdict']} (split={cf['split_defcov']:.3f} "
          f"wt={cf['weighted_defcov']:.3f} placebo={cf['placebo_defcov']:.3f} "
          f"ess={cf['ess_frac']:.3f})")
    if out["real"]:
        r = out["real"]
        print(f"  REAL split={r['split_defcov']:.3f} wt={r['weighted_defcov']:.3f} "
              f"inreg={r['inregime_defcov']:.3f} placebo={r['placebo_defcov']:.3f} "
              f"ess={r['ess_frac']:.3f} absgap={r['abstention_gap']:.3f} "
              f"inf={r['plus_inf_fraction']:.4f} -> {r['verdict']}")


if __name__ == "__main__":
    main()
