"""UK-M1 multi-crisis extension: label-conditional (default-class) conformal coverage
across EVERY regime boundary, at a parametrised fixed horizon so COVID / rate-shock
(not observable at 60m) come in at 36m.

Model + per-class conformal thresholds calibrated on pre-GFC calm; tested out-of-time
on each later regime. Headline metric = default-class coverage (the class regulators
care about). Also reports base default rate / AUC / ECE per regime to show the DIRECTION
of each shift (GFC amplifies defaults; COVID forbearance suppresses them).
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
SHARED = ROOT / "05-paper-workspaces/_shared-credit-data"
sys.path.insert(0, str(SHARED / "code"))
import conformal as cp        # noqa: E402
import metrics as mx          # noqa: E402

LOCAL = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/fsp")
OUT = ROOT / "05-paper-workspaces/UKM1-conformal-credit"
FEATURES = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
            "original_dti", "original_upb", "original_ltv",
            "original_interest_rate", "original_loan_term", "number_of_borrowers"]
LATEST = 202509           # latest reporting month in the data (2025Q3)
SEED = 0
TEST_REGIMES = ["gfc", "post_gfc_calm", "covid_forbearance", "rate_shock"]
t0 = time.time()


def yyyymm_diff(a, b):
    a = pd.to_numeric(a, errors="coerce"); b = pd.to_numeric(b, errors="coerce")
    return (a // 100 - b // 100) * 12 + (a % 100 - b % 100)


def add_months(yyyymm, delta):
    m = (yyyymm // 100) * 12 + (yyyymm % 100) - 1 + delta
    return (m // 12) * 100 + (m % 12) + 1


df0 = pd.concat([pd.read_parquet(p) for p in sorted(LOCAL.glob("*.parquet"))],
                ignore_index=True)
df0["mtd"] = yyyymm_diff(df0["default_period"], df0["date"])
df0["reg"] = df0["regime"].astype(str)
print(f"loaded {len(df0):,} sampled loans", flush=True)

results = {"latest": LATEST, "seed": SEED, "by_horizon": {}}
for H in (36, 60):
    cutoff = add_months(LATEST, -H)                 # vintages fully observed for H
    df = df0[df0["date"] <= cutoff].copy()
    df["y"] = ((df["default"] == 1) & (df["mtd"] >= 0) & (df["mtd"] <= H)).astype(int)

    pre = df[df["reg"] == "pre_gfc"].sample(frac=1.0, random_state=SEED)
    train, calib, control = pre.iloc[:300_000], pre.iloc[300_000:360_000], pre.iloc[360_000:410_000]
    model = HistGradientBoostingClassifier(random_state=SEED, max_iter=300)
    model.fit(train[FEATURES], train["y"])

    def P(d):
        p1 = model.predict_proba(d[FEATURES])[:, 1]
        return np.column_stack([1.0 - p1, p1])

    obs_regimes = [r for r in TEST_REGIMES
                   if (df["reg"] == r).sum() > 2000 and
                   df.loc[df["reg"] == r, "date"].min() <= cutoff]
    hres = {"cutoff": int(cutoff), "train_default_rate": float(train["y"].mean()),
            "regimes_tested": obs_regimes, "by_alpha": {}}

    for alpha in (0.1, 0.2):
        Pc, yc = P(calib), calib["y"].values
        qk = {k: cp.conformal_quantile(1.0 - Pc[yc == k, k], alpha) for k in (0, 1)}

        def cc_set(Pt):
            S = np.zeros_like(Pt, bool)
            for k in (0, 1):
                S[:, k] = (1.0 - Pt[:, k]) <= qk[k]
            return S

        rows = {}
        panels = [("pre_gfc_control", control)] + [
            (r, df[df["reg"] == r].sample(min(60_000, int((df["reg"] == r).sum())),
                                          random_state=SEED + i + 1))
            for i, r in enumerate(obs_regimes)]
        for name, d in panels:
            p1 = model.predict_proba(d[FEATURES])[:, 1]
            S = cc_set(P(d)); y = d["y"].values
            cc = mx.group_coverage(S, y, y)
            rows[name] = {"n": int(len(d)), "default_rate": float(y.mean()),
                          "auc": mx.auc(p1, y), "ece": mx.ece(p1, y),
                          "cov_default": cc.get(1, {}).get("coverage"),
                          "cov_nondefault": cc.get(0, {}).get("coverage"),
                          "marginal": mx.marginal_coverage(S, y),
                          "avg_set_size": mx.average_set_size(S)}
        hres["by_alpha"][str(alpha)] = rows

    results["by_horizon"][str(H)] = hres
    # progress: default-class coverage at alpha=0.1
    a1 = hres["by_alpha"]["0.1"]
    line = "  ".join(f"{k}={v['cov_default']:.3f}" for k, v in a1.items())
    print(f"[H={H}m cutoff<={cutoff}] default-class cov @a=0.1: {line}", flush=True)

(OUT / "results").mkdir(exist_ok=True)
with open(OUT / "results/multiregime_coverage.json", "w") as f:
    json.dump(results, f, indent=2, default=float)
print(f"DONE in {round(time.time() - t0, 1)}s -> results/multiregime_coverage.json", flush=True)
