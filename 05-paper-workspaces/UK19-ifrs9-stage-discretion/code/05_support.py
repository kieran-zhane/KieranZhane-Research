"""UK-19 step 5: supporting findings around the attacked headline.

A  Falsification. Run the identical decomposition on measures of the same loan
   books that carry no classification discretion (performing but past due
   30-90 days, non-performing ratio, stage 3) and on the provisioning
   intensity (coverage ratios). If the stage-2 share is a bank trait to a
   degree the objective measures are not, the surviving persistence is hard to
   read as portfolio or as credit quality.

B  RQ2 predictive content. Split the stage-2 share into the bank's own
   persistent level (estimated on the first half of the panel only, so nothing
   looks ahead) and its within-bank deviation, and ask which of the two
   predicts the bank's own stage-3 formation over the following four quarters.

C  Class-conditional evaluation on the minority outcome (a material rise in
   the stage-3 share), as the programme's rare-event rule requires.

D  Capital headroom interaction (the public-data discretion test).

E  RQ4 coverage-ratio decomposition: portfolio versus style.

F  RQ3 regime split.

Nulls are reported with a minimum detectable effect. Deterministic, SEED=0.
"""

import json
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (EXP_LABELS, EXP_TOP, INTERIM, NACE_LABELS, RESULTS, SEED,
                    qshift, regime_of)

rng = np.random.default_rng(SEED)
out = {"step": "05_support", "seed": SEED}

