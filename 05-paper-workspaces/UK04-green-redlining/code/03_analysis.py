#!/usr/bin/env python3
"""
UK-4 — Stage 3 analysis, Rev 3 (post-red-team rebuild).

The paper is rebuilt around ONE identified design: the 21 January 2026
Warm Homes Plan announcement (EPC C by 2030), which binds the PRIVATE-RENTED
sector only. Identification is the triple-difference

    D-or-below share  x  private-rented share  x  post-announcement

on HM Land Registry transaction counts and prices. The mandate binds
landlords, so a genuine announcement effect must load on the interaction of
low-EPC exposure with PRS intensity — not on low-EPC exposure alone.

DROPPED at Rev 3 (user decision): UK Finance lending data and the entire
credit-allocation claim. That coefficient (beta_D = -0.1402) collapsed to
-0.035 (p=0.16) under a single house-price control and -0.017 (p=0.25) under
full controls (red-team referee 2); with UK Finance also unusable on reuse
terms, the leg is deleted, not rescued.

DEMOTED to appendix / descriptive: the IMD and rural composition facts
(replications of Buyuklieva et al. 2024 and ONS annual EPC statistics) and
the MEES event studies (both fail joint pre-trends, F=8.4/8.0; cf. Fuerst,
Huang & Sheppard 2025 who already own the MEES quantity margin with
property-level data).

Composition source (Rev 3): the property-level domestic EPC register
(23,568,263 certificates, 2012-2026), pre-aggregated by
code/00_epc_aggregate.py to LA x year x band x tenure. Composition is
measured as certificate shares POOLED over all lodgement years (documented
rule; the aggregate carries no UPRN so latest-per-property dedup is not
possible from it, but a share (D-or-below / all) is robust to that and, being
a treatment-intensity WEIGHT in a DiD rather than the denominator of an
outcome, does not reintroduce the certificates-vs-dwellings problem the
deleted credit regression had).

Outputs: data/processed/analysis_results.txt and coefficient CSVs.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RAW = ROOT / "data" / "raw"
OUT = open(PROC / "analysis_results.txt", "w")

ANNOUNCE = pd.Period("2026-01", freq="M")   # 21 Jan 2026
POST0 = pd.Period("2026-02", freq="M")       # first full post month


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.write(s + "\n")


def zscore(s):
    return (s - s.mean()) / s.std()


# ==========================================================================
# Build LA-level treatment intensities
# ==========================================================================
def la_composition():
    a = pd.read_csv(PROC / "epc_la_year_band_tenure.csv")
    a["dbelow"] = a["band"].isin(list("DEFG"))
    a["fg"] = a["band"].isin(list("FG"))
    tot = a.groupby("local_authority")["n"].sum().rename("n_cert")
    dbl = a[a.dbelow].groupby("local_authority")["n"].sum().rename("n_dbelow")
    fg = a[a.fg].groupby("local_authority")["n"].sum().rename("n_fg")
    prs = a[a.tenure_cat == "private_rented"]
    prs_tot = prs.groupby("local_authority")["n"].sum().rename("n_prs_cert")
    prs_dbl = (prs[prs.dbelow].groupby("local_authority")["n"].sum()
               .rename("n_prs_dbelow"))
    g = pd.concat([tot, dbl, fg, prs_tot, prs_dbl], axis=1).reset_index()
    g = g.rename(columns={"local_authority": "la_code"})
    g["epc_share_dbelow"] = g["n_dbelow"] / g["n_cert"]
    g["epc_share_fg"] = g["n_fg"] / g["n_cert"]
    g["epc_prs_share_dbelow"] = g["n_prs_dbelow"] / g["n_prs_cert"]
    return g


def region_lookup():
    d = pd.read_csv(RAW / "moj_csvs" / "CSVs" / "LA CSV.csv",
                    usecols=["la_code", "region"])
    d = d[d.la_code.astype(str).str.match(r"^[EW]0")].drop_duplicates()
    from importlib.util import spec_from_file_location, module_from_spec
    spec = spec_from_file_location("c2", Path(__file__).parent / "02_clean.py")
    c2 = module_from_spec(spec); spec.loader.exec_module(c2)
    d["la_code"] = d["la_code"].replace(c2.HARMONISE)
    return (d.groupby("la_code")["region"]
            .agg(lambda s: s.value_counts().index[0]).reset_index())


# ==========================================================================
log("=" * 72)
log("UK-4 Rev 3 — post-red-team rebuild (triple-difference on the PRS margin)")
log("=" * 72)

comp = la_composition()
tenure = pd.read_csv(PROC / "tenure_lad.csv")
region = region_lookup()
ppd = pd.read_parquet(PROC / "ppd_la_month.parquet")

la = (comp.merge(tenure[["la_code", "prs_share", "outright_share",
                         "mortgaged_share"]], on="la_code", how="inner")
      .merge(region, on="la_code", how="left"))
la = la.dropna(subset=["prs_share", "epc_share_dbelow"])
log(f"\nLA cross-section: {len(la)} LAs with EPC composition + Census tenure "
    f"+ region")

# ==========================================================================
# Descriptive incidence facts (tenure-resolved) — engage the asymmetry
# ==========================================================================
log("\n" + "=" * 72)
log("INCIDENCE FACTS (property register, all lodgement years, tenure-resolved)")
log("=" * 72)
a = pd.read_csv(PROC / "epc_la_year_band_tenure.csv")
a["dbelow"] = a["band"].isin(list("DEFG"))
tt = a.groupby("tenure_cat")["n"].sum()
log(f"total certificates: {int(a.n.sum()):,}; tenure split "
    + ", ".join(f"{k} {v/tt.sum():.3f}" for k, v in tt.items()))
inc_rows = []
for t in ["owner", "private_rented", "social_rented"]:
    s = a[a.tenure_cat == t]
    sh = s[s.dbelow].n.sum() / s.n.sum()
    log(f"  {t}: D-or-below share = {sh:.4f} (n={int(s.n.sum()):,})")
    inc_rows.append((t, sh, int(s.n.sum())))
pd.DataFrame(inc_rows, columns=["tenure", "share_dbelow", "n"]).to_csv(
    PROC / "incidence_by_tenure.csv", index=False)
log("KEY ASYMMETRY: owner-occupied stock is MORE D-or-below than "
    "private-rented, yet the 2030 mandate binds PRS only. The mandate "
    "targets the BETTER-rated half of the low-efficiency stock; the "
    "worst-rated owner-occupied stock is untouched. This bounds the "
    "policy's aggregate-efficiency reach and is central to incidence "
    "(it is NOT 'worst-first').")
log(f"cross-LA corr(EPC D-below share, Census PRS share) = "
    f"{la[['epc_share_dbelow','prs_share']].corr().iloc[0,1]:.3f}; "
    f"corr(within-PRS D-below share, PRS share) = "
    f"{la[['epc_prs_share_dbelow','prs_share']].corr().iloc[0,1]:.3f}")

# ==========================================================================
# Build the monthly estimation panel
# ==========================================================================
la["zD"] = zscore(la["epc_share_dbelow"])
la["zDprs"] = zscore(la["epc_prs_share_dbelow"])
la["zPRS"] = zscore(la["prs_share"])
la["zOUT"] = zscore(la["outright_share"])

panel = ppd.merge(la[["la_code", "zD", "zDprs", "zPRS", "zOUT", "region",
                      "epc_share_dbelow", "prs_share"]],
                  on="la_code", how="inner")
panel["month_p"] = pd.PeriodIndex(panel["month"], freq="M")
panel["mstr"] = panel["month"].astype(str)
panel["log_trans"] = np.log(panel["n_trans"].where(panel["n_trans"] > 0))
panel["log_price"] = np.log(panel["median_price"])

W0, W1 = pd.Period("2024-01", freq="M"), pd.Period("2026-05", freq="M")
w = panel[(panel.month_p >= W0) & (panel.month_p <= W1)].copy()
w["post"] = (w.month_p >= POST0).astype(int)
w["d_post"] = w["zD"] * w["post"]
w["p_post"] = w["zPRS"] * w["post"]
w["dp_post"] = w["zD"] * w["zPRS"] * w["post"]
w["dprs_post"] = w["zDprs"] * w["post"]
w["dprs_p_post"] = w["zDprs"] * w["zPRS"] * w["post"]
log(f"\nEstimation window {W0}..{W1}: {len(w):,} LA-months, "
    f"{w.la_code.nunique()} LAs, post = {POST0}+ (announcement 21 Jan 2026)")


def clus(formula, df, groups):
    return smf.ols(formula, data=df).fit(
        cov_type="cluster", cov_kwds={"groups": df[groups]})


def line(m, key, label):
    b, se, p = m.params[key], m.bse[key], m.pvalues[key]
    log(f"    {label}: beta={b: .4f}  se={se:.4f}  t={b/se: .2f}  p={p:.4f}")
    return b, se, p


# ==========================================================================
# (A) NAIVE DiD  + its pre-trend test
# ==========================================================================
log("\n" + "=" * 72)
log("(A) NAIVE two-way DiD: zD x post  (no PRS margin) — the prior headline")
log("=" * 72)
naive = {}
for dv in ["log_trans", "log_price"]:
    d = w.dropna(subset=[dv])
    m = clus(f"{dv} ~ d_post + C(la_code) + C(mstr)", d, "la_code")
    naive[dv] = line(m, "d_post", f"{dv}: zD x post")

log("\nNAIVE-DiD joint pre-trend test (zD x month, pre-announcement months=0):")
for dv in ["log_trans", "log_price"]:
    d = w.dropna(subset=[dv]).copy()
    months = [p for p in sorted(d.month_p.unique()) if p != ANNOUNCE]
    cols = {}
    for p in months:
        cn = "zD_" + str(p).replace("-", "_")
        d[cn] = d["zD"] * (d.month_p == p)
        cols[cn] = p
    f = f"{dv} ~ {' + '.join(cols)} + C(la_code) + C(mstr)"
    m = clus(f, d, "la_code")
    pre = [c for c, p in cols.items() if p < ANNOUNCE]
    ft = m.f_test([f"{c}=0" for c in pre])
    log(f"    {dv}: F({len(pre)},.)={float(ft.fvalue):.2f}, "
        f"p={float(ft.pvalue):.3g}  (pre-months tested: {len(pre)})")
    if dv == "log_trans":
        pre2 = [c for c, p in cols.items()
                if p < ANNOUNCE and str(p) not in ("2025-03", "2025-04")]
        ft2 = m.f_test([f"{c}=0" for c in pre2])
        log(f"       excl. SDLT months 2025-03/04: "
            f"F({len(pre2)},.)={float(ft2.fvalue):.2f}, "
            f"p={float(ft2.pvalue):.3g}")

# ==========================================================================
# (B) TRIPLE-DIFFERENCE  + its pre-trend test
# ==========================================================================
log("\n" + "=" * 72)
log("(B) TRIPLE-DIFFERENCE: zD x zPRS x post  (mandate binds PRS only)")
log("    log(y) ~ zD:post + zPRS:post + [zD:zPRS]:post + LA FE + month FE")
log("    (zD, zPRS, zD:zPRS time-invariant -> absorbed by LA FE)")
log("=" * 72)
triple = {}
for dv in ["log_trans", "log_price"]:
    d = w.dropna(subset=[dv])
    m = clus(f"{dv} ~ d_post + p_post + dp_post + C(la_code) + C(mstr)",
             d, "la_code")
    log(f"\n  {dv}:  N={int(m.nobs):,}, LAs={d.la_code.nunique()}")
    line(m, "d_post", "zD x post          (low-EPC, any tenure)")
    line(m, "p_post", "zPRS x post        (high-PRS, any EPC)")
    triple[dv] = line(m, "dp_post", "zD x zPRS x post   (TRIPLE-DIFF gamma)")

log("\nTRIPLE-DIFF joint pre-trend test (zD:zPRS:month, pre-announcement=0):")
tri_es = {}
for dv in ["log_trans", "log_price"]:
    d = w.dropna(subset=[dv]).copy()
    months = [p for p in sorted(d.month_p.unique()) if p != ANNOUNCE]
    cols, keep = {}, []
    for p in months:
        tag = str(p).replace("-", "_")
        d[f"dp_{tag}"] = d["zD"] * d["zPRS"] * (d.month_p == p)
        d[f"d_{tag}"] = d["zD"] * (d.month_p == p)
        d[f"p_{tag}"] = d["zPRS"] * (d.month_p == p)
        cols[f"dp_{tag}"] = p
        keep += [f"dp_{tag}", f"d_{tag}", f"p_{tag}"]
    f = f"{dv} ~ {' + '.join(keep)} + C(la_code) + C(mstr)"
    m = clus(f, d, "la_code")
    pre = [c for c, p in cols.items() if p < ANNOUNCE]
    ft = m.f_test([f"{c}=0" for c in pre])
    log(f"    {dv}: triple pre-trend F({len(pre)},.)={float(ft.fvalue):.2f}, "
        f"p={float(ft.pvalue):.3g}")
    tri_es[dv] = pd.DataFrame(
        {"month": [str(cols[c]) for c in cols],
         "beta": [m.params[c] for c in cols],
         "se": [m.bse[c] for c in cols]}).sort_values("month")
    tri_es[dv].to_csv(PROC / f"es_triple_{dv}.csv", index=False)

# ==========================================================================
# (C) ROBUSTNESS of the triple-diff gamma (log transactions)
# ==========================================================================
log("\n" + "=" * 72)
log("(C) ROBUSTNESS of the triple-diff gamma (log transactions)")
log("=" * 72)
base = w.dropna(subset=["log_trans"]).copy()


def gamma_row(df, formula, groups, label, key="dp_post", cov="cluster"):
    if cov == "cluster":
        m = smf.ols(formula, data=df).fit(
            cov_type="cluster", cov_kwds={"groups": df[groups]})
    else:
        m = smf.ols(formula, data=df).fit(cov_type="HC1")
    b, se, p = m.params[key], m.bse[key], m.pvalues[key]
    log(f"    {label}: gamma={b: .4f}  se={se:.4f}  p={p:.4f}  "
        f"N={int(m.nobs):,}")
    return b, se, p


gamma_row(base, "log_trans ~ d_post+p_post+dp_post+C(la_code)+C(mstr)",
          "la_code", "baseline (cluster-LA)")
gamma_row(base, "log_trans ~ d_post+p_post+dp_post+C(la_code)+C(mstr)",
          "region", "baseline, cluster-REGION (10 clusters; few-cluster caveat)")
base["regmon"] = base["region"].astype(str) + "_" + base["mstr"]
# region x month FE has more params than LA clusters -> cluster-LA VCE is
# rank-deficient; report HC1 for this row (SE not directly comparable)
gamma_row(base, "log_trans ~ d_post+p_post+dp_post+C(la_code)+C(regmon)",
          "la_code", "region x month FE (HC1 SE; see note)", cov="HC1")
gamma_row(base[base.la_code.str.startswith("E")],
          "log_trans ~ d_post+p_post+dp_post+C(la_code)+C(mstr)",
          "la_code", "England only")
gamma_row(base[~base.mstr.isin(["2025-03", "2025-04"])],
          "log_trans ~ d_post+p_post+dp_post+C(la_code)+C(mstr)",
          "la_code", "drop SDLT months 2025-03/04")
gamma_row(base[~base.mstr.isin(["2026-04", "2026-05"])],
          "log_trans ~ d_post+p_post+dp_post+C(la_code)+C(mstr)",
          "la_code", "drop provisional 2026-04/05")
gamma_row(base, "log_trans ~ dprs_post+p_post+dprs_p_post+C(la_code)+C(mstr)",
          "la_code", "within-PRS D-share treatment", key="dprs_p_post")
base["out_post"] = base["zOUT"] * base["post"]
gamma_row(base,
          "log_trans ~ d_post+p_post+dp_post+out_post+C(la_code)+C(mstr)",
          "la_code", "+ outright-share x post control")

# ==========================================================================
# (D) POWER — minimum detectable effect
# ==========================================================================
log("\n" + "=" * 72)
log("(D) POWER — minimum detectable effect (MDE), 80% power, 5% two-sided")
log("=" * 72)
MDE_K = 2.8016  # z_{0.975}+z_{0.80}
for label, (b, se, p) in [("naive DiD zD x post (log_trans)", naive["log_trans"]),
                          ("triple-diff gamma (log_trans)", triple["log_trans"]),
                          ("triple-diff gamma (log_price)", triple["log_price"])]:
    log(f"    {label}: estimate={b:+.4f}, SE={se:.4f} -> "
        f"MDE(80%)={MDE_K*se:.4f} ({100*MDE_K*se:.1f}%); "
        f"|est|/MDE={abs(b)/(MDE_K*se):.2f}")
b, se, _ = naive["log_trans"]
log(f"    Type-M: the naive DiD estimate ({100*b:+.2f}%) sits near its "
    f"{100*MDE_K*se:.1f}% MDE; a first-significant estimate at the MDE "
    f"boundary of a 4-month window carries a large exaggeration risk "
    f"(if truth=1%, power is low and expected published |effect| ~2x truth).")

# ==========================================================================
# (E) SPATIAL DIAGNOSTIC — Moran's I on LA cross-section
# ==========================================================================
log("\n" + "=" * 72)
log("(E) SPATIAL — Moran's I (k=10 NN, row-standardised)")
log("=" * 72)
cen = pd.read_csv(PROC / "lad_centroids.csv")
mm = la.merge(cen, on="la_code", how="inner").reset_index(drop=True)
chg = (w.assign(period=np.where(w.post == 1, "post", "pre"))
       .groupby(["la_code", "period"])["log_trans"].mean().unstack())
chg["delta"] = chg["post"] - chg["pre"]
mm = mm.merge(chg["delta"].reset_index(), on="la_code", how="left")


def morans_i(vals, lat, lon, k=10):
    n = len(vals)
    la_ = np.radians(lat.values); lo = np.radians(lon.values)
    dlat = la_[:, None] - la_[None, :]
    dlon = lo[:, None] - lo[None, :]
    aa = (np.sin(dlat/2)**2
          + np.cos(la_)[:, None]*np.cos(la_)[None, :]*np.sin(dlon/2)**2)
    dist = 2*np.arcsin(np.sqrt(np.clip(aa, 0, 1)))
    np.fill_diagonal(dist, np.inf)
    W = np.zeros((n, n))
    for i in range(n):
        W[i, np.argsort(dist[i])[:k]] = 1
    W = W / W.sum(axis=1, keepdims=True)
    z = vals - np.nanmean(vals)
    I = (n / W.sum()) * ((W * np.outer(z, z)).sum() / (z**2).sum())
    rng = np.random.default_rng(0)
    perms = np.array([(n/W.sum())*((W*np.outer(zp, zp)).sum()/(z**2).sum())
                      for zp in (rng.permutation(z) for _ in range(999))])
    return I, (1 + (perms >= I).sum()) / 1000


for col, lab in [("zD", "z(EPC D-below share)"),
                 ("zPRS", "z(Census PRS share)"),
                 ("delta", "LA post-pre change in log transactions")]:
    d = mm.dropna(subset=[col, "lat", "lon"])
    I, p = morans_i(d[col].values, d["lat"], d["lon"])
    log(f"    Moran's I of {lab}: I={I:.3f}, perm p={p:.3f} (N={len(d)})")
log("    -> Treatment intensities are strongly spatially clustered; "
    "LA-clustered SEs alone are not sufficient (region-clustered SEs and "
    "region x month FE reported in (C)).")

OUT.close()
print("\nDONE -> data/processed/analysis_results.txt")
