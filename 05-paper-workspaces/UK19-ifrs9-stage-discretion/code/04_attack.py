"""UK-19 step 4: the G2 confound attack on the headline statistic.

The headline named in 03_headline.py is the staging-style share of variance in
the IFRS 9 stage-2 share. Before any construction defence is written it is
attacked against the two most obvious confounds in this data.

  CONFOUND 1 - PORTFOLIO. The persistent bank effect may simply be a persistent
  portfolio. Two channels are separated:
    1a mechanical denominator dilution: the stage-2 share is computed on all
       loans and advances, which include central-bank, government, interbank
       and other-financial exposures that are almost always stage 1. A bank
       whose book is 40 per cent such exposures has a mechanically lower
       stage-2 share whatever its staging policy.
    1b composition: exposure-class mix, NACE sector mix of the corporate book,
       counterparty-country mix, standardised-versus-IRB mix, and size.

  CONFOUND 2 - CREDIT QUALITY. The dispersion may be information rather than
  style: a bank with a genuinely deteriorating book should carry more stage 2.
  Controls are the objective, non-stage measures the same templates publish:
  non-performing ratio, performing but past-due 30-90 days (the IFRS 9 30-day
  rebuttable presumption, measured outside the stage classification), forborne
  share, non-performing coverage, and the stage-3 composition of the
  non-performing book.

Two further probes are run because the Stage-0 gate queued them:
  - a home-supervisor absorption test (is style really national practice?);
  - a vintage-seam test for template redefinition across exercises, which is
    the only feasible test since the six vintages tile the timeline with no
    overlapping reference date;
  - a direct TE2025 by-exposure-class replication where the true core-lending
    stage-2 share is observable without any proxying.

Deterministic. SEED=0.
"""

import json
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import EXP_LABELS, EXP_TOP, INTERIM, NACE_LABELS, RESULTS, SEED

rng = np.random.default_rng(SEED)
out = {"step": "04_attack", "seed": SEED}

p = pd.read_parquet(os.path.join(INTERIM, "panel.parquet"))
p = p[(p.s2_share >= 0) & (p.s2_share <= 1)].reset_index(drop=True)
PERIODS = sorted(p["Period"].unique())

# ------------------------------------------------------------- control sets
DILUTION = ["w_dilutive"]
EXPMIX = [f"w_{EXP_LABELS[c]}" for c in EXP_TOP if c != "401"] + \
         ["sme_of_nfc", "cre_of_nfc", "rre_of_hh", "cons_of_hh"]
NACEMIX = [f"ns_{v}" for v in NACE_LABELS.values() if v != "S_other"] + ["nace_hhi"]
CTRYMIX = [c for c in p.columns if c.startswith("cw_")] + ["ctry_hhi", "ctry_top1_share"]
STRUCT = ["irb_share", "log_assets"]
MIX = DILUTION + EXPMIX + NACEMIX + CTRYMIX + STRUCT
QUALITY = ["npl_ratio", "pd3090_share", "np_stage3_of_np", "forb_share", "np_coverage"]

print(f"panel {len(p):,} bank-quarters, {p.LEI_Code.nunique()} banks")
print(f"control counts: dilution {len(DILUTION)}, exposure mix {len(EXPMIX)}, "
      f"NACE {len(NACEMIX)}, country {len(CTRYMIX)}, structure {len(STRUCT)}, "
      f"quality {len(QUALITY)}")


# ------------------------------------------------------------------ machinery
def build_design(df, control_cols, extra_dummies=None):
    X = [np.ones((len(df), 1))]
    X.append(pd.get_dummies(df["Period"], drop_first=True).astype(float).to_numpy())
    if extra_dummies:
        for col in extra_dummies:
            X.append(pd.get_dummies(df[col], drop_first=True).astype(float).to_numpy())
    for c in control_cols:
        v = df[c].to_numpy(float)
        miss = ~np.isfinite(v)
        if miss.all():
            continue
        med = float(np.nanmedian(v[np.isfinite(v)]))
        X.append(np.where(miss, med, v)[:, None])
        if miss.any():
            X.append(miss.astype(float)[:, None])
    return np.hstack(X)


