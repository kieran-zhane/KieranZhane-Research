#!/usr/bin/env python3
"""UK-10 BritCredit: baseline zoo with imbalance-appropriate evaluation.

Models x feature sets:
  logit_full, lgbm_full        — accounts + missingness + age + SIC section +
                                 postcode area + register_matched
  logit_accounts, lgbm_accounts — accounts fields + missingness + bs_month +
                                 number-interpolated age ONLY (no 2026
                                 register snapshot dependence; the ablation
                                 that bounds register-attrition leakage)

Temporal design (fixed, no tuning on test):
  fit  : t in 2022, 70% of companies      (company-disjoint random split)
  val  : t in 2022, 15% of companies      (LightGBM early stopping only)
  cal  : t in 2022, 15% of companies      (conformal calibration; untouched
                                           by any model/selection choice)
  test : t in 2023  (never touched until final evaluation)

Metrics (test): AUC-ROC, AUC-PR (average precision), Brier score, log loss,
ECE with 10 equal-width bins and 10 equal-frequency (quantile) bins,
reliability-curve points; split-conformal prediction sets at alpha=0.10
(marginal + class-conditional coverage, standard and Mondrian).

No leakage: every feature describes the position at balance-sheet date t
(accounts facts, age at t, near-time-invariant register attributes); labels
are events strictly after t. Preprocessing (medians, scaler, one-hot
vocabularies, quantiles) is fit on the fit split only.

Run: .venv/bin/python code/05_baselines.py
Outputs: data/processed/eval/metrics.json, curves_<model>.parquet,
         reliability_<model>.parquet, importances_lgbm_full.csv
"""
from __future__ import annotations

import json
from pathlib import Path

import lightgbm as lgb
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (average_precision_score, brier_score_loss,
                             log_loss, precision_recall_curve, roc_auc_score,
                             roc_curve)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "processed" / "eval"
SEED = 42
ALPHA = 0.10

MONEY = ["net_assets_equity", "current_assets", "creditors_within_1y", "cash",
         "net_current_assets", "total_assets_less_cl", "fixed_assets"]
COUNTS = ["employees"]
MISS = [f"miss_{f}" for f in MONEY + COUNTS]

FEATURE_SETS = {
    "full": {
        "numeric": MONEY + COUNTS + ["age_years", "n_missing_fields"],
        "binary": MISS + ["employees_scale_fixed", "register_matched"],
        "categorical": ["sic_section", "postcode_area", "bs_month"],
    },
    "accounts": {
        "numeric": MONEY + COUNTS + ["age_years_interp", "n_missing_fields"],
        "binary": MISS + ["employees_scale_fixed"],
        "categorical": ["bs_month"],
    },
}


def signed_log1p(X):
    return np.sign(X) * np.log1p(np.abs(X))


def ece(y, p, n_bins=10, strategy="uniform"):
    if strategy == "uniform":
        edges = np.linspace(0, 1, n_bins + 1)
    else:
        edges = np.unique(np.quantile(p, np.linspace(0, 1, n_bins + 1)))
    idx = np.clip(np.digitize(p, edges[1:-1]), 0, len(edges) - 2)
    tot = len(y)
    e = 0.0
    for b in range(len(edges) - 1):
        m = idx == b
        if m.sum() == 0:
            continue
        e += (m.sum() / tot) * abs(y[m].mean() - p[m].mean())
    return float(e)


def reliability_points(y, p, n_bins=10, strategy="quantile"):
    if strategy == "uniform":
        edges = np.linspace(0, 1, n_bins + 1)
    else:
        edges = np.unique(np.quantile(p, np.linspace(0, 1, n_bins + 1)))
    idx = np.clip(np.digitize(p, edges[1:-1]), 0, len(edges) - 2)
    rows = []
    for b in range(len(edges) - 1):
        m = idx == b
        if m.sum() == 0:
            continue
        rows.append({"bin": b, "n": int(m.sum()),
                     "mean_pred": float(p[m].mean()),
                     "frac_pos": float(y[m].mean()),
                     "strategy": strategy})
    return rows


