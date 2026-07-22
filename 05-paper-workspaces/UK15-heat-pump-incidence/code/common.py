#!/usr/bin/env python3
"""
common.py - UK-15 shared measurement functions.

Concentration index, its bootstrap distribution, Gini, and the Poisson
interval used for adoption-rate cells. Nothing here is stochastic except the
bootstrap, which takes an explicit seed (SEED=0 everywhere in the pipeline).
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats as sps

SEED = 0
BUS_START = "2022-05-23"
BUS_END = "2026-03-31"
RHI_START = "2014-04-09"      # domestic RHI opened
BUS_GRANT_HP = 7500.0         # BUS air-source / ground-source grant from Oct 2023


def concentration_index(n: np.ndarray, pop: np.ndarray,
                        rank_var: np.ndarray) -> float:
    """Population-weighted concentration index of the rate n/pop against
    rank_var, ascending. Positive means the outcome is concentrated at the
    HIGH end of rank_var.

    CI = 2 * cov_w(y, R) / mean_w(y), R the fractional population rank.
    """
    n = np.asarray(n, dtype=float)
    pop = np.asarray(pop, dtype=float)
    rank_var = np.asarray(rank_var, dtype=float)
    ok = np.isfinite(n) & np.isfinite(pop) & np.isfinite(rank_var) & (pop > 0)
    n, pop, rank_var = n[ok], pop[ok], rank_var[ok]
    if pop.sum() <= 0 or n.sum() <= 0:
        return float("nan")
    o = np.argsort(rank_var, kind="stable")
    n, pop = n[o], pop[o]
    w = pop / pop.sum()
    cum = np.cumsum(w)
    R = cum - w / 2.0
    y = n / pop
    mu = n.sum() / pop.sum()
    return float(2.0 * np.sum(w * y * (R - 0.5)) / mu)


def ci_bootstrap(n: np.ndarray, pop: np.ndarray, rank_var: np.ndarray,
                 reps: int = 1000, seed: int = SEED) -> dict:
    """Nonparametric bootstrap over areas (LSOAs resampled with replacement)."""
    n = np.asarray(n, dtype=float)
    pop = np.asarray(pop, dtype=float)
    rank_var = np.asarray(rank_var, dtype=float)
    ok = np.isfinite(n) & np.isfinite(pop) & np.isfinite(rank_var) & (pop > 0)
    n, pop, rank_var = n[ok], pop[ok], rank_var[ok]
    point = concentration_index(n, pop, rank_var)
    rng = np.random.default_rng(seed)
    m = len(n)
    draws = np.empty(reps)
    for b in range(reps):
        idx = rng.integers(0, m, m)
        draws[b] = concentration_index(n[idx], pop[idx], rank_var[idx])
    lo, hi = np.nanpercentile(draws, [2.5, 97.5])
    se = float(np.nanstd(draws, ddof=1))
    return {"ci": round(point, 4), "lo95": round(float(lo), 4),
            "hi95": round(float(hi), 4), "se": round(se, 4),
            "n_areas": int(m), "n_events": int(n.sum()),
            "mde_80pct": round(2.802 * se, 4)}


def gini(x: np.ndarray, pop: np.ndarray) -> float:
    """Population-weighted Gini of x."""
    x = np.asarray(x, dtype=float)
    pop = np.asarray(pop, dtype=float)
    ok = np.isfinite(x) & np.isfinite(pop) & (pop > 0)
    x, pop = x[ok], pop[ok]
    o = np.argsort(x, kind="stable")
    x, pop = x[o], pop[o]
    w = pop / pop.sum()
    cum = np.cumsum(w)
    R = cum - w / 2.0
    mu = np.sum(w * x)
    return float(2.0 * np.sum(w * x * (R - 0.5)) / mu)


def poisson_rate_ci(count: int, exposure: float, per: float = 1000.0,
                    alpha: float = 0.05) -> tuple[float, float, float]:
    """Exact Poisson interval for a rate per `per` units of exposure."""
    if exposure <= 0:
        return (float("nan"),) * 3
    if count == 0:
        lo = 0.0
    else:
        lo = sps.chi2.ppf(alpha / 2, 2 * count) / 2
    hi = sps.chi2.ppf(1 - alpha / 2, 2 * count + 2) / 2
    f = per / exposure
    return (count * f, lo * f, hi * f)


def rate_ratio_ci(c1: int, e1: float, c0: int, e0: float,
                  alpha: float = 0.05) -> tuple[float, float, float]:
    """Rate ratio (group 1 over group 0) with a log-normal Poisson interval."""
    if c1 == 0 or c0 == 0 or e1 <= 0 or e0 <= 0:
        return (float("nan"),) * 3
    rr = (c1 / e1) / (c0 / e0)
    se = np.sqrt(1.0 / c1 + 1.0 / c0)
    z = sps.norm.ppf(1 - alpha / 2)
    return (float(rr), float(rr * np.exp(-z * se)), float(rr * np.exp(z * se)))


def era(dates: pd.Series) -> pd.Series:
    """Subsidy-regime label from the lodgement date."""
    d = dates.fillna("")
    out = pd.Series("pre_rhi", index=d.index, dtype=object)
    out[d >= RHI_START] = "rhi"
    out[d >= BUS_START] = "bus"
    out[d > BUS_END] = "post_window"
    out[d == ""] = "unknown"
    return out
