"""UK29 G2: the abstract-carrying statistic, named and computed BEFORE the
attack.

THE STATISTIC. The verified-exit hazard ratio on complaints intensity: the
odds ratio for verified exit per one within-period standard deviation of log
exposure-adjusted complaints volume, from a pooled discrete-time logistic
hazard on the FCA consumer-credit firm-period panel. The event is one of the
named, publicly dated lender failures (the Stage-0 roster; administration,
scheme of arrangement, or announced wind-down), attached to the firm's last
complaints return whose reporting window ends before the exit year, so the
covariate is always measured strictly before the exit year. Companions
computed alongside, before the attack: the within-period exit-versus-survivor
rank statistic (AUC), the top-quintile concentration of exits with a Wilson
interval, and the Schoenfeld minimum detectable hazard ratio for the event
count. Inference: firm-clustered Wald and a within-period label-permutation
null (seeded, deterministic).

Writes results/headline.json.
"""

import json
import os
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm

import uk29lib as L

warnings.filterwarnings("ignore")
rng = np.random.default_rng(L.SEED)


def p(line=""):
    print(line, flush=True)


cc = pd.read_csv(os.path.join(L.PROCESSED, "cc_panel.csv"))

# ------------------------------------------------------------ event definition
events = {}
post_onset_rows = []
for key, (label, exit_year, aliases) in L.FAILED_LENDERS.items():
    sub = cc[L.alias_mask(cc["firm_name"].str.lower(), aliases)]
    if not len(sub):
        continue
    pre = sub[sub["end_year"] < exit_year].sort_values("pidx")
    post = sub[sub["end_year"] >= exit_year]
    post_onset_rows.extend(post.index.tolist())
    if len(pre):
        events[key] = {"label": label, "exit_year": exit_year,
                       "event_index": int(pre.index[-1]),
                       "pre_indices": [int(i) for i in pre.index],
                       "nk": pre["nk"].iloc[-1] if "nk" in pre else None}

event_idx = [v["event_index"] for v in events.values()]
exiter_all_idx = set()
for v in events.values():
    exiter_all_idx |= set(v["pre_indices"])
exiter_all_idx |= set(post_onset_rows)

# Risk set: every firm-period row except exiters' rows in or after the exit
# year (post-onset). Exiters' earlier pre-exit rows remain in the risk set as
# non-events (they were at risk and did not exit within the next year).
risk = cc.drop(index=post_onset_rows).copy()
risk["event"] = 0
risk.loc[risk.index.isin(event_idx), "event"] = 1

n_events = int(risk["event"].sum())
n_rows = int(len(risk))
n_firms = int(risk["nk"].nunique())

p("=" * 78)
p("UK29 G2 headline: verified-exit hazard on complaints intensity")
p("=" * 78)
p(f"Risk set: {n_rows} firm-period rows, {n_firms} firms; events: {n_events} "
  f"(verified exits with a return ending before the exit year); "
  f"{len(post_onset_rows)} post-onset exiter rows excluded")

rate, rlo, rhi = L.wilson(n_events, n_rows)
p(f"Positive class rate: {rate:.4%} (Wilson 95% {rlo:.4%} to {rhi:.4%})")

# ------------------------------------------------------------------- the logit


def fit_logit(df, xcols, cluster="nk"):
    """Logit with firm-clustered standard errors (cov_type='cluster' passed
    to fit, which discrete models support; get_robustcov_results does not
    exist for them). Falls back to plain MLE standard errors only if the
    clustered fit fails, and flags it."""
    X = sm.add_constant(df[xcols].astype(float))
    y = df["event"].astype(float)
    groups = np.asarray(df[cluster])
    try:
        m = sm.Logit(y, X).fit(disp=0, method="newton", maxiter=200,
                               cov_type="cluster",
                               cov_kwds={"groups": groups})
        cluster_ok = True
    except Exception:
        m = sm.Logit(y, X).fit(disp=0, method="bfgs", maxiter=500)
        cluster_ok = False
    se = dict(zip(X.columns, m.bse))
    pv = dict(zip(X.columns, m.pvalues))
    b = dict(zip(X.columns, m.params))
    b["_cluster_ok"] = cluster_ok
    return m, b, se, pv


risk_z = risk[risk["z"].notna()].copy()
m0, b0, se0, pv0 = fit_logit(risk_z, ["z"])
beta = float(b0["z"])
se_b = float(se0["z"])
or_z = float(np.exp(beta))
ci_lo, ci_hi = float(np.exp(beta - 1.96 * se_b)), float(np.exp(beta + 1.96 * se_b))
p(f"\nLogit: event ~ z(log intensity within period)")
p(f"  beta = {beta:.4f}, cluster se = {se_b:.4f}")
p(f"  ODDS RATIO PER 1 SD = {or_z:.3f} (Wald 95% {ci_lo:.3f} to {ci_hi:.3f}),"
  f" p = {pv0['z']:.2e}")

