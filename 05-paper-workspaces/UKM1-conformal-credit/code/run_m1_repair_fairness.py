"""UK-M1 repair + fairness arms on real Freddie SFLLD data (GFC boundary, 60m horizon).

REPAIR: the label-conditional default-class coverage that collapses off-distribution is
restored by re-estimating the per-class threshold with a slice of TARGET-regime labels
(in-regime recalibration) or a blend of source+target -- the realistic "labels arrive
with a lag" fix. Shows how much crisis-era data is needed.

FAIRNESS (equal reliability): default-class coverage should not depend on the borrower
group. Pooled per-class calibration lets per-group coverage drift; group-conditional
(Mondrian) calibration equalises it. Groups are OBSERVABLE SFLLD fields (credit-score
bands), not protected attributes (absent here; HMDA linkage is the extension).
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
H = 60
SEED = 0
t0 = time.time()


def yyyymm_diff(a, b):
    a = pd.to_numeric(a, errors="coerce"); b = pd.to_numeric(b, errors="coerce")
    return (a // 100 - b // 100) * 12 + (a % 100 - b % 100)


def per_class_qhat(P_cal, y_cal, alpha):
    return {k: cp.conformal_quantile(1.0 - P_cal[y_cal == k, k], alpha) for k in (0, 1)}


def cc_set(Pt, qk):
    S = np.zeros_like(Pt, bool)
    for k in (0, 1):
        S[:, k] = (1.0 - Pt[:, k]) <= qk[k]
    return S


df = pd.concat([pd.read_parquet(p) for p in sorted(LOCAL.glob("*.parquet"))],
               ignore_index=True)
df["reg"] = df["regime"].astype(str)
df["mtd"] = yyyymm_diff(df["default_period"], df["date"])
df["y"] = ((df["default"] == 1) & (df["mtd"] >= 0) & (df["mtd"] <= H)).astype(int)
df = df[df["date"] <= 202009]                                 # fully observed for 60m

pre = df[df["reg"] == "pre_gfc"].sample(frac=1.0, random_state=SEED)
train = pre.iloc[:300_000]
calib = pre.iloc[300_000:360_000]
model = HistGradientBoostingClassifier(random_state=SEED, max_iter=300).fit(
    train[FEATURES], train["y"])


def P(d):
    p1 = model.predict_proba(d[FEATURES])[:, 1]
    return np.column_stack([1.0 - p1, p1])


gfc = df[df["reg"] == "gfc"].sample(frac=1.0, random_state=1)
gfc_calib_full = gfc.iloc[:40_000]
gfc_test = gfc.iloc[40_000:100_000]
print(f"train {len(train):,}  calib {len(calib):,}  gfc_test {len(gfc_test):,}", flush=True)

out = {"horizon": H, "seed": SEED, "repair": {}, "fairness": {}}

# ----------------------------- REPAIR -------------------------------------- #
for alpha in (0.1, 0.2):
    Ptst, ytst = P(gfc_test), gfc_test["y"].values
    rep = {}
    # baseline: calibrated on pre-GFC calm only (the break)
    qk = per_class_qhat(P(calib), calib["y"].values, alpha)
    rep["baseline_calm_calib"] = mx.group_coverage(cc_set(Ptst, qk), ytst, ytst).get(1, {}).get("coverage")
    # in-regime recalibration with increasing amounts of GFC labels
    for m in (2_000, 10_000, 40_000):
        gc = gfc_calib_full.iloc[:m]
        qk_t = per_class_qhat(P(gc), gc["y"].values, alpha)
        rep[f"in_regime_{m}"] = mx.group_coverage(cc_set(Ptst, qk_t), ytst, ytst).get(1, {}).get("coverage")
    # blended source + 10k target
    blend = pd.concat([calib, gfc_calib_full.iloc[:10_000]])
    qk_b = per_class_qhat(P(blend), blend["y"].values, alpha)
    rep["blended_calm+10k_gfc"] = mx.group_coverage(cc_set(Ptst, qk_b), ytst, ytst).get(1, {}).get("coverage")
    out["repair"][str(alpha)] = rep
    print(f"[repair a={alpha}] default-cov: baseline={rep['baseline_calm_calib']:.3f} "
          f"-> in-regime(2k/10k/40k)={rep['in_regime_2000']:.3f}/{rep['in_regime_10000']:.3f}/"
          f"{rep['in_regime_40000']:.3f}  blend={rep['blended_calm+10k_gfc']:.3f}", flush=True)

# ---------------------------- FAIRNESS ------------------------------------- #
# equal-reliability of default-class coverage across credit-score bands, in-regime
# (pre-GFC), pooled per-class calibration vs group-conditional (Mondrian) calibration.
fair_src = pre.iloc[360_000:520_000].copy()          # held-out pre-GFC, not used above
bands = [(0, 660), (660, 720), (720, 760), (760, 851)]


def band_of(s):
    b = pd.Series(pd.NA, index=s.index, dtype="object")
    for lo, hi in bands:
        b = b.mask((s >= lo) & (s < hi), f"{lo}-{hi}")
    return b


fair_src = fair_src[fair_src["credit_score"].notna()]
fair_src["band"] = band_of(fair_src["credit_score"])
fair_src = fair_src[fair_src["band"].notna()]
fc = fair_src.iloc[:80_000]                          # calibration
ft = fair_src.iloc[80_000:]                          # test
for alpha in (0.1, 0.2):
    Pt, yt, bt = P(ft), ft["y"].values, ft["band"].values
    # pooled per-class threshold
    qk_pool = per_class_qhat(P(fc), fc["y"].values, alpha)
    S_pool = cc_set(Pt, qk_pool)
    # group-conditional: per-band per-class threshold
    S_mond = np.zeros_like(Pt, bool)
    for bnd in fc["band"].unique():
        mc = fc["band"].values == bnd
        qk_b = per_class_qhat(P(fc[fc["band"] == bnd]), fc["y"].values[mc], alpha)
        mt = bt == bnd
        S_mond[mt] = cc_set(Pt[mt], qk_b)

    def per_band_defcov(S):
        d = {}
        for bnd in np.unique(bt):
            m = bt == bnd
            cc = mx.group_coverage(S[m], yt[m], yt[m])
            d[str(bnd)] = cc.get(1, {}).get("coverage")
        return d

    pooled = per_band_defcov(S_pool)
    mond = per_band_defcov(S_mond)
    vals_p = [v for v in pooled.values() if v is not None]
    vals_m = [v for v in mond.values() if v is not None]
    out["fairness"][str(alpha)] = {
        "pooled": pooled, "mondrian": mond,
        "spread_pooled": (max(vals_p) - min(vals_p)) if vals_p else None,
        "spread_mondrian": (max(vals_m) - min(vals_m)) if vals_m else None}
    print(f"[fairness a={alpha}] default-cov spread across score bands: "
          f"pooled={out['fairness'][str(alpha)]['spread_pooled']:.3f} -> "
          f"mondrian={out['fairness'][str(alpha)]['spread_mondrian']:.3f}", flush=True)

(OUT / "results").mkdir(exist_ok=True)
with open(OUT / "results/repair_fairness.json", "w") as f:
    json.dump(out, f, indent=2, default=float)
print(f"DONE in {round(time.time() - t0, 1)}s -> results/repair_fairness.json", flush=True)
