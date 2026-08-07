"""UK-17 (CR-2) 9x: RED-TEAM CORRECTIONS.

Recomputes every quantity that the adversarial verification pass found to be
wrong, overstated or unsupported. Nothing here is a new finding; everything is a
correction to, or a withdrawal of, a claim already made in RESULTS.md and the
manuscript.

M1  The withdrawn "58 per cent of the published rise is the fee" claim and the
    associated withdrawn "overstatement factor of about 2.4". Both treat the GROSS DRO excess as fully
    additive to the published individual-insolvency total, which ignores the
    modelled offsets on the other two instruments. The same estimator applied to
    the published total series, and to the debtor-initiated total, is recomputed
    here with intervals.

M2  The admissibility rule. Its screening statistic is correlated with the thing
    it screens on, so it can only ever delete low estimates. The correlation is
    computed here and reported, and the rule is relabelled a post hoc diagnostic.

M3  The robustness envelope. The published sweep varies only the fit-window start
    and holds the trend linear. Trend order is added as a second dimension, giving
    a 27-cell sweep, and the envelope is restated.

Minors: the placebo false-positive count; the wider bootstrap envelope on the
headline interval; the reconciliation of the debtor-initiated excess with Table 2;
the local-authority coherence check against the actual 294-authority panel.

Deterministic: SEED = 0, identical estimator to code/common.py.
Output: results/redteam_fixes.json.
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

import common as C

BASE = Path(__file__).resolve().parents[1]
PROC = BASE / "data" / "processed"
RAW = BASE / "data" / "raw"
RESULTS = BASE / "results"

np.random.seed(C.SEED)

ew = C.load_ew(PROC)
ew["announce_2024_03"] = (ew["period_m"] == C.ANNOUNCE).astype(float)
ew["debtor_initiated_NSA"] = (ew["DRO_NSA"].fillna(0) + ew["debtor_bankrupt_NSA"]
                              + ew["IVA_NSA"])

T0 = pd.Period("2015-01", "M")
PRE_END = pd.Period("2024-03", "M")
POST = (pd.Period("2024-04", "M"), pd.Period("2025-03", "M"))
LATE = (pd.Period("2025-04", "M"), pd.Period("2026-06", "M"))
ALL_STEPS = {"step_2021_06": C.REFORMS["criteria_2021_06"],
             "step_2023_02": C.REFORMS["hubs_2023_02"],
             "step_2023_10": C.REFORMS["packager_ban_2023_10"]}

out = {"seed": C.SEED,
       "purpose": ("red-team corrections to UK-17: withdrawal of the 58 per cent "
                   "measurement claim, relabelling of the admissibility rule as a "
                   "post hoc diagnostic, and a two-dimensional robustness sweep")}


def win(s, a, b):
    return (s >= a) & (s <= b)


def design_poly(df, t0, steps, order, use_workdays=True, month_dummies=True,
                n_harm=None):
    """The common.py design matrix with the linear trend replaced by a polynomial
    of the given order. order = 1 reproduces common.design exactly."""
    X = pd.DataFrame(index=df.index)
    X["const"] = 1.0
    t = np.array([(p - t0).n for p in df["period_m"]], dtype=float)
    for k in range(1, order + 1):
        X[f"t{k}"] = t ** k
    if month_dummies:
        m = df["period_m"].dt.month
        for k in range(2, 13):
            X[f"m{k:02d}"] = (m == k).astype(float)
    elif n_harm:
        m = df["period_m"].dt.month.to_numpy()
        for h in range(1, n_harm + 1):
            X[f"sin{h}"] = np.sin(2 * np.pi * h * m / 12)
            X[f"cos{h}"] = np.cos(2 * np.pi * h * m / 12)
    if use_workdays:
        X["log_wd"] = np.log(df["working_days"].to_numpy(dtype=float))
    for nm, p in steps.items():
        X[nm] = (df["period_m"] >= p).astype(float)
    return X


def fit_excess(ycol, fit_start, fit_end, post_a, post_b, order=1,
               month_dummies=True, n_harm=None, n_boot=2000, keep_draws=False):
    """Identical machinery to 02/03: quasi-Poisson ITS, HAC(6), seeded bootstrap.

    Returns the point counterfactual always. Where the fitted polynomial diverges
    so far out of sample that the overdispersed bootstrap cannot be drawn, the
    interval fields are None and `degenerate` is True; the cell is reported rather
    than dropped.
    """
    d = ew.copy()
    steps = {k: v for k, v in ALL_STEPS.items() if fit_start <= v <= fit_end}
    X = design_poly(d, T0, steps, order, True, month_dummies, n_harm)
    c = "announce_2024_03"
    if d.loc[win(d["period_m"], fit_start, fit_end), c].nunique() > 1:
        X[c] = d[c].to_numpy(dtype=float)
    m = (win(d["period_m"], fit_start, fit_end) & d[ycol].notna()
         & ~win(d["period_m"], *C.COVID_BLOCK))
    ok = m.to_numpy()
    keep = [cc for cc in X.columns if X.loc[ok, cc].nunique() > 1 or cc == "const"]
    y = d[ycol].to_numpy(dtype=float)
    res = sm.GLM(y[ok], X.loc[ok, keep].to_numpy(dtype=float),
                 family=sm.families.Poisson()).fit(
                     cov_type="HAC", cov_kwds={"maxlags": 6})
    mu = res.fittedvalues
    pear = (y[ok] - mu) / np.sqrt(mu)
    phi = float(max((pear ** 2).sum() / (ok.sum() - len(keep)), 1.0))
    F = {"res": res, "cols": keep, "X_full": X[keep], "phi": phi}
    rows = win(d["period_m"], post_a, post_b).to_numpy()
    actual = float(np.nansum(y[rows]))
    point = float(C.predict(F, rows).sum())
    try:
        with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
            s = C.cf_summary(F, rows, actual, n_boot=n_boot, seed=C.SEED)
        s["degenerate"] = False
    except (ValueError, OverflowError, FloatingPointError):
        s = {"counterfactual_point": point, "actual": actual,
             "excess_point": actual - point,
             "excess_lo95": None, "excess_hi95": None, "excess_se": None,
             "pct_excess_point": float(100 * (actual / point - 1)) if point > 0 else None,
             "pct_excess_lo95": None, "pct_excess_hi95": None, "mde_95": None,
             "counterfactual_lo95": None, "counterfactual_hi95": None,
             "degenerate": True}
    s["n_fit"] = int(ok.sum())
    s["n_params"] = int(len(keep))
    s["resid_dof"] = int(ok.sum() - len(keep))
    s["phi"] = phi
    if not keep_draws:
        s.pop("_draws", None)
    return s


def banner(t):
    print("\n" + "=" * 78)
    print(t)
    print("=" * 78)


# =========================================================================
# M1  the measurement-validity claim, recomputed honestly
# =========================================================================
banner("M1  measurement validity: what share of the published rise is the fee?")

tot_post = float(ew.loc[win(ew["period_m"], *POST), "total_individuals_NSA"].sum())
tot_pre = float(ew.loc[win(ew["period_m"], pd.Period("2023-04", "M"),
                           pd.Period("2024-03", "M")), "total_individuals_NSA"].sum())
rise = tot_post - tot_pre
obs_g = 100 * (tot_post / tot_pre - 1)
print(f"published individual insolvencies 2023-04..2024-03 : {tot_pre:,.0f}")
print(f"published individual insolvencies 2024-04..2025-03 : {tot_post:,.0f}")
print(f"published rise                                     : {rise:,.0f} "
      f"({obs_g:+.2f} per cent)")

# the three candidate attributions
dro = fit_excess("DRO_NSA", T0, PRE_END, *POST, n_boot=4000, keep_draws=True)
tot = fit_excess("total_individuals_NSA", T0, PRE_END, *POST, n_boot=4000,
                 keep_draws=True)
dbt = fit_excess("debtor_initiated_NSA", T0, PRE_END, *POST, n_boot=4000,
                 keep_draws=True)


def attribution(name, s, note):
    E = s["excess_point"]
    draws = s["_draws"]                       # bootstrap counterfactual totals
    ex_draws = s["actual"] - draws
    share = 100 * E / rise
    share_draws = 100 * ex_draws / rise
    adj_g = 100 * ((tot_post - E) / tot_pre - 1)
    adj_draws = 100 * ((tot_post - ex_draws) / tot_pre - 1)
    factor = obs_g / adj_g
    fac_draws = obs_g / adj_draws
    neg = int((adj_draws <= 0).sum())
    rec = {
        "excess": float(E),
        "excess_ci95": [float(s["excess_lo95"]), float(s["excess_hi95"])],
        "share_of_published_rise_pct": float(share),
        "share_of_published_rise_pct_ci95": [float(np.percentile(share_draws, 2.5)),
                                             float(np.percentile(share_draws, 97.5))],
        "menu_adjusted_yoy_pct": float(adj_g),
        "menu_adjusted_yoy_pct_ci95": [float(np.percentile(adj_draws, 2.5)),
                                       float(np.percentile(adj_draws, 97.5))],
        "overstatement_factor": float(factor),
        "overstatement_factor_ci95": [float(np.percentile(fac_draws, 2.5)),
                                      float(np.percentile(fac_draws, 97.5))],
        "excess_interval_spans_zero": bool(s["excess_lo95"] < 0 < s["excess_hi95"]),
        "factor_interval_spans_one": bool(
            np.percentile(fac_draws, 2.5) < 1 < np.percentile(fac_draws, 97.5)),
        "draws_with_nonpositive_adjusted_growth": neg,
        "note": note,
    }
    print(f"\n{name}")
    print(f"   excess {E:,.0f} [{s['excess_lo95']:,.0f}, {s['excess_hi95']:,.0f}]"
          f"  spans zero: {rec['excess_interval_spans_zero']}")
    print(f"   share of the {rise:,.0f}-order published rise: {share:.1f} per cent "
          f"[{rec['share_of_published_rise_pct_ci95'][0]:.1f}, "
          f"{rec['share_of_published_rise_pct_ci95'][1]:.1f}]")
    print(f"   menu-adjusted year-on-year change: {adj_g:+.2f} per cent "
          f"(published {obs_g:+.2f})")
    print(f"   overstatement factor: {factor:.2f} "
          f"[{rec['overstatement_factor_ci95'][0]:.2f}, "
          f"{rec['overstatement_factor_ci95'][1]:.2f}]  "
          f"spans one: {rec['factor_interval_spans_one']}")
    return rec


m1 = {"published_total_pre12": tot_pre, "published_total_post12": tot_post,
      "published_rise": float(rise), "published_yoy_pct": float(obs_g)}
m1["gross_dro_excess_WITHDRAWN"] = attribution(
    "(a) gross DRO excess, the WITHDRAWN attribution",
    dro,
    ("treats the gross DRO excess as fully additive to the published total, i.e. "
     "assumes the modelled offsets on own-petition bankruptcy and IVAs are exactly "
     "zero; this is the arithmetic behind the withdrawn 58 per cent and 2.4 claims"))
m1["published_total_series"] = attribution(
    "(b) the published total series run through the same estimator (PREFERRED)",
    tot,
    ("the same quasi-Poisson ITS applied to the outcome the claim is about, the "
     "published individual-insolvency total; this is the attribution the claim "
     "should have used"))
m1["debtor_initiated_total"] = attribution(
    "(c) the debtor-initiated total (DRO + own-petition bankruptcy + IVA)",
    dbt,
    "the same estimator on the three debtor-initiated instruments summed")

print(f"\nWITHDRAWAL: the published claim of {m1['gross_dro_excess_WITHDRAWN']['share_of_published_rise_pct']:.0f} "
      f"per cent and a factor of "
      f"{m1['gross_dro_excess_WITHDRAWN']['overstatement_factor']:.1f} is replaced by "
      f"{m1['published_total_series']['share_of_published_rise_pct']:.1f} per cent "
      f"and a factor of {m1['published_total_series']['overstatement_factor']:.2f}, "
      f"whose intervals span zero and one respectively.")
m1["verdict"] = ("WITHDRAWN. The 58 per cent share and the overstatement factor of "
                 "2.4 rest on treating the gross DRO excess as fully additive to the "
                 "published total. Applying the identical estimator to the published "
                 "total gives a share of "
                 f"{m1['published_total_series']['share_of_published_rise_pct']:.1f} "
                 "per cent on an excess whose 95 per cent interval spans zero, and an "
                 "overstatement factor of "
                 f"{m1['published_total_series']['overstatement_factor']:.2f} whose "
                 "interval spans one. No detectable overstatement survives.")

# reconciliation of the debtor-initiated excess with Table 2
sum_of_cf = 0.0
parts = {}
for nm, col in [("DRO", "DRO_NSA"), ("own_petition_bankruptcy", "debtor_bankrupt_NSA"),
                ("IVA", "IVA_NSA")]:
    s = fit_excess(col, T0, PRE_END, *POST, n_boot=4000)
    parts[nm] = {"actual": s["actual"], "counterfactual": s["counterfactual_point"],
                 "excess": s["excess_point"]}
    sum_of_cf += s["counterfactual_point"]
sum_of_excess = sum(v["excess"] for v in parts.values())
m1["table2_reconciliation"] = {
    "parts": parts,
    "sum_of_separate_excesses": float(sum_of_excess),
    "sum_of_separate_counterfactuals": float(sum_of_cf),
    "counterfactual_of_the_summed_series": float(dbt["counterfactual_point"]),
    "excess_of_the_summed_series": float(dbt["excess_point"]),
    "gap": float(sum_of_excess - dbt["excess_point"]),
    "explanation": ("the counterfactual of a sum is not the sum of the "
                    "counterfactuals: each series carries its own multiplicative "
                    "log-linear model, so the summed-series fit projects "
                    f"{dbt['counterfactual_point']:,.0f} where the three separate "
                    f"fits project {sum_of_cf:,.0f}, a difference of "
                    f"{sum_of_cf - dbt['counterfactual_point']:,.0f} orders that is "
                    "exactly the gap between the two excess figures")}
print(f"\nreconciliation: separate excesses sum to {sum_of_excess:,.0f}; the summed "
      f"series fitted directly gives {dbt['excess_point']:,.0f}; gap "
      f"{sum_of_excess - dbt['excess_point']:,.0f} orders, equal to the difference "
      f"between the sum of counterfactuals ({sum_of_cf:,.0f}) and the counterfactual "
      f"of the sum ({dbt['counterfactual_point']:,.0f})")
out["m1_measurement_validity"] = m1

# =========================================================================
# M2  is the admissibility rule circular?
# =========================================================================
banner("M2  the admissibility rule: correlation with the estimate it screens")

WINDOWS = [("2015-01", 96), ("2016-01", 84), ("2017-01", 72), ("2018-01", 60),
           ("2019-01", 48), ("2021-06", 34), ("2022-01", 27), ("2022-07", 21),
           ("2023-01", 15)]
late_actual = float(ew.loc[win(ew["period_m"], *LATE), "DRO_NSA"].sum())
print(f"realised orders in the later window {LATE[0]} to {LATE[1]}: {late_actual:,.0f}")


def spec_settings(p):
    md = p <= pd.Period("2019-01", "M")
    nh = None if md else 2
    return md, nh


lin = {}
for w, _n in WINDOWS:
    p = pd.Period(w, "M")
    md, nh = spec_settings(p)
    s = fit_excess("DRO_NSA", p, PRE_END, *POST, order=1, month_dummies=md,
                   n_harm=nh, n_boot=2000)
    a = fit_excess("DRO_NSA", p, PRE_END, *LATE, order=1, month_dummies=md,
                   n_harm=nh, n_boot=1000)
    lin[w] = {"excess_12m": s["excess_point"], "lo95": s["excess_lo95"],
              "hi95": s["excess_hi95"], "pct": s["pct_excess_point"],
              "cf_late": a["counterfactual_point"],
              "implied_late_effect": a["excess_point"],
              "admissible": bool(a["excess_point"] > 0)}
    print(f"   {w}  excess {s['excess_point']:9,.0f}  screening statistic "
          f"{a['excess_point']:+10,.0f}  admissible {lin[w]['admissible']}")

ex = np.array([v["excess_12m"] for v in lin.values()])
sc = np.array([v["implied_late_effect"] for v in lin.values()])
rho = stats.spearmanr(ex, sc)
pear = stats.pearsonr(ex, sc)
print(f"\n   Spearman correlation of the 12-month excess with the screening "
      f"statistic: {rho.statistic:.3f} (p = {rho.pvalue:.4f})")
print(f"   Pearson  correlation: {pear.statistic:.3f} (p = {pear.pvalue:.5f})")
print("   The rule can therefore only ever delete specifications with steep "
      "counterfactuals and low estimates; it cannot delete an under-projecting one.")

# the retained specification with the largest implied later effect
worst_over = max(lin.items(), key=lambda kv: kv[1]["implied_late_effect"])
persist = fit_excess("DRO_NSA", T0, PRE_END, pd.Period("2024-04", "M"),
                     pd.Period("2026-06", "M"), n_boot=2000)
per_month_27 = persist["excess_point"] / 27
implied_per_month = worst_over[1]["implied_late_effect"] / 15
print(f"\n   the retained specification with the largest implied later effect is "
      f"{worst_over[0]}: {worst_over[1]['implied_late_effect']:+,.0f} over 15 months "
      f"= {implied_per_month:,.0f} a month, against the 27-month persistence "
      f"estimate of {per_month_27:,.0f} a month")

out["m2_admissibility"] = {
    "linear_sweep_with_screening_statistic": lin,
    "spearman_excess_vs_screening": float(rho.statistic),
    "spearman_p": float(rho.pvalue),
    "pearson_excess_vs_screening": float(pear.statistic),
    "pearson_p": float(pear.pvalue),
    "screening_statistic_definition": (
        "realised orders in 2025-04 to 2026-06 minus the specification's projection "
        "over the same window; the projection is a monotone function of the same "
        "extrapolated trend that produces the 12-month excess"),
    "one_sided": ("the rule deletes only over-projecting specifications, which are "
                  "by construction the ones with low 12-month excesses; it cannot "
                  "delete an under-projecting specification however implausible its "
                  "implied later effect"),
    "worst_retained_over_projection": {
        "spec": worst_over[0],
        "implied_late_effect": float(worst_over[1]["implied_late_effect"]),
        "implied_per_month": float(implied_per_month),
        "persistence_27m_excess": float(persist["excess_point"]),
        "persistence_27m_per_month": float(per_month_27)},
    "pre_commitment": {
        "in_SPEC_md": False,
        "in_STAGE0_md": False,
        "computed_after_sweep_excesses_in_03_attack": True,
        "verdict": ("POST HOC. The rule appears in no design document; it is "
                    "introduced in code/03_attack.py at section 1(a2), after the "
                    "sweep excesses of section 1(a) have been computed and printed. "
                    "Every claim that it is pre-committed, pre-specified or "
                    "checkable before the excess is seen is withdrawn.")},
}

# =========================================================================
# M3  the robustness envelope in two dimensions
# =========================================================================
banner("M3  two-dimensional robustness sweep: fit window x trend order")

ORDERS = [1, 2, 3]
ORDER_NAME = {1: "linear", 2: "quadratic", 3: "cubic"}
grid = {}
print(f"{'window':>9s} {'trend':>10s} {'n':>4s} {'dof':>4s} {'cf':>9s} {'excess':>9s} "
      f"{'95% interval':>23s} {'pct':>9s} {'screen':>12s} {'adm':>5s}")
for w, _n in WINDOWS:
    p = pd.Period(w, "M")
    md, nh = spec_settings(p)
    for o in ORDERS:
        s = fit_excess("DRO_NSA", p, PRE_END, *POST, order=o, month_dummies=md,
                       n_harm=nh, n_boot=2000)
        a = fit_excess("DRO_NSA", p, PRE_END, *LATE, order=o, month_dummies=md,
                       n_harm=nh, n_boot=1000)
        key = f"{w}|{ORDER_NAME[o]}"
        grid[key] = {
            "fit_start": w, "trend_order": o, "trend": ORDER_NAME[o],
            "n_fit": s["n_fit"], "n_params": s["n_params"],
            "resid_dof": s["resid_dof"],
            "counterfactual": s["counterfactual_point"],
            "excess": s["excess_point"], "lo95": s["excess_lo95"],
            "hi95": s["excess_hi95"], "pct": s["pct_excess_point"],
            "pct_lo95": s["pct_excess_lo95"], "pct_hi95": s["pct_excess_hi95"],
            "interval_estimable": not s["degenerate"],
            "cf_late": a["counterfactual_point"],
            "screening_statistic": a["excess_point"],
            "admissible": bool(a["excess_point"] > 0)}
        # a purely numerical divergence guard: a projection more than twenty times
        # the realised total is a diverging polynomial, not an estimate
        cf = grid[key]["counterfactual"]
        grid[key]["point_estimable"] = bool(np.isfinite(cf) and 0 < cf < 20 * s["actual"])
        g = grid[key]
        iv = (f"[{g['lo95']:10,.0f},{g['hi95']:10,.0f}]" if g["interval_estimable"]
              else f"{'not estimable':>23s}")
        print(f"{w:>9s} {ORDER_NAME[o]:>10s} {g['n_fit']:4d} {g['resid_dof']:4d} "
              f"{g['counterfactual']:9,.0f} {g['excess']:9,.0f} {iv} "
              f"{g['pct']:8.1f}% {g['screening_statistic']:+12,.0f} "
              f"{str(g['admissible']):>5s}")

allv = list(grid.values())


def envelope(rows, label):
    pts = [r for r in rows if r["point_estimable"]]
    est = [r for r in rows if r["interval_estimable"]]
    e = {"label": label, "n": len(rows), "n_point_estimable": len(pts),
         "n_diverged": len(rows) - len(pts), "n_with_estimable_interval": len(est),
         "excess_min": float(min(r["excess"] for r in pts)),
         "excess_max": float(max(r["excess"] for r in pts)),
         "argmin_excess": min(pts, key=lambda r: r["excess"])["fit_start"] + "|"
                          + min(pts, key=lambda r: r["excess"])["trend"],
         "argmax_excess": max(pts, key=lambda r: r["excess"])["fit_start"] + "|"
                          + max(pts, key=lambda r: r["excess"])["trend"],
         "pct_min": float(min(r["pct"] for r in pts)),
         "pct_max": float(max(r["pct"] for r in pts))}
    if est:
        e.update({
            "lowest_lo95": float(min(r["lo95"] for r in est)),
            "argmin_lo95": min(est, key=lambda r: r["lo95"])["fit_start"] + "|"
                           + min(est, key=lambda r: r["lo95"])["trend"],
            "highest_hi95": float(max(r["hi95"] for r in est)),
            "n_cannot_reject_zero": int(sum(1 for r in est if r["lo95"] <= 0))})
    return e


# (i) the one-at-a-time design: perturb the primary specification in one dimension
primary = {ORDER_NAME[o]: grid[f"2015-01|{ORDER_NAME[o]}"] for o in ORDERS}
one_at_a_time = ([grid[f"{w}|linear"] for w, _ in WINDOWS]
                 + [primary["quadratic"], primary["cubic"]])
env_oaat = envelope(one_at_a_time, "one-at-a-time perturbations of the primary spec")
env_oaat_adm = envelope([g for g in one_at_a_time if g["admissible"]],
                        "one-at-a-time, passing the post hoc diagnostic")
env_all = envelope(allv, "full 9 fit windows x 3 trend orders")
env_all_adm = envelope([g for g in allv if g["admissible"]],
                       "full cross, passing the post hoc diagnostic")
env_lin = envelope([g for g in allv if g["trend_order"] == 1],
                   "linear only, as published")
env_lin_adm = envelope([g for g in allv if g["trend_order"] == 1 and g["admissible"]],
                       "linear only and admissible, as published")

print("\n   primary 96-month window, trend order varied alone:")
for k, g in primary.items():
    print(f"      {k:>10s}: {g['excess']:,.0f} [{g['lo95']:,.0f}, {g['hi95']:,.0f}] "
          f"{g['pct']:+.1f}%  screening statistic {g['screening_statistic']:+,.0f}  "
          f"passes diagnostic {g['admissible']}")

for e in [env_lin_adm, env_lin, env_oaat_adm, env_oaat, env_all_adm, env_all]:
    print(f"\n   {e['label']} ({e['n']} cells, {e['n_diverged']} diverged):")
    print(f"      point excess {e['excess_min']:,.0f} ({e['argmin_excess']}) to "
          f"{e['excess_max']:,.0f} ({e['argmax_excess']})")
    if "lowest_lo95" in e:
        print(f"      lowest 95 per cent lower bound {e['lowest_lo95']:,.0f} "
              f"({e['argmin_lo95']}); {e['n_cannot_reject_zero']} of "
              f"{e['n_with_estimable_interval']} cannot reject zero")

worst_admitted = max([r for r in allv if r["point_estimable"]],
                     key=lambda r: r["pct"] if r["admissible"] else -1e9)
print(f"\n   the post hoc diagnostic admits {worst_admitted['fit_start']} with a "
      f"{worst_admitted['trend']} trend, implying {worst_admitted['pct']:+.0f} per "
      f"cent, which is a further demonstration that it is not a usable filter")

out["m3_two_dimensional_sweep"] = {
    "grid": grid,
    "envelope_one_at_a_time": env_oaat,
    "envelope_one_at_a_time_admissible": env_oaat_adm,
    "envelope_full_cross": env_all,
    "envelope_full_cross_admissible": env_all_adm,
    "envelope_linear_only": env_lin,
    "envelope_linear_only_admissible": env_lin_adm,
    "primary_window_by_trend_order": primary,
    "most_extreme_admitted_cell": worst_admitted,
    "note": ("the published sweep varied one dimension only, the fit-window start, "
             "and held the trend linear; on the same 96-month primary window a "
             f"quadratic trend gives {primary['quadratic']['excess']:,.0f} and a "
             f"cubic {primary['cubic']['excess']:,.0f}, both passing the post hoc "
             "admissibility diagnostic, so the published envelope of 8,212 to 11,896 "
             "with a lowest bound of 5,314, since superseded and withdrawn, was an "
             "artefact of holding the trend "
             "order fixed. The full nine-by-three cross is reported for completeness "
             "but short windows cannot support a cubic trend: the 15-month window "
             "leaves 3 residual degrees of freedom and its projections diverge.")}

# correlation between excess and screening statistic on the full grid
finite = [g for g in allv if g["point_estimable"]]
ex_g = np.array([g["excess"] for g in finite])
sc_g = np.array([g["screening_statistic"] for g in finite])
rho_g = stats.spearmanr(ex_g, sc_g)
pear_g = stats.pearsonr(ex_g, sc_g)
ex_o = np.array([g["excess"] for g in one_at_a_time])
sc_o = np.array([g["screening_statistic"] for g in one_at_a_time])
rho_o = stats.spearmanr(ex_o, sc_o)
pear_o = stats.pearsonr(ex_o, sc_o)
print(f"\n   across all {len(allv)} cells the excess and the screening statistic "
      f"correlate at Spearman {rho_g.statistic:.3f}, Pearson {pear_g.statistic:.3f}")
print(f"   across the {len(one_at_a_time)} one-at-a-time cells, Spearman "
      f"{rho_o.statistic:.3f}, Pearson {pear_o.statistic:.3f}")
out["m2_admissibility"]["spearman_full_grid"] = float(rho_g.statistic)
out["m2_admissibility"]["pearson_full_grid"] = float(pear_g.statistic)
out["m2_admissibility"]["spearman_one_at_a_time"] = float(rho_o.statistic)
out["m2_admissibility"]["pearson_one_at_a_time"] = float(pear_o.statistic)

# =========================================================================
# MINORS
# =========================================================================
banner("MINORS")

# --- placebo false-positive count ---------------------------------------
with open(RESULTS / "attack.json") as fh:
    att = json.load(fh)
pl = att["attack1"]["placebo"]
excl = {k: v for k, v in pl.items() if not (v["excess_lo95"] <= 0 <= v["excess_hi95"])}
pos = {k: v for k, v in excl.items() if v["excess_point"] > 0}
print(f"placebo intervals excluding zero: {len(excl)} of {len(pl)} "
      f"({', '.join(sorted(excl))}); of which positive {len(pos)} "
      f"({', '.join(sorted(pos))})")
out["minor_placebo_false_positives"] = {
    "n_placebos": len(pl),
    "n_intervals_excluding_zero": len(excl),
    "which": sorted(excl),
    "n_positive": len(pos), "which_positive": sorted(pos),
    "false_positive_rate": float(len(excl) / len(pl)),
    "nominal_level": 0.05,
    "note": ("the published text counted only the two positive significant placebos; "
             "three of six intervals exclude zero, so the machinery's realised "
             "false-positive rate on this series is 3 of 6 at a nominal 5 per cent "
             "level, which bears directly on how tightly the headline interval "
             "should be read")}

# --- the wider bootstrap envelope on the headline ------------------------
sw = att["attack1"]["fit_window_sweep"]["2015-01"]
b4 = att["baseline"]
env = {
    "excess_point": float(b4["excess_point"]),
    "excess_lo95_4000_draws": float(b4["excess_lo95"]),
    "excess_hi95_4000_draws": float(b4["excess_hi95"]),
    "excess_lo95_2000_draws": float(sw["excess_lo95"]),
    "excess_hi95_2000_draws": float(sw["excess_hi95"]),
    "wider_envelope_excess": [float(min(b4["excess_lo95"], sw["excess_lo95"])),
                              float(max(b4["excess_hi95"], sw["excess_hi95"]))],
    "pct_lo95_4000_draws": float(b4["pct_excess_lo95"]),
    "pct_hi95_4000_draws": float(b4["pct_excess_hi95"]),
    "pct_lo95_2000_draws": float(sw["pct_excess_lo95"]),
    "pct_hi95_2000_draws": float(sw["pct_excess_hi95"]),
    "wider_envelope_pct": [float(min(b4["pct_excess_lo95"], sw["pct_excess_lo95"])),
                           float(max(b4["pct_excess_hi95"], sw["pct_excess_hi95"]))],
}
print(f"headline interval, wider envelope across the 2,000- and 4,000-draw runs: "
      f"[{env['wider_envelope_excess'][0]:,.0f}, {env['wider_envelope_excess'][1]:,.0f}] "
      f"orders, [{env['wider_envelope_pct'][0]:.2f}, {env['wider_envelope_pct'][1]:.2f}] "
      f"per cent")
out["minor_wider_envelope"] = env

# --- local-authority coherence against the actual panel ------------------
la = pd.read_csv(PROC / "la_panel.csv")
lr_2024 = float(ew.loc[ew["year"] == 2024, "DRO_NSA"].sum())
panel_2024 = float(la["dro_2024"].sum())
loc = pd.read_excel(RAW / "insolvencies_by_location_2015_2025.xlsx",
                    sheet_name="Table_3a", header=None)
hdr = loc.index[loc[0].astype(str).str.strip() == "Code"][0]
cols = [str(v).replace(".0", "").strip() for v in loc.iloc[hdr].tolist()]
body = loc.iloc[hdr + 1:].copy()
body.columns = cols
body = body[body["Code"].notna() & body["Code"].astype(str).str.match(r"^[EWK]\d{8}")]
body["2024"] = pd.to_numeric(body["2024"], errors="coerce")
ew_row = float(body.loc[body["Code"] == "K04000001", "2024"].iloc[0])
lower = body[body["Code"].astype(str).str.match(r"^(E0[6789]|W06)")]
lower_sum = float(lower["2024"].sum())
eng_sum = float(lower[lower["Code"].astype(str).str.startswith("E")]["2024"].sum())
wal_sum = float(lower[lower["Code"].astype(str).str.startswith("W")]["2024"].sum())
print(f"\nlocal-authority coherence, calendar 2024 DROs:")
print(f"   long-run monthly CSV, England and Wales           : {lr_2024:,.0f}")
print(f"   location table's own England and Wales total row   : {ew_row:,.0f} "
      f"({100 * ew_row / lr_2024:.2f} per cent) -- two published national totals")
print(f"   sum of the {len(lower)} England and Wales lower-tier rows : "
      f"{lower_sum:,.0f} ({100 * lower_sum / lr_2024:.2f} per cent)")
print(f"   sum of the {len(la)} English rows actually used in the panel: "
      f"{panel_2024:,.0f} ({100 * panel_2024 / lr_2024:.2f} per cent of the England "
      f"and Wales total)")
print(f"   sum of Welsh lower-tier rows: {wal_sum:,.0f}")
print(f"   English panel as a share of the England and Wales lower-tier row sum: "
      f"{100 * panel_2024 / lower_sum:.2f} per cent")
out["minor_la_coherence"] = {
    "longrun_csv_2024_ew": lr_2024,
    "location_table_ew_total_row_2024": ew_row,
    "location_table_ew_total_row_pct_of_longrun": float(100 * ew_row / lr_2024),
    "n_lower_tier_rows_ew": int(len(lower)),
    "lower_tier_row_sum_2024_ew": lower_sum,
    "lower_tier_row_sum_pct_of_longrun": float(100 * lower_sum / lr_2024),
    "n_panel_rows_english": int(len(la)),
    "panel_row_sum_2024_english": panel_2024,
    "panel_row_sum_pct_of_longrun_ew": float(100 * panel_2024 / lr_2024),
    "welsh_lower_tier_row_sum_2024": wal_sum,
    "panel_pct_of_lower_tier_row_sum": float(100 * panel_2024 / lower_sum),
    "note": ("the published 100.00 per cent coherence figure compares the location "
             "release's own England and Wales total row with the long-run monthly "
             "CSV, that is, two published national totals. The 294-authority panel "
             "actually used in the distributional and cross-sectional arms is "
             "England only; the England and Wales lower-tier rows sum to "
             f"{100 * lower_sum / lr_2024:.1f} per cent of the national total, and "
             "the English panel rows to "
             f"{100 * panel_2024 / lr_2024:.1f} per cent of it")}

# --- where the net figure is actually stated -----------------------------
man = (BASE / "manuscript" / "MANUSCRIPT.md").read_text()
out["minor_net_beside_gross"] = {
    "claim_in_section_5_1": ("It is stated here, and again in the discussion, beside "
                             "every appearance of the gross figure."),
    "gross_9091_mentions": int(man.count("9,091")),
    "net_1161_mentions": int(man.count("1,161")),
    "verdict": ("FALSE as written: the gross count appears far more often than the "
                "net one, and Sections 5.2, 5.3, 5.7, 5.11, 6.1 and the conclusion "
                "quote the gross figure alone. The claim is deleted and replaced by "
                "an accurate statement of where the net figure is reported.")}
print(f"\nmanuscript mentions of the gross 9,091: "
      f"{out['minor_net_beside_gross']['gross_9091_mentions']}; of the net 1,161: "
      f"{out['minor_net_beside_gross']['net_1161_mentions']}")

with open(RESULTS / "redteam_fixes.json", "w") as fh:
    json.dump(out, fh, indent=2, default=float)
print(f"\nWritten: {RESULTS / 'redteam_fixes.json'}")
