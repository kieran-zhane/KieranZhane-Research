"""UK-11 protocol v2 reverification: shared machinery.

The estimator (`hdfe`, `n_fe_components`) is copied verbatim from
`code/05_redteam.py` so that what the attacks test is the paper as it stands.
`lsq_full_dummy` is an independent full-dummy least-squares estimator with
exact rank, used for the Part 4 pre-adjudication estimator check.

House rules: SEED = 0 unless an attack registers another seed, British
spelling, no em dashes or en dashes.
"""
import os

import numpy as np
import pandas as pd
from scipy import stats

SEED = 0
HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.abspath(os.path.join(HERE, "..", ".."))
PROC = os.path.join(WS, "data", "processed")
RAW = os.path.join(WS, "data", "raw")
RESULTS = os.path.join(WS, "results")
X = "cum_eco_per1000_lag_c"


# --------------------------------------------------------------------------
# Estimator, copied verbatim from code/05_redteam.py (Rev 4)
# --------------------------------------------------------------------------
def n_fe_components(codes):
    offsets, total = [], 0
    for inv in codes:
        offsets.append(total)
        total += int(inv.max() + 1)
    parent = np.arange(total)

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for i in range(len(codes[0])):
        first = codes[0][i] + offsets[0]
        for j in range(1, len(codes)):
            union(first, codes[j][i] + offsets[j])
    return len({find(v) for v in range(total)})


def hdfe(df, y, xs, fes, cluster="la_code", tol=1e-10, maxit=2000):
    d = df.dropna(subset=[y] + xs + fes + [cluster]).copy()
    cols = [y] + xs
    M = d[cols].astype(float).to_numpy().copy()
    groups = [d[f].astype(str).to_numpy() for f in fes]
    codes = []
    for g in groups:
        _, inv = np.unique(g, return_inverse=True)
        codes.append(inv)
    for _ in range(maxit):
        M0 = M.copy()
        for inv in codes:
            n_lv = inv.max() + 1
            for j in range(M.shape[1]):
                sums = np.bincount(inv, weights=M[:, j], minlength=n_lv)
                cnts = np.bincount(inv, minlength=n_lv)
                M[:, j] -= (sums / cnts)[inv]
        if np.max(np.abs(M - M0)) < tol:
            break
    yv = M[:, 0]
    Xm = M[:, 1:]
    XtX_inv = np.linalg.pinv(Xm.T @ Xm)
    beta = XtX_inv @ (Xm.T @ yv)
    u = yv - Xm @ beta
    n_comp = n_fe_components(codes)
    n_absorbed = sum(int(inv.max() + 1) for inv in codes) - n_comp
    N, k = Xm.shape
    K_total = k + n_absorbed
    cl = d[cluster].astype(str).to_numpy()
    _, cinv = np.unique(cl, return_inverse=True)
    G = cinv.max() + 1
    meat = np.zeros((k, k))
    for g in range(G):
        m = cinv == g
        Xg, ug = Xm[m], u[m]
        s = Xg.T @ ug
        meat += np.outer(s, s)
    c = (G / (G - 1)) * ((N - 1) / max(N - K_total, 1))
    V = XtX_inv @ meat @ XtX_inv * c
    se = np.sqrt(np.diag(V))
    tstat = beta / se
    pval = 2 * (1 - stats.t.cdf(np.abs(tstat), df=G - 1))
    tss = float(((yv - yv.mean()) ** 2).sum())
    out = {}
    for i, xn in enumerate(xs):
        out[xn] = {"coef": float(beta[i]), "se": float(se[i]),
                   "p": float(pval[i]), "n": int(N),
                   "r2_within": float(1 - (u ** 2).sum() / tss),
                   "n_clusters": int(G), "n_absorbed_params": int(n_absorbed),
                   "n_fe_components": int(n_comp)}
    return out


# --------------------------------------------------------------------------
# Independent estimator: full dummy design, exact rank, LA-clustered
# --------------------------------------------------------------------------
def lsq_full_dummy(df, y, xs, fes, cluster="la_code"):
    d = df.dropna(subset=[y] + xs + fes + [cluster]).copy()
    blocks = [d[xs].astype(float).to_numpy()]
    for j, f in enumerate(fes):
        g = d[f].astype(str).to_numpy()
        _, inv = np.unique(g, return_inverse=True)
        D = np.eye(inv.max() + 1)[inv]
        blocks.append(D if j == 0 else D[:, 1:])
    D = np.hstack(blocks)
    yv = d[y].astype(float).to_numpy()
    beta, *_ = np.linalg.lstsq(D, yv, rcond=None)
    rank = int(np.linalg.matrix_rank(D))
    u = yv - D @ beta
    XtX_inv = np.linalg.pinv(D.T @ D)
    cl = d[cluster].astype(str).to_numpy()
    _, cinv = np.unique(cl, return_inverse=True)
    G = cinv.max() + 1
    k = D.shape[1]
    meat = np.zeros((k, k))
    for g in range(G):
        m = cinv == g
        s = D[m].T @ u[m]
        meat += np.outer(s, s)
    N = len(yv)
    c = (G / (G - 1)) * ((N - 1) / max(N - rank, 1))
    V = XtX_inv @ meat @ XtX_inv * c
    se = np.sqrt(np.abs(np.diag(V)))
    out = {}
    for i, xn in enumerate(xs):
        t = beta[i] / se[i]
        out[xn] = {"coef": float(beta[i]), "se": float(se[i]),
                   "p": float(2 * (1 - stats.t.cdf(abs(t), df=G - 1))),
                   "n": int(N), "rank": rank, "n_clusters": int(G)}
    return out


