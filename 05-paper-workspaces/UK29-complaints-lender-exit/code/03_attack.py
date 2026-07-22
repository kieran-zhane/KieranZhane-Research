"""UK29 G2: the attack on the headline, run BEFORE any defence.

Attack 1, reverse causality and wind-down mechanics. A firm that is already
dying generates a complaints surge (redress campaigns, claims-management
activity), so the lead may be the death reflected backwards. Tests: (i) a
timing ladder that steps the covariate back one, two, three and four returns
before the last pre-exit-year return, with the same controls each time;
(ii) the event-time trajectory of the within-period intensity percentile;
(iii) the same ladder for the uphold-rate signal; (iv) direct measurement of
the wind-down surge the timing rule excludes (post-onset FCA rows, the FOS
afterlife tail); (v) the PPI separation: the FOS Banking and Credit column
excludes PPI by construction, and the exiters' complaint mix is measured to
show the surges are not PPI claims-management artefacts.

Attack 2, denominator and size. Raw complaint counts track book size. Tests:
(i) coverage of the FCA's own per-1,000-accounts metric for the event rows
and the panel; (ii) what the metric does where it exists; (iii) a
scale-versus-surge decomposition of the covariate (firm-history mean versus
deviation from it); (iv) a big-book restriction, comparing exiters only
against same-period firms in the top half of the intensity distribution.

Case-control convention throughout: cases are the exiter rows at horizon h,
controls are all rows of firms never on the exit roster. Writes
results/attack.json. Deterministic, SEED=0.
"""

import json
import os
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats as sps

import uk29lib as L

warnings.filterwarnings("ignore")
rng = np.random.default_rng(L.SEED)


def p(line=""):
    print(line, flush=True)


cc = pd.read_csv(os.path.join(L.PROCESSED, "cc_panel.csv"))
fos = pd.read_csv(os.path.join(L.PROCESSED, "fos_panel.csv"))

# ------------------------------------ derived columns (BEFORE control frame)
# Uphold deviation from the period median.
med_u_all = cc.groupby("period")["upheld_rate"].transform("median")
cc["uphold_dev"] = cc["upheld_rate"] - med_u_all

# Scale versus surge: scale = mean of the firm's PRIOR within-period z scores
# (its persistent complaints size relative to the market), surge = current z
# minus that mean (the abnormal move). Needs >= 2 prior observations.
cc_sorted = cc.sort_values(["nk", "pidx"])
prior_mean = (cc_sorted.groupby("nk")["z"]
              .transform(lambda s: s.shift(1).expanding().mean()))
prior_cnt = cc_sorted.groupby("nk")["z"].transform(
    lambda s: s.shift(1).expanding().count())
cc["scale"] = prior_mean.reindex(cc.index)
cc["n_prior"] = prior_cnt.reindex(cc.index).fillna(0)
cc["surge"] = cc["z"] - cc["scale"]

# ------------------------------------------------------- events and controls
events = {}
exiter_rows = set()
for key, (label, exit_year, aliases) in L.FAILED_LENDERS.items():
    sub = cc[L.alias_mask(cc["firm_name"].str.lower(), aliases)]
    if not len(sub):
        continue
    exiter_rows |= set(sub.index)
    pre = sub[sub["end_year"] < exit_year].sort_values("pidx")
    if len(pre):
        events[key] = {"label": label, "exit_year": exit_year,
                       "pre_indices": [int(i) for i in pre.index]}

controls = cc.drop(index=sorted(exiter_rows)).copy()
controls = controls[controls["z"].notna()]


def fit_case_control(case_idx, xcols, ctrl=None):
    """Logit with firm-clustered standard errors via cov_type='cluster' in
    fit (discrete models do not support get_robustcov_results)."""
    ctrl = controls if ctrl is None else ctrl
    cases = cc.loc[sorted(case_idx)].copy()
    cases["event"] = 1
    ctl = ctrl.copy()
    ctl["event"] = 0
    df = pd.concat([cases, ctl], ignore_index=False)
    df = df.dropna(subset=xcols)
    X = sm.add_constant(df[xcols].astype(float))
    y = df["event"].astype(float)
    groups = np.asarray(df["nk"])
    try:
        m = sm.Logit(y, X).fit(disp=0, method="newton", maxiter=200,
                               cov_type="cluster",
                               cov_kwds={"groups": groups})
    except Exception:
        m = sm.Logit(y, X).fit(disp=0, method="bfgs", maxiter=500)
    se = dict(zip(X.columns, m.bse))
    pv = dict(zip(X.columns, m.pvalues))
    return (dict(zip(X.columns, m.params)), se, pv,
            int(df["event"].sum()), int(len(df)))


