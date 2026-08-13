"""
models.py — the UK-M3 model zoo on UCI Taiwan (Default of Credit Card Clients).

Role in the paper
-----------------
UK-M3's contribution is the *regulator-aligned evaluation battery*, NOT another
classifier (SPEC.md guardrail: "resist drifting into a model bake-off"). The zoo
exists only to give the battery something to explain across model classes:

  - "scorecard"     : logistic regression  (the interpretable IRB baseline)
  - "gbm"           : gradient boosting     (xgboost; the ML challenger)
  - "mlp"           : small neural net       (the least-interpretable class)
  - "gbm_monotone"  : gbm with monotone constraints on the priored features
                      (shows the accuracy cost of enforcing the monotonicity the
                       battery tests for — RQ2's "at what accuracy cost").

HONEST STATUS
-------------
Taiwan is a SINGLE Apr–Sep 2005 cross-section (30k rows). It is the MACHINERY
DEMO, not the Q1 empirical headline. The regime-shift / temporal-retraining arm
is GSE-gated (Freddie Clarity / Fannie Data Dynamics, registration-walled — see
_shared-credit-data/docs/DATA-ACCESS.md). Everything printed from a within-Taiwan
resample is a labelled STUB for that arm, never the headline result.

Design choices that make the battery meaningful
----------------------------------------------
* ECOA/Reg-B protected bases (SEX, MARRIAGE, AGE) are DROPPED from the model
  feature set, so an adverse-action reason can never be a protected characteristic
  by construction. They are retained in ``meta`` for a group-conditional slice.
* All models are fit on ONE shared standardised feature space (a single
  StandardScaler fit on the proper-training rows). Standardisation is a positive
  per-feature affine map, so it preserves the SIGN of every attribution — the
  monotonicity priors below stay valid in scaled space, and rankings are
  comparable across models and methods.
* Economic monotonicity priors (the supervisor's "consistency with expert
  judgement" expectation) are declared HERE, in code, before any result is seen:
    PAY_1..PAY_6      -> +1  (more months delinquent  => higher PD)
    PAY_AMT1..PAY_AMT6-> -1  (larger repayment        => lower  PD)
    LIMIT_BAL         -> -1  (larger granted limit     => lower  PD)
  BILL_AMT* and EDUCATION carry no strong sign prior and are excluded from the
  monotonicity score (declared as 0 = "no prior").

Reproducibility: every estimator is seeded through an explicit ``seed`` argument;
no global/unseeded RNG is used.
"""
from __future__ import annotations

import os
import sys
import warnings
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

import numpy as np

# --- wire in the shared credit-data library (import via sys.path, per MEMORY) ---
_SHARED_CODE = (
    Path(__file__).resolve().parents[2] / "_shared-credit-data" / "code"
)
if str(_SHARED_CODE) not in sys.path:
    sys.path.insert(0, str(_SHARED_CODE))

import data as shared_data          # noqa: E402  (shared loaders)
from sklearn.linear_model import LogisticRegression   # noqa: E402
from sklearn.neural_network import MLPClassifier       # noqa: E402
from sklearn.preprocessing import StandardScaler       # noqa: E402


# --------------------------------------------------------------------------- #
# Feature metadata — declared before any modelling                            #
# --------------------------------------------------------------------------- #
# ECOA/Reg-B protected bases in the Taiwan schema (dropped from the model).
PROTECTED_COLS = ("SEX", "MARRIAGE", "AGE")

# Repayment-status columns (PAY_1 is the most recent month). Actionable for
# recourse: a borrower can "become current".
PAY_STATUS_COLS = tuple(f"PAY_{i}" for i in range(1, 7))
# Repayment-amount columns. Actionable for recourse: a borrower can pay more.
PAY_AMT_COLS = tuple(f"PAY_AMT{i}" for i in range(1, 7))

