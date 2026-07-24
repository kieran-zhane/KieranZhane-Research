"""Shared estimation helpers for the UK-38 G2 scripts. SEED=0 throughout."""

import numpy as np

SEED = 0


def ols(y, X):
    """OLS with intercept already in X. Returns beta, se, t, resid, fitted."""
    XtX = X.T @ X
    XtXi = np.linalg.inv(XtX)
    beta = XtXi @ X.T @ y
    fitted = X @ beta
    resid = y - fitted
    n, k = X.shape
    s2 = resid @ resid / (n - k)
    se = np.sqrt(np.diag(XtXi) * s2)
    return beta, se, beta / se, resid, fitted


def fl_permutation_p(y, w, Z, n_perm=100000, seed=SEED):
    """Freedman-Lane permutation p for the coefficient on w in
    y ~ intercept + w + Z. Two-sided, based on |t|. Returns
    (beta_w, se_w, t_w, p_perm)."""
    n = len(y)
    ones = np.ones((n, 1))
    Zfull = np.hstack([ones] + ([Z] if Z is not None and Z.shape[1] else []))
    X = np.hstack([w.reshape(-1, 1), Zfull])
    beta, se, t, _, _ = ols(y, X)
    t_obs = t[0]

    # Reduced model: y on Z (with intercept)
    _, _, _, e_red, f_red = ols(y, Zfull)

    rng = np.random.default_rng(seed)
    # Permute reduced-model residuals, rebuild y*, refit the full model.
    XtXi = np.linalg.inv(X.T @ X)
    H = XtXi @ X.T                       # k x n
    ww_var = XtXi[0, 0]
    k = X.shape[1]
    B = n_perm
    idx = np.argsort(rng.random((B, n)), axis=1)    # B x n permutations
    Ystar = f_red[None, :] + e_red[idx]             # B x n
    Beta = Ystar @ H.T                              # B x k
    Res = Ystar - Beta @ X.T                        # B x n
    s2 = np.einsum("bn,bn->b", Res, Res) / (n - k)
    Tstar = Beta[:, 0] / np.sqrt(s2 * ww_var)
    p = (1 + np.sum(np.abs(Tstar) >= abs(t_obs))) / (B + 1)
    return float(beta[0]), float(se[0]), float(t_obs), float(p)


def wilson(k, n, z=1.959963984540054):
    """Wilson score interval for a binomial share."""
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def hodges_lehmann(x, y):
    """HL estimate of the x-minus-y shift and a normal-approximation 95 pct
    confidence interval from the ordered pairwise differences."""
    diffs = np.sort((x[:, None] - y[None, :]).ravel())
    m, n = len(x), len(y)
    est = float(np.median(diffs))
    z = 1.959963984540054
    c = z * np.sqrt(m * n * (m + n + 1) / 12.0)
    k = int(np.floor(m * n / 2.0 - c))
    k = max(k, 0)
    lo = float(diffs[k])
    hi = float(diffs[m * n - 1 - k])
    return est, lo, hi
