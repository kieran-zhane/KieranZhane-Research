"""
battery.py — the regulator-aligned XAI evaluation battery for UK-M3.

The battery IS the contribution (per NOVELTY-GATE.md: the individual axes and a
US-anchored credit-XAI framework already exist — M3's honest wedge is the
COMBINATION as one battery mapped to EU supervisory text, with
recourse-robustness-under-retraining as the least-covered axis). See
battery_spec.md for the test -> supervisory-sentence mapping.

EVERY metric is PRE-SPECIFIED here, in code, before any result is seen (SPEC.md
guardrail: "Disagreement metrics must be pre-specified ... or the number is
p-hackable"). The four test families:

  T1 CROSS-METHOD DISAGREEMENT   how often do SHAP / gradient / occlusion pick
                                 different top-k adverse-action reasons for the
                                 SAME rejected applicant?
     - rank_overlap_at_k         Krishna-et-al feature-agreement@k (0..1, 1=agree)
     - sign_agreement            do shared salient features get the same sign?
     - kendall_tau               full-ranking rank correlation (-1..1)

  T2 STABILITY UNDER RETRAINING  do a fixed applicant's reasons survive refitting
                                 the model on a resample of the data?
     - rank_stability_at_k       top-k overlap, base vs each bootstrap retrain
     - kendall_stability         full-ranking correlation, base vs retrain
     - global_rank_stability     Kendall-tau of the GLOBAL importance ranking

  T3 MONOTONICITY CONSISTENCY    are explanations / the model itself consistent
                                 with declared economic priors (PAY_* up => riskier,
                                 repayments up => safer, limit up => safer)?
     - attribution_monotone_consistency  fraction of priored features whose
                                       (value, attribution) rank-correlation has
                                       the prior sign — i.e. the EXPLANATION is
                                       monotone-consistent with the economic prior
     - model_response_monotonicity     method-independent: perturb a priored
                                       feature in the risk-increasing direction,
                                       fraction of instances with the expected
                                       PD change sign

  T4 RECOURSE VALIDITY + ROBUSTNESS  can a rejected applicant be given an
                                     actionable counterfactual that flips the
                                     decision, and does it STILL flip after the
                                     model is retrained? (the M3 wedge)
     - recourse_validity              fraction of rejected applicants flipped by
                                      a bounded, actionable action set
     - recourse_robustness_retrain    of those, fraction still approved under a
                                      bootstrap-retrained model (estimation
                                      variance)
     - recourse_robustness_shift      of those, fraction still approved under a
                                      COVARIATE-SHIFTED retrain (labelled STUB for
                                      the GSE temporal-regime arm)

HONEST STATUS (repeated because it matters): Taiwan is one 2005 cross-section.
T2's bootstrap retrain is REAL (estimation variance). T4's *temporal* robustness
needs a genuine regime boundary and is GSE-gated; here it is stubbed by a
within-Taiwan covariate-shift split (the base model sees the full training
population; recourse is re-checked under a model retrained on the older,
AGE>=median, half). That number is a labelled stand-in, NOT the Q1 headline.

Run:  python battery.py        (prints all numbers; writes report JSON + figure)
"""
from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.stats import kendalltau, spearmanr

from models import (Zoo, build_zoo, fit_one, PAY_STATUS_COLS, PAY_AMT_COLS,
                    PAY_CURRENT_VALUE, _positive_class_proba)
import explainers as E

# ----------------------------- pre-specified constants --------------------- #
SEED = 0
TOPK = 3                    # adverse-action "principal reasons" convention
TOPK_ALT = 5               # reported alongside k=3
N_DISAGREE = 300           # rejected test instances for the disagreement tests
N_STABILITY = 150          # instances for the stability tests (SHAP-heavy)
B_RETRAIN = 10             # bootstrap retrains
N_RECOURSE = 400           # rejected instances for recourse
MODELS = ("scorecard", "gbm", "mlp", "gbm_monotone")
STABILITY_METHOD = "shap"  # the method whose stability we headline


# =========================================================================== #
# Small pre-specified metric primitives                                       #
# =========================================================================== #
def _topk_sets(A: np.ndarray, k: int, by: str = "abs") -> list[set]:
    """Per-instance set of top-k feature indices."""
    idx = E.topk_indices(A, k=k, by=by)
    return [set(int(j) for j in row if j >= 0) for row in idx]