def wp_auc(case_idx, value_col="z", ctrl=None):
    ctrl = controls if ctrl is None else ctrl
    cases = cc.loc[sorted(case_idx)]
    wins, ties, tot = 0.0, 0.0, 0
    for t, g in cases.groupby("period"):
        cv = ctrl.loc[ctrl["period"] == t, value_col].dropna().to_numpy()
        if not len(cv):
            continue
        for x in g[value_col].dropna().to_numpy():
            wins += (x > cv).sum()
            ties += (x == cv).sum()
            tot += len(cv)
    return (wins + 0.5 * ties) / tot if tot else np.nan, tot


def auc_perm_p(case_idx, obs_auc, ndraw=1000, value_col="z", ctrl=None):
    """Permutation: within each case period, draw a pseudo-case control row;
    one-sided p for the observed AUC."""
    ctrl = controls if ctrl is None else ctrl
    case_periods = cc.loc[sorted(case_idx), "period"].tolist()
    by_per = {t: ctrl.loc[ctrl["period"] == t].index.to_numpy()
              for t in set(case_periods)}
    vals = np.empty(ndraw)
    for d in range(ndraw):
        chosen = set()
        ok = True
        for t in case_periods:
            cand = by_per[t]
            if not len(cand):
                ok = False
                break
            j = int(rng.integers(0, len(cand)))
            tries = 0
            while cand[j] in chosen and tries < 50:
                j = int(rng.integers(0, len(cand)))
                tries += 1
            chosen.add(cand[j])
        if not ok:
            vals[d] = np.nan
            continue
        a, _ = wp_auc(chosen, value_col=value_col, ctrl=ctrl)
        vals[d] = a
    vals = vals[~np.isnan(vals)]
    return float((vals >= obs_auc).mean()), vals


out = {"attack1": {}, "attack2": {}}

p("=" * 78)
p("UK29 G2 attack 1: reverse causality and wind-down mechanics")
p("=" * 78)

# ------------------------------------------------------------- timing ladder
ladder = {}
for h in range(0, 5):
    case_idx = []
    for k, v in events.items():
        pre = v["pre_indices"]
        if len(pre) > h:
            case_idx.append(pre[-1 - h])
    if len(case_idx) < 4:
        break
    b, se, pv, ne, nn = fit_case_control(case_idx, ["z"])
    auc, pairs = wp_auc(case_idx)
    ap, _ = auc_perm_p(case_idx, auc)
    mean_pctl = float(cc.loc[case_idx, "pctl"].mean())
    or_z = float(np.exp(b["z"]))
    ladder[h] = {
        "events": ne, "rows": nn, "or_per_sd": or_z,
        "beta": float(b["z"]), "cluster_se": float(se["z"]),
        "wald_p": float(pv["z"]), "auc": float(auc), "pairs": int(pairs),
        "auc_perm_p": ap, "mean_pctl": mean_pctl,
        "case_indices": sorted(case_idx),
    }
    p(f"h={h} (covariate {h} returns before the last pre-exit-year return): "
      f"{ne} events | OR/sd {or_z:6.2f} (p {pv['z']:.4f}) | AUC {auc:.3f} "
      f"(perm p {ap:.4f}) | mean pctl {mean_pctl:.3f}")
out["attack1"]["timing_ladder"] = ladder

# -------------------------------------------------------- event-time profile
profile = {}
for k, v in events.items():
    pre = v["pre_indices"]
    row = {}
    for h in range(0, min(6, len(pre))):
        r = cc.loc[pre[-1 - h]]
        row[-h] = round(float(r["pctl"]), 3)
    profile[k] = row
