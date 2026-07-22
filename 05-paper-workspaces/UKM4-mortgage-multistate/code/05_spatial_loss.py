"""UK-M4 secondary arms: spatial calibration audit + portfolio credit-event loss.

Both arms sit on the EXISTING v1 panel and REUSE 03_calibration_gse.py verbatim:
the same SEED=0, the same NUMS feature list, the same feats() builder, the same
calm-era training-subsample rule (F_KEEP downsample of the current->current cell
with weight correction; MLP prior-corrected at predict), the same three model
families, and the same ici() / Wilson helpers. The calm-era training set here is
byte-identical to 03 (618,199 rows; class counts [422805,74544,18279,284,101500,787]).

ARM 1 — SPATIAL (GBM only; NOVELTY-GATE demotes spatial to a CONTROLLED component,
so the question is narrow: does regional dependence matter for TRANSITION-SPECIFIC
calibration out-of-regime?). For the two transitions CURRENT->DELINQ_EARLY (0->1)
and DELINQ_SERIOUS->CREDIT_EVENT (2->5), per property_state x regime, we compute
the calibration residual = observed frequency - mean predicted probability (states
with >=200 at-risk rows). We report the population-weighted SD of those residuals
across states per regime, the 5 worst states per regime, and an A/B test: refit the
GBM with property_state one-hot added (identical training-subsample rule) and report
whether out-of-regime transition ICI improves (delta = ICI_state - ICI_base, on the
identical held-out reservoirs, using 03's ici()).

ARM 2 — PORTFOLIO LOSS (all three families). Per CALENDAR regime:
  realised loss rate = sum(loss) over loans whose CREDIT EVENT (static terminal_state
      ==5) falls in the regime's calendar window (regime_of(terminal_month)),
      divided by the sum of original_upb of loans AT RISK in that window;
  at-risk = a loan with >=1 non-absorbing loan-month whose TRANSITION month lands in
      the regime (i.e. >=1 panel row with regime==R) -> its original_upb counted ONCE
      per regime it is at risk in (a per-window exposure base; a loan spanning two
      regimes contributes to both denominators; documented);
  predicted loss rate = [ sum over the SAME at-risk loan-months of P_model(X->5) *
      severity_bar * original_upb ] / (same denominator), where severity_bar is the
      mean loss-as-fraction-of-UPB estimated from CALM-era credit events ONLY
      (severity-stationarity assumption, documented and quantified against realised).
  under/over-prediction factor = predicted rate / realised rate.
Also reported: the frequency-only channel (expected CE count = sum P(X->5) vs realised
CE count) so the loss-rate gap is decomposed into a PD channel and a severity channel.

SIGN CONVENTION: static.actual_loss is Freddie's actual_loss_calculation, NEGATIVE for
a loss to the enterprise; we report loss magnitudes loss = -actual_loss (positive =
a loss). Deterministic (SEED=0), memory-bounded (one parquet row group = one
origination quarter, streamed; loans never cross quarters so per-group distinct-loan
accounting is exact).
"""
import glob
import json
import re
import time
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier

# ----- constants copied verbatim from 03_calibration_gse.py ------------------ #
PANEL = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/ukm4_parts_v3/panel.parquet")
PARTS = PANEL.parent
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
RES_CAP = 1_500_000    # reservoir cap per (transition, regime) for ICI

# ----- new constants for the two arms ---------------------------------------- #
# eval columns add property_state (spatial one-hot) — original_upb is already in NUMS
COLS_EVAL = ["loan_id", "from_state", "to_state", "regime", "property_state",
             "duration", "loan_age"] + NUMS
SPATIAL_TX = [(0, 1), (2, 5)]      # the two audited transitions
MIN_AT_RISK = 200                  # per property_state x regime inclusion threshold
# 03's OOT regime labels (calm held-out control) — used for spatial + A/B
REGIMES_SP = ["calm_control", "gfc", "post_gfc", "covid", "rate_shock", "post"]
OOR_SP = ["gfc", "post_gfc", "covid", "rate_shock", "post"]   # out-of-regime
# raw calendar regimes — used for portfolio loss accounting
REGIMES_PF = ["calm_pre", "gfc", "post_gfc", "covid", "rate_shock", "post"]
MODELS = ["mnl_hazard", "gbm", "mlp_hazard"]
# effective, gap-free regime boundaries from 02_build_panel.py (upper YYYYMM incl.)
REGIME_EDGES = [(200612, "calm_pre"), (201012, "gfc"), (202002, "post_gfc"),
                (202202, "covid"), (202412, "rate_shock")]

