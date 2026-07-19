"""UK-M1 referee-response computations (the declined-pending-computation asks):
 1. MECHANISM TEST (R1-major-3): does covariate reweighting repair the DEFAULT-CLASS
    collapse? Weighted per-class threshold (LR weights on the defaulter sub-population,
    pre-GFC -> GFC) vs split (unweighted) vs in-regime. If weighting does NOT recover
    default-class coverage but in-regime recalibration does, the shift is in the
    within-defaulter score law (concept), not pure covariate shift.
 2. MULTI-SEED CIs (R1-major-2): label-conditional default-class coverage per regime,
    36m, over several seeds -> mean, SD, 95% normal CI, reconciling the 0.76/0.78 spread.
 3. HORIZON-SPILL (R1-major-5): fraction of pre-GFC calibration defaults whose credit
    event lands in the GFC calendar window, plus a spill-free control (early pre-GFC
    vintages whose 36m window closes before 2005).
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
from models import DomainClassifier  # noqa: E402

LOCAL = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/fsp")
OUT = ROOT / "05-paper-workspaces/UKM1-conformal-credit"
FEATURES = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
            "original_dti", "original_upb", "original_ltv",
            "original_interest_rate", "original_loan_term", "number_of_borrowers"]
H = 36
t0 = time.time()


def yyyymm_diff(a, b):
    a = pd.to_numeric(a, errors="coerce"); b = pd.to_numeric(b, errors="coerce")
    return (a // 100 - b // 100) * 12 + (a % 100 - b % 100)


def weighted_quantile(scores, weights, q):
    order = np.argsort(scores)
    s, w = np.asarray(scores)[order], np.asarray(weights)[order]
    cw = np.cumsum(w) / w.sum()
    idx = int(np.searchsorted(cw, q, side="left"))
    return s[min(idx, len(s) - 1)]


df0 = pd.concat([pd.read_parquet(p) for p in sorted(LOCAL.glob("*.parquet"))],
                ignore_index=True)
df0["reg"] = df0["regime"].astype(str)
df0["mtd"] = yyyymm_diff(df0["default_period"], df0["date"])
df0["y"] = ((df0["default"] == 1) & (df0["mtd"] >= 0) & (df0["mtd"] <= H)).astype(int)
df = df0[df0["date"] <= 202209].copy()
med_all = df[df["reg"] == "pre_gfc"][FEATURES].median()
out = {"horizon": H}

# ---- 1. MECHANISM TEST: weighted vs split vs in-regime, DEFAULT-class coverage --- #
rng = np.random.default_rng(0)
pre = df[df["reg"] == "pre_gfc"].sample(frac=1.0, random_state=0)
train, calib = pre.iloc[:300_000], pre.iloc[300_000:360_000]
gfc = df[df["reg"] == "gfc"].sample(80_000, random_state=1)
gfc_cal, gfc_test = gfc.iloc[:20_000], gfc.iloc[20_000:]
model = HistGradientBoostingClassifier(random_state=0, max_iter=300).fit(train[FEATURES], train["y"])
def p1(d): return model.predict_proba(d[FEATURES])[:, 1]

mech = {}
for alpha in (0.1, 0.2):
    # split (unweighted pre-GFC defaulters)
    cd = calib[calib["y"] == 1]
    s_cd = 1.0 - p1(cd)
    q_split = cp.conformal_quantile(s_cd, alpha)
    # weighted (LR pre-GFC-def -> GFC-def in feature space)
    gcd = gfc_cal[gfc_cal["y"] == 1]
    dom = DomainClassifier(seed=0).fit(cd[FEATURES].fillna(med_all).values,
                                       gcd[FEATURES].fillna(med_all).values)
    w = dom.weights(cd[FEATURES].fillna(med_all).values)
    q_weighted = weighted_quantile(s_cd, w, 1.0 - alpha)
    # in-regime (GFC defaulters)
    q_inreg = cp.conformal_quantile(1.0 - p1(gcd), alpha)
    # measure default-class coverage on GFC test defaulters
    gt_def = gfc_test[gfc_test["y"] == 1]
    s_gt = 1.0 - p1(gt_def)
    mech[str(alpha)] = {
        "n_gfc_test_def": int(len(gt_def)),
        "split_defcov": float(np.mean(s_gt <= q_split)),
        "weighted_defcov": float(np.mean(s_gt <= q_weighted)),
        "inregime_defcov": float(np.mean(s_gt <= q_inreg))}
    print(f"[mech a={alpha}] GFC default-cov: split={mech[str(alpha)]['split_defcov']:.3f} "
          f"weighted={mech[str(alpha)]['weighted_defcov']:.3f} "
          f"in-regime={mech[str(alpha)]['inregime_defcov']:.3f} (n_def={len(gt_def)})", flush=True)
out["mechanism_weighted_vs_split"] = mech

# ---- 2. MULTI-SEED default-class coverage per regime (36m) ------------------------ #
REGIMES = ["gfc", "post_gfc_calm", "covid_forbearance", "rate_shock"]
seeds = list(range(8))
by_regime = {r: [] for r in ["pre_gfc_control"] + REGIMES}
for sd in seeds:
    pr = df[df["reg"] == "pre_gfc"].sample(frac=1.0, random_state=sd)
    tr, ca, ctl = pr.iloc[:150_000], pr.iloc[150_000:200_000], pr.iloc[200_000:250_000]
    mdl = HistGradientBoostingClassifier(random_state=sd, max_iter=200).fit(tr[FEATURES], tr["y"])
    def pp(d): return mdl.predict_proba(d[FEATURES])[:, 1]
    yc = ca["y"].values; sc = 1.0 - pp(ca)
    q1 = cp.conformal_quantile(sc[yc == 1], 0.1)
    for name, d in [("pre_gfc_control", ctl)] + [
            (r, df[df["reg"] == r].sample(min(60_000, int((df["reg"] == r).sum())), random_state=100 + sd)) for r in REGIMES]:
        dd = d[d["y"] == 1]
        by_regime[name].append(float(np.mean((1.0 - pp(dd)) <= q1)))
ms = {}
for r, vals in by_regime.items():
    a = np.array(vals); m, sdv = a.mean(), a.std(ddof=1)
    ms[r] = {"mean": float(m), "sd": float(sdv), "ci95": [float(m - 1.96 * sdv), float(m + 1.96 * sdv)], "n_seeds": len(vals)}
    print(f"[multiseed] {r:16} default-cov mean={m:.3f} sd={sdv:.3f} 95%CI=[{m-1.96*sdv:.3f},{m+1.96*sdv:.3f}]", flush=True)
out["multiseed_defcov_a0.1"] = ms

# ---- 3. HORIZON-SPILL quantification --------------------------------------------- #
pre_def = df[(df["reg"] == "pre_gfc") & (df["y"] == 1)]
spill_frac = float(np.mean(pd.to_numeric(pre_def["default_period"], errors="coerce") >= 200712))
# spill-free control: pre-GFC vintages whose 36m window closes before 2005 (orig<=200112)
sf = df[(df["reg"] == "pre_gfc") & (df["date"] <= 200112)].sample(frac=1.0, random_state=0)
sf_tr, sf_ca, sf_ctl = sf.iloc[:200_000], sf.iloc[200_000:230_000], sf.iloc[230_000:260_000]
mdl2 = HistGradientBoostingClassifier(random_state=0, max_iter=200).fit(sf_tr[FEATURES], sf_tr["y"])
def pp2(d): return mdl2.predict_proba(d[FEATURES])[:, 1]
ycs = sf_ca["y"].values; scs = 1.0 - pp2(sf_ca)
q1s = cp.conformal_quantile(scs[ycs == 1], 0.1)
ctl_def = sf_ctl[sf_ctl["y"] == 1]
out["spill"] = {"pre_gfc_defaults_in_gfc_calendar_frac": spill_frac,
                "spillfree_control_defcov_a0.1": float(np.mean((1.0 - pp2(ctl_def)) <= q1s)),
                "spillfree_n_control_def": int(len(ctl_def))}
print(f"[spill] {spill_frac:.1%} of pre-GFC defaults land in the GFC calendar window (>=200712); "
      f"spill-free control default-cov={out['spill']['spillfree_control_defcov_a0.1']:.3f}", flush=True)

with open(OUT / "results/referee_response.json", "w") as f:
    json.dump(out, f, indent=2, default=float)
print(f"\nDONE in {round(time.time() - t0, 1)}s -> results/referee_response.json", flush=True)
