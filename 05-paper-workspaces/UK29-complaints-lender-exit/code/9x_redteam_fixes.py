"""UK29 red-team fixes: every recomputation mandated by the review round.

Implements, against the stored panel (data/processed/cc_panel.csv), the items
raised by the adversarial verifier and the two referees:

F1  exact separation counts (the 25-versus-26 row claim).
F2  uphold harmonisation counts (the 2,104 + 525 = 2,629 versus 2,627 claim).
F3  uphold medians with the comparator labelled correctly (row level versus
    firm level).
F4  full inference for every timing-ladder rung: firm-clustered Wald CI, a
    within-period label-permutation null for the COEFFICIENT (2,000 draws,
    two-sided, add-one convention), the AUC permutation null re-run at 2,000
    draws (one-sided, add-one), an event-resampling bootstrap CI for the AUC,
    a Firth penalised fit as the small-sample sensitivity, exact win counts,
    and the Schoenfeld MDE at the rung's own event count.
F5  headline inference completed: firm-level permutation null (exit identities
    reassigned to distinct firms, pseudo post-onset rows dropped per draw),
    add-one restatement of the stored row-level permutation p, Firth fit,
    firm-cluster bootstrap percentile CI, AUC event bootstrap.
F6  the balanced-composition ladder: the 11 firms observable at every horizon
    h = 0..4 (Wonga drops: only 3 pre-exit returns).
F7  sensitivity sets: leave-one-event-out at h = 4, h = 4 without Amigo,
    leave-one-type-out (event-type heterogeneity).
F8  calendar gaps: event return end and h = 4 return end to the exit year.
F9  firm-group dependence across the 12 events.
F10 window-source audit for exiter rows; Wonga's first appearance.
F11 Firth sensitivity for the scale-versus-surge joint model.

Writes results/redteam_fixes.json. Deterministic, SEED=0. Python only.
"""

import json
import os
import time
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats as sps

import uk29lib as L

warnings.filterwarnings("ignore")
rng = np.random.default_rng(L.SEED)
T0 = time.time()


def p(line=""):
    print(line, flush=True)


def addone(r, B):
    """Monte Carlo p with the add-one convention: (r + 1) / (B + 1)."""
    return float((r + 1) / (B + 1))


cc = pd.read_csv(os.path.join(L.PROCESSED, "cc_panel.csv"))

# ---------------------------------------------------------------- fast logit


def sigmoid(eta):
    return 1.0 / (1.0 + np.exp(-np.clip(eta, -30, 30)))


def newton_logit(X, y, maxiter=60, tol=1e-9):
    b = np.zeros(X.shape[1])
    for _ in range(maxiter):
        pr = sigmoid(X @ b)
        W = pr * (1 - pr)
        g = X.T @ (y - pr)
        H = (X * W[:, None]).T @ X
        try:
            delta = np.linalg.solve(H, g)
        except np.linalg.LinAlgError:
            return b, False
        b = b + delta
        if np.max(np.abs(delta)) < tol:
            return b, True
    return b, True


def firth_logit(X, y, maxiter=200, tol=1e-10):
    """Firth penalised logistic regression (Jeffreys prior). Returns the
    coefficient vector and Wald-type standard errors from the penalised
    information at convergence."""
    b = np.zeros(X.shape[1])
    XtWX = None
    for _ in range(maxiter):
        pr = sigmoid(X @ b)
        W = pr * (1 - pr)
        XtWX = (X * W[:, None]).T @ X
        Inv = np.linalg.inv(XtWX)
        h = np.einsum("ij,jk,ik->i", X, Inv, X) * W
        U = X.T @ (y - pr + h * (0.5 - pr))
        delta = Inv @ U
        b = b + delta
        if np.max(np.abs(delta)) < tol:
            break
    se = np.sqrt(np.diag(np.linalg.inv(XtWX)))
    return b, se


