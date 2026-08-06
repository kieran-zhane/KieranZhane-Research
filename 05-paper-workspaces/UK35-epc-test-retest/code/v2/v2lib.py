#!/usr/bin/env python3
"""UK-35 protocol-v2 shared machinery.

Section 2.2 synthetic pair builder, Mantel-Haenszel pooling with the Robins,
Breslow and Greenland variance, Wilson intervals, Newey-West HAC OLS, Bowker
and Stuart-Maxwell, and the admissibility wrapper of register section 1.

SEED = 0 everywhere. Deterministic. No network.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

SEED = 0
WS = Path(__file__).resolve().parent.parent.parent
PROC = WS / "data" / "processed"
RES = WS / "results"
RESV2 = RES / "v2"
RESV2.mkdir(parents=True, exist_ok=True)
LETTERS = np.array(list("ABCDEFG"))
Z = 1.959963984540054


# ------------------------------------------------------------------ basics
def wilson(k, n, z=Z):
    if n == 0:
        return (None, None)
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5)
    return (round((c - h) / d, 6), round((c + h) / d, 6))


def cert_hash(*parts) -> np.ndarray:
    """Deterministic 64-bit hash of a certificate identifier (section 2.3)."""
    s = ["|".join(str(x) for x in row) for row in zip(*parts)]
    return np.array(
        [int.from_bytes(hashlib.blake2b(x.encode(), digest_size=8).digest(),
                        "big") for x in s], dtype=np.uint64)


# ------------------------------------------- Mantel-Haenszel risk ratio
def mh_rr(a, n1, b, n0):
    """Pooled MH risk ratio with the Robins, Breslow and Greenland variance.

    a: exposed events, n1: exposed n, b: unexposed events, n0: unexposed n.
    Strata with n1 == 0 or n0 == 0 are dropped by the caller.
    """
    a = np.asarray(a, float); n1 = np.asarray(n1, float)
    b = np.asarray(b, float); n0 = np.asarray(n0, float)
    t = n1 + n0
    keep = (n1 > 0) & (n0 > 0) & (t > 0)
    a, n1, b, n0, t = a[keep], n1[keep], b[keep], n0[keep], t[keep]
    if len(a) == 0:
        return {"rr": None, "lo": None, "hi": None, "strata": 0}
    R = a * n0 / t
    S = b * n1 / t
    sR, sS = R.sum(), S.sum()
    if sR <= 0 or sS <= 0:
        return {"rr": None, "lo": None, "hi": None, "strata": int(len(a))}
    rr = sR / sS
    num = (n1 * n0 * (a + b) - a * b * t) / (t * t)
    var = num.sum() / (sR * sS)
    se = var ** 0.5
    return {"rr": round(float(rr), 6),
            "lo": round(float(rr * np.exp(-Z * se)), 6),
            "hi": round(float(rr * np.exp(Z * se)), 6),
            "strata": int(len(a)), "se_log": round(float(se), 6)}


def strata_mh(exposed, outcome, strata_key):
    """Build MH inputs from flat arrays and pool."""
    exposed = np.asarray(exposed, bool)
    outcome = np.asarray(outcome, bool)
    keys, inv = np.unique(np.asarray(strata_key), return_inverse=True)
    k = len(keys)
    n1 = np.bincount(inv[exposed], minlength=k).astype(float)
    n0 = np.bincount(inv[~exposed], minlength=k).astype(float)
    a = np.bincount(inv[exposed & outcome], minlength=k).astype(float)
    b = np.bincount(inv[(~exposed) & outcome], minlength=k).astype(float)
    dropped = int(((n1 == 0) | (n0 == 0)).sum())
    r = mh_rr(a, n1, b, n0)
    r["strata_total"] = int(k)
    r["strata_dropped_single_arm"] = dropped
    r["n_exposed"] = int(exposed.sum())
    r["n_unexposed"] = int((~exposed).sum())
    return r


def crude_rr(exposed, outcome):
    exposed = np.asarray(exposed, bool); outcome = np.asarray(outcome, bool)
    if exposed.sum() == 0 or (~exposed).sum() == 0:
        return None
    p1 = outcome[exposed].mean(); p0 = outcome[~exposed].mean()
    return round(float(p1 / p0), 6) if p0 > 0 else None


def cluster_bootstrap_mh(exposed, outcome, strata_key, cluster, reps=4000,
                         seed=SEED):
    """Resample clusters with replacement, recompute the MH pooled RR."""
    rng = np.random.default_rng(seed)
    cl, cinv = np.unique(np.asarray(cluster), return_inverse=True)
    order = np.argsort(cinv, kind="mergesort")
    cinv_s = cinv[order]
    starts = np.searchsorted(cinv_s, np.arange(len(cl)), "left")
    ends = np.searchsorted(cinv_s, np.arange(len(cl)), "right")
    idx_by_cl = [order[starts[i]:ends[i]] for i in range(len(cl))]
    exposed = np.asarray(exposed, bool); outcome = np.asarray(outcome, bool)
    sk = np.asarray(strata_key)
    out = []
    for _ in range(reps):
        pick = rng.integers(0, len(cl), len(cl))
        idx = np.concatenate([idx_by_cl[j] for j in pick])
        r = strata_mh(exposed[idx], outcome[idx], sk[idx])
        if r["rr"] is not None and np.isfinite(r["rr"]):
            out.append(r["rr"])
    out = np.array(out, float)
    if len(out) == 0:
        return {"p2_5": None, "p97_5": None, "reps_valid": 0}
    return {"p2_5": round(float(np.percentile(out, 2.5)), 6),
            "p97_5": round(float(np.percentile(out, 97.5)), 6),
            "median": round(float(np.median(out)), 6),
            "reps_valid": int(len(out))}


# ------------------------------------------------------- Newey-West OLS
def nw_ols(y, x, lag=12):
    """OLS of y on [1, x] with Newey and West HAC standard errors."""
    y = np.asarray(y, float); x = np.asarray(x, float)
    X = np.column_stack([np.ones(len(x)), x])
    XtXi = np.linalg.inv(X.T @ X)
    beta = XtXi @ (X.T @ y)
    u = y - X @ beta
    n = len(y)
    S = (X * u[:, None]).T @ (X * u[:, None])
    for L in range(1, min(lag, n - 1) + 1):
        w = 1.0 - L / (lag + 1.0)
        A = (X[L:] * u[L:, None]).T @ (X[:-L] * u[:-L, None])
        S = S + w * (A + A.T)
    V = XtXi @ S @ XtXi
    se = np.sqrt(np.diag(V))
    return {"slope": round(float(beta[1]), 6),
            "intercept": round(float(beta[0]), 6),
            "se_slope": round(float(se[1]), 6),
            "lo": round(float(beta[1] - Z * se[1]), 6),
            "hi": round(float(beta[1] + Z * se[1]), 6),
            "n_months": int(n), "hac_lag": int(lag)}


# --------------------------------------------- Bowker / Stuart-Maxwell
def bowker_stuart(b0, b1, k=7):
    """Bowker symmetry and Stuart-Maxwell marginal homogeneity on a k x k table."""
    from scipy import stats
    M = np.zeros((k, k), float)
    np.add.at(M, (np.asarray(b0, int), np.asarray(b1, int)), 1.0)
    stat = 0.0; df = 0
    for i in range(k):
        for j in range(i + 1, k):
            s = M[i, j] + M[j, i]
            if s > 0:
                stat += (M[i, j] - M[j, i]) ** 2 / s
                df += 1
    bow_p = float(stats.chi2.sf(stat, df)) if df > 0 else 1.0
    d = (M.sum(axis=1) - M.sum(axis=0))[:-1]
    S = np.zeros((k - 1, k - 1), float)
    for i in range(k - 1):
        S[i, i] = M[i, :].sum() + M[:, i].sum() - 2 * M[i, i]
        for j in range(k - 1):
            if i != j:
                S[i, j] = -(M[i, j] + M[j, i])
    try:
        sm = float(d @ np.linalg.pinv(S) @ d)
        sm_df = int(np.linalg.matrix_rank(S))
        sm_p = float(stats.chi2.sf(sm, sm_df)) if sm_df > 0 else 1.0
    except Exception:
        sm, sm_df, sm_p = float("nan"), 0, 1.0
    return {"matrix": M.astype(int).tolist(),
            "bowker_chi2": round(stat, 4), "bowker_df": df,
            "bowker_p": bow_p,
            "stuart_maxwell_chi2": round(sm, 4), "stuart_maxwell_df": sm_df,
            "stuart_maxwell_p": sm_p}


# ------------------------------------------- section 2.2 synthetic pairs
def synth_pairs(n, seed=SEED, band_marginal=None, p_disagree=0.30,
                p_two_plus=0.15, up_down_odds=6.0,
                gap_dist=(0.0, 0.40, 0.35, 0.25), cluster_sizes=None,
                trend_pp_per_month=0.0, n_months=144, cross_frac=0.0,
                p_disagree_cross=None, char_noise=False,
                renovation_only=False, n_types=5, n_release=2,
                arms_matched=True):
    """Emit a synthetic repeat-pair panel with the columns the real panels carry.

    gap_dist is a probability vector over {same day, 1 to 90, 91 to 365,
    366 to 730}.  cross_frac splits the panel into a cross-release arm with
    disagreement probability p_disagree_cross.  When arms_matched the gap,
    type and band distributions are drawn identically in both arms.
    """
    rng = np.random.default_rng(seed)
    if band_marginal is None:
        band_marginal = np.array([0.02, 0.10, 0.30, 0.35, 0.15, 0.06, 0.02])
    band_marginal = np.asarray(band_marginal, float)
    band_marginal = band_marginal / band_marginal.sum()
    b0 = rng.choice(7, size=n, p=band_marginal)
    gap_band = rng.choice(4, size=n, p=np.asarray(gap_dist, float)
                          / np.sum(gap_dist))
    lo = np.array([1, 1, 91, 366]); hi = np.array([1, 90, 365, 730])
    gap = rng.integers(lo[gap_band], hi[gap_band] + 1)
    gap = np.where(gap_band == 0, 0, gap)
    prop_type = rng.integers(0, n_types, n)
    cross = np.zeros(n, bool)
    if cross_frac > 0:
        cross[rng.permutation(n)[:int(round(cross_frac * n))] ] = True
    rel1 = np.zeros(n, int)
    rel2 = np.where(cross, rng.integers(1, max(2, n_release), n), 0)
    month_index = rng.integers(0, n_months, n)
    pd_base = np.full(n, float(p_disagree))
    if p_disagree_cross is not None:
        pd_base = np.where(cross, float(p_disagree_cross), float(p_disagree))
    if trend_pp_per_month:
        pd_base = np.clip(pd_base + trend_pp_per_month / 100.0
                          * (month_index - n_months / 2.0), 0.001, 0.999)
    reno = np.zeros(n, bool)
    if renovation_only:
        reno = (gap > 0) & (rng.random(n) < 0.5)
        pd_base = np.where(gap == 0, float(p_disagree),
                           np.where(reno, float(p_disagree) + 0.30,
                                    float(p_disagree)))
    dis = rng.random(n) < pd_base
    up = rng.random(n) < (up_down_odds / (1.0 + up_down_odds))
    step = np.where(rng.random(n) < p_two_plus, 2, 1)
    b1 = b0.copy()
    mv = np.where(up, -step, step)
    b1 = np.clip(np.where(dis, b0 + mv, b0), 0, 6)
    dis = b0 != b1
    if cluster_sizes is None:
        cluster_id = rng.integers(0, max(1, n // 3), n)
    else:
        cs = np.asarray(cluster_sizes, int)
        reps = int(np.ceil(n / cs.sum())) + 1
        lab = np.repeat(np.arange(len(cs) * reps),
                        np.tile(cs, reps))[:n]
        cluster_id = rng.permutation(lab)
    # characteristics hash: equal within pair unless perturbed
    same_char = np.ones(n, bool)
    if char_noise:
        same_char = rng.random(n) < 0.55        # noise, independent of gap
    elif renovation_only:
        same_char = ~reno | (rng.random(n) < 0.35)
    day1 = 15000 + month_index * 30
    day0 = day1 - gap
    sday1 = day1 - rng.integers(0, 20, n)
    sday0 = day0 - rng.integers(0, 20, n)
    if not arms_matched:
        gap = np.where(cross, np.minimum(gap + 200, 730), gap)
    return {
        "dwelling_key": np.arange(n),
        "cert_id_1": np.array([f"C1{i:09d}" for i in range(n)]),
        "cert_id_2": np.array([f"C2{i:09d}" for i in range(n)]),
        "band_1": b0, "band_2": b1, "disagree": dis,
        "lodge_day_1": day0, "lodge_day_2": day1,
        "survey_day_1": sday0, "survey_day_2": sday1,
        "gap": gap, "gap_band": gap_band,
        "month_index": month_index,
        "release_id_1": rel1, "release_id_2": rel2, "cross": cross,
        "cluster_id": cluster_id, "prop_type": prop_type,
        "floor_area": np.round(40 + 120 * rng.random(n), 2),
        "char_hash": same_char, "renovated": reno,
        "transaction_group": rng.integers(0, 3, n),
    }


# -------------------------------------------------------- admissibility
def admissible(cf_verdict, ct_verdict):
    return bool(cf_verdict == "OVERTURNED" and ct_verdict == "SURVIVES")


def modal(verdicts):
    from collections import Counter
    return Counter(verdicts).most_common(1)[0][0]


def dump(name, obj):
    p = RESV2 / f"{name}.json"
    p.write_text(json.dumps(obj, indent=1, default=str))
    return str(p)
