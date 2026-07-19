"""UK-M1 headline: conformal PD coverage across the GFC regime boundary, real
Freddie SFLLD data. Fixed-horizon (60-month) default; out-of-time design (model +
CP calibrated on pre-GFC calm data, tested on the GFC crisis cohort).

Result object: does split-conformal lose nominal coverage on the crisis regime, and
do ACI / Mondrian / weighted-CP repair it? All numbers -> RESULTS.md + results.json.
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
import conformal as cp          # noqa: E402
import metrics as mx           # noqa: E402

# Read the sample from LOCAL disk — the repo lives on an iCloud-synced Desktop and
# reading 99 files in a loop stalls on sync. Staged copy under the session scratchpad.
_LOCAL = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/fsp")
PROC = _LOCAL if _LOCAL.exists() else SHARED / "data/processed/freddie_sample_parts"
OUT = ROOT / "05-paper-workspaces/UKM1-conformal-credit"
FEATURES = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
            "original_dti", "original_upb", "original_ltv",
            "original_interest_rate", "original_loan_term", "number_of_borrowers"]
K_HORIZON = 60          # months
SEED = 0
t0 = time.time()


def yyyymm_diff(a, b):
    a = pd.to_numeric(a, errors="coerce"); b = pd.to_numeric(b, errors="coerce")
    return (a // 100 - b // 100) * 12 + (a % 100 - b % 100)


# ---- load the diagnostics-rich sample ------------------------------------- #
df = pd.concat([pd.read_parquet(p) for p in sorted(PROC.glob("*.parquet"))],
               ignore_index=True)
df["mtd"] = yyyymm_diff(df["default_period"], df["date"])          # months to default
df["y"] = ((df["default"] == 1) & (df["mtd"] >= 0) & (df["mtd"] <= K_HORIZON)).astype(int)
# fully-observed for a 60-month horizon (latest data ~ 202509)
df = df[df["date"] <= 202009].copy()
print(f"loaded {len(df):,} loans (fully observed for {K_HORIZON}m); "
      f"regimes={df['regime'].astype(str).value_counts().to_dict()}", flush=True)

rng = np.random.default_rng(SEED)


def draw(regime, n, seed):
    sub = df[df["regime"].astype(str) == regime]
    return sub.sample(min(n, len(sub)), random_state=seed)


pre = draw("pre_gfc", 400_000, 0).reset_index(drop=True)
train = pre.iloc[:300_000]
calib = pre.iloc[300_000:350_000]
control = pre.iloc[350_000:400_000]
gfc = draw("gfc", 80_000, 1).reset_index(drop=True)
gfc_calib = gfc.iloc[:20_000]                     # in-regime calib (for Mondrian)
gfc_test = gfc.iloc[20_000:]
calm2 = draw("post_gfc_calm", 50_000, 2)

model = HistGradientBoostingClassifier(random_state=SEED, max_iter=300,
                                       learning_rate=0.1)
model.fit(train[FEATURES], train["y"])
print(f"model fit on {len(train):,} pre-GFC loans "
      f"(fixed-horizon default rate {train['y'].mean():.3%})", flush=True)


def P(d):
    p1 = model.predict_proba(d[FEATURES])[:, 1]
    return np.column_stack([1.0 - p1, p1])


# ---- base-model discrimination + calibration drift ------------------------ #
base = {}
for name, d in [("pre_gfc_control", control), ("gfc", gfc_test),
                ("post_gfc_calm", calm2)]:
    p1 = model.predict_proba(d[FEATURES])[:, 1]
    base[name] = {"n": int(len(d)), "default_rate": float(d["y"].mean()),
                  "auc": mx.auc(p1, d["y"].values), "ece": mx.ece(p1, d["y"].values)}
print("base per regime:", json.dumps(base, indent=0), flush=True)

# ---- conformal coverage across the boundary ------------------------------- #
results = {"horizon_months": K_HORIZON, "seed": SEED, "base": base,
           "n": {"train": len(train), "calib": len(calib), "control": len(control),
                 "gfc_calib": len(gfc_calib), "gfc_test": len(gfc_test),
                 "calm2": len(calm2)},
           "by_alpha": {}}

for alpha in (0.1, 0.2):
    a = {}
    # (1) split-CP calibrated on pre-GFC calm — LAC (efficient) AND APS (adaptive).
    #     Report class-conditional coverage: with a 1-7% base rate, MARGINAL LAC
    #     coverage is met by trivially predicting non-default (default-class
    #     coverage ~ 0). APS produces adaptive sets with non-trivial default-class
    #     coverage — the honest reliability lens for imbalanced PD.
    regimes = [("pre_gfc_control", control), ("gfc", gfc_test),
               ("post_gfc_calm", calm2)]
    a["split_cp"] = {}
    for score in ("lac", "aps"):
        sc = cp.SplitConformal(score=score, alpha=alpha, seed=SEED)
        sc.calibrate(P(calib), calib["y"].values)
        per = {}
        for name, d in regimes:
            S = sc.predict_set(P(d))
            y = d["y"].values
            cc = mx.group_coverage(S, y, y)   # group by the true label
            per[name] = {"coverage": mx.marginal_coverage(S, y),
                         "avg_set_size": mx.average_set_size(S),
                         "cov_nondefault": cc.get(0, {}).get("coverage"),
                         "cov_default": cc.get(1, {}).get("coverage")}
        a["split_cp"][score] = per
    split = a["split_cp"]["lac"]   # for the progress print below

    # (1b) LABEL-CONDITIONAL conformal: a separate LAC threshold per TRUE class,
    #      calibrated on that class's pre-GFC points. Guarantees >= 1-alpha coverage
    #      WITHIN each class -> non-trivial default-class coverage. Its degradation
    #      across the GFC boundary is the real headline (the default class is what a
    #      regulator cares about, and it is where the calm-calibrated threshold fails).
    Pc, yc = P(calib), calib["y"].values
    qk = {k: cp.conformal_quantile(1.0 - Pc[yc == k, k], alpha) for k in (0, 1)}

    def cc_set(Pt):
        S = np.zeros_like(Pt, bool)
        for k in (0, 1):
            S[:, k] = (1.0 - Pt[:, k]) <= qk[k]
        return S

    ccov = {}
    for name, d in regimes:
        S = cc_set(P(d)); y = d["y"].values
        cc = mx.group_coverage(S, y, y)
        ccov[name] = {"coverage": mx.marginal_coverage(S, y),
                      "avg_set_size": mx.average_set_size(S),
                      "cov_default": cc.get(1, {}).get("coverage"),
                      "cov_nondefault": cc.get(0, {}).get("coverage")}
    a["class_conditional"] = ccov

    # (2) ACI — online repair, streamed on GFC in TIME order
    gfc_ord = gfc_test.sort_values("date")
    aci = cp.AdaptiveConformalInference(score="lac", alpha=alpha, gamma=0.05, seed=SEED)
    aci.calibrate(P(calib.iloc[:10_000]), calib["y"].values[:10_000])
    stream = gfc_ord.iloc[:40_000]
    r = aci.run(P(stream), stream["y"].values)
    a["aci_gfc"] = {"coverage": r["coverage"], "avg_set_size": r["avg_set_size"],
                    "alpha_start": float(r["alpha_traj"][0]),
                    "alpha_end": float(r["alpha_traj"][-1])}

    # (3) Mondrian with in-regime calibration data -> per-regime coverage
    cal_pool = pd.concat([calib, gfc_calib])
    mond = cp.MondrianConformal(score="lac", alpha=alpha, seed=SEED)
    mond.calibrate(P(cal_pool), cal_pool["y"].values,
                   cal_pool["regime"].astype(str).values)
    test_pool = pd.concat([control, gfc_test])
    S = mond.predict_set(P(test_pool), test_pool["regime"].astype(str).values)
    a["mondrian"] = mx.group_coverage(S, test_pool["y"].values,
                                      test_pool["regime"].astype(str).values)

    # (4) Weighted-CP (covariate-shift) on a GFC subsample; impute for domain clf
    med = train[FEATURES].median()
    wc = cp.WeightedConformal(score="lac", alpha=alpha, seed=SEED)
    wc.calibrate(P(calib.iloc[:20_000]), calib["y"].values[:20_000],
                 calib[FEATURES].iloc[:20_000].fillna(med).values)
    gsub = gfc_test.iloc[:3_000]
    Sw = wc.predict_set(P(gsub), gsub[FEATURES].fillna(med).values)
    a["weighted_gfc"] = {"coverage": mx.marginal_coverage(Sw, gsub["y"].values),
                         "avg_set_size": mx.average_set_size(Sw), "n": len(gsub)}

    results["by_alpha"][str(alpha)] = a
    print(f"[alpha={alpha}] split gfc cov={split['gfc']['coverage']:.3f} "
          f"(control {split['pre_gfc_control']['coverage']:.3f}); "
          f"ACI gfc cov={a['aci_gfc']['coverage']:.3f}; "
          f"weighted gfc cov={a['weighted_gfc']['coverage']:.3f}", flush=True)

(OUT / "results").mkdir(exist_ok=True)
with open(OUT / "results/gse_coverage.json", "w") as f:
    json.dump(results, f, indent=2, default=float)
print(f"\nDONE in {round(time.time() - t0, 1)}s -> results/gse_coverage.json", flush=True)