def rank_overlap_at_k(A: np.ndarray, B: np.ndarray, k: int, by: str = "abs") -> float:
    """Mean over instances of |topk(A) ∩ topk(B)| / k  (feature agreement@k)."""
    sa, sb = _topk_sets(A, k, by), _topk_sets(B, k, by)
    vals = [len(x & y) / k for x, y in zip(sa, sb)]
    return float(np.mean(vals)) if vals else float("nan")


def sign_agreement(A: np.ndarray, B: np.ndarray, k: int) -> float:
    """Over the union of each instance's top-k (by |value|) salient features,
    fraction on which the two methods agree in sign."""
    sa, sb = _topk_sets(A, k, "abs"), _topk_sets(B, k, "abs")
    hits, total = 0, 0
    for i, (x, y) in enumerate(zip(sa, sb)):
        for j in (x | y):
            total += 1
            if np.sign(A[i, j]) == np.sign(B[i, j]):
                hits += 1
    return float(hits / total) if total else float("nan")


def mean_kendall_tau(A: np.ndarray, B: np.ndarray) -> float:
    """Mean per-instance Kendall-tau between full attribution vectors."""
    taus = []
    for a, b in zip(A, B):
        if np.all(a == a[0]) or np.all(b == b[0]):
            continue
        t, _ = kendalltau(a, b)
        if not np.isnan(t):
            taus.append(t)
    return float(np.mean(taus)) if taus else float("nan")


# =========================================================================== #
# T1 — cross-method disagreement                                              #
# =========================================================================== #
def test_disagreement(zoo: Zoo, name: str, X_rej: np.ndarray,
                      k: int = TOPK, seed: int = SEED) -> dict:
    attrs = E.compute_attributions(zoo, name, X_rej, seed=seed)
    methods = list(attrs)
    pair_stats = {}
    ov, sg, kt = [], [], []
    for m1, m2 in combinations(methods, 2):
        A, B = attrs[m1], attrs[m2]
        o = rank_overlap_at_k(A, B, k)
        s = sign_agreement(A, B, k)
        t = mean_kendall_tau(A, B)
        pair_stats[f"{m1}|{m2}"] = {"overlap@k": o, "sign_agree": s, "kendall_tau": t}
        ov.append(o); sg.append(s); kt.append(t)
    return {"methods": methods, "k": k, "n_instances": int(len(X_rej)),
            "pairwise": pair_stats,
            "mean_overlap@k": float(np.mean(ov)),
            "mean_sign_agree": float(np.mean(sg)),
            "mean_kendall_tau": float(np.mean(kt))}


# =========================================================================== #
# T2 — stability under bootstrap retraining                                   #
# =========================================================================== #
def _bootstrap_retrain(zoo: Zoo, name: str, seed: int) -> Zoo:
    """Refit (scaler + model) on a bootstrap resample of the training rows.

    A fresh scaler is re-estimated on the resample too (an honest retrain, not a
    frozen-preprocessing refit). Returns a lightweight Zoo sharing the same test
    rows so attributions are computed on identical instances.
    """
    rng = np.random.default_rng(seed)
    n = len(zoo.y_train)
    bidx = rng.integers(0, n, size=n)            # bootstrap (with replacement)
    Xb, yb = zoo.X_train_orig[bidx], zoo.y_train[bidx]
    scaler, est = fit_one(name, Xb, yb, scaler=None, seed=seed,
                          feature_names=zoo.feature_names)
    z = Zoo(feature_names=zoo.feature_names, scaler=scaler,
            models={name: est}, X_train_orig=Xb, y_train=yb,
            X_test_orig=zoo.X_test_orig, y_test=zoo.y_test,
            meta_test=zoo.meta_test, seed=seed)
    p_tr = _positive_class_proba(est, est.predict_proba(scaler.transform(Xb)))
    # reuse the base target-reject-rate policy (recompute tau on the retrain)
    z.thresholds[name] = float(np.quantile(p_tr, 1.0 - 0.25))
    return z