p = pd.read_parquet(os.path.join(INTERIM, "panel.parquet"))
p = p[(p.s2_share >= 0) & (p.s2_share <= 1)].reset_index(drop=True)
PERIODS = sorted(p["Period"].unique())
MID = PERIODS[len(PERIODS) // 2]

DILUTION = ["w_dilutive"]
EXPMIX = [f"w_{EXP_LABELS[c]}" for c in EXP_TOP if c != "401"] + \
         ["sme_of_nfc", "cre_of_nfc", "rre_of_hh", "cons_of_hh"]
NACEMIX = [f"ns_{v}" for v in NACE_LABELS.values() if v != "S_other"] + ["nace_hhi"]
CTRYMIX = [c for c in p.columns if c.startswith("cw_")] + ["ctry_hhi", "ctry_top1_share"]
STRUCT = ["irb_share", "log_assets"]
MIX = DILUTION + EXPMIX + NACEMIX + CTRYMIX + STRUCT
QUALITY = ["npl_ratio", "pd3090_share", "np_stage3_of_np", "forb_share", "np_coverage"]


def build_design(df, control_cols, extra_dummies=None, with_quarter=True):
    X = [np.ones((len(df), 1))]
    names = ["const"]
    if with_quarter:
        qd = pd.get_dummies(df["Period"], drop_first=True).astype(float)
        X.append(qd.to_numpy())
        names += [f"Q_{c}" for c in qd.columns]
    if extra_dummies:
        for col in extra_dummies:
            dd = pd.get_dummies(df[col], drop_first=True).astype(float)
            X.append(dd.to_numpy())
            names += [f"{col}_{c}" for c in dd.columns]
    for c in control_cols:
        v = df[c].to_numpy(float)
        miss = ~np.isfinite(v)
        if miss.all():
            continue
        med = float(np.nanmedian(v[np.isfinite(v)]))
        X.append(np.where(miss, med, v)[:, None])
        names.append(c)
        if miss.any():
            X.append(miss.astype(float)[:, None])
            names.append(c + "_missing")
    return np.hstack(X), names


def residualise(df, ycol, control_cols, extra_dummies=None):
    y = df[ycol].to_numpy(float)
    X, _ = build_design(df, control_cols, extra_dummies)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ beta
    return r, int(np.linalg.matrix_rank(X)), 1.0 - float(r @ r) / float(((y - y.mean()) ** 2).sum())


def variance_components(groups, resid, k_firststage, min_obs=4):
    d = pd.DataFrame({"g": groups, "r": resid})
    cnt = d.groupby("g")["r"].transform("size")
    d = d[cnt >= min_obs]
    n, N = d["g"].nunique(), len(d)
    gm = d.groupby("g")["r"].mean()
    T = d.groupby("g")["r"].size()
    ssw = float(((d["r"] - d["g"].map(gm)) ** 2).sum())
    ssb = float((T * (gm - float(d["r"].mean())) ** 2).sum())
    df_w = max(N - n - max(k_firststage - 1, 0), 1)
    df_b = max(n - 1, 1)
    s2e = ssw / df_w
    T0 = (N - float((T ** 2).sum()) / N) / df_b
    s2mu = max((ssb / df_b - s2e) / T0, 0.0)
    return {"n_banks": int(n), "n_obs": int(N), "sigma2_mu": s2mu, "sigma2_eps": s2e,
            "sd_mu": float(np.sqrt(s2mu)), "sd_eps": float(np.sqrt(s2e)),
            "style_share": s2mu / (s2mu + s2e) if (s2mu + s2e) > 0 else float("nan")}


def ols_cluster(y, X, names, clusters):
    """OLS with cluster-robust (CR1) standard errors."""
    y = np.asarray(y, float)
    XtX = X.T @ X
    XtXi = np.linalg.pinv(XtX)
    beta = XtXi @ (X.T @ y)
    u = y - X @ beta
    meat = np.zeros_like(XtX)
    cl = pd.Series(clusters)
    for _, ix in cl.groupby(cl).indices.items():
        Xg, ug = X[ix], u[ix]
        s = Xg.T @ ug
        meat += np.outer(s, s)
    G = cl.nunique()
    n, k = X.shape
    scale = (G / max(G - 1, 1)) * ((n - 1) / max(n - k, 1))
    V = XtXi @ (scale * meat) @ XtXi
    se = np.sqrt(np.clip(np.diag(V), 0, None))
    t = np.divide(beta, se, out=np.zeros_like(beta), where=se > 0)
    pv = 2 * (1 - stats.t.cdf(np.abs(t), df=max(G - 1, 1)))
    r2 = 1.0 - float(u @ u) / float(((y - y.mean()) ** 2).sum())
    return pd.DataFrame({"term": names, "coef": beta, "se": se, "t": t, "p": pv}), r2, G, n


# ======================================================= A: falsification
print("== A: falsification, same decomposition on non-discretionary measures")
MEASURES = {
    "s2_share": "IFRS 9 stage-2 share (the classification under study)",
    "pd3090_share": "performing but past due 30-90 days (objective day count)",
    "npl_ratio": "non-performing ratio (regulatory NPE definition)",
    "s3_share": "stage-3 share (credit-impaired)",
    "cov_tot": "total coverage ratio of loans at amortised cost",
    "cov_s2": "stage-2 coverage ratio (provisioning intensity given stage 2)",
    "cov_s1": "stage-1 coverage ratio",
}
fals = {}
for m, lab in MEASURES.items():
    d = p[np.isfinite(p[m])].copy()
    d = d[d[m].between(d[m].quantile(0.001), d[m].quantile(0.999))]
    r0, k0, _ = residualise(d, m, [])
    v0 = variance_components(d["LEI_Code"].to_numpy(), r0, k0)
    r1, k1, r2_1 = residualise(d, m, MIX)
    v1 = variance_components(d["LEI_Code"].to_numpy(), r1, k1)
    mean = float(d[m].mean())
    fals[m] = {"label": lab, "n_obs": int(len(d)), "mean": mean,
               "style_share_quarter_only": v0["style_share"],
               "style_share_after_portfolio": v1["style_share"],
               "sd_mu_after_portfolio": v1["sd_mu"],
               "sd_mu_over_mean_after_portfolio": v1["sd_mu"] / mean if mean else np.nan,
               "portfolio_r2": r2_1}
    print(f"  {m:<14} mean={mean:.4f} | style share: quarter-only {v0['style_share']:.3f} "
          f"-> after portfolio {v1['style_share']:.3f} | sd_mu/mean = "
          f"{fals[m]['sd_mu_over_mean_after_portfolio']:.3f}")
out["A_falsification"] = fals

# ============================================== B: predictive content (RQ2)
print("\n== B: RQ2, does staging predict the bank's own stage-3 formation?")
# WITHDRAWN claim quoted as the claim under test; refuted here, not asserted. See attacks/WITHDRAWN.txt.
# style estimated on the FIRST half only, so nothing looks ahead
r_all, k_all, _ = residualise(p, "s2_share", MIX + QUALITY)
p = p.copy()
p["s2_resid"] = r_all
h1 = p[p.Period < MID]
style_h1 = h1.groupby("LEI_Code")["s2_resid"].agg(["mean", "size"])
style_h1 = style_h1[style_h1["size"] >= 3]["mean"].rename("style_h1")
p = p.merge(style_h1, on="LEI_Code", how="left")
p["s2_dev"] = p["s2_resid"] - p["style_h1"]

# four-quarter-ahead change in the stage-3 share
idx = p.set_index(["LEI_Code", "Period"])
fut = {}
for lei, per in idx.index:
    tgt = qshift(per, 4)
    if (lei, tgt) in idx.index:
        fut[(lei, per)] = float(idx.loc[(lei, tgt), "s3_share"]) - float(idx.loc[(lei, per), "s3_share"])
p["d_s3_4q"] = [fut.get((l, q), np.nan) for l, q in zip(p.LEI_Code, p.Period)]

ev = p[p.Period >= MID].dropna(subset=["d_s3_4q", "style_h1", "s2_dev"]).copy()
print(f"  evaluation sample: second half only, {len(ev)} bank-quarters, "
      f"{ev.LEI_Code.nunique()} banks, targets {ev.Period.min()}..{ev.Period.max()}")
Xc = ["style_h1", "s2_dev"] + QUALITY + ["w_dilutive", "log_assets"]
X, names = build_design(ev, Xc)
res, r2, G, n = ols_cluster(ev["d_s3_4q"].to_numpy(), X, names, ev["LEI_Code"])
key = res[res.term.isin(["style_h1", "s2_dev"])].copy()
print(res[res.term.isin(["style_h1", "s2_dev", "npl_ratio", "pd3090_share",
                         "forb_share"])].round(5).to_string(index=False))
print(f"  R2={r2:.4f}, clusters={G}, n={n}")
mde = {}
for _, row in key.iterrows():
    mde[row.term] = {"coef": float(row.coef), "se": float(row.se), "t": float(row.t),
                     "p": float(row.p),
                     "mde_80pct_power_5pct": float(2.802 * row.se),
                     "sd_regressor": float(ev[row.term].std(ddof=1)),
                     "effect_per_sd_pp": float(100 * row.coef * ev[row.term].std(ddof=1)),
                     "mde_per_sd_pp": float(100 * 2.802 * row.se * ev[row.term].std(ddof=1))}
out["B_predictive"] = {"n_obs": int(n), "n_banks": int(G), "r2": r2,
                       "coefficients": mde,
                       "outcome": "change in the stage-3 share over the following four quarters",
                       "note": ("style_h1 is the bank's persistent staging component estimated "
                                "on the first eleven quarters only; s2_dev is the within-bank "
                                "deviation from it. The evaluation sample is the second half.")}
for t, v in mde.items():
    print(f"  {t}: coef={v['coef']:.5f} (se {v['se']:.5f}, p={v['p']:.4f}); "
          f"one SD of the regressor moves the four-quarter stage-3 change by "
          f"{v['effect_per_sd_pp']:.4f} pp; MDE per SD = {v['mde_per_sd_pp']:.4f} pp")

# ================================== C: class-conditional minority-event test
print("\n== C: class-conditional evaluation on the minority outcome")
ev["event"] = (ev["d_s3_4q"] > 0.005).astype(int)  # a rise of more than 0.5 pp
base_rate = float(ev["event"].mean())


def auc(score, label):
    r = stats.rankdata(score)
    n1 = float(label.sum())
    n0 = float(len(label) - n1)
    if n1 == 0 or n0 == 0:
        return np.nan
    return float((r[label == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


scores = {"style_h1": ev["style_h1"].to_numpy(), "s2_dev": ev["s2_dev"].to_numpy(),
          "s2_share_raw": ev["s2_share"].to_numpy(),
          "npl_ratio": ev["npl_ratio"].to_numpy(),
          "pd3090_share": ev["pd3090_share"].to_numpy()}
aucs = {k: auc(v, ev["event"].to_numpy()) for k, v in scores.items()}
print(f"  events {int(ev['event'].sum())}/{len(ev)} (base rate {base_rate:.3f})")
for k, v in aucs.items():
    print(f"    AUC({k}) = {v:.4f}")

# incremental test: does staging add discrimination on top of portfolio and quality?
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import StandardScaler


def cv_auc(cols, ycol="event"):
    """Mean per-fold AUC under 5-fold grouping by bank. Per-fold rather than
    pooled out-of-fold scores, because probabilities from separately fitted
    folds are not on a common scale and pooling them corrupts the ranking."""
    d = ev.copy()
    X = np.column_stack([np.nan_to_num(d[c].to_numpy(float),
                                       nan=float(np.nanmedian(d[c].to_numpy(float))))
                         for c in cols])
    y = d[ycol].to_numpy()
    g = d["LEI_Code"].to_numpy()
    fold_aucs = []
    for tr, te in GroupKFold(n_splits=5).split(X, y, groups=g):
        if y[te].sum() < 3 or y[te].sum() == len(te):
            continue
        sc = StandardScaler().fit(X[tr])
        m = LogisticRegression(max_iter=2000, C=1.0, random_state=SEED)
        m.fit(sc.transform(X[tr]), y[tr])
        s = m.predict_proba(sc.transform(X[te]))[:, 1]
        fold_aucs.append(auc(s, y[te]))
    return float(np.mean(fold_aucs)), [round(float(a), 4) for a in fold_aucs]


BASE_COLS = QUALITY + ["w_dilutive", "w_nfc", "w_households", "log_assets", "irb_share"]
a_base, f_base = cv_auc(BASE_COLS)
a_plus_style, f_style = cv_auc(BASE_COLS + ["style_h1", "s2_dev"])
a_plus_raw, f_raw = cv_auc(BASE_COLS + ["s2_share"])
a_raw_only, f_only = cv_auc(["s2_share"])
print("  grouped 5-fold cross-validated AUC, mean of per-fold AUCs (SEED=0):")
print(f"    portfolio + quality only           : {a_base:.4f}  folds {f_base}")
print(f"    + staging style and deviation      : {a_plus_style:.4f} "
      f"(delta {a_plus_style - a_base:+.4f})")
print(f"    + raw stage-2 share                : {a_plus_raw:.4f} "
      f"(delta {a_plus_raw - a_base:+.4f})")
print(f"    raw stage-2 share alone            : {a_raw_only:.4f}")

# robustness of the event threshold
alt = {}
for thr, name in [(0.0, "any_rise"), (0.0025, "rise_gt_0.25pp"), (0.01, "rise_gt_1pp")]:
    ev["event_alt"] = (ev["d_s3_4q"] > thr).astype(int)
    if ev["event_alt"].sum() < 20:
        continue
    ab, _ = cv_auc(BASE_COLS, "event_alt")
    ast, _ = cv_auc(BASE_COLS + ["style_h1", "s2_dev"], "event_alt")
    alt[name] = {"threshold": thr, "n_events": int(ev["event_alt"].sum()),
                 "base_rate": float(ev["event_alt"].mean()),
                 "auc_portfolio_quality": ab, "auc_plus_staging": ast,
                 "delta": ast - ab}
    print(f"    threshold {name:<16} events={int(ev['event_alt'].sum()):3d} "
          f"AUC {ab:.4f} -> {ast:.4f} (delta {ast - ab:+.4f})")

out["C_class_conditional"] = {
    "event_definition": "stage-3 share rises by more than 0.5 pp over four quarters",
    "n": int(len(ev)), "n_events": int(ev["event"].sum()), "base_rate": base_rate,
    "auc_by_single_signal": aucs,
    "cv_auc_grouped_by_bank": {
        "portfolio_plus_quality": a_base, "folds_portfolio_plus_quality": f_base,
        "plus_style_and_deviation": a_plus_style,
        "plus_raw_s2_share": a_plus_raw,
        "raw_s2_share_alone": a_raw_only,
        "delta_from_style": a_plus_style - a_base,
        "delta_from_raw_s2": a_plus_raw - a_base},
    "event_threshold_robustness": alt}

# ============================================ D: capital-headroom interaction
print("\n== D: capital headroom interaction (the public-data discretion test)")
ev2 = ev[np.isfinite(ev["cet1_ratio_trans"])].copy()
ev2 = ev2[ev2["cet1_ratio_trans"].between(0.05, 0.60)]
ev2["cet1_c"] = ev2["cet1_ratio_trans"] - ev2["cet1_ratio_trans"].mean()
ev2["dev_x_cet1"] = ev2["s2_dev"] * ev2["cet1_c"]
ev2["style_x_cet1"] = ev2["style_h1"] * ev2["cet1_c"]
Xc2 = ["style_h1", "s2_dev", "cet1_c", "dev_x_cet1", "style_x_cet1"] + QUALITY + \
      ["w_dilutive", "log_assets"]
X2, names2 = build_design(ev2, Xc2)
res2, r2b, G2, n2 = ols_cluster(ev2["d_s3_4q"].to_numpy(), X2, names2, ev2["LEI_Code"])
sel = res2[res2.term.isin(["style_h1", "s2_dev", "cet1_c", "dev_x_cet1", "style_x_cet1"])]
print(sel.round(5).to_string(index=False))
print(f"  R2={r2b:.4f}, clusters={G2}, n={n2}; CET1 range kept 0.05-0.60 "
      f"(mean {ev2['cet1_ratio_trans'].mean():.4f})")
out["D_capital_interaction"] = {
    "n_obs": int(n2), "n_banks": int(G2), "r2": r2b,
    "terms": {r.term: {"coef": float(r.coef), "se": float(r.se), "p": float(r.p),
                       "mde_80pct_power_5pct": float(2.802 * r.se)}
              for _, r in sel.iterrows()}}

# also: is the LEVEL of staging style related to capital headroom cross-sectionally?
bank = p.groupby("LEI_Code").agg(style=("s2_resid", "mean"), n=("s2_resid", "size"),
                                 cet1=("cet1_ratio_trans", "median"),
                                 s2=("s2_share", "mean")).dropna()
bank = bank[(bank.n >= 8) & bank.cet1.between(0.05, 0.60)]
sp = stats.spearmanr(bank.style, bank.cet1)
out["D_capital_interaction"]["style_vs_cet1_cross_section"] = {
    "n_banks": int(len(bank)), "spearman_rho": float(sp[0]), "p": float(sp[1])}
print(f"  cross-section of {len(bank)} banks: Spearman(style, median CET1 ratio) = "
      f"{sp[0]:.4f} (p={sp[1]:.4f})")

# an interpretable version of the interaction: split by CET1 tercile
print("  interpretable split: predictive regression re-run within CET1 terciles")
q1, q2 = ev2["cet1_ratio_trans"].quantile([1 / 3, 2 / 3])
ev2["cet1_tercile"] = np.where(ev2.cet1_ratio_trans <= q1, "low",
                               np.where(ev2.cet1_ratio_trans <= q2, "mid", "high"))
terc = {}
for t in ["low", "mid", "high"]:
    g = ev2[ev2.cet1_tercile == t]
    if g.LEI_Code.nunique() < 15:
        continue
    Xg, ng = build_design(g, ["style_h1", "s2_dev"] + QUALITY + ["w_dilutive", "log_assets"])
    rg, r2g, Gg, nnn = ols_cluster(g["d_s3_4q"].to_numpy(), Xg, ng, g["LEI_Code"])
    sub = rg[rg.term.isin(["style_h1", "s2_dev"])]
    terc[t] = {"n_obs": int(nnn), "n_banks": int(Gg), "r2": r2g,
               "cet1_range": [float(g.cet1_ratio_trans.min()), float(g.cet1_ratio_trans.max())],
               "terms": {r.term: {"coef": float(r.coef), "se": float(r.se), "p": float(r.p),
                                  "mde_80pct_power_5pct": float(2.802 * r.se)}
                         for _, r in sub.iterrows()}}
    print(f"    CET1 {t:<4} (n={nnn}, banks={Gg}): "
          + ", ".join(f"{k} {v['coef']:+.4f} (p={v['p']:.3f})"
                      for k, v in terc[t]["terms"].items()))
out["D_capital_interaction"]["cet1_terciles"] = terc

# ================================================ E: coverage decomposition
print("\n== E: RQ4, coverage-ratio decomposition (portfolio versus style)")
covd = {}
for m in ["cov_tot", "cov_s2", "cov_s3"]:
    d = p[np.isfinite(p[m])].copy()
    d = d[d[m].between(d[m].quantile(0.001), d[m].quantile(0.999))]
    _, k0, _ = residualise(d, m, [])
    r0, _, _ = residualise(d, m, [])
    v0 = variance_components(d["LEI_Code"].to_numpy(), r0, k0)
    r1, k1, r2m = residualise(d, m, MIX)
    v1 = variance_components(d["LEI_Code"].to_numpy(), r1, k1)
    r2_, k2, r2q = residualise(d, m, MIX + QUALITY)
    v2 = variance_components(d["LEI_Code"].to_numpy(), r2_, k2)
    covd[m] = {"n": int(len(d)), "mean": float(d[m].mean()),
               "style_share_quarter_only": v0["style_share"],
               "portfolio_r2": r2m, "style_share_after_portfolio": v1["style_share"],
               "portfolio_plus_quality_r2": r2q,
               "style_share_after_both": v2["style_share"],
               "sd_mu_after_both": v2["sd_mu"]}
    print(f"  {m}: mean={d[m].mean():.4f} | style share {v0['style_share']:.3f} -> "
          f"{v1['style_share']:.3f} (portfolio) -> {v2['style_share']:.3f} (both); "
          f"residual sd_mu = {100*v2['sd_mu']:.2f} pp")
out["E_coverage_decomposition"] = covd

# ================================================================ F: regimes
print("\n== F: RQ3, regime split")
reg = {}
for r_, grp in p.groupby("regime"):
    if grp["LEI_Code"].nunique() < 30 or grp["Period"].nunique() < 3:
        continue
    r0, k0, _ = residualise(grp, "s2_share", [])
    v0 = variance_components(grp["LEI_Code"].to_numpy(), r0, k0, min_obs=3)
    r1, k1, r2m = residualise(grp, "s2_share", MIX + QUALITY)
    v1 = variance_components(grp["LEI_Code"].to_numpy(), r1, k1, min_obs=3)
    reg[r_] = {"n_obs": int(len(grp)), "n_banks": int(grp.LEI_Code.nunique()),
               "quarters": sorted(grp.Period.unique().tolist()),
               "median_s2_share": float(grp.s2_share.median()),
               "iqr_s2_share": float(grp.s2_share.quantile(.75) - grp.s2_share.quantile(.25)),
               "style_share_quarter_only": v0["style_share"],
               "style_share_after_both": v1["style_share"],
               "sd_mu_after_both_pp": float(100 * v1["sd_mu"])}
    print(f"  {r_:<18} n={len(grp):4d} banks={grp.LEI_Code.nunique():3d} "
          f"median s2={grp.s2_share.median():.4f} IQR={reg[r_]['iqr_s2_share']:.4f} | "
          f"style {v0['style_share']:.3f} -> {v1['style_share']:.3f} "
          f"(sd_mu {reg[r_]['sd_mu_after_both_pp']:.2f} pp)")
out["F_regimes"] = reg

with open(os.path.join(RESULTS, "support.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nwrote {os.path.join(RESULTS, 'support.json')}")
