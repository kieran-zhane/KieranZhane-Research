"""UK-42 shared estimation helpers (SEED=0, deterministic).

Common machinery for the three-jurisdiction attrition atlas:
  - wilson(): Wilson score interval for a proportion (rare-event honest).
  - aj_cif(): Aalen-Johansen competing-risks cumulative incidence for the
    two competing causes (withdrawal/exit vs connection), valid under
    right-censoring; read off at an arbitrary horizon h.
  - naive_share(): simple cumulative-incidence-by-h count (exact when there is
    no censoring before h, e.g. the deep US 2000-2020 cohort at h<=5y).

No randomness is used anywhere in this module; SEED is fixed by the callers.
"""
from __future__ import annotations

import math

import numpy as np

Z95 = 1.959963984540054  # two-sided 95 percent normal quantile


def wilson(k: int, n: int, z: float = Z95):
    """Wilson score 95 percent interval for a binomial proportion k/n."""
    if n == 0:
        return (float("nan"), float("nan"), float("nan"))
    p = k / n
    denom = 1.0 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = (z / denom) * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round(p, 4), round(max(0.0, centre - half), 4),
            round(min(1.0, centre + half), 4))


def aj_cif(t: np.ndarray, event: np.ndarray, h: float):
    """Aalen-Johansen cumulative incidence at horizon h.

    t     : observed time (event or censoring), years, float array.
    event : 0 censored, 1 cause-1 (withdrawal/exit), 2 cause-2 (connection).
    Returns (cif1_h, cif2_h, n) with cif read off at the last event time <= h.
    Handles right-censoring correctly; reduces to the naive count/N when there
    is no censoring before h.
    """
    t = np.asarray(t, float)
    event = np.asarray(event, int)
    ok = np.isfinite(t) & (t >= 0)
    t, event = t[ok], event[ok]
    n = len(t)
    if n == 0:
        return (float("nan"), float("nan"), 0)
    order = np.argsort(t, kind="mergesort")
    t, event = t[order], event[order]
    times = np.unique(t[event > 0])
    S_prev = 1.0            # overall event-free survival just before t_i
    cif1 = 0.0
    cif2 = 0.0
    for ti in times:
        if ti > h:
            break
        at_risk = np.sum(t >= ti - 1e-12)
        if at_risk == 0:
            continue
        d1 = np.sum((np.abs(t - ti) < 1e-9) & (event == 1))
        d2 = np.sum((np.abs(t - ti) < 1e-9) & (event == 2))
        cif1 += S_prev * d1 / at_risk
        cif2 += S_prev * d2 / at_risk
        S_prev *= (1.0 - (d1 + d2) / at_risk)
    return (round(float(cif1), 4), round(float(cif2), 4), int(n))


def naive_share(times: np.ndarray, events: np.ndarray, n_cohort: int, h: float,
                cause: int = 1):
    """Fraction of the cohort with an observed cause-`cause` event by age h.

    Exact cumulative incidence only when nobody is censored before h; used for
    the deep cohorts where every member is observed for at least h years.
    """
    times = np.asarray(times, float)
    events = np.asarray(events, int)
    k = int(np.sum((events == cause) & (times <= h) & (times >= 0)))
    return round(k / n_cohort, 4), k


def ratio_ci(k1, n1, k2, n2):
    """Point ratio p1/p2 and a crude 95 percent interval via the log-ratio
    delta method (rare-event guard). Returns (ratio, lo, hi)."""
    if k1 == 0 or k2 == 0 or n1 == 0 or n2 == 0:
        p1 = k1 / n1 if n1 else float("nan")
        p2 = k2 / n2 if n2 else float("nan")
        return (round(p1 / p2, 3) if p2 else float("nan"), None, None)
    p1, p2 = k1 / n1, k2 / n2
    r = p1 / p2
    se = math.sqrt((1 - p1) / k1 + (1 - p2) / k2)
    return (round(r, 3), round(r * math.exp(-Z95 * se), 3),
            round(r * math.exp(Z95 * se), 3))
