"""UK-M2 CreditShift benchmark on real Freddie SFLLD.

The benchmark artifact = FIXED regime splits (train on the pre-GFC calm block,
evaluate OUT-OF-TIME on each later regime at a 36-month fixed horizon) + a
BASELINE ZOO (logistic scorecard, HistGBM, MLP, XGBoost, LightGBM) + a
STANDARDIZED DECAY SUITE (AUC, Brier, ECE, marginal conformal coverage AND
class-conditional default-class coverage, each with a DECAY = control - crisis)
+ an ADAPTATION comparison at the GFC boundary + a LEADERBOARD.

Consistent with UK-M1: the headline is that CLASS-CONDITIONAL (default-class)
conformal coverage decays in every out-of-time regime cell even where AUC barely
moves; marginal coverage is met by the easy non-default majority and is
misleading on imbalanced PD. (The earlier "across every regime boundary"
attribution is withdrawn: the A1 placebo shows a within-calm displacement
matches the smallest cross-regime decay, attacks/V2-RUN.md.)

Licence: reads the LOCAL loan-level sample; writes ONLY aggregate JSON + prose.
Deterministic (SEED=0). Run with the shared venv.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.isotonic import IsotonicRegression
from sklearn.impute import SimpleImputer
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
SHARED = ROOT / "05-paper-workspaces/_shared-credit-data"
sys.path.insert(0, str(SHARED / "code"))
import conformal as cp        # noqa: E402
import metrics as mx          # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_splits as rulemod  # noqa: E402  (the canonical versioned split rule)

OUT = ROOT / "05-paper-workspaces/UKM2-creditshift-benchmark"
# Default stratified-sample location (the reference frame the paper reports on).
# Override with --frame to point at any conforming licensed frame directory.
# (An earlier draft pinned a session-local temp path here; that default is
# withdrawn as unreproducible. The default is now the shared sample directory.)
DEFAULT_FRAME = (ROOT / "05-paper-workspaces" / "_shared-credit-data" / "data"
                 / "processed" / "freddie_sample_parts")
_ap = argparse.ArgumentParser(description="CreditShift (UK-M2) benchmark run.")
_ap.add_argument("--frame", type=Path, default=DEFAULT_FRAME,
                 help="directory of loan-level parquet shards for the (sampled) licensed frame")
_args, _ = _ap.parse_known_args()
LOCAL = _args.frame
FEATURES = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
            "original_dti", "original_upb", "original_ltv",
            "original_interest_rate", "original_loan_term", "number_of_borrowers"]
LATEST = 202509           # latest reporting month in the data (2025Q3)
SEED = 0
H = 36                    # benchmark fixed horizon (months)
# The benchmark train block and the ordered out-of-time evaluation regimes.
TRAIN_REGIME = "pre_gfc"
TEST_REGIMES = ["gfc", "post_gfc_calm", "covid_forbearance", "rate_shock"]
ALPHAS = (0.1, 0.2)
# Fixed pre-GFC partition sizes (shuffled at SEED=0): train / calib / control.
N_TRAIN, N_CALIB, N_CONTROL = 300_000, 60_000, 50_000
N_TEST_MAX = 60_000       # per-regime out-of-time test cap
t0 = time.time()


def yyyymm_diff(a, b):
    a = pd.to_numeric(a, errors="coerce"); b = pd.to_numeric(b, errors="coerce")
    return (a // 100 - b // 100) * 12 + (a % 100 - b % 100)


def add_months(yyyymm, delta):
    m = (yyyymm // 100) * 12 + (yyyymm % 100) - 1 + delta
    return (m // 12) * 100 + (m % 12) + 1


def brier(p1, y):
    return float(np.mean((np.asarray(p1, float) - np.asarray(y, float)) ** 2))


def proba_matrix(model, X):
    p1 = model.predict_proba(X)[:, 1]
    p1 = np.clip(p1, 1e-12, 1 - 1e-12)
    return np.column_stack([1.0 - p1, p1])


# --------------------------------------------------------------------------- #
# Baseline zoo. GBM/XGB/LGBM ingest NaN natively; logistic/MLP get median
# imputation + standardisation (SFLLD has NaN, notably mi_pct).               #
# --------------------------------------------------------------------------- #
def make_model(kind):
    if kind == "logistic":
        return Pipeline([("imp", SimpleImputer(strategy="median")),
                         ("scale", StandardScaler()),
                         ("clf", LogisticRegression(max_iter=2000, C=1.0))])
    if kind == "mlp":
        return Pipeline([("imp", SimpleImputer(strategy="median")),
                         ("scale", StandardScaler()),
                         ("clf", MLPClassifier(hidden_layer_sizes=(32, 16), alpha=1e-3,
                                               max_iter=300, early_stopping=True,
                                               n_iter_no_change=12, random_state=SEED))])
    if kind == "gbm":
        return HistGradientBoostingClassifier(max_depth=3, learning_rate=0.1,
                                              max_iter=300, l2_regularization=1.0,
                                              random_state=SEED)
    if kind == "xgboost":
        import xgboost as xgb
        return xgb.XGBClassifier(n_estimators=300, max_depth=3, learning_rate=0.1,
                                 subsample=0.9, colsample_bytree=0.9, reg_lambda=1.0,
                                 eval_metric="logloss", random_state=SEED, verbosity=0)
    if kind == "lightgbm":
        import lightgbm as lgb
        return lgb.LGBMClassifier(n_estimators=300, max_depth=3, learning_rate=0.1,
                                  subsample=0.9, colsample_bytree=0.9, reg_lambda=1.0,
                                  random_state=SEED, verbose=-1)
    raise ValueError(kind)


def zoo_kinds():
    kinds = ["logistic", "gbm", "mlp"]
    for extra, mod in (("xgboost", "xgboost"), ("lightgbm", "lightgbm")):
        try:
            __import__(mod); kinds.append(extra)
        except Exception:
            pass
    return kinds


# --------------------------------------------------------------------------- #
# Load, label, and cut vintages fully observed for H.                          #
# --------------------------------------------------------------------------- #
COLS = FEATURES + ["default", "default_period", "date", "regime"]
df0 = pd.concat([pd.read_parquet(p, columns=COLS) for p in sorted(LOCAL.glob("*.parquet"))],
                ignore_index=True)
df0["mtd"] = yyyymm_diff(df0["default_period"], df0["date"])
df0["reg"] = df0["regime"].astype(str)
cutoff = add_months(LATEST, -H)          # vintages fully observed for H months
df = df0[df0["date"] <= cutoff].copy()
df["y"] = ((df["default"] == 1) & (df["mtd"] >= 0) & (df["mtd"] <= H)).astype(int)
print(f"loaded {len(df0):,} loans; {len(df):,} with vintage<= {cutoff} "
      f"(H={H}m); overall {H}m default rate {df['y'].mean():.4f}", flush=True)

# Fixed benchmark splits: pre-GFC shuffled once at SEED=0, sliced train/calib/control.
pre = df[df["reg"] == TRAIN_REGIME].sample(frac=1.0, random_state=SEED)
train = pre.iloc[:N_TRAIN]
calib = pre.iloc[N_TRAIN:N_TRAIN + N_CALIB]
control = pre.iloc[N_TRAIN + N_CALIB:N_TRAIN + N_CALIB + N_CONTROL]
# The observable out-of-time regimes (present before the horizon cutoff).
obs_regimes = [r for r in TEST_REGIMES
               if (df["reg"] == r).sum() > 2000 and df.loc[df["reg"] == r, "date"].min() <= cutoff]
# Per-regime draw seed is keyed to the regime's CANONICAL position in TEST_REGIMES
# (not to its position among the observable regimes), so a future data release that
# changes observability cannot silently shift any regime's draw. For the release
# reported here all four regimes are observable in canonical order, so this is
# byte-identical to the previous SEED + i + 1 with i the observable-list index.
test_sets = {r: df[df["reg"] == r].sample(min(N_TEST_MAX, int((df["reg"] == r).sum())),
                                          random_state=SEED + TEST_REGIMES.index(r) + 1)
             for r in obs_regimes}
print(f"train={len(train):,} calib={len(calib):,} control={len(control):,}; "
      f"OOT regimes={obs_regimes}", flush=True)
Xtr, ytr = train[FEATURES], train["y"].values


# --------------------------------------------------------------------------- #
# Per-model fit + standardized decay suite.                                    #
# --------------------------------------------------------------------------- #
def class_cond_thresholds(Pc, yc, alpha):
    """Per-true-class LAC thresholds (label-conditional conformal), M1 pattern."""
    return {k: cp.conformal_quantile(1.0 - Pc[yc == k, k], alpha) for k in (0, 1)}


def cc_sets(Pt, qk):
    S = np.zeros_like(Pt, bool)
    for k in (0, 1):
        S[:, k] = (1.0 - Pt[:, k]) <= qk[k]
    return S


def eval_panel(model, d, qk_by_alpha, splitcp_by_alpha):
    Pt = proba_matrix(model, d[FEATURES]); p1 = Pt[:, 1]; y = d["y"].values
    row = {"n": int(len(d)), "default_rate": float(y.mean()),
           "auc": mx.auc(p1, y), "brier": brier(p1, y), "ece": mx.ece(p1, y),
           "by_alpha": {}}
    for a in ALPHAS:
        S_cc = cc_sets(Pt, qk_by_alpha[a])
        cc = mx.group_coverage(S_cc, y, y)
        S_marg = splitcp_by_alpha[a].predict_set(Pt)
        row["by_alpha"][str(a)] = {
            "cov_default": cc.get(1, {}).get("coverage"),
            "cov_nondefault": cc.get(0, {}).get("coverage"),
            "cc_marginal": mx.marginal_coverage(S_cc, y),
            "cc_avg_set_size": mx.average_set_size(S_cc),
            "split_marginal": mx.marginal_coverage(S_marg, y),
            "split_avg_set_size": mx.average_set_size(S_marg),
        }
    return row


zoo = zoo_kinds()
print(f"zoo: {zoo}", flush=True)
models_fitted = {}
suite = {}
for kind in zoo:
    tk = time.time()
    model = make_model(kind); model.fit(Xtr, ytr)
    models_fitted[kind] = model
    Pc = proba_matrix(model, calib[FEATURES]); yc = calib["y"].values
    qk_by_alpha = {a: class_cond_thresholds(Pc, yc, a) for a in ALPHAS}
    splitcp_by_alpha = {a: cp.SplitConformal(score="lac", alpha=a, seed=SEED).calibrate(Pc, yc)
                        for a in ALPHAS}
    panels = {"pre_gfc_control": control}
    panels.update(test_sets)
    suite[kind] = {name: eval_panel(model, d, qk_by_alpha, splitcp_by_alpha)
                   for name, d in panels.items()}
    cd = "  ".join(f"{n}={suite[kind][n]['by_alpha']['0.1']['cov_default']:.3f}"
                   for n in panels)
    print(f"[{kind} {time.time()-tk:.0f}s] AUC ctrl={suite[kind]['pre_gfc_control']['auc']:.3f}"
          f" gfc={suite[kind]['gfc']['auc']:.3f} | def-cov@0.1 {cd}", flush=True)


# --------------------------------------------------------------------------- #
# DECAY = control - crisis (positive = degradation) per metric per regime.      #
# --------------------------------------------------------------------------- #
def decays(kind):
    ctrl = suite[kind]["pre_gfc_control"]
    out = {}
    for r in obs_regimes:
        c = suite[kind][r]
        d = {"d_auc": ctrl["auc"] - c["auc"],            # >0 discrimination lost
             "d_ece": c["ece"] - ctrl["ece"],            # >0 calibration lost
             "d_brier": c["brier"] - ctrl["brier"], "by_alpha": {}}
        for a in ALPHAS:
            ca, cta = ctrl["by_alpha"][str(a)], c["by_alpha"][str(a)]
            d["by_alpha"][str(a)] = {
                "d_cov_default": ca["cov_default"] - cta["cov_default"],
                "d_split_marginal": ca["split_marginal"] - cta["split_marginal"]}
        out[r] = d
    return out


decay_suite = {k: decays(k) for k in zoo}


# --------------------------------------------------------------------------- #
# RQ2 adaptation comparison at the GFC boundary (fixed model = gbm).            #
# no-adapt | Platt | isotonic | conformal-wrapper | isotonic+conformal.         #
# In-regime GFC slice (labels arrive with a lag) vs a held-out GFC eval set.    #
# --------------------------------------------------------------------------- #
def adaptation_gfc(kind="gbm", n_slice=10_000, alpha=0.1):
    model = models_fitted[kind]
    gfc = df[df["reg"] == "gfc"].sample(frac=1.0, random_state=SEED + 100)
    slice_ = gfc.iloc[:n_slice]; ev = gfc.iloc[n_slice:n_slice + 50_000]
    Ps, ys = proba_matrix(model, slice_[FEATURES]), slice_["y"].values
    Pe, ye = proba_matrix(model, ev[FEATURES]), ev["y"].values

    # calm-calibrated per-class thresholds (the "no adaptation" reference)
    Pc = proba_matrix(models_fitted[kind], calib[FEATURES]); yc = calib["y"].values
    qk_calm = class_cond_thresholds(Pc, yc, alpha)

    def measure(P1e, qk):
        Pe2 = np.column_stack([1 - P1e, P1e])
        S = cc_sets(Pe2, qk); cc = mx.group_coverage(S, ye, ye)
        return {"ece": mx.ece(P1e, ye), "brier": brier(P1e, ye),
                "cov_default": cc.get(1, {}).get("coverage"),
                "cov_nondefault": cc.get(0, {}).get("coverage"),
                "cc_marginal": mx.marginal_coverage(S, ye)}

    # Recalibrators fit on the GFC slice.
    platt = LogisticRegression(max_iter=2000).fit(Ps[:, [1]], ys)
    p1_platt = platt.predict_proba(Pe[:, [1]])[:, 1]
    iso = IsotonicRegression(out_of_bounds="clip").fit(Ps[:, 1], ys)
    p1_iso = iso.predict(Pe[:, 1])
    # Per-class conformal threshold re-estimated on the GFC slice (original probs).
    qk_gfc = class_cond_thresholds(Ps, ys, alpha)
    # Per-class threshold re-estimated on isotonic-recalibrated GFC slice probs.
    p1s_iso = iso.predict(Ps[:, 1])
    qk_iso_gfc = class_cond_thresholds(np.column_stack([1 - p1s_iso, p1s_iso]), ys, alpha)

    return {"n_slice": int(n_slice), "n_eval": int(len(ev)), "alpha": alpha, "model": kind,
            "no_adaptation": measure(Pe[:, 1], qk_calm),
            "platt_recal": measure(p1_platt, qk_calm),
            "isotonic_recal": measure(p1_iso, qk_calm),
            "conformal_wrapper": measure(Pe[:, 1], qk_gfc),
            "isotonic_plus_conformal": measure(p1_iso, qk_iso_gfc)}


adaptation = adaptation_gfc("gbm")
print("[adaptation @GFC gbm] def-cov: "
      + "  ".join(f"{k}={adaptation[k]['cov_default']:.3f}"
                  for k in ("no_adaptation", "platt_recal", "isotonic_recal",
                            "conformal_wrapper", "isotonic_plus_conformal")), flush=True)


# --------------------------------------------------------------------------- #
# Leaderboard: rank by discrimination (mean OOT AUC) and robustness            #
# (mean default-class coverage decay + mean ECE decay across crisis regimes).  #
# --------------------------------------------------------------------------- #
def leaderboard():
    rows = []
    for k in zoo:
        oot_auc = float(np.mean([suite[k][r]["auc"] for r in obs_regimes]))
        cov_decay = float(np.mean([decay_suite[k][r]["by_alpha"]["0.1"]["d_cov_default"]
                                   for r in obs_regimes]))
        ece_decay = float(np.mean([decay_suite[k][r]["d_ece"] for r in obs_regimes]))
        marg_decay = float(np.mean([decay_suite[k][r]["by_alpha"]["0.1"]["d_split_marginal"]
                                    for r in obs_regimes]))
        rows.append({"model": k, "mean_oot_auc": oot_auc,
                     "mean_cov_default_decay": cov_decay, "mean_ece_decay": ece_decay,
                     "mean_split_marginal_decay": marg_decay})
    disc = sorted(rows, key=lambda x: -x["mean_oot_auc"])
    robust = sorted(rows, key=lambda x: (x["mean_cov_default_decay"], x["mean_ece_decay"]))
    for i, r in enumerate(disc):
        r["rank_discrimination"] = i + 1
    for i, r in enumerate(robust):
        r["rank_robustness"] = i + 1
    return sorted(rows, key=lambda x: x["rank_discrimination"] + x["rank_robustness"])


board = leaderboard()

_rule = rulemod.canonical_rule()
results = {"benchmark": "CreditShift (UK-M2)", "data": "Freddie SFLLD (real)",
           "rule_version": _rule["version"], "rule_hash": rulemod.rule_hash(_rule),
           "data_release_latest_reporting_month": LATEST,
           "latest": LATEST, "horizon_months": H, "cutoff_vintage": int(cutoff),
           "seed": SEED, "train_regime": TRAIN_REGIME, "oot_regimes": obs_regimes,
           "split_sizes": {"train": len(train), "calib": len(calib),
                           "control": len(control),
                           "test": {r: int(len(d)) for r, d in test_sets.items()}},
           "train_default_rate": float(ytr.mean()), "alphas": list(ALPHAS),
           "zoo": zoo, "suite": suite, "decay": decay_suite,
           "adaptation_gfc": adaptation, "leaderboard": board}

(OUT / "results").mkdir(exist_ok=True)
with open(OUT / "results/creditshift_gse.json", "w") as f:
    json.dump(results, f, indent=2, default=float)
print(f"DONE in {round(time.time()-t0,1)}s -> results/creditshift_gse.json", flush=True)
