"""Fixed-effects slope-index machinery for the UK27 redesign.

Conventions, fixed here once so the headline and the attack use identical code.

  * The deprivation variable is the population-weighted mean IMD 2019 score of
    the LSOAs within 5 km of an outlet, converted to a fractional rank R over
    the assets in the risk set. R is oriented so that R = 1 is the MOST
    deprived surroundings and R = 0 the LEAST deprived. A higher IMD score is
    more deprived, so R is the fractional rank of the score itself.

  * The slope index of inequality (SII) is the coefficient on R in a linear
    model of the binary outcome, that is the fitted difference in the outcome
    probability between the most-deprived and the least-deprived extreme of the
    deprivation distribution. It is reported in percentage points. NEGATIVE
    means the more deprived surroundings get LESS of the outcome.

  * Confounders are held fixed by exact stratification, not by a nuisance
    regression: the outcome and R are demeaned within strata before the slope
    is taken. Strata with a single observation contribute nothing and drop out
    mechanically. This is the standard within (fixed-effects) estimator.

  * Uncertainty is a cluster bootstrap over WFD waterbody catchments, because
    both deprivation and water-company capital planning are spatially
    correlated at that scale, and the stratification is refitted inside every
    replicate.

Deterministic given the seed.
"""
import numpy as np

SEED = 0
Z_ALPHA = 1.959964   # two-sided 5%
Z_POWER = 0.8416212  # 80% power


def frac_rank(x):
    """Fractional rank in [0, 1] with ties averaged. Higher x -> higher rank."""
    x = np.asarray(x, dtype=float)
    n = len(x)
    order = np.argsort(x, kind="stable")
    ranks = np.empty(n, dtype=float)
    ranks[order] = np.arange(n, dtype=float)
    # average ties so equal deprivation gets equal rank
    xs = x[order]
    i = 0
    while i < n:
        j = i
        while j + 1 < n and xs[j + 1] == xs[i]:
            j += 1
        if j > i:
            ranks[order[i:j + 1]] = (i + j) / 2.0
        i = j + 1
    return (ranks + 0.5) / n


def demean(v, g, ng, w=None):
    """Subtract the (weighted) within-stratum mean of v."""
    v = np.asarray(v, dtype=float)
    if w is None:
        cnt = np.bincount(g, minlength=ng).astype(float)
        s = np.bincount(g, weights=v, minlength=ng)
    else:
        cnt = np.bincount(g, weights=w, minlength=ng)
        s = np.bincount(g, weights=w * v, minlength=ng)
    m = np.where(cnt > 0, s / np.maximum(cnt, 1e-12), 0.0)
    return v - m[g]


def fe_slope(y, r, g, ng, X=None, w=None):
    """Within-stratum slope of y on r, optionally with extra controls X.

    Returns the coefficient on r, in the units of y. Strata that are singletons
    or that have no variation in r contribute zero to both the cross-product
    and the variance, so they are dropped by construction rather than by a
    filtering rule.
    """
    yd = demean(y, g, ng, w)
    rd = demean(r, g, ng, w)
    if X is not None and X.shape[1] > 0:
        Xd = np.column_stack([demean(X[:, k], g, ng, w) for k in range(X.shape[1])])
        M = np.column_stack([rd, Xd])
    else:
        M = rd[:, None]
    if w is None:
        beta, *_ = np.linalg.lstsq(M, yd, rcond=None)
    else:
        sw = np.sqrt(np.asarray(w, dtype=float))
        beta, *_ = np.linalg.lstsq(M * sw[:, None], yd * sw, rcond=None)
    return float(beta[0])


def cluster_bootstrap(fn, cluster, n_boot=2000, seed=SEED):
    """Resample clusters with replacement; fn takes the row index array."""
    rng = np.random.default_rng(seed)
    cl = np.asarray(cluster)
    uniq, inv = np.unique(cl, return_inverse=True)
    idx = [np.flatnonzero(inv == k) for k in range(len(uniq))]
    vals = np.empty(n_boot)
    for b in range(n_boot):
        pick = rng.integers(0, len(uniq), size=len(uniq))
        vals[b] = fn(np.concatenate([idx[p] for p in pick]))
    return vals


def boot_summary(point, vals, scale=100.0):
    """Summarise a bootstrap. scale=100 reports a probability in percentage points."""
    v = vals[np.isfinite(vals)] * scale
    p = float(point) * scale
    se = float(v.std(ddof=1))
    lo, hi = np.percentile(v, [2.5, 97.5])
    return {
        "point": round(p, 4),
        "boot_se": round(se, 4),
        "ci95_lo": round(float(lo), 4),
        "ci95_hi": round(float(hi), 4),
        "n_boot": int(len(v)),
        "z": round(p / se, 3) if se > 0 else None,
        "mde_80pct_power": round((Z_ALPHA + Z_POWER) * se, 4),
    }


def excludes_zero(res):
    return (res["ci95_lo"] > 0) or (res["ci95_hi"] < 0)


def strata_diag(g, ng, y):
    """How much of the sample is actually identified within strata."""
    cnt = np.bincount(g, minlength=ng)
    ybar = np.bincount(g, weights=y, minlength=ng) / np.maximum(cnt, 1)
    informative = (cnt >= 2) & (ybar > 0) & (ybar < 1)
    return {
        "n_strata": int(ng),
        "n_strata_singleton": int((cnt == 1).sum()),
        "n_strata_with_outcome_variation": int(informative.sum()),
        "n_rows_in_informative_strata": int(cnt[informative].sum()),
        "median_stratum_size": int(np.median(cnt)),
        "max_stratum_size": int(cnt.max()),
    }


def _selftest():
    """Analytic checks: the estimator must recover a slope it was given."""
    rng = np.random.default_rng(SEED)
    n = 20000
    g = rng.integers(0, 50, size=n)
    ng = 50
    r = frac_rank(rng.normal(size=n))
    # y built with a known within-stratum slope of -0.20 plus large stratum shifts
    base = rng.uniform(0.2, 0.8, size=ng)[g]
    y = base - 0.20 * (r - 0.5) + rng.normal(scale=1e-9, size=n)
    b_fe = fe_slope(y, r, g, ng)
    # stratum shifts confounded with r must bias the naive slope but not the FE one
    r_conf = np.clip(r + 0.9 * (base - 0.5), 0, 1)
    y2 = base - 0.20 * (r_conf - 0.5)
    g0 = np.zeros(n, dtype=int)
    b_naive = fe_slope(y2, r_conf, g0, 1)
    b_fe2 = fe_slope(y2, r_conf, g, ng)
    # rank must be uniform on (0,1)
    rr = frac_rank(np.arange(1000, dtype=float))
    print(f"selftest  FE slope (true -0.20)          = {b_fe:+.6f}")
    print(f"selftest  naive slope under confounding  = {b_naive:+.6f} (expect biased up)")
    print(f"selftest  FE slope under confounding     = {b_fe2:+.6f} (expect -0.20)")
    print(f"selftest  frac_rank min/max              = {rr.min():.4f}/{rr.max():.4f}")
    assert abs(b_fe + 0.20) < 1e-4
    assert abs(b_fe2 + 0.20) < 1e-4
    assert b_naive > b_fe2 + 0.05
    assert abs(rr.min() - 0.0005) < 1e-9 and abs(rr.max() - 0.9995) < 1e-9
    # tie handling: a constant vector must give rank 0.5 everywhere
    assert np.allclose(frac_rank(np.ones(100)), 0.5)
    print("selftest  OK")


if __name__ == "__main__":
    _selftest()
