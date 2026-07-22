"""UK-19 step 3: name and compute the abstract-carrying statistic.

THE HEADLINE STATISTIC (named before it is attacked, per the G2 rule):

  The staging-style share of variance: the fraction of the cross-bank variance
  in the IFRS 9 stage-2 share of loans and advances at amortised cost that is
  a persistent bank-level component, once common quarter effects are removed.

It is estimated three ways so that the number is not an artefact of one
estimator:
  M1  unbalanced one-way ANOVA variance components on quarter-residualised
      stage-2 shares (noise-corrected, so it is not inflated by fitting a
      dummy per bank);
  M2  a split-half out-of-time validation: style measured on the first eleven
      quarters, scored on the last eleven, which no in-sample overfit can
      flatter;
  M3  a bank-cluster bootstrap (SEED=0, 1000 resamples) for the interval.

Everything downstream in 04_attack.py re-runs M1 and M2 with confound controls
in the first stage.

Deterministic. SEED=0.
"""

import json
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import INTERIM, RESULTS, SEED

rng = np.random.default_rng(SEED)
out = {"step": "03_headline", "seed": SEED}

p = pd.read_parquet(os.path.join(INTERIM, "panel.parquet"))
p = p[(p.s2_share >= 0) & (p.s2_share <= 1)].copy()
PERIODS = sorted(p["Period"].unique())
print(f"panel: {len(p):,} bank-quarters, {p.LEI_Code.nunique()} banks, "
      f"{len(PERIODS)} quarters {PERIODS[0]}..{PERIODS[-1]}")


# ------------------------------------------------------------------ helpers
def residualise(df, ycol, control_cols):
    """Residualise y on quarter dummies plus the named controls (pooled OLS).

    Missing controls are median-imputed with an explicit missing indicator so
    that no bank is silently dropped. Returns residuals and the design rank.
    """
    y = df[ycol].to_numpy(float)
    X = [np.ones((len(df), 1))]
    qd = pd.get_dummies(df["Period"], drop_first=True).astype(float).to_numpy()
    X.append(qd)
    for c in control_cols:
        v = df[c].to_numpy(float)
        miss = ~np.isfinite(v)
        if miss.all():
            continue
        med = float(np.nanmedian(v[np.isfinite(v)]))
        v = np.where(miss, med, v)
        X.append(v[:, None])
        if miss.any():
            X.append(miss.astype(float)[:, None])
    X = np.hstack(X)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    rank = int(np.linalg.matrix_rank(X))
    r2 = 1.0 - float(resid @ resid) / float(((y - y.mean()) ** 2).sum())
    return resid, rank, r2


def variance_components(groups, resid, k_firststage, min_obs=4):
    """Unbalanced one-way ANOVA variance components (Searle), noise-corrected.

    groups: bank id array; resid: first-stage residuals; k_firststage: rank of
    the first-stage design, charged against the within degrees of freedom so
    the estimator errs towards a SMALLER persistent component.
    """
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
    return {"n_banks": int(n), "n_obs": int(N), "sigma2_mu": s2mu, "sigma2_eps": s2e,
            "sd_mu": float(np.sqrt(s2mu)), "sd_eps": float(np.sqrt(s2e)),
            "style_share": s2mu / (s2mu + s2e) if (s2mu + s2e) > 0 else np.nan,
            "T0": float(T0), "df_within": int(df_w)}


