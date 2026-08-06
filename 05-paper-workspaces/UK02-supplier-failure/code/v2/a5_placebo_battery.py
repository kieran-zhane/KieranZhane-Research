#!/usr/bin/env python3
"""A5 -- derived placebo battery replacing the M4 spark-spread "falsification check".

Registered condition (attacks/ATTACK-REGISTER-V2.md A5), on the primary cell
(SOQ offset, full sample):
  OVERTURNED if >= 2 covariates that contain no cap allowance and are not the regulated
             margin attain AIC <= AIC(cap_squeeze_gbp) + 2.0, or if any of the four
             content-free time functions does.
  WEAKENED   if >= 50 pct of the derived market placebos reach p < 0.05.
  SURVIVES   if fewer than 2 non-retail covariates come within 2.0 AIC and no time
             function does.
Controls, 2,000 draws each, must return the stated verdict in >= 95 per cent of draws.

The placebo space is DERIVED: every numeric column of the four named raw Ofgem files,
aggregated to quarters by the pipeline's own monthly-mean rule (02_clean.py line 195),
each entered at level and at the pipeline's own 6m and 12m backward momentum transform
(02_clean.py line 151), plus four content-free ex-ante time functions. Nothing listed.
"""
import json

import numpy as np
import pandas as pd

from common import SEED, load_census, pois_fit, calibrate_intercept, zscore, RAW

rng = np.random.default_rng(SEED)
d = load_census()
Q = pd.PeriodIndex(d["quarter"])
NQ = len(d)
LOGOFF = np.log(d["active_suppliers_soq"].to_numpy(float))
YOBS = d["failures_domestic"].to_numpy(float)
CAPMASK = (d["cap_in_force"] == 1).to_numpy()
ONE = np.ones(NQ)

# --------------------------------------------------------------- derived placebo space
# (file, date column, date format) -- formats are the pipeline's own (02_clean.py).
FILES = [("ofgem_spark_dark_spreads.csv", "%d/%m/%Y"),
         ("ofgem_elec_day_ahead_monthly.csv", "%m/%d/%Y"),
         ("ofgem_gas_day_ahead_monthly.csv", "%m/%d/%Y"),
         ("ofgem_prepayment_cap_prices.csv", "%m/%d/%Y")]


def monthly_frame(fname, fmt):
    raw = pd.read_csv(RAW / fname)
    datecol = raw.columns[0]
    out = pd.DataFrame({"month": pd.to_datetime(raw[datecol], format=fmt).dt.to_period("M")})
    for c in raw.columns[1:]:
        v = pd.to_numeric(raw[c], errors="coerce")
        if v.notna().sum() > 0:                       # numeric columns, discovered by dtype
            out[c] = v
    return out.sort_values("month").reset_index(drop=True)


COVS, META = {}, {}
for fname, fmt in FILES:
    mf = monthly_frame(fname, fmt)
    mf["quarter"] = mf["month"].dt.asfreq("Q")
    for c in [x for x in mf.columns if x not in ("month", "quarter")]:
        s = mf[c]
        trans = {"level": s}
        for win in (6, 12):                            # the pipeline's own momentum transform
            trail = s.shift(1).rolling(win, min_periods=win).mean()
            trans[f"mom{win}"] = s - trail
        for tag, series in trans.items():
            tmp = pd.DataFrame({"quarter": mf["quarter"], "v": series})
            qv = tmp.groupby("quarter")["v"].mean()    # the pipeline's own monthly-mean rule
            v = qv.reindex(Q).to_numpy(float)
            if np.isnan(v).all():
                continue
            name = f"{fname.replace('ofgem_', '').replace('.csv', '')}|{c}|{tag}"
            COVS[name] = np.nan_to_num(v, nan=0.0)     # pipeline convention: pre-cap = 0
            META[name] = {"file": fname, "column": c, "transform": tag,
                          "kind": "market_placebo",
                          # eligibility for the OVERTURNED count, as registered:
                          # "contains no cap allowance and is not the regulated margin"
                          "contains_cap_allowance": ("cap" in c.lower()),
                          "retail": (fname == "ofgem_prepayment_cap_prices.csv"),
                          "n_nan_filled": int(np.isnan(v).sum())}

# four content-free ex-ante time functions
t = np.arange(1, NQ + 1, dtype=float)
cap_start = int(np.argmax(CAPMASK))
TIMEF = {"time|quarter_index|level": t,
         "time|quarter_index_squared|level": t ** 2,
         "time|log_quarter_index|level": np.log(t),
         "time|quarters_since_cap_start|level": np.maximum(0.0, t - (cap_start + 1))}