t0 = time.time()
rng = np.random.default_rng(SEED)


def regime_of(yyyymm: np.ndarray) -> np.ndarray:
    """Vectorised YYYYMM -> raw calendar regime (matches 02_build_panel)."""
    out = np.full(np.asarray(yyyymm).shape, "post", dtype=object)
    for upper, name in reversed(REGIME_EDGES):
        out[yyyymm <= upper] = name
    return out


def loan_hash(s):
    return pd.util.hash_pandas_object(s, index=False).to_numpy() % np.uint64(CTRL_MOD)


def feats(df, med, mu, sd):
    """VERBATIM from 03: 10 NUMS + duration + loan_age + from_state one-hot(1,2,3)."""
    X = df[NUMS].fillna(med).to_numpy(np.float64)
    X = np.hstack([X, df[["duration", "loan_age"]].to_numpy(np.float64)])
    for k in (1, 2, 3):
        X = np.hstack([X, (df["from_state"].to_numpy() == k).astype(np.float64)[:, None]])
    return (X - mu) / sd


def onehot_state(series: pd.Series, cats_index: dict) -> np.ndarray:
    """Deterministic property_state one-hot; unseen states -> all-zero row."""
    arr = np.zeros((len(series), len(cats_index)), dtype=np.float64)
    codes = series.map(cats_index)
    ok = codes.notna().to_numpy()
    if ok.any():
        arr[np.nonzero(ok)[0], codes[ok].astype(int).to_numpy()] = 1.0
    return arr


def predict(model, name, X, from_state):
    """VERBATIM from 03: MLP gets the downsample prior-correction on the cur->cur cell."""
    P = model.predict_proba(X)
    if name == "mlp_hazard":
        m0 = from_state == 0
        if m0.any():
            P0 = P[m0].copy()
            P0[:, 0] = P0[:, 0] / F_KEEP
            P0 = P0 / P0.sum(axis=1, keepdims=True)
            P[m0] = P0
    return P


def wilson(ev, n):
    if n == 0:
        return (None, None)
    z, p = 1.96, ev / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))


def ici(p, y):
    """VERBATIM from 03: isotonic-smoothed mean |observed - predicted|."""
    if len(p) < 100 or y.sum() < 5:
        return None
    iso = IsotonicRegression(y_min=0, y_max=1, out_of_bounds="clip").fit(p, y)
    return float(np.mean(np.abs(iso.predict(p) - p)))


# =========================================================================== #
# PASS A — build the calm-era training set (byte-identical to 03) + fit        #
# =========================================================================== #
pf = pq.ParquetFile(PANEL)
train_parts, w_parts = [], []
for batch in pf.iter_batches(batch_size=2_000_000, columns=COLS + ["property_state"]):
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

# property_state one-hot categories fixed from the (identical) calm training set
STATE_CATS = sorted(train["property_state"].dropna().unique().tolist())
cats_index = {s: i for i, s in enumerate(STATE_CATS)}
oh_train = onehot_state(train["property_state"], cats_index)
Xt_state = np.hstack([Xt, oh_train])
print(f"[A] training rows {len(train):,} (weighted N {w_train.sum():,.0f}); "
      f"class counts {np.bincount(yt, minlength=6).tolist()}; "
      f"property_state cats {len(STATE_CATS)}  ({time.time()-t0:.0f}s)", flush=True)
del train, Xt_raw, oh_train