# Monotone economic priors: sign of the expected contribution to PD.
# +1 => feature increase should raise PD; -1 => feature increase should lower PD.
PRIOR_SIGN: dict[str, int] = {c: +1 for c in PAY_STATUS_COLS}
PRIOR_SIGN.update({c: -1 for c in PAY_AMT_COLS})
PRIOR_SIGN["LIMIT_BAL"] = -1
# (BILL_AMT* and EDUCATION intentionally absent => treated as 0 = no prior.)

# "Pay-duly" code in the Taiwan PAY_* encoding: -1 = paid in full, 0 = revolving
# credit / paid minimum. We treat <= 0 as "current" for the recourse action.
PAY_CURRENT_VALUE = -1


@dataclass
class Zoo:
    """A fitted model zoo plus everything the battery needs, all in one object."""
    feature_names: list[str]                      # 20 model features (protected dropped)
    scaler: StandardScaler                        # fit on proper-training rows
    models: dict                                  # name -> fitted estimator (scaled space)
    X_train_orig: np.ndarray                      # original-unit train features
    X_test_orig: np.ndarray                       # original-unit test features
    y_train: np.ndarray
    y_test: np.ndarray
    meta_test: dict                               # protected cols on the test rows
    meta_train: dict = field(default_factory=dict)  # protected cols on the train rows
    thresholds: dict = field(default_factory=dict)  # name -> decision threshold tau
    seed: int = 0

    # -- feature-role helpers ------------------------------------------------- #
    def idx(self, name: str) -> int:
        return self.feature_names.index(name)

    def prior_sign_vector(self) -> np.ndarray:
        """Per-feature prior sign in {-1,0,+1}, aligned to ``feature_names``."""
        return np.array([PRIOR_SIGN.get(f, 0) for f in self.feature_names], dtype=int)

    def priored_features(self) -> list[str]:
        return [f for f in self.feature_names if PRIOR_SIGN.get(f, 0) != 0]

    def actionable_features(self) -> list[str]:
        """Features a borrower can plausibly act on for recourse."""
        return [f for f in self.feature_names
                if f in PAY_STATUS_COLS or f in PAY_AMT_COLS]

    # -- scaling / prediction ------------------------------------------------- #
    def scale(self, X_orig: np.ndarray) -> np.ndarray:
        return self.scaler.transform(np.asarray(X_orig, float))

    def pd_scaled(self, name: str, X_scaled: np.ndarray) -> np.ndarray:
        """P(default) for already-scaled features."""
        p = self.models[name].predict_proba(np.asarray(X_scaled, float))
        return _positive_class_proba(self.models[name], p)

    def pd_orig(self, name: str, X_orig: np.ndarray) -> np.ndarray:
        """P(default) for original-unit features (scales internally)."""
        return self.pd_scaled(name, self.scale(X_orig))

    def decision(self, name: str, X_orig: np.ndarray) -> np.ndarray:
        """Reject (1) / approve (0) at the stored threshold tau."""
        return (self.pd_orig(name, X_orig) >= self.thresholds[name]).astype(int)


def _positive_class_proba(model, proba: np.ndarray) -> np.ndarray:
    """Return P(y==1) regardless of class ordering."""
    classes = list(getattr(model, "classes_", [0, 1]))
    j = classes.index(1) if 1 in classes else (proba.shape[1] - 1)
    return np.asarray(proba, float)[:, j]


