"""UK-M4 headline analysis: transition-specific calibration by calendar regime.

Out-of-time design: three model families (multinomial logistic hazard, gradient
boosting, neural MLP hazard) fit ONLY on calm-era transitions (calendar months
<= 200612, regime 'calm_pre', training loans), then evaluated per calendar regime
(held-out calm control, gfc, post_gfc, covid, rate_shock, post) on the ten
informative transitions. Metrics per transition x regime x model: exact realised
frequency vs mean predicted probability, Wilson 95% CI, quantile-bin ECE, and the
Austin-style ICI (isotonic-smoothed |observed - predicted|), plus a pooled
confidence-ECE per regime (what pooling conceals is the paper's point).

States: 0 CURRENT, 1 DELINQ_EARLY, 2 DELINQ_SERIOUS, 3 FORB_MOD, 4 PREPAID,
5 CREDIT_EVENT; to_state 6 (OTHER_EXIT) rows are censoring and are excluded.
Leakage: features are origination covariates + current state + duration + age;
nothing forward-looking. Deterministic (SEED=0). Memory-bounded (two streamed
passes over the parquet; the majority current->current training cell is
downsampled at rate F_KEEP with weight 1/F_KEEP so probabilities stay calibrated;
the MLP, which cannot take sample weights, gets the equivalent prior correction
applied to its predicted current->current cell, renormalised).
"""
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.neural_network import MLPClassifier

PANEL = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/ukm4_parts_v3/panel.parquet")
OUT = Path(__file__).resolve().parent.parent / "results"
SEED = 0
F_KEEP = 0.08          # keep-rate for calm current->current training rows
CTRL_MOD = 5           # loan-hash % 5 == 0 -> held-out calm control
NUMS = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
        "original_dti", "original_upb", "original_ltv",
        "original_interest_rate", "original_loan_term", "number_of_borrowers"]
COLS = ["loan_id", "from_state", "to_state", "duration", "loan_age",
        "regime"] + NUMS
TRANSITIONS = [(0, 1), (0, 4), (0, 5), (1, 0), (1, 2),
               (2, 0), (2, 3), (2, 5), (3, 0), (3, 2)]
REGIMES = ["calm_control", "gfc", "post_gfc", "covid", "rate_shock", "post"]
RES_CAP = 1_500_000    # reservoir cap per (transition, regime) for ECE/ICI
t0 = time.time()
rng = np.random.default_rng(SEED)


def loan_hash(s):
    return pd.util.hash_pandas_object(s, index=False).to_numpy() % np.uint64(CTRL_MOD)


def feats(df, med, mu, sd):
    X = df[NUMS].fillna(med).to_numpy(np.float64)
    X = np.hstack([X, df[["duration", "loan_age"]].to_numpy(np.float64)])
    for k in (1, 2, 3):
        X = np.hstack([X, (df["from_state"].to_numpy() == k).astype(np.float64)[:, None]])
    return (X - mu) / sd


# ---------------- pass A: build the calm-era training set -------------------- #
pf = pq.ParquetFile(PANEL)
train_parts, w_parts = [], []
for batch in pf.iter_batches(batch_size=2_000_000, columns=COLS):
    d = batch.to_pandas()
    d = d[(d["regime"] == "calm_pre") & (d["to_state"] <= 5)]
    if not len(d):
        continue
    d = d[loan_hash(d["loan_id"]) != 0]                     # exclude control loans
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
    Xt_raw = np.hstack([Xt_raw, (train["from_state"].to_numpy() == k).astype(np.float64)[:, None]])
mu, sd = Xt_raw.mean(axis=0), Xt_raw.std(axis=0)
sd[sd == 0] = 1.0
Xt = (Xt_raw - mu) / sd
yt = train["to_state"].to_numpy(np.int64)
print(f"[A] training rows {len(train):,} (weighted N {w_train.sum():,.0f}); "
      f"class counts {np.bincount(yt, minlength=6).tolist()}  ({time.time()-t0:.0f}s)",
      flush=True)
del train, Xt_raw

