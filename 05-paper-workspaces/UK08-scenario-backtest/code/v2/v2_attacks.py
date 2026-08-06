"""UK-8 adversarial protocol v2: the seven registered attacks and their
positive controls.

Order of execution is the registered one (Part 6): A2, A1, A4, A5, A3, A7, A6.
For every attack BOTH controls are built and run first; an attack whose
claim-false control does not return OVERTURNED, or whose claim-true control
does not return SURVIVES, is INADMISSIBLE and its result is not reported.

No falsification condition is altered here.
"""
import glob
import itertools
import json
import os
import re

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

import v2_common as C

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PROC = os.path.join(ROOT, "data", "processed")

RNG = np.random.default_rng(C.SEED)


# ============================================================= A2 machinery
def a2_stats(pred, pct, classes):
    """Class-level and union-level rho plus the block-stratified permutation p.

    pred, pct: length-7 arrays in C.SECTORS order.
    classes: dict name -> list of sector names (the printed partition).
    """
    idx = {k: np.array([C.SECTORS.index(s) for s in v]) for k, v in classes.items()}
    out = {}
    for k, ix in idx.items():
        out[f"rho_{k}"] = (C.fast_spearman(stats.rankdata(pred[ix]), pct[ix])
                           if len(ix) >= 3 else
                           float(np.sign((pred[ix[1]] - pred[ix[0]])
                                         * (pct[ix[1]] - pct[ix[0]]))))
    # the 2^3 - 1 unions of the printed classes, enumerated programmatically
    names = sorted(idx)
    unions = {}
    for r in range(1, len(names) + 1):
        for combo in itertools.combinations(names, r):
            ix = np.concatenate([idx[c] for c in combo])
            if len(ix) >= 3:
                unions["+".join(combo)] = C.fast_spearman(
                    stats.rankdata(pred[ix]), pct[ix])
            else:
                unions["+".join(combo)] = float(np.sign(
                    (pred[ix[1]] - pred[ix[0]]) * (pct[ix[1]] - pct[ix[0]])))
    out["unions"] = unions
    out["rho_pooled"] = C.fast_spearman(stats.rankdata(pred), pct)

    # block-stratified exact permutation: labels permuted WITHIN printed classes
    blocks = [idx[k] for k in names]
    perms = []
    for combo in itertools.product(*[list(itertools.permutations(range(len(b))))
                                     for b in blocks]):
        order = np.arange(len(C.SECTORS))
        for b, p in zip(blocks, combo):
            order[b] = b[list(p)]
        perms.append(order)
    null = np.array([C.fast_spearman(stats.rankdata(pred), pct[o]) for o in perms])
    out["block_perm_n"] = len(perms)
    out["block_perm_p_le_observed"] = float((null <= out["rho_pooled"] + 1e-12).mean())
    return out


def a2_verdict(st, transition_union_key, physical_key):
    """Registered condition, applied mechanically.

    OVERTURNED if the transition-exposed union returns rho >= +0.500 under the
    headline specification, OR the block-stratified permutation p exceeds 0.500
    while both individually defined class-level rho values exceed 0.
    WEAKENED if exactly one fires. SURVIVES if neither.
    """
    c1 = st["unions"][transition_union_key] >= 0.500
    c2 = (st["block_perm_p_le_observed"] > 0.500
          and st["unions"][transition_union_key] > 0.0
          and st[f"rho_{physical_key}"] > 0.0)
    n = int(c1) + int(c2)
    v = "OVERTURNED" if n == 2 else ("WEAKENED" if n == 1 else "SURVIVES")
    return v, c1, c2


# ================================================================ A1 helpers
def a1_verdict(headline_rho, median_rho):
    if headline_rho > 0.0 and median_rho > 0.0:
        return "OVERTURNED"
    if headline_rho > 0.0:
        return "WEAKENED"
    return "SURVIVES"


# =============================================== placebo-window machinery (A4/A7)
def placebo_cells():
    """Derived from the panel's own quarter index, not written out."""
    cells = []
    years = sorted({int(q[:4]) for q in C.ALL_Q})
    for b in years:
        if b < 2016:
            continue
        s = f"{b + 1}Q1"
        if s not in C.QPOS:
            continue
        for e in [q for q in C.ALL_Q if q.endswith("Q4") and q <= "2019Q4"]:
            win = C.qrange(s, e)
            if len(win) >= 4 and e <= "2019Q4" and s <= e:
                cells.append((b, s, e))
    return cells


