"""UK-19 protocol v2 shared machinery.

The estimator functions below are verbatim copies of the paper's own
code/04_attack.py and code/06_redteam_fixes.py implementations. They are copied
rather than imported because those scripts run their whole analysis at import
time. Any change to behaviour would be a change to the paper under test, so the
bodies are not edited.

Deterministic. SEED = 0.
"""

import os
import re
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
BASE = os.path.dirname(CODE)
INTERIM = os.path.join(BASE, "data", "interim")
RESULTS = os.path.join(BASE, "results")
SEED = 0

sys.path.insert(0, CODE)
from common import EXP_LABELS, EXP_TOP, NACE_LABELS  # noqa: E402


def load_panel():
    p = pd.read_parquet(os.path.join(INTERIM, "panel.parquet"))
    p = p[(p.s2_share >= 0) & (p.s2_share <= 1)].reset_index(drop=True)
    return p


def control_blocks(p):
    """The paper's control blocks, built exactly as 04_attack.py builds them."""
    DILUTION = ["w_dilutive"]
    EXPMIX = [f"w_{EXP_LABELS[c]}" for c in EXP_TOP if c != "401"] + \
             ["sme_of_nfc", "cre_of_nfc", "rre_of_hh", "cons_of_hh"]
    NACEMIX = [f"ns_{v}" for v in NACE_LABELS.values() if v != "S_other"] + ["nace_hhi"]
    CTRYMIX = [c for c in p.columns if c.startswith("cw_")] + ["ctry_hhi", "ctry_top1_share"]
    STRUCT = ["irb_share", "log_assets"]
    MIX = DILUTION + EXPMIX + NACEMIX + CTRYMIX + STRUCT
    QUALITY = ["npl_ratio", "pd3090_share", "np_stage3_of_np", "forb_share", "np_coverage"]
    return MIX, QUALITY


# --------------------------------------------------------------- verbatim core
def build_design(df, control_cols, extra_dummies=None):
    X = [np.ones((len(df), 1))]
    X.append(pd.get_dummies(df["Period"], drop_first=True).astype(float).to_numpy())
    if extra_dummies:
        for col in extra_dummies:
            X.append(pd.get_dummies(df[col], drop_first=True).astype(float).to_numpy())
    for c in control_cols:
        v = df[c].to_numpy(float)
        miss = ~np.isfinite(v)
        if miss.all():
            continue
        med = float(np.nanmedian(v[np.isfinite(v)]))
        X.append(np.where(miss, med, v)[:, None])
        if miss.any():
            X.append(miss.astype(float)[:, None])
    return np.hstack(X)


def residualise(df, ycol, control_cols, extra_dummies=None, fast=True):
    """As 04_attack.residualise. With fast=True the gelsd driver of
    np.linalg.lstsq is replaced by gelsy, which returns the same least-squares
    projection (OLS residuals are unique even when the design is rank
    deficient) but much faster. Equality is verified in 00_grid.py."""
    y = df[ycol].to_numpy(float)
    X = build_design(df, control_cols, extra_dummies)
    if fast:
        import scipy.linalg as sla
        beta = sla.lstsq(X, y, lapack_driver="gelsy")[0]
    else:
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    rank = int(np.linalg.matrix_rank(X))
    r2 = 1.0 - float(resid @ resid) / float(((y - y.mean()) ** 2).sum())
    return resid, rank, r2


def variance_components(groups, resid, k_firststage, min_obs=4):
    d = pd.DataFrame({"g": groups, "r": resid})
    cnt = d.groupby("g")["r"].transform("size")
    d = d[cnt >= min_obs]
    n = d["g"].nunique()
    N = len(d)
    if n < 2 or N < 3:
        return {"n_banks": int(n), "n_obs": int(N), "sigma2_mu": float("nan"),
                "sigma2_eps": float("nan"), "sd_mu_pp": float("nan"),
                "sd_eps_pp": float("nan"), "style_share": float("nan"),
                "F_no_bank_effect": float("nan"), "F_p_value": float("nan"),
                "df_between": 0, "df_within": 0}
    gm = d.groupby("g")["r"].mean()
    T = d.groupby("g")["r"].size()
    grand = float(d["r"].mean())
    ssw = float(((d["r"] - d["g"].map(gm)) ** 2).sum())
    ssb = float((T * (gm - grand) ** 2).sum())
    df_w = max(N - n - max(k_firststage - 1, 0), 1)
    df_b = max(n - 1, 1)
    s2e = ssw / df_w
    T0 = (N - float((T ** 2).sum()) / N) / df_b
    s2mu = max((ssb / df_b - s2e) / T0, 0.0)
    fstat = (ssb / df_b) / s2e if s2e > 0 else float("nan")
    fp = float(stats.f.sf(fstat, df_b, df_w)) if np.isfinite(fstat) else float("nan")
    return {"n_banks": int(n), "n_obs": int(N), "sigma2_mu": s2mu, "sigma2_eps": s2e,
            "sd_mu_pp": float(100 * np.sqrt(s2mu)), "sd_eps_pp": float(100 * np.sqrt(s2e)),
            "style_share": s2mu / (s2mu + s2e) if (s2mu + s2e) > 0 else float("nan"),
            "F_no_bank_effect": float(fstat), "F_p_value": fp,
            "df_between": int(df_b), "df_within": int(df_w)}


