"""Concentration-index machinery for UK27.

The paper's headline is a population-weighted concentration index of
storm-overflow spill exposure with respect to deprivation. Conventions, fixed
here once so every script and every robustness cut uses the same ones:

  * the ranking variable is the IMD 2019 rank, oriented so that fractional rank
    R = 0 is the MOST deprived person and R = 1 the LEAST deprived person;
  * weights are LSOA populations (IMD 2019 mid-2015 estimates), so the index is
    over people, not over areas;
  * CI = 2 * cov_w(R, E) / mean_w(E), which is positive when exposure is
    concentrated on the LESS deprived and negative when it is concentrated on
    the MORE deprived;
  * uncertainty is a cluster bootstrap over local authority districts, because
    both spills and deprivation are strongly spatially correlated and an
    i.i.d. LSOA bootstrap would understate the standard error by a lot.

Also provides indirect standardisation, which is how a concentration index is
conditioned on confounders: fit a weighted linear model of exposure on the
confounders, replace E by E - Ehat + mean(E), and recompute the index. That is
the standard construction in O'Donnell, van Doorslaer, Wagstaff and Lindelow,
Analyzing Health Equity Using Household Survey Data (World Bank, 2008).

Deterministic given the seed.
"""
import numpy as np

SEED = 0
Z_ALPHA = 1.959964  # two-sided 5%
Z_POWER = 0.8416212  # 80% power


def frac_rank(rank_var, weights):
    """Population-weighted fractional rank, 0 = most deprived, 1 = least."""
    order = np.argsort(rank_var, kind="stable")
    w = np.asarray(weights, dtype=float)[order]
    cum = np.cumsum(w)
    r = (cum - 0.5 * w) / w.sum()
    out = np.empty_like(r)
    out[order] = r
    return out


def conc_index(exposure, rank_var, weights):
    """CI = 2 * cov_w(R, E) / mean_w(E). Returns nan if mean exposure is 0."""
    e = np.asarray(exposure, dtype=float)
    w = np.asarray(weights, dtype=float)
    ws = w / w.sum()
    r = frac_rank(rank_var, w)
    mu = float((ws * e).sum())
    if mu <= 0:
        return float("nan")
    return float(2.0 * ((ws * (r - 0.5) * e).sum()) / mu)


def decile_means(exposure, decile, weights, n=10):
    """Population-weighted mean exposure by IMD decile (1 = most deprived)."""
    e = np.asarray(exposure, dtype=float)
    w = np.asarray(weights, dtype=float)
    d = np.asarray(decile)
    out = {}
    for k in range(1, n + 1):
        m = d == k
        out[k] = float((e[m] * w[m]).sum() / w[m].sum()) if w[m].sum() > 0 else float("nan")
    return out


def cluster_bootstrap(fn, cluster, n_boot=2000, seed=SEED):
    """Resample clusters with replacement; fn takes the row index array."""
    rng = np.random.default_rng(seed)
    cl = np.asarray(cluster)
    uniq, inv = np.unique(cl, return_inverse=True)
    idx_by_cluster = [np.flatnonzero(inv == k) for k in range(len(uniq))]
    vals = np.empty(n_boot)
    for b in range(n_boot):
        pick = rng.integers(0, len(uniq), size=len(uniq))
        rows = np.concatenate([idx_by_cluster[p] for p in pick])
        vals[b] = fn(rows)
    return vals


def boot_summary(point, vals):
    v = vals[np.isfinite(vals)]
    se = float(v.std(ddof=1))
    lo, hi = np.percentile(v, [2.5, 97.5])
    return {
        "point": round(float(point), 5),
        "boot_se": round(se, 5),
        "ci95_lo": round(float(lo), 5),
        "ci95_hi": round(float(hi), 5),
        "n_boot": int(len(v)),
        "z": round(float(point / se), 3) if se > 0 else None,
        "mde_80pct_power": round(float((Z_ALPHA + Z_POWER) * se), 5),
    }


def wls(y, X, w):
    """Weighted least squares; X should already include an intercept column."""
    sw = np.sqrt(np.asarray(w, dtype=float))
    Xa = np.asarray(X, dtype=float) * sw[:, None]
    ya = np.asarray(y, dtype=float) * sw
    beta, *_ = np.linalg.lstsq(Xa, ya, rcond=None)
    return beta


def standardise(exposure, X, weights):
    """Indirect standardisation: E* = E - Xb + mean_w(E)."""
    e = np.asarray(exposure, dtype=float)
    w = np.asarray(weights, dtype=float)
    beta = wls(e, X, w)
    fit = np.asarray(X, dtype=float) @ beta
    mu = float((w * e).sum() / w.sum())
    return e - fit + mu, beta


def dummies(labels, drop_first=True):
    """Design-matrix dummies for a categorical vector."""
    lab = np.asarray(labels).astype(str)
    cats = np.unique(lab)
    if drop_first:
        cats = cats[1:]
    return np.column_stack([(lab == c).astype(float) for c in cats]), cats


def _selftest():
    """Analytic sanity checks on the index, printed and asserted."""
    n = 10000
    rng = np.random.default_rng(SEED)
    rank = np.arange(n, dtype=float)  # 0 = most deprived
    w = np.ones(n)
    flat = np.ones(n)
    ci_flat = conc_index(flat, rank, w)
    # exposure linear in fractional rank: E = R  -> CI = 1/3 analytically
    R = frac_rank(rank, w)
    ci_lin = conc_index(R, rank, w)
    # perfectly regressive: E = 1 - R -> CI = -1/3
    ci_neg = conc_index(1 - R, rank, w)
    # population weighting must not change a rank-linear case materially
    wr = rng.integers(500, 3000, size=n).astype(float)
    ci_wt = conc_index(frac_rank(rank, wr), rank, wr)
    print(f"selftest  CI(constant)={ci_flat:+.6f} (expect 0)")
    print(f"selftest  CI(E=R)={ci_lin:+.6f} (expect +0.333333)")
    print(f"selftest  CI(E=1-R)={ci_neg:+.6f} (expect -0.333333)")
    print(f"selftest  CI(E=R, random population weights)={ci_wt:+.6f} (expect +0.333333)")
    assert abs(ci_flat) < 1e-9
    assert abs(ci_lin - 1 / 3) < 1e-3
    assert abs(ci_neg + 1 / 3) < 1e-3
    assert abs(ci_wt - 1 / 3) < 1e-3
    print("selftest  OK")


if __name__ == "__main__":
    _selftest()