# ---------------- fit the three families ------------------------------------ #
models = {}
lr = LogisticRegression(max_iter=300, C=1.0)
lr.fit(Xt, yt, sample_weight=w_train)
models["mnl_hazard"] = lr
print(f"[fit] multinomial logistic done ({time.time()-t0:.0f}s)", flush=True)
gbm = HistGradientBoostingClassifier(random_state=SEED, max_iter=200)
gbm.fit(Xt, yt, sample_weight=w_train)
models["gbm"] = gbm
print(f"[fit] gbm done ({time.time()-t0:.0f}s)", flush=True)
mlp = MLPClassifier(hidden_layer_sizes=(64, 32), random_state=SEED, max_iter=40)
mlp.fit(Xt, yt)                       # no weights; prior-corrected at predict
models["mlp_hazard"] = mlp
print(f"[fit] mlp done ({time.time()-t0:.0f}s)", flush=True)
del Xt, yt, w_train


def predict(model, name, X, from_state):
    P = model.predict_proba(X)
    if name == "mlp_hazard":          # prior correction for the downsampled cell
        m0 = from_state == 0
        if m0.any():
            P0 = P[m0].copy()
            P0[:, 0] = P0[:, 0] / F_KEEP
            P0 = P0 / P0.sum(axis=1, keepdims=True)
            P[m0] = P0
    return P


# ---------------- pass B: streamed per-regime evaluation --------------------- #
# Reservoir: adaptive Bernoulli, NOT first-come. The original first-come cap
# filled in parquet row-group order, which is origination-quarter ascending, so a
# capped cell was measured on the OLDEST vintages only (a referee-identified bias:
# the high-volume 0->1 cell was 8.4% of post-GFC rows from 25 of 107 vintages).
# Each cell now keeps rows with probability `rate` (starting at 1.0); when the
# buffer exceeds RES_CAP the retained rows are randomly halved and `rate` halves,
# which yields a uniform random sample of the cell in one streaming pass.
acc = {m: {r: {f"{f}->{t}": {"n": 0, "ev": 0, "sum_p": 0.0, "pp": [], "yy": [],
                             "rate": 1.0, "buf": 0}
              for f, t in TRANSITIONS} for r in REGIMES} for m in models}


def reservoir_add(a, p, y):
    """Uniform-random streaming subsample of one (transition, regime) cell."""
    if a["rate"] < 1.0:
        keep = rng.random(len(p)) < a["rate"]
        p, y = p[keep], y[keep]
    if len(p):
        a["pp"].append(p); a["yy"].append(y); a["buf"] += len(p)
    while a["buf"] > RES_CAP:                      # halve retained + future rate
        pp = np.concatenate(a["pp"]); yy = np.concatenate(a["yy"])
        m = rng.random(len(pp)) < 0.5
        a["pp"] = [pp[m]]; a["yy"] = [yy[m]]; a["buf"] = int(m.sum())
        a["rate"] *= 0.5


pool = {m: {r: {"conf": [], "hit": []} for r in REGIMES} for m in models}
for batch in pf.iter_batches(batch_size=2_000_000, columns=COLS):
    d = batch.to_pandas()
    d = d[d["to_state"] <= 5]
    grp = d["regime"].copy()
    calm = grp == "calm_pre"
    if calm.any():
        ctrl = calm & (loan_hash(d["loan_id"]) == 0)
        grp = grp.mask(calm, None)
        grp = grp.mask(ctrl, "calm_control")
    d = d.assign(_grp=grp)
    d = d[d["_grp"].notna()]
    if not len(d):
        continue
    X = feats(d, med, mu, sd)
    fs = d["from_state"].to_numpy()
    ts = d["to_state"].to_numpy()
    for mname, model in models.items():
        P = predict(model, mname, X, fs)
        conf = P.max(axis=1)
        hit = (P.argmax(axis=1) == ts)
        for r in d["_grp"].unique():
            mr = (d["_grp"] == r).to_numpy()
            sub = rng.random(mr.sum()) < 0.05
            pool[mname][r]["conf"].append(conf[mr][sub])
            pool[mname][r]["hit"].append(hit[mr][sub])
            for f, t in TRANSITIONS:
                mk = mr & (fs == f)
                if not mk.any():
                    continue
                p = P[mk, t]
                y = (ts[mk] == t)
                a = acc[mname][r][f"{f}->{t}"]
                a["n"] += int(mk.sum()); a["ev"] += int(y.sum())
                a["sum_p"] += float(p.sum())
                reservoir_add(a, p, y)