# --------------------------------------------------------------------------- #
# Model constructors                                                          #
# --------------------------------------------------------------------------- #
def _make_estimator(kind: str, seed: int, monotone_cst: Optional[np.ndarray] = None):
    """Return an *unfitted* estimator operating on the shared scaled space."""
    kind = kind.lower()
    if kind == "scorecard":
        # Interpretable logistic "scorecard"; already-scaled inputs.
        return LogisticRegression(max_iter=5000, C=1.0)
    if kind == "mlp":
        return MLPClassifier(hidden_layer_sizes=(32, 16), alpha=1e-3,
                             max_iter=800, random_state=seed)
    if kind in ("gbm", "gbm_monotone"):
        # xgboost, required. Every published gbm number in this paper is an
        # xgboost fit, and sklearn's HistGradientBoostingClassifier is a
        # different algorithm that produces different ones.
        #
        # This used to fall back to sklearn inside a bare `except Exception`,
        # silently. On 13 August 2026 that cost a full investigation: with
        # xgboost absent, all seven gbm reproduction checks failed while the
        # scorecard and neural network reproduced exactly, and the envelope
        # check reported the paper's own published figures as unreproducible.
        # They were reproducible; the model had been swapped underneath them.
        # A silent substitution that changes results is worse than a crash,
        # and worst of all in a paper that promises a code release: a reader
        # without xgboost would have got different numbers and no warning.
        if os.environ.get("UKM3_ALLOW_SKLEARN_GBM") == "1":
            # Explicit, opt-in, and noisy. The published numbers will not
            # reproduce under this path and the caller has said so.
            warnings.warn(
                "UKM3_ALLOW_SKLEARN_GBM=1: fitting the gradient-boosted model "
                "with sklearn HistGradientBoostingClassifier instead of "
                "xgboost. This is NOT the published specification and no "
                "published gbm figure will reproduce.",
                RuntimeWarning, stacklevel=2)
            from sklearn.ensemble import HistGradientBoostingClassifier
            kwargs = dict(max_depth=3, learning_rate=0.1, max_iter=300,
                          l2_regularization=1.0, random_state=seed)
            if kind == "gbm_monotone" and monotone_cst is not None:
                kwargs["monotonic_cst"] = np.asarray(monotone_cst, int)
            return HistGradientBoostingClassifier(**kwargs)

        try:
            import xgboost as xgb
        except ImportError as exc:
            raise ImportError(
                "UK-M3's gradient-boosted model requires xgboost, and every "
                "published gbm figure is an xgboost fit. sklearn's "
                "HistGradientBoostingClassifier is a different algorithm and "
                "silently substituting it reproduces none of them. Install "
                "xgboost (pip install xgboost), or set "
                "UKM3_ALLOW_SKLEARN_GBM=1 if you knowingly want the sklearn "
                "fallback and accept that the published numbers will not "
                "reproduce.") from exc

        kwargs = dict(n_estimators=300, max_depth=3, learning_rate=0.1,
                      subsample=0.9, colsample_bytree=0.9, reg_lambda=1.0,
                      eval_metric="logloss", random_state=seed, verbosity=0)
        if kind == "gbm_monotone" and monotone_cst is not None:
            # xgboost wants a tuple of {-1,0,1} aligned to feature order.
            kwargs["monotone_constraints"] = tuple(int(v) for v in monotone_cst)
        return xgb.XGBClassifier(**kwargs)
    raise ValueError(f"unknown model kind: {kind!r}")


def fit_one(kind: str, X_train_orig, y_train, scaler=None, seed: int = 0,
            feature_names: Optional[list[str]] = None):
    """Fit a single model on the shared scaled space.

    If ``scaler`` is None a fresh StandardScaler is fit on ``X_train_orig`` — this
    is what makes a bootstrap/temporal RETRAIN honest: the scaler is re-estimated
    on the resample too, not frozen from the base fit.

    Returns ``(fitted_scaler, fitted_estimator)``.
    """
    X_train_orig = np.asarray(X_train_orig, float)
    if scaler is None:
        scaler = StandardScaler().fit(X_train_orig)
    Xtr = scaler.transform(X_train_orig)

    monotone_cst = None
    if kind == "gbm_monotone" and feature_names is not None:
        monotone_cst = np.array([PRIOR_SIGN.get(f, 0) for f in feature_names], int)
    est = _make_estimator(kind, seed=seed, monotone_cst=monotone_cst)
    est.fit(Xtr, np.asarray(y_train, int).ravel())
    return scaler, est


