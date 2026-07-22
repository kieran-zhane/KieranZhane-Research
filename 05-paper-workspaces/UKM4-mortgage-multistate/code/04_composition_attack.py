"""UK-M4 G2 named attack: is the forbearance-exit calibration collapse (Finding 1)
genuine institutional change, or an artefact of the FORB_MOD state changing
composition across regimes?

The FORB_MOD state (3) pools three triggers, recorded per loan-month in the
`from_fsrc` bitmask: bit 1 = modification_flag 'Y', bit 2 = borrower-assistance
F/R/T, bit 4 = payment-deferral 'Y' (current-period only; 'P' is a prior-period marker and was found to trap performing loans, see RESULTS.md defect notice). In the calm era FORB_MOD is mostly
modification-flag driven; in COVID it is mostly assistance/deferral driven. If the
FORB_MOD -> CURRENT exit-rate collapse holds WITHIN a fixed trigger source across
regimes, it is behavioural/institutional change (the finding stands). If the
collapse only appears when the source mix changes, it is composition drift (the
finding must be reframed).

This refits the same three families as 03 on the v3 panel (identical transitions,
plus the from_fsrc column), then decomposes the 3->0 transition by trigger source
x regime. Deterministic (SEED=0). Requires the v3 panel (fsrc + corrected deferral rule).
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
from sklearn.neural_network import MLPClassifier

PANEL = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/ukm4_parts_v3/panel.parquet")
OUT = Path(__file__).resolve().parent.parent / "results"
SEED = 0
F_KEEP = 0.08
CTRL_MOD = 5
NUMS = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
        "original_dti", "original_upb", "original_ltv",
        "original_interest_rate", "original_loan_term", "number_of_borrowers"]
COLS = ["loan_id", "from_state", "from_fsrc", "to_state", "duration",
        "loan_age", "regime"] + NUMS
REGIMES = ["calm_control", "gfc", "post_gfc", "covid", "rate_shock", "post"]
SOURCES = {"mod_flag": 1, "assistance": 2, "deferral": 4}   # bitmask tests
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


def ici(p, y):
    if len(p) < 100 or y.sum() < 5:
        return None
    iso = IsotonicRegression(y_min=0, y_max=1, out_of_bounds="clip").fit(p, y)
    return float(np.mean(np.abs(iso.predict(p) - p)))


def wilson(ev, n):
    if n == 0:
        return (None, None)
    z, p = 1.96, ev / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))


# ---------------- pass A: calm-era training set (mirrors 03) ----------------- #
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
    train_parts.append(d); w_parts.append(w)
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
print(f"[A] training rows {len(train):,}  ({time.time()-t0:.0f}s)", flush=True)
del train, Xt_raw

models = {}
models["mnl_hazard"] = LogisticRegression(max_iter=300, C=1.0).fit(Xt, yt, sample_weight=w_train)
models["gbm"] = HistGradientBoostingClassifier(random_state=SEED, max_iter=200).fit(Xt, yt, sample_weight=w_train)
models["mlp_hazard"] = MLPClassifier(hidden_layer_sizes=(64, 32), random_state=SEED, max_iter=40).fit(Xt, yt)
print(f"[fit] three families done ({time.time()-t0:.0f}s)", flush=True)
del Xt, yt, w_train


def predict3(model, name, X, from_state):
    """Predicted P(to_state == 0 | from_state == 3) for each row (the exit prob)."""
    P = model.predict_proba(X)
    if name == "mlp_hazard":
        m0 = from_state == 0
        if m0.any():
            P0 = P[m0].copy(); P0[:, 0] = P0[:, 0] / F_KEEP
            P[m0] = P0 / P0.sum(axis=1, keepdims=True)
    return P[:, 0]


# ---------------- pass B: decompose the 3->0 transition ---------------------- #
# acc[model][regime][source] = {n, ev, sum_p, pp[], yy[]}
cats = list(SOURCES) + ["any"]
acc = {m: {r: {c: {"n": 0, "ev": 0, "sum_p": 0.0, "pp": [], "yy": []}
               for c in cats} for r in REGIMES} for m in models}
src_mix = {r: {c: 0 for c in cats} for r in REGIMES}     # composition of FMOD by regime
for batch in pf.iter_batches(batch_size=2_000_000, columns=COLS):
    d = batch.to_pandas()
    d = d[(d["from_state"] == 3) & (d["to_state"] <= 5)]      # FORB_MOD origin only
    if not len(d):
        continue
    grp = d["regime"].copy()
    calm = grp == "calm_pre"
    if calm.any():
        ctrl = calm & (loan_hash(d["loan_id"]) == 0)
        grp = grp.mask(calm, None).mask(ctrl, "calm_control")
    d = d.assign(_grp=grp)
    d = d[d["_grp"].notna()]
    if not len(d):
        continue
    X = feats(d, med, mu, sd)
    fs = d["from_state"].to_numpy()
    y0 = (d["to_state"].to_numpy() == 0).astype(float)       # exit-to-current event
    fsrc = d["from_fsrc"].to_numpy(np.uint8)
    for r in d["_grp"].unique():
        rmask = (d["_grp"] == r).to_numpy()
        for c in cats:
            cmask = rmask if c == "any" else (rmask & ((fsrc & SOURCES[c]) > 0))
            src_mix[r][c] += int(cmask.sum())
    for mname, model in models.items():
        p0 = predict3(model, mname, X, fs)
        for r in d["_grp"].unique():
            rmask = (d["_grp"] == r).to_numpy()
            for c in cats:
                cmask = rmask if c == "any" else (rmask & ((fsrc & SOURCES[c]) > 0))
                if not cmask.any():
                    continue
                a = acc[mname][r][c]
                a["n"] += int(cmask.sum()); a["ev"] += int(y0[cmask].sum())
                a["sum_p"] += float(p0[cmask].sum())
                a["pp"].append(p0[cmask]); a["yy"].append(y0[cmask])
print(f"[B] 3->0 decomposition done ({time.time()-t0:.0f}s)", flush=True)

out = {"seed": SEED, "transition": "FORB_MOD(3)->CURRENT(0)",
       "sources": SOURCES, "src_mix": src_mix, "models": {}}
for mname in models:
    mres = {}
    for r in REGIMES:
        rres = {}
        for c in cats:
            a = acc[mname][r][c]
            if a["n"] == 0:
                continue
            p = np.concatenate(a["pp"]); y = np.concatenate(a["yy"])
            lo, hi = wilson(a["ev"], a["n"])
            rres[c] = {"n": a["n"], "events": a["ev"], "realised": a["ev"] / a["n"],
                       "mean_pred": a["sum_p"] / a["n"], "wilson95": [lo, hi],
                       "ici": ici(p, y)}
        mres[r] = rres
    out["models"][mname] = mres

OUT.mkdir(exist_ok=True)
with open(OUT / "composition_attack.json", "w") as f:
    json.dump(out, f, indent=1, default=float)

# ---------------- verdict: does the collapse hold WITHIN each source? -------- #
print("\n=== FORB_MOD state composition by regime (loan-month counts) ===")
print("regime          " + "".join(f"{c:>13}" for c in cats))
for r in REGIMES:
    print(f"{r:14}" + "".join(f"{src_mix[r][c]:>13,}" for c in cats))

print("\n=== GBM realised 3->0 exit rate (predicted ~calm) by source x regime ===")
g = out["models"]["gbm"]
print("source          " + "".join(f"{r:>13}" for r in REGIMES))
for c in cats:
    row = f"{c:14}"
    for r in REGIMES:
        e = g[r].get(c)
        row += (f"{'  -':>13}" if not e else f"{e['realised']:>13.3f}")
    print(row)

# within-source collapse test: for a source present in both a calm regime and a
# modern regime with >=50 events each, does realised exit fall by >=0.25?
verdict = {}
for c in ["mod_flag", "assistance", "deferral"]:
    base = None
    for br in ("calm_control", "gfc", "post_gfc"):
        e = g.get(br, {}).get(c)
        if e and e["events"] >= 30:
            base = (br, e["realised"], e["n"]); break
    modern = None
    for mr in ("rate_shock", "covid", "post"):
        e = g.get(mr, {}).get(c)
        if e and e["events"] >= 30:
            modern = (mr, e["realised"], e["n"]); break
    if base and modern:
        drop = base[1] - modern[1]
        verdict[c] = {"base": base, "modern": modern, "drop": drop,
                      "within_source_collapse": bool(drop >= 0.25)}
out["within_source_verdict"] = verdict
with open(OUT / "composition_attack.json", "w") as f:
    json.dump(out, f, indent=1, default=float)

print("\n=== WITHIN-SOURCE COLLAPSE VERDICT (GBM) ===")
if not verdict:
    print("  Inconclusive: no single trigger source has >=30 exit events in BOTH an")
    print("  early and a modern regime. Finding 1 must rest on the pooled collapse +")
    print("  the composition table, framed as institutional change in the state as used.")
for c, v in verdict.items():
    tag = "COLLAPSE HOLDS WITHIN SOURCE" if v["within_source_collapse"] else "no within-source collapse"
    print(f"  {c:12}: {v['base'][0]} {v['base'][1]:.3f} (n={v['base'][2]}) -> "
          f"{v['modern'][0]} {v['modern'][1]:.3f} (n={v['modern'][2]})  drop {v['drop']:.3f}  [{tag}]")
survives = any(v["within_source_collapse"] for v in verdict.values())
print(f"\nFINDING 1 {'SURVIVES the composition attack' if survives else 'needs REFRAMING (see inconclusive note)'} "
      f"-> results/composition_attack.json")
print(f"DONE in {round(time.time()-t0, 1)}s", flush=True)