# ----- fit the three families (verbatim) + the state-augmented GBM ----------- #
mnl = LogisticRegression(max_iter=300, C=1.0)
mnl.fit(Xt, yt, sample_weight=w_train)
print(f"[fit] mnl done ({time.time()-t0:.0f}s)", flush=True)
gbm = HistGradientBoostingClassifier(random_state=SEED, max_iter=200)
gbm.fit(Xt, yt, sample_weight=w_train)
print(f"[fit] gbm (base) done ({time.time()-t0:.0f}s)", flush=True)
gbm_state = HistGradientBoostingClassifier(random_state=SEED, max_iter=200)
gbm_state.fit(Xt_state, yt, sample_weight=w_train)
print(f"[fit] gbm (+property_state) done ({time.time()-t0:.0f}s)", flush=True)
mlp = MLPClassifier(hidden_layer_sizes=(64, 32), random_state=SEED, max_iter=40)
mlp.fit(Xt, yt)
print(f"[fit] mlp done ({time.time()-t0:.0f}s)", flush=True)
fitted = {"mnl_hazard": mnl, "gbm": gbm, "mlp_hazard": mlp}
del Xt, Xt_state, yt, w_train


# =========================================================================== #
# PASS B — one streamed evaluation over row groups (= origination quarters)     #
#   serves BOTH arms; loans never cross row groups, so per-group distinct-loan  #
#   accounting for the portfolio denominator is exact.                         #
# =========================================================================== #
# spatial residual accumulators: tx -> regime -> state -> [n, ev, sum_pred]
spatial = {f"{f}->{t}": {r: {} for r in REGIMES_SP} for f, t in SPATIAL_TX}
# A/B ICI reservoirs: tx -> regime -> {pb,yb (base), ps,ys (state)} (capped)
ab = {f"{f}->{t}": {r: {"pb": [], "yb": [], "ps": [], "ys": [], "cap": 0}
                    for r in REGIMES_SP} for f, t in SPATIAL_TX}
# portfolio predicted: model -> regime -> {sum_p_upb, sum_p, n_lm}
port_pred = {m: {r: {"sum_p_upb": 0.0, "sum_p": 0.0, "n_lm": 0}
                 for r in REGIMES_PF} for m in MODELS}
# portfolio at-risk denominator: regime -> {upb, n_loans}
port_denom = {r: {"upb": 0.0, "n_loans": 0} for r in REGIMES_PF}

n_rg = pf.metadata.num_row_groups
for i in range(n_rg):
    d = pf.read_row_group(i, columns=COLS_EVAL).to_pandas()
    d = d[d["to_state"] <= 5]
    if not len(d):
        continue
    reg_raw = d["regime"].to_numpy()                        # portfolio (6 calendar regimes)
    # 03 OOT remap for spatial/AB: calm_pre -> calm_control (hash==0) else DROP
    grp = d["regime"].copy()
    calm = grp == "calm_pre"
    if calm.any():
        ctrl = calm & (loan_hash(d["loan_id"]) == 0)
        grp = grp.mask(calm, None)
        grp = grp.mask(ctrl, "calm_control")
    grp_arr = grp.to_numpy()
    fs = d["from_state"].to_numpy()
    ts = d["to_state"].to_numpy()
    upb = d["original_upb"].to_numpy(np.float64)
    pstate = d["property_state"].to_numpy()
    X = feats(d, med, mu, sd)

    # ---- portfolio: predicted CE-loss ingredients over ALL loan-months ------ #
    for mname in MODELS:
        P = predict(fitted[mname], mname, X, fs)
        pce = P[:, 5]
        pce_upb = pce * upb
        for r in REGIMES_PF:
            mr = reg_raw == r
            if mr.any():
                acc = port_pred[mname][r]
                acc["sum_p_upb"] += float(pce_upb[mr].sum())
                acc["sum_p"] += float(pce[mr].sum())
                acc["n_lm"] += int(mr.sum())
    # base GBM full proba retained for the spatial arm (recompute once)
    P_gbm = gbm.predict_proba(X)

    # ---- portfolio: at-risk denominator (distinct loan per regime) ---------- #
    dd = pd.DataFrame({"loan_id": d["loan_id"].to_numpy(), "reg": reg_raw,
                       "upb": upb}).drop_duplicates(["loan_id", "reg"])
    g = dd.groupby("reg")["upb"].agg(["sum", "size"])
    for r, row in g.iterrows():
        if r in port_denom:
            port_denom[r]["upb"] += float(row["sum"])
            port_denom[r]["n_loans"] += int(row["size"])

    # ---- spatial + A/B: only grp-valid rows (calm held-out control) --------- #
    valid = pd.notna(grp_arr)
    if not valid.any():
        del X, P_gbm
        continue
    # state-augmented GBM predictions on the valid subset (A/B numerator model)
    Xv = X[valid]
    oh_v = onehot_state(pd.Series(pstate[valid]), cats_index)
    P_state_v = gbm_state.predict_proba(np.hstack([Xv, oh_v]))
    del oh_v, Xv
    gv = grp_arr[valid]
    fsv = fs[valid]
    tsv = ts[valid]
    psv = pstate[valid]
    P_gbm_v = P_gbm[valid]

    for f, t in SPATIAL_TX:
        key = f"{f}->{t}"
        mf = fsv == f
        if not mf.any():
            continue
        reg_f = gv[mf]
        st_f = psv[mf]
        y_f = (tsv[mf] == t).astype(np.float64)
        pb_f = P_gbm_v[mf, t]
        ps_f = P_state_v[mf, t]
        # spatial residuals: group by (regime, property_state)
        sf = pd.DataFrame({"reg": reg_f, "st": st_f, "y": y_f, "p": pb_f})
        agg = sf.groupby(["reg", "st"]).agg(n=("y", "size"), ev=("y", "sum"),
                                            sp=("p", "sum"))
        for (r, stt), row in agg.iterrows():
            if r not in spatial[key]:
                continue
            cell = spatial[key][r].setdefault(stt, [0, 0.0, 0.0])
            cell[0] += int(row["n"])
            cell[1] += float(row["ev"])
            cell[2] += float(row["sp"])
        # A/B reservoirs per regime (capped like 03)
        for r in REGIMES_SP:
            mr = reg_f == r
            if not mr.any():
                continue
            slot = ab[key][r]
            if slot["cap"] < RES_CAP:
                slot["pb"].append(pb_f[mr]); slot["yb"].append(y_f[mr])
                slot["ps"].append(ps_f[mr]); slot["ys"].append(y_f[mr])
                slot["cap"] += int(mr.sum())
    del X, P_gbm, P_gbm_v, P_state_v
    if (i + 1) % 20 == 0:
        print(f"[B] row group {i+1}/{n_rg}  ({time.time()-t0:.0f}s)", flush=True)
