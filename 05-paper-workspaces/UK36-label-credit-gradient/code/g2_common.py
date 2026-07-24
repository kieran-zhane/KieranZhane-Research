# UK36 shared G2 estimator and meta-analysis helpers, imported by
# 06_g2_panels_headline.py and 07_g2_attack.py so every rung of the ladder
# runs the identical estimator. SEED=0; nothing stochastic in here.

import re
import unicodedata

import numpy as np
import pandas as pd
import statsmodels.api as sm


def norm(s):
    s = unicodedata.normalize("NFKD", str(s))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", s.lower())


def poisson_gradient(df, y, offset, expo, controls, cluster, year_col="year"):
    """Poisson QMLE of y on expo (share in [0,1], entered in units of 10pp)
    with year FE, log-offset and cluster-robust SEs."""
    d = df.dropna(subset=[y, offset, expo] + controls).copy()
    d = d[d[offset] > 0]
    X = pd.get_dummies(d[year_col].astype(str), prefix="yr", drop_first=True, dtype=float)
    for c in controls:
        X[c] = d[c].astype(float)
    X.insert(0, "expo10", d[expo].astype(float) * 10.0)
    X = sm.add_constant(X)
    model = sm.GLM(d[y].astype(float), X, family=sm.families.Poisson(),
                   offset=np.log(d[offset].astype(float)))
    r = model.fit(cov_type="cluster", cov_kwds={"groups": d[cluster]})
    b, se = float(r.params["expo10"]), float(r.bse["expo10"])
    return {"beta_per10pp": b, "se": se,
            "rate_ratio_per10pp": float(np.exp(b)),
            "ci95": [float(np.exp(b - 1.96 * se)), float(np.exp(b + 1.96 * se))],
            "p": float(r.pvalues["expo10"]),
            "mde_rr_80pct": float(np.exp(2.8 * se)),
            "n_obs": int(len(d)), "n_areas": int(d[cluster].nunique()),
            "controls": list(controls)}


def meta(results):
    """Inverse-variance fixed-effect and DerSimonian-Laird random-effects pool
    of per-country log rate ratios (a replication table, never a pooled
    regression)."""
    b = np.array([r["beta_per10pp"] for r in results])
    v = np.array([r["se"] ** 2 for r in results])
    w = 1 / v
    b_fe = float((w * b).sum() / w.sum())
    se_fe = float(np.sqrt(1 / w.sum()))
    q = float((w * (b - b_fe) ** 2).sum())
    k = len(b)
    tau2 = max(0.0, (q - (k - 1)) / (w.sum() - (w ** 2).sum() / w.sum()))
    wr = 1 / (v + tau2)
    b_re = float((wr * b).sum() / wr.sum())
    se_re = float(np.sqrt(1 / wr.sum()))
    i2 = max(0.0, (q - (k - 1)) / q) if q > 0 else 0.0
    return {
        "k": k, "Q": q, "I2": round(i2, 3), "tau2": tau2,
        "fixed": {"beta": b_fe, "se": se_fe, "RR": float(np.exp(b_fe)),
                  "ci95": [float(np.exp(b_fe - 1.96 * se_fe)),
                           float(np.exp(b_fe + 1.96 * se_fe))]},
        "random": {"beta": b_re, "se": se_re, "RR": float(np.exp(b_re)),
                   "ci95": [float(np.exp(b_re - 1.96 * se_re)),
                            float(np.exp(b_re + 1.96 * se_re))]},
    }
