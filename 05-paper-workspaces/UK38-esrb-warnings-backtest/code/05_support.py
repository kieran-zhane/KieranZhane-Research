"""UK-38 G2 supporting findings.

1. Conditioned MDEs: what the overturned (null) conditional contrast can
   exclude, per the informative-null discipline.
2. RQ2 indicator horse race: which conditioners carried predictive content
   for realised distress (Spearman with label-permutation p), and which
   indicators the warned set was actually selected on.
3. Rank design: warning intensity vs realised-deterioration rank.
4. RQ3 bound: post-warning borrower-based measures from the ESRB national
   macroprudential measures database; descriptive contrast among warned
   countries; stated as a bound on a self-defeating-prophecy account,
   never as an identified effect.
5. IS/LI exclusion memo echo.

SEED=0; permutation inference only stochastic element.
"""

import json
import os

import numpy as np
import openpyxl
import pandas as pd
from scipy import stats

from g2_common import SEED, wilson

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, "data", "raw")
PROC = os.path.join(BASE, "data", "processed")
RESULTS = os.path.join(BASE, "results")

panel = pd.read_csv(os.path.join(PROC, "analysis_panel.csv"), index_col=0)
attack = json.load(open(os.path.join(RESULTS, "attack.json")))
out = {"paper": "UK38", "gate": "G2-support", "seed": SEED}
rng = np.random.default_rng(SEED)

# ---------------------------------------------------------- 1. conditioned MDE
za, zb = stats.norm.ppf(0.975), stats.norm.ppf(0.8)
mde = {}
for fam, spec in (("eba", "S3_boom_plus_level"),
                  ("eba_drop_thin", "S3_boom_plus_level"),
                  ("silc", "S3_boom_plus_level")):
    se = attack[fam][spec]["se"]
    mde[fam] = {"spec": spec, "se_beta": se,
                "mde_pp": round((za + zb) * se, 3)}
sd_eba = float(panel["d_share_pp"].dropna().std(ddof=1))
print("== 1. conditioned MDEs (80 pct power, alpha 0.05 two-sided)")
for fam, m in mde.items():
    print(f"  {fam:<14} {m['spec']}: se {m['se_beta']:.3f} -> MDE "
          f"{m['mde_pp']:.2f}pp")
# WITHDRAWN. The informativeness assertion printed below is retired: it is
# an algebraic identity in the fitted standard error and cannot fail. The
# line is kept only so this script still reproduces results/support.json.
print(f"  cross-country outcome sd (EBA) {sd_eba:.2f}pp. The informativeness "
      f"assertion that stood here is withdrawn: it was an identity in the "
      f"fitted standard error and could not fail.")
mde["outcome_sd_eba_pp"] = round(sd_eba, 3)
out["conditioned_mde"] = mde


def perm_spearman(x, y, n_perm=100000):
    m = x.notna() & y.notna()
    xv, yv = x[m].to_numpy(float), y[m].to_numpy(float)
    if len(xv) < 5:
        return np.nan, np.nan, int(len(xv))
    rho = stats.spearmanr(xv, yv).statistic
    xr, yr = stats.rankdata(xv), stats.rankdata(yv)
    zx = (xr - xr.mean()) / xr.std()
    zy = (yr - yr.mean()) / yr.std()
    perm = np.argsort(rng.random((n_perm, len(yv))), axis=1)
    rhos = (zy[perm] @ zx) / len(zx)
    p = (1 + np.sum(np.abs(rhos) >= abs(rho))) / (n_perm + 1)
    return float(rho), float(p), int(len(xv))


# ------------------------------------------------------- 2. RQ2 horse race
INDICATORS = ["boom_hpi_15_21", "d_hh_debt_15_21", "hh_debt_gdp_2021",
              "eba_t0_share_pct", "d_pre_pp", "hpi_21_24", "d_policy_pp",
              "d_mir_out_2112_2312", "dsr_2021q4"]
print("\n== 2. RQ2 indicator horse race (Spearman, permutation p)")
horse = {}
for ycol, tag in (("d_share_pp", "eba"), ("d_silc_pp", "silc")):
    horse[tag] = {}
    print(f"  outcome {ycol}:")
    for ind in INDICATORS:
        rho, p, n = perm_spearman(panel[ind], panel[ycol])
        horse[tag][ind] = {"rho": (round(rho, 3) if rho == rho else None),
                           "perm_p": (round(p, 5) if p == p else None),
                           "n": n}
        if rho == rho:
            print(f"    {ind:<22} rho {rho:+.3f}  p {p:.4f}  (n {n})")
out["rq2_horse_race"] = horse