def cluster_fit(df, xcols):
    """statsmodels logit with firm-clustered SEs (same convention as
    03_attack.py fit_case_control)."""
    X = sm.add_constant(df[xcols].astype(float))
    y = df["event"].astype(float)
    m = sm.Logit(y, X).fit(disp=0, method="newton", maxiter=200,
                           cov_type="cluster",
                           cov_kwds={"groups": np.asarray(df["nk"])})
    b = dict(zip(X.columns, m.params))
    se = dict(zip(X.columns, m.bse))
    pv = dict(zip(X.columns, m.pvalues))
    return b, se, pv


# ------------------------------------------------------- events and controls
events = {}
exiter_rows = set()
post_onset_rows = []
for key, (label, exit_year, aliases) in L.FAILED_LENDERS.items():
    sub = cc[L.alias_mask(cc["firm_name"].str.lower(), aliases)]
    if not len(sub):
        continue
    exiter_rows |= set(sub.index)
    pre = sub[sub["end_year"] < exit_year].sort_values("pidx")
    post = sub[sub["end_year"] >= exit_year]
    post_onset_rows.extend(post.index.tolist())
    if len(pre):
        events[key] = {"label": label, "exit_year": exit_year,
                       "pre_indices": [int(i) for i in pre.index]}

controls = cc.drop(index=sorted(exiter_rows)).copy()
controls = controls[controls["z"].notna()]

EVENT_TYPE = {
    "wonga": "administration", "casheuronet": "administration",
    "curo transatlantic": "administration", "elevate credit": "administration",
    "myjar": "administration", "morses club": "administration",
    "instant cash loans": "cva_wind_down",
    "provident personal credit": "scheme_division_closure",
    "amigo": "announced_wind_down",
    "active securities": "cessation_lapse", "oakam": "cessation_lapse",
    "bamboo": "cessation_lapse",
}

out = {"seed": L.SEED, "draws": 2000}

# ============================================================ F1 separation
ev_h0 = {k: v["pre_indices"][-1] for k, v in events.items()}
ev_z = cc.loc[list(ev_h0.values()), "z"]
zmax_ev = float(ev_z.max())
n_strict = int((cc["z"] > zmax_ev).sum())
n_geq = int((cc["z"] >= zmax_ev).sum())
out["F1_separation_counts"] = {
    "max_event_z": zmax_ev,
    "rows_strictly_above": n_strict,
    "rows_at_or_above_including_event_row": n_geq,
    "panel_max_z": float(cc["z"].max()),
}
p(f"F1 separation: max event z {zmax_ev:.4f}; {n_strict} rows strictly "
  f"above; panel max {cc['z'].max():.4f}")

# ============================================================ F2 uphold counts
n_rate = int(cc["upheld_rate"].notna().sum())
by_src = cc.loc[cc["upheld_rate"].notna(), "upheld_src"].value_counts()
n_label_nan = int(((cc["upheld_src"] != "missing")
                   & cc["upheld_rate"].isna()).sum())
out["F2_uphold_counts"] = {
    "rows_with_harmonised_rate": n_rate,
    "of_which_fraction_form": int(by_src.get("fraction", 0)),
    "of_which_from_counts": int(by_src.get("from_counts", 0)),
    "rows_with_source_label_but_nan_rate": n_label_nan,
}
p(f"F2 uphold: {n_rate} rows with a rate = "
  f"{int(by_src.get('fraction', 0))} fraction + "
  f"{int(by_src.get('from_counts', 0))} from counts; "
  f"{n_label_nan} labelled rows carry no rate after aggregation")

# ============================================================ F3 uphold medians
last3 = {}
for key, v in events.items():
    pre = cc.loc[v["pre_indices"]].sort_values("pidx")
    last3[key] = pre.tail(3)
ex_rows3 = pd.concat(last3.values())
ex_periods = sorted(ex_rows3["period"].unique(), key=L.pidx)
exiter_nks = set(cc.loc[sorted(exiter_rows), "nk"])
ctl_rows3 = cc[cc["period"].isin(ex_periods) & ~cc["nk"].isin(exiter_nks)]
mw = sps.mannwhitneyu(ex_rows3["upheld_rate"].dropna(),
                      ctl_rows3["upheld_rate"].dropna(),
                      alternative="two-sided")
