#!/usr/bin/env python3
"""common.py -- shared layer for the UK-2 adversarial protocol v2 attacks.

Reproduces the paper's own data preparation (code/02_clean.py, code/06_redteam_analysis.py
`load()`) exactly, and supplies a fast Poisson-GLM fitter that is verified numerically
identical to `smf.glm(..., family=Poisson(), offset=log(N)).fit(cov_type="HC0")`.

SEED = 0 throughout. Public data only. No shared-workspace modules are imported: a
filenames grep over code/ confirms UK-2 inherits nothing from _shared-credit-data or
_shared-infrastructure.
"""
import pathlib

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy.special import gammaln

SEED = 0
ROOT = pathlib.Path(__file__).resolve().parents[2]
PROC = ROOT / "data" / "processed"
RAW = ROOT / "data" / "raw"

CRISIS = (pd.Period("2021Q3", "Q"), pd.Period("2022Q1", "Q"))


# --------------------------------------------------------------------------- data
def load_census():
    """Exactly `06_redteam_analysis.load()` plus the columns A1/A2/A5 enumerate."""
    cq = pd.read_csv(PROC / "census_quarterly.csv")
    cq["quarter"] = pd.PeriodIndex(cq["quarter"], freq="Q")
    cq = cq[(cq["quarter"] >= "2016Q1") & (cq["quarter"] <= "2025Q4")].reset_index(drop=True)
    cq["cap_in_force"] = cq["cap_in_force"].fillna(False).astype(int)
    cq["squeeze_500"] = (-cq["cap_squeeze_gbp"].fillna(0)) / 500.0
    cq["squeeze_clip_500"] = np.where(cq["squeeze_500"] > 0, cq["squeeze_500"], 0.0)
    cq["surplus_500"] = np.where(cq["squeeze_500"] < 0, -cq["squeeze_500"], 0.0)
    cq["gas_50gbp"] = cq["gas_gbp_mwh"] / 50.0
    cq["cost_500"] = cq["market_wholesale_cost_gbp"] / 500.0
    cq["allow_500"] = cq["cap_wholesale_gbp"].fillna(0) / 500.0
    cq["mom6_500"] = cq["momentum_gap6_gbp"] / 500.0
    cq["mom12_500"] = cq["momentum_gap12_gbp"] / 500.0
    for c in ["gas_50gbp", "squeeze_500", "squeeze_clip_500", "mom6_500", "mom12_500"]:
        cq[c + "_l1"] = cq[c].shift(1)
        cq[c + "_l2"] = cq[c].shift(2)
    cq["entrant_share_soq"] = (cq["entrant_pool_soq"] / cq["active_suppliers_soq"]) * 10.0
    cq["in_crisis"] = ((cq["quarter"] >= CRISIS[0]) & (cq["quarter"] <= CRISIS[1])).astype(int)
    return cq


# ------------------------------------------------------------------ fast Poisson GLM
def pois_irls(X, y, log_off, tol=1e-11, maxiter=100):
    """Poisson GLM, canonical log link, offset. Returns (beta, mu, converged)."""
    n, k = X.shape
    mu = np.maximum(y.astype(float), 0.0) + 0.1
    eta = np.log(mu)
    beta = np.zeros(k)
    for _ in range(maxiter):
        mu = np.exp(np.clip(eta, -50, 50))
        z = eta - log_off + (y - mu) / mu
        W = mu
        XtW = X.T * W
        A = XtW @ X
        b = XtW @ z
        try:
            new = np.linalg.solve(A, b)
        except np.linalg.LinAlgError:
            return beta, mu, False
        if np.max(np.abs(new - beta)) < tol:
            beta = new
            eta = X @ beta + log_off
            mu = np.exp(np.clip(eta, -50, 50))
            return beta, mu, True
        beta = new
        eta = X @ beta + log_off
    mu = np.exp(np.clip(eta, -50, 50))
    return beta, mu, False


def pois_fit(X, y, log_off, want_se=True):
    """Poisson GLM with HC0 sandwich SEs; matches statsmodels cov_type='HC0'.

    Returns dict with beta, se, z, p, aic, llf, converged.
    """
    beta, mu, ok = pois_irls(X, y, log_off)
    llf = float(np.sum(y * np.log(np.maximum(mu, 1e-300)) - mu - gammaln(y + 1.0)))
    k = X.shape[1]
    aic = -2.0 * llf + 2.0 * k
    out = {"beta": beta, "aic": aic, "llf": llf, "converged": ok, "mu": mu}
    if want_se:
        A = (X.T * mu) @ X
        e = y - mu
        M = (X.T * (e ** 2)) @ X
        try:
            Ainv = np.linalg.inv(A)
            V = Ainv @ M @ Ainv
            se = np.sqrt(np.maximum(np.diag(V), 0.0))
        except np.linalg.LinAlgError:
            se = np.full(k, np.nan)
        with np.errstate(divide="ignore", invalid="ignore"):
            z = beta / se
        from scipy.stats import norm
        p = 2.0 * norm.sf(np.abs(z))
        out.update({"se": se, "z": z, "p": p,
                    "lo": np.exp(beta - 1.959963984540054 * se),
                    "hi": np.exp(beta + 1.959963984540054 * se)})
    return out