def flat_pct_excess(A, base_year, window):
    """% excess with a flat baseline at `base_year`, equation (1) form."""
    bq = [f"{base_year}Q{i}" for i in range(1, 5)]
    b = A[[C.QPOS[q] for q in bq]].mean(axis=0)
    e = b * len(window)
    a = A[[C.QPOS[q] for q in window]].sum(axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        pct = 100.0 * (a - e) / e
    keep = np.isfinite(e) & (e > 0) & np.isfinite(pct)
    return pct, keep


def a4_run(panels, pred_by_arm):
    """panels: {count_def: quarters x 7 array}. Returns a tidy list of rows."""
    rows = []
    for (b, s, e) in placebo_cells():
        win = C.qrange(s, e)
        for cdef, A in panels.items():
            pct, keep = flat_pct_excess(A, b, win)
            if keep.sum() < 3:
                continue
            for arm, pred in pred_by_arm.items():
                r = C.fast_spearman(stats.rankdata(pred[keep]), pct[keep])
                if np.isfinite(r):
                    rows.append(dict(base_year=b, win_start=s, win_end=e,
                                     count_def=cdef, arm=arm,
                                     n=int(keep.sum()), rho=r))
    return rows


def a4_verdict(median_rho):
    if median_rho <= -0.321:
        return "OVERTURNED"
    if median_rho <= -0.150:
        return "WEAKENED"
    return "SURVIVES"


def a7_run(panels, intensity):
    rows = []
    for (b, s, e) in placebo_cells():
        win = C.qrange(s, e)
        for cdef, A in panels.items():
            pct, keep = flat_pct_excess(A, b, win)
            if keep.sum() < 3:
                continue
            x = intensity[keep]
            y = pct[keep]
            r = C.fast_spearman(stats.rankdata(x), y)
            X = sm.add_constant(np.log10(x))
            slope = float(sm.OLS(y, X).fit().params[1])
            rows.append(dict(base_year=b, win_start=s, win_end=e, count_def=cdef,
                             n=int(keep.sum()), rho=r, ols_slope_log10=slope))
    return rows


def a7_verdict(median_rho):
    if median_rho <= -0.189:
        return "OVERTURNED"
    if median_rho <= -0.100:
        return "WEAKENED"
    return "SURVIVES"


# ================================================================ A5 machinery
def a5_subwindows():
    """Intersect the two policy date ranges with the panel's quarter index."""
    bounds = [("pre_support", "2021-07-01", "2022-09-30"),
              ("EBRS", "2022-10-01", "2023-03-31"),
              ("EBDS", "2023-04-01", "2024-03-31"),
              ("post_support", "2024-04-01", "2024-12-31")]
    out = {}
    for name, lo, hi in bounds:
        # end_time carries a nanosecond tail, so compare against the day after
        # `hi`; without this every sub-window loses its last quarter and the
        # derivation stops matching the register's stated quarter lists.
        qs = [q for q in C.ALL_Q
              if pd.Period(q, freq="Q").start_time >= pd.Timestamp(lo)
              and pd.Period(q, freq="Q").end_time
              <= pd.Timestamp(hi) + pd.Timedelta(days=1)]
        out[name] = qs
    return out


def a5_ratio(flag_series, rest_series, window):
    """Flagged-versus-rest ratio of proportional rises, flat 2019 baseline."""
    bidx = [C.QPOS[q] for q in C.BASE_Q]
    widx = [C.QPOS[q] for q in window]
    ef = flag_series[bidx].mean() * len(window)
    er = rest_series[bidx].mean() * len(window)
    af = flag_series[widx].sum()
    ar = rest_series[widx].sum()
    return float((af / ef) / (ar / er)), float(af), float(ef), float(ar), float(er)


def a5_verdict(ratios):
    pre = ratios["pre_support"]
    drop = pre - ratios["EBDS"]
    c1 = pre <= 1.000
    c2 = not (drop >= 0.050)
    if c1 and c2:
        return "OVERTURNED", c1, c2
    if c1:
        return "WEAKENED", c1, c2
    if pre > 1.000 and ratios["EBRS"] < 1.000:
        return "SURVIVES", c1, c2
    return "WEAKENED", c1, c2


# ================================================================ A6 machinery
def a6_delta(grid_headline_rho, pct, keep, increment):
    xr = stats.rankdata(increment[keep])
    r = C.fast_spearman(xr, pct[keep])
    return r, r - grid_headline_rho


def a6_verdict(delta):
    if abs(delta) > 0.200:
        return "OVERTURNED"
    if abs(delta) > 0.100:
        return "WEAKENED"
    return "SURVIVES"