out["F3_uphold_medians"] = {
    "exiter_row_level_median": float(ex_rows3["upheld_rate"].median()),
    "control_row_level_median": float(ctl_rows3["upheld_rate"].median()),
    "control_firm_level_median": float(
        ctl_rows3.groupby("nk")["upheld_rate"].median().median()),
    "mannwhitney_row_level_p": float(mw.pvalue),
}
p(f"F3 medians: exiter rows {ex_rows3['upheld_rate'].median():.4f}; control "
  f"rows {ctl_rows3['upheld_rate'].median():.4f}; control firm-level "
  f"{ctl_rows3.groupby('nk')['upheld_rate'].median().median():.4f}")

# ================================================= AUC machinery (fast, exact)
ctrl_by_per = {t: np.sort(g["z"].dropna().to_numpy())
               for t, g in controls.groupby("period")}


def case_counts(idx):
    """Per-case (wins, ties, n) against same-period controls."""
    rows = []
    for i in idx:
        t = cc.at[i, "period"]
        x = cc.at[i, "z"]
        cv = ctrl_by_per.get(t, np.array([]))
        lo = np.searchsorted(cv, x, "left")
        hi = np.searchsorted(cv, x, "right")
        rows.append((float(lo), float(hi - lo), float(len(cv))))
    return np.array(rows)


def auc_from_counts(counts):
    tot = counts[:, 2].sum()
    return float((counts[:, 0] + 0.5 * counts[:, 1]).sum() / tot), tot


def auc_boot_ci(counts, ndraw=2000):
    n = len(counts)
    vals = np.empty(ndraw)
    for d in range(ndraw):
        pick = rng.integers(0, n, size=n)
        c = counts[pick]
        vals[d] = (c[:, 0] + 0.5 * c[:, 1]).sum() / c[:, 2].sum()
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]


# ================================================= F4 ladder full inference
def make_frame(case_idx):
    cases = cc.loc[sorted(case_idx)].copy()
    cases["event"] = 1
    ctl = controls.copy()
    ctl["event"] = 0
    df = pd.concat([cases, ctl]).dropna(subset=["z"])
    return df


def perm_beta(df, ndraw=2000):
    """Within-period label permutation for the coefficient on z: for each
    case period, one pseudo-case drawn uniformly among that period's rows in
    the case-control frame (real case rows included as candidates)."""
    case_periods = df.loc[df["event"] == 1, "period"].tolist()
    Xall = np.column_stack([np.ones(len(df)), df["z"].to_numpy(float)])
    posix = {t: np.flatnonzero((df["period"] == t).to_numpy())
             for t in set(case_periods)}
    betas = np.empty(ndraw)
    for d in range(ndraw):
        y = np.zeros(len(df))
        chosen = set()
        for t in case_periods:
            cand = posix[t]
            j = int(rng.integers(0, len(cand)))
            tries = 0
            while cand[j] in chosen and tries < 50:
                j = int(rng.integers(0, len(cand)))
                tries += 1
            chosen.add(cand[j])
        y[list(chosen)] = 1.0
        b, _ = newton_logit(Xall, y)
        betas[d] = b[1]
    return betas


def auc_perm(case_idx, obs_auc, ndraw=2000):
    """Same scheme as 03_attack.py auc_perm_p, at 2,000 draws, one-sided."""
    case_periods = cc.loc[sorted(case_idx), "period"].tolist()
    by_per = {t: controls.loc[controls["period"] == t].index.to_numpy()
              for t in set(case_periods)}
    vals = np.empty(ndraw)
    for d in range(ndraw):
        chosen = []
        seen = set()
        for t in case_periods:
            cand = by_per[t]
            j = int(rng.integers(0, len(cand)))
            tries = 0
            while cand[j] in seen and tries < 50:
                j = int(rng.integers(0, len(cand)))
                tries += 1
            seen.add(cand[j])
            chosen.append(cand[j])
        c = case_counts(chosen)
        vals[d], _ = auc_from_counts(c)
    r = int((vals >= obs_auc).sum())
    return addone(r, ndraw), vals