def pois_fit_batch(X, Y, log_off, tol=1e-11, maxiter=100):
    """Batched version of `pois_fit`: same IRLS, same HC0 sandwich, many y-vectors at once.

    X is (n, k), Y is (B, n), log_off is (n,). Returns dict of arrays over the batch.
    Validated against `pois_fit` in `00b_validate_batch.py`; it exists only so that A4 can
    afford the register's literal 2,000 repetitions instead of a reduced count.
    """
    X = np.asarray(X, dtype=float)
    Y = np.asarray(Y, dtype=float)
    n, k = X.shape
    B = Y.shape[0]
    # P[n, i*k+j] = X[n,i]*X[n,j], so W @ P reshaped is the stack of X' diag(W) X
    P = (X[:, :, None] * X[:, None, :]).reshape(n, k * k)
    eta = np.log(np.maximum(Y, 0.0) + 0.1)
    beta = np.zeros((B, k))
    conv = np.zeros(B, dtype=bool)
    act = np.arange(B)                       # rows still iterating; converged rows are at a
    Ya, ea, ba = Y, eta, beta                # fixed point, so dropping them is exact
    for _ in range(maxiter):
        mu = np.exp(np.clip(ea, -50, 50))
        z = ea - log_off + (Ya - mu) / mu
        A = (mu @ P).reshape(len(act), k, k)
        rhs = (mu * z) @ X
        try:
            new = np.linalg.solve(A, rhs[..., None])[..., 0]
        except np.linalg.LinAlgError:
            new = np.einsum("bij,bj->bi", np.linalg.pinv(A), rhs)
        done = np.max(np.abs(new - ba), axis=1) < tol
        beta[act] = new
        eta[act] = new @ X.T + log_off
        conv[act[done]] = True
        keep = ~done
        if not keep.any():
            break
        act = act[keep]
        Ya, ea, ba = Y[act], eta[act], beta[act]
    mu = np.exp(np.clip(eta, -50, 50))
    llf = np.sum(Y * np.log(np.maximum(mu, 1e-300)) - mu - gammaln(Y + 1.0), axis=1)
    aic = -2.0 * llf + 2.0 * k
    A = (mu @ P).reshape(B, k, k)
    M = (((Y - mu) ** 2) @ P).reshape(B, k, k)
    with np.errstate(invalid="ignore", divide="ignore", over="ignore"):
        try:
            Ainv = np.linalg.inv(A)
        except np.linalg.LinAlgError:
            Ainv = np.linalg.pinv(A)
        V = Ainv @ M @ Ainv
        se = np.sqrt(np.maximum(np.diagonal(V, axis1=1, axis2=2), 0.0))
        zst = beta / se
    from scipy.stats import norm
    p = 2.0 * norm.sf(np.abs(zst))
    return {"beta": beta, "se": se, "z": zst, "p": p, "aic": aic, "llf": llf,
            "converged": conv}


def design(df, cols, const=True):
    X = df[cols].to_numpy(dtype=float) if cols else np.empty((len(df), 0))
    if const:
        X = np.column_stack([np.ones(len(df)), X])
    return X


def sm_fit(formula, data, offset_col, cov="HC0"):
    """The paper's own fitter, used for cross-validation of pois_fit."""
    raw = formula.replace("~", "+").replace("*", "+").replace(":", "+")
    terms = sorted({t.strip() for t in raw.split("+")} - {"", "1"})
    dd = data.dropna(subset=terms + [offset_col]).copy()
    res = smf.glm(formula, data=dd, family=sm.families.Poisson(),
                  offset=np.log(dd[offset_col])).fit(cov_type=cov)
    return res, dd


def calibrate_intercept(log_off, lin, target_events):
    """b0 such that sum(exp(log_off + b0 + lin)) == target_events."""
    s = float(np.sum(np.exp(log_off + lin)))
    return float(np.log(target_events / s))


def zscore(v):
    v = np.asarray(v, dtype=float)
    sd = np.std(v, ddof=1)
    return (v - v.mean()) / sd if sd > 0 else v * 0.0