# --------------------------------------------------------------------------- #
# Data prep                                                                   #
# --------------------------------------------------------------------------- #
def load_taiwan_model_frame():
    """Load Taiwan, drop ECOA-protected columns from the model feature set.

    Returns ``(X_model, y, feature_names, X_protected, protected_names)`` where
    ``X_model`` excludes SEX/MARRIAGE/AGE and ``X_protected`` retains them for the
    group-conditional slice.
    """
    X, y, feats = shared_data.load_taiwan()
    feats = list(feats)
    keep_idx = [i for i, f in enumerate(feats) if f not in PROTECTED_COLS]
    prot_idx = [i for i, f in enumerate(feats) if f in PROTECTED_COLS]
    X_model = X[:, keep_idx]
    X_prot = X[:, prot_idx]
    return (X_model, y,
            [feats[i] for i in keep_idx],
            X_prot,
            [feats[i] for i in prot_idx])


def build_zoo(seed: int = 0, test_frac: float = 0.30,
              target_reject_rate: float = 0.25,
              kinds=("scorecard", "gbm", "mlp", "gbm_monotone")) -> Zoo:
    """Build and fit the full zoo on a single exchangeable train/test split.

    A uniform random split is legitimate here: Taiwan is one cross-section with
    no temporal/regime structure to respect (splits.py contract). The temporal
    claim is made ONLY through the labelled retraining stub, never this split.

    ``target_reject_rate`` sets each model's decision threshold tau to the
    (1 - rate) quantile of its TRAIN scores, i.e. an approve/reject policy that
    declines the worst ~``rate`` fraction — the population that legally receives
    adverse-action notices.
    """
    X_model, y, feats, X_prot, prot_names = load_taiwan_model_frame()
    rng = np.random.default_rng(seed)
    n = len(y)
    perm = rng.permutation(n)
    n_test = int(round(test_frac * n))
    test_idx = np.sort(perm[:n_test])
    train_idx = np.sort(perm[n_test:])

    Xtr_o, Xte_o = X_model[train_idx], X_model[test_idx]
    ytr, yte = y[train_idx], y[test_idx]

    scaler = StandardScaler().fit(Xtr_o)
    models = {}
    thresholds = {}
    for k in kinds:
        _, est = fit_one(k, Xtr_o, ytr, scaler=scaler, seed=seed, feature_names=feats)
        models[k] = est
        # threshold from TRAIN scores (no test leakage into the policy)
        p_tr = _positive_class_proba(est, est.predict_proba(scaler.transform(Xtr_o)))
        thresholds[k] = float(np.quantile(p_tr, 1.0 - target_reject_rate))

    meta_test = {name: X_prot[test_idx, j] for j, name in enumerate(prot_names)}
    meta_train = {name: X_prot[train_idx, j] for j, name in enumerate(prot_names)}
    return Zoo(feature_names=feats, scaler=scaler, models=models,
               X_train_orig=Xtr_o, X_test_orig=Xte_o,
               y_train=ytr, y_test=yte, meta_test=meta_test,
               meta_train=meta_train, thresholds=thresholds, seed=seed)


if __name__ == "__main__":
    from sklearn.metrics import roc_auc_score
    zoo = build_zoo(seed=0)
    print(f"features ({len(zoo.feature_names)}):", zoo.feature_names)
    print("protected (dropped, kept in meta):", list(zoo.meta_test.keys()))
    print(f"train n={len(zoo.y_train)}  test n={len(zoo.y_test)}  "
          f"test default rate={zoo.y_test.mean():.4f}")
    for name in zoo.models:
        p = zoo.pd_orig(name, zoo.X_test_orig)
        auc = roc_auc_score(zoo.y_test, p)
        rej = zoo.decision(name, zoo.X_test_orig).mean()
        print(f"  {name:13s} test AUC={auc:.4f}  tau={zoo.thresholds[name]:.3f}  "
              f"reject_rate={rej:.3f}")