for k, v in TIMEF.items():
    COVS[k] = v
    META[k] = {"file": "derived", "column": k.split("|")[1], "transform": "level",
               "kind": "time_function", "contains_cap_allowance": False,
               "retail": False, "n_nan_filled": 0}

MARGIN = "cap_squeeze_gbp"
COVS[MARGIN] = d[MARGIN].fillna(0.0).to_numpy(float)
META[MARGIN] = {"file": "census_quarterly.csv", "column": MARGIN, "transform": "level",
                "kind": "regulated_margin", "contains_cap_allowance": True,
                "retail": True, "n_nan_filled": 0}

Z = {k: zscore(v) for k, v in COVS.items()}
NAMES = [k for k in COVS if k != MARGIN]
MARKET = [k for k in NAMES if META[k]["kind"] == "market_placebo"]
TIMES = [k for k in NAMES if META[k]["kind"] == "time_function"]
# registered eligibility set for the >= 2 count
ELIG = [k for k in NAMES if not META[k]["contains_cap_allowance"]]
NONRETAIL = [k for k in NAMES if not META[k]["retail"]]

print(f"derived placebo space: {len(MARKET)} market placebos "
      f"({len(set(META[k]['column'] for k in MARKET))} numeric raw columns x 3 transforms) "
      f"+ {len(TIMES)} content-free time functions; margin comparator = {MARGIN}")
print(f"  eligible for the >=2 count (no cap allowance, not the margin): {len(ELIG)}; "
      f"non-retail reading: {len(NONRETAIL)}")
print(f"  files: {[f for f, _ in FILES]}")


def battery(y, mask, extra=None):
    """Single-covariate Poisson fits, standardised covariate, offset log N_soq, HC0."""
    lo = LOGOFF[mask]
    yy = y[mask]
    o = np.ones(int(mask.sum()))
    res = {}
    pool = dict(Z)
    if extra:
        pool.update(extra)
    for k, z in pool.items():
        f = pois_fit(np.column_stack([o, z[mask]]), yy, lo)
        res[k] = (f["aic"], float(f["p"][1]), float(np.exp(np.clip(f["beta"][1], -50, 50))))
    return res


def verdict(y, extra=None):
    res = battery(y, np.ones(NQ, bool), extra)
    thr = res[MARGIN][0] + 2.0
    elig = list(ELIG) + (list(extra) if extra else [])
    within = [k for k in elig if res[k][0] <= thr]
    tf_within = [k for k in TIMES if res[k][0] <= thr]
    mkt = list(MARKET) + (list(extra) if extra else [])
    frac_sig = float(np.mean([res[k][1] < 0.05 for k in mkt]))
    if len(within) >= 2 or tf_within:
        v = "OVERTURNED"
    elif frac_sig >= 0.50:
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    return v, {"res": res, "within": within, "tf_within": tf_within,
               "frac_sig": frac_sig, "thr": thr}


# ------------------------------------------------------------------ CONTROLS FIRST
B = 2000
print("\n" + "=" * 90)
print("A5 CONTROLS (run before any real-data adjudication)")
print("=" * 90)
ctrl = {}

# CONTROL, OVERTURNED: append a margin-plus-noise decoy that by construction fits as
# well as the margin, so "only the regulated margin fits" is FALSE.
sd_m = float(np.std(COVS[MARGIN], ddof=1))
vs, flagged = [], 0
for _ in range(B):
    dec = zscore(COVS[MARGIN] + rng.normal(0.0, 0.05 * sd_m, NQ))
    v, det = verdict(YOBS, extra={"DECOY_margin_plus_5pct_noise": dec})
    vs.append(v)
    flagged += int("DECOY_margin_plus_5pct_noise" in det["within"])
r_o = float(np.mean([v == "OVERTURNED" for v in vs]))
ctrl["OVERTURNED"] = {"rate": r_o, "draws": B, "counts": {v: int(vs.count(v)) for v in set(vs)},
                      "decoy_flagged_rate": flagged / B,
                      "dgp": "observed counts + decoy = margin + N(0, 0.05*sd(margin))"}
print(f"  control OVERTURNED  returns OVERTURNED in {r_o:.1%} of {B}  "
      f"(decoy flagged within 2.0 AIC in {flagged/B:.1%})  {ctrl['OVERTURNED']['counts']}")

# CONTROL, SURVIVES: margin-only DGP on the observed offsets, crisis concentration
# preserved by the observed margin series itself, calibrated to 51 events.
b_m = float(pois_fit(np.column_stack([ONE, Z[MARGIN]]), YOBS, LOGOFF, want_se=False)["beta"][1])
lin = b_m * Z[MARGIN]
mu_s = np.exp(LOGOFF + calibrate_intercept(LOGOFF, lin, 51.0) + lin)
print(f"  margin-only DGP beta/SD = {b_m:+.4f}; expected events in 2021Q3-2022Q1 = "
      f"{mu_s[(Q >= pd.Period('2021Q3')) & (Q <= pd.Period('2022Q1'))].sum():.1f} of 51 "
      f"(observed 26)")