def corr_of_bank_means(lei_h1, r_h1, lei_h2, r_h2, min_q=3):
    a = pd.DataFrame({"g": lei_h1, "r": r_h1}).groupby("g")["r"].agg(["mean", "size"])
    b = pd.DataFrame({"g": lei_h2, "r": r_h2}).groupby("g")["r"].agg(["mean", "size"])
    j = a.join(b, lsuffix="_h1", rsuffix="_h2", how="inner")
    j = j[(j["size_h1"] >= min_q) & (j["size_h2"] >= min_q)]
    if len(j) < 4:
        return {"n_banks": int(len(j)), "pearson_r": float("nan"), "pearson_p": float("nan"),
                "spearman_rho": float("nan")}
    x, y = j["mean_h1"].to_numpy(), j["mean_h2"].to_numpy()
    pe = stats.pearsonr(x, y)
    sp = stats.spearmanr(x, y)
    return {"n_banks": int(len(j)), "pearson_r": float(pe[0]), "pearson_p": float(pe[1]),
            "spearman_rho": float(sp[0])}


# ---- fixed-layout design (verbatim from 06_redteam_fixes.py) so a fit sample
# ---- and an apply sample can share one coefficient vector
def control_spec(df_full, controls):
    spec = []
    for c in controls:
        v = df_full[c].to_numpy(float)
        miss = ~np.isfinite(v)
        if miss.all():
            continue
        spec.append((c, bool(miss.any())))
    return spec


def fit_medians(df_fit, spec):
    med = {}
    for c, _ in spec:
        v = df_fit[c].to_numpy(float)
        ok = np.isfinite(v)
        med[c] = float(np.nanmedian(v[ok])) if ok.any() else 0.0
    return med


def blocks(df, spec, period_levels, extra_levels, medians):
    nui = [np.ones((len(df), 1))]
    per = df["Period"].to_numpy()
    for lev in period_levels[1:]:
        nui.append((per == lev).astype(float)[:, None])
    for col, levels in (extra_levels or {}).items():
        vals = df[col].to_numpy()
        for lev in levels[1:]:
            nui.append((vals == lev).astype(float)[:, None])
    ctl = []
    for c, has_miss in spec:
        v = df[c].to_numpy(float)
        miss = ~np.isfinite(v)
        ctl.append(np.where(miss, medians[c], v)[:, None])
        if has_miss:
            ctl.append(miss.astype(float)[:, None])
    N = np.hstack(nui)
    C = np.hstack(ctl) if ctl else np.zeros((len(df), 0))
    return N, C


def fit_half(df, ycol, controls, extra_dummies, full_panel):
    import scipy.linalg as sla
    spec = control_spec(full_panel, controls)
    levels = sorted(df["Period"].unique())
    extra_levels = ({col: sorted(full_panel[col].astype(str).unique())
                     for col in extra_dummies} if extra_dummies else None)
    d = df.copy()
    if extra_dummies:
        for col in extra_dummies:
            d[col] = d[col].astype(str)
    med = fit_medians(d, spec)
    N, C = blocks(d, spec, levels, extra_levels, med)
    X = np.hstack([N, C])
    y = d[ycol].to_numpy(float)
    beta = sla.lstsq(X, y, lapack_driver="gelsy")[0]
    r = y - X @ beta
    k_ctl = C.shape[1]
    beta_ctl = beta[X.shape[1] - k_ctl:] if k_ctl else np.zeros(0)
    return r, beta_ctl, spec, med, extra_levels, int(np.linalg.matrix_rank(X))


# -------------------------------------------------------- derived candidate D3
def discover_tail_fractions(code_dir):
    """Tail fractions appearing in trimming or winsorising calls in code/*.py."""
    pat_q = re.compile(r"quantile\(\s*\[?\s*([01]?\.\d+)")
    found = set()
    for fn in sorted(os.listdir(code_dir)):
        if not fn.endswith(".py"):
            continue
        with open(os.path.join(code_dir, fn)) as f:
            src = f.read().splitlines()
        for i, line in enumerate(src):
            window = " ".join(src[max(0, i - 1):i + 2])
            if ("clip(" in window or ".between(" in window) and "quantile(" in line:
                for m in pat_q.finditer(line):
                    v = float(m.group(1))
                    found.add(min(v, 1.0 - v))
    found.add(0.0)
    return sorted(found)
