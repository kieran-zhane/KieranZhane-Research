"""
metrics.py — evaluation metrics for conformal PD sets.

Coverage is the HEADLINE metric for UK-M1, not AUC (see SPEC.md). A prediction
set is represented as a boolean membership matrix ``S`` of shape ``(n, K)`` where
``S[i, k]`` is True iff class ``k`` is in the set for point ``i``. Labels ``y``
are integer class indices in ``0..K-1`` (for binary PD: 0 = non-default,
1 = default).

Provided:
  marginal_coverage   — P(true label in set)
  group_coverage      — coverage within each group / regime (conditional)
  average_set_size    — mean |set| (efficiency; lower is better at equal coverage)
  ece                 — expected calibration error of the base scores (binary)
  auc                 — ROC AUC of the base scores (discrimination, secondary)
  coverage_report     — convenience bundle used by the validation harness
"""
from __future__ import annotations

from typing import Optional

import numpy as np
from sklearn.metrics import roc_auc_score


def _check(S: np.ndarray, y: np.ndarray):
    S = np.asarray(S, dtype=bool)
    y = np.asarray(y).astype(int).ravel()
    if S.ndim != 2:
        raise ValueError("membership matrix S must be 2-D (n, K)")
    if len(S) != len(y):
        raise ValueError("S and y length mismatch")
    return S, y


def marginal_coverage(S: np.ndarray, y: np.ndarray) -> float:
    """Fraction of points whose true label is contained in the prediction set."""
    S, y = _check(S, y)
    covered = S[np.arange(len(y)), y]
    return float(np.mean(covered))


def average_set_size(S: np.ndarray) -> float:
    """Mean cardinality of the prediction sets."""
    S = np.asarray(S, dtype=bool)
    return float(np.mean(S.sum(axis=1)))


def set_size_distribution(S: np.ndarray) -> dict:
    """Count of points by set cardinality (0..K)."""
    S = np.asarray(S, dtype=bool)
    sizes = S.sum(axis=1)
    K = S.shape[1]
    return {int(k): int(np.sum(sizes == k)) for k in range(K + 1)}


def group_coverage(S: np.ndarray, y: np.ndarray, groups) -> dict:
    """Regime/group-conditional coverage: coverage computed within each group.

    Returns ``{group: {"coverage": float, "n": int, "avg_set_size": float}}``.
    This is the quantity RQ3 (equal-reliability fairness) and the regime-
    conditional coverage gap (RQ1) are read off.
    """
    S, y = _check(S, y)
    groups = np.asarray(groups).ravel()
    out = {}
    for g in _unique(groups):
        m = groups == g
        out[_key(g)] = {
            "coverage": marginal_coverage(S[m], y[m]),
            "n": int(np.sum(m)),
            "avg_set_size": average_set_size(S[m]),
        }
    return out


def _unique(a):
    # order-preserving unique
    seen = []
    for v in a:
        if v not in seen:
            seen.append(v)
    return seen


def _key(g):
    try:
        return g.item()
    except Exception:
        return g


def ece(p_default: np.ndarray, y: np.ndarray, n_bins: int = 10) -> float:
    """Expected Calibration Error for the binary default score.

    ``p_default`` is P(y=1|x) from the base model. Equal-width binning on [0,1];
    per-bin |accuracy - confidence| weighted by bin population.
    """
    p = np.asarray(p_default, float).ravel()
    y = np.asarray(y).astype(int).ravel()
    bins = np.linspace(0.0, 1.0, n_bins + 1)
    idx = np.clip(np.digitize(p, bins) - 1, 0, n_bins - 1)
    total = len(p)
    err = 0.0
    for b in range(n_bins):
        m = idx == b
        nb = int(np.sum(m))
        if nb == 0:
            continue
        conf = float(np.mean(p[m]))
        acc = float(np.mean(y[m]))
        err += (nb / total) * abs(acc - conf)
    return float(err)


def auc(p_default: np.ndarray, y: np.ndarray) -> float:
    """ROC AUC of the base default score (secondary discrimination metric)."""
    y = np.asarray(y).astype(int).ravel()
    if len(np.unique(y)) < 2:
        return float("nan")
    return float(roc_auc_score(y, np.asarray(p_default, float).ravel()))


def coverage_report(S: np.ndarray, y: np.ndarray, alpha: float,
                    groups: Optional[np.ndarray] = None) -> dict:
    """Bundle of the coverage numbers used throughout the validation harness."""
    rep = {
        "nominal_coverage": 1.0 - alpha,
        "marginal_coverage": marginal_coverage(S, y),
        "avg_set_size": average_set_size(S),
        "set_size_dist": set_size_distribution(S),
        "n": int(len(y)),
    }
    if groups is not None:
        rep["group_coverage"] = group_coverage(S, y, groups)
    return rep
