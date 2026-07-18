"""
conformal.py — split-conformal prediction for binary (and multiclass) PD, plus
the distribution-shift variants UK-M1 benchmarks.

All predictors consume a class-probability matrix ``P`` of shape ``(n, K)`` from
any base model (columns ordered by ``model.classes_``; for binary PD column 1 is
P(default)) and produce boolean prediction-set membership matrices of the same
shape. They are model-agnostic: the coverage guarantee comes from conformal
calibration, not from the base model being correct or calibrated.

Nonconformity scores (``score=``):
  * "lac" — Least-Ambiguous set Classifier / softmax score (Sadinle, Lei &
            Wasserman 2019):   s(x, y) = 1 - p_hat(y | x).
            Efficient (small sets), exact marginal coverage; can under-cover
            conditionally on hard regions.
  * "aps" — Adaptive Prediction Sets (Romano, Sesia & Candès 2020): cumulative
            sorted-probability score with uniform randomisation. Larger but more
            adaptive sets; better conditional coverage.

Predictors:
  * SplitConformal          — baseline split CP (exchangeable guarantee).
  * MondrianConformal       — group-conditional CP: a separate quantile per
                              group (regime / borrower group). Gives per-group
                              coverage — the equal-reliability fairness object.
  * WeightedConformal       — covariate-shift weighted CP (Tibshirani, Foygel
                              Barber, Candès & Ramdas 2019): likelihood-ratio
                              weights from a domain classifier, per-test-point
                              weighted quantile.
  * AdaptiveConformalInference (ACI) — online alpha update (Gibbs & Candès
                              2021): recovers long-run coverage under arbitrary
                              distribution drift by adjusting the miscoverage
                              level after each observed outcome.

The finite-sample conformal quantile uses the standard
``ceil((n+1)(1-alpha)) / n`` order statistic (``conformal_quantile``).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

import numpy as np


# --------------------------------------------------------------------------- #
# Core quantile + score utilities                                             #
# --------------------------------------------------------------------------- #
def conformal_quantile(scores: np.ndarray, alpha: float) -> float:
    """Finite-sample conformal quantile: the ``k``-th smallest score with
    ``k = ceil((n+1)(1-alpha))``.

    Returns ``+inf`` when ``k > n`` (not enough calibration data for the
    requested level -> the set must contain every class to stay valid) and
    ``-inf`` when ``k < 1`` (alpha >= 1 -> empty set).
    """
    s = np.sort(np.asarray(scores, dtype=float))
    n = len(s)
    if n == 0:
        return np.inf
    k = int(np.ceil((n + 1) * (1.0 - alpha)))
    if k > n:
        return np.inf
    if k < 1:
        return -np.inf
    return float(s[k - 1])


def weighted_conformal_quantile(scores: np.ndarray, weights: np.ndarray,
                                alpha: float, w_test: float) -> float:
    """Weighted split-conformal quantile for a single test point.

    Given calibration ``scores`` with non-negative ``weights`` and the test
    point's own weight ``w_test``, return the smallest score ``s`` such that the
    normalised weight of calibration scores <= s, together with the test point's
    own normalised mass, reaches ``1 - alpha``. If even including all calibration
    points does not reach ``1 - alpha`` (the residual mass sits on the test
    point's +inf atom), returns ``+inf`` -> full set.

    This is the Tibshirani et al. (2019) construction where the test point
    contributes a point mass ``p_test = w_test / (sum w + w_test)`` at +inf.
    """
    scores = np.asarray(scores, float)
    weights = np.asarray(weights, float)
    order = np.argsort(scores)
    s_sorted = scores[order]
    w_sorted = weights[order]
    total = weights.sum() + w_test
    if total <= 0:
        return np.inf
    p = w_sorted / total
    cum = np.cumsum(p)
    target = 1.0 - alpha
    hit = np.searchsorted(cum, target, side="left")
    if hit >= len(s_sorted):
        return np.inf          # residual mass is on the test-point atom at +inf
    return float(s_sorted[hit])


def _lac_class_scores(P: np.ndarray) -> np.ndarray:
    """LAC nonconformity score for EVERY class: s_k(x) = 1 - P[:, k]."""
    return 1.0 - np.asarray(P, float)


def _lac_true_scores(P: np.ndarray, y: np.ndarray) -> np.ndarray:
    P = np.asarray(P, float)
    y = np.asarray(y).astype(int).ravel()
    return 1.0 - P[np.arange(len(y)), y]


def _aps_true_scores(P: np.ndarray, y: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Randomised APS calibration score for the true label of each row.

    score_i = (cumulative sorted prob up to & including the true class)
              - u_i * (prob of the true class),   u_i ~ Uniform[0,1].
    """
    P = np.asarray(P, float)
    y = np.asarray(y).astype(int).ravel()
    n, K = P.shape
    order = np.argsort(-P, axis=1)                 # classes by descending prob
    sorted_P = np.take_along_axis(P, order, axis=1)
    cum = np.cumsum(sorted_P, axis=1)
    ranks = np.argsort(order, axis=1)              # ranks[i, class] = position
    pos = ranks[np.arange(n), y]
    cum_true = cum[np.arange(n), pos]
    p_true = P[np.arange(n), y]
    u = rng.random(n)
    return cum_true - u * p_true


def _aps_membership(P: np.ndarray, qhat: float, rng: np.random.Generator) -> np.ndarray:
    """Randomised APS prediction-set membership at threshold ``qhat``.

    A class at descending-prob rank r is included iff
        cum[r] - u * sorted_P[r] <= qhat,     u ~ Uniform[0,1] (one draw / point).
    The per-rank score is provably non-decreasing in r, so the induced set is a
    nested prefix of the sorted classes (no post-hoc monotonisation needed) and
    the inclusion rule mirrors the calibration score exactly -> valid coverage.
    """
    P = np.asarray(P, float)
    n, K = P.shape
    if not np.isfinite(qhat):
        return np.ones((n, K), bool) if qhat > 0 else np.zeros((n, K), bool)
    order = np.argsort(-P, axis=1)
    sorted_P = np.take_along_axis(P, order, axis=1)
    cum = np.cumsum(sorted_P, axis=1)
    u = rng.random(n)[:, None]
    include_sorted = (cum - u * sorted_P) <= qhat
    # Map inclusion decisions from sorted positions back to class columns.
    S = np.zeros((n, K), bool)
    np.put_along_axis(S, order, include_sorted, axis=1)
    return S


def _lac_membership(P: np.ndarray, qhat: float) -> np.ndarray:
    """LAC membership: class k in set iff 1 - P[:,k] <= qhat  <=>  P[:,k] >= 1-qhat."""
    P = np.asarray(P, float)
    if qhat == np.inf:
        return np.ones_like(P, bool)
    if qhat == -np.inf:
        return np.zeros_like(P, bool)
    return _lac_class_scores(P) <= qhat


# --------------------------------------------------------------------------- #
# Baseline split conformal                                                     #
# --------------------------------------------------------------------------- #
@dataclass
class SplitConformal:
    """Split (inductive) conformal predictor with a marginal coverage guarantee
    of at least ``1 - alpha`` under exchangeability of calibration and test data.
    """
    score: str = "lac"
    alpha: float = 0.1
    seed: int = 0
    qhat_: float = field(default=np.nan, init=False)
    cal_scores_: Optional[np.ndarray] = field(default=None, init=False)

    def __post_init__(self):
        self.score = self.score.lower()
        self._rng = np.random.default_rng(self.seed)

    def fit(self, *args, **kwargs):
        """No-op: the base model is fit outside. Present so the API reads
        fit/calibrate/predict_set uniformly across predictors."""
        return self

    def calibrate(self, P_cal: np.ndarray, y_cal: np.ndarray) -> "SplitConformal":
        if self.score == "lac":
            self.cal_scores_ = _lac_true_scores(P_cal, y_cal)
        elif self.score == "aps":
            self.cal_scores_ = _aps_true_scores(P_cal, y_cal, self._rng)
        else:
            raise ValueError(f"unknown score {self.score!r}")
        self.qhat_ = conformal_quantile(self.cal_scores_, self.alpha)
        return self

    def predict_set(self, P_test: np.ndarray) -> np.ndarray:
        if self.cal_scores_ is None:
            raise RuntimeError("calibrate() must be called before predict_set()")
        if self.score == "lac":
            return _lac_membership(P_test, self.qhat_)
        return _aps_membership(P_test, self.qhat_, self._rng)

    def coverage_and_size(self, P_test, y_test):
        from metrics import marginal_coverage, average_set_size
        S = self.predict_set(P_test)
        return marginal_coverage(S, y_test), average_set_size(S)


# --------------------------------------------------------------------------- #
# Mondrian / group-conditional conformal                                       #
# --------------------------------------------------------------------------- #
@dataclass
class MondrianConformal:
    """Group-conditional (Mondrian) conformal: a separate calibration quantile
    per group. Guarantees ``1 - alpha`` coverage WITHIN each group (not just
    marginally) — the equal-reliability object for RQ3, and a partial repair for
    regime shift when the test regime is itself used as the group and has
    calibration data. Groups with no calibration data fall back to the pooled
    quantile.
    """
    score: str = "lac"
    alpha: float = 0.1
    seed: int = 0

    def __post_init__(self):
        self.score = self.score.lower()
        self._rng = np.random.default_rng(self.seed)
        self.qhat_by_group_: dict = {}
        self.qhat_pooled_: float = np.nan

    def fit(self, *args, **kwargs):
        return self

    def calibrate(self, P_cal, y_cal, groups_cal) -> "MondrianConformal":
        groups_cal = np.asarray(groups_cal).ravel()
        if self.score == "lac":
            s = _lac_true_scores(P_cal, y_cal)
        else:
            s = _aps_true_scores(P_cal, y_cal, self._rng)
        self.qhat_pooled_ = conformal_quantile(s, self.alpha)
        self.qhat_by_group_ = {}
        for g in np.unique(groups_cal):
            self.qhat_by_group_[g] = conformal_quantile(s[groups_cal == g], self.alpha)
        return self

    def predict_set(self, P_test, groups_test) -> np.ndarray:
        P_test = np.asarray(P_test, float)
        groups_test = np.asarray(groups_test).ravel()
        n, K = P_test.shape
        S = np.zeros((n, K), bool)
        for g in np.unique(groups_test):
            m = groups_test == g
            qh = self.qhat_by_group_.get(g, self.qhat_pooled_)
            if self.score == "lac":
                S[m] = _lac_membership(P_test[m], qh)
            else:
                S[m] = _aps_membership(P_test[m], qh, self._rng)
        return S


# --------------------------------------------------------------------------- #
# Weighted conformal under covariate shift                                     #
# --------------------------------------------------------------------------- #
@dataclass
class WeightedConformal:
    """Covariate-shift weighted split conformal (Tibshirani et al. 2019).

    Assumes the conditional law P(y|x) is stable but the covariate law P(x)
    shifts between calibration (source) and test (target). A domain classifier
    estimates likelihood-ratio weights w(x) = dP_target/dP_source; each test
    point gets its own weighted calibration quantile. Recovers coverage that
    plain split CP loses under pure covariate shift, at some set-size cost.
    """
    score: str = "lac"
    alpha: float = 0.1
    seed: int = 0

    def __post_init__(self):
        self.score = self.score.lower()
        self._rng = np.random.default_rng(self.seed)
        self.cal_scores_: Optional[np.ndarray] = None
        self.X_cal_: Optional[np.ndarray] = None
        self._domain = None

    def fit(self, *args, **kwargs):
        return self

    def calibrate(self, P_cal, y_cal, X_cal) -> "WeightedConformal":
        if self.score == "lac":
            self.cal_scores_ = _lac_true_scores(P_cal, y_cal)
        else:
            self.cal_scores_ = _aps_true_scores(P_cal, y_cal, self._rng)
        self.X_cal_ = np.asarray(X_cal, float)
        return self

    def predict_set(self, P_test, X_test) -> np.ndarray:
        if self.cal_scores_ is None:
            raise RuntimeError("calibrate() must be called before predict_set()")
        from models import DomainClassifier
        X_test = np.asarray(X_test, float)
        self._domain = DomainClassifier(seed=self.seed).fit(self.X_cal_, X_test)
        w_cal = self._domain.weights(self.X_cal_)
        w_test = self._domain.weights(X_test)

        P_test = np.asarray(P_test, float)
        n, K = P_test.shape
        S = np.zeros((n, K), bool)
        # Per-test-point weighted quantile (the qhat depends on w_test[i]).
        for i in range(n):
            qh = weighted_conformal_quantile(self.cal_scores_, w_cal, self.alpha, w_test[i])
            row = P_test[i:i + 1]
            if self.score == "lac":
                S[i] = _lac_membership(row, qh)[0]
            else:
                S[i] = _aps_membership(row, qh, self._rng)[0]
        return S


# --------------------------------------------------------------------------- #
# Adaptive Conformal Inference (online)                                        #
# --------------------------------------------------------------------------- #
@dataclass
class AdaptiveConformalInference:
    """Adaptive Conformal Inference — ACI (Gibbs & Candès 2021).

    Online repair for arbitrary distribution drift. The miscoverage level is
    updated after each observed outcome:

        alpha_{t+1} = alpha_t + gamma * (alpha - err_t),
        err_t = 1{ y_t not covered by the set built at level alpha_t }.

    The empirical set at step ``t`` is built from a FIXED calibration score pool
    at the (clipped) level ``alpha_t``. When the target era drifts, ``alpha_t``
    self-adjusts so the realised long-run coverage tracks ``1 - alpha`` — the
    guarantee split CP forfeits off-distribution. Set size is the efficiency
    cost. Requires the test stream to arrive in TIME ORDER (do not shuffle).
    """
    score: str = "lac"
    alpha: float = 0.1
    gamma: float = 0.05
    seed: int = 0

    def __post_init__(self):
        self.score = self.score.lower()
        self._rng = np.random.default_rng(self.seed)
        self.cal_scores_: Optional[np.ndarray] = None

    def fit(self, *args, **kwargs):
        return self

    def calibrate(self, P_cal, y_cal) -> "AdaptiveConformalInference":
        if self.score == "lac":
            self.cal_scores_ = _lac_true_scores(P_cal, y_cal)
        else:
            self.cal_scores_ = _aps_true_scores(P_cal, y_cal, self._rng)
        return self

    def run(self, P_test, y_test) -> dict:
        """Stream ``P_test`` / ``y_test`` in the given order; return realised
        coverage, avg set size, membership matrix, and the alpha_t trajectory."""
        if self.cal_scores_ is None:
            raise RuntimeError("calibrate() must be called before run()")
        P_test = np.asarray(P_test, float)
        y_test = np.asarray(y_test).astype(int).ravel()
        n, K = P_test.shape
        S = np.zeros((n, K), bool)
        alpha_t = float(self.alpha)
        traj = np.empty(n)
        covered = np.empty(n, bool)
        for t in range(n):
            traj[t] = alpha_t
            a = min(max(alpha_t, 0.0), 1.0)
            qh = conformal_quantile(self.cal_scores_, a)
            row = P_test[t:t + 1]
            if self.score == "lac":
                s_row = _lac_membership(row, qh)[0]
            else:
                s_row = _aps_membership(row, qh, self._rng)[0]
            S[t] = s_row
            cov = bool(s_row[y_test[t]])
            covered[t] = cov
            err = 0.0 if cov else 1.0
            alpha_t = alpha_t + self.gamma * (self.alpha - err)
        from metrics import average_set_size
        return {
            "membership": S,
            "coverage": float(np.mean(covered)),
            "avg_set_size": average_set_size(S),
            "alpha_traj": traj,
            "covered": covered,
        }

    def predict_set(self, P_test, y_test) -> np.ndarray:
        """ACI is intrinsically online (it needs the realised label to update).
        This convenience wrapper returns just the membership matrix from run()."""
        return self.run(P_test, y_test)["membership"]