p("\nF4 ladder inference (this is the slow part)")
ladder_fix = {}
for h in range(0, 5):
    case_idx = [v["pre_indices"][-1 - h] for v in events.values()
                if len(v["pre_indices"]) > h]
    df = make_frame(case_idx)
    b, se, pv = cluster_fit(df, ["z"])
    beta, seb = float(b["z"]), float(se["z"])
    wald_ci = [float(np.exp(beta - 1.96 * seb)),
               float(np.exp(beta + 1.96 * seb))]
    betas = perm_beta(df)
    r_beta = int((np.abs(betas) >= abs(beta)).sum())
    counts = case_counts(sorted(case_idx))
    auc, pairs = auc_from_counts(counts)
    ap, avals = auc_perm(case_idx, auc)
    aci = auc_boot_ci(counts)
    Xf = sm.add_constant(df[["z"]].astype(float)).to_numpy()
    bf, sef = firth_logit(Xf, df["event"].to_numpy(float))
    ne = len(case_idx)
    ladder_fix[h] = {
        "events": ne,
        "or_per_sd": float(np.exp(beta)),
        "beta": beta, "cluster_se": seb,
        "wald_ci": wald_ci, "wald_p": float(pv["z"]),
        "or_perm_p_two_sided": addone(r_beta, len(betas)),
        "or_perm_null_abs_p95": float(np.percentile(np.abs(betas), 95)),
        "or_perm_null_abs_max": float(np.abs(betas).max()),
        "auc": auc, "pairs": int(pairs),
        "wins": float(counts[:, 0].sum()), "ties": float(counts[:, 1].sum()),
        "auc_perm_p_one_sided": ap,
        "auc_perm_null_p95": float(np.percentile(avals, 95)),
        "auc_perm_null_max": float(avals.max()),
        "auc_event_boot_ci": aci,
        "firth_or": float(np.exp(bf[1])),
        "firth_wald_ci": [float(np.exp(bf[1] - 1.96 * sef[1])),
                          float(np.exp(bf[1] + 1.96 * sef[1]))],
        "mde_at_event_count": float(L.mde_hazard_ratio(ne)),
    }
    lf = ladder_fix[h]
    p(f"h={h}: {ne} ev | OR {lf['or_per_sd']:.2f} CI "
      f"[{wald_ci[0]:.2f}, {wald_ci[1]:.2f}] permp {lf['or_perm_p_two_sided']:.4f} "
      f"| Firth {lf['firth_or']:.2f} | AUC {auc:.3f} "
      f"CI [{aci[0]:.2f}, {aci[1]:.2f}] permp {ap:.4f} | MDE "
      f"{lf['mde_at_event_count']:.2f}")
out["F4_ladder_inference"] = ladder_fix

# ================================================= F5 headline inference
# Rebuild the headline risk set exactly as 02_headline.py.
risk = cc.drop(index=post_onset_rows).copy()
risk["event"] = 0
risk.loc[risk.index.isin(list(ev_h0.values())), "event"] = 1
risk_z = risk[risk["z"].notna()].copy()

bH, seH, pvH = cluster_fit(risk_z, ["z"])
betaH, seHb = float(bH["z"]), float(seH["z"])

# Firm-level permutation: reassign each exit identity to a distinct firm
# active in its event period; drop the pseudo-exiter's rows AFTER that period
# (the post-onset analogue); refit. Two-sided add-one p on beta.
ev_periods = [(k, cc.at[i, "period"]) for k, i in ev_h0.items()]
nk_arr = risk_z["nk"].to_numpy()
pidx_arr = risk_z["pidx"].to_numpy()
z_arr = risk_z["z"].to_numpy(float)
per_arr = risk_z["period"].to_numpy()
firms_by_per = {t: np.unique(nk_arr[per_arr == t])
                for _, t in ev_periods}