# ------------------------------------------------- permutation null (seeded)
# Within each event period, reassign the event label to a uniformly chosen
# firm-row among the risk-set rows of that period; refit; two-sided p on beta.
by_period = {t: g.index.to_numpy() for t, g in risk_z.groupby("period")}
event_periods = risk_z.loc[risk_z["event"] == 1, "period"].tolist()

NPERM = 2000
perm_betas = np.empty(NPERM)
work = risk_z.copy()
for d in range(NPERM):
    work["event"] = 0
    chosen = set()
    for t in event_periods:
        cand = by_period[t]
        j = int(rng.integers(0, len(cand)))
        while cand[j] in chosen:
            j = int(rng.integers(0, len(cand)))
        chosen.add(cand[j])
    work.loc[list(chosen), "event"] = 1
    try:
        Xp = sm.add_constant(work[["z"]].astype(float))
        mp = sm.Logit(work["event"].astype(float), Xp).fit(disp=0,
                                                           method="newton",
                                                           maxiter=100)
        perm_betas[d] = mp.params.iloc[1]
    except Exception:
        perm_betas[d] = np.nan
perm_betas = perm_betas[~np.isnan(perm_betas)]
perm_p = float((np.abs(perm_betas) >= abs(beta)).mean())
p(f"  Permutation null ({len(perm_betas)} draws, within-period label swap): "
  f"two-sided p = {perm_p:.4f} "
  f"(null beta 95th pct {np.percentile(np.abs(perm_betas), 95):.3f}, "
  f"max {np.abs(perm_betas).max():.3f})")

# ------------------------------------------------------------ within-period AUC


def within_period_auc(df, case_mask, value_col="z"):
    """P(case > control) within the same period, pooled over all pairs."""
    wins, ties, tot = 0.0, 0.0, 0
    for t, g in df.groupby("period"):
        cases = g.loc[case_mask.reindex(g.index).fillna(False), value_col]
        ctrls = g.loc[~case_mask.reindex(g.index).fillna(False), value_col]
        if not len(cases) or not len(ctrls):
            continue
        cv = ctrls.to_numpy()
        for x in cases.to_numpy():
            wins += (x > cv).sum()
            ties += (x == cv).sum()
            tot += len(cv)
    return (wins + 0.5 * ties) / tot if tot else np.nan, tot


case_mask = risk_z["event"] == 1
auc, n_pairs = within_period_auc(risk_z, case_mask)
p(f"\nWithin-period AUC (P[exiting firm outranks same-period survivor] on "
  f"intensity): {auc:.4f} over {n_pairs} pairs")

perm_aucs = np.empty(NPERM)
for d in range(NPERM):
    chosen = set()
    for t in event_periods:
        cand = by_period[t]
        j = int(rng.integers(0, len(cand)))
        while cand[j] in chosen:
            j = int(rng.integers(0, len(cand)))
        chosen.add(cand[j])
    mask = risk_z.index.isin(chosen)
    a, _ = within_period_auc(risk_z, pd.Series(mask, index=risk_z.index))
    perm_aucs[d] = a
auc_p = float((perm_aucs >= auc).mean())
p(f"  Permutation null: one-sided p = {auc_p:.4f} "
  f"(null median {np.median(perm_aucs):.3f}, 95th pct "
  f"{np.percentile(perm_aucs, 95):.3f}, max {perm_aucs.max():.3f})")

# --------------------------------------------------- concentration + companions
ev_rows = risk_z[risk_z["event"] == 1]
top_q = int((ev_rows["pctl"] >= 0.8).sum())
share, wlo, whi = L.wilson(top_q, len(ev_rows))
p(f"\nTop-quintile concentration: {top_q} of {len(ev_rows)} exiting firms sat"
  f" in the top complaints-intensity quintile of their event period: "
  f"{share:.1%} (Wilson 95% {wlo:.1%} to {whi:.1%}; base rate 20%)")

top_d = int((ev_rows["pctl"] >= 0.9).sum())
share_d, wlo_d, whi_d = L.wilson(top_d, len(ev_rows))
p(f"Top-decile concentration: {top_d} of {len(ev_rows)}: {share_d:.1%} "
  f"(Wilson 95% {wlo_d:.1%} to {whi_d:.1%}; base rate 10%)")

# Companion: uphold-rate deviation from the period median, alone and with z.
risk_u = risk_z[risk_z["upheld_rate"].notna()].copy()
med_u = risk_u.groupby("period")["upheld_rate"].transform("median")
risk_u["uphold_dev"] = risk_u["upheld_rate"] - med_u
mu, bu, seu, pvu = fit_logit(risk_u, ["uphold_dev"])
or_u10 = float(np.exp(bu["uphold_dev"] * 0.10))
mb, bb, seb, pvb = fit_logit(risk_u, ["z", "uphold_dev"])
p(f"\nCompanion, firm-reported uphold rate (deviation from period median):")
p(f"  alone: OR per +10pp = {or_u10:.3f} (p = {pvu['uphold_dev']:.3f}, "
  f"{int(risk_u['event'].sum())} events on {len(risk_u)} rows)")