print(f"[B] streamed evaluation done ({time.time()-t0:.0f}s)", flush=True)


# =========================================================================== #
# ARM 1 reduce — spatial residual SD, worst states, A/B ICI delta              #
# =========================================================================== #
def resid_summary(cells: dict):
    """cells: state -> [n, ev, sp]; keep states with n>=MIN_AT_RISK."""
    rows = []
    for st, (n, ev, sp) in cells.items():
        if n >= MIN_AT_RISK:
            obs, pred = ev / n, sp / n
            rows.append((st, n, obs, pred, obs - pred))
    if not rows:
        return None
    n = np.array([r[1] for r in rows], float)
    res = np.array([r[4] for r in rows], float)
    wbar = float(np.average(res, weights=n))
    wsd = float(np.sqrt(np.average((res - wbar) ** 2, weights=n)))
    worst = sorted(rows, key=lambda r: -abs(r[4]))[:5]
    return {
        "n_states": len(rows),
        "at_risk_rows": int(n.sum()),
        "pop_weighted_mean_resid": wbar,
        "pop_weighted_sd_resid": wsd,
        "worst5": [{"state": w[0], "at_risk": int(w[1]), "obs": w[2],
                    "pred": w[3], "resid": w[4]} for w in worst],
    }


spatial_out = {}
for f, t in SPATIAL_TX:
    key = f"{f}->{t}"
    spatial_out[key] = {r: resid_summary(spatial[key][r]) for r in REGIMES_SP}

ab_out = {}
for f, t in SPATIAL_TX:
    key = f"{f}->{t}"
    ab_out[key] = {}
    for r in REGIMES_SP:
        slot = ab[key][r]
        if not slot["pb"]:
            ab_out[key][r] = None
            continue
        pb = np.concatenate(slot["pb"]); yb = np.concatenate(slot["yb"])
        ps = np.concatenate(slot["ps"]); ys = np.concatenate(slot["ys"])
        ib, is_ = ici(pb, yb), ici(ps, ys)
        ab_out[key][r] = {
            "n": int(len(pb)), "events": int(yb.sum()),
            "ici_base": ib, "ici_state": is_,
            "delta": (None if (ib is None or is_ is None) else is_ - ib),
        }