row_of_firm_period = {}
for ix, (f, t) in enumerate(zip(nk_arr, per_arr)):
    row_of_firm_period[(f, t)] = ix

NB = 2000
fl_betas = np.empty(NB)
for d in range(NB):
    chosen_firms = {}
    for k, t in ev_periods:
        cand = firms_by_per[t]
        j = int(rng.integers(0, len(cand)))
        tries = 0
        while cand[j] in chosen_firms and tries < 50:
            j = int(rng.integers(0, len(cand)))
            tries += 1
        chosen_firms[cand[j]] = t
    keep = np.ones(len(risk_z), dtype=bool)
    y = np.zeros(len(risk_z))
    for f, t in chosen_firms.items():
        tp = L.pidx(t)
        keep &= ~((nk_arr == f) & (pidx_arr > tp))
        y[row_of_firm_period[(f, t)]] = 1.0
    Xd = np.column_stack([np.ones(keep.sum()), z_arr[keep]])
    b, _ = newton_logit(Xd, y[keep])
    fl_betas[d] = b[1]
r_fl = int((np.abs(fl_betas) >= abs(betaH)).sum())

# Firm-cluster bootstrap percentile CI on the headline beta.
firm_rows = {f: np.flatnonzero(nk_arr == f) for f in np.unique(nk_arr)}
firm_list = np.array(sorted(firm_rows.keys()))
ev_flag = risk_z["event"].to_numpy(float)
boot_betas = []
degenerate = 0
for d in range(NB):
    pick = rng.integers(0, len(firm_list), size=len(firm_list))
    rows = np.concatenate([firm_rows[firm_list[j]] for j in pick])
    yb = ev_flag[rows]
    if yb.sum() == 0 or yb.sum() == len(yb):
        degenerate += 1
        continue
    Xb = np.column_stack([np.ones(len(rows)), z_arr[rows]])
    b, conv = newton_logit(Xb, yb)
    if not conv or abs(b[1]) > 15:
        degenerate += 1
        continue
    boot_betas.append(b[1])
boot_betas = np.array(boot_betas)
boot_ci = [float(np.exp(np.percentile(boot_betas, 2.5))),
           float(np.exp(np.percentile(boot_betas, 97.5)))]

# Firth on the headline risk set.
XH = sm.add_constant(risk_z[["z"]].astype(float)).to_numpy()
bfH, sefH = firth_logit(XH, risk_z["event"].to_numpy(float))

# Headline AUC with event bootstrap (risk-set convention: controls are all
# non-event rows of the risk set, including exiters' earlier rows).
risk_ctrl_by_per = {t: np.sort(g.loc[g["event"] == 0, "z"].to_numpy())
                    for t, g in risk_z.groupby("period")}
h_counts = []
for i in sorted(ev_h0.values()):
    t = cc.at[i, "period"]
    x = cc.at[i, "z"]
    cv = risk_ctrl_by_per[t]
    lo = np.searchsorted(cv, x, "left")
    hi = np.searchsorted(cv, x, "right")
    h_counts.append((float(lo), float(hi - lo), float(len(cv))))
h_counts = np.array(h_counts)
auc_H, pairs_H = auc_from_counts(h_counts)
auc_H_ci = auc_boot_ci(h_counts)

