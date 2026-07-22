"""UK-17 (CR-2) 04: supporting findings, run after the G2 attack.

  RQ2  Who was priced out? Local-authority long difference around the reform,
       crossed with the English Index of Multiple Deprivation 2019.
  S    Cross-sectional substitution test. The time-series substitution margin
       failed to identify in 02; the 294-LAD cross-section has far more power,
       and differences out the national trend.
  RQ3  Supply side: DRO intermediary channel and IVA provider concentration
       across the reform, scoped to what the publications support.
  RQ4  Measurement validity: how much of the published England and Wales
       individual insolvency series is the fee and eligibility menu rather than
       distress.

Deterministic: SEED = 0. Output: results/supporting.json.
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

out = {"seed": C.SEED}
la = pd.read_csv(PROC / "la_panel.csv")
ew = C.load_ew(PROC)

print("=" * 78)
print("UK-17 SUPPORTING FINDINGS")
print("=" * 78)

# =========================================================================
# RQ2  deprivation gradient in the take-up response
# =========================================================================
print("\n" + "=" * 78)
print("RQ2: who was priced out? LA long difference crossed with IMD 2019")
print("=" * 78)

d = la.dropna(subset=["imd_avg_score", "adult_pop"]).copy()
for y in ["2022", "2023", "2024", "2025"]:
    d[f"dro_rate_{y}"] = 1e4 * d[f"dro_{y}"] / d["adult_pop"]
    d[f"iva_rate_{y}"] = 1e4 * d[f"iva_{y}"] / d["adult_pop"]
    d[f"bnk_rate_{y}"] = 1e4 * d[f"bnk_{y}"] / d["adult_pop"]
d = d[(d["dro_2023"] > 0) & (d["dro_2024"] > 0)].copy()
print(f"LADs in the distributional arm: {len(d)} English lower-tier authorities "
      f"(exact IMD-boundary matches {int(d['imd_exact_match'].sum())}, "
      f"crosswalked {int((~d['imd_exact_match']).sum())})")
print(f"smallest LAD DRO counts 2023: min {d['dro_2023'].min():.0f}, "
      f"5th pct {d['dro_2023'].quantile(0.05):.0f}; "
      f"LADs with fewer than 30 DROs in 2023: {int((d['dro_2023'] < 30).sum())}")

d["imd_q"] = pd.qcut(d["imd_avg_score"], 5, labels=[1, 2, 3, 4, 5]).astype(int)
d["imd_z"] = (d["imd_avg_score"] - d["imd_avg_score"].mean()) / d["imd_avg_score"].std()

print("\nDRO rate per 10,000 adults by IMD quintile (5 = most deprived), "
      "population-weighted:")
print(f"{'quintile':>9s} {'LADs':>5s} {'2022':>7s} {'2023':>7s} {'2024':>7s} "
      f"{'2025':>7s} {'23->24':>8s} {'23->24 pp':>10s}")
qt = {}
for q in range(1, 6):
    g = d[d["imd_q"] == q]
    w = g["adult_pop"]
    r = {y: float((g[f"dro_{y}"].sum() / w.sum()) * 1e4)
         for y in ["2022", "2023", "2024", "2025"]}
    ratio = r["2024"] / r["2023"]
    qt[q] = {"n_lads": int(len(g)), **{f"rate_{y}": v for y, v in r.items()},
             "ratio_23_24": ratio, "pp_change_23_24": r["2024"] - r["2023"],
             "ratio_23_25": r["2025"] / r["2023"],
             "adult_pop": float(w.sum()),
             "dro_2023": float(g["dro_2023"].sum()),
             "dro_2024": float(g["dro_2024"].sum())}
    print(f"{q:9d} {len(g):5d} {r['2022']:7.2f} {r['2023']:7.2f} {r['2024']:7.2f} "
          f"{r['2025']:7.2f} {ratio:8.3f} {r['2024'] - r['2023']:10.2f}")
out["rq2_quintiles"] = qt
r51 = qt[5]["ratio_23_24"] / qt[1]["ratio_23_24"]
pp51 = qt[5]["pp_change_23_24"] - qt[1]["pp_change_23_24"]
a, b = qt[5]["dro_2024"], qt[5]["dro_2023"]
c_, e_ = qt[1]["dro_2024"], qt[1]["dro_2023"]
lse = np.sqrt(1 / a + 1 / b + 1 / c_ + 1 / e_)
z = stats.norm.ppf(0.975)
print(f"\nmost-deprived vs least-deprived quintile, 2023->2024:")
print(f"   proportional: x{qt[5]['ratio_23_24']:.3f} vs x{qt[1]['ratio_23_24']:.3f} "
      f"-> ratio of ratios x{r51:.3f} [{r51 * np.exp(-z * lse):.3f}, "
      f"{r51 * np.exp(z * lse):.3f}]")
print(f"   absolute:     {qt[5]['pp_change_23_24']:+.2f} vs "
      f"{qt[1]['pp_change_23_24']:+.2f} orders per 10,000 adults "
      f"(gap {pp51:+.2f})")
out["rq2_q5_vs_q1"] = {
    "ratio_of_ratios": float(r51),
    "ratio_of_ratios_ci95": [float(r51 * np.exp(-z * lse)), float(r51 * np.exp(z * lse))],
    "absolute_gap_per_10k": float(pp51),
    "q5_pp": qt[5]["pp_change_23_24"], "q1_pp": qt[1]["pp_change_23_24"]}


def pois_gradient(df, ycol, offcol, xcols, label):
    """Poisson model of ycol with log(offcol) offset; HC1 robust SEs."""
    X = sm.add_constant(df[xcols].to_numpy(dtype=float))
    m = sm.GLM(df[ycol].to_numpy(dtype=float), X, family=sm.families.Poisson(),
               offset=np.log(df[offcol].to_numpy(dtype=float)))
    r = m.fit(cov_type="HC1")
    res = {}
    for i, nm in enumerate(["const"] + list(xcols)):
        res[nm] = {"coef": float(r.params[i]), "se": float(r.bse[i]),
                   "pct_per_sd": float(100 * (np.exp(r.params[i]) - 1)),
                   "z": float(r.params[i] / r.bse[i])}
    print(f"   {label}: imd_z {res['imd_z']['pct_per_sd']:+.2f}% per SD of "
          f"deprivation (z = {res['imd_z']['z']:+.2f})")
    return res


print("\nPoisson growth model: DRO_t ~ offset(log DRO_(t-1)) + deprivation (per SD)")
grad = {}
grad["2023_24_reform"] = pois_gradient(d, "dro_2024", "dro_2023", ["imd_z"],
                                       "2023->2024 (reform year)")
grad["2022_23_placebo"] = pois_gradient(d[d["dro_2022"] > 0], "dro_2023", "dro_2022",
                                        ["imd_z"], "2022->2023 (placebo year)")
grad["2024_25_after"] = pois_gradient(d[d["dro_2024"] > 0], "dro_2025", "dro_2024",
                                      ["imd_z"], "2024->2025 (after)")
out["rq2_poisson_gradient"] = grad
diff = (grad["2023_24_reform"]["imd_z"]["coef"]
        - grad["2022_23_placebo"]["imd_z"]["coef"])
se_diff = np.sqrt(grad["2023_24_reform"]["imd_z"]["se"] ** 2
                  + grad["2022_23_placebo"]["imd_z"]["se"] ** 2)
print(f"   reform-year gradient minus placebo-year gradient: "
      f"{100 * (np.exp(diff) - 1):+.2f}% per SD (z = {diff / se_diff:+.2f}); "
      f"MDE(95%) {100 * (np.exp(1.96 * se_diff) - 1):.2f}% per SD")
out["rq2_gradient_diff"] = {
    "diff_pct_per_sd": float(100 * (np.exp(diff) - 1)),
    "z": float(diff / se_diff),
    "mde_pct_per_sd_95": float(100 * (np.exp(1.96 * se_diff) - 1))}

# =========================================================================
# S  cross-sectional substitution test (the margin the time series could not fix)
# =========================================================================
print("\n" + "=" * 78)
print("S: cross-sectional substitution test across 294 local authorities")
print("=" * 78)
s = d[(d["iva_2023"] > 0) & (d["bnk_2023"] > 0) & (d["dro_2023"] > 0)].copy()
s["d_dro"] = 1e4 * (s["dro_2024"] - s["dro_2023"]) / s["adult_pop"]
s["d_iva"] = 1e4 * (s["iva_2024"] - s["iva_2023"]) / s["adult_pop"]
s["d_bnk"] = 1e4 * (s["bnk_2024"] - s["bnk_2023"]) / s["adult_pop"]
s["d_dro_p"] = 1e4 * (s["dro_2023"] - s["dro_2022"]) / s["adult_pop"]
s["d_iva_p"] = 1e4 * (s["iva_2023"] - s["iva_2022"]) / s["adult_pop"]
print(f"LADs in the substitution test: {len(s)}")


def wls(y, x, w, label):
    X = sm.add_constant(x.to_numpy(dtype=float))
    r = sm.WLS(y.to_numpy(dtype=float), X, weights=w.to_numpy(dtype=float)).fit(
        cov_type="HC1")
    b, se = float(r.params[1]), float(r.bse[1])
    print(f"   {label}: slope {b:+.3f} (se {se:.3f}, z {b / se:+.2f}); "
          f"95% CI [{b - 1.96 * se:+.3f}, {b + 1.96 * se:+.3f}]; "
          f"MDE(95%) {1.96 * se:.3f}")
    return {"slope": b, "se": se, "z": b / se,
            "ci95": [b - 1.96 * se, b + 1.96 * se], "mde_95": 1.96 * se,
            "r2": float(r.rsquared), "n": int(r.nobs)}


print("population-weighted WLS of the change in one instrument on the change in "
      "DROs, per 10,000 adults:")
sub = {
    "iva_on_dro_2023_24": wls(s["d_iva"], s["d_dro"], s["adult_pop"],
                              "d(IVA) on d(DRO), 2023->2024"),
    "bnk_on_dro_2023_24": wls(s["d_bnk"], s["d_dro"], s["adult_pop"],
                              "d(bankruptcy) on d(DRO), 2023->2024"),
    "iva_on_dro_2022_23_placebo": wls(s["d_iva_p"], s["d_dro_p"], s["adult_pop"],
                                      "placebo: d(IVA) on d(DRO), 2022->2023"),
}
print("   a slope of -1 would be one-for-one substitution; 0 is none.")
out["cross_sectional_substitution"] = sub
implied = -sub["iva_on_dro_2023_24"]["slope"] - sub["bnk_on_dro_2023_24"]["slope"]
lo = -(sub["iva_on_dro_2023_24"]["ci95"][1] + sub["bnk_on_dro_2023_24"]["ci95"][1])
hi = -(sub["iva_on_dro_2023_24"]["ci95"][0] + sub["bnk_on_dro_2023_24"]["ci95"][0])
print(f"   implied substitution share of the marginal DRO: {100 * implied:.1f}% "
      f"[{100 * lo:.1f}%, {100 * hi:.1f}%]  -> net entry "
      f"{100 * (1 - implied):.1f}% [{100 * (1 - hi):.1f}%, {100 * (1 - lo):.1f}%]")
out["cross_sectional_net_entry"] = {
    "substitution_share": float(implied),
    "substitution_share_ci95": [float(lo), float(hi)],
    "net_entry_share": float(1 - implied),
    "net_entry_share_ci95": [float(1 - hi), float(1 - lo)]}

# =========================================================================
# RQ3  supply side
# =========================================================================
print("\n" + "=" * 78)
print("RQ3: the supply side, scoped to what the publications support")
print("=" * 78)
prov = pd.read_csv(PROC / "iva_firm_annual.csv")
yrs = [c for c in prov.columns if c.isdigit()]
conc = {}
for y in ["2022", "2023", "2024", "2025"]:
    v = prov[y].dropna().sort_values(ascending=False)
    tot = v.sum()
    conc[y] = {"total": float(tot),
               "n_firms_nonzero": int((v > 0).sum()),
               "top1_share": float(100 * v.iloc[0] / tot),
               "top5_share": float(100 * v.head(5).sum() / tot),
               "hhi": float(((v / tot) ** 2).sum() * 1e4)}
    print(f"   IVA registrations {y}: {tot:7,.0f} across "
          f"{conc[y]['n_firms_nonzero']:2d} active firms; top-1 "
          f"{conc[y]['top1_share']:5.1f}%, top-5 {conc[y]['top5_share']:5.1f}%, "
          f"HHI {conc[y]['hhi']:,.0f}")
out["rq3_iva_concentration"] = conc

ch = pd.read_csv(PROC / "dro_channel_monthly.csv")
ch["period_m"] = pd.PeriodIndex(ch["period_m"], freq="M")
ch = ch[ch["body"].str.strip().str.lower() != "total"]
ch["year"] = ch["period_m"].dt.year
dch = {}
for y in [2023, 2024, 2025]:
    g = ch[ch["year"] == y].groupby("body")["n"].sum()
    g = g[g > 0]
    dch[y] = {"total": float(g.sum()), "n_bodies": int(len(g)),
              "top1_share": float(100 * g.max() / g.sum()),
              "hhi": float(((g / g.sum()) ** 2).sum() * 1e4)}
    print(f"   DRO intermediary channel {y}: {g.sum():7,.0f} orders across "
          f"{len(g):2d} authorising bodies; top-1 {dch[y]['top1_share']:5.1f}%, "
          f"HHI {dch[y]['hhi']:,.0f}")
out["rq3_dro_channel"] = dch

dro_iva = {}
for lab, (a, b) in {"pre12": ("2023-04", "2024-03"),
                    "post12": ("2024-04", "2025-03"),
                    "latest12": ("2025-07", "2026-06")}.items():
    m = (ew["period_m"] >= pd.Period(a, "M")) & (ew["period_m"] <= pd.Period(b, "M"))
    dro_iva[lab] = {"DRO": float(ew.loc[m, "DRO_NSA"].sum()),
                    "IVA": float(ew.loc[m, "IVA_NSA"].sum())}
    dro_iva[lab]["dro_share_of_dro_plus_iva"] = float(
        100 * dro_iva[lab]["DRO"] / (dro_iva[lab]["DRO"] + dro_iva[lab]["IVA"]))
    print(f"   DRO share of DRO+IVA, {lab}: "
          f"{dro_iva[lab]['dro_share_of_dro_plus_iva']:.1f}%")
out["rq3_dro_iva_boundary"] = dro_iva

# =========================================================================
# RQ4  measurement validity
# =========================================================================
print("\n" + "=" * 78)
print("RQ4: measurement validity of the published insolvency series")
print("=" * 78)
with open(RESULTS / "headline.json") as fh:
    head = json.load(fh)
excess = head["headline_surviving"]["excess_orders"]
tot_post = float(ew.loc[(ew["period_m"] >= pd.Period("2024-04", "M")) &
                        (ew["period_m"] <= pd.Period("2025-03", "M")),
                        "total_individuals_NSA"].sum())
share = 100 * excess / tot_post
print(f"   published individual insolvencies, 2024-04..2025-03: {tot_post:,.0f}")
print(f"   of which attributable to the fee abolition (headline excess): "
      f"{excess:,.0f} = {share:.1f}% of the published total")
tot_pre = float(ew.loc[(ew["period_m"] >= pd.Period("2023-04", "M")) &
                       (ew["period_m"] <= pd.Period("2024-03", "M")),
                       "total_individuals_NSA"].sum())
obs_g = 100 * (tot_post / tot_pre - 1)
adj_g = 100 * ((tot_post - excess) / tot_pre - 1)
print(f"   published year-on-year change in total individual insolvencies: "
      f"{tot_pre:,.0f} -> {tot_post:,.0f} ({obs_g:+.1f}%)")
print(f"   net of the fee effect:                                        "
      f"{tot_pre:,.0f} -> {tot_post - excess:,.0f} ({adj_g:+.1f}%)")
print(f"   so the published series turns a {adj_g:+.1f}% menu-adjusted move into a "
      f"{obs_g:+.1f}% headline; the sign is {'preserved' if np.sign(obs_g) == np.sign(adj_g) else 'REVERSED'}")
out["rq4_measurement"] = {
    "published_total_post12": tot_post, "published_total_pre12": tot_pre,
    "fee_attributable_excess": excess,
    "fee_share_of_published_total_pct": float(share),
    "published_yoy_pct": float(obs_g), "menu_adjusted_yoy_pct": float(adj_g),
    "sign_reversed": bool(np.sign(obs_g) != np.sign(adj_g))}

# LA-level rank churn
r23 = (1e4 * d["dro_2023"] / d["adult_pop"]).rank(ascending=False)
r24 = (1e4 * d["dro_2024"] / d["adult_pop"]).rank(ascending=False)
rho = stats.spearmanr(r23, r24).statistic
moved = int((abs(r23 - r24) > 20).sum())
print(f"   LA ranking by DRO rate, 2023 vs 2024: Spearman rho {rho:.4f}; "
      f"{moved} of {len(d)} LADs move more than 20 places")
out["rq4_rank_churn"] = {"spearman_rho": float(rho), "lads_moving_gt20": moved,
                         "n_lads": int(len(d))}

with open(RESULTS / "supporting.json", "w") as fh:
    json.dump(out, fh, indent=2, default=float)
print(f"\nWritten: {RESULTS / 'supporting.json'}")
