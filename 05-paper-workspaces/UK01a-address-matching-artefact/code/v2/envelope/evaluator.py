#!/usr/bin/env python3
"""The statistic: band F and band A odds ratios on the filtered join.

Every fit goes through the paper's own design builder and estimator
(code/v2/_v2design.py, which reproduces code/03_analysis.py::fit_logit to five
decimals and is asserted to do so by verify_matches_paper).
"""
from __future__ import annotations

import gc
import sys
from pathlib import Path

import numpy as np
import pandas as pd

# code/v2/envelope/evaluator.py -> the workspace root
P = Path(__file__).resolve().parents[3]
PROC = P / "data" / "processed"
SIDE = Path(__file__).resolve().parent

sys.path.insert(0, str(SIDE))
sys.path.insert(0, str(P / "code" / "v2"))
sys.path.insert(0, str(P / "code"))

import precompute                                       # noqa: E402
from _v2design import build_design, fit, keep_varying   # noqa: E402

COLS = ["premises_key", "company_number", "n_companies_at_address",
        "open_insolvency", "open_insolvency_strict",
        "band", "sic_section", "floor_area", "age_years", "postcode_area",
        "reg_addr_key", "transaction_type", "log_intensity",
        "local_authority_label", "at_ip_address"]

# code/common.py::NON_TRADING_CATEGORIES -- the CH placeholder SIC sections
NON_TRADING = {"DORMANT", "NONTRADE"}

_DF = None
_CACHE: dict = {}


def frame() -> pd.DataFrame:
    global _DF
    if _DF is None:
        precompute.ensure()
        d = pd.read_parquet(PROC / "analysis_sample.parquet", columns=COLS)
        lod = pd.read_parquet(precompute.LODGEMENT)
        d = d.merge(lod, on="premises_key", how="left")
        pn = pd.read_parquet(precompute.N_AT_PN)
        d = d.merge(pn, on="company_number", how="left")
        d["n_at_pn"] = d["n_at_pn"].fillna(1).astype("int32")
        _DF = d
    return _DF


CONC_COL = {"reg_addr_key": "n_companies_at_address",
            "pc_primary_number": "n_at_pn"}


def _key(cell) -> tuple:
    return (int(cell["D_threshold"]), str(cell["D_outcome"]),
            bool(cell["D_sic_missing"]), bool(cell["D_intensity"]),
            bool(cell["D_interact"]), str(cell["D_vintage_fe"]),
            str(cell["D_conc_key"]))


def run(cell, cluster_col: str = "premises_key", extra_filter=None) -> dict:
    """Fit one cell; return band A/F odds ratios and clustered intervals."""
    k = _key(cell) + (cluster_col, extra_filter)
    if k in _CACHE:
        return _CACHE[k]
    n, y, sicm, inten, inter, fe, ck = _key(cell)
    d = frame()
    sub = d[d[CONC_COL[ck]] <= n]
    for f in (extra_filter or "").split("+") if extra_filter else []:
        if f == "lodged2019":
            sub = sub[sub["lodgement_year"] >= 2019]
        elif f == "trading":
            sub = sub[~sub["sic_section"].isin(NON_TRADING)]
        elif f == "noip":
            sub = sub[~sub["at_ip_address"]]
        else:
            raise ValueError(f"unknown extra filter {f!r}")
    X, yv, dd = build_design(sub, y, use_intensity=inten, interact=inter,
                             sic_missing_category=sicm)
    if fe != "none":
        lev = dd[fe].astype("object").fillna("MISSING").astype(str)
        D = pd.get_dummies(lev, prefix=fe, drop_first=True).astype(float)
        D.index = X.index
        X = keep_varying(pd.concat([X, D], axis=1))
    out = {"n": int(len(dd)), "events": int(yv.sum()), "n_params": int(X.shape[1])}
    try:
        res = fit(X, yv)
        if not bool(res.converged):
            out["status"] = "not converged"
            _CACHE[k] = out
            return out
        g = dd[cluster_col].astype("category").cat.codes.to_numpy()
        rc = fit(X, yv, groups=g, start=res.params)
        ci = rc.conf_int()
        out["status"] = "ok"
        out["n_clusters"] = int(len(np.unique(g)))
        for b in ("A", "F"):
            nm = f"band_{b}"
            if nm in X.columns:
                out[b] = {
                    "or": float(np.exp(rc.params[nm])),
                    "p": float(rc.pvalues[nm]),
                    "p_iid": float(res.pvalues[nm]),
                    "ci_low": float(np.exp(ci.loc[nm, 0])),
                    "ci_high": float(np.exp(ci.loc[nm, 1])),
                }
        del res, rc, ci
    except Exception as e:                                        # noqa: BLE001
        out["status"] = f"failed: {type(e).__name__}: {e}"
    del X, yv, dd, sub
    gc.collect()
    _CACHE[k] = out
    return out


def band_or(cell, band: str, **kw):
    r = run(cell, **kw)
    if r.get("status") != "ok" or band not in r:
        return None
    return r[band]["or"]