out["F5_headline_inference"] = {
    "beta": betaH, "cluster_se": seHb, "or_per_sd": float(np.exp(betaH)),
    "wald_ci": [float(np.exp(betaH - 1.96 * seHb)),
                float(np.exp(betaH + 1.96 * seHb))],
    "row_level_perm_p_two_sided_addone": addone(0, 2000),
    "firm_level_perm_p_two_sided": addone(r_fl, NB),
    "firm_level_perm_null_abs_p95": float(np.percentile(np.abs(fl_betas),
                                                        95)),
    "firm_level_perm_null_abs_max": float(np.abs(fl_betas).max()),
    "firth_or": float(np.exp(bfH[1])),
    "firth_wald_ci": [float(np.exp(bfH[1] - 1.96 * sefH[1])),
                      float(np.exp(bfH[1] + 1.96 * sefH[1]))],
    "cluster_boot_or_ci": boot_ci,
    "cluster_boot_draws_used": int(len(boot_betas)),
    "cluster_boot_degenerate": degenerate,
    "auc": auc_H, "pairs": int(pairs_H),
    "wins": float(h_counts[:, 0].sum()), "ties": float(h_counts[:, 1].sum()),
    "auc_event_boot_ci": auc_H_ci,
    "auc_perm_p_one_sided_addone": addone(0, 2000),
}
f5 = out["F5_headline_inference"]
p(f"\nF5 headline: OR {f5['or_per_sd']:.3f} | firm-level perm p "
  f"{f5['firm_level_perm_p_two_sided']:.4f} (null abs max "
  f"{f5['firm_level_perm_null_abs_max']:.3f}) | Firth "
  f"{f5['firth_or']:.3f} CI [{f5['firth_wald_ci'][0]:.2f}, "
  f"{f5['firth_wald_ci'][1]:.2f}] | cluster boot CI "
  f"[{boot_ci[0]:.2f}, {boot_ci[1]:.2f}] ({degenerate} degenerate) | AUC "
  f"{auc_H:.4f} CI [{auc_H_ci[0]:.2f}, {auc_H_ci[1]:.2f}]")

# ================================================= F6 balanced ladder
balanced_firms = [k for k, v in events.items() if len(v["pre_indices"]) >= 5]
bal = {}
for h in range(0, 5):
    case_idx = [events[k]["pre_indices"][-1 - h] for k in balanced_firms]
    df = make_frame(case_idx)
    b, se, pv = cluster_fit(df, ["z"])
    counts = case_counts(sorted(case_idx))
    auc, pairs = auc_from_counts(counts)
    bal[h] = {"events": len(case_idx), "or_per_sd": float(np.exp(b["z"])),
              "wald_p": float(pv["z"]), "auc": auc, "pairs": int(pairs)}
out["F6_balanced_ladder"] = {
    "firms": balanced_firms, "excluded": ["wonga"],
    "excluded_reason": ("Wonga has only 3 pre-exit returns: the Consumer "
                        "Credit sheet starts 2016 H1 and Wonga first appears "
                        "2016 H2, so its history is truncated."),
    "ladder": bal,
}
p("\nF6 balanced ladder (constant 11-firm composition, Wonga excluded):")
for h, v in bal.items():
    p(f"  h={h}: OR {v['or_per_sd']:.2f} (p {v['wald_p']:.2e}) AUC "
      f"{v['auc']:.3f}")

# ================================================= F7 sensitivity sets
h4_keys = [k for k, v in events.items() if len(v["pre_indices"]) > 4]
h4_idx = {k: events[k]["pre_indices"][-5] for k in h4_keys}

loo = {}
for k_out in h4_keys:
    case_idx = [i for k, i in h4_idx.items() if k != k_out]
    df = make_frame(case_idx)
    b, se, pv = cluster_fit(df, ["z"])
    counts = case_counts(sorted(case_idx))
    auc, _ = auc_from_counts(counts)
    loo[k_out] = {"or": float(np.exp(b["z"])), "wald_p": float(pv["z"]),
                  "auc": auc}
loo_ors = {k: v["or"] for k, v in loo.items()}
worst_k = min(loo_ors, key=loo_ors.get)
out["F7_sensitivity"] = {
    "h4_leave_one_out": loo,
    "h4_loo_or_span": [float(min(loo_ors.values())),
                       float(max(loo_ors.values()))],
    "h4_loo_worst_event": worst_k,
    "h4_loo_any_or_below_one": bool(min(loo_ors.values()) < 1.0),
    "mde_10_events": float(L.mde_hazard_ratio(10)),
}
p(f"\nF7 h=4 leave-one-out: OR span [{min(loo_ors.values()):.2f}, "
  f"{max(loo_ors.values()):.2f}]; worst drop {worst_k} "
  f"(OR {loo[worst_k]['or']:.2f}, p {loo[worst_k]['wald_p']:.1e}, AUC "
  f"{loo[worst_k]['auc']:.3f}); 10-event MDE {L.mde_hazard_ratio(10):.2f}")

