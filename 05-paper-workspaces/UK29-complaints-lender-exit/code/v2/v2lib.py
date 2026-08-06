"""UK29 protocol-v2 reverification: shared fast machinery.

Fast Newton logit with firm-clustered sandwich standard errors matching the
statsmodels cov_type='cluster' convention used by the paper's own pipeline
(code/02_headline.py, code/03_attack.py, code/9x_redteam_fixes.py), plus the
panel loader, the event/control construction copied from the paper, and the
synthetic-panel generators the attack register's positive controls require.

Deterministic, SEED=0, Python only, no pip installs.
"""

import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
sys.path.insert(0, CODE)

import uk29lib as L  # noqa: E402

SEED = 0
PROCESSED = L.PROCESSED
RESULTS = L.RESULTS
WS = L.WS_ROOT


# --------------------------------------------------------------- fast logit


def sigmoid(eta):
    return 1.0 / (1.0 + np.exp(-np.clip(eta, -30, 30)))


def newton_logit(X, y, maxiter=80, tol=1e-10):
    b = np.zeros(X.shape[1])
    for _ in range(maxiter):
        pr = sigmoid(X @ b)
        W = pr * (1 - pr)
        g = X.T @ (y - pr)
        H = (X * W[:, None]).T @ X
        try:
            delta = np.linalg.solve(H, g)
        except np.linalg.LinAlgError:
            return b, False
        b = b + delta
        if not np.all(np.isfinite(b)):
            return b, False
        if np.max(np.abs(delta)) < tol:
            return b, True
    return b, True


def cluster_se(X, y, b, gcodes, ngroups):
    """Firm-clustered sandwich SEs, statsmodels convention:
    correction = (n-1)/(n-k) * G/(G-1)."""
    n, k = X.shape
    pr = sigmoid(X @ b)
    W = pr * (1 - pr)
    A = (X * W[:, None]).T @ X
    try:
        Ainv = np.linalg.inv(A)
    except np.linalg.LinAlgError:
        return np.full(k, np.nan)
    u = X * (y - pr)[:, None]
    Ug = np.zeros((ngroups, k))
    np.add.at(Ug, gcodes, u)
    B = Ug.T @ Ug
    corr = (n - 1.0) / (n - k) * ngroups / (ngroups - 1.0)
    V = Ainv @ B @ Ainv * corr
    d = np.diag(V)
    return np.sqrt(np.where(d > 0, d, np.nan))


def fit_or(X, y, gcodes, ngroups, col=1):
    """Return (odds ratio, ci_lo, ci_hi, beta, se, converged)."""
    b, conv = newton_logit(X, y)
    se = cluster_se(X, y, b, gcodes, ngroups)
    beta, s = float(b[col]), float(se[col])
    if not np.isfinite(beta):
        return np.nan, np.nan, np.nan, np.nan, np.nan, False
    lo = float(np.exp(beta - 1.959963985 * s)) if np.isfinite(s) else np.nan
    hi = float(np.exp(beta + 1.959963985 * s)) if np.isfinite(s) else np.nan
    return float(np.exp(beta)), lo, hi, beta, s, conv


def firth_logit(X, y, maxiter=200, tol=1e-10):
    """Firth penalised logit, same implementation as 9x_redteam_fixes.py."""
    b = np.zeros(X.shape[1])
    XtWX = None
    for _ in range(maxiter):
        pr = sigmoid(X @ b)
        W = pr * (1 - pr)
        XtWX = (X * W[:, None]).T @ X
        try:
            Inv = np.linalg.inv(XtWX)
        except np.linalg.LinAlgError:
            return b, np.full(X.shape[1], np.nan)
        h = np.einsum("ij,jk,ik->i", X, Inv, X) * W
        U = X.T @ (y - pr + h * (0.5 - pr))
        delta = Inv @ U
        b = b + delta
        if np.max(np.abs(delta)) < tol:
            break
    se = np.sqrt(np.diag(np.linalg.inv(XtWX)))
    return b, se


# ---------------------------------------------------------------- the panel


def load_panel():
    return pd.read_csv(os.path.join(PROCESSED, "cc_panel.csv"))


def load_fos():
    return pd.read_csv(os.path.join(PROCESSED, "fos_panel.csv"))


def build_events(cc):
    """Events, exiter rows and post-onset rows exactly as the paper builds
    them (02_headline.py / 03_attack.py / 9x_redteam_fixes.py agree)."""
    events, exiter_rows, post_onset = {}, set(), []
    lower = cc["firm_name"].str.lower()
    for key, (label, exit_year, aliases) in L.FAILED_LENDERS.items():
        sub = cc[L.alias_mask(lower, aliases)]
        if not len(sub):
            continue
        exiter_rows |= set(sub.index)
        pre = sub[sub["end_year"] < exit_year].sort_values("pidx")
        post = sub[sub["end_year"] >= exit_year]
        post_onset.extend(post.index.tolist())
        if len(pre):
            events[key] = {"label": label, "exit_year": exit_year,
                           "pre_indices": [int(i) for i in pre.index]}
    return events, exiter_rows, post_onset


def controls_frame(cc, exiter_rows):
    c = cc.drop(index=sorted(exiter_rows)).copy()
    return c[c["z"].notna()]


def gcodes_of(series):
    codes, uniq = pd.factorize(series.astype(str))
    return codes, len(uniq)


def cc_frame(cc, controls, case_idx, xcols=("z",)):
    """Case-control frame: cases at the given rows, controls the never-exiter
    rows. Mirrors 03_attack.py fit_case_control."""
    cases = cc.loc[sorted(case_idx)].copy()
    cases["event"] = 1
    ctl = controls.copy()
    ctl["event"] = 0
    df = pd.concat([cases, ctl]).dropna(subset=list(xcols))
    return df


def design(df, xcols):
    X = np.column_stack([np.ones(len(df))]
                        + [df[c].to_numpy(float) for c in xcols])
    y = df["event"].to_numpy(float)
    g, ng = gcodes_of(df["nk"])
    return X, y, g, ng


# ------------------------------------------------------- synthetic panels


def synth_labels(cc_z, rng, beta_log_or, n_events=12, event_periods=None,
                 zcol="z", offset=-6.0):
    """Draw n_events within-period events from logit = offset + beta * z,
    one per event period, on the real row and period structure."""
    idx = []
    for t in event_periods:
        g = cc_z.index[cc_z["period"] == t].to_numpy()
        if not len(g):
            continue
        eta = offset + beta_log_or * cc_z.loc[g, zcol].to_numpy(float)
        w = sigmoid(eta)
        w = w / w.sum()
        pick = rng.choice(g, p=w)
        while pick in idx:
            pick = rng.choice(g, p=w)
        idx.append(int(pick))
    return idx