def test_stability(zoo: Zoo, name: str, X_inst: np.ndarray,
                   method: str = STABILITY_METHOD, k: int = TOPK,
                   B: int = B_RETRAIN, seed: int = SEED) -> dict:
    base = E.compute_attributions(zoo, name, X_inst, methods=(method,), seed=seed)[method]
    g_base = E.permutation_importance_global(zoo, name, seed=seed)
    overlaps, taus, g_taus = [], [], []
    for b in range(B):
        zb = _bootstrap_retrain(zoo, name, seed=1000 + b)
        Ab = E.compute_attributions(zb, name, X_inst, methods=(method,),
                                    seed=seed)[method]
        overlaps.append(rank_overlap_at_k(base, Ab, k))
        taus.append(mean_kendall_tau(base, Ab))
        g_b = E.permutation_importance_global(zb, name, seed=seed)
        gt, _ = kendalltau(g_base, g_b)
        if not np.isnan(gt):
            g_taus.append(gt)
    return {"method": method, "k": k, "B": B, "n_instances": int(len(X_inst)),
            "rank_stability@k": float(np.mean(overlaps)),
            "rank_stability@k_std": float(np.std(overlaps)),
            "kendall_stability": float(np.mean(taus)),
            "global_rank_stability": float(np.mean(g_taus)) if g_taus else float("nan")}


# =========================================================================== #
# T3 — monotonicity consistency                                               #
# =========================================================================== #
def test_monotonicity(zoo: Zoo, name: str, X_inst: np.ndarray,
                      method: str = "shap", seed: int = SEED,
                      step_std: float = 1.0) -> dict:
    prior = zoo.prior_sign_vector()
    priored = np.where(prior != 0)[0]

    # (a) attribution-monotone consistency: for each priored feature, does the
    # feature VALUE co-move with its attribution in the prior direction? A
    # monotone-increasing effect (prior +1) means higher x_j => more toward-
    # default attribution, i.e. spearman(x_j, attr_j) > 0. (Checking the sign of a
    # single instance's attribution instead would be confounded: a benign value
    # SHOULD get a protective negative attribution and that is not a violation.)
    A = E.compute_attributions(zoo, name, X_inst, methods=(method,), seed=seed)[method]
    per_feat = {}
    consistent = 0
    aligned_corrs = []
    for j in priored:
        xj = X_inst[:, j]
        if np.all(xj == xj[0]) or np.all(A[:, j] == A[0, j]):
            per_feat[zoo.feature_names[j]] = float("nan")
            continue
        rho, _ = spearmanr(xj, A[:, j])
        if np.isnan(rho):
            per_feat[zoo.feature_names[j]] = float("nan")
            continue
        per_feat[zoo.feature_names[j]] = float(rho)
        aligned_corrs.append(prior[j] * rho)          # >0 means prior-consistent
        if np.sign(rho) == prior[j]:
            consistent += 1
    valid = [v for v in per_feat.values() if not np.isnan(v)]
    attr_monotone_consistency = float(consistent / len(valid)) if valid else float("nan")
    mean_aligned_corr = float(np.mean(aligned_corrs)) if aligned_corrs else float("nan")

    # (b) model-response monotonicity (method-independent): perturb each priored
    # feature by +step_std in the risk-INCREASING direction; PD should not fall.
    stds = zoo.scaler.scale_          # per-feature std used by the scaler
    resp_hits, resp_total = 0, 0
    resp_per_feat = {}
    base_pd = zoo.pd_orig(name, X_inst)
    for j in priored:
        Xo = X_inst.copy()
        Xo[:, j] = Xo[:, j] + prior[j] * step_std * stds[j]   # risk-increasing move
        d = zoo.pd_orig(name, Xo) - base_pd
        ok = d >= -1e-9                                        # expected: PD rises
        resp_per_feat[zoo.feature_names[j]] = float(np.mean(ok))
        resp_hits += int(np.sum(ok)); resp_total += int(len(ok))
    model_response_monotonicity = float(resp_hits / resp_total) if resp_total else float("nan")

    return {"method": method, "n_instances": int(len(X_inst)),
            "priored_features": [zoo.feature_names[j] for j in priored],
            "attribution_monotone_consistency": attr_monotone_consistency,
            "attr_mean_aligned_corr": mean_aligned_corr,
            "attr_value_corr_by_feature": per_feat,
            "model_response_monotonicity": model_response_monotonicity,
            "response_by_feature": resp_per_feat}


