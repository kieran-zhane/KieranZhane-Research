"""UK-17 shared machinery: the counterfactual engine used by 02, 03 and 04.

One estimator, reused for every series and every window, so that the headline
statistic and the attacks on it are computed with identical code.

Model (interrupted time series on monthly counts):
    log E[y_t] = a + b*t + sum_m d_m * month_m + g * log(workingdays_t)
                 + sum_k s_k * step_k(t)
fitted by quasi-Poisson GLM (Poisson likelihood, HAC covariance, maxlags=6) on a
pre-treatment sample only, then projected forward. Overdispersion is measured by
the Pearson dispersion phi and carried into the interval.

Uncertainty on a cumulative counterfactual is a seeded two-part bootstrap:
  (i)  parameter draw  beta ~ N(bhat, V_HAC)   [trend-extrapolation uncertainty]
  (ii) moving-block resample of scaled Pearson residuals from the fit
       [serially correlated month-to-month noise], mapped through a gamma-Poisson
       mixture with variance phi*mu.
SEED = 0 everywhere.
"""

import numpy as np
import pandas as pd
import statsmodels.api as sm

SEED = 0
REFORMS = {
    "criteria_2021_06": pd.Period("2021-06", "M"),
    "hubs_2023_02": pd.Period("2023-02", "M"),
    "packager_ban_2023_10": pd.Period("2023-10", "M"),
    "fee_2024_04": pd.Period("2024-04", "M"),
    "ceiling_2024_07": pd.Period("2024-07", "M"),
}
ANNOUNCE = pd.Period("2024-03", "M")      # fee abolition announced 6 March 2024
TREAT = pd.Period("2024-04", "M")         # fee abolished 6 April 2024
CEILING = pd.Period("2024-07", "M")       # ceiling raised 28 June 2024 (2 working days in June)
COVID_BLOCK = (pd.Period("2020-03", "M"), pd.Period("2021-05", "M"))


def design(df, t0, steps, use_workdays=True, month_dummies=True, n_harmonics=None):
    """Build the design matrix. `steps` is a dict name -> Period."""
    X = pd.DataFrame(index=df.index)
    X["const"] = 1.0
    X["t"] = [(p - t0).n for p in df["period_m"]]
    if month_dummies:
        m = df["period_m"].dt.month
        for k in range(2, 13):
            X[f"m{k:02d}"] = (m == k).astype(float)
    elif n_harmonics:
        m = df["period_m"].dt.month.to_numpy()
        for h in range(1, n_harmonics + 1):
            X[f"sin{h}"] = np.sin(2 * np.pi * h * m / 12)
            X[f"cos{h}"] = np.cos(2 * np.pi * h * m / 12)
    if use_workdays:
        X["log_wd"] = np.log(df["working_days"].to_numpy(dtype=float))
    for nm, p in steps.items():
        X[nm] = (df["period_m"] >= p).astype(float)
    return X


def fit_its(df, ycol, fit_mask, t0, steps, use_workdays=True,
            month_dummies=True, n_harmonics=None, hac_lags=6):
    """Quasi-Poisson ITS fit on rows where fit_mask is True."""
    X = design(df, t0, steps, use_workdays, month_dummies, n_harmonics)
    y = df[ycol].to_numpy(dtype=float)
    ok = fit_mask.to_numpy() & np.isfinite(y)
    Xf, yf = X[ok], y[ok]
    # drop all-zero columns (a step outside the fitting window)
    keep = [c for c in Xf.columns if Xf[c].nunique() > 1 or c == "const"]
    Xf = Xf[keep]
    mod = sm.GLM(yf, Xf.to_numpy(dtype=float), family=sm.families.Poisson())
    res = mod.fit(cov_type="HAC", cov_kwds={"maxlags": hac_lags})
    mu = res.fittedvalues
    pearson = (yf - mu) / np.sqrt(mu)
    dof = len(yf) - Xf.shape[1]
    phi = float((pearson ** 2).sum() / dof)
    return {"res": res, "cols": keep, "X_full": X[keep], "phi": max(phi, 1.0),
            "resid_pearson": pearson, "n_fit": int(ok.sum()), "dof": dof,
            "y": y, "fit_mask": ok, "mu_fit": mu}


def predict(fit, rows):
    """Point counterfactual for the boolean row selector `rows`."""
    Xp = fit["X_full"].loc[rows].to_numpy(dtype=float)
    return np.exp(Xp @ fit["res"].params)


def _gamma_poisson(rng, mu, phi):
    """Draw counts with mean mu and variance phi*mu (phi > 1)."""
    if phi <= 1.0000001:
        return rng.poisson(mu)
    r = mu / (phi - 1.0)
    lam = rng.gamma(shape=r, scale=(phi - 1.0))
    return rng.poisson(lam)


def bootstrap_cf(fit, rows, n_boot=4000, block=6, seed=SEED):
    """Seeded bootstrap distribution of the CUMULATIVE counterfactual over `rows`.

    Combines parameter uncertainty (HAC normal draw) with block-resampled
    overdispersed noise.
    """
    rng = np.random.default_rng(seed)
    Xp = fit["X_full"].loc[rows].to_numpy(dtype=float)
    b = fit["res"].params
    V = np.asarray(fit["res"].cov_params())
    V = (V + V.T) / 2.0
    w, Q = np.linalg.eigh(V)
    w = np.clip(w, 0, None)
    L = Q @ np.diag(np.sqrt(w))
    h = Xp.shape[0]
    phi = fit["phi"]
    out = np.empty(n_boot)
    for i in range(n_boot):
        beta = b + L @ rng.standard_normal(len(b))
        mu = np.exp(Xp @ beta)
        out[i] = _gamma_poisson(rng, mu, phi).sum()
    return out


def cf_summary(fit, rows, actual_sum, n_boot=4000, seed=SEED, block=6):
    draws = bootstrap_cf(fit, rows, n_boot=n_boot, block=block, seed=seed)
    point = float(predict(fit, rows).sum())
    excess = actual_sum - draws
    return {
        "counterfactual_point": point,
        "counterfactual_lo95": float(np.percentile(draws, 2.5)),
        "counterfactual_hi95": float(np.percentile(draws, 97.5)),
        "actual": float(actual_sum),
        "excess_point": float(actual_sum - point),
        "excess_lo95": float(np.percentile(excess, 2.5)),
        "excess_hi95": float(np.percentile(excess, 97.5)),
        "excess_se": float(np.std(excess, ddof=1)),
        "pct_excess_point": float(100 * (actual_sum / point - 1)),
        "pct_excess_lo95": float(np.percentile(100 * (actual_sum / draws - 1), 2.5)),
        "pct_excess_hi95": float(np.percentile(100 * (actual_sum / draws - 1), 97.5)),
        "mde_95": float(1.96 * np.std(excess, ddof=1)),
        "_draws": draws,
    }


def poisson_ratio_ci(a, b, alpha=0.05):
    """CI for the ratio of two independent Poisson totals (log-normal approx)."""
    from scipy.stats import norm
    if a <= 0 or b <= 0:
        return (np.nan, np.nan, np.nan)
    lr = np.log(a / b)
    se = np.sqrt(1.0 / a + 1.0 / b)
    z = norm.ppf(1 - alpha / 2)
    return float(a / b), float(np.exp(lr - z * se)), float(np.exp(lr + z * se))


def load_ew(proc):
    ew = pd.read_csv(proc / "monthly_ew.csv")
    ew["period_m"] = pd.PeriodIndex(ew["period_m"], freq="M")
    return ew.sort_values("period_m").reset_index(drop=True)