def residualise(df, ycol, control_cols, extra_dummies=None):
    y = df[ycol].to_numpy(float)
    X = build_design(df, control_cols, extra_dummies)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    rank = int(np.linalg.matrix_rank(X))
    r2 = 1.0 - float(resid @ resid) / float(((y - y.mean()) ** 2).sum())
    return resid, rank, r2


def variance_components(groups, resid, k_firststage, min_obs=4):
    d = pd.DataFrame({"g": groups, "r": resid})
    cnt = d.groupby("g")["r"].transform("size")
    d = d[cnt >= min_obs]
    n = d["g"].nunique()
    N = len(d)
    gm = d.groupby("g")["r"].mean()
    T = d.groupby("g")["r"].size()
    grand = float(d["r"].mean())
    ssw = float(((d["r"] - d["g"].map(gm)) ** 2).sum())
    ssb = float((T * (gm - grand) ** 2).sum())
    df_w = max(N - n - max(k_firststage - 1, 0), 1)
    df_b = max(n - 1, 1)
    s2e = ssw / df_w
    T0 = (N - float((T ** 2).sum()) / N) / df_b
    s2mu = max((ssb / df_b - s2e) / T0, 0.0)
    fstat = (ssb / df_b) / s2e if s2e > 0 else float("nan")
    fp = float(stats.f.sf(fstat, df_b, df_w)) if np.isfinite(fstat) else float("nan")
    return {"n_banks": int(n), "n_obs": int(N), "sigma2_mu": s2mu, "sigma2_eps": s2e,
            "sd_mu_pp": float(100 * np.sqrt(s2mu)), "sd_eps_pp": float(100 * np.sqrt(s2e)),
            "style_share": s2mu / (s2mu + s2e) if (s2mu + s2e) > 0 else float("nan"),
            "F_no_bank_effect": float(fstat), "F_p_value": fp,
            "df_between": int(df_b), "df_within": int(df_w)}


def permutation_null(df, controls, extra_dummies=None, reps=500):
    """Randomisation null for the style share: shuffle bank labels within each
    quarter, so quarter composition and the marginal distribution of residuals
    are preserved but no bank has a persistent position."""
    r, rank, _ = residualise(df, "s2_share", controls, extra_dummies)
    d = df[["LEI_Code", "Period"]].copy()
    d["r"] = r
    vals = []
    for _ in range(reps):
        perm = d.copy()
        perm["g"] = perm.groupby("Period")["LEI_Code"].transform(
            lambda s: rng.permutation(s.to_numpy()))
        vals.append(variance_components(perm["g"].to_numpy(), perm["r"].to_numpy(),
                                        rank)["style_share"])
    v = np.array([x for x in vals if np.isfinite(x)], float)
    return {"reps": int(len(v)), "null_p50": float(np.percentile(v, 50)),
            "null_p95": float(np.percentile(v, 95)), "null_max": float(v.max())}


