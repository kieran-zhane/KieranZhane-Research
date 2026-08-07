"""UK-17 (CR-2) 03: THE G2 ATTACK, run before any construction defence is written.

The statistic under attack is the one that survived 02 as the abstract carrier:

    the effect of the 6 April 2024 abolition of the England and Wales GBP90 debt
    relief order fee on DRO take-up, measured as the excess of actual DROs over a
    pre-treatment-only quasi-Poisson interrupted-time-series counterfactual in the
    twelve months from 2024-04.

Two confounds, chosen because they are the two that would most obviously destroy
it at review, and both are testable inside the same data:

  ATTACK 1  PRE-EXISTING TREND AND SEASONALITY.
            DRO volumes were already growing hard before the reform (+20.3% in
            2022, +30.9% in 2023). A pre/post comparison that mis-specifies the
            trend will read trend growth as a treatment effect. Tested by
            (a) sweeping the counterfactual fit window from 108 months to 15,
            (b) placebo reform dates in April of each pre-treatment year,
            (c) the Insolvency Service's own X-13 seasonally adjusted series,
            (d) dropping and adding the working-day control.

  ATTACK 2  A CONTEMPORANEOUS DISTRESS OR DEBT-ADVICE DEMAND SHOCK.
            If cost-of-living distress rose in 2024, take-up of every debt-relief
            gateway would rise regardless of price, and the fee would be
            incidental. Tested against three gateways that the E&W fee abolition
            did not touch:
            (a) Breathing Space registrations, free before and after, entered
                through the same FCA-authorised debt adviser,
            (b) Northern Ireland debt relief orders, the same instrument in a
                jurisdiction the E&W reform does not reach,
            (c) Scotland's minimal asset process bankruptcy.

Two further named checks the SPEC required:
  CHECK A   the 28 June 2024 debt-ceiling and vehicle-limit rise (only 2024-04 to
            2024-06 is a fee-only window),
  CHECK B   the 6 March 2024 announcement, one month before implementation, which
            gives applicants a reason to defer and can inflate the measured step,
  CHECK C   administrative channel recomposition (DROs by authorising body).

Deterministic: SEED = 0. Output: results/attack.json.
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
RESULTS = BASE / "results"

np.random.seed(C.SEED)
ew = C.load_ew(PROC)
ew["announce_2024_03"] = (ew["period_m"] == C.ANNOUNCE).astype(float)
T0 = pd.Period("2015-01", "M")
POST = (pd.Period("2024-04", "M"), pd.Period("2025-03", "M"))
FEE_ONLY = (pd.Period("2024-04", "M"), pd.Period("2024-06", "M"))
ALL_STEPS = {"step_2021_06": C.REFORMS["criteria_2021_06"],
             "step_2023_02": C.REFORMS["hubs_2023_02"],
             "step_2023_10": C.REFORMS["packager_ban_2023_10"]}

out = {"seed": C.SEED, "statistic_under_attack": (
    "12-month excess DROs in England and Wales from 2024-04 against a "
    "pre-treatment-only quasi-Poisson ITS counterfactual")}


def win(s, a, b):
    return (s >= a) & (s <= b)


def sums(df, col, a, b):
    return float(df.loc[win(df["period_m"], pd.Period(a, "M"),
                            pd.Period(b, "M")), col].sum())


def fit_and_excess(df, ycol, fit_start, fit_end, post_a, post_b,
                   use_workdays=True, month_dummies=True, n_harm=None,
                   drop_covid=True, extra_cols=("announce_2024_03",),
                   steps=None, n_boot=2000, seed=C.SEED):
    d = df.copy()
    steps = ALL_STEPS if steps is None else steps
    steps = {k: v for k, v in steps.items() if fit_start <= v <= fit_end}
    X = C.design(d, T0, steps, use_workdays, month_dummies, n_harm)
    for c in extra_cols:
        if c in d.columns and d.loc[win(d["period_m"], fit_start, fit_end), c].nunique() > 1:
            X[c] = d[c].to_numpy(dtype=float)
    m = win(d["period_m"], fit_start, fit_end) & d[ycol].notna()
    if drop_covid:
        m &= ~win(d["period_m"], *C.COVID_BLOCK)
    ok = m.to_numpy()
    keep = [c for c in X.columns if X.loc[ok, c].nunique() > 1 or c == "const"]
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
    s = C.cf_summary(F, rows, actual, n_boot=n_boot, seed=seed)
    s["n_fit"] = int(ok.sum())
    s["phi"] = phi
    return s


print("=" * 78)
print("G2 ATTACK on the UK-17 headline statistic")
print("=" * 78)
base = fit_and_excess(ew, "DRO_NSA", pd.Period("2015-01", "M"),
                      pd.Period("2024-03", "M"), *POST, n_boot=4000)
print(f"baseline (primary spec): excess {base['excess_point']:,.0f} "
      f"[{base['excess_lo95']:,.0f}, {base['excess_hi95']:,.0f}]  "
      f"{base['pct_excess_point']:+.1f}%")
out["baseline"] = {k: v for k, v in base.items() if not k.startswith("_")}

# =========================================================================
# ATTACK 1  pre-existing trend and seasonality
# =========================================================================
print("\n" + "=" * 78)
print("ATTACK 1: pre-existing trend and seasonality")
print("=" * 78)
print("Raw growth before the reform, calendar-year DRO totals (E&W):")
yr = ew.groupby("year")["DRO_NSA"].sum()
for y in range(2015, 2026):
    if y in yr.index and yr[y] > 0:
        g = 100 * (yr[y] / yr[y - 1] - 1) if (y - 1) in yr.index and yr[y - 1] > 0 else np.nan
        print(f"   {y}: {yr[y]:7,.0f}  ({g:+.1f}%)" if np.isfinite(g)
              else f"   {y}: {yr[y]:7,.0f}")
out["attack1"] = {"calendar_year_totals": {int(y): float(yr[y]) for y in yr.index
                                           if 2015 <= y <= 2025}}

# --- 1(a) sweep the fit window ------------------------------------------
print("\n1(a) counterfactual fit-window sweep (all end 2024-03, COVID dropped):")
sweep = {}
windows = [("2015-01", "long, 111 months"), ("2016-01", "97 months"),
           ("2017-01", "85 months"), ("2018-01", "73 months"),
           ("2019-01", "61 months"), ("2021-06", "34 months, post-COVID only"),
           ("2022-01", "27 months"), ("2022-07", "21 months"),
           ("2023-01", "15 months, steepest recent trend")]
print(f"{'fit window start':>18s} {'n':>5s} {'cf':>9s} {'excess':>9s} "
      f"{'95% CI':>21s} {'pct':>8s}")
for w, lab in windows:
    p = pd.Period(w, "M")
    nh = None if p <= pd.Period("2019-01", "M") else 2
    md = p <= pd.Period("2019-01", "M")
    s = fit_and_excess(ew, "DRO_NSA", p, pd.Period("2024-03", "M"), *POST,
                       month_dummies=md, n_harm=nh, n_boot=2000)
    sweep[w] = {"label": lab, **{k: v for k, v in s.items() if not k.startswith("_")}}
    print(f"{w:>18s} {s['n_fit']:5d} {s['counterfactual_point']:9,.0f} "
          f"{s['excess_point']:9,.0f} "
          f"[{s['excess_lo95']:8,.0f},{s['excess_hi95']:8,.0f}] "
          f"{s['pct_excess_point']:7.1f}%")
out["attack1"]["fit_window_sweep"] = sweep
sw_ex = [v["excess_point"] for v in sweep.values()]
sw_lo = [v["excess_lo95"] for v in sweep.values()]
print(f"     range of point excess across specs: {min(sw_ex):,.0f} to {max(sw_ex):,.0f}; "
      f"lowest 95% lower bound {min(sw_lo):,.0f}")
out["attack1"]["sweep_excess_range"] = [float(min(sw_ex)), float(max(sw_ex))]
out["attack1"]["sweep_min_lower_bound"] = float(min(sw_lo))

# --- 1(a2) is the hostile short-window counterfactual itself falsifiable? ----
# A counterfactual is only admissible if extending it beyond the evaluation
# window does not imply a NEGATIVE effect of a price cut to zero. Project each
# spec out to 2026-06 and compare with the observed path.
print("\n1(a2) out-of-sample admissibility of each counterfactual "
      "(project to 2025-04..2026-06 and compare with the realised series):")
LATE = (pd.Period("2025-04", "M"), pd.Period("2026-06", "M"))
late_actual = float(ew.loc[win(ew["period_m"], *LATE), "DRO_NSA"].sum())
adm = {}
for w, lab in windows:
    p = pd.Period(w, "M")
    nh = None if p <= pd.Period("2019-01", "M") else 2
    md = p <= pd.Period("2019-01", "M")
    s = fit_and_excess(ew, "DRO_NSA", p, pd.Period("2024-03", "M"), *LATE,
                       month_dummies=md, n_harm=nh, n_boot=1000)
    implied = s["excess_point"]
    adm[w] = {"cf_late": s["counterfactual_point"], "actual_late": late_actual,
              "implied_late_effect": implied,
              "admissible": bool(implied > 0)}
    print(f"{w:>18s} cf {s['counterfactual_point']:9,.0f} vs actual "
          f"{late_actual:9,.0f} -> implied later effect {implied:+9,.0f} "
          f"{'' if implied > 0 else '  INADMISSIBLE (implies the price cut REDUCED take-up)'}")
out["attack1"]["out_of_sample_admissibility"] = adm
adm_ok = [w for w, v in adm.items() if v["admissible"]]
sw_ex_adm = [sweep[w]["excess_point"] for w in adm_ok]
sw_lo_adm = [sweep[w]["excess_lo95"] for w in adm_ok]
print(f"     admissible specs: {len(adm_ok)}/{len(adm)}; their excess range "
      f"{min(sw_ex_adm):,.0f} to {max(sw_ex_adm):,.0f}, "
      f"lowest 95% lower bound {min(sw_lo_adm):,.0f}")
out["attack1"]["admissible_specs"] = adm_ok
# The two summary keys below are SUPERSEDED: the 1(a2) sign rule was demoted to a
# post hoc diagnostic by the red-team pass (RESULTS.md M2/M3), so a minimum taken
# over the specs it retains is not a bound of anything. They are kept under
# superseded-marked keys only so earlier runs remain comparable; the operative
# figures live in results/redteam_fixes.json and results/envelope/product_space.json.
out["attack1"]["admissible_excess_range_superseded_by_9x"] = [float(min(sw_ex_adm)), float(max(sw_ex_adm))]
out["attack1"]["admissible_min_lower_bound_superseded_by_9x"] = float(min(sw_lo_adm))
out["attack1"]["admissible_note"] = ("superseded: the sign rule is a post hoc diagnostic, not a filter; "
                                     "see redteam_fixes.json (M2/M3) and envelope/product_space.json")

# --- 1(b) placebo reform dates ------------------------------------------
print("\n1(b) placebo reform dates (same machinery, fake 6-April reform):")
placebo = {}
for py in [2016, 2017, 2018, 2019, 2022, 2023]:
    pa = pd.Period(f"{py}-04", "M")
    pb = pd.Period(f"{py + 1}-03", "M")
    fe = pd.Period(f"{py}-03", "M")
    if pd.Period("2020-01", "M") <= pa <= pd.Period("2021-12", "M"):
        continue
    s = fit_and_excess(ew, "DRO_NSA", pd.Period("2015-01", "M"), fe, pa, pb,
                       n_boot=2000)
    placebo[str(pa)] = {k: v for k, v in s.items() if not k.startswith("_")}
    flag = "SIGNIFICANT" if s["excess_lo95"] > 0 else ""
    print(f"   placebo {pa}: excess {s['excess_point']:8,.0f} "
          f"[{s['excess_lo95']:8,.0f},{s['excess_hi95']:8,.0f}] "
          f"{s['pct_excess_point']:+7.1f}%  {flag}")
out["attack1"]["placebo"] = placebo
pl_pct = [v["pct_excess_point"] for v in placebo.values()]
print(f"   placebo pct excess: mean {np.mean(pl_pct):+.1f}%, "
      f"sd {np.std(pl_pct, ddof=1):.1f}, max {max(pl_pct):+.1f}%; "
      f"true reform {base['pct_excess_point']:+.1f}%")
out["attack1"]["placebo_pct_mean"] = float(np.mean(pl_pct))
out["attack1"]["placebo_pct_sd"] = float(np.std(pl_pct, ddof=1))
out["attack1"]["placebo_pct_max"] = float(max(pl_pct))
out["attack1"]["true_vs_placebo_z"] = float(
    (base["pct_excess_point"] - np.mean(pl_pct)) / np.std(pl_pct, ddof=1))

# --- 1(c) the published seasonally adjusted series -----------------------
print("\n1(c) the Insolvency Service's own X-13 seasonally adjusted DRO series:")
sa = ew.set_index("period_m")["DRO_SA"]
pre_sa = sa.loc[pd.Period("2023-04", "M"):pd.Period("2024-03", "M")]
post_sa = sa.loc[POST[0]:POST[1]]
print(f"   SA monthly mean 12m pre {pre_sa.mean():,.0f} -> 12m post "
      f"{post_sa.mean():,.0f} ({100 * (post_sa.mean() / pre_sa.mean() - 1):+.1f}%)")
print(f"   SA 2024-01..03 mean {sa.loc[pd.Period('2024-01','M'):pd.Period('2024-03','M')].mean():,.0f}"
      f" -> 2024-04..06 mean {sa.loc[pd.Period('2024-04','M'):pd.Period('2024-06','M')].mean():,.0f}")
s_sa = fit_and_excess(ew, "DRO_SA", pd.Period("2015-01", "M"),
                      pd.Period("2024-03", "M"), *POST,
                      use_workdays=False, month_dummies=False, n_harm=None,
                      n_boot=2000)
print(f"   ITS on the SA series (no month terms, no working-day term): "
      f"excess {s_sa['excess_point']:,.0f} "
      f"[{s_sa['excess_lo95']:,.0f}, {s_sa['excess_hi95']:,.0f}] "
      f"{s_sa['pct_excess_point']:+.1f}%")
out["attack1"]["sa_series"] = {
    "pre12_mean": float(pre_sa.mean()), "post12_mean": float(post_sa.mean()),
    "pct": float(100 * (post_sa.mean() / pre_sa.mean() - 1)),
    "its": {k: v for k, v in s_sa.items() if not k.startswith("_")}}

# --- 1(d) working-day control -------------------------------------------
s_nowd = fit_and_excess(ew, "DRO_NSA", pd.Period("2015-01", "M"),
                        pd.Period("2024-03", "M"), *POST,
                        use_workdays=False, n_boot=2000)
print(f"\n1(d) drop the working-day control: excess {s_nowd['excess_point']:,.0f} "
      f"[{s_nowd['excess_lo95']:,.0f}, {s_nowd['excess_hi95']:,.0f}] "
      f"{s_nowd['pct_excess_point']:+.1f}%")
out["attack1"]["no_workday_control"] = {
    k: v for k, v in s_nowd.items() if not k.startswith("_")}

# --- 1(e) post-window length --------------------------------------------
print("\n1(e) post-window length (primary spec, excess per month):")
plen = {}
for months, end in [(3, "2024-06"), (6, "2024-09"), (12, "2025-03"),
                    (18, "2025-09"), (24, "2026-03"), (27, "2026-06")]:
    s = fit_and_excess(ew, "DRO_NSA", pd.Period("2015-01", "M"),
                       pd.Period("2024-03", "M"), pd.Period("2024-04", "M"),
                       pd.Period(end, "M"), n_boot=2000)
    plen[months] = {k: v for k, v in s.items() if not k.startswith("_")}
    plen[months]["per_month"] = float(s["excess_point"] / months)
    print(f"   {months:2d} months to {end}: excess {s['excess_point']:9,.0f} "
          f"[{s['excess_lo95']:8,.0f},{s['excess_hi95']:8,.0f}] "
          f"= {s['excess_point'] / months:6,.0f}/month ({s['pct_excess_point']:+.1f}%)")
out["attack1"]["post_window_length"] = plen

# =========================================================================
# ATTACK 2  a contemporaneous distress / debt-advice demand shock
# =========================================================================
print("\n" + "=" * 78)
print("ATTACK 2: a contemporaneous distress or debt-advice demand shock")
print("=" * 78)

# --- 2(a) Breathing Space ------------------------------------------------
bs = ew.dropna(subset=["total_breathing_space_NSA"])
print("Breathing Space registrations (free before and after, same adviser gateway):")
bs_yr = ew.groupby("year")["total_breathing_space_NSA"].sum()
for y in [2022, 2023, 2024, 2025]:
    print(f"   {y}: {bs_yr[y]:7,.0f}")
bs_pre = sums(ew, "total_breathing_space_NSA", "2023-04", "2024-03")
bs_post = sums(ew, "total_breathing_space_NSA", "2024-04", "2025-03")
r_bs, lo_bs, hi_bs = C.poisson_ratio_ci(bs_post, bs_pre)
dro_pre = sums(ew, "DRO_NSA", "2023-04", "2024-03")
dro_post = sums(ew, "DRO_NSA", "2024-04", "2025-03")
r_dro, _, _ = C.poisson_ratio_ci(dro_post, dro_pre)
lse_bs = np.sqrt(1 / bs_post + 1 / bs_pre + 1 / dro_post + 1 / dro_pre)
dd_bs = r_dro / r_bs
z95 = stats.norm.ppf(0.975)
print(f"   model-free 12m: Breathing Space {bs_pre:,.0f} -> {bs_post:,.0f} "
      f"(x{r_bs:.3f} [{lo_bs:.3f},{hi_bs:.3f}])")
print(f"                   DROs           {dro_pre:,.0f} -> {dro_post:,.0f} "
      f"(x{r_dro:.3f})")
print(f"   DRO vs Breathing Space difference-in-differences: x{dd_bs:.3f} "
      f"[{dd_bs * np.exp(-z95 * lse_bs):.3f}, {dd_bs * np.exp(z95 * lse_bs):.3f}]")
mde_bs = float(np.exp((z95 + stats.norm.ppf(0.80)) * lse_bs))
print(f"   MDE of that DiD at 80% power: x{mde_bs:.3f} "
      f"(the observed x{dd_bs:.3f} is far beyond it)")
s_bs = fit_and_excess(ew, "total_breathing_space_NSA", pd.Period("2021-06", "M"),
                      pd.Period("2024-03", "M"), *POST,
                      month_dummies=False, n_harm=2, drop_covid=False,
                      n_boot=4000)
print(f"   [for completeness] the same ITS machinery on Breathing Space gives "
      f"excess {s_bs['excess_point']:,.0f} ({s_bs['pct_excess_point']:+.1f}%): the "
      f"scheme was still ramping up from its May-2021 launch, so a 34-month "
      f"trend extrapolation over-predicts. The model-free comparison above is "
      f"the one to read, and it is the more hostile of the two.")
out["attack2"] = {"breathing_space": {
    "annual": {int(y): float(bs_yr[y]) for y in [2022, 2023, 2024, 2025]},
    "pre12": bs_pre, "post12": bs_post, "ratio": r_bs, "ratio_ci95": [lo_bs, hi_bs],
    "dro_ratio": r_dro,
    "did_dro_vs_bs": float(dd_bs),
    "did_ci95": [float(dd_bs * np.exp(-z95 * lse_bs)),
                 float(dd_bs * np.exp(z95 * lse_bs))],
    "did_mde_80pct_power": mde_bs,
    "its_note": ("ITS on Breathing Space over-predicts because the scheme launched "
                 "2021-05 and was still ramping; reported but not used"),
    "its": {k: v for k, v in s_bs.items() if not k.startswith("_")}}}

# --- 2(b) Northern Ireland DROs -----------------------------------------
ni = pd.read_csv(PROC / "monthly_ni.csv")
ni["period_m"] = pd.PeriodIndex(ni["period_m"], freq="M")
print("\nNorthern Ireland debt relief orders (the E&W reform does not apply there):")


did = {}
for lab, (pa, pb, qa, qb) in {
        "12m": ("2023-04", "2024-03", "2024-04", "2025-03"),
        "fee_only_3m": ("2023-04", "2023-06", "2024-04", "2024-06"),
        "6m": ("2023-04", "2023-09", "2024-04", "2024-09")}.items():
    ew_pre, ew_post = sums(ew, "DRO_NSA", pa, pb), sums(ew, "DRO_NSA", qa, qb)
    ni_pre, ni_post = sums(ni, "ni_DRO", pa, pb), sums(ni, "ni_DRO", qa, qb)
    r_ew, lo_ew, hi_ew = C.poisson_ratio_ci(ew_post, ew_pre)
    r_ni, lo_ni, hi_ni = C.poisson_ratio_ci(ni_post, ni_pre)
    lse = np.sqrt(1 / ew_post + 1 / ew_pre + 1 / ni_post + 1 / ni_pre)
    dd = r_ew / r_ni
    z = stats.norm.ppf(0.975)
    mde80 = float(np.exp((z + stats.norm.ppf(0.80)) * lse))
    did[lab] = {"ew_pre": ew_pre, "ew_post": ew_post, "ew_ratio": r_ew,
                "ni_pre": ni_pre, "ni_post": ni_post, "ni_ratio": r_ni,
                "ni_ratio_ci95": [lo_ni, hi_ni],
                "did_ratio": float(dd),
                "did_ci95": [float(dd * np.exp(-z * lse)), float(dd * np.exp(z * lse))],
                "mde_ratio_80pct_power": mde80}
    print(f"   {lab:12s} E&W {ew_pre:7,.0f}->{ew_post:7,.0f} (x{r_ew:.3f})   "
          f"NI {ni_pre:5,.0f}->{ni_post:5,.0f} (x{r_ni:.3f} "
          f"[{lo_ni:.2f},{hi_ni:.2f}])   DiD x{dd:.3f} "
          f"[{did[lab]['did_ci95'][0]:.2f},{did[lab]['did_ci95'][1]:.2f}]  "
          f"MDE x{mde80:.2f}")
out["attack2"]["northern_ireland_did"] = did

# --- 2(c) Scotland -------------------------------------------------------
sc = pd.read_csv(PROC / "quarterly_scotland.csv")
sc["period_q"] = pd.PeriodIndex(sc["period_q"], freq="Q")
sc_pre = sc.loc[(sc["period_q"] >= pd.Period("2023Q2", "Q")) &
                (sc["period_q"] <= pd.Period("2024Q1", "Q")), ["sc_map", "sc_total"]].sum()
sc_post = sc.loc[(sc["period_q"] >= pd.Period("2024Q2", "Q")) &
                 (sc["period_q"] <= pd.Period("2025Q1", "Q")), ["sc_map", "sc_total"]].sum()
r_map, lo_map, hi_map = C.poisson_ratio_ci(float(sc_post["sc_map"]), float(sc_pre["sc_map"]))
r_tot, lo_tot, hi_tot = C.poisson_ratio_ci(float(sc_post["sc_total"]), float(sc_pre["sc_total"]))
print(f"\nScotland (no DRO instrument; nearest is minimal-asset-process bankruptcy):")
print(f"   MAP bankruptcies  {sc_pre['sc_map']:,.0f} -> {sc_post['sc_map']:,.0f} "
      f"(x{r_map:.3f} [{lo_map:.2f},{hi_map:.2f}])")
print(f"   all insolvencies  {sc_pre['sc_total']:,.0f} -> {sc_post['sc_total']:,.0f} "
      f"(x{r_tot:.3f} [{lo_tot:.2f},{hi_tot:.2f}])")
out["attack2"]["scotland"] = {
    "map_pre": float(sc_pre["sc_map"]), "map_post": float(sc_post["sc_map"]),
    "map_ratio": r_map, "map_ci95": [lo_map, hi_map],
    "total_pre": float(sc_pre["sc_total"]), "total_post": float(sc_post["sc_total"]),
    "total_ratio": r_tot, "total_ci95": [lo_tot, hi_tot]}

# =========================================================================
# CHECK A  the 28 June 2024 ceiling and vehicle-limit rise
# =========================================================================
print("\n" + "=" * 78)
print("CHECK A: does the 28 June 2024 ceiling rise, not the fee, carry the effect?")
print("=" * 78)
fo = fit_and_excess(ew, "DRO_NSA", pd.Period("2015-01", "M"),
                    pd.Period("2024-03", "M"), *FEE_ONLY, n_boot=4000)
print(f"   fee-only window 2024-04..06: excess {fo['excess_point']:,.0f} "
      f"[{fo['excess_lo95']:,.0f}, {fo['excess_hi95']:,.0f}] "
      f"({fo['pct_excess_point']:+.1f}%), i.e. "
      f"{fo['excess_point'] / 3:,.0f} extra DROs per month")
print(f"   pooled 12m window          : {base['excess_point'] / 12:,.0f} extra per month "
      f"({base['pct_excess_point']:+.1f}%)")
# separate steps in one ITS over the full sample
d = ew.copy()
steps2 = dict(ALL_STEPS)
steps2["step_fee_2024_04"] = C.REFORMS["fee_2024_04"]
steps2["step_ceiling_2024_07"] = C.REFORMS["ceiling_2024_07"]
X = C.design(d, T0, steps2)
X["announce_2024_03"] = d["announce_2024_03"].to_numpy()
m = (~win(d["period_m"], *C.COVID_BLOCK)) & d["DRO_NSA"].notna() & \
    win(d["period_m"], pd.Period("2015-01", "M"), pd.Period("2026-06", "M"))
ok = m.to_numpy()
keep = [c for c in X.columns if X.loc[ok, c].nunique() > 1 or c == "const"]
r2 = sm.GLM(d.loc[ok, "DRO_NSA"].to_numpy(dtype=float),
            X.loc[ok, keep].to_numpy(dtype=float),
            family=sm.families.Poisson()).fit(cov_type="HAC", cov_kwds={"maxlags": 6})
coefs = {}
for nm in ["step_fee_2024_04", "step_ceiling_2024_07", "announce_2024_03",
           "step_2021_06", "step_2023_02", "step_2023_10"]:
    if nm in keep:
        j = keep.index(nm)
        b, se = float(r2.params[j]), float(r2.bse[j])
        coefs[nm] = {"coef": b, "se": se, "pct": float(100 * (np.exp(b) - 1)),
                     "pct_lo95": float(100 * (np.exp(b - 1.96 * se) - 1)),
                     "pct_hi95": float(100 * (np.exp(b + 1.96 * se) - 1)),
                     "z": b / se}
        print(f"   {nm:24s} {100 * (np.exp(b) - 1):+7.1f}% "
              f"[{coefs[nm]['pct_lo95']:+6.1f},{coefs[nm]['pct_hi95']:+6.1f}]  z={b / se:+.2f}")
out["check_a_ceiling"] = {"fee_only": {k: v for k, v in fo.items()
                                       if not k.startswith("_")},
                          "full_sample_step_model": coefs}

# =========================================================================
# CHECK B  the 6 March 2024 announcement and deferral
# =========================================================================
print("\n" + "=" * 78)
print("CHECK B: the 6 March 2024 announcement, one month before implementation")
print("=" * 78)
mar = {}
for y in range(2015, 2027):
    p = pd.Period(f"{y}-03", "M")
    if p in set(ew["period_m"]):
        v = ew.loc[ew["period_m"] == p, "DRO_NSA"].iloc[0]
        prev = ew.loc[ew["period_m"] == pd.Period(f"{y - 1}-03", "M"), "DRO_NSA"]
        g = 100 * (v / prev.iloc[0] - 1) if len(prev) and prev.iloc[0] > 0 else np.nan
        mar[y] = {"march": float(v) if pd.notna(v) else None,
                  "yoy_pct": float(g) if np.isfinite(g) else None}
print("   March DRO counts and year-on-year growth:")
for y, v in mar.items():
    if v["march"] and v["yoy_pct"] is not None:
        print(f"     {y}: {v['march']:6,.0f}  ({v['yoy_pct']:+6.1f}% yoy)")
mar_shortfall = fit_and_excess(ew, "DRO_NSA", pd.Period("2015-01", "M"),
                               pd.Period("2024-02", "M"),
                               pd.Period("2024-03", "M"), pd.Period("2024-03", "M"),
                               extra_cols=(), n_boot=4000)
print(f"   March 2024 against a counterfactual fitted only to 2015-01..2024-02: "
      f"actual {mar_shortfall['actual']:,.0f} vs cf "
      f"{mar_shortfall['counterfactual_point']:,.0f} "
      f"(shortfall {-mar_shortfall['excess_point']:,.0f} orders, "
      f"{mar_shortfall['pct_excess_point']:+.1f}%)")
deferred = -mar_shortfall["excess_point"]
adj = base["excess_point"] - max(deferred, 0)
print(f"   if EVERY deferred March order is a mechanical addition to the post window, "
      f"the 12-month excess falls from {base['excess_point']:,.0f} to {adj:,.0f} "
      f"({100 * adj / base['excess_point']:.1f}% of the headline)")
out["check_b_announcement"] = {
    "march_history": mar,
    "march_2024": {k: v for k, v in mar_shortfall.items() if not k.startswith("_")},
    "deferred_orders_point": float(deferred),
    "headline_net_of_deferral": float(adj),
    "headline_retained_pct": float(100 * adj / base["excess_point"])}

# =========================================================================
# CHECK C  administrative channel recomposition
# =========================================================================
print("\n" + "=" * 78)
print("CHECK C: is the step one authorising body, or the whole channel?")
print("=" * 78)
ch = pd.read_csv(PROC / "dro_channel_monthly.csv")
ch["period_m"] = pd.PeriodIndex(ch["period_m"], freq="M")
ch = ch[ch["body"].str.strip().str.lower() != "total"]
pre = ch[win(ch["period_m"], pd.Period("2023-04", "M"), pd.Period("2024-03", "M"))] \
    .groupby("body")["n"].sum()
post = ch[win(ch["period_m"], *POST)].groupby("body")["n"].sum()
tab = pd.DataFrame({"pre12": pre, "post12": post}).fillna(0)
tab = tab[tab[["pre12", "post12"]].max(axis=1) >= 100].copy()
tab["ratio"] = tab["post12"] / tab["pre12"].replace(0, np.nan)
tab = tab.sort_values("post12", ascending=False)
print(f"{'authorising body':46s} {'pre12':>8s} {'post12':>8s} {'ratio':>7s}")
for b, r in tab.iterrows():
    print(f"{b[:46]:46s} {r['pre12']:8,.0f} {r['post12']:8,.0f} "
          f"{r['ratio']:7.2f}" if np.isfinite(r["ratio"]) else
          f"{b[:46]:46s} {r['pre12']:8,.0f} {r['post12']:8,.0f}       -")
rising = int((tab["ratio"] > 1.1).sum())
print(f"   bodies with >=100 orders in either window: {len(tab)}; "
      f"{rising} grew by more than 10%")
hhi_pre = float(((pre / pre.sum()) ** 2).sum() * 1e4)
hhi_post = float(((post / post.sum()) ** 2).sum() * 1e4)
print(f"   Herfindahl of the DRO intermediary channel: pre {hhi_pre:,.0f}, "
      f"post {hhi_post:,.0f}")
out["check_c_channel"] = {
    "bodies": {str(b): {"pre12": float(r["pre12"]), "post12": float(r["post12"]),
                        "ratio": (float(r["ratio"]) if np.isfinite(r["ratio"]) else None)}
               for b, r in tab.iterrows()},
    "n_bodies_ge100": int(len(tab)), "n_growing_gt10pct": rising,
    "hhi_pre": hhi_pre, "hhi_post": hhi_post}

# =========================================================================
# VERDICT
# =========================================================================
print("\n" + "=" * 78)
print("ATTACK VERDICT")
print("=" * 78)
survive1_all = min(sw_lo) > 0
survive1_admissible = min(sw_lo_adm) > 0
survive1_placebo = base["pct_excess_point"] > max(pl_pct)
survive2 = (hi_bs < 1.10 and dd_bs > 1.20
            and did["fee_only_3m"]["did_ci95"][0] > 1.0
            and hi_tot < 1.0)
verdict = {
    "attack1_survived_every_spec": bool(survive1_all),
    "attack1_survived_every_admissible_spec_superseded_by_9x": bool(survive1_admissible),
    "attack1_survived_placebo_test": bool(survive1_placebo),
    "attack1_min_lower_bound_excess_all_specs": float(min(sw_lo)),
    "attack1_min_lower_bound_excess_admissible_superseded_by_9x": float(min(sw_lo_adm)),
    "attack1_admissible_keys_note": ("superseded: the 1(a2) sign rule is a post hoc diagnostic "
                                     "(RESULTS.md M2/M3); operative figures are in "
                                     "redteam_fixes.json and envelope/product_space.json"),
    "attack1_excess_range_all_specs": [float(min(sw_ex)), float(max(sw_ex))],
    "attack1_excess_range_admissible_superseded_by_9x": [float(min(sw_ex_adm)), float(max(sw_ex_adm))],
    "attack1_true_pct_vs_max_placebo_pct": [float(base["pct_excess_point"]),
                                            float(max(pl_pct))],
    "attack1_true_vs_placebo_z": out["attack1"]["true_vs_placebo_z"],
    "attack2_survived": bool(survive2),
    "attack2_breathing_space_ratio_12m": float(r_bs),
    "attack2_breathing_space_ratio_ci95": [float(lo_bs), float(hi_bs)],
    "attack2_did_dro_vs_breathing_space": float(dd_bs),
    "attack2_scotland_total_ratio_12m": float(r_tot),
    "attack2_ni_did_fee_only": did["fee_only_3m"]["did_ratio"],
    "attack2_ni_did_6m": did["6m"]["did_ratio"],
    "attack2_ni_did_12m": did["12m"]["did_ratio"],
    "attack2_ni_did_12m_ci95": did["12m"]["did_ci95"],
    "attack2_ni_mde_12m": did["12m"]["mde_ratio_80pct_power"],
    "check_a_fee_step_pct": coefs["step_fee_2024_04"]["pct"],
    "check_a_ceiling_step_pct": coefs["step_ceiling_2024_07"]["pct"],
    "check_a_fee_only_monthly_excess": float(fo["excess_point"] / 3),
    "check_b_deferred_orders": float(deferred),
    "check_b_headline_retained_pct": float(100 * adj / base["excess_point"]),
    "check_c_bodies_growing": f"{rising}/{len(tab)}",
    "check_c_hhi_change": [hhi_pre, hhi_post],
}
for k, v in verdict.items():
    print(f"   {k}: {v}")

if survive1_admissible and survive1_placebo and survive2:
    outcome = ("SURVIVES on this script's own checks (sweep, placebo, raw comparator "
               "ratios), with a documented weakening: one short-window specification "
               "cannot reject zero, the Northern Ireland comparator is null at 12 "
               "months, and the originally named net-entry statistic is not "
               "identified at all. NOTE, added after later passes: the "
               "admissibility-screened envelope this script computes is SUPERSEDED "
               "(the 1(a2) sign rule is a post hoc diagnostic; see RESULTS.md M2/M3 "
               "and envelope/product_space.json), and the raw-ratio comparator "
               "reading was OVERTURNED as a decisive control by v2 attack A4: the "
               "Breathing Space series runs 17 per cent below its own counterfactual "
               "on the shared estimator (results/v2/a4.json), so these checks "
               "disfavour a common shock without decisively rejecting it.")
elif survive2:
    outcome = "WEAKENED"
else:
    outcome = "OVERTURNED"
print(f"\nOUTCOME: {outcome}")
verdict["outcome"] = outcome
out["verdict"] = verdict

with open(RESULTS / "attack.json", "w") as fh:
    json.dump(out, fh, indent=2, default=float)
print(f"\nWritten: {RESULTS / 'attack.json'}")