type_sets = {
    "admin_and_cva_only": [k for k in events
                           if EVENT_TYPE[k] in ("administration",
                                                "cva_wind_down")],
    "drop_cessation_lapse": [k for k in events
                             if EVENT_TYPE[k] != "cessation_lapse"],
    "drop_provident": [k for k in events
                       if k != "provident personal credit"],
    "drop_amigo": [k for k in events if k != "amigo"],
}
types_out = {}
for name, keys in type_sets.items():
    row = {}
    for h in (0, 4):
        case_idx = [events[k]["pre_indices"][-1 - h] for k in keys
                    if len(events[k]["pre_indices"]) > h]
        if len(case_idx) < 4:
            continue
        df = make_frame(case_idx)
        b, se, pv = cluster_fit(df, ["z"])
        counts = case_counts(sorted(case_idx))
        auc, _ = auc_from_counts(counts)
        row[f"h{h}"] = {"events": len(case_idx),
                        "or": float(np.exp(b["z"])),
                        "wald_p": float(pv["z"]), "auc": auc}
    types_out[name] = row
out["F7_sensitivity"]["leave_one_type_out"] = types_out
p("F7 type sensitivity:")
for name, row in types_out.items():
    parts = [f"{hk}: {v['events']} ev OR {v['or']:.2f} (p {v['wald_p']:.1e}) "
             f"AUC {v['auc']:.3f}" for hk, v in row.items()]
    p(f"  {name:22s} " + " | ".join(parts))

# ================================================= F8 calendar gaps
gaps = {}
for k, v in events.items():
    ev_i = v["pre_indices"][-1]
    ey, em = int(cc.at[ev_i, "end_year"]), int(cc.at[ev_i, "end_month"])
    g_ev = (v["exit_year"] * 12 + 1) - (ey * 12 + em)
    entry = {"label": v["label"], "exit_year": v["exit_year"],
             "event_return_end": f"{ey}-{em:02d}",
             "months_event_end_to_exit_year_start": int(g_ev)}
    if len(v["pre_indices"]) > 4:
        h4_i = v["pre_indices"][-5]
        ey4, em4 = int(cc.at[h4_i, "end_year"]), int(cc.at[h4_i, "end_month"])
        g4 = (v["exit_year"] * 12 + 1) - (ey4 * 12 + em4)
        entry["h4_return_end"] = f"{ey4}-{em4:02d}"
        entry["months_h4_end_to_exit_year_start"] = int(g4)
    gaps[k] = entry
h4_gaps = [g["months_h4_end_to_exit_year_start"] for g in gaps.values()
           if "months_h4_end_to_exit_year_start" in g]
out["F8_calendar_gaps"] = {
    "per_event": gaps,
    "h4_gap_months_min": int(min(h4_gaps)),
    "h4_gap_months_max": int(max(h4_gaps)),
    "h4_gap_months_median": float(np.median(h4_gaps)),
    "note": ("Gaps run to the START of the exit year; the lead on the exit "
             "event itself is up to 12 months longer."),
}
p(f"\nF8 calendar gaps, h=4 return end to exit-year start: "
  f"{min(h4_gaps)} to {max(h4_gaps)} months (median {np.median(h4_gaps):.0f})")
for k, g in gaps.items():
    p(f"  {g['label'][:40]:40s} event end {g['event_return_end']} "
      f"({g['months_event_end_to_exit_year_start']:3d}m) "
      + (f"| h4 end {g['h4_return_end']} "
         f"({g['months_h4_end_to_exit_year_start']:3d}m)"
         if "h4_return_end" in g else "| (no h4 row)"))

# ================================================= F9 firm-group dependence
groups = {}
for k, v in events.items():
    grp = str(cc.at[v["pre_indices"][-1], "firm_group"]).strip()
    groups[k] = grp