p(f"  with z: z beta {bb['z']:.3f} (p {pvb['z']:.3f}), uphold OR per +10pp "
  f"{float(np.exp(bb['uphold_dev'] * 0.10)):.3f} (p {pvb['uphold_dev']:.3f})")

mde = L.mde_hazard_ratio(n_events)
p(f"\nMDE (Schoenfeld, {n_events} events, standardised covariate): smallest "
  f"detectable hazard ratio {mde:.3f}")

ev_detail = {}
for k, v in events.items():
    r = cc.loc[v["event_index"]]
    ev_detail[k] = {
        "label": v["label"], "exit_year": v["exit_year"],
        "event_period": r["period"],
        "intensity_6m_equiv": round(float(r["intensity"]), 1),
        "months_window": float(r["months"]),
        "z": round(float(r["z"]), 3),
        "pctl": round(float(r["pctl"]), 4),
        "upheld_rate": (round(float(r["upheld_rate"]), 4)
                        if pd.notna(r["upheld_rate"]) else None),
    }
    p(f"  {v['label'][:42]:42s} @ {r['period']}: intensity "
      f"{r['intensity']:8.0f}, z {r['z']:+.2f}, pctl {r['pctl']:.3f}")

out = {
    "statistic_name": ("Verified-exit hazard ratio on complaints intensity: "
                       "odds ratio for verified lender exit per one "
                       "within-period standard deviation of log "
                       "exposure-adjusted complaints volume, pooled "
                       "discrete-time logistic hazard, event measured on the "
                       "last return ending before the exit year"),
    "risk_set_rows": n_rows, "risk_set_firms": n_firms,
    "events": n_events, "post_onset_rows_excluded": len(post_onset_rows),
    "positive_class_rate": rate,
    "positive_class_rate_wilson": [rlo, rhi],
    "logit": {"beta": beta, "cluster_se": se_b,
              "cluster_se_ok": bool(b0.get("_cluster_ok")),
              "or_per_sd": or_z,
              "wald_ci": [ci_lo, ci_hi], "wald_p": float(pv0["z"]),
              "perm_p_two_sided": perm_p, "perm_draws": int(len(perm_betas)),
              "perm_abs_beta_p95": float(np.percentile(np.abs(perm_betas),
                                                       95)),
              "perm_abs_beta_max": float(np.abs(perm_betas).max())},
    "auc": {"value": float(auc), "pairs": int(n_pairs),
            "perm_p_one_sided": auc_p,
            "perm_null_median": float(np.median(perm_aucs)),
            "perm_null_p95": float(np.percentile(perm_aucs, 95)),
            "perm_null_max": float(perm_aucs.max())},
    "concentration": {
        "top_quintile": {"k": top_q, "n": int(len(ev_rows)),
                         "share": share, "wilson": [wlo, whi]},
        "top_decile": {"k": top_d, "n": int(len(ev_rows)),
                       "share": share_d, "wilson": [wlo_d, whi_d]}},
    "uphold_companion": {
        "alone_or_per_10pp": or_u10, "alone_p": float(pvu["uphold_dev"]),
        "with_z": {"z_beta": float(bb["z"]), "z_p": float(pvb["z"]),
                   "uphold_or_per_10pp": float(np.exp(bb["uphold_dev"]
                                                      * 0.10)),
                   "uphold_p": float(pvb["uphold_dev"])},
        "rows": int(len(risk_u)), "events": int(risk_u["event"].sum())},
    "mde_hazard_ratio": mde,
    "event_detail": ev_detail,
    "exit_definition": ("Verified exit = one of the 13 named lender failures "
                        "in the Stage-0 roster, dated at year granularity by "
                        "public record (administration or liquidation filings "
                        "at Companies House and Gazette notices; scheme of "
                        "arrangement and division closure for Provident and "
                        "Greenwood; announced managed wind-down for Amigo; "
                        "cessation or authorisation lapse for Active "
                        "Securities, Oakam and Bamboo). Greenwood Personal "
                        "Credit never appears on the FCA Consumer Credit "
                        "sheet, so 12 of 13 events are usable. Half-year "
                        "dating needs the FCA Register layer, a user-side "
                        "unblock; year granularity is used and complaints "
                        "are measured strictly before the exit year."),
}
with open(os.path.join(L.RESULTS, "headline.json"), "w") as fh:
    json.dump(out, fh, indent=2, default=str)
p(f"\nWrote {os.path.join(L.RESULTS, 'headline.json')}")