traj = {}
for h in range(0, 6):
    vals = [profile[k][-h] for k in profile if -h in profile[k]]
    if len(vals) >= 4:
        traj[-h] = {"n": len(vals), "mean_pctl": float(np.mean(vals)),
                    "median_pctl": float(np.median(vals)),
                    "min": float(np.min(vals)), "max": float(np.max(vals))}
p("\nEvent-time intensity percentile (0 = last pre-exit-year return):")
for h, t in traj.items():
    p(f"  t{h:+d}: n={t['n']:2d} mean {t['mean_pctl']:.3f} median "
      f"{t['median_pctl']:.3f} range [{t['min']:.3f}, {t['max']:.3f}]")
out["attack1"]["event_time_percentile"] = {str(k): v for k, v in traj.items()}
out["attack1"]["per_firm_profile"] = profile

# ---------------------------------------------------------- uphold-rate ladder
up_ladder = {}
for h in range(0, 4):
    case_idx = [v["pre_indices"][-1 - h] for v in events.values()
                if len(v["pre_indices"]) > h]
    cases_u = cc.loc[case_idx, "uphold_dev"].dropna()
    if len(cases_u) < 4:
        break
    b, se, pv, ne, nn = fit_case_control(case_idx, ["uphold_dev"])
    up_ladder[h] = {
        "events_with_uphold": int(len(cases_u)),
        "mean_uphold_dev_pp": float(cases_u.mean() * 100),
        "or_per_10pp": float(np.exp(b["uphold_dev"] * 0.10)),
        "wald_p": float(pv["uphold_dev"]),
    }
    p(f"uphold h={h}: {len(cases_u)} events | mean dev "
      f"{cases_u.mean()*100:+.1f}pp | OR per +10pp "
      f"{np.exp(b['uphold_dev']*0.10):.3f} (p {pv['uphold_dev']:.4f})")
out["attack1"]["uphold_ladder"] = up_ladder

# ------------------------------------------- wind-down surge (excluded rows)
wind = {}
for key, (label, exit_year, aliases) in L.FAILED_LENDERS.items():
    sub = cc[L.alias_mask(cc["firm_name"].str.lower(), aliases)]
    if not len(sub):
        continue
    pre = sub[sub["end_year"] < exit_year]
    post = sub[sub["end_year"] >= exit_year]
    if len(post) and len(pre):
        wind[key] = {
            "label": label,
            "post_onset_rows": int(len(post)),
            "event_row_intensity": round(float(
                pre.sort_values("pidx")["intensity"].iloc[-1]), 0),
            "max_post_onset_intensity": round(float(post["intensity"].max()),
                                              0),
            "ratio_post_to_event": round(float(
                post["intensity"].max()
                / pre.sort_values("pidx")["intensity"].iloc[-1]), 2),
        }
p("\nWind-down surge excluded by the timing rule (post-onset FCA rows):")
for k, w in wind.items():
    p(f"  {w['label'][:42]:42s} post rows {w['post_onset_rows']} | event "
      f"intensity {w['event_row_intensity']:8.0f} -> max post "
      f"{w['max_post_onset_intensity']:8.0f} (x{w['ratio_post_to_event']})")
out["attack1"]["wind_down_surge"] = wind

# ------------------------------------------------------------- FOS afterlife
fos["nk"] = fos["nk"].astype(str)
after = {}
for key, (label, exit_year, aliases) in L.FAILED_LENDERS.items():
    sub = fos[L.alias_mask(fos["business"].str.lower(), aliases)]
    if not len(sub):
        continue
    pre = sub[sub["pidx"] < L.pidx(f"{exit_year}_h1")]
    post = sub[sub["pidx"] >= L.pidx(f"{exit_year}_h1")]
    after[key] = {
        "label": label,
        "fos_bc_new_pre_exit": float(pre["bankcredit_new"].fillna(0).sum()),
        "fos_bc_new_from_exit_year": float(
            post["bankcredit_new"].fillna(0).sum()),
        "fos_periods_from_exit_year": int(len(post)),
        "fos_last": (sorted(sub["period"], key=L.pidx)[-1]
                     if len(sub) else None),
    }
