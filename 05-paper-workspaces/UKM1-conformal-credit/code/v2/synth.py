"""Synthetic constructions for the protocol-v2 positive controls.

Every generator produces a frame with the same column contract as the real
panel slice the attack code consumes: FEATURES + ``reg`` + ``date`` + ``y``,
so the attack functions run unchanged.

``generate_regime_panel`` from the shared library is used where the register
names it (A4). It exposes the covariate component (``shift_strength``) and the
macro-shock concept component (``crisis_logit_bump``) as independently
switchable arguments, so A4's two controls are constructible as registered.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import FEATURES, SEED, cp  # noqa: E402


def _draw(rng, n, d, lam, beta, b0, base_rate=0.07):
    """Draw a regime block. ``lam`` is the PRIME-DEFAULTER MIXTURE share: with
    probability ``lam`` a loan's default is drawn from a feature-independent
    constant hazard instead of the feature risk law, so its defaulters look like
    the general population ("prime-looking") and a calm-calibrated defaulter
    quantile stops covering them. ``lam = 0`` reproduces the calm law exactly and
    the base rate is held at ``base_rate`` for every ``lam``, so default-class
    coverage moves without the base rate moving."""
    X = rng.normal(loc=0.0, scale=1.0, size=(n, d))
    p_risk = 1.0 / (1.0 + np.exp(-(b0 + X @ beta)))
    p = (1.0 - lam) * p_risk + lam * base_rate
    y = (rng.random(n) < p).astype(int)
    return X, y, p


def _frame(X, y, reg, date):
    f = pd.DataFrame(X[:, :len(FEATURES)], columns=FEATURES)
    f["reg"] = reg
    f["date"] = date
    f["y"] = y
    return f


def calm_block(seed=SEED, n=200_000, base_rate=0.07, d=len(FEATURES)):
    """Calm source regime plus a fitted base model and its calm calibration."""
    rng = np.random.default_rng(seed)
    beta = np.zeros(d)
    beta[0], beta[1], beta[2] = 1.6, -1.1, 0.6
    b0 = float(np.log(base_rate / (1 - base_rate)))
    X, y, _ = _draw(rng, n, d, 0.0, beta, b0, base_rate)
    fr = _frame(X, y, "calm", 0)
    tr, ca, ctl = fr.iloc[:n // 2], fr.iloc[n // 2:int(0.75 * n)], fr.iloc[int(0.75 * n):]
    model = HistGradientBoostingClassifier(random_state=seed, max_iter=200).fit(
        tr[FEATURES], tr["y"])
    return {"beta": beta, "b0": b0, "d": d, "model": model,
            "train": tr, "calib": ca, "control": ctl, "rng": rng}


def p1(model, frame):
    return model.predict_proba(frame[FEATURES])[:, 1]


def tilted_regime(env, target_defcov, alpha=0.1, n=60_000, name="shift", date=1,
                  seed=SEED + 7, base_rate=0.07, lo=0.0, hi=1.0, iters=24):
    """Bisect the prime-defaulter mixture share so that default-class coverage
    under the calm per-class quantile lands on ``target_defcov`` by construction."""
    ca = env["calib"]
    s_cal = 1.0 - p1(env["model"], ca[ca["y"] == 1])
    q1 = cp.conformal_quantile(s_cal, alpha)

    def cov_at(t):
        rng = np.random.default_rng(seed)
        X, y, _ = _draw(rng, n, env["d"], t, env["beta"], env["b0"], base_rate)
        fr = _frame(X, y, name, date)
        dd = fr[fr["y"] == 1]
        if len(dd) < 50:
            return np.nan, fr
        return float(np.mean((1.0 - p1(env["model"], dd)) <= q1)), fr

    best = None
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        c, fr = cov_at(mid)
        best = (mid, c, fr)
        if c > target_defcov:      # coverage falls as the prime share grows
            lo = mid
        else:
            hi = mid
    return {"lam": best[0], "realised_defcov": best[1], "frame": best[2], "q1": q1}


def spill_panel(seed, share_easy, contaminant="hard", n_calm=200_000, n_crisis=60_000,
                base_rate=0.07, target_crisis_cov=0.779, target_ctrl_cov=0.910):
    """60-month spill construction for A3.

    A calm calibration whose defaulters are contaminated, in a known ``share``,
    by late defaults drawn from either the HIGH-nonconformity tail (the
    manuscript's asserted direction: the spill damps the measured collapse) or
    the LOW-nonconformity tail (the spill inflates the measured collapse).
    Tuned so the WITH-spill crisis and control default-class coverages sit on the
    printed 0.779 / 0.91, so the register's absolute thresholds apply.
    """
    env = calm_block(seed=seed, n=n_calm, base_rate=base_rate)
    model = env["model"]
    ca = env["calib"].copy()
    ctl = env["control"].copy()

    # spill-free calm defaulters and their nonconformity scores
    ca_def = ca[ca["y"] == 1].copy()
    s = 1.0 - p1(model, ca_def)
    n_sp = int(round(share_easy / (1 - share_easy) * len(ca_def)))
    lo_q, hi_q = np.quantile(s, [0.15, 0.85])
    rng = np.random.default_rng(seed + 3)
    pool = ca_def[s <= lo_q] if contaminant == "easy" else ca_def[s >= hi_q]
    take = pool.sample(n=n_sp, replace=True, random_state=seed + 4)
    ca_spill = pd.concat([ca, take], ignore_index=True)

    crisis = tilted_regime(env, target_crisis_cov, n=n_crisis, name="crisis",
                           date=1, seed=seed + 11)
    return {"env": env, "model": model, "calib_spillfree": ca,
            "calib_with_spill": ca_spill, "control": ctl,
            "crisis": crisis["frame"], "share": share_easy,
            "contaminant": contaminant, "n_spill": n_sp}


def heavy_or_tight_crisis(seed, kind, n=120_000, base_rate=0.07):
    """A6 controls: a crisis slice whose defaulter nonconformity distribution is
    heavy-tailed (a stable 0.9 quantile needs of order 20,000 loans) or tight
    (2,000 loans suffice, 1,000 do not)."""
    env = calm_block(seed=seed, n=80_000, base_rate=base_rate)
    rng = np.random.default_rng(seed + 21)
    d = env["d"]
    if kind == "heavy":
        scale = 4.0
        df_t = 1.5
    else:
        scale = 0.35
        df_t = 40.0
    X = rng.normal(size=(n, d))
    y = (rng.random(n) < base_rate).astype(int)
    # score-carrying feature: heavy or tight t-distributed latent for defaulters
    lat = rng.standard_t(df_t, size=n) * scale
    X[:, 0] = np.where(y == 1, lat, rng.normal(-2.0, 0.5, size=n))
    fr = _frame(X, y, "crisis", 1)
    fr["latent"] = X[:, 0]
    return {"env": env, "frame": fr, "kind": kind}
