"""UK-38 protocol v2, ANALYST round 2 (post Amendment 1). Shared machinery.

Independent re-implementation. SEED = 0 everywhere. Every attack is a pure
function of a dataset, so the identical code path runs on the real data, on the
CONTROL-FALSE construction and on the CONTROL-TRUE construction.
"""

import itertools
import json
import os
import re

import numpy as np
import pandas as pd
from scipy import stats

SEED = 0
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(os.path.dirname(HERE))
RAW = os.path.join(BASE, "data", "raw")
PROC = os.path.join(BASE, "data", "processed")
RESULTS = os.path.join(BASE, "results")
PARTS = os.path.join(RESULTS, "v2_parts")
os.makedirs(PARTS, exist_ok=True)
EBA_RAW = os.path.join(os.path.dirname(BASE), "UK19-ifrs9-stage-discretion",
                       "data", "raw")

SURV, WEAK, OVER = "SURVIVES", "WEAKENED", "OVERTURNED"


# ------------------------------------------------------------- estimation
def ols(y, X):
    XtXi = np.linalg.pinv(X.T @ X)
    beta = XtXi @ X.T @ y
    fitted = X @ beta
    resid = y - fitted
    n, k = X.shape
    s2 = resid @ resid / (n - k)
    se = np.sqrt(np.abs(np.diag(XtXi)) * s2)
    with np.errstate(divide="ignore", invalid="ignore"):
        t = beta / se
    return beta, se, t, resid, fitted


def fl_permutation_p(y, w, Z, n_perm=100000, seed=SEED):
    """Freedman-Lane permutation p on the coefficient of w in y ~ 1 + w + Z.
    Two sided on |t|."""
    n = len(y)
    ones = np.ones((n, 1))
    Zfull = np.hstack([ones] + ([Z] if Z is not None and Z.shape[1] else []))
    X = np.hstack([np.asarray(w, float).reshape(-1, 1), Zfull])
    beta, se, t, _, _ = ols(y, X)
    t_obs = t[0]
    if not np.isfinite(t_obs):
        return float(beta[0]), float(se[0]), float("nan"), 1.0
    _, _, _, e_red, f_red = ols(y, Zfull)
    rng = np.random.default_rng(seed)
    XtXi = np.linalg.pinv(X.T @ X)
    H = XtXi @ X.T
    ww_var = XtXi[0, 0]
    k = X.shape[1]
    idx = np.argsort(rng.random((n_perm, n)), axis=1)
    Ystar = f_red[None, :] + e_red[idx]
    Beta = Ystar @ H.T
    Res = Ystar - Beta @ X.T
    s2 = np.einsum("bn,bn->b", Res, Res) / (n - k)
    Tstar = Beta[:, 0] / np.sqrt(np.abs(s2 * ww_var))
    p = (1 + np.sum(np.abs(Tstar) >= abs(t_obs))) / (n_perm + 1)
    return float(beta[0]), float(se[0]), float(t_obs), float(p)


def hodges_lehmann(x, y):
    diffs = np.sort((np.asarray(x, float)[:, None]
                     - np.asarray(y, float)[None, :]).ravel())
    m, n = len(x), len(y)
    est = float(np.median(diffs))
    z = 1.959963984540054
    c = z * np.sqrt(m * n * (m + n + 1) / 12.0)
    k = max(int(np.floor(m * n / 2.0 - c)), 0)
    return est, float(diffs[k]), float(diffs[m * n - 1 - k])


def holm(pvals):
    p = np.asarray(pvals, float)
    m = len(p)
    order = np.argsort(p)
    adj = np.empty(m)
    running = 0.0
    for i, j in enumerate(order):
        running = max(running, (m - i) * p[j])
        adj[j] = min(running, 1.0)
    return adj


def mwu(a, b):
    a = np.asarray(a, float)
    b = np.asarray(b, float)
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    if len(a) < 1 or len(b) < 1:
        return float("nan"), 0, 0
    try:
        _, p = stats.mannwhitneyu(a, b, alternative="two-sided", method="exact")
    except ValueError:
        _, p = stats.mannwhitneyu(a, b, alternative="two-sided")
    return float(p), len(a), len(b)


def modal(v):
    return max(set(v), key=v.count)


def admissibility(cf, ct):
    return bool(cf == OVER and ct == SURV)


# ----------------------------------------------------------------- panel
def load_panel():
    return pd.read_csv(os.path.join(PROC, "analysis_panel.csv"), index_col=0)


OUTCOMES = ("d_share_pp", "d_silc_pp")

_DATE_RULES = [
    (r"^cohort$|^n_acts$", None),
    (r"eba_t1|_t1_|^d_share_pp$", "2025-06-30"),
    (r"latest|^d_silc_pp$", "2025-12-31"),
    (r"21_24", "2024-12-31"),
    (r"2312|23q4|22_23|^d_policy_pp$", "2023-12-31"),
    (r"pre_share", "2020-03-31"),
    (r"t0|2021|15_21|^d_pre_pp$", "2021-12-31"),
]


def measurement_end(col):
    for pat, date in _DATE_RULES:
        if re.search(pat, col):
            return date
    raise KeyError(f"no measurement-date rule for panel column {col!r}")


def derived_indicator_set(panel, cutoff="2021-12-31", verbose=False,
                          label="derived set"):
    """Enumerate programmatically: every numeric panel column that is not an
    outcome, not the warned indicator, not a deterministic function of the
    warned indicator, and measured on or before the cutoff."""
    warned = panel["warned"].astype(bool)
    rows, keep = [], []
    for c in panel.columns:
        if c == "warned" or not pd.api.types.is_numeric_dtype(panel[c]):
            continue
        d = measurement_end(c)
        determined = bool(((panel[c].notna() & (panel[c] != 0)).to_numpy()
                           == warned.to_numpy()).all())
        if c in OUTCOMES:
            reason = "outcome"
        elif d is None or determined:
            reason = "function of the warned indicator"
        elif d > cutoff:
            reason = f"measured {d} after {cutoff}"
        else:
            reason = ""
            keep.append(c)
        rows.append({"column": c, "measured": d, "excluded_because": reason})
    if verbose:
        print(f"  [{label}] from {len(rows)} numeric columns, cutoff {cutoff}, "
              f"K = {len(keep)}: {keep}")
    return keep, rows


def subsets_upto(items, kmax=3):
    out = []
    for k in range(0, kmax + 1):
        out.extend([list(c) for c in itertools.combinations(items, k)])
    return out


def write_part(name, obj):
    with open(os.path.join(PARTS, f"{name}.json"), "w") as f:
        json.dump(obj, f, indent=2, default=str)
    print(f"wrote results/v2_parts/{name}.json")


def banner(t):
    print("\n" + "=" * 78)
    print(t)
    print("=" * 78)