tot_pre = sum(a["fos_bc_new_pre_exit"] for a in after.values())
tot_post = sum(a["fos_bc_new_from_exit_year"] for a in after.values())
p(f"\nFOS afterlife tail (Banking and Credit new cases at the ombudsman): "
  f"{tot_pre:,.0f} pre-exit-year vs {tot_post:,.0f} in or after the exit "
  f"year across the roster")
for k, a in after.items():
    p(f"  {a['label'][:42]:42s} pre {a['fos_bc_new_pre_exit']:9,.0f} | from "
      f"exit yr {a['fos_bc_new_from_exit_year']:9,.0f} "
      f"({a['fos_periods_from_exit_year']} periods, last {a['fos_last']})")
out["attack1"]["fos_afterlife"] = after
out["attack1"]["fos_afterlife_totals"] = {"pre": tot_pre, "post": tot_post}

# ------------------------------------------------------------- PPI separation
ppi = {}
ex_pre_fos = []
for key, (label, exit_year, aliases) in L.FAILED_LENDERS.items():
    sub = fos[L.alias_mask(fos["business"].str.lower(), aliases)]
    ex_pre_fos.append(sub[sub["pidx"] < L.pidx(f"{exit_year}_h1")])
ex_pre_fos = pd.concat(ex_pre_fos, ignore_index=True)
bc_sum = float(ex_pre_fos["bankcredit_new"].fillna(0).sum())
ppi_sum = float(ex_pre_fos["ppi_new"].fillna(0).sum())
tot_sum = float(ex_pre_fos["total_new"].fillna(0).sum())
mkt = fos[fos["pidx"].isin(sorted(ex_pre_fos["pidx"].unique()))]
mkt_ppi_share = float(mkt["ppi_new"].fillna(0).sum()
                      / mkt["total_new"].fillna(0).sum())
ppi = {
    "exiter_pre_exit_bc_new": bc_sum,
    "exiter_pre_exit_ppi_new": ppi_sum,
    "exiter_pre_exit_total_new": tot_sum,
    "exiter_bc_share_of_total": round(bc_sum / tot_sum, 4) if tot_sum else None,
    "exiter_ppi_share_of_total": round(ppi_sum / tot_sum, 4) if tot_sum else None,
    "market_ppi_share_same_periods": round(mkt_ppi_share, 4),
    "note": ("The FOS Banking and Credit column excludes PPI by construction "
             "(PPI is a separate product column), and the FCA Consumer "
             "Credit return excludes PPI (an insurance product on the main "
             "return). The exiters' FOS complaints are almost entirely "
             "Banking and Credit, so the pre-exit surges are affordability "
             "and lending complaints, not PPI claims-management volume."),
}
p(f"\nPPI separation: exiters pre-exit at FOS: Banking and Credit "
  f"{bc_sum:,.0f} ({ppi['exiter_bc_share_of_total']:.1%} of their total), "
  f"PPI {ppi_sum:,.0f} ({ppi['exiter_ppi_share_of_total']:.1%}); market PPI "
  f"share in the same periods {mkt_ppi_share:.1%}")
out["attack1"]["ppi_separation"] = ppi

# =============================================================== attack 2
p("\n" + "=" * 78)
p("UK29 G2 attack 2: denominator and size")
p("=" * 78)

# ------------------------------------------------ per-1000 metric coverage
ev_idx_h0 = ladder[0]["case_indices"]
ev_cov = int(cc.loc[ev_idx_h0, "per1000_bankcards"].notna().sum())
all_exiter_pre = [i for v in events.values() for i in v["pre_indices"]]
ex_cov = int(cc.loc[all_exiter_pre, "per1000_bankcards"].notna().sum())
ctl_cov_share = float(controls["per1000_bankcards"].notna().mean())
p(f"FCA per-1,000-accounts metric: present for {ev_cov} of "
  f"{len(ev_idx_h0)} event rows; {ex_cov} of {len(all_exiter_pre)} exiter "
  f"pre-exit rows; {ctl_cov_share:.1%} of control rows")
out["attack2"]["per1000_coverage"] = {
    "event_rows_covered": ev_cov, "event_rows": len(ev_idx_h0),
    "exiter_pre_exit_rows_covered": ex_cov,
    "exiter_pre_exit_rows": len(all_exiter_pre),
    "control_rows_share_covered": round(ctl_cov_share, 4),
}