def conformal(y_cal, p_cal, y_test, p_test, alpha=ALPHA):
    """Split-conformal prediction sets over {0,1}; standard and Mondrian."""
    def sets_from_q(p, q0, q1):
        in0 = p <= q0          # score for class0 = p(default) <= q0
        in1 = (1 - p) <= q1    # score for class1 = 1-p <= q1
        return in0, in1

    def report(in0, in1, y):
        size = in0.astype(int) + in1.astype(int)
        cover = np.where(y == 1, in1, in0)
        return {
            "marginal_coverage": float(cover.mean()),
            "coverage_label0": float(cover[y == 0].mean()),
            "coverage_label1": float(cover[y == 1].mean()),
            "avg_set_size": float(size.mean()),
            "frac_empty": float((size == 0).mean()),
            "frac_both": float((size == 2).mean()),
        }

    n = len(y_cal)
    k = int(np.ceil((n + 1) * (1 - alpha)))
    scores = np.where(y_cal == 1, 1 - p_cal, p_cal)  # 1 - p_hat(true class)
    q = np.sort(scores)[min(k, n) - 1]
    std = report(*sets_from_q(p_test, q, q), y_test)
    std["q"] = float(q)

    res = {"alpha": alpha, "n_cal": n, "standard": std}
    mq = {}
    for c in (0, 1):
        sc = scores[y_cal == c]
        nc = len(sc)
        kc = int(np.ceil((nc + 1) * (1 - alpha)))
        mq[c] = float(np.sort(sc)[min(kc, nc) - 1])
    mon = report(*sets_from_q(p_test, mq[0], mq[1]), y_test)
    mon["q0"], mon["q1"] = mq[0], mq[1]
    res["mondrian"] = mon
    res["n_cal_label1"] = int((y_cal == 1).sum())
    return res


def make_logit(fs):
    num = Pipeline([
        ("log", FunctionTransformer(signed_log1p, feature_names_out="one-to-one")),
        ("imp", SimpleImputer(strategy="median")),
        ("sc", StandardScaler()),
    ])
    ct = ColumnTransformer([
        ("num", num, fs["numeric"]),
        ("bin", "passthrough", fs["binary"]),
        ("cat", OneHotEncoder(handle_unknown="infrequent_if_exist",
                              min_frequency=1000, sparse_output=True),
         fs["categorical"]),
    ])
    return Pipeline([("prep", ct),
                     ("lr", LogisticRegression(max_iter=3000, C=1.0,
                                               solver="lbfgs", random_state=SEED))])