# =========================================================================== #
# T4 — recourse validity + robustness under retraining                        #
# =========================================================================== #
def _apply_recourse(zoo: Zoo, X_orig: np.ndarray, level: int,
                    good_ref: np.ndarray) -> np.ndarray:
    """Bounded, actionable counterfactual.

    level 1: become CURRENT on every repayment-status month (PAY_* -> -1).
    level 2: additionally raise every repayment AMOUNT to the good-standing
             reference (median non-default payer), where currently below it.
    Never touches non-actionable features (limit, bills, education) or protected
    attributes (already excluded from the model).
    """
    Xc = X_orig.copy()
    pay_idx = [zoo.idx(c) for c in PAY_STATUS_COLS if c in zoo.feature_names]
    amt_idx = [zoo.idx(c) for c in PAY_AMT_COLS if c in zoo.feature_names]
    if level >= 1:
        for j in pay_idx:
            Xc[:, j] = np.minimum(Xc[:, j], PAY_CURRENT_VALUE)
    if level >= 2:
        for j in amt_idx:
            Xc[:, j] = np.maximum(Xc[:, j], good_ref[j])
    return Xc


def _flip_to_counterfactual(zoo: Zoo, name: str, X_rej: np.ndarray,
                            good_ref: np.ndarray):
    """Escalate recourse level until the decision flips (or give up).

    Returns ``(cf, flipped, level_used)`` where cf is the counterfactual for each
    rejected instance (unchanged rows for the un-flippable), flipped is a boolean
    mask, and level_used records how much action each needed (0 = none worked).
    """
    tau = zoo.thresholds[name]
    n = len(X_rej)
    cf = X_rej.copy()
    flipped = np.zeros(n, bool)
    level_used = np.zeros(n, int)
    for level in (1, 2):
        todo = ~flipped
        if not todo.any():
            break
        cand = _apply_recourse(zoo, X_rej[todo], level, good_ref)
        ok = zoo.pd_orig(name, cand) < tau
        idx = np.where(todo)[0][ok]
        cf[idx] = cand[ok]
        flipped[idx] = True
        level_used[idx] = level
    return cf, flipped, level_used


def _covariate_shift_zoo(zoo: Zoo, name: str, seed: int = SEED,
                         shift_var: str = "AGE") -> Zoo:
    """STUB for the GSE temporal-regime arm.

    Refit the model on a DIFFERENT sub-population than the base model saw: the
    base models are trained on the FULL training population (see build_zoo); the
    shifted model is refit on only the ABOVE-median (older) half of a held-out
    covariate (AGE, which is protected and excluded from features, so this is a
    pure population shift that leaves the feature schema intact). This induces a
    genuine covariate shift (not mere estimation noise) standing in for a
    macro-regime boundary. Clearly a stand-in, not a real temporal split — Taiwan
    has no time axis.
    """
    age = zoo.meta_train[shift_var]
    med = np.median(age)
    hi = age >= med                                    # the "future regime" subset
    Xh, yh = zoo.X_train_orig[hi], zoo.y_train[hi]
    scaler, est = fit_one(name, Xh, yh, scaler=None, seed=seed,
                          feature_names=zoo.feature_names)
    z = Zoo(feature_names=zoo.feature_names, scaler=scaler, models={name: est},
            X_train_orig=Xh, y_train=yh, X_test_orig=zoo.X_test_orig,
            y_test=zoo.y_test, meta_test=zoo.meta_test, seed=seed)
    p_tr = _positive_class_proba(est, est.predict_proba(scaler.transform(Xh)))
    z.thresholds[name] = float(np.quantile(p_tr, 1.0 - 0.25))
    return z


def test_recourse(zoo: Zoo, name: str, X_rej: np.ndarray,
                  B: int = B_RETRAIN, seed: int = SEED) -> dict:
    good_ref = E.good_standing_reference(zoo)
    cf, flipped, level = _flip_to_counterfactual(zoo, name, X_rej, good_ref)
    validity = float(np.mean(flipped))

    # robustness: does the SAME counterfactual still get approved under retrains?
    cf_valid = cf[flipped]
    if len(cf_valid) == 0:
        return {"n_rejected": int(len(X_rej)), "recourse_validity": validity,
                "mean_action_level": float("nan"),
                "recourse_robustness_retrain": float("nan"),
                "recourse_robustness_shift": float("nan")}

    # (a) bootstrap retrains (estimation variance) — REAL
    boot_rates = []
    for b in range(B):
        zb = _bootstrap_retrain(zoo, name, seed=2000 + b)
        approved = zb.pd_orig(name, cf_valid) < zb.thresholds[name]
        boot_rates.append(float(np.mean(approved)))

    # (b) covariate-shift retrain (GSE temporal STUB)
    zs = _covariate_shift_zoo(zoo, name, seed=seed)
    approved_shift = zs.pd_orig(name, cf_valid) < zs.thresholds[name]

    return {"n_rejected": int(len(X_rej)),
            "recourse_validity": validity,
            "mean_action_level": float(np.mean(level[flipped])),
            "recourse_robustness_retrain": float(np.mean(boot_rates)),
            "recourse_robustness_retrain_std": float(np.std(boot_rates)),
            "recourse_robustness_shift_STUB": float(np.mean(approved_shift))}