# =========================================================================== #
# ARM 2 reduce — realised vs predicted portfolio CE loss                       #
#   static side is small (856k loans); load once, in memory.                   #
# =========================================================================== #
scols = ["loan_id", "original_upb", "actual_loss", "terminal_state", "terminal_month"]
stat = pd.concat([pd.read_parquet(p, columns=scols)
                  for p in sorted(glob.glob(str(PARTS / "static_*.parquet")))],
                 ignore_index=True)
stat["loan_id"] = stat["loan_id"].astype(str)
ce = stat[stat["terminal_state"] == 5].copy()
ce["loss"] = -pd.to_numeric(ce["actual_loss"], errors="coerce")   # magnitude, +=loss
ce["reg"] = regime_of(ce["terminal_month"].to_numpy())
ce["sev"] = ce["loss"] / ce["original_upb"]

# calm-era severity (loss fraction of UPB) — the stationarity anchor
calm_ce = ce[(ce["reg"] == "calm_pre") & ce["loss"].notna() & (ce["original_upb"] > 0)]
sev_bar = float(calm_ce["sev"].mean())
severity_calm = {
    "n_calm_ce_with_loss": int(len(calm_ce)),
    "severity_bar_mean": sev_bar,
    "severity_calm_median": float(calm_ce["sev"].median()),
    "note": "severity = (-actual_loss)/original_upb over calm-era (<=200612) "
            "credit events with non-null loss; held FIXED across regimes (the "
            "severity-stationarity assumption).",
}

portfolio_out = {}
for r in REGIMES_PF:
    denom = port_denom[r]["upb"]
    cer = ce[ce["reg"] == r]
    cer_loss = cer[cer["loss"].notna()]
    realised_loss = float(cer_loss["loss"].sum())
    realised_rate = (realised_loss / denom) if denom > 0 else None
    realised_ce_total = int(len(cer))
    realised_ce_withloss = int(len(cer_loss))
    realised_sev = (float(cer_loss["loss"].sum() / cer_loss["original_upb"].sum())
                    if len(cer_loss) and cer_loss["original_upb"].sum() > 0 else None)
    models_r = {}
    for m in MODELS:
        sp_upb = port_pred[m][r]["sum_p_upb"]
        sp = port_pred[m][r]["sum_p"]
        pred_loss = sev_bar * sp_upb
        pred_rate = (pred_loss / denom) if denom > 0 else None
        factor = (pred_rate / realised_rate
                  if (pred_rate is not None and realised_rate not in (None, 0.0))
                  else None)
        count_factor = (sp / realised_ce_total
                        if realised_ce_total > 0 else None)
        models_r[m] = {
            "expected_ce_count": sp,                 # sum P(X->5) over at-risk loan-months
            "predicted_loss": pred_loss,
            "predicted_loss_rate": pred_rate,
            "over(1)_under(<1)_factor": factor,      # predicted / realised
            "expected_over_realised_ce_count": count_factor,   # PD-only channel
        }
    portfolio_out[r] = {
        "at_risk_loans": port_denom[r]["n_loans"],
        "at_risk_loan_months": port_pred["gbm"][r]["n_lm"],
        "at_risk_upb": denom,
        "realised_ce_loans_total": realised_ce_total,
        "realised_ce_loans_with_loss": realised_ce_withloss,
        "realised_loss": realised_loss,
        "realised_loss_rate": realised_rate,
        "realised_severity": realised_sev,           # loss / UPB of CE loans this regime
        "severity_vs_calm": (realised_sev / sev_bar
                             if realised_sev is not None else None),
        "models": models_r,
    }


