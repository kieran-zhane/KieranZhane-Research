"""UK-M1 survival arm on real data: conformalised IFRS-9 LIFETIME PD across the GFC
boundary. Discrete-time (annual) person-period rows are built from the sample's
diagnostics (origination / default / last-reporting months); a pooled-logistic hazard
gives the lifetime PD; a conformal band around it is calibrated on pre-GFC calm and
tested out-of-time on GFC. Shows the lifetime analogue of the single-period break +
in-regime / ACI repair.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
SHARED = ROOT / "05-paper-workspaces/_shared-credit-data"
sys.path.insert(0, str(SHARED / "code"))
import survival as sv        # noqa: E402

LOCAL = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/fsp")
OUT = ROOT / "05-paper-workspaces/UKM1-conformal-credit"
FEATURES = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
            "original_dti", "original_upb", "original_ltv",
            "original_interest_rate", "original_loan_term", "number_of_borrowers"]
H = 6            # annual periods (6-year lifetime horizon)
SEED = 0
t0 = time.time()


def yyyymm_diff(a, b):
    a = pd.to_numeric(a, errors="coerce"); b = pd.to_numeric(b, errors="coerce")
    return (a // 100 - b // 100) * 12 + (a % 100 - b % 100)


def prep(d, med):
    """-> (X_static imputed, D lifetime-default within H, end at-risk period)."""
    X = d[FEATURES].fillna(med).to_numpy(float)
    mo_def = yyyymm_diff(d["default_period"], d["date"]).to_numpy(float)
    mo_obs = yyyymm_diff(d["last_reporting"], d["date"]).to_numpy(float)
    is_def = np.isfinite(mo_def) & (mo_def >= 0) & (mo_def < H * 12)
    period_def = np.clip(np.floor(np.where(is_def, mo_def, 0) / 12), 0, H - 1).astype(int)
    period_obs = np.clip(np.floor(np.nan_to_num(mo_obs, nan=0.0) / 12), 0, H - 1).astype(int)
    end = np.where(is_def, period_def, period_obs).astype(int)
    return X, is_def.astype(int), end


def expand(X, end, is_def):
    counts = (end + 1).astype(int)
    loan_rep = np.repeat(np.arange(len(end)), counts)
    period = np.concatenate([np.arange(c) for c in counts])
    event = np.zeros(len(loan_rep), int)
    last_idx = np.cumsum(counts) - 1
    event[last_idx[is_def.astype(bool)]] = 1
    return X[loan_rep], period, event


df = pd.concat([pd.read_parquet(p) for p in sorted(LOCAL.glob("*.parquet"))],
               ignore_index=True)
df["reg"] = df["regime"].astype(str)
df = df[df["date"] <= 200912]                       # fully observed for 6y (pre_gfc/gfc)

pre = df[df["reg"] == "pre_gfc"].sample(frac=1.0, random_state=SEED)
train, calib, control = pre.iloc[:40_000], pre.iloc[40_000:60_000], pre.iloc[60_000:80_000]
gfc = df[df["reg"] == "gfc"].sample(30_000, random_state=1).sort_values("date")
med = train[FEATURES].median()

# fit the discrete-time hazard on pre-GFC person-period rows
Xtr, Dtr, endtr = prep(train, med)
Xrep, per, ev = expand(Xtr, endtr, Dtr)
haz = sv.PooledLogisticHazard(horizon=H, seed=SEED).fit(Xrep, per, ev)
print(f"hazard fit on {len(Xrep):,} person-period rows from {len(train):,} loans; "
      f"person-period event rate {ev.mean():.4f}", flush=True)


def lpd_and_D(d):
    X, D, _ = prep(d, med)
    return haz.lifetime_pd(X), D, X


lpd_cal, D_cal, _ = lpd_and_D(calib)
lpd_ctl, D_ctl, _ = lpd_and_D(control)
lpd_gfc, D_gfc, X_gfc = lpd_and_D(gfc)
print(f"lifetime default rate: calib {D_cal.mean():.3f}  control {D_ctl.mean():.3f}  "
      f"gfc {D_gfc.mean():.3f}; mean LPD gfc {lpd_gfc.mean():.3f}", flush=True)

out = {"horizon_years": H, "seed": SEED,
       "lifetime_default_rate": {"calib": float(D_cal.mean()), "control": float(D_ctl.mean()),
                                 "gfc": float(D_gfc.mean())},
       "mean_predicted_lpd": {"calib": float(lpd_cal.mean()), "control": float(lpd_ctl.mean()),
                              "gfc": float(lpd_gfc.mean())}, "by_alpha": {}}
for alpha in (0.1, 0.2):
    clp = sv.ConformalLifetimePD(alpha=alpha).calibrate(lpd_cal, D_cal)
    cov_ctl, w_ctl = clp.coverage_and_width(lpd_ctl, D_ctl)
    cov_gfc, w_gfc = clp.coverage_and_width(lpd_gfc, D_gfc)         # the break
    # in-regime recalibration on a GFC slice
    gslice = gfc.iloc[:5_000]
    lpd_gs, D_gs, _ = lpd_and_D(gslice)
    clp_t = sv.ConformalLifetimePD(alpha=alpha).calibrate(lpd_gs, D_gs)
    cov_rep, w_rep = clp_t.coverage_and_width(lpd_gfc, D_gfc)
    # ACI on the GFC stream (time-ordered)
    aci = sv.aci_lifetime_band(clp.cal_scores_, lpd_gfc, D_gfc, alpha=alpha, gamma=0.05)
    out["by_alpha"][str(alpha)] = {
        "control_cov": cov_ctl, "control_width": w_ctl,
        "gfc_split_cov": cov_gfc, "gfc_split_width": w_gfc,
        "gfc_inregime_cov": cov_rep, "gfc_inregime_width": w_rep,
        "gfc_aci_cov": aci["coverage"], "gfc_aci_width": aci["avg_width"]}
    print(f"[a={alpha}] lifetime band: control={cov_ctl:.3f} | gfc split={cov_gfc:.3f} "
          f"(break) -> in-regime={cov_rep:.3f}, ACI={aci['coverage']:.3f}", flush=True)

(OUT / "results").mkdir(exist_ok=True)
with open(OUT / "results/survival_gse.json", "w") as f:
    json.dump(out, f, indent=2, default=float)
print(f"DONE in {round(time.time() - t0, 1)}s -> results/survival_gse.json", flush=True)