# =========================================================================== #
# Driver                                                                      #
# =========================================================================== #
def _rejected_test(zoo: Zoo, name: str, n_cap: int, seed: int) -> np.ndarray:
    """Return up to ``n_cap`` rejected (predicted-default) test instances."""
    dec = zoo.decision(name, zoo.X_test_orig)
    rej = np.where(dec == 1)[0]
    if len(rej) > n_cap:
        rng = np.random.default_rng(seed)
        rej = np.sort(rng.choice(rej, size=n_cap, replace=False))
    return zoo.X_test_orig[rej]


def run_battery(seed: int = SEED) -> dict:
    zoo = build_zoo(seed=seed)
    report = {"dataset": "UCI Taiwan (Default of Credit Card Clients), 30k, single "
                         "Apr-Sep 2005 cross-section — MACHINERY DEMO, not the Q1 "
                         "empirical headline (temporal arm GSE-gated).",
              "n_train": int(len(zoo.y_train)), "n_test": int(len(zoo.y_test)),
              "features_used": zoo.feature_names,
              "protected_excluded": list(zoo.meta_test.keys()),
              "topk": TOPK, "models": {}}

    from sklearn.metrics import roc_auc_score
    print("=" * 78)
    print("UK-M3 regulator-aligned XAI battery — run on UCI Taiwan (machinery demo)")
    print("=" * 78)
    print(f"train n={len(zoo.y_train)}  test n={len(zoo.y_test)}  "
          f"test default rate={zoo.y_test.mean():.4f}")
    print(f"features (protected {list(zoo.meta_test)} excluded): {len(zoo.feature_names)}")
    print(f"pre-specified: TOPK={TOPK}, N_DISAGREE={N_DISAGREE}, "
          f"N_STABILITY={N_STABILITY}, B_RETRAIN={B_RETRAIN}, method={STABILITY_METHOD}")

    for name in MODELS:
        auc = roc_auc_score(zoo.y_test, zoo.pd_orig(name, zoo.X_test_orig))
        Xd = _rejected_test(zoo, name, N_DISAGREE, seed)
        Xs = _rejected_test(zoo, name, N_STABILITY, seed + 1)
        Xr = _rejected_test(zoo, name, N_RECOURSE, seed + 2)

        t1 = test_disagreement(zoo, name, Xd, k=TOPK, seed=seed)
        t1b = test_disagreement(zoo, name, Xd, k=TOPK_ALT, seed=seed)
        t2 = test_stability(zoo, name, Xs, seed=seed)
        t3 = test_monotonicity(zoo, name, zoo.X_test_orig[:2000], seed=seed)
        t4 = test_recourse(zoo, name, Xr, seed=seed)

        report["models"][name] = {"test_auc": float(auc),
                                  "decision_threshold": zoo.thresholds[name],
                                  "T1_disagreement_k3": t1,
                                  "T1_disagreement_k5": t1b,
                                  "T2_stability": t2,
                                  "T3_monotonicity": t3,
                                  "T4_recourse": t4}

        print("\n" + "-" * 78)
        print(f"MODEL: {name}   test AUC={auc:.4f}   tau={zoo.thresholds[name]:.3f}")
        print("-" * 78)
        print(f"  T1 cross-method disagreement (SHAP/gradient/occlusion, "
              f"n={t1['n_instances']} rejected):")
        print(f"       mean feature-overlap@3 = {t1['mean_overlap@k']:.3f}  "
              f"(@5 = {t1b['mean_overlap@k']:.3f})   [1.0=always agree]")
        print(f"       mean sign-agreement    = {t1['mean_sign_agree']:.3f}")
        print(f"       mean Kendall-tau       = {t1['mean_kendall_tau']:.3f}")
        for pair, s in t1["pairwise"].items():
            print(f"         {pair:20s} overlap@3={s['overlap@k']:.3f} "
                  f"sign={s['sign_agree']:.3f} tau={s['kendall_tau']:.3f}")
        print(f"  T2 stability under {t2['B']} bootstrap retrains "
              f"(method={t2['method']}, n={t2['n_instances']}):")
        print(f"       rank-stability@3      = {t2['rank_stability@k']:.3f} "
              f"(+/-{t2['rank_stability@k_std']:.3f})")
        print(f"       kendall-stability     = {t2['kendall_stability']:.3f}")
        print(f"       global-rank-stability = {t2['global_rank_stability']:.3f}")
        print(f"  T3 monotonicity consistency vs economic priors "
              f"({len(t3['priored_features'])} priored features):")
        print(f"       attribution-monotone consistency = "
              f"{t3['attribution_monotone_consistency']:.3f} "
              f"(mean aligned rho={t3['attr_mean_aligned_corr']:.3f})")
        print(f"       model-response monotonicity      = {t3['model_response_monotonicity']:.3f}")
        print(f"  T4 recourse (n_rejected={t4['n_rejected']}):")
        print(f"       recourse validity                 = {t4['recourse_validity']:.3f}")
        print(f"       robustness under bootstrap retrain = "
              f"{t4['recourse_robustness_retrain']:.3f}")
        print(f"       robustness under covariate-shift   = "
              f"{t4['recourse_robustness_shift_STUB']:.3f}   [STUB for GSE temporal arm]")

    out_dir = Path(__file__).resolve().parent
    (out_dir / "battery_report.json").write_text(json.dumps(report, indent=2))
    print("\n" + "=" * 78)
    print(f"report written: {out_dir / 'battery_report.json'}")
    try:
        _make_figure(report, out_dir.parent / "figures" / "Figure_3_battery.png")
        print(f"figure written: {out_dir.parent / 'figures' / 'Figure_3_battery.png'}")
    except Exception as ex:                              # pragma: no cover
        print(f"(figure skipped: {ex})")
    return report