print(f"[B] streamed evaluation done ({time.time()-t0:.0f}s)", flush=True)


def wilson(ev, n):
    if n == 0:
        return (None, None)
    z, p = 1.96, ev / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))


def ece_q(p, y, bins=10):
    if len(p) < 50:
        return None
    qs = np.quantile(p, np.linspace(0, 1, bins + 1))
    idx = np.clip(np.searchsorted(qs, p, side="right") - 1, 0, bins - 1)
    e = 0.0
    for b in range(bins):
        m = idx == b
        if m.any():
            e += m.mean() * abs(y[m].mean() - p[m].mean())
    return float(e)


def ici(p, y):
    if len(p) < 100 or y.sum() < 5:
        return None
    iso = IsotonicRegression(y_min=0, y_max=1, out_of_bounds="clip").fit(p, y)
    return float(np.mean(np.abs(iso.predict(p) - p)))


out = {"seed": SEED, "f_keep": F_KEEP, "transitions": [f"{f}->{t}" for f, t in TRANSITIONS],
       "models": {}}
for mname in models:
    mres = {}
    for r in REGIMES:
        rres = {}
        pc = np.concatenate(pool[mname][r]["conf"]) if pool[mname][r]["conf"] else np.array([])
        ph = np.concatenate(pool[mname][r]["hit"]) if pool[mname][r]["hit"] else np.array([])
        rres["pooled_confidence_ece"] = ece_q(pc, ph.astype(float)) if len(pc) else None
        for key, a in acc[mname][r].items():
            if a["n"] == 0:
                continue
            p = np.concatenate(a["pp"]) if a["pp"] else np.array([])
            y = np.concatenate(a["yy"]).astype(float) if a["yy"] else np.array([])
            lo, hi = wilson(a["ev"], a["n"])
            ent = {"n": a["n"], "events": a["ev"], "freq": a["ev"] / a["n"],
                   "mean_pred": a["sum_p"] / a["n"], "wilson95": [lo, hi],
                   "ece": ece_q(p, y), "ici": ici(p, y),
                   "ici_sample_n": int(len(p)), "ici_sample_rate": a["rate"]}
            if len(p) and y.sum() >= 20 and (len(y) - y.sum()) >= 20:
                ent["auc"] = float(roc_auc_score(y, p))
            rres[key] = ent
        mres[r] = rres
    out["models"][mname] = mres

OUT.mkdir(exist_ok=True)
with open(OUT / "calibration_by_regime.json", "w") as f:
    json.dump(out, f, indent=1, default=float)

print("\n=== GBM: transition-specific calibration by regime (freq / mean_pred / ICI) ===")
g = out["models"]["gbm"]
hdr = "transition      " + "".join(f"{r:>26}" for r in REGIMES)
print(hdr)
for key in out["transitions"]:
    row = f"{key:14}"
    for r in REGIMES:
        e = g[r].get(key)
        row += ("      (none)              " if not e else
                f"  {e['freq']:.4f}/{e['mean_pred']:.4f}/" +
                (f"{e['ici']:.4f}" if e["ici"] is not None else "  -   "))
    print(row)
print("\n=== pooled confidence-ECE per regime (all models) ===")
for mname in models:
    print(f"  {mname:12}: " + "  ".join(
        f"{r}={out['models'][mname][r]['pooled_confidence_ece']:.4f}"
        if out['models'][mname][r]['pooled_confidence_ece'] is not None else f"{r}=-"
        for r in REGIMES))
print(f"\nDONE in {round(time.time()-t0, 1)}s -> results/calibration_by_regime.json",
      flush=True)