# What was the warned set actually selected on? (MWU warned vs control)
print("  selection gradient (warned vs control, MWU):")
sel = {}
for ind in INDICATORS:
    d = panel[panel[ind].notna()]
    w = d[d["warned"]][ind]
    c = d[~d["warned"]][ind]
    if len(w) >= 4 and len(c) >= 4:
        p = stats.mannwhitneyu(w, c, alternative="two-sided").pvalue
        sel[ind] = {"warned_median": round(float(w.median()), 2),
                    "control_median": round(float(c.median()), 2),
                    "mwu_p": round(float(p), 4),
                    "n": [int(len(w)), int(len(c))]}
        print(f"    {ind:<22} warned {w.median():+8.2f} vs control "
              f"{c.median():+8.2f}  p {p:.3f}")
out["rq2_selection_gradient"] = sel

# --------------------------------------------------------- 3. rank design
# WITHDRAWN design. The intensity arm below carries no claim; it is retired
# and kept only so this script still reproduces results/support.json.
print("\n== 3. retired intensity rank design, withdrawn, no claim rests here")
rank_res = {}
inten = panel["n_acts"].astype(float).copy()
for ycol, tag in (("d_share_pp", "eba"), ("d_silc_pp", "silc")):
    rho, p, n = perm_spearman(inten, panel[ycol])
    rank_res[tag] = {"rho": round(rho, 3), "perm_p": round(p, 5), "n": n}
    print(f"  n_acts vs {ycol}: rho {rho:+.3f} p {p:.4f} (n {n}); minimum "
          f"detectable rho at this n about "
          f"{(za + zb) / np.sqrt(n - 3):.2f}")
    rank_res[tag]["min_detectable_rho"] = round(
        float((za + zb) / np.sqrt(n - 3)), 3)
out["rank_design"] = rank_res

# The intensity design faces the identical confounds as the binary design:
# condition it the same way (rank scale, FL permutation), and give the
# leverage indicator its own reversion attack.
from g2_common import fl_permutation_p  # noqa: E402

cond = ["eba_t0_share_pct", "boom_hpi_15_21", "d_hh_debt_15_21"]
dd = panel[["d_share_pp", "n_acts"] + cond].dropna()
yr_ = stats.rankdata(dd["d_share_pp"])
Zr_ = np.column_stack([stats.rankdata(dd[c]) for c in cond])
_, _, _, p_int = fl_permutation_p(yr_, stats.rankdata(dd["n_acts"]), Zr_)
dd2 = panel[["d_share_pp", "d_hh_debt_15_21", "eba_t0_share_pct"]].dropna()
_, _, _, p_debt = fl_permutation_p(
    stats.rankdata(dd2["d_share_pp"]),
    stats.rankdata(dd2["d_hh_debt_15_21"]),
    stats.rankdata(dd2["eba_t0_share_pct"]).reshape(-1, 1))
print(f"  conditioned intensity design: n_acts | t0+boom+debt, rank FL "
      f"perm p {p_int:.4f} (raw p {rank_res['eba']['perm_p']:.4f})")
print(f"  leverage indicator's own attack: d_hh_debt | t0, rank FL perm "
      f"p {p_debt:.4f}")
rank_res["eba_conditioned_perm_p"] = round(p_int, 5)
out["rq2_debt_conditioned"] = {
    "d_hh_debt_given_t0_rank_perm_p": round(p_debt, 5), "n": len(dd2)}

# ------------------------------------------------------------ 4. RQ3 bound
print("\n== 4. RQ3: post-warning borrower-based measures (ESRB database)")
NAME_TO_ISO = {
    "Austria": "AT", "Belgium": "BE", "Bulgaria": "BG", "Croatia": "HR",
    "Cyprus": "CY", "Czech Republic": "CZ", "Czechia": "CZ",
    "Denmark": "DK", "Estonia": "EE", "Finland": "FI", "France": "FR",
    "Germany": "DE", "Greece": "GR", "Hungary": "HU", "Iceland": "IS",
    "Ireland": "IE", "Italy": "IT", "Latvia": "LV", "Liechtenstein": "LI",
    "Lithuania": "LT", "Luxembourg": "LU", "Malta": "MT",
    "Netherlands": "NL", "Norway": "NO", "Poland": "PL", "Portugal": "PT",
    "Romania": "RO", "Slovakia": "SK", "Slovenia": "SI", "Spain": "ES",
    "Sweden": "SE", "United Kingdom": "GB",
}
wb = openpyxl.load_workbook(
    os.path.join(RAW, "esrb",
                 "esrb.measures_overview_macroprudential_measures.xlsx"),
    read_only=True)
ws = wb["BoBM"]
rows = list(ws.iter_rows(values_only=True))
hdr_i = next(i for i, r in enumerate(rows)
             if r and r[0] == "Reference of measure")