# =========================================================================== #
# WRITE results/spatial_loss.json                                              #
# =========================================================================== #
OUT.mkdir(exist_ok=True)
payload = {
    "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
    "script": "05-paper-workspaces/UKM4-mortgage-multistate/code/05_spatial_loss.py",
    "seed": SEED, "f_keep": F_KEEP,
    "panel": str(PANEL),
    "training_rows": None,   # printed to log; identical to 03 (618,199)
    "arm1_spatial": {
        "transitions": [f"{f}->{t}" for f, t in SPATIAL_TX],
        "min_at_risk_per_state": MIN_AT_RISK,
        "regimes": REGIMES_SP,
        "residuals_by_transition_regime": spatial_out,
        "ab_property_state_ici": ab_out,
        "ab_note": "delta = ICI_state - ICI_base on identical held-out reservoirs; "
                   "negative = one-hot property_state IMPROVES calibration.",
    },
    "arm2_portfolio_loss": {
        "regimes": REGIMES_PF,
        "sign_convention": "loss = -actual_loss (Freddie actual_loss_calculation is "
                           "negative for a loss); rates are positive fractions of UPB.",
        "at_risk_definition": "a loan with >=1 non-absorbing panel loan-month whose "
                              "transition (to) month lands in the regime; its "
                              "original_upb counted once per regime it is at risk in "
                              "(per-window exposure; a loan can appear in >1 regime).",
        "severity_calm": severity_calm,
        "by_regime": portfolio_out,
        "caveats": [
            "SEVERITY-STATIONARITY: predicted loss holds loss-given-CE fixed at the "
            "calm-era mean; realised_severity per regime shows how far this fails "
            "(house-price collapse raised GFC/post-GFC severities well above calm).",
            "SAMPLED PANEL: ~8k loans/quarter, so credit events are sparse "
            "(calm 966, covid 126, rate_shock 229, post 75 CE loans); realised loss "
            "rates in thin regimes carry wide sampling error.",
            "calm_pre predicted loss is partially IN-SAMPLE (models trained on 4/5 of "
            "calm loans); gfc/post_gfc/covid/rate_shock/post are fully out-of-sample.",
            "expected CE count sums monthly hazards over at-risk months (actuarial "
            "expected-events); ~ cumulative P(CE) because monthly CE hazards are tiny.",
        ],
    },
}
(OUT / "spatial_loss.json").write_text(json.dumps(payload, indent=1, default=float))

# ----- console summary ------------------------------------------------------ #
print("\n=== ARM 1 SPATIAL: population-weighted SD of per-state residuals ===")
for key in [f"{f}->{t}" for f, t in SPATIAL_TX]:
    print(f"  transition {key}:")
    for r in REGIMES_SP:
        s = spatial_out[key][r]
        if s is None:
            print(f"    {r:12} (no states >= {MIN_AT_RISK})")
        else:
            print(f"    {r:12} SD={s['pop_weighted_sd_resid']:.4f}  "
                  f"mean_resid={s['pop_weighted_mean_resid']:+.4f}  "
                  f"n_states={s['n_states']}  worst="
                  f"{s['worst5'][0]['state']}({s['worst5'][0]['resid']:+.4f})")
print("\n=== ARM 1 A/B: property_state one-hot ICI delta (neg = improves) ===")
for key in [f"{f}->{t}" for f, t in SPATIAL_TX]:
    print(f"  transition {key}:")
    for r in REGIMES_SP:
        e = ab_out[key][r]
        if e is None or e["delta"] is None:
            print(f"    {r:12} (thin)")
        else:
            print(f"    {r:12} base={e['ici_base']:.4f} state={e['ici_state']:.4f} "
                  f"delta={e['delta']:+.4f}  (n={e['n']:,}, ev={e['events']})")
print(f"\n=== ARM 2 PORTFOLIO LOSS (severity_bar={sev_bar:.4f} from {len(calm_ce)} "
      f"calm CE) ===")
print(f"{'regime':12}{'atrisk_loans':>13}{'realised_rate':>15}"
      f"{'gbm_pred_rate':>15}{'factor':>9}{'real_sev':>10}")
for r in REGIMES_PF:
    p = portfolio_out[r]
    gp = p["models"]["gbm"]
    rr = p["realised_loss_rate"]
    pr = gp["predicted_loss_rate"]
    fa = gp["over(1)_under(<1)_factor"]
    rs = p["realised_severity"]
    print(f"{r:12}{p['at_risk_loans']:>13,}"
          f"{(f'{rr:.5f}' if rr is not None else 'na'):>15}"
          f"{(f'{pr:.5f}' if pr is not None else 'na'):>15}"
          f"{(f'{fa:.2f}' if fa is not None else 'na'):>9}"
          f"{(f'{rs:.3f}' if rs is not None else 'na'):>10}")
print(f"\nDONE in {round(time.time()-t0, 1)}s -> results/spatial_loss.json", flush=True)