def eval_model(name, y_test, p_test, y_cal, p_cal):
    m = {
        "n_test": int(len(y_test)),
        "test_base_rate": float(y_test.mean()),
        "auc_roc": float(roc_auc_score(y_test, p_test)),
        "auc_pr": float(average_precision_score(y_test, p_test)),
        "brier": float(brier_score_loss(y_test, p_test)),
        "log_loss": float(log_loss(y_test, p_test)),
        "ece_uniform10": ece(y_test, p_test, strategy="uniform"),
        "ece_quantile10": ece(y_test, p_test, strategy="quantile"),
        "conformal": conformal(y_cal, p_cal, y_test, p_test),
    }
    fpr, tpr, _ = roc_curve(y_test, p_test)
    prec, rec, _ = precision_recall_curve(y_test, p_test)
    step = max(1, len(fpr) // 2000)
    roc_df = pd.DataFrame({"fpr": fpr[::step], "tpr": tpr[::step]})
    step2 = max(1, len(prec) // 2000)
    pr_df = pd.DataFrame({"recall": rec[::step2], "precision": prec[::step2]})
    roc_df["curve"], pr_df["curve"] = "roc", "pr"
    pd.concat([roc_df, pr_df]).to_parquet(OUT / f"curves_{name}.parquet", index=False)
    rel = (reliability_points(y_test, p_test, strategy="quantile")
           + reliability_points(y_test, p_test, strategy="uniform"))
    pd.DataFrame(rel).to_parquet(OUT / f"reliability_{name}.parquet", index=False)
    return m


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.read_parquet(ROOT / "data" / "processed" / "benchmark.parquet")
    df["sic_section"] = df["sic_section"].astype("object").fillna("MISSING")
    df["postcode_area"] = df["postcode_area"].astype("object").fillna("MISSING")

    train = df[df["split"] == "train"]
    test = df[df["split"] == "test"]

    rng = np.random.default_rng(SEED)
    comps = train["company_number"].unique()
    rng.shuffle(comps)
    n = len(comps)
    fit_c = set(comps[: int(0.70 * n)])
    val_c = set(comps[int(0.70 * n): int(0.85 * n)])
    cal_c = set(comps[int(0.85 * n):])
    fit = train[train["company_number"].isin(fit_c)]
    val = train[train["company_number"].isin(val_c)]
    cal = train[train["company_number"].isin(cal_c)]

    meta = {
        "seed": SEED, "alpha": ALPHA,
        "fit_rows": len(fit), "val_rows": len(val), "cal_rows": len(cal),
        "test_rows": len(test),
        "fit_pos": int(fit["label"].sum()), "val_pos": int(val["label"].sum()),
        "cal_pos": int(cal["label"].sum()), "test_pos": int(test["label"].sum()),
        "train_base_rate": float(train["label"].mean()),
        "test_base_rate": float(test["label"].mean()),
    }
    print(json.dumps(meta, indent=2), flush=True)

    results = {"meta": meta, "models": {}}
    y_fit, y_val, y_cal, y_test = (s["label"].to_numpy()
                                   for s in (fit, val, cal, test))

    for fs_name, fs in FEATURE_SETS.items():
        cols = fs["numeric"] + fs["binary"] + fs["categorical"]

        # ---------- logistic regression ----------
        name = f"logit_{fs_name}"
        print(f"\n=== {name} ===", flush=True)
        pipe = make_logit(fs)
        pipe.fit(pd.concat([fit, val])[cols], np.concatenate([y_fit, y_val]))
        p_cal = pipe.predict_proba(cal[cols])[:, 1]
        p_test = pipe.predict_proba(test[cols])[:, 1]
        results["models"][name] = eval_model(name, y_test, p_test, y_cal, p_cal)
        print(json.dumps({k: v for k, v in results["models"][name].items()
                          if not isinstance(v, dict)}, indent=2), flush=True)

        # ---------- LightGBM ----------
        name = f"lgbm_{fs_name}"
        print(f"\n=== {name} ===", flush=True)
        def as_lgb(frame):
            X = frame[cols].copy()
            for c in fs["categorical"]:
                X[c] = X[c].astype("category")
            return X
        clf = lgb.LGBMClassifier(
            objective="binary", n_estimators=3000, learning_rate=0.05,
            num_leaves=63, min_child_samples=200, feature_fraction=0.9,
            bagging_fraction=0.8, bagging_freq=1, random_state=SEED,
            n_jobs=8, verbose=-1)
        clf.fit(as_lgb(fit), y_fit,
                eval_set=[(as_lgb(val), y_val)], eval_metric="average_precision",
                callbacks=[lgb.early_stopping(100, verbose=False)])
        results["models"][name] = eval_model(
            name, y_test, clf.predict_proba(as_lgb(test))[:, 1],
            y_cal, clf.predict_proba(as_lgb(cal))[:, 1])
        results["models"][name]["best_iteration"] = int(clf.best_iteration_)
        print(json.dumps({k: v for k, v in results["models"][name].items()
                          if not isinstance(v, dict)}, indent=2), flush=True)

        if fs_name == "full":
            imp = pd.DataFrame({
                "feature": clf.booster_.feature_name(),
                "gain": clf.booster_.feature_importance("gain"),
                "splits": clf.booster_.feature_importance("split"),
            }).sort_values("gain", ascending=False)
            imp.to_csv(OUT / "importances_lgbm_full.csv", index=False)

    # trivial baseline: constant base-rate predictor (for the table)
    p_const = np.full(len(y_test), float(np.concatenate([y_fit, y_val]).mean()))
    results["models"]["constant_base_rate"] = {
        "auc_roc": 0.5, "auc_pr": float(y_test.mean()),
        "brier": float(brier_score_loss(y_test, p_const)),
        "log_loss": float(log_loss(y_test, p_const)),
    }

    with open(OUT / "metrics.json", "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nWrote {OUT / 'metrics.json'}", flush=True)


if __name__ == "__main__":
    main()
