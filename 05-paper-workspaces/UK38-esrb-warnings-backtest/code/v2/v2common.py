"""UK-38 protocol v2: shared machinery for the eight registered attacks.

SEED = 0 everywhere. Nothing here reads a result; every attack is a pure
function of a dataset, so the identical code path runs on the real data, on
the CONTROL-FALSE construction and on the CONTROL-TRUE construction.
"""

import itertools
import json
import os
import re

import numpy as np
import pandas as pd
from scipy import stats

SEED = 0
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.path.join(BASE, "data", "raw")
PROC = os.path.join(BASE, "data", "processed")
RESULTS = os.path.join(BASE, "results")
PARTS = os.path.join(RESULTS, "v2_parts")
os.makedirs(PARTS, exist_ok=True)

EBA_RAW = os.path.join(os.path.dirname(BASE), "UK19-ifrs9-stage-discretion",
                       "data", "raw")

SURV, WEAK, OVER = "SURVIVES", "WEAKENED", "OVERTURNED"


# --------------------------------------------------------------- estimation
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
    """Freedman-Lane permutation p for the coefficient on w in
    y ~ 1 + w + Z. Two-sided on |t|. Returns (beta_w, se_w, t_w, p)."""
    n = len(y)
    ones = np.ones((n, 1))
    Zfull = np.hstack([ones] + ([Z] if Z is not None and Z.shape[1] else []))
    X = np.hstack([w.reshape(-1, 1), Zfull])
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
    B = n_perm
    idx = np.argsort(rng.random((B, n)), axis=1)
    Ystar = f_red[None, :] + e_red[idx]
    Beta = Ystar @ H.T
    Res = Ystar - Beta @ X.T
    s2 = np.einsum("bn,bn->b", Res, Res) / (n - k)
    Tstar = Beta[:, 0] / np.sqrt(np.abs(s2 * ww_var))
    p = (1 + np.sum(np.abs(Tstar) >= abs(t_obs))) / (B + 1)
    return float(beta[0]), float(se[0]), float(t_obs), float(p)


def hodges_lehmann(x, y):
    """HL estimate of the x-minus-y shift with a distribution-free 95 pct
    interval from the ordered pairwise differences."""
    diffs = np.sort((x[:, None] - y[None, :]).ravel())
    m, n = len(x), len(y)
    est = float(np.median(diffs))
    z = 1.959963984540054
    c = z * np.sqrt(m * n * (m + n + 1) / 12.0)
    k = max(int(np.floor(m * n / 2.0 - c)), 0)
    return est, float(diffs[k]), float(diffs[m * n - 1 - k])


def holm(pvals):
    """Holm-Bonferroni step-down adjusted p-values, order preserved."""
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
    a = a[np.isfinite(a)]
    b = b[np.isfinite(b)]
    if len(a) < 1 or len(b) < 1:
        return float("nan"), 0, 0
    try:
        _, p = stats.mannwhitneyu(a, b, alternative="two-sided", method="exact")
    except ValueError:
        _, p = stats.mannwhitneyu(a, b, alternative="two-sided")
    return float(p), len(a), len(b)


def modal(verdicts):
    return max(set(verdicts), key=verdicts.count)


# ------------------------------------------------------------------- panel
def load_panel():
    return pd.read_csv(os.path.join(PROC, "analysis_panel.csv"), index_col=0)


OUTCOMES = ("d_share_pp", "d_silc_pp")

# Measurement end date per panel column, parsed from the column name by an
# ordered rule table. Every numeric column must match exactly one rule; the
# assertion below fails loudly if the pipeline grows a column this table does
# not cover, so no dimension can be silently dropped from a DERIVED set.
_DATE_RULES = [
    (r"^cohort$|^n_acts$", None),                      # register (treatment)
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


def derived_indicator_set(panel, cutoff="2021-12-31", verbose=True,
                          label="derived set"):
    """Enumerate programmatically: every numeric panel column that is not an
    outcome, not the warned indicator, not a deterministic function of the
    warned indicator, and whose measurement end date is on or before cutoff."""
    warned = panel["warned"].astype(bool)
    rows, keep = [], []
    for c in panel.columns:
        if c == "warned" or not pd.api.types.is_numeric_dtype(panel[c]):
            continue
        d = measurement_end(c)
        determined = bool(
            ((panel[c].notna() & (panel[c] != 0)).to_numpy() == warned.to_numpy()).all())
        reason = ""
        if c in OUTCOMES:
            reason = "outcome"
        elif d is None or determined:
            reason = "function of the warned indicator"
        elif d > cutoff:
            reason = f"measured {d} after {cutoff}"
        else:
            keep.append(c)
        rows.append({"column": c, "measured": d, "excluded_because": reason})
    if verbose:
        print(f"  [{label}] enumerated from {len(rows)} numeric columns, "
              f"cutoff {cutoff}; K = {len(keep)}")
        for r in rows:
            mark = "KEEP" if not r["excluded_because"] else "drop"
            print(f"    {mark} {r['column']:<24} {str(r['measured']):<12} "
                  f"{r['excluded_because']}")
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


def admissibility(cf_verdict, ct_verdict):
    return bool(cf_verdict == OVER and ct_verdict == SURV)


def banner(txt):
    print("\n" + "=" * 78)
    print(txt)
    print("=" * 78)