# --------------------------------------------------------------------------
# Panels, built exactly as code/06_round2.py builds them
# --------------------------------------------------------------------------
def load_panel():
    return pd.read_csv(os.path.join(PROC, "analysis_panel.csv"))


def lilee_frame(panel=None):
    """LILEE metric panel 2019 to 2024 with the paper's control expansions."""
    panel = load_panel() if panel is None else panel
    lil = panel[(panel.year >= 2019) & (panel.year <= 2024)].copy()
    lil = lil[lil.metric == "LILEE"]
    lil[X] = lil["cum_eco_per1000_lag"] / 100
    d = lil.dropna(subset=["fp_rate", X, "region", "imd_avg_score",
                           "fp_rate_2019"]).copy()
    d["region_year"] = d["region"].astype(str) + "_" + d["year"].astype(str)
    for y_ in sorted(d.year.unique())[1:]:
        d[f"imd_x_{y_}"] = d["imd_avg_score"] * (d["year"] == y_)
        d[f"bfp_x_{y_}"] = d["fp_rate_2019"] * (d["year"] == y_)
    return d


def imd_x(d):
    return [c for c in d.columns if c.startswith("imd_x_")]


def bfp_x(d):
    return [c for c in d.columns if c.startswith("bfp_x_")]


def possessions_frame(panel=None):
    panel = load_panel() if panel is None else panel
    pos = panel[(panel.year >= 2019) & (panel.year <= 2025)].copy()
    pos[X] = pos["cum_eco_per1000_lag"] / 100
    pos["region_year"] = pos["region"].astype(str) + "_" + pos["year"].astype(str)
    return pos


def tenure_shares():
    """Census 2021 TS054 LA tenure shares, built as code/06_round2.py does."""
    ten = pd.read_csv(os.path.join(RAW, "ons_census2021_ts054_tenure_la.csv"))
    ten = ten[["GEOGRAPHY_CODE", "C2021_TENURE_9_NAME", "OBS_VALUE"]]
    tw = ten.pivot_table(index="GEOGRAPHY_CODE",
                         columns="C2021_TENURE_9_NAME",
                         values="OBS_VALUE", aggfunc="sum")
    for lab, col in [("private_rented_share", "Private rented"),
                     ("social_rented_share", "Social rented"),
                     ("owned_share", "Owned")]:
        tw[lab] = tw[col] / tw["Total: All households"]
    CODE_MAP = {"E08000038": "E08000016", "E08000039": "E08000019"}
    tw.index = [CODE_MAP.get(i, i) for i in tw.index]
    return tw.groupby(level=0).mean()


# --------------------------------------------------------------------------
# Fast absorption helpers, used by the Monte Carlo and the sweeps
# --------------------------------------------------------------------------
def codes_of(df, fes):
    return [np.unique(df[f].astype(str).to_numpy(), return_inverse=True)[1]
            for f in fes]


def absorb(M, codes, tol=1e-10, maxit=2000):
    for _ in range(maxit):
        M0 = M.copy()
        for inv in codes:
            n_lv = inv.max() + 1
            for j in range(M.shape[1]):
                sums = np.bincount(inv, weights=M[:, j], minlength=n_lv)
                cnts = np.bincount(inv, minlength=n_lv)
                M[:, j] -= (sums / cnts)[inv]
        if np.max(np.abs(M - M0)) < tol:
            break
    return M


def fast_hdfe(y, x, codes, ctrls, cluster_inv, n_absorbed):
    """Absorbed OLS with LA-clustered vcov, matching hdfe()'s dof rule.

    Used where the same design is estimated thousands of times. Verified
    against hdfe() in 00_estimator_check.py.
    """
    M = np.column_stack([y, x] if ctrls is None else [y, x, ctrls])
    M = absorb(M.astype(float).copy(), codes)
    yv, xv = M[:, 0], M[:, 1]
    if ctrls is not None and ctrls.shape[1] > 0:
        C = M[:, 2:]
        proj = np.linalg.pinv(C.T @ C) @ C.T
        yv = yv - C @ (proj @ yv)
        xv = xv - C @ (proj @ xv)
    denom = float(xv @ xv)
    if denom <= 0:
        return None
    b = float((xv @ yv) / denom)
    u = yv - b * xv
    G = int(cluster_inv.max() + 1)
    N = len(yv)
    k = 1 if ctrls is None else 1 + ctrls.shape[1]
    K_total = k + n_absorbed
    meat = 0.0
    for g in range(G):
        m = cluster_inv == g
        s = float(xv[m] @ u[m])
        meat += s * s
    c = (G / (G - 1)) * ((N - 1) / max(N - K_total, 1))
    var = meat / (denom ** 2) * c
    se = float(np.sqrt(var))
    t = b / se if se > 0 else np.nan
    p = float(2 * (1 - stats.t.cdf(abs(t), df=G - 1)))
    return {"coef": b, "se": se, "p": p, "n": int(N), "n_clusters": G}