bbm = pd.DataFrame(rows[hdr_i + 1:], columns=rows[hdr_i])
bbm = bbm[bbm["Reference of measure"].notna()]
bbm["iso"] = bbm["Country"].map(NAME_TO_ISO)
bbm["decided"] = pd.to_datetime(bbm["Decision made on"], errors="coerce")
bbm["active_on"] = pd.to_datetime(bbm["Measure becomes active on"],
                                  errors="coerce")
print(f"  BoBM sheet: {len(bbm)} measures, {bbm['iso'].nunique()} countries; "
      f"types: {sorted(bbm['Type of measure'].dropna().unique())[:6]} ...")

ADOPTED = {2016: pd.Timestamp("2016-09-22"), 2019: pd.Timestamp("2019-06-27"),
           2021: pd.Timestamp("2021-12-02")}
first_act = panel["cohort"].map(lambda y: ADOPTED.get(y, pd.NaT))

rq3 = {}
for iso in panel.index:
    g = bbm[bbm["iso"] == iso]
    fa = first_act.get(iso, pd.NaT)
    post = g[g["decided"] >= fa] if pd.notna(fa) else g.iloc[0:0]
    pre_shock = post[post["active_on"] <= "2022-12-31"]
    rq3[iso] = {
        "warned": bool(panel.loc[iso, "warned"]),
        "n_bbm_total": int(len(g)),
        "n_bbm_post_warning": int(len(post)),
        "n_bbm_post_warning_active_by_2022": int(len(pre_shock)),
        "n_bbm_active_by_2022_any": int((g["active_on"] <= "2022-12-31").sum()),
    }
rq3_df = pd.DataFrame(rq3).T
warned_df = rq3_df[rq3_df["warned"].astype(bool)]
acted = warned_df[warned_df["n_bbm_post_warning_active_by_2022"] > 0].index
not_acted = warned_df[warned_df["n_bbm_post_warning_active_by_2022"] == 0].index
k, n = len(acted), len(warned_df)
wl, wh = wilson(k, n)
print(f"  warned countries with a post-warning BBM active by end-2022: "
      f"{k}/{n} (share {k/n:.2f}, Wilson [{wl:.2f}, {wh:.2f}])")
print(f"    acted: {' '.join(sorted(acted))}")
print(f"    not:   {' '.join(sorted(not_acted))}")
med_a = panel.loc[[i for i in acted if i in panel.index], "d_share_pp"].median()
med_n = panel.loc[[i for i in not_acted if i in panel.index],
                  "d_share_pp"].median()
sa = panel.loc[[i for i in acted if i in panel.index], "d_silc_pp"].median()
sn = panel.loc[[i for i in not_acted if i in panel.index],
               "d_silc_pp"].median()
print(f"  outcome medians, warned acted vs warned not: EBA {med_a:+.3f} vs "
      f"{med_n:+.3f} pp; SILC {sa:+.2f} vs {sn:+.2f} pp (descriptive bound "
      f"only; adoption is endogenous)")
out["rq3_bound"] = {
    "per_country": {i: {k2: (v2 if not isinstance(v2, np.integer) else int(v2))
                        for k2, v2 in r.items()}
                    for i, r in rq3_df.iterrows()},
    "warned_acted_share": [int(k), int(n)],
    "warned_acted_wilson": [round(wl, 3), round(wh, 3)],
    "acted": sorted(acted), "not_acted": sorted(not_acted),
    "outcome_medians_pp": {
        "eba_acted": round(float(med_a), 3),
        "eba_not_acted": round(float(med_n), 3),
        "silc_acted": round(float(sa), 3),
        "silc_not_acted": round(float(sn), 3)},
    "coverage_note": "The ESRB database covers EEA members; GB has no "
                     "post-2016 BBM rows in scope and its 2014 FPC "
                     "affordability toolkit predates the warning; recorded, "
                     "not imputed.",
    "bound_statement": "If post-warning borrower-based measures prevented "
                       "distress, the warned-control contrast understates "
                       "the warnings' information value. The descriptive "
                       "contrast among warned countries does not support a "
                       "large such effect, but adoption is endogenous and "
                       "this is a bound, not an estimate.",
}

# ----------------------------------------------------------- 5. IS/LI memo
g1 = json.load(open(os.path.join(RESULTS, "g1_data.json")))
out["is_li_exclusion"] = g1["is_li_memo"]
print("\n== 5. IS/LI: documented exclusions (memo in results/g1_data.json)")

with open(os.path.join(RESULTS, "support.json"), "w") as f:
    json.dump(out, f, indent=2, default=str)
print("wrote results/support.json")
