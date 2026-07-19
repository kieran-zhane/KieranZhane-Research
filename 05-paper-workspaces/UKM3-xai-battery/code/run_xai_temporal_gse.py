"""
run_xai_temporal_gse.py — the UK-M3 TEMPORAL wedge on REAL GSE loan-level data.

The Taiwan battery (battery.py) is a single 2005 cross-section: its temporal
robustness axis is a labelled STUB (a within-Taiwan AGE-median covariate split).
This script replaces that stub with a GENUINE macro-regime retrain boundary from
the Freddie Mac Single-Family Loan-Level dataset: models are trained on the
**pre-GFC calm** block (1999-2004 vintages) and RETRAINED on the **GFC crisis**
block (2005-2008 vintages), and we measure — for the SAME declined applicants —
what the crisis retrain does to (a) their top-k adverse-action reasons and (b)
the recourse we handed them.

Deliverables mapped to the pinned EBA/ECB expectations (battery_spec.md):

  PRIMARY (the wedge)
  (a) EXPLANATION STABILITY across the pre-GFC -> GFC retrain boundary
      - rank_overlap@k and Kendall-tau between the pre-GFC and GFC-retrained
        explanations of the SAME applicants (>=3 attribution methods).
      - Isolated against a WITHIN-pre-GFC bootstrap-retrain baseline
        (estimation variance) so the regime effect is not just refit noise.
      -> ECB IMG para 43(a) p.19 (stability under the randomness of training) and
         EBA Annex I p.22 ("parameters should generally be stable").
  (b) RECOURSE ROBUSTNESS across the same boundary
      - recourse_validity under the pre-GFC model, then the fraction of those
        counterfactuals STILL approved under the GFC-retrained model, vs the same
        under the bootstrap baseline.
      -> ECB IMG para 41 p.18 (monitor how updates change the model's outputs/
         logic) + para 64 p.24 ("actionable"); EBA Annex I p.23 (durability of
         the output-driver relation). This is the least-covered axis = M3's wedge.

  SECONDARY
  (T1) CROSS-METHOD DISAGREEMENT on adverse-action reasons on the GSE data.
      -> EBA para 30 p.10 (explainability a main challenge) + ECB para 64 p.24
         ("robust").

EVERY metric definition is REUSED from the pre-specified battery (battery.py /
explainers.py) — nothing is redefined here after seeing the data. The only new
code is (i) the GSE data plumbing, (ii) the real regime retrain (replacing the
AGE-median stub), and (iii) the GSE recourse action set (observable underwriting
levers; SFLLD has NO protected attributes, so adverse-action reasons are
observable features by construction — MEMORY hard rule).

Reproducible: SEED=0 throughout; deterministic. Licence: writes only AGGREGATE
JSON + prose, never raw GSE loan rows.

Run:  python run_xai_temporal_gse.py
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import kendalltau

# --- shared-credit-data + UK-M3 battery code on the path -------------------- #
ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
            "Portfolio/Summer 2026 Research")
HERE = Path(__file__).resolve().parent
# shared lib first, THEN the UK-M3 code dir at the front, so `models` resolves to
# the UK-M3 Zoo module while `data` still resolves to the shared loader it imports.
sys.path.insert(0, str(ROOT / "05-paper-workspaces/_shared-credit-data/code"))
sys.path.insert(0, str(HERE))                                   # battery modules

# Pre-specified metric primitives + explainers, reused VERBATIM from the battery.
from battery import rank_overlap_at_k, sign_agreement, mean_kendall_tau  # noqa: E402
from explainers import compute_attributions, good_standing_reference     # noqa: E402
from models import Zoo, fit_one, _positive_class_proba                    # noqa: E402
from sklearn.metrics import roc_auc_score                                 # noqa: E402
from sklearn.preprocessing import StandardScaler                          # noqa: E402

# ----------------------------- pre-specified constants --------------------- #
SEED = 0
K_HORIZON = 36              # fixed-horizon default label (months) — lets GFC in
TOPK = 3                   # adverse-action "principal reasons" convention
TOPK_ALT = 5
TARGET_REJECT_RATE = 0.25  # decline the worst ~25% (adverse-action population)
N_TRAIN = 100_000          # per-block training subsample (tractable, ample)
N_EVAL_POOL = 120_000      # held-out pre-GFC applicants to draw declined set from
N_DISAGREE = 300           # rejected instances for T1 cross-method disagreement
N_STABILITY = 150          # rejected instances for the SHAP-heavy stability test
N_RECOURSE = 400           # rejected instances for recourse
B_RETRAIN = 8              # within-regime bootstrap retrains (the baseline)
MODELS = ("scorecard", "gbm", "mlp")
METHODS = ("shap", "gradient", "occlusion")     # >=3 per-instance attributions

FEATURES = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
            "original_dti", "original_upb", "original_ltv",
            "original_interest_rate", "original_loan_term", "number_of_borrowers"]

# Economic-prior direction of each feature on PD (for reporting; declared before
# any result is seen). +1 => larger value raises PD; -1 => larger value lowers PD.
GSE_PRIOR_SIGN = {"credit_score": -1, "original_ltv": +1, "original_cltv": +1,
                  "original_dti": +1, "original_interest_rate": +1,
                  "number_of_borrowers": -1}
# Actionable underwriting levers for recourse (a genuine applicant action set):
#   raise credit_score; lower LTV/CLTV (bigger down-payment); lower DTI (pay down
#   debt). NEVER touch the offered rate, term, units, MI, or loan size — and there
#   are NO protected attributes in SFLLD to touch. Directions are toward "good
#   standing" (median of the non-default training population).
RECOURSE_UP = ["credit_score"]                               # move UP toward ref
RECOURSE_DOWN = ["original_ltv", "original_cltv", "original_dti"]  # move DOWN

LOCAL = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---"
             "Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/"
             "a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/fsp")
LATEST = 202509
OUT = HERE.parent
t0 = time.time()


# =========================================================================== #
# Data                                                                        #
# =========================================================================== #
def yyyymm_diff(a, b):
    a = pd.to_numeric(a, errors="coerce"); b = pd.to_numeric(b, errors="coerce")
    return (a // 100 - b // 100) * 12 + (a % 100 - b % 100)


def add_months(yyyymm, delta):
    m = (yyyymm // 100) * 12 + (yyyymm % 100) - 1 + delta
    return (m // 12) * 100 + (m % 12) + 1


def load_blocks():
    """Load the pre-GFC and GFC blocks with the fixed-horizon 36m default label.

    Returns (pre_df, gfc_df, cutoff). Both blocks are fully observed for K
    months (pre-GFC vintages end 2004, GFC end 2008; cutoff = 202509 - 36).
    """
    cols = FEATURES + ["default", "default_period", "date", "regime"]
    df = pd.concat([pd.read_parquet(p, columns=cols)
                    for p in sorted(LOCAL.glob("*.parquet"))], ignore_index=True)
    df["mtd"] = yyyymm_diff(df["default_period"], df["date"])
    cutoff = add_months(LATEST, -K_HORIZON)
    df = df[df["date"] <= cutoff].copy()
    df["y"] = ((df["default"] == 1) & (df["mtd"] >= 0) &
               (df["mtd"] <= K_HORIZON)).astype(int)
    pre = df[df["regime"] == "pre_gfc"].copy()
    gfc = df[df["regime"] == "gfc"].copy()
    return pre, gfc, int(cutoff)


# =========================================================================== #
# Zoo construction (reusing models.fit_one + the shared Zoo container)         #
# =========================================================================== #
def build_base_zoo(Xtr, ytr, Xev, yev, seed=SEED):
    """Fit all MODELS on one shared scaled space; eval on the held-out pool."""
    Xtr = np.asarray(Xtr, float); Xev = np.asarray(Xev, float)
    scaler = StandardScaler().fit(Xtr)
    models, thresholds = {}, {}
    for name in MODELS:
        _, est = fit_one(name, Xtr, ytr, scaler=scaler, seed=seed,
                         feature_names=FEATURES)
        models[name] = est
        p_tr = _positive_class_proba(est, est.predict_proba(scaler.transform(Xtr)))
        thresholds[name] = float(np.quantile(p_tr, 1.0 - TARGET_REJECT_RATE))
    return Zoo(feature_names=list(FEATURES), scaler=scaler, models=models,
               X_train_orig=Xtr, y_train=np.asarray(ytr, int),
               X_test_orig=Xev, y_test=np.asarray(yev, int),
               meta_test={}, thresholds=thresholds, seed=seed)


def fit_single_zoo(name, Xtr, ytr, base_zoo, seed):
    """One-model Zoo trained on (Xtr,ytr); shares the base eval rows so
    attributions are computed on identical applicants. Threshold re-estimated on
    the new training scores (honest retrain: fresh scaler + fresh tau)."""
    Xtr = np.asarray(Xtr, float)
    scaler, est = fit_one(name, Xtr, ytr, scaler=None, seed=seed,
                          feature_names=base_zoo.feature_names)
    z = Zoo(feature_names=base_zoo.feature_names, scaler=scaler,
            models={name: est}, X_train_orig=Xtr, y_train=np.asarray(ytr, int),
            X_test_orig=base_zoo.X_test_orig, y_test=base_zoo.y_test,
            meta_test=base_zoo.meta_test, seed=seed)
    p_tr = _positive_class_proba(est, est.predict_proba(scaler.transform(Xtr)))
    z.thresholds[name] = float(np.quantile(p_tr, 1.0 - TARGET_REJECT_RATE))
    return z


def bootstrap_zoos(name, base_zoo, B, seed0):
    """B within-pre-GFC bootstrap retrains of ONE model (estimation-variance
    baseline). Resamples the base training rows with replacement, refits scaler +
    model + threshold. This is the same construction as the battery's
    _bootstrap_retrain, inlined so the SAME B zoos serve both stability and
    recourse (compute once, reuse)."""
    zs = []
    n = len(base_zoo.y_train)
    for b in range(B):
        rng = np.random.default_rng(seed0 + b)
        bidx = rng.integers(0, n, size=n)
        zb = fit_single_zoo(name, base_zoo.X_train_orig[bidx],
                            base_zoo.y_train[bidx], base_zoo, seed=seed0 + b)
        zs.append(zb)
    return zs


# =========================================================================== #
# GSE recourse action set (observable underwriting levers; bounded/actionable)  #
# =========================================================================== #
def apply_recourse(zoo, X_orig, level, good_ref):
    """Bounded, actionable counterfactual toward good standing.

    level 1: raise credit_score to the good-standing reference (where below it).
    level 2: additionally lower LTV, CLTV, DTI to the good-standing reference
             (where above it).
    Never touches the offered rate/term/units/MI/loan size; SFLLD has no
    protected attributes to touch. Moves ONLY toward the reference, never past it.
    """
    Xc = X_orig.copy()
    if level >= 1:
        for f in RECOURSE_UP:
            j = zoo.idx(f)
            Xc[:, j] = np.maximum(Xc[:, j], good_ref[j])
    if level >= 2:
        for f in RECOURSE_DOWN:
            j = zoo.idx(f)
            Xc[:, j] = np.minimum(Xc[:, j], good_ref[j])
    return Xc


def flip_to_counterfactual(zoo, name, X_rej, good_ref):
    """Escalate the recourse level until the pre-GFC decision flips (PD < tau)."""
    tau = zoo.thresholds[name]
    n = len(X_rej)
    cf = X_rej.copy()
    flipped = np.zeros(n, bool)
    level_used = np.zeros(n, int)
    for level in (1, 2):
        todo = ~flipped
        if not todo.any():
            break
        cand = apply_recourse(zoo, X_rej[todo], level, good_ref)
        ok = zoo.pd_orig(name, cand) < tau
        idx = np.where(todo)[0][ok]
        cf[idx] = cand[ok]
        flipped[idx] = True
        level_used[idx] = level
    return cf, flipped, level_used


# =========================================================================== #
# Helpers                                                                      #
# =========================================================================== #
def rejected_instances(zoo, name, n_cap, seed):
    """Up to n_cap applicants DECLINED by ``name`` in the held-out eval pool."""
    dec = zoo.decision(name, zoo.X_test_orig)
    rej = np.where(dec == 1)[0]
    if len(rej) > n_cap:
        rng = np.random.default_rng(seed)
        rej = np.sort(rng.choice(rej, size=n_cap, replace=False))
    return zoo.X_test_orig[rej]


def _pairwise_stability(A_ref: dict, A_other: dict, k: int) -> dict:
    """rank_overlap@k + Kendall-tau, per method, between two explanation sets of
    the SAME applicants (reusing the battery's pre-specified primitives)."""
    out = {}
    for m in A_ref:
        if m not in A_other:
            continue
        out[m] = {"rank_overlap@k": rank_overlap_at_k(A_ref[m], A_other[m], k),
                  "kendall_tau": mean_kendall_tau(A_ref[m], A_other[m])}
    return out


def _mean_over_bootstraps(A_ref: dict, A_boots: list[dict], k: int) -> dict:
    """Mean per-method stability of A_ref against each bootstrap explanation."""
    acc = {m: {"rank_overlap@k": [], "kendall_tau": []} for m in A_ref}
    for Ab in A_boots:
        s = _pairwise_stability(A_ref, Ab, k)
        for m, v in s.items():
            acc[m]["rank_overlap@k"].append(v["rank_overlap@k"])
            acc[m]["kendall_tau"].append(v["kendall_tau"])
    return {m: {"rank_overlap@k": float(np.nanmean(a["rank_overlap@k"])),
                "rank_overlap@k_std": float(np.nanstd(a["rank_overlap@k"])),
                "kendall_tau": float(np.nanmean(a["kendall_tau"]))}
            for m, a in acc.items()}


# =========================================================================== #
# Driver                                                                       #
# =========================================================================== #
def run():
    print("=" * 80)
    print("UK-M3 TEMPORAL wedge on REAL Freddie SFLLD — pre-GFC -> GFC retrain")
    print("=" * 80)
    pre, gfc, cutoff = load_blocks()
    print(f"loaded blocks: pre_gfc n={len(pre):,} (defrate {pre['y'].mean():.4f})"
          f"  gfc n={len(gfc):,} (defrate {gfc['y'].mean():.4f})  "
          f"cutoff<= {cutoff}", flush=True)

    rng = np.random.default_rng(SEED)
    pre = pre.sample(frac=1.0, random_state=SEED).reset_index(drop=True)
    gfc = gfc.sample(frac=1.0, random_state=SEED).reset_index(drop=True)

    # pre-GFC: training block + held-out evaluation pool (declined applicants).
    Xpre = pre[FEATURES].to_numpy(float); ypre = pre["y"].to_numpy(int)
    Xtr_pre, ytr_pre = Xpre[:N_TRAIN], ypre[:N_TRAIN]
    Xev = Xpre[N_TRAIN:N_TRAIN + N_EVAL_POOL]
    yev = ypre[N_TRAIN:N_TRAIN + N_EVAL_POOL]
    # GFC training block (the retrain target).
    Xtr_gfc = gfc[FEATURES].to_numpy(float)[:N_TRAIN]
    ytr_gfc = gfc["y"].to_numpy(int)[:N_TRAIN]

    # Median-impute NaN origination fields (mi_pct etc.) with PRE-GFC TRAINING
    # medians — a fixed data-cleaning step applied identically to every block, so
    # the SAME applicant vectors are compared across the retrain boundary (only
    # the MODEL retrains, not the imputation policy). scorecard/MLP cannot ingest
    # NaN; the GBM could, but a single imputation keeps all three on one schema.
    med = np.nanmedian(Xtr_pre, axis=0)

    def impute(X):
        X = np.asarray(X, float).copy()
        bad = np.where(np.isnan(X))
        X[bad] = np.take(med, bad[1])
        return X

    Xtr_pre, Xev, Xtr_gfc = impute(Xtr_pre), impute(Xev), impute(Xtr_gfc)
    report_impute = {"n_nan_cols": int(np.sum(np.isnan(med) == False)),
                     "imputed_with": "pre_gfc training medians"}

    base = build_base_zoo(Xtr_pre, ytr_pre, Xev, yev)

    report = {
        "dataset": "Freddie Mac SFLLD (Single-Family Loan-Level), rich stratified "
                   "sample. REAL macro-regime retrain boundary (pre-GFC calm "
                   "1999-2004 -> GFC crisis 2005-2008). Replaces the Taiwan "
                   "AGE-median covariate STUB in battery.py with a genuine "
                   "temporal boundary — the GSE-gated wedge of UK-M3.",
        "label": f"fixed-horizon default within {K_HORIZON} months of origination",
        "cutoff_vintage": cutoff, "seed": SEED, "topk": TOPK,
        "target_reject_rate": TARGET_REJECT_RATE,
        "features_used": FEATURES,
        "protected_attributes": "ABSENT in SFLLD — adverse-action reasons are "
                                "observable underwriting features by construction",
        "economic_prior_sign": GSE_PRIOR_SIGN, "imputation": report_impute,
        "recourse_action_set": {"raise_toward_good_standing": RECOURSE_UP,
                                "lower_toward_good_standing": RECOURSE_DOWN},
        "n_train_per_block": N_TRAIN, "n_eval_pool": N_EVAL_POOL,
        "B_bootstrap": B_RETRAIN, "methods": list(METHODS),
        "block_default_rates": {"pre_gfc": float(pre["y"].mean()),
                                "gfc": float(gfc["y"].mean())},
        "models": {}}

    for name in MODELS:
        print("\n" + "-" * 80)
        auc_pre = roc_auc_score(base.y_test, base.pd_orig(name, base.X_test_orig))
        # regime-retrained (GFC) single-model zoo + within-pre-GFC bootstraps
        z_gfc = fit_single_zoo(name, Xtr_gfc, ytr_gfc, base, seed=SEED)
        auc_gfc = roc_auc_score(base.y_test, z_gfc.pd_orig(name, base.X_test_orig))
        z_boot = bootstrap_zoos(name, base, B_RETRAIN, seed0=1000)
        print(f"MODEL {name}: pre-GFC AUC={auc_pre:.4f} (tau={base.thresholds[name]:.3f})"
              f"  GFC-retrained AUC={auc_gfc:.4f} (tau={z_gfc.thresholds[name]:.3f})",
              flush=True)

        # ---- (a) EXPLANATION STABILITY across the retrain boundary ---------- #
        Xs = rejected_instances(base, name, N_STABILITY, seed=SEED + 1)
        A_pre = compute_attributions(base, name, Xs, methods=METHODS, seed=SEED)
        A_gfc = compute_attributions(z_gfc, name, Xs, methods=METHODS, seed=SEED)
        A_boot = [compute_attributions(zb, name, Xs, methods=METHODS, seed=SEED)
                  for zb in z_boot]

        stab = {}
        for k in (TOPK, TOPK_ALT):
            regime = _pairwise_stability(A_pre, A_gfc, k)
            boot = _mean_over_bootstraps(A_pre, A_boot, k)
            stab[f"k{k}"] = {"regime_pre_to_gfc": regime,
                            "bootstrap_baseline": boot,
                            # regime EFFECT beyond estimation variance (>0 = the
                            # crisis retrain destabilises reasons more than refit)
                            "regime_effect_overlap_drop": {
                                m: float(boot[m]["rank_overlap@k"]
                                         - regime[m]["rank_overlap@k"])
                                for m in regime if m in boot}}

        # global permutation-importance ranking shift (cross-check)
        from explainers import permutation_importance_global as gimp
        g_pre = gimp(base, name, seed=SEED)
        g_gfc = gimp(z_gfc, name, seed=SEED)
        gt, _ = kendalltau(g_pre, g_gfc)
        g_boot = [kendalltau(g_pre, gimp(zb, name, seed=SEED))[0] for zb in z_boot]
        global_shift = {"regime_global_kendall": float(gt),
                        "bootstrap_global_kendall": float(np.nanmean(g_boot)),
                        "pre_gfc_top_feature": FEATURES[int(np.argmax(g_pre))],
                        "gfc_top_feature": FEATURES[int(np.argmax(g_gfc))]}

        # ---- (b) RECOURSE ROBUSTNESS across the retrain boundary ------------ #
        Xr = rejected_instances(base, name, N_RECOURSE, seed=SEED + 2)
        good_ref = good_standing_reference(base)
        cf, flipped, level = flip_to_counterfactual(base, name, Xr, good_ref)
        validity = float(np.mean(flipped))
        cf_valid = cf[flipped]
        if len(cf_valid):
            regime_rob = float(np.mean(
                z_gfc.pd_orig(name, cf_valid) < z_gfc.thresholds[name]))
            boot_rob = [float(np.mean(
                zb.pd_orig(name, cf_valid) < zb.thresholds[name])) for zb in z_boot]
            recourse = {"n_rejected": int(len(Xr)),
                        "recourse_validity": validity,
                        "mean_action_level": float(np.mean(level[flipped])),
                        "robustness_bootstrap": float(np.mean(boot_rob)),
                        "robustness_bootstrap_std": float(np.std(boot_rob)),
                        "robustness_regime_pre_to_gfc": regime_rob,
                        "regime_effect_robustness_drop":
                            float(np.mean(boot_rob) - regime_rob)}
        else:
            recourse = {"n_rejected": int(len(Xr)), "recourse_validity": validity,
                        "mean_action_level": float("nan"),
                        "robustness_bootstrap": float("nan"),
                        "robustness_regime_pre_to_gfc": float("nan"),
                        "regime_effect_robustness_drop": float("nan")}

        # ---- (T1) CROSS-METHOD DISAGREEMENT (secondary) --------------------- #
        Xd = rejected_instances(base, name, N_DISAGREE, seed=SEED)
        Ad = compute_attributions(base, name, Xd, methods=METHODS, seed=SEED)
        from itertools import combinations
        ov, sg, kt, pair = [], [], [], {}
        for m1, m2 in combinations(list(Ad), 2):
            o = rank_overlap_at_k(Ad[m1], Ad[m2], TOPK)
            s = sign_agreement(Ad[m1], Ad[m2], TOPK)
            t = mean_kendall_tau(Ad[m1], Ad[m2])
            pair[f"{m1}|{m2}"] = {"overlap@k": o, "sign_agree": s, "kendall_tau": t}
            ov.append(o); sg.append(s); kt.append(t)
        t1 = {"n_instances": int(len(Xd)), "methods": list(Ad), "pairwise": pair,
              "mean_overlap@k": float(np.mean(ov)),
              "mean_sign_agree": float(np.mean(sg)),
              "mean_kendall_tau": float(np.mean(kt))}

        report["models"][name] = {
            "auc_pre_gfc": float(auc_pre), "auc_gfc_retrained": float(auc_gfc),
            "tau_pre_gfc": base.thresholds[name], "tau_gfc": z_gfc.thresholds[name],
            "n_declined_stability": int(len(Xs)),
            "explanation_stability": stab,
            "global_importance_shift": global_shift,
            "recourse_robustness": recourse,
            "T1_cross_method_disagreement": t1}

        # --- console summary ------------------------------------------------- #
        s3 = stab["k3"]
        print(f"  (a) STABILITY @k=3  regime(pre->GFC) vs bootstrap baseline:")
        for m in s3["regime_pre_to_gfc"]:
            r = s3["regime_pre_to_gfc"][m]; b = s3["bootstrap_baseline"][m]
            print(f"       {m:9s} overlap@3 regime={r['rank_overlap@k']:.3f} "
                  f"boot={b['rank_overlap@k']:.3f} (drop {b['rank_overlap@k']-r['rank_overlap@k']:+.3f})"
                  f"  tau regime={r['kendall_tau']:.3f} boot={b['kendall_tau']:.3f}")
        print(f"      global-importance Kendall  regime={global_shift['regime_global_kendall']:.3f} "
              f"boot={global_shift['bootstrap_global_kendall']:.3f}  "
              f"top feat {global_shift['pre_gfc_top_feature']} -> {global_shift['gfc_top_feature']}")
        print(f"  (b) RECOURSE  validity={recourse['recourse_validity']:.3f}  "
              f"still-valid: bootstrap={recourse['robustness_bootstrap']:.3f} "
              f"regime(GFC)={recourse['robustness_regime_pre_to_gfc']:.3f} "
              f"(drop {recourse['regime_effect_robustness_drop']:+.3f})")
        print(f"  (T1) cross-method overlap@3={t1['mean_overlap@k']:.3f} "
              f"sign={t1['mean_sign_agree']:.3f} tau={t1['mean_kendall_tau']:.3f}")

    (OUT / "results").mkdir(exist_ok=True)
    out_json = OUT / "results" / "xai_temporal_gse.json"
    out_json.write_text(json.dumps(report, indent=2, default=float))
    print("\n" + "=" * 80)
    print(f"written: {out_json}")
    print(f"DONE in {round(time.time() - t0, 1)}s")
    return report


if __name__ == "__main__":
    run()
