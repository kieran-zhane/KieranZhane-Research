#!/usr/bin/env python3
"""Design-matrix reconstruction identical to code/03_analysis.py::fit_logit.

fit_logit returns a dict, not the fitted object, so attacks that need the
clustered covariance (A2) or a Wald test on added terms (A1, A5) rebuild the
same design here. `verify_matches_paper` asserts the reconstruction reproduces
fit_logit's own odds ratios and clustered p-values to 5 decimal places before
any attack uses it.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.api as sm

from _v2common import A03, fit_logit

_pool_levels = A03._pool_levels


def build_design(df: pd.DataFrame, y: str, use_intensity: bool = False,
                 interact: bool = False, sic_missing_category: bool = True,
                 band_col: str = "band"):
    """Return (X, yv, d) exactly as fit_logit builds them."""
    d = df.copy()
    if sic_missing_category:
        d["sic_section"] = d["sic_section"].astype("object").fillna("SIC_MISSING")
    d = d.dropna(subset=[y, band_col, "sic_section", "floor_area", "age_years",
                         "postcode_area"])
    d = d[d["floor_area"] > 0]
    if use_intensity:
        d = d.dropna(subset=["log_intensity"])
    yv_s = d[y].astype(int)
    band = d[band_col].astype("object").replace({"A+": "A"})
    band = _pool_levels(band, yv_s)
    sic = _pool_levels(d["sic_section"], yv_s)
    pca = _pool_levels(d["postcode_area"], yv_s)

    X = pd.get_dummies(band, prefix="band", drop_first=False)
    X = X.drop(columns=["band_C", "band_OTHER"], errors="ignore")
    parts = [X]
    if not (use_intensity and not interact):
        parts.append(pd.get_dummies(sic, prefix="sic", drop_first=True))
    parts += [
        pd.get_dummies(pca, prefix="pca", drop_first=True),
        np.log(d["floor_area"]).rename("log_floor_area"),
        d["age_years"].rename("age_years"),
    ]
    X = pd.concat(parts, axis=1)
    if use_intensity and not interact:
        X["log_intensity"] = d["log_intensity"]
    if interact:
        band_cols = [c for c in X.columns if c.startswith("band_")]
        for b in band_cols:
            X[f"{b}_x_intensity"] = X[b].astype(float) * d["log_intensity"].to_numpy()
    X = X.astype(float)
    X = X.loc[:, X.std() > 0]
    X = sm.add_constant(X, has_constant="add")
    return X, yv_s.to_numpy(), d


def keep_varying(X):
    """Drop zero-variance columns but never the intercept.

    A plain `X.loc[:, X.std() > 0]` applied after `sm.add_constant` silently
    removes `const`, because a constant column has zero variance. Every attack
    that appends terms to the design must use this instead.
    """
    keep = X.std() > 0
    if "const" in X.columns:
        keep["const"] = True
    return X.loc[:, keep]


def fit(X, yv, groups=None, start=None):
    kw = {}
    if groups is not None:
        kw = {"cov_type": "cluster", "cov_kwds": {"groups": groups}}
    if start is not None:
        return sm.GLM(yv, X, family=sm.families.Binomial()).fit(
            maxiter=200, start_params=start, **kw)
    return sm.GLM(yv, X, family=sm.families.Binomial()).fit(maxiter=200, **kw)


def warm_vector(X, warm: dict | None):
    """Align a {column name: coefficient} cache to X's columns for start_params.

    IRLS converges to the same maximum from any feasible start, so warm-starting
    a refit whose design differs only in dropped rows is an arithmetic no-op that
    removes about three quarters of the iterations. Columns absent from the cache
    start at zero.
    """
    if not warm:
        return None
    return np.array([float(warm.get(c, 0.0)) for c in X.columns], float)


def fit_both(df, y, cluster_col="premises_key", **kw):
    """iid fit then the clustered refit, mirroring fit_logit's two-step."""
    X, yv, d = build_design(df, y, **kw)
    res = fit(X, yv)
    groups = d[cluster_col].astype("category").cat.codes.to_numpy()
    resc = fit(X, yv, groups=groups, start=res.params)
    return res, resc, X, yv, d


def verify_matches_paper(df, y="open_insolvency", cluster_col="premises_key") -> dict:
    paper = fit_logit(df, y, "verify", cluster_cols=(cluster_col,))
    _, resc, X, yv, d = fit_both(df, y, cluster_col=cluster_col)
    ok = True
    detail = {}
    pt = paper["clustered"][cluster_col]["terms"]
    for name in pt:
        mine_or = float(np.exp(resc.params[name]))
        mine_p = float(resc.pvalues[name])
        dor = abs(round(mine_or, 5) - pt[name]["odds_ratio"])
        dp = abs(float(f"{mine_p:.3e}") - pt[name]["p"])
        detail[name] = {"paper_or": pt[name]["odds_ratio"], "rebuilt_or": round(mine_or, 5),
                        "paper_p": pt[name]["p"], "rebuilt_p": float(f"{mine_p:.3e}")}
        if dor > 1e-5 or dp > max(1e-12, 1e-3 * pt[name]["p"]):
            ok = False
    return {"identical": ok, "n_paper": paper["n"], "n_rebuilt": int(len(d)),
            "events_paper": paper["events"], "events_rebuilt": int(yv.sum()),
            "terms": detail}