gvals = [g for g in groups.values() if g and g.lower() not in
         ("nan", "no group", "")]
dupes = sorted({g for g in gvals if gvals.count(g) > 1})
out["F9_group_dependence"] = {
    "event_groups": groups,
    "duplicated_groups_among_events": dupes,
    "independent": len(dupes) == 0,
}
p(f"\nF9 group dependence: duplicated groups among the 12 events: "
  f"{dupes if dupes else 'none'}")

# ================================================= F10 window sources, Wonga
all_pre = [i for v in events.values() for i in v["pre_indices"]]
pre_src = cc.loc[all_pre, "exposure_src"].value_counts().to_dict()
ev_src = cc.loc[list(ev_h0.values()), "exposure_src"].value_counts().to_dict()
wonga_rows = cc[L.alias_mask(cc["firm_name"].str.lower(),
                             L.FAILED_LENDERS["wonga"][2])]
out["F10_window_sources"] = {
    "exiter_pre_exit_rows": len(all_pre),
    "exiter_pre_exit_by_source": {k: int(v) for k, v in pre_src.items()},
    "event_rows_by_source": {k: int(v) for k, v in ev_src.items()},
    "wonga_first_period": sorted(wonga_rows["period"], key=L.pidx)[0],
    "panel_first_period": sorted(cc["period"], key=L.pidx)[0],
    "wonga_pre_exit_returns": len(events["wonga"]["pre_indices"]),
}
p(f"F10 windows: exiter pre-exit rows by source {pre_src}; event rows "
  f"{ev_src}; Wonga first appears "
  f"{out['F10_window_sources']['wonga_first_period']}")

# ================================================= F11 scale-surge Firth
cc_sorted = cc.sort_values(["nk", "pidx"])
prior_mean = (cc_sorted.groupby("nk")["z"]
              .transform(lambda s: s.shift(1).expanding().mean()))
prior_cnt = cc_sorted.groupby("nk")["z"].transform(
    lambda s: s.shift(1).expanding().count())
cc["scale"] = prior_mean.reindex(cc.index)
cc["n_prior"] = prior_cnt.reindex(cc.index).fillna(0)
cc["surge"] = cc["z"] - cc["scale"]
ctrl2 = controls.join(cc[["scale", "n_prior", "surge"]], rsuffix="_x")
ctrl2 = cc.loc[controls.index]
ctrl2 = ctrl2[(ctrl2["n_prior"] >= 2) & ctrl2["scale"].notna()
              & ctrl2["z"].notna()]
case2 = [i for i in ev_h0.values()
         if cc.at[i, "n_prior"] >= 2 and pd.notna(cc.at[i, "scale"])]
cases2 = cc.loc[sorted(case2)].copy()
cases2["event"] = 1
c2 = ctrl2.copy()
c2["event"] = 0
df2 = pd.concat([cases2, c2]).dropna(subset=["scale", "surge"])
X2 = sm.add_constant(df2[["scale", "surge"]].astype(float)).to_numpy()
bf2, sef2 = firth_logit(X2, df2["event"].to_numpy(float))
out["F11_scale_surge_firth"] = {
    "events": int(df2["event"].sum()), "rows": int(len(df2)),
    "scale_or_firth": float(np.exp(bf2[1])),
    "surge_or_firth": float(np.exp(bf2[2])),
    "scale_or_mle": 6.7899, "surge_or_mle": 6.3163,
}
p(f"\nF11 scale/surge Firth: scale {np.exp(bf2[1]):.2f} (MLE 6.79), surge "
  f"{np.exp(bf2[2]):.2f} (MLE 6.32) on {int(df2['event'].sum())} events")

# Runtime is printed, not stored: the JSON must be byte-identical across runs.
with open(os.path.join(L.RESULTS, "redteam_fixes.json"), "w") as fh:
    json.dump(out, fh, indent=2, default=str)
p(f"\nWrote results/redteam_fixes.json in {round(time.time() - T0, 1)}s")
