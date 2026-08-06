"""Fast, exactly equivalent re-implementation of the paper's two-stage estimator.

Equivalence argument, verified numerically in 01_a1_controls.py:

1. The first stage is an OLS projection, so its residuals depend only on the
   COLUMN SPACE of the design, not on which least-squares solution is returned.
2. Median imputation of a control that also carries a missing indicator cannot
   change that column space: replacing the imputed constant m by m' changes the
   column by (m' - m) times the indicator, which is already in the design.
   Every control with missing values in this panel carries an indicator, so the
   subsample-specific medians of the published code are irrelevant to residuals.
3. Dropping one dummy level is a basis choice. Keeping every reference-date
   dummy alongside the intercept gives the same column space plus a rank
   deficiency the solver absorbs.
4. If X = Q R with Q orthonormal and R of full row rank, then for any row subset
   S, span(X[S]) = span(Q[S]). So a subsample fit can be run on the precomputed
   orthonormal basis Q instead of rebuilding X.

Deterministic. SEED = 0.
"""

import numpy as np
import pandas as pd
from scipy import stats


def basis(X, tol=1e-10):
    """Orthonormal basis for the column space of X."""
    u, s, _ = np.linalg.svd(X, full_matrices=False)
    k = int((s > tol * s.max()).sum())
    return np.ascontiguousarray(u[:, :k])


def resid_on_basis(Q, y, rows=None, tol=1e-11):
    """OLS residuals of y on the column space of Q restricted to rows, plus the
    rank of that restricted design (which the published estimator charges
    against the within degrees of freedom)."""
    if rows is None:
        Qs, ys = Q, y
    else:
        Qs, ys = Q[rows], y[rows]
    G = Qs.T @ Qs
    w, V = np.linalg.eigh(G)
    keep = w > tol * w.max()
    rank = int(keep.sum())
    Vk = V[:, keep]
    beta = Vk @ ((Vk.T @ (Qs.T @ ys)) / w[keep])
    return ys - Qs @ beta, rank


def vc_fast(codes, resid, k_firststage, min_obs=4):
    """Unbalanced one-way ANOVA components; identical arithmetic to
    04_attack.variance_components, vectorised. codes are 0..G-1 integers."""
    G = codes.max() + 1 if len(codes) else 0
    cnt = np.bincount(codes, minlength=G)
    keep = cnt[codes] >= min_obs
    c = codes[keep]
    r = resid[keep]
    if len(c) == 0:
        return {"n_banks": 0, "n_obs": 0, "style_share": np.nan, "sigma2_mu": np.nan,
                "sigma2_eps": np.nan, "F": np.nan, "df_between": 0, "df_within": 0,
                "sd_mu_pp": np.nan, "sd_eps_pp": np.nan}
    used = np.bincount(c, minlength=G)
    T = used[used > 0].astype(float)
    sums = np.bincount(c, weights=r, minlength=G)
    gm = np.divide(sums, np.maximum(used, 1), out=np.zeros(G), where=used > 0)
    n = int((used > 0).sum())
    N = int(len(c))
    grand = float(r.mean())
    ssw = float(((r - gm[c]) ** 2).sum())
    ssb = float((T * (gm[used > 0] - grand) ** 2).sum())
    df_w = max(N - n - max(k_firststage - 1, 0), 1)
    df_b = max(n - 1, 1)
    s2e = ssw / df_w
    T0 = (N - float((T ** 2).sum()) / N) / df_b
    s2mu = max((ssb / df_b - s2e) / T0, 0.0)
    fstat = (ssb / df_b) / s2e if s2e > 0 else np.nan
    return {"n_banks": n, "n_obs": N, "sigma2_mu": s2mu, "sigma2_eps": s2e,
            "sd_mu_pp": float(100 * np.sqrt(s2mu)), "sd_eps_pp": float(100 * np.sqrt(s2e)),
            "style_share": s2mu / (s2mu + s2e) if (s2mu + s2e) > 0 else np.nan,
            "F": float(fstat), "df_between": df_b, "df_within": df_w}


def rank_of_subset(Q, rows):
    """Rank of the first-stage design on a row subset, charged to df_within
    exactly as the published estimator charges it."""
    Qs = Q[rows]
    s = np.linalg.svd(Qs, compute_uv=False)
    return int((s > 1e-10 * s.max()).sum()) if len(s) else 0


def pearson(x, y):
    if len(x) < 4:
        return np.nan
    return float(stats.pearsonr(x, y)[0])


def bank_means(codes, resid, min_obs):
    G = codes.max() + 1
    cnt = np.bincount(codes, minlength=G)
    s = np.bincount(codes, weights=resid, minlength=G)
    ok = cnt >= min_obs
    m = np.divide(s, np.maximum(cnt, 1), out=np.zeros(G), where=cnt > 0)
    return m, ok, cnt