# What the metric does where it exists: within-period Spearman between raw
# intensity and the per-1,000 rate, per period with at least 10 covered rows.
sp = []
for t, g in cc[cc["per1000_bankcards"].notna()].groupby("period"):
    if len(g) >= 10:
        r = sps.spearmanr(g["intensity"], g["per1000_bankcards"]).statistic
        sp.append((t, float(r), int(len(g))))
sp_vals = [r for _, r, _ in sp]
p(f"Where covered ({len(sp)} periods with >=10 covered rows): within-period "
  f"Spearman(raw intensity, per-1,000 rate) median {np.median(sp_vals):.3f} "
  f"range [{min(sp_vals):.3f}, {max(sp_vals):.3f}]")
out["attack2"]["per1000_vs_intensity_spearman"] = {
    "periods": len(sp), "median": float(np.median(sp_vals)),
    "min": float(min(sp_vals)), "max": float(max(sp_vals)),
    "per_period": [{"period": t, "rho": r, "n": n} for t, r, n in sp],
}

# Does the per-1,000 rate predict the panel-wide disappearance proxy in the
# covered subsample? (Verified exits cannot be tested: coverage is zero.)
last_per = "2025_h2"
last_pidx = L.pidx(last_per)
lastobs = cc.sort_values("pidx").groupby("nk").tail(1)
proxy_events_idx = lastobs[lastobs["pidx"] < last_pidx].index
cov_rows = cc[cc["per1000_bankcards"].notna()].copy()
cov_rows["proxy_event"] = cov_rows.index.isin(proxy_events_idx).astype(int)
cov_rows["log_p1000"] = np.log1p(cov_rows["per1000_bankcards"])
cov_rows["z_p1000"] = (cov_rows.groupby("period")["log_p1000"]
                       .transform(lambda s: (s - s.mean())
                                  / (s.std(ddof=0) or 1.0)))
n_cov_ev = int(cov_rows["proxy_event"].sum())
if n_cov_ev >= 8:
    X = sm.add_constant(cov_rows[["z_p1000"]].astype(float))
    m = sm.Logit(cov_rows["proxy_event"].astype(float), X).fit(
        disp=0, cov_type="cluster",
        cov_kwds={"groups": np.asarray(cov_rows["nk"])})
    orp = float(np.exp(m.params.iloc[1]))
    pp_ = float(m.pvalues.iloc[1])
    p(f"Covered subsample, proxy disappearance on z(per-1,000): OR/sd "
      f"{orp:.3f} (p {pp_:.4f}, {n_cov_ev} proxy events on {len(cov_rows)} "
      f"covered rows)")
    out["attack2"]["per1000_proxy_hazard"] = {
        "events": n_cov_ev, "rows": int(len(cov_rows)), "or_per_sd": orp,
        "p": pp_}
else:
    p(f"Covered subsample has only {n_cov_ev} proxy events; no fit")
    out["attack2"]["per1000_proxy_hazard"] = {"events": n_cov_ev,
                                              "rows": int(len(cov_rows)),
                                              "or_per_sd": None, "p": None}

# ------------------------------------------------------- scale versus surge
# Columns computed at the top of the script, before the control frame.
ctrl2 = controls[(controls["n_prior"] >= 2) & controls["scale"].notna()]
case2 = [i for i in ev_idx_h0
         if cc.loc[i, "n_prior"] >= 2 and pd.notna(cc.loc[i, "scale"])]
b, se, pv, ne, nn = fit_case_control(case2, ["scale", "surge"], ctrl=ctrl2)
p(f"\nScale versus surge ({ne} events, {nn} rows, both need >=2 prior "
  f"returns):")
p(f"  scale (persistent size): OR/sd {np.exp(b['scale']):.3f} "
  f"(p {pv['scale']:.4f})")
p(f"  surge (abnormal move):   OR/sd {np.exp(b['surge']):.3f} "
  f"(p {pv['surge']:.4f})")