def split_half(df, resid):
    d = df.copy()
    d["_r"] = resid
    mid = PERIODS[len(PERIODS) // 2]
    d["half"] = np.where(d["Period"] < mid, "H1", "H2")
    a = d[d.half == "H1"].groupby("LEI_Code")["_r"].agg(["mean", "size"])
    b = d[d.half == "H2"].groupby("LEI_Code")["_r"].agg(["mean", "size"])
    j = a.join(b, lsuffix="_h1", rsuffix="_h2", how="inner")
    j = j[(j["size_h1"] >= 3) & (j["size_h2"] >= 3)]
    x, y = j["mean_h1"].to_numpy(), j["mean_h2"].to_numpy()
    pe = stats.pearsonr(x, y)
    sp = stats.spearmanr(x, y)
    return {"n_banks": int(len(j)), "pearson_r": float(pe[0]), "pearson_p": float(pe[1]),
            "spearman_rho": float(sp[0]), "spearman_p": float(sp[1]),
            "oos_var_share_r2": float(pe[0] ** 2)}


def spec(df, name, controls, extra_dummies=None):
    r, rank, r2 = residualise(df, "s2_share", controls, extra_dummies)
    vc = variance_components(df["LEI_Code"].to_numpy(), r, rank)
    sh = split_half(df, r)
    rec = {"spec": name, "n_controls": len(controls), "first_stage_rank": rank,
           "first_stage_r2": r2, **vc, "split_half": sh}
    print(f"  {name:<44} R2_1st={r2:6.4f} rank={rank:3d} | sd_mu={vc['sd_mu_pp']:5.2f}pp "
          f"sd_eps={vc['sd_eps_pp']:5.2f}pp | STYLE SHARE={vc['style_share']:.4f} | "
          f"F={vc['F_no_bank_effect']:6.2f} (p={vc['F_p_value']:.2e}) | "
          f"OOS r={sh['pearson_r']:.3f} (p={sh['pearson_p']:.1e})")
    return rec


def bootstrap_style(df, controls, extra_dummies=None, reps=1000):
    banks = df["LEI_Code"].unique()
    pos = {b: np.flatnonzero((df["LEI_Code"] == b).to_numpy()) for b in banks}
    vals = []
    for _ in range(reps):
        pick = rng.choice(len(banks), size=len(banks), replace=True)
        rows, gid = [], []
        for j, bi in enumerate(pick):
            ix = pos[banks[bi]]
            rows.append(ix)
            gid.append(np.full(len(ix), j))
        sub = df.iloc[np.concatenate(rows)].reset_index(drop=True)
        r, rank, _ = residualise(sub, "s2_share", controls, extra_dummies)
        vals.append(variance_components(np.concatenate(gid), r, rank)["style_share"])
    v = np.array([x for x in vals if np.isfinite(x)], float)
    return {"reps": int(len(v)), "p2_5": float(np.percentile(v, 2.5)),
            "p50": float(np.percentile(v, 50)), "p97_5": float(np.percentile(v, 97.5))}


# ------------------------------------------------------------ the attack grid
print("\n== ATTACK: does the staging-style share survive the two confounds?")
specs = []
specs.append(spec(p, "S0 quarter effects only (baseline)", []))
specs.append(spec(p, "S1a + mechanical denominator dilution", DILUTION))
specs.append(spec(p, "S1b + full portfolio composition", MIX))
specs.append(spec(p, "S2  + observed credit quality only", QUALITY))
specs.append(spec(p, "S3  + BOTH confounds (the attack)", MIX + QUALITY))
specs.append(spec(p, "S4  + home-supervisor fixed effects", MIX + QUALITY, ["NSA"]))
out["attack_specs"] = specs

base = specs[0]
att = specs[4]
out["attack_summary"] = {
    "headline_baseline_style_share": base["style_share"],
    "headline_after_both_confounds": att["style_share"],
    "sigma_mu_pp_baseline": base["sd_mu_pp"],
    "sigma_mu_pp_after": att["sd_mu_pp"],
    "between_bank_variance_removed_by_confounds":
        1.0 - att["sigma2_mu"] / base["sigma2_mu"],
    "oos_r_baseline": base["split_half"]["pearson_r"],
    "oos_r_after": att["split_half"]["pearson_r"],
}
print(f"\n  the two confounds remove "
      f"{100*out['attack_summary']['between_bank_variance_removed_by_confounds']:.1f}% "
      f"of the persistent between-bank variance")

print("\n== inference on the attacked statistic")
bs = bootstrap_style(p, MIX + QUALITY, reps=1000)
print(f"  bank-cluster bootstrap (1000 resamples): median {bs['p50']:.4f}, "
      f"95% interval [{bs['p2_5']:.4f}, {bs['p97_5']:.4f}]")
bs["caveat"] = ("Resampling banks with replacement shrinks the number of DISTINCT "
                "portfolios, which lets the near-time-invariant portfolio controls "
                "absorb more style; the bootstrap therefore sits below the full-sample "
                "point estimate by construction and is reported as a composition "
                "sensitivity, not as an unbiased interval. The F test and the "
                "randomisation null below are the inference on the null of no "
                "persistent bank component.")
out["attack_bootstrap"] = bs

pn_base = permutation_null(p, [], reps=500)
pn_att = permutation_null(p, MIX + QUALITY, reps=500)
out["permutation_null"] = {"baseline": pn_base, "after_both_confounds": pn_att}
print(f"  randomisation null (bank labels shuffled within quarter, 500 draws):")
print(f"    baseline spec  : observed {base['style_share']:.4f} vs null median "
      f"{pn_base['null_p50']:.4f}, null p95 {pn_base['null_p95']:.4f}")
print(f"    attacked spec  : observed {att['style_share']:.4f} vs null median "
      f"{pn_att['null_p50']:.4f}, null p95 {pn_att['null_p95']:.4f}")

# ------------------------------- how separable are style and portfolio at all?
print("\n== identification diagnostic: how time-invariant are the confound controls?")
bshare = {}
for c in MIX + QUALITY:
    v = p[[c, "LEI_Code"]].dropna()
    if len(v) < 50 or v[c].var(ddof=1) == 0:
        continue
    bm = v.groupby("LEI_Code")[c].transform("mean")
    bshare[c] = float(bm.var(ddof=1) / v[c].var(ddof=1))
mixb = [bshare[c] for c in MIX if c in bshare]
qualb = [bshare[c] for c in QUALITY if c in bshare]
out["identification_diagnostic"] = {
    "mean_between_bank_variance_share_portfolio_controls": float(np.mean(mixb)),
    "median_between_bank_variance_share_portfolio_controls": float(np.median(mixb)),
    "mean_between_bank_variance_share_quality_controls": float(np.mean(qualb)),
    "between_bank_variance_share_of_s2_share": float(
        p.groupby("LEI_Code")["s2_share"].transform("mean").var(ddof=1)
        / p["s2_share"].var(ddof=1)),
    "per_control": bshare,
    "interpretation": ("The portfolio controls are close to bank-invariant, so partialling "
                       "them out removes much of what a bank fixed effect would remove even "
                       "if the causal content is staging policy. The attacked style share is "
                       "therefore a LOWER bound and the quarter-only figure an UPPER bound; "
                       "public data cannot point-identify between the two."),
}
print(f"  portfolio controls: mean between-bank variance share = {np.mean(mixb):.3f} "
      f"(median {np.median(mixb):.3f})")
print(f"  credit-quality controls: mean = {np.mean(qualb):.3f}")
print(f"  the stage-2 share itself: {out['identification_diagnostic']['between_bank_variance_share_of_s2_share']:.3f}")
print("  => the attacked statistic is a lower bound; the quarter-only figure an upper bound")

# ---------------------------------------------- sample-composition robustness
print("\n== sample-composition robustness of the attacked statistic")
rob = {}
sub = p[p.w_core >= 0.5]
rob["core_book_ge_50pc"] = spec(sub, "  banks with >=50% core lending", MIX + QUALITY)
sub2 = p[p.gca_tot >= 10000]
rob["loanbook_ge_10bn"] = spec(sub2, "  loan book >= EUR 10bn", MIX + QUALITY)
p_w = p.copy()
lo, hi = p_w.s2_share.quantile([0.01, 0.99])
p_w["s2_share"] = p_w.s2_share.clip(lo, hi)
rob["winsorised_1_99"] = spec(p_w, "  stage-2 share winsorised at 1/99", MIX + QUALITY)
sub3 = p[p.LEI_Code.map(p.groupby("LEI_Code").size()) >= 16].reset_index(drop=True)
rob["banks_ge_16q"] = spec(sub3, "  banks with >=16 quarters", MIX + QUALITY)
rob["banks_ge_16q"]["bootstrap"] = bootstrap_style(sub3, MIX + QUALITY, reps=500)
print(f"     bootstrap (500 resamples): median {rob['banks_ge_16q']['bootstrap']['p50']:.4f}, "
      f"95% interval [{rob['banks_ge_16q']['bootstrap']['p2_5']:.4f}, "
      f"{rob['banks_ge_16q']['bootstrap']['p97_5']:.4f}]")
rob["banks_ge_16q"]["sample"] = {
    "n_banks": int(sub3.LEI_Code.nunique()), "n_obs": int(len(sub3)),
    "raw_sd_s2_share": float(sub3.s2_share.std(ddof=1)),
    "raw_sd_s2_share_full_panel": float(p.s2_share.std(ddof=1)),
    "banks_dropped": int(p.LEI_Code.nunique() - sub3.LEI_Code.nunique()),
    "obs_dropped": int(len(p) - len(sub3))}
out["robustness"] = rob

# ------------------------------------------------------- vintage-seam test
print("\n== vintage-seam test (template redefinition across exercises)")
SEAMS = {"202006": "202009", "202106": "202109", "202206": "202209",
         "202306": "202309", "202406": "202409"}
p2 = p.sort_values(["LEI_Code", "Period"]).copy()
p2["prev_period"] = p2.groupby("LEI_Code")["Period"].shift(1)
p2["d_s2"] = p2.groupby("LEI_Code")["s2_share"].diff()
qi = {q: i for i, q in enumerate(PERIODS)}
p2["consecutive"] = p2.apply(
    lambda r: (isinstance(r["prev_period"], str)
               and qi.get(r["Period"], -99) - qi.get(r["prev_period"], 99) == 1), axis=1)
step = p2[p2["consecutive"] & p2["d_s2"].notna()].copy()
step["is_seam"] = step["prev_period"].map(SEAMS).eq(step["Period"])
seam = step[step.is_seam]["d_s2"].abs()
insd = step[~step.is_seam]["d_s2"].abs()
mw = stats.mannwhitneyu(seam, insd, alternative="two-sided")
out["vintage_seam_test"] = {
    "n_seam_steps": int(len(seam)), "n_within_vintage_steps": int(len(insd)),
    "median_abs_change_at_seam_pp": float(100 * seam.median()),
    "median_abs_change_within_vintage_pp": float(100 * insd.median()),
    "mean_abs_change_at_seam_pp": float(100 * seam.mean()),
    "mean_abs_change_within_vintage_pp": float(100 * insd.mean()),
    "mannwhitney_p": float(mw.pvalue),
    "interpretation": ("A template redefinition at a vintage boundary would show up "
                       "as systematically larger absolute quarter-on-quarter moves at "
                       "the five seam steps than within vintages. Observed moves at "
                       "seams are if anything SMALLER, so no redefinition break is "
                       "detected."),
    "caveat": ("Every vintage seam is the same calendar step, June to September, "
               "because each exercise ends at a June reference date and the next "
               "begins at September. The seam indicator is therefore perfectly "
               "collinear with that calendar step and the test cannot separate a "
               "redefinition break from quarter seasonality. It can only fail to "
               "find a break, which it does. The primary evidence against "
               "redefinition is the SDD concordance audit in 01_ingest.py: zero "
               "item-suffix mismatches across TR2019 to TR2025."),
}
print(f"  seam steps n={len(seam)} median |d stage-2 share| = {100*seam.median():.3f} pp; "
      f"within-vintage n={len(insd)} median = {100*insd.median():.3f} pp; "
      f"Mann-Whitney p = {mw.pvalue:.3f}")
print("  CAVEAT: all five seams are the same calendar step (June to September), so the "
      "seam indicator is collinear with quarter seasonality; the test can only fail to "
      "find a break.")

# reporting-population churn at seams versus within vintages
pop = {q: set(p.loc[p.Period == q, "LEI_Code"]) for q in PERIODS}
churn_seam, churn_within = [], []
for i in range(1, len(PERIODS)):
    a, b = PERIODS[i - 1], PERIODS[i]
    ch = len(pop[a] ^ pop[b]) / len(pop[a] | pop[b])
    (churn_seam if SEAMS.get(a) == b else churn_within).append(ch)
out["vintage_seam_test"]["reporting_population_churn"] = {
    "median_symmetric_difference_at_seam": float(np.median(churn_seam)),
    "median_symmetric_difference_within_vintage": float(np.median(churn_within)),
    "n_seam_steps": len(churn_seam), "n_within_steps": len(churn_within)}
print(f"  reporting-population churn: median {np.median(churn_seam):.3f} at seams vs "
      f"{np.median(churn_within):.3f} within vintages (bank entry and exit IS "
      f"concentrated at seams)")

# ------------------------------------ TE2025 direct by-exposure-class check
print("\n== TE2025 direct by-exposure-class replication (no proxying)")
cl = pd.read_parquet(os.path.join(INTERIM, "te2025_byclass.parquet"))
core = cl[cl.Exposure.isin(["301", "401"])].groupby(["LEI_Code", "Period"]).agg(
    gca_core=("gca", "sum"), s2_core=("stage2", "sum")).reset_index()
core["s2_share_core"] = core["s2_core"] / core["gca_core"]
allc = cl[cl.Exposure.isin(EXP_TOP)].groupby(["LEI_Code", "Period"]).agg(
    gca_all=("gca", "sum"), s2_all=("stage2", "sum")).reset_index()
allc["s2_share_all"] = allc["s2_all"] / allc["gca_all"]
m = core.merge(allc, on=["LEI_Code", "Period"]).dropna(
    subset=["s2_share_core", "s2_share_all"])
m = m[(m.s2_share_core.between(0, 1)) & (m.s2_share_all.between(0, 1))]
r_lvl = stats.pearsonr(m.s2_share_core, m.s2_share_all)
rho_lvl = stats.spearmanr(m.s2_share_core, m.s2_share_all)
mm = m.merge(p[["LEI_Code", "Period", "s2_share", "NSA"]], on=["LEI_Code", "Period"],
             how="inner")
r_oth = stats.pearsonr(mm.s2_share_core, mm.s2_share)
rho_oth = stats.spearmanr(mm.s2_share_core, mm.s2_share)
out["te2025_byclass_check"] = {
    "n_bank_quarters": int(len(m)),
    "n_banks": int(m.LEI_Code.nunique()),
    "median_s2_share_all_classes": float(m.s2_share_all.median()),
    "median_s2_share_core_nfc_households": float(m.s2_share_core.median()),
    "iqr_s2_share_all_classes": float(m.s2_share_all.quantile(.75) - m.s2_share_all.quantile(.25)),
    "iqr_s2_share_core": float(m.s2_share_core.quantile(.75) - m.s2_share_core.quantile(.25)),
    "pearson_core_vs_allclasses": float(r_lvl[0]),
    "spearman_core_vs_allclasses": float(rho_lvl[0]),
    "n_matched_to_oth_panel": int(len(mm)),
    "pearson_core_vs_panel_s2_share": float(r_oth[0]),
    "spearman_core_vs_panel_s2_share": float(rho_oth[0]),
}
print(f"  {len(m)} bank-quarters, {m.LEI_Code.nunique()} banks (TE2025 only)")
print(f"  median stage-2 share: all classes {m.s2_share_all.median():.4f} vs "
      f"core NFC+households {m.s2_share_core.median():.4f}")
print(f"  IQR: all classes {out['te2025_byclass_check']['iqr_s2_share_all_classes']:.4f} vs "
      f"core {out['te2025_byclass_check']['iqr_s2_share_core']:.4f}")
print(f"  rank correlation of the core-lending share with the whole-book share: "
      f"{rho_lvl[0]:.4f}; with the tr_oth panel measure: {rho_oth[0]:.4f}")

# style share recomputed on the true core-lending measure (TE2025 cross-section)
mm2 = mm.copy()
mm2 = mm2.rename(columns={"s2_share": "s2_share_panel", "s2_share_core": "s2_share"})
if mm2.LEI_Code.nunique() > 20:
    r, rank, r2 = residualise(mm2, "s2_share", [])
    vc = variance_components(mm2["LEI_Code"].to_numpy(), r, rank, min_obs=3)
    out["te2025_byclass_style"] = {"first_stage_r2": r2, **vc,
                                   "note": "four quarters only; min 3 quarters per bank"}
    print(f"  style share computed on the TRUE core-lending stage-2 share "
          f"(TE2025, 4 quarters): {vc['style_share']:.4f} "
          f"(sd_mu {vc['sd_mu_pp']:.2f}pp, sd_eps {vc['sd_eps_pp']:.2f}pp)")

# ------------------------------- economic magnitude of the surviving style
print("\n== economic magnitude of the style that survives the attack")
r_att, k_att, _ = residualise(p, "s2_share", MIX + QUALITY)
pp = p.copy()
pp["s2_resid"] = r_att
cnt = pp.groupby("LEI_Code")["s2_resid"].transform("size")
style = pp[cnt >= 4].groupby("LEI_Code")["s2_resid"].mean()
med_style = float(style.median())
last = pp[pp.Period == PERIODS[-1]].copy()
last = last[last.LEI_Code.isin(style.index)]
last["style"] = last.LEI_Code.map(style)
last["excess_s2_meur"] = (last["style"] - med_style) * last["gca_tot"]
pos = float(last.loc[last.excess_s2_meur > 0, "excess_s2_meur"].sum())
neg = float(last.loc[last.excess_s2_meur < 0, "excess_s2_meur"].sum())
tot_s2 = float(last["gca_s2"].sum())
tot_gca = float(last["gca_tot"].sum())
out["economic_magnitude"] = {
    "reference_date": PERIODS[-1],
    "n_banks_priced": int(len(last)),
    "style_p10_pp": float(100 * style.quantile(.10)),
    "style_p50_pp": float(100 * med_style),
    "style_p90_pp": float(100 * style.quantile(.90)),
    "style_p90_minus_p10_pp": float(100 * (style.quantile(.90) - style.quantile(.10))),
    "mean_s2_share_pp": float(100 * p.s2_share.mean()),
    "total_stage2_loans_ac_meur": tot_s2,
    "total_loans_ac_meur": tot_gca,
    "stage2_above_median_style_meur": pos,
    "stage2_below_median_style_meur": neg,
    "gross_reallocation_if_all_banks_staged_at_median_style_meur": pos - neg,
    "gross_reallocation_as_share_of_stage2": (pos - neg) / tot_s2,
}
em = out["economic_magnitude"]
print(f"  residual style across {len(style)} banks: p10 {em['style_p10_pp']:.2f} pp, "
      f"p50 {em['style_p50_pp']:.2f} pp, p90 {em['style_p90_pp']:.2f} pp "
      f"(spread {em['style_p90_minus_p10_pp']:.2f} pp on a mean stage-2 share of "
      f"{em['mean_s2_share_pp']:.2f} pp)")
print(f"  at {PERIODS[-1]}, {len(last)} banks hold EUR {tot_s2:,.0f}m of stage-2 loans "
      f"at amortised cost out of EUR {tot_gca:,.0f}m")
print(f"  if every bank staged at the median style, EUR {pos:,.0f}m would leave stage 2 "
      f"and EUR {abs(neg):,.0f}m would enter it: a gross reallocation of "
      f"EUR {pos-neg:,.0f}m, {100*em['gross_reallocation_as_share_of_stage2']:.1f}% "
      f"of the stage-2 stock")

with open(os.path.join(RESULTS, "attack.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nwrote {os.path.join(RESULTS, 'attack.json')}")