def _make_figure(report: dict, path: Path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    models = list(report["models"])
    fig, ax = plt.subplots(1, 4, figsize=(17, 4.2))

    ov = [report["models"][m]["T1_disagreement_k3"]["mean_overlap@k"] for m in models]
    kt = [report["models"][m]["T1_disagreement_k3"]["mean_kendall_tau"] for m in models]
    st = [report["models"][m]["T2_stability"]["rank_stability@k"] for m in models]
    mono = [report["models"][m]["T3_monotonicity"]["model_response_monotonicity"] for m in models]
    val = [report["models"][m]["T4_recourse"]["recourse_validity"] for m in models]
    rob = [report["models"][m]["T4_recourse"]["recourse_robustness_retrain"] for m in models]
    rsh = [report["models"][m]["T4_recourse"]["recourse_robustness_shift_STUB"] for m in models]
    x = np.arange(len(models))

    ax[0].bar(x - 0.2, ov, 0.4, label="overlap@3")
    ax[0].bar(x + 0.2, kt, 0.4, label="Kendall-tau")
    ax[0].set_title("T1 cross-method disagreement\n(higher = more agreement)")
    ax[0].axhline(1.0, ls=":", c="grey"); ax[0].legend(fontsize=8)

    ax[1].bar(x, st, color="#4c72b0")
    ax[1].set_title("T2 rank-stability@3\nunder bootstrap retrain")
    ax[1].set_ylim(0, 1)

    ax[2].bar(x, mono, color="#55a868")
    ax[2].set_title("T3 model-response\nmonotonicity")
    ax[2].set_ylim(0, 1); ax[2].axhline(1.0, ls=":", c="grey")

    ax[3].bar(x - 0.27, val, 0.27, label="validity")
    ax[3].bar(x, rob, 0.27, label="post-retrain")
    ax[3].bar(x + 0.27, rsh, 0.27, label="post-shift (STUB)")
    ax[3].set_title("T4 recourse validity\n& robustness")
    ax[3].set_ylim(0, 1); ax[3].legend(fontsize=8)

    for a in ax:
        a.set_xticks(x); a.set_xticklabels(models, rotation=30, ha="right", fontsize=8)
    fig.suptitle("UK-M3 regulator-aligned XAI battery — UCI Taiwan (machinery demo; "
                 "temporal arm GSE-gated)", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    run_battery()