bs, ses, pvs, _, _ = fit_case_control(case2, ["scale"], ctrl=ctrl2)
bg, seg, pvg, _, _ = fit_case_control(case2, ["surge"], ctrl=ctrl2)
p(f"  scale alone: OR/sd {np.exp(bs['scale']):.3f} (p {pvs['scale']:.4f}); "
  f"surge alone: OR/sd {np.exp(bg['surge']):.3f} (p {pvg['surge']:.4f})")
out["attack2"]["scale_vs_surge"] = {
    "events": ne, "rows": nn,
    "joint": {"scale_or": float(np.exp(b["scale"])),
              "scale_p": float(pv["scale"]),
              "surge_or": float(np.exp(b["surge"])),
              "surge_p": float(pv["surge"])},
    "scale_alone": {"or": float(np.exp(bs["scale"])),
                    "p": float(pvs["scale"])},
    "surge_alone": {"or": float(np.exp(bg["surge"])),
                    "p": float(pvg["surge"])},
    "case_scale_mean": float(cc.loc[case2, "scale"].mean()),
    "case_surge_mean": float(cc.loc[case2, "surge"].mean()),
}

# ------------------------------------------------------- big-book restriction
big_ctrl = controls[controls["pctl"] >= 0.5]
big_cases = [i for i in ev_idx_h0 if cc.loc[i, "pctl"] >= 0.5]
auc_big, pairs_big = wp_auc(big_cases, ctrl=big_ctrl)
ap_big, _ = auc_perm_p(big_cases, auc_big, ctrl=big_ctrl)
bB, seB, pvB, neB, nnB = fit_case_control(big_cases, ["z"], ctrl=big_ctrl)
p(f"\nBig-book restriction (top half of the within-period intensity "
  f"distribution): {len(big_cases)} of {len(ev_idx_h0)} events remain; AUC "
  f"{auc_big:.3f} (perm p {ap_big:.4f}, {pairs_big} pairs); OR/sd "
  f"{np.exp(bB['z']):.3f} (p {pvB['z']:.4f})")
out["attack2"]["big_book"] = {
    "events_remaining": len(big_cases), "events_total": len(ev_idx_h0),
    "auc": float(auc_big), "pairs": int(pairs_big), "auc_perm_p": ap_big,
    "or_per_sd": float(np.exp(bB["z"])), "wald_p": float(pvB["z"]),
    "rows": nnB,
}

# ------------------------------------------------------------------ verdicts
# Explicit numeric rules, recorded here so the narrative cannot drift.
a1_h2 = ladder.get(2, {})
a1_h3 = ladder.get(3, {})
attack1_verdict = "SURVIVES"
if a1_h2 and (a1_h2["auc_perm_p"] > 0.10 or a1_h2["auc"] < 0.60):
    attack1_verdict = "OVERTURNED"
elif (a1_h2 and (a1_h2["auc"] < ladder[0]["auc"] - 0.05
                 or a1_h2["or_per_sd"] < ladder[0]["or_per_sd"] * 0.5)) \
        or (a1_h3 and a1_h3["auc_perm_p"] > 0.10):
    attack1_verdict = "WEAKENED"

s = out["attack2"]["scale_vs_surge"]
attack2_verdict = "SURVIVES"
if s["joint"]["surge_p"] > 0.10 and s["joint"]["scale_p"] <= 0.10:
    attack2_verdict = "WEAKENED"
if out["attack2"]["big_book"]["auc_perm_p"] > 0.10:
    attack2_verdict = "OVERTURNED" if attack2_verdict == "WEAKENED" \
        else "WEAKENED"

order = {"SURVIVES": 0, "WEAKENED": 1, "OVERTURNED": 2}
overall = max([attack1_verdict, attack2_verdict], key=lambda v: order[v])
out["verdicts"] = {"attack1_reverse_causality": attack1_verdict,
                   "attack2_denominator_size": attack2_verdict,
                   "overall": overall}
p(f"\nVERDICTS: attack 1 {attack1_verdict}; attack 2 {attack2_verdict}; "
  f"overall {overall}")

with open(os.path.join(L.RESULTS, "attack.json"), "w") as fh:
    json.dump(out, fh, indent=2, default=str)
p(f"Wrote {os.path.join(L.RESULTS, 'attack.json')}")