def split_half(df, resid, ycol_name):
    """Out-of-time style validation: first eleven quarters vs last eleven."""
    d = df.copy()
    d["_r"] = resid
    mid = PERIODS[len(PERIODS) // 2]
    d["half"] = np.where(d["Period"] < mid, "H1", "H2")
    a = d[d.half == "H1"].groupby("LEI_Code")["_r"].agg(["mean", "size"])
    b = d[d.half == "H2"].groupby("LEI_Code")["_r"].agg(["mean", "size"])
    j = a.join(b, lsuffix="_h1", rsuffix="_h2", how="inner")
    j = j[(j["size_h1"] >= 3) & (j["size_h2"] >= 3)]
    x, y = j["mean_h1"].to_numpy(), j["mean_h2"].to_numpy()
    pear = stats.pearsonr(x, y)
    spear = stats.spearmanr(x, y)
    # out-of-sample variance share: R^2 of predicting H2 bank means with H1 means
    sse = float(((y - x) ** 2).sum())
    sst = float(((y - y.mean()) ** 2).sum())
    return {"metric": ycol_name, "split_at": mid, "n_banks": int(len(j)),
            "pearson_r": float(pear[0]), "pearson_p": float(pear[1]),
            "spearman_rho": float(spear[0]), "spearman_p": float(spear[1]),
            "oos_r2_identity_map": 1.0 - sse / sst,
            "oos_var_share_r2": float(pear[0] ** 2)}


def cluster_bootstrap_style(df, control_cols, reps=1000):
    banks = df["LEI_Code"].unique()
    idx_by_bank = {b: np.flatnonzero((df["LEI_Code"] == b).to_numpy()) for b in banks}
    vals = []
    for _ in range(reps):
        pick = rng.choice(len(banks), size=len(banks), replace=True)
        rows, gid = [], []
        for j, bi in enumerate(pick):
            ix = idx_by_bank[banks[bi]]
            rows.append(ix)
            gid.append(np.full(len(ix), j))
        rows = np.concatenate(rows)
        gid = np.concatenate(gid)
        sub = df.iloc[rows].reset_index(drop=True)
        r, rank, _ = residualise(sub, "s2_share", control_cols)
        vc = variance_components(gid, r, rank)
        vals.append(vc["style_share"])
    v = np.array(vals, float)
    v = v[np.isfinite(v)]
    return {"reps": int(len(v)), "p2_5": float(np.percentile(v, 2.5)),
            "p50": float(np.percentile(v, 50)), "p97_5": float(np.percentile(v, 97.5))}


# ---------------------------------------------------------- D: dispersion
print("\n== dispersion of the stage-2 share, by quarter")
disp = {}
for q in PERIODS:
    s = p.loc[p.Period == q, "s2_share"]
    disp[q] = {"n": int(len(s)), "p10": float(s.quantile(.10)), "p50": float(s.quantile(.50)),
               "p90": float(s.quantile(.90)), "iqr": float(s.quantile(.75) - s.quantile(.25)),
               "sd": float(s.std(ddof=1)), "p90_over_p10": float(s.quantile(.90) / s.quantile(.10))}
for q in [PERIODS[0], "202012", "202206", "202306", PERIODS[-1]]:
    d = disp[q]
    print(f"  {q}: n={d['n']:3d} p10={d['p10']:.4f} p50={d['p50']:.4f} p90={d['p90']:.4f} "
          f"IQR={d['iqr']:.4f} p90/p10={d['p90_over_p10']:.2f}")
out["dispersion_by_quarter"] = disp
out["dispersion_pooled"] = {
    "n": int(len(p)), "mean": float(p.s2_share.mean()), "sd": float(p.s2_share.std(ddof=1)),
    "median_p90_over_p10": float(np.median([d["p90_over_p10"] for d in disp.values()])),
}
print(f"  median across quarters of the p90/p10 ratio: "
      f"{out['dispersion_pooled']['median_p90_over_p10']:.2f}")

# ---------------------------------------------- HEADLINE M1: variance components
print("\n== HEADLINE M1: staging-style share of variance (quarter effects only)")
resid, rank, r2q = residualise(p, "s2_share", [])
vc = variance_components(p["LEI_Code"].to_numpy(), resid, rank)
print(f"  quarter dummies explain R2={r2q:.4f} of the raw stage-2 share variance")
print(f"  banks used={vc['n_banks']} obs={vc['n_obs']} (banks with >=4 quarters)")
print(f"  sigma_mu (persistent bank component) = {vc['sd_mu']:.5f} "
      f"= {100*vc['sd_mu']:.2f} pp of stage-2 share")
print(f"  sigma_eps (within-bank transitory)   = {vc['sd_eps']:.5f} "
      f"= {100*vc['sd_eps']:.2f} pp")
print(f"  STYLE SHARE OF VARIANCE = {vc['style_share']:.4f}")
out["headline_M1_variance_components"] = {**vc, "quarter_r2": r2q, "first_stage_rank": rank}

# ------------------------------------------------ HEADLINE M2: split-half OOS
print("\n== HEADLINE M2: out-of-time split-half validation of style")
sh = split_half(p, resid, "s2_share_resid_quarter")
print(f"  split at {sh['split_at']}: {sh['n_banks']} banks with >=3 quarters in both halves")
print(f"  Pearson r(H1 style, H2 style) = {sh['pearson_r']:.4f} (p={sh['pearson_p']:.2e}); "
      f"Spearman rho = {sh['spearman_rho']:.4f}")
print(f"  out-of-sample variance share (r^2) = {sh['oos_var_share_r2']:.4f}; "
      f"identity-map R2 = {sh['oos_r2_identity_map']:.4f}")
out["headline_M2_split_half"] = sh

# ------------------------------------------------------ HEADLINE M3: bootstrap
print("\n== HEADLINE M3: bank-cluster bootstrap of the style share (SEED=0)")
bs = cluster_bootstrap_style(p.reset_index(drop=True), [], reps=1000)
print(f"  {bs['reps']} resamples: median {bs['p50']:.4f}, "
      f"95% interval [{bs['p2_5']:.4f}, {bs['p97_5']:.4f}]")
out["headline_M3_bootstrap"] = bs

# ------------------------------------------------- economic size of the style
gm = pd.DataFrame({"g": p["LEI_Code"].to_numpy(), "r": resid})
cnt = gm.groupby("g")["r"].transform("size")
style = gm[cnt >= 4].groupby("g")["r"].mean()
out["style_effect_distribution_pp"] = {
    "n_banks": int(len(style)),
    "p10": float(100 * style.quantile(.10)), "p50": float(100 * style.quantile(.50)),
    "p90": float(100 * style.quantile(.90)),
    "p90_minus_p10_pp": float(100 * (style.quantile(.90) - style.quantile(.10))),
    "sd_pp": float(100 * style.std(ddof=1)),
}
print(f"\n  estimated style effect across banks: p10 {out['style_effect_distribution_pp']['p10']:.2f} pp, "
      f"p50 {out['style_effect_distribution_pp']['p50']:.2f} pp, "
      f"p90 {out['style_effect_distribution_pp']['p90']:.2f} pp "
      f"(spread {out['style_effect_distribution_pp']['p90_minus_p10_pp']:.2f} pp)")
print(f"  for context the pooled mean stage-2 share is "
      f"{100*out['dispersion_pooled']['mean']:.2f} pp")

with open(os.path.join(RESULTS, "headline.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nwrote {os.path.join(RESULTS, 'headline.json')}")