vs = [verdict(rng.poisson(mu_s).astype(float))[0] for _ in range(B)]
r_s = float(np.mean([v == "SURVIVES" for v in vs]))
ctrl["SURVIVES"] = {"rate": r_s, "draws": B, "counts": {v: int(vs.count(v)) for v in set(vs)},
                    "dgp": "margin-only Poisson DGP, observed SOQ offsets, 51 events"}
print(f"  control SURVIVES    returns SURVIVES   in {r_s:.1%} of {B}  "
      f"{ctrl['SURVIVES']['counts']}")

admissible = r_o >= 0.95 and r_s >= 0.95
print(f"\n  A5 ADMISSIBLE: {admissible}")

# ------------------------------------------------------------------ REAL DATA
print("\n" + "=" * 90)
print("A5 ON THE REAL DATA (winning and losing covariates printed)")
print("=" * 90)
v_real, det = verdict(YOBS)
res = det["res"]
print(f"  AIC({MARGIN}) = {res[MARGIN][0]:.3f}; threshold = {det['thr']:.3f}")
print(f"  covariates within 2.0 AIC and eligible (no cap allowance, not the margin): "
      f"{len(det['within'])} of {len(ELIG)}  -> OVERTURNED needs >= 2")
for k in sorted(det["within"], key=lambda x: res[x][0]):
    print(f"    WIN  {k:64s} AIC {res[k][0]:8.3f}  p {res[k][1]:.3g}  HR/SD {res[k][2]:.3f}")
print(f"  content-free time functions within 2.0 AIC: {det['tf_within'] or 'none'}")
for k in TIMES:
    print(f"    time {k:64s} AIC {res[k][0]:8.3f}  p {res[k][1]:.3g}")
print(f"  market placebos with p < 0.05: "
      f"{sum(res[k][1] < 0.05 for k in MARKET)}/{len(MARKET)} = {det['frac_sig']:.1%}"
      f"  -> WEAKENED needs >= 50%")
lose = sorted([k for k in ELIG if k not in det["within"]], key=lambda x: res[x][0])
print("  LOSING eligible covariates, five closest to the margin:")
for k in lose[:5]:
    print(f"    lose {k:64s} AIC {res[k][0]:8.3f}  p {res[k][1]:.3g}")
print(f"    ... worst: {lose[-1]} AIC {res[lose[-1]][0]:.3f}")

# M4 as the paper reports it, for the record
m4 = [k for k in MARKET if "Spark (central efficiency)|level" in k]
if m4:
    print(f"  the paper's own M4 covariate in this battery: {m4[0]} "
          f"AIC {res[m4[0]][0]:.3f} p {res[m4[0]][1]:.3g}")

# cap-era cell, reported as registered
res_era = battery(YOBS, CAPMASK)
n_era = sum(1 for k in ELIG if res_era[k][0] <= res_era[MARGIN][0] + 2.0)
print(f"  cap-era cell (n={int(CAPMASK.sum())}): AIC(margin) {res_era[MARGIN][0]:.3f}; "
      f"eligible within 2.0 AIC: {n_era}; market placebos p<0.05: "
      f"{sum(res_era[k][1] < 0.05 for k in MARKET)}/{len(MARKET)}")
print(f"\nA5 VERDICT: {v_real}")

json.dump({"attack": "A5", "admissible": bool(admissible), "controls": ctrl,
           "verdict": v_real,
           "n_market_placebos": len(MARKET), "n_time_functions": len(TIMES),
           "n_eligible": len(ELIG), "n_nonretail": len(NONRETAIL),
           "aic_margin": res[MARGIN][0], "threshold": det["thr"],
           "within_2aic_eligible": sorted(det["within"], key=lambda x: res[x][0]),
           "n_within_2aic_eligible": len(det["within"]),
           "n_within_2aic_nonretail": sum(1 for k in NONRETAIL if res[k][0] <= det["thr"]),
           "time_functions_within": det["tf_within"],
           "frac_market_p05": det["frac_sig"],
           "cap_era": {"aic_margin": res_era[MARGIN][0], "n_within_2aic_eligible": n_era},
           "aic_all": {k: round(res[k][0], 3) for k in sorted(res, key=lambda x: res[x][0])},
           "p_all": {k: res[k][1] for k in res}},
          open("a5_out.json", "w"), indent=1)
print("wrote a5_out.json")
