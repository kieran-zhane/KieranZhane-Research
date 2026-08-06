"""UK-M4 protocol-v2 model grid: refits the paper's own three families and emits
the FULL derived family x regime grid, plus the row-level material A5 and A6 need.

The training block, the feature map, the prior correction and the reservoir are
reused verbatim from `code/03_calibration_gse.py` so that what is attacked is the
paper as it stands. Everything added here is measurement, not a change of model.

Candidate spaces are derived at run time:
  families   <- keys of the fitted-model container, by reflection
  regimes    <- the panel's own regime column, plus the held-out control flag
  transitions<- sorted(set(zip(panel.from_state, panel.to_state)))
  states     <- STATE_NAMES imported from 01_extract_states.py
Nothing in a candidate space is typed out.
"""
from __future__ import annotations

import importlib.util
import time
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier

CODE = Path(__file__).resolve().parents[1]
PANEL = Path(
    "/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-"
    "MacBook-Air-Portfolio-Summer-2026-Research/"
    "a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/ukm4_parts_v3/panel.parquet")

# ---- constants reused verbatim from 03_calibration_gse.py ------------------ #
SEED = 0
F_KEEP = 0.08
CTRL_MOD = 5
RES_CAP = 1_500_000
NUMS = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
        "original_dti", "original_upb", "original_ltv",
        "original_interest_rate", "original_loan_term", "number_of_borrowers"]
COLS = ["loan_id", "from_state", "to_state", "duration", "loan_age",
        "regime"] + NUMS

# ---- logit binning: monotone in p, so AUC is preserved to bin resolution --- #
LOGIT_RES = 600.0           # bins per unit of logit  (0.0017 logit resolution)
LOGIT_LO, LOGIT_HI = -30.0, 15.0
NB = int((LOGIT_HI - LOGIT_LO) * LOGIT_RES) + 1


