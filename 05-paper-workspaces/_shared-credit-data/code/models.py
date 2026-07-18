"""
models.py — base probabilistic-default (PD) learners and the domain classifier
used by weighted conformal prediction.

Conformal prediction (see ``conformal.py``) is *model-agnostic*: it wraps ANY
classifier that emits ``predict_proba`` and repairs its coverage. Nothing here is
load-bearing for the coverage guarantee — these are just convenient, reproducible
base learners so the rest of the library and the validation harness have a scorer
to wrap.

Everything is seeded through an explicit ``seed`` argument (no global/unseeded
RNG), so results are reproducible across the UK-M1/M2/M3 trio.

Available base learners (``kind=``):
  - "gbm"       : sklearn HistGradientBoostingClassifier (always available)
  - "logistic"  : StandardScaler + LogisticRegression
  - "xgboost"   : xgboost.XGBClassifier            (if installed; else raises)
  - "lightgbm"  : lightgbm.LGBMClassifier          (if installed; else raises)

On this build (macOS/arm64, Python 3.13) xgboost 3.3.0 and lightgbm 4.6.0 both
import and fit; if a future environment cannot build them, use "gbm" — it is a
drop-in that needs no compiled OpenMP runtime.
"""
from __future__ import annotations

from typing import Optional

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def available_learners() -> dict[str, bool]:
    """Report which base learners can actually be imported in this environment."""
    out = {"gbm": True, "logistic": True, "xgboost": False, "lightgbm": False}
    try:
        import xgboost  # noqa: F401
        out["xgboost"] = True
    except Exception:
        pass
    try:
        import lightgbm  # noqa: F401
        out["lightgbm"] = True
    except Exception:
        pass
    return out


def make_pd_model(kind: str = "gbm", seed: int = 0):
    """Return an *unfitted* sklearn-compatible classifier with ``predict_proba``.

    Parameters
    ----------
    kind : one of {"gbm", "logistic", "xgboost", "lightgbm"}.
    seed : reproducibility seed forwarded to the estimator's random_state.
    """
    kind = kind.lower()
    if kind == "gbm":
        return HistGradientBoostingClassifier(
            max_depth=3, learning_rate=0.1, max_iter=200,
            l2_regularization=1.0, random_state=seed,
        )
    if kind == "logistic":
        return Pipeline([
            ("scale", StandardScaler()),
            ("clf", LogisticRegression(max_iter=2000, C=1.0)),
        ])
    if kind == "xgboost":
        import xgboost as xgb
        return xgb.XGBClassifier(
            n_estimators=300, max_depth=3, learning_rate=0.1,
            subsample=0.9, colsample_bytree=0.9, reg_lambda=1.0,
            eval_metric="logloss", random_state=seed, verbosity=0,
        )
    if kind == "lightgbm":
        import lightgbm as lgb
        return lgb.LGBMClassifier(
            n_estimators=300, max_depth=3, learning_rate=0.1,
            subsample=0.9, colsample_bytree=0.9, reg_lambda=1.0,
            random_state=seed, verbose=-1,
        )
    raise ValueError(f"unknown model kind: {kind!r}")


def fit_pd_model(X, y, kind: str = "gbm", seed: int = 0):
    """Fit and return a base PD classifier."""
    model = make_pd_model(kind=kind, seed=seed)
    model.fit(np.asarray(X), np.asarray(y).ravel())
    return model


def predict_proba_matrix(model, X) -> np.ndarray:
    """Return an ``(n, K)`` class-probability matrix with columns ordered by
    ``model.classes_`` (so column j is P(y == classes_[j] | x)).

    For binary PD, column 1 is P(default). Rows are clipped to a strictly
    positive simplex so downstream conformity scores are well defined.
    """
    P = np.asarray(model.predict_proba(np.asarray(X)), dtype=float)
    P = np.clip(P, 1e-12, 1.0)
    P = P / P.sum(axis=1, keepdims=True)
    return P


class DomainClassifier:
    """Probabilistic classifier separating *source* (calibration) from *target*
    (test) covariates, used to estimate covariate-shift likelihood-ratio weights
    w(x) = dP_target/dP_source for weighted conformal prediction
    (Tibshirani, Foygel Barber, Candès & Ramdas, NeurIPS 2019).

    We fit g(x) = P(target | x) on the pooled covariates and return
    w(x) ∝ g(x) / (1 - g(x)). The proportionality constant cancels in the
    weighted-quantile normalisation, so absolute scale does not matter.
    """

    def __init__(self, seed: int = 0, clip: float = 1e-4):
        self.seed = seed
        self.clip = clip
        self._clf: Optional[Pipeline] = None

    def fit(self, X_source, X_target) -> "DomainClassifier":
        X_source = np.asarray(X_source, float)
        X_target = np.asarray(X_target, float)
        X = np.vstack([X_source, X_target])
        d = np.concatenate([
            np.zeros(len(X_source), dtype=int),   # 0 = source
            np.ones(len(X_target), dtype=int),    # 1 = target
        ])
        self._clf = Pipeline([
            ("scale", StandardScaler()),
            ("clf", LogisticRegression(max_iter=2000, C=1.0)),
        ])
        self._clf.fit(X, d)
        return self

    def weights(self, X) -> np.ndarray:
        """Likelihood-ratio weights w(x) ∝ g(x)/(1-g(x)) (non-negative)."""
        if self._clf is None:
            raise RuntimeError("DomainClassifier.fit must be called first")
        g = self._clf.predict_proba(np.asarray(X, float))[:, 1]
        g = np.clip(g, self.clip, 1.0 - self.clip)
        return g / (1.0 - g)