def state_names() -> list[str]:
    spec = importlib.util.spec_from_file_location(
        "_extract", CODE / "01_extract_states.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)          # module-level code is import-safe
    return list(mod.STATE_NAMES)


def loan_hash(s):
    return pd.util.hash_pandas_object(s, index=False).to_numpy() % np.uint64(CTRL_MOD)


def feats(df, med, mu, sd):
    X = df[NUMS].fillna(med).to_numpy(np.float64)
    X = np.hstack([X, df[["duration", "loan_age"]].to_numpy(np.float64)])
    for k in (1, 2, 3):
        X = np.hstack([X, (df["from_state"].to_numpy() == k).astype(np.float64)[:, None]])
    return (X - mu) / sd


def fit_families(verbose=True):
    """Verbatim reproduction of pass A + the three fits in 03_calibration_gse.py."""
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    pf = pq.ParquetFile(PANEL)
    train_parts, w_parts = [], []
    for batch in pf.iter_batches(batch_size=2_000_000, columns=COLS):
        d = batch.to_pandas()
        d = d[(d["regime"] == "calm_pre") & (d["to_state"] <= 5)]
        if not len(d):
            continue
        d = d[loan_hash(d["loan_id"]) != 0]
        cc = (d["from_state"] == 0) & (d["to_state"] == 0)
        keep = ~cc | (rng.random(len(d)) < F_KEEP)
        d = d[keep]
        w = np.where((d["from_state"] == 0) & (d["to_state"] == 0), 1.0 / F_KEEP, 1.0)
        train_parts.append(d)
        w_parts.append(w)
    train = pd.concat(train_parts, ignore_index=True)
    w_train = np.concatenate(w_parts)
    del train_parts, w_parts
    med = train[NUMS].median()
    Xt_raw = train[NUMS].fillna(med).to_numpy(np.float64)
    Xt_raw = np.hstack([Xt_raw, train[["duration", "loan_age"]].to_numpy(np.float64)])
    for k in (1, 2, 3):
        Xt_raw = np.hstack([Xt_raw,
                            (train["from_state"].to_numpy() == k).astype(np.float64)[:, None]])
    mu, sd = Xt_raw.mean(axis=0), Xt_raw.std(axis=0)
    sd[sd == 0] = 1.0
    Xt = (Xt_raw - mu) / sd
    yt = train["to_state"].to_numpy(np.int64)
    n_train = len(train)
    if verbose:
        print(f"[A] training rows {n_train:,} (weighted N {w_train.sum():,.0f}); "
              f"class counts {np.bincount(yt, minlength=6).tolist()}  "
              f"({time.time()-t0:.0f}s)", flush=True)
    del train, Xt_raw

    models = {}
    lr = LogisticRegression(max_iter=300, C=1.0)
    lr.fit(Xt, yt, sample_weight=w_train)
    models["mnl_hazard"] = lr
    if verbose:
        print(f"[fit] multinomial logistic done ({time.time()-t0:.0f}s)", flush=True)
    gbm = HistGradientBoostingClassifier(random_state=SEED, max_iter=200)
    gbm.fit(Xt, yt, sample_weight=w_train)
    models["gbm"] = gbm
    if verbose:
        print(f"[fit] gbm done ({time.time()-t0:.0f}s)", flush=True)
    mlp = MLPClassifier(hidden_layer_sizes=(64, 32), random_state=SEED, max_iter=40)
    mlp.fit(Xt, yt)
    models["mlp_hazard"] = mlp
    if verbose:
        print(f"[fit] mlp done ({time.time()-t0:.0f}s)", flush=True)
    return models, med, mu, sd, rng, n_train


def predict(model, name, X, from_state, prior_correct=True):
    """Verbatim from 03_calibration_gse.py, with the correction made switchable
    so A6(c) can measure whether it moves the neural AUC at all."""
    P = model.predict_proba(X)
    if name == "mlp_hazard" and prior_correct:
        m0 = from_state == 0
        if m0.any():
            P0 = P[m0].copy()
            P0[:, 0] = P0[:, 0] / F_KEEP
            P0 = P0 / P0.sum(axis=1, keepdims=True)
            P[m0] = P0
    return P


# --------------------------------------------------------------------------- #
# binned sufficient statistics: exact enough for AUC, ICI and the bootstrap    #
# --------------------------------------------------------------------------- #
def to_bin(p: np.ndarray) -> np.ndarray:
    p = np.clip(p.astype(np.float64), 1e-12, 1 - 1e-12)
    z = np.log(p / (1 - p))
    b = np.rint((np.clip(z, LOGIT_LO, LOGIT_HI) - LOGIT_LO) * LOGIT_RES)
    return b.astype(np.int64)


class Cell:
    __slots__ = ("pos", "neg", "sump", "n", "ev", "sum_p_all")

    def __init__(self):
        self.pos = np.zeros(NB, dtype=np.int32)
        self.neg = np.zeros(NB, dtype=np.int32)
        self.sump = np.zeros(NB, dtype=np.float64)
        self.n = 0
        self.ev = 0
        self.sum_p_all = 0.0

    def add(self, p, y):
        b = to_bin(p)
        yb = y.astype(bool)
        self.pos += np.bincount(b[yb], minlength=NB).astype(np.int32)
        self.neg += np.bincount(b[~yb], minlength=NB).astype(np.int32)
        self.sump += np.bincount(b, weights=p.astype(np.float64), minlength=NB)
        self.n += int(len(p))
        self.ev += int(yb.sum())
        self.sum_p_all += float(p.sum())

    def compact(self):
        nz = (self.pos + self.neg) > 0
        idx = np.flatnonzero(nz)
        cnt = (self.pos + self.neg)[idx]
        return idx, self.pos[idx], self.neg[idx], self.sump[idx] / cnt


def auc_binned(pos, neg) -> float | None:
    npos, nneg = int(pos.sum()), int(neg.sum())
    if npos == 0 or nneg == 0:
        return None
    cum_neg_below = np.concatenate([[0.0], np.cumsum(neg)[:-1]])
    num = float(np.sum(pos * (cum_neg_below + 0.5 * neg)))
    return num / (npos * nneg)


def ici_binned(rep_p, pos, neg) -> float | None:
    n = int(pos.sum() + neg.sum())
    if n < 100 or pos.sum() < 5:
        return None
    w = (pos + neg).astype(np.float64)
    yhat = pos / w
    iso = IsotonicRegression(y_min=0, y_max=1, out_of_bounds="clip")
    iso.fit(rep_p, yhat, sample_weight=w)
    return float(np.sum(w * np.abs(iso.predict(rep_p) - rep_p)) / w.sum())


def boot_auc_ci(pos, neg, B=200, seed=SEED):
    """Exact multinomial bootstrap over the (bin, label) contingency table."""
    npos, nneg = int(pos.sum()), int(neg.sum())
    if npos < 2 or nneg < 2:
        return (None, None, [])
    cnt = np.concatenate([pos, neg]).astype(np.float64)
    n = cnt.sum()
    prob = cnt / n
    k = len(pos)
    seeds = [seed + i for i in range(B)]
    vals = []
    for s in seeds:
        r = np.random.default_rng(s)
        draw = r.multinomial(int(n), prob)
        a = auc_binned(draw[:k], draw[k:])
        if a is not None:
            vals.append(a)
    if not vals:
        return (None, None, seeds)
    v = np.sort(np.array(vals))
    return (float(np.quantile(v, 0.025)), float(np.quantile(v, 0.975)), seeds)
