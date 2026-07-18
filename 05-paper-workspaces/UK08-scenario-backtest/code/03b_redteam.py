"""
UK-8 — step 3b: post-red-team battery (Rev 4, 2026-07-16).

Runs the computations required by ADJUDICATIONS.md §A11 and the three
Journal of Financial Stability referee reports. Every referee-asserted
value is recomputed here independently; agreements and disagreements are
printed and written to data/processed/redteam_referee_checks.csv.

Sections
--------
1. Sector-specific pre-trend baselines (referee 2 MAJOR 1; the decisive
   test). Linear and Poisson log-linear 2016-19 sector trends, plus the
   sector-level analogues of the paper's other baselines.
2. Exact evidential quantification at n = 7 (referee 2 MAJOR 2): exact
   permutation null, exact joint permutation test across variants, and
   power against a truly informative ranking.
3. Flagged-vs-rest count test (referee 1 M2(iii)): the powered test, with
   Poisson inference clustered by SIC division — reported both without and
   with division-specific pre-trends.
4. Leave-one-out, both directions (referee 1 M2(ii)).
5. Sector-mapping perturbation, 36 defensible mappings (referee 2 §3).
6. Insolvency rates per active company (referee 3 MAJOR 4).
7. Exposure-weighted rank statistic (referee 3 MAJOR 5).
8. Window-start/end grid incl. the strictly post-publication window
   (referee 1 M2(iv), referee 3 MAJOR 1).

Outputs: data/processed/redteam_*.csv (+ stdout log).
"""
import itertools
import os

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
PROC = os.path.join(ROOT, "data", "processed")

RNG = np.random.default_rng(20260716)

CRISIS_Q = [f"{y}Q{q}" for y in range(2021, 2025) for q in range(1, 5)]
CRISIS_Q = [q for q in CRISIS_Q if q >= "2021Q3"]
ROBUST_Q = [q for q in CRISIS_Q if q >= "2022Q2"]
BASE_Q = ["2019Q1", "2019Q2", "2019Q3", "2019Q4"]
PRE_Q = [f"{y}Q{q}" for y in range(2016, 2020) for q in range(1, 5)]
EXCLUDE_SECTIONS = {"T", "U", "V", "O"}
DROP_CBES = ["Unknown", "Excluded section"]

CHECKS: list[list] = []   # [item, source, referee_value, computed, verdict]


def check(item, source, ref, got, tol=0.02, fmt="{:.3f}"):
    """Record an agreement/disagreement against a referee-asserted value."""
    if ref is None:
        verdict = "no referee value"
        refs = "-"
    else:
        verdict = "AGREE" if abs(ref - got) <= tol else "DISAGREE"
        refs = fmt.format(ref)
    CHECKS.append([item, source, refs, fmt.format(got), verdict])
    return verdict


def qindex(q):
    y, qq = int(q[:4]), int(q[-1])
    return (y - 2016) * 4 + (qq - 1)


def spearman(x, y):
    rho, p = stats.spearmanr(x, y)
    return float(rho), float(p)


def excess_pct(actual, expected):
    return 100.0 * (actual - expected) / expected


# ===================================================================== 1
def sector_pretrend_baselines(cb, chart):
    """Referee 2 MAJOR 1 — the test that decides the paper."""
    print("\n" + "=" * 78)
    print("1. SECTOR-SPECIFIC PRE-TREND BASELINES (referee 2 MAJOR 1)")
    print("=" * 78)

    sectors = chart["cbes_sector"].tolist()
    piv = (cb[cb["cbes_sector"].isin(sectors)]
           .pivot(index="quarter", columns="cbes_sector", values="n_official")
           .sort_index())
    rows = []
    for s in sectors:
        y_pre = piv.loc[PRE_Q, s].to_numpy(float)
        t_pre = np.array([qindex(q) for q in PRE_Q], float)
        t_win = np.array([qindex(q) for q in CRISIS_Q], float)
        actual = float(piv.loc[CRISIS_Q, s].sum())

        # linear OLS trend
        b, a = np.polyfit(t_pre, y_pre, 1)
        exp_lin_q = a + b * t_win
        exp_lin = float(exp_lin_q.sum())

        # Poisson log-linear trend
        X = sm.add_constant(t_pre)
        pois = sm.GLM(y_pre, X, family=sm.families.Poisson()).fit()
        exp_poi = float(np.exp(pois.params[0] + pois.params[1] * t_win).sum())

        # annual pre-trend detail for the mechanism narrative
        ann = {yr: int(piv.loc[[f"{yr}Q{i}" for i in range(1, 5)], s].sum())
               for yr in range(2016, 2020)}
        rows.append(dict(cbes_sector=s, actual=actual,
                         ann2016=ann[2016], ann2017=ann[2017],
                         ann2018=ann[2018], ann2019=ann[2019],
                         exp_linear=exp_lin, exp_poisson=exp_poi,
                         linear_degenerate=exp_lin <= 0,
                         pct_excess_linear=(np.nan if exp_lin <= 0
                                            else excess_pct(actual, exp_lin)),
                         pct_excess_poisson=excess_pct(actual, exp_poi)))
    t = pd.DataFrame(rows)
    t = t.merge(chart[["cbes_sector", "late_action_pp"]], on="cbes_sector")
    print("\nSector pre-2019 annual counts and trend-implied expectations "
          "(official definition):")
    print(t[["cbes_sector", "ann2016", "ann2017", "ann2018", "ann2019",
             "actual", "exp_linear", "exp_poisson", "pct_excess_linear",
             "pct_excess_poisson"]].round(1).to_string(index=False))

    # -- Poisson trend: n = 7
    rho_poi, p_poi = spearman(t["late_action_pp"], t["pct_excess_poisson"])
    # -- Linear trend: degenerate sectors drop out
    ok = t["pct_excess_linear"].notna()
    rho_lin_drop, _ = spearman(t.loc[ok, "late_action_pp"],
                               t.loc[ok, "pct_excess_linear"])
    # -- Linear trend: degenerate cell scored as maximal excess instead
    t2 = t.copy()
    t2.loc[~ok, "pct_excess_linear"] = t2["pct_excess_linear"].max() + 1e6
    rho_lin_max, _ = spearman(t2["late_action_pp"], t2["pct_excess_linear"])

    degen = t.loc[~ok, "cbes_sector"].tolist()
    print(f"\nLinear-trend degenerate sectors (expected <= 0): {degen}")
    ext = t[t.cbes_sector.str.startswith("Petrol")].iloc[0]
    print(f"Extraction: annual {ext.ann2016:.0f} -> {ext.ann2019:.0f}; "
          f"realised {ext.actual:.0f}; Poisson-trend expected "
          f"{ext.exp_poisson:.1f} -> excess {ext.pct_excess_poisson:+.0f}%")
    util = t[t.cbes_sector.str.startswith("Gas, steam")].iloc[0]
    print(f"Utilities:  annual {util.ann2016:.0f} -> {util.ann2019:.0f}; "
          f"realised {util.actual:.0f}; Poisson-trend expected "
          f"{util.exp_poisson:.1f} -> excess {util.pct_excess_poisson:+.0f}%")

    print(f"\nrho | Poisson log-linear sector trend (n=7):        {rho_poi:+.3f} "
          f"(p={p_poi:.2f})")
    print(f"rho | linear sector trend, degenerate dropped (n=6): {rho_lin_drop:+.3f}")
    print(f"rho | linear sector trend, degenerate = max excess:  {rho_lin_max:+.3f}")

    check("Sector Poisson-trend rho", "R2 MAJOR 1", 0.143, rho_poi)
    check("Sector linear-trend rho (n=6, degenerate dropped)", "R2 MAJOR 1",
          -0.371, rho_lin_drop)
    check("Sector linear-trend rho (degenerate scored max)", "R2 MAJOR 1",
          0.143, rho_lin_max)
    check("Extraction Poisson-trend excess (%)", "R2 MAJOR 1", 243.0,
          ext.pct_excess_poisson, tol=15.0, fmt="{:.0f}")
    check("Extraction annual 2016", "R2/A11", 54.0, float(ext.ann2016),
          tol=0.5, fmt="{:.0f}")
    check("Extraction annual 2019", "R2/A11", 26.0, float(ext.ann2019),
          tol=0.5, fmt="{:.0f}")
    check("Utilities annual 2016", "R2 MAJOR 1", 47.0, float(util.ann2016),
          tol=0.5, fmt="{:.0f}")
    check("Utilities annual 2019", "R2 MAJOR 1", 70.0, float(util.ann2019),
          tol=0.5, fmt="{:.0f}")

    # -- other sector-level baselines R2 reports
    extra = {}
    seas = {}
    for s in sectors:
        q19 = {q[-2:]: piv.loc[q, s] for q in BASE_Q}
        seas[s] = excess_pct(piv.loc[CRISIS_Q, s].sum(),
                             sum(q19[q[-2:]] for q in CRISIS_Q))
    extra["2019 seasonal-matched"] = seas
    for label, yrs in [("2017-19 average", (2017, 2018, 2019)),
                       ("2018-19 average", (2018, 2019))]:
        d = {}
        for s in sectors:
            qs = [f"{y}Q{i}" for y in yrs for i in range(1, 5)]
            d[s] = excess_pct(piv.loc[CRISIS_Q, s].sum(),
                              piv.loc[qs, s].mean() * len(CRISIS_Q))
        extra[label] = d
    fam = [["flat 2019 (headline)", "level", 7, -0.321]]
    print()
    for label, d in extra.items():
        v = pd.Series(d).reindex(sectors)
        r, _ = spearman(t["late_action_pp"], v.to_numpy())
        n6 = [x for x in sectors if not x.startswith("Manufacturing (coke")]
        r6, _ = spearman(t.set_index("cbes_sector").loc[n6, "late_action_pp"],
                         v.loc[n6].to_numpy())
        fam.append([f"sector {label}", "level", 7, r])
        print(f"rho | sector {label:<24s} (n=7): {r:+.3f}   (n=6 ex coke&petrol: {r6:+.3f})")
        if label == "2019 seasonal-matched":
            check("Sector seasonal-matched rho (n=7)", "R2 MAJOR 1", -0.179, r)
            check("Sector seasonal-matched rho (n=6)", "R2 MAJOR 1", -0.257, r6)
        if label == "2017-19 average":
            check("Sector 2017-19 average rho", "R2 MAJOR 1", -0.714, r)
        if label == "2018-19 average":
            check("Sector 2018-19 average rho", "R2 MAJOR 1", -0.536, r)

    fam += [
        ["sector linear trend 2016-19 (degenerate dropped)", "trend", 6, rho_lin_drop],
        ["sector linear trend 2016-19 (degenerate = max excess)", "trend", 7, rho_lin_max],
        ["sector Poisson log-linear trend 2016-19", "trend", 7, rho_poi],
    ]
    famt = pd.DataFrame(fam, columns=["baseline", "family", "n", "spearman_rho"])
    famt.round(4).to_csv(os.path.join(PROC, "redteam_baseline_family_rho.csv"),
                         index=False)
    print("\nBaseline-family summary (this is the bound on the claim):")
    print(famt.round(3).to_string(index=False))
    lev = famt[famt.family == "level"]["spearman_rho"]
    trd = famt[famt.family == "trend"]["spearman_rho"]
    print(f"\n  level-type baselines: rho in [{lev.min():+.3f}, {lev.max():+.3f}], "
          f"positive in {(lev > 0).sum()} of {len(lev)}")
    print(f"  trend-type baselines: rho in [{trd.min():+.3f}, {trd.max():+.3f}], "
          f"positive in {(trd > 0).sum()} of {len(trd)}")

    t.round(3).to_csv(os.path.join(PROC, "redteam_sector_pretrends.csv"),
                      index=False)
    return t, rho_poi, rho_lin_drop, rho_lin_max


# ===================================================================== 2
def evidential_quantification(m, variant_cols):
    """Referee 2 MAJOR 2 — exact nulls and power at n = 7."""
    print("\n" + "=" * 78)
    print("2. EXACT EVIDENTIAL QUANTIFICATION AT n = 7 (referee 2 MAJOR 2)")
    print("=" * 78)

    pred = m["late_action_pp"].to_numpy(float)
    obs_head, _ = spearman(pred, m["pct_excess"].to_numpy(float))

    perms = list(itertools.permutations(range(7)))
    assert len(perms) == 5040

    # -- exact null for the headline
    null = np.array([stats.spearmanr(pred[list(p)],
                                     m["pct_excess"].to_numpy(float))[0]
                     for p in perms])
    p_le = float((null <= obs_head + 1e-12).mean())
    print(f"\nHeadline rho = {obs_head:+.3f}")
    print(f"Exact null P(rho <= {obs_head:.3f}) = {p_le:.3f}  (5040 permutations)")
    for thr in (-0.5, -0.643):
        print(f"Exact null P(rho <= {thr:.3f})  = "
              f"{float((null <= thr + 1e-12).mean()):.3f}")
    check("Exact null P(rho <= -0.321)", "R2 MAJOR 2", 0.249, p_le)
    check("Exact null P(rho <= -0.5)", "R2 MAJOR 2", 0.133,
          float((null <= -0.5 + 1e-12).mean()))
    check("Exact null P(rho <= -0.643)", "R2 MAJOR 2", 0.055,
          float((null <= -0.643 + 1e-12).mean()))

    # -- exact joint permutation across the six Late Action variants
    mats, masks = [], []
    for c in variant_cols:
        v = m[c].to_numpy(float)
        mask = np.isfinite(v)
        mats.append(v)
        masks.append(mask)
    obs_rhos = [stats.spearmanr(pred[mk], v[mk])[0]
                for v, mk in zip(mats, masks)]
    print("\nSix Late Action variants, observed rho: "
          + ", ".join(f"{r:+.3f}" for r in obs_rhos))
    all_neg = 0
    mean_le = 0
    obs_mean = float(np.mean(obs_rhos))
    for p in perms:
        pp = pred[list(p)]
        rs = [stats.spearmanr(pp[mk], v[mk])[0] for v, mk in zip(mats, masks)]
        if all(r < 0 for r in rs):
            all_neg += 1
        if np.mean(rs) <= obs_mean + 1e-12:
            mean_le += 1
    p_joint = all_neg / len(perms)
    p_mean = mean_le / len(perms)
    print(f"Exact joint test  P(all six rho < 0 | null) = {p_joint:.3f}")
    print(f"Exact joint test  P(mean rho <= {obs_mean:+.3f} | null) = {p_mean:.3f}")
    check("Joint permutation P(all six negative)", "R2 MAJOR 2", 0.157, p_joint)
    check("Joint permutation P(mean rho <= obs)", "R2 MAJOR 2", 0.153, p_mean)
    check("Observed mean rho across six variants", "R2 MAJOR 2", -0.373, obs_mean)

    # -- power against a truly informative ranking (Gaussian copula)
    print("\nPower against a truly informative ranking (Gaussian copula, "
          "n=7, 200,000 draws):")
    power = {}
    for rho_s in (0.3, 0.5, 0.7, 0.9):
        r_p = 2 * np.sin(np.pi * rho_s / 6)          # Spearman -> Pearson
        cov = np.array([[1.0, r_p], [r_p, 1.0]])
        draws = RNG.multivariate_normal([0, 0], cov, size=(200_000, 7))
        rx = draws[:, :, 0].argsort(axis=1).argsort(axis=1)
        ry = draws[:, :, 1].argsort(axis=1).argsort(axis=1)
        rxc = rx - rx.mean(axis=1, keepdims=True)
        ryc = ry - ry.mean(axis=1, keepdims=True)
        rho = ((rxc * ryc).sum(axis=1)
               / np.sqrt((rxc**2).sum(axis=1) * (ryc**2).sum(axis=1)))
        power[rho_s] = float((rho > 0).mean())
        print(f"  true Spearman rho_s = {rho_s:.1f} -> P(sample rho > 0) "
              f"= {power[rho_s]:.3f}")
    check("Power P(sample rho>0 | true rho_s=0.5)", "R2 MAJOR 2", 0.87,
          power[0.5], tol=0.02)
    check("Power P(sample rho>0 | true rho_s=0.7)", "R2 MAJOR 2", 0.965,
          power[0.7], tol=0.02)

    out = pd.DataFrame([
        ["exact null P(rho <= -0.321)", p_le],
        ["exact null P(rho <= -0.5)", float((null <= -0.5 + 1e-12).mean())],
        ["exact null P(rho <= -0.643)", float((null <= -0.643 + 1e-12).mean())],
        ["joint exact P(all six variants < 0)", p_joint],
        ["joint exact P(mean rho <= observed)", p_mean],
        ["observed mean rho across six variants", obs_mean],
    ] + [[f"power P(sample rho>0 | true rho_s={k})", v] for k, v in power.items()],
        columns=["statistic", "value"])
    out.round(4).to_csv(os.path.join(PROC, "redteam_evidence.csv"), index=False)
    return p_le, p_joint, power


# ===================================================================== 3
def flagged_vs_rest(gp, chart):
    """Referee 1 M2(iii) — the powered test, with inference."""
    print("\n" + "=" * 78)
    print("3. FLAGGED-VS-REST COUNT TEST (referee 1 M2(iii)) — the powered test")
    print("=" * 78)

    d = gp[~gp["section"].isin(EXCLUDE_SECTIONS)].copy()
    d = d.dropna(subset=["division"])
    d["division"] = d["division"].astype(int)
    # The seven CBES Chart 4.4 sectors are exactly SIC sections A, B, C, D.
    d["flagged"] = d["section"].isin(["A", "B", "C", "D"]).astype(int)

    div = (d.groupby(["quarter", "division", "flagged"], as_index=False)
             ["n_official"].sum())

    base = (div[div["quarter"].isin(BASE_Q)]
            .groupby(["division", "flagged"], as_index=False)["n_official"]
            .sum())
    base["expected_q"] = base["n_official"] / 4.0
    win = (div[div["quarter"].isin(CRISIS_Q)]
           .groupby(["division", "flagged"], as_index=False)["n_official"].sum()
           .rename(columns={"n_official": "actual"}))
    agg = base.merge(win, on=["division", "flagged"])
    agg["expected"] = agg["expected_q"] * len(CRISIS_Q)

    for g, lab in [(1, "flagged (CBES sectors A-D)"), (0, "rest of economy")]:
        s = agg[agg.flagged == g][["expected", "actual"]].sum()
        print(f"{lab:<28s}: expected {s.expected:9.1f}  actual {s.actual:7.0f}  "
              f"ratio {s.actual/s.expected:.4f}  excess {excess_pct(s.actual, s.expected):+.1f}%")
    sf = agg[agg.flagged == 1][["expected", "actual"]].sum()
    sr = agg[agg.flagged == 0][["expected", "actual"]].sum()
    rr = (sf.actual / sf.expected) / (sr.actual / sr.expected)
    print(f"\nRatio of ratios = {rr:.4f}  (log = {np.log(rr):+.4f}); flagged "
          f"sectors' proportional rise was {100*(1-rr):.1f}% lower")
    check("Flagged-sector excess (%)", "R1 M2(iii)", 21.0,
          excess_pct(sf.actual, sf.expected), tol=1.5, fmt="{:.1f}")
    check("Rest-of-economy excess (%)", "R1 M2(iii)", 34.8,
          excess_pct(sr.actual, sr.expected), tol=0.5, fmt="{:.1f}")

    # ---- (a) Poisson DiD, 2019 vs window, division FE, cluster by division
    panel = div[div["quarter"].isin(BASE_Q + CRISIS_Q)].copy()
    panel["post"] = panel["quarter"].isin(CRISIS_Q).astype(int)
    panel["fxp"] = panel["flagged"] * panel["post"]
    Xd = pd.get_dummies(panel["division"].astype(str), prefix="d", drop_first=True)
    X = pd.concat([pd.Series(1.0, index=panel.index, name="const"),
                   panel[["post", "fxp"]].astype(float), Xd.astype(float)], axis=1)
    res = sm.GLM(panel["n_official"].astype(float), X,
                 family=sm.families.Poisson()).fit(
        cov_type="cluster", cov_kwds={"groups": panel["division"]})
    b, se, p = res.params["fxp"], res.bse["fxp"], res.pvalues["fxp"]
    ci = res.conf_int().loc["fxp"]
    print(f"\n(a) Poisson DiD (division FE, {panel['division'].nunique()} clusters, "
          f"n={len(panel)}):")
    print(f"    flagged x post = {b:+.4f}  se {se:.4f}  p = {p:.4f}  "
          f"95% CI [{ci[0]:+.3f}, {ci[1]:+.3f}]")
    print(f"    => flagged sectors' insolvency rise was a factor "
          f"{np.exp(b):.3f} of the rest of the economy's "
          f"({100*(1-np.exp(b)):+.1f}%)")
    sig_a = p < 0.05

    # ---- (a2) negative binomial, same design (overdispersion in the model
    #           rather than only in the sandwich)
    nb = sm.GLM(panel["n_official"].astype(float), X,
                family=sm.families.NegativeBinomial(alpha=1.0)).fit(
        cov_type="cluster", cov_kwds={"groups": panel["division"]})
    print(f"    [NB2 alpha=1 check] flagged x post = {nb.params['fxp']:+.4f}  "
          f"se {nb.bse['fxp']:.4f}  p = {nb.pvalues['fxp']:.4f}")

    # ---- (a3) rate-based: Poisson with log(active companies) offset
    act = pd.read_csv(os.path.join(PROC, "active_companies_division_year.csv"))
    apiv = act.pivot(index="year", columns="division", values="active_companies")
    pr = panel.copy()
    pr["active"] = [float(apiv.loc[int(q[:4]), dv])
                    for q, dv in zip(pr["quarter"], pr["division"])]
    pr = pr[pr["active"] > 0]
    Xr = X.loc[pr.index]
    resr = sm.GLM(pr["n_official"].astype(float), Xr,
                  family=sm.families.Poisson(),
                  offset=np.log(pr["active"].to_numpy())).fit(
        cov_type="cluster", cov_kwds={"groups": pr["division"]})
    br, ser, pvr = (resr.params["fxp"], resr.bse["fxp"], resr.pvalues["fxp"])
    print(f"    [rate-based, log(active companies) offset] flagged x post = "
          f"{br:+.4f}  se {ser:.4f}  p = {pvr:.4f}")

    # ---- (b) same, with division-specific log-linear trends 2016-2024
    print("\n(b) Same test allowing each division its own log-linear trend "
          "(the referee-2 pre-trend threat applied to the powered test):")
    p2 = div[div["quarter"] <= "2024Q4"].copy()
    p2["t"] = p2["quarter"].map(qindex).astype(float)
    p2["post"] = p2["quarter"].isin(CRISIS_Q).astype(int)
    p2["fxp"] = p2["flagged"] * p2["post"]
    Xd2 = pd.get_dummies(p2["division"].astype(str), prefix="d", drop_first=True)
    trends = Xd2.mul(p2["t"], axis=0).add_prefix("tr_")
    X2 = pd.concat([pd.Series(1.0, index=p2.index, name="const"),
                    p2[["t", "post", "fxp"]].astype(float),
                    Xd2.astype(float), trends.astype(float)], axis=1)
    res2 = sm.GLM(p2["n_official"].astype(float), X2,
                  family=sm.families.Poisson()).fit(
        cov_type="cluster", cov_kwds={"groups": p2["division"]})
    b2, se2, pv2 = res2.params["fxp"], res2.bse["fxp"], res2.pvalues["fxp"]
    ci2 = res2.conf_int().loc["fxp"]
    print(f"    flagged x post = {b2:+.4f}  se {se2:.4f}  p = {pv2:.4f}  "
          f"95% CI [{ci2[0]:+.3f}, {ci2[1]:+.3f}]   n={len(p2)}")

    out = pd.DataFrame([
        ["flagged excess %", excess_pct(sf.actual, sf.expected)],
        ["rest excess %", excess_pct(sr.actual, sr.expected)],
        ["flagged expected", sf.expected], ["flagged actual", sf.actual],
        ["rest expected", sr.expected], ["rest actual", sr.actual],
        ["ratio of ratios", rr],
        ["Poisson DiD flagged x post", b], ["Poisson DiD se", se],
        ["Poisson DiD p", p], ["Poisson DiD ci_lo", ci[0]],
        ["Poisson DiD ci_hi", ci[1]],
        ["Poisson DiD + division trends coef", b2],
        ["Poisson DiD + division trends se", se2],
        ["Poisson DiD + division trends p", pv2],
        ["NB2 DiD coef", nb.params["fxp"]], ["NB2 DiD p", nb.pvalues["fxp"]],
        ["rate-based (offset) DiD coef", br],
        ["rate-based (offset) DiD se", ser],
        ["rate-based (offset) DiD p", pvr],
    ], columns=["statistic", "value"])
    out.round(4).to_csv(os.path.join(PROC, "redteam_flagged_vs_rest.csv"),
                        index=False)
    return b, p, sig_a, b2, pv2


# ===================================================================== 4
def leave_one_out(m):
    """Referee 1 M2(ii) — both directions."""
    print("\n" + "=" * 78)
    print("4. LEAVE-ONE-OUT, BOTH DIRECTIONS (referee 1 M2(ii))")
    print("=" * 78)
    rows = []
    for s in m["cbes_sector"]:
        sub = m[m["cbes_sector"] != s]
        r, p = spearman(sub["late_action_pp"], sub["pct_excess"])
        rows.append([s, r, p])
        print(f"  excluding {s:<48s} rho = {r:+.3f} (p={p:.2f}, n=6)")
    t = pd.DataFrame(rows, columns=["excluded_sector", "spearman_rho", "p_value"])
    t.round(4).to_csv(os.path.join(PROC, "redteam_leave_one_out.csv"), index=False)
    ext = t[t.excluded_sector.str.startswith("Petrol")].iloc[0]
    coke = t[t.excluded_sector.str.startswith("Manufacturing (coke")].iloc[0]
    check("LOO rho excluding extraction/mining", "R1 M2(ii)", -0.60,
          ext.spearman_rho, tol=0.03)
    check("LOO rho excluding coke & petroleum", "R1 M2(ii)/R2", -0.26,
          coke.spearman_rho, tol=0.03)
    print(f"\n  favourable direction: excluding oil & gas extraction  "
          f"rho = {ext.spearman_rho:+.3f}")
    print(f"  unfavourable direction: excluding coke & petroleum    "
          f"rho = {coke.spearman_rho:+.3f}")
    return t


# ===================================================================== 5
def mapping_perturbation(gp, chart):
    """Referee 2 §3 — 36 defensible sector mappings."""
    print("\n" + "=" * 78)
    print("5. SECTOR-MAPPING PERTURBATION, 36 MAPPINGS (referee 2 section 3)")
    print("=" * 78)

    d = gp[~gp["section"].isin(EXCLUDE_SECTIONS)].dropna(subset=["division"]).copy()
    d["division"] = d["division"].astype(int)
    d["group3"] = pd.to_numeric(d["group3"], errors="coerce")

    FOOD = {"C10-12": [10, 11, 12], "C10-11": [10, 11], "C10": [10]}
    EXTR = {"B05-09": [5, 6, 7, 8, 9], "B05-08": [5, 6, 7, 8], "B06+B09": [6, 9]}
    OTHM = {"C13-33 ex19": [x for x in range(13, 34) if x != 19],
            "C13-32 ex19": [x for x in range(13, 33) if x != 19]}
    CROP = {"A01": None, "A01 ex 01.6/01.7": [16, 17]}   # excluded 3-digit groups

    def build(food, extr, othm, crop, col, window):
        base_all = d[d["quarter"].isin(BASE_Q)]
        win_all = d[d["quarter"].isin(window)]

        def agg(frame, mask):
            return float(frame.loc[mask, col].sum())

        res = {}
        for name, divs in [("Manufacturing (food)", FOOD[food]),
                           ("Petrol and gas extraction, mining and quarrying", EXTR[extr]),
                           ("Manufacturing (other)", OTHM[othm]),
                           ("Manufacturing (coke and petrol)", [19]),
                           ("Gas, steam, electricity and AC supply", [35]),
                           ("Forestry and fishing", [2, 3])]:
            mb = base_all["division"].isin(divs)
            mw = win_all["division"].isin(divs)
            res[name] = (agg(base_all, mb) / 4 * len(window), agg(win_all, mw))
        # crop: division 1, optionally excluding 3-digit groups
        excl = CROP[crop]
        mb = base_all["division"].eq(1)
        mw = win_all["division"].eq(1)
        if excl is not None:
            mb &= ~base_all["group3"].isin(excl)
            mw &= ~win_all["group3"].isin(excl)
        res["Crop and animal production"] = (agg(base_all, mb) / 4 * len(window),
                                             agg(win_all, mw))
        return res

    order = chart.set_index("cbes_sector")["late_action_pp"]
    rows = []
    for food, extr, othm, crop in itertools.product(FOOD, EXTR, OTHM, CROP):
        for vname, col, window in [
                ("official headline", "n_official", CRISIS_Q),
                ("official post-CIGA", "n_official", ROBUST_Q),
                ("broad headline", "n_all", CRISIS_Q)]:
            res = build(food, extr, othm, crop, col, window)
            pe, la = [], []
            for s, (exp, act) in res.items():
                if exp <= 0:
                    continue
                pe.append(excess_pct(act, exp))
                la.append(order[s])
            r, _ = spearman(la, pe)
            rows.append([food, extr, othm, crop, vname, len(pe), r])
    t = pd.DataFrame(rows, columns=["food", "extraction", "other_manuf", "crop",
                                    "variant", "n", "spearman_rho"])
    t.round(4).to_csv(os.path.join(PROC, "redteam_mapping_grid.csv"), index=False)

    for vname in t["variant"].unique():
        s = t[t.variant == vname]["spearman_rho"]
        n_pos = int((s > 0).sum())
        print(f"  {vname:<20s}: rho in [{s.min():+.3f}, {s.max():+.3f}]; "
              f"positive in {n_pos} of {len(s)} mappings")
        if vname == "official headline":
            check("Mapping grid, official: min rho", "R2 §3", -0.429, s.min())
            check("Mapping grid, official: max rho", "R2 §3", -0.036, s.max())
            check("Mapping grid, official: n positive", "R2 §3", 0.0,
                  float(n_pos), tol=0.5, fmt="{:.0f}")
        if vname == "official post-CIGA":
            check("Mapping grid, post-CIGA: min rho", "R2 §3", -0.536, s.min())
            check("Mapping grid, post-CIGA: max rho", "R2 §3", -0.286, s.max())
            check("Mapping grid, post-CIGA: n positive", "R2 §3", 0.0,
                  float(n_pos), tol=0.5, fmt="{:.0f}")
        if vname == "broad headline":
            check("Mapping grid, broad: min rho", "R2 §3", -0.679, s.min())
            check("Mapping grid, broad: max rho", "R2 §3", 0.036, s.max())
            check("Mapping grid, broad: n positive", "R2 §3", 2.0,
                  float(n_pos), tol=0.5, fmt="{:.0f}")

    # the disclosure R2 requires: the extraction boundary
    nb = t[(t.variant == "official headline") & (t.food == "C10-12")
           & (t.other_manuf == "C13-33 ex19") & (t.crop == "A01")]
    print("\n  Extraction-boundary sensitivity (base mapping otherwise):")
    for _, r in nb.iterrows():
        print(f"    extraction = {r.extraction:<10s} rho = {r.spearman_rho:+.3f}")
    narrow = float(nb[nb.extraction == "B06+B09"]["spearman_rho"].iloc[0])
    check("Extraction narrowed to oil & gas: rho", "R2 §3/A11", -0.14, narrow,
          tol=0.03)
    return t


# ===================================================================== 6
def insolvency_rates(cb, gp, chart, sec, inten):
    """Referee 3 MAJOR 4 — rates per active company."""
    print("\n" + "=" * 78)
    print("6. INSOLVENCY RATES PER ACTIVE COMPANY (referee 3 MAJOR 4)")
    print("=" * 78)

    act = pd.read_csv(os.path.join(PROC, "active_companies_division_year.csv"))

    def cbes_of(divi):
        d = int(divi)
        if d == 19:
            return "Manufacturing (coke and petrol)"
        if d == 35:
            return "Gas, steam, electricity and AC supply"
        if 5 <= d <= 9:
            return "Petrol and gas extraction, mining and quarrying"
        if d in (10, 11, 12):
            return "Manufacturing (food)"
        if 13 <= d <= 33:
            return "Manufacturing (other)"
        if d == 1:
            return "Crop and animal production"
        if d in (2, 3):
            return "Forestry and fishing"
        return "Rest of economy"

    act["cbes_sector"] = act["division"].map(cbes_of)
    den = (act.groupby(["cbes_sector", "year"], as_index=False)["active_companies"]
              .sum())
    dpiv = den.pivot(index="year", columns="cbes_sector", values="active_companies")

    sectors = chart["cbes_sector"].tolist()
    piv = (cb[cb["cbes_sector"].isin(sectors + ["Rest of economy"])]
           .pivot(index="quarter", columns="cbes_sector", values="n_official"))

    rows = []
    for s in sectors + ["Rest of economy"]:
        a19 = float(dpiv.loc[2019, s])
        n19 = float(piv.loc[BASE_Q, s].sum())
        rate19 = n19 / a19                                   # annual rate
        exp = sum(rate19 * float(dpiv.loc[int(q[:4]), s]) / 4 for q in CRISIS_Q)
        actual = float(piv.loc[CRISIS_Q, s].sum())
        rows.append(dict(cbes_sector=s, active_2019=a19,
                         active_2024=float(dpiv.loc[2024, s]),
                         pop_growth_pct=100 * (dpiv.loc[2024, s] / a19 - 1),
                         rate_2019_per_10k=1e4 * rate19,
                         expected_rate_based=exp, actual=actual,
                         pct_excess_rate=excess_pct(actual, exp)))
    t = pd.DataFrame(rows)
    print("\nActive-company populations and rate-based excess "
          "(official definition):")
    print(t.round(2).to_string(index=False))

    tt = t[t.cbes_sector != "Rest of economy"].merge(
        chart[["cbes_sector", "late_action_pp"]], on="cbes_sector")
    r_rate, p_rate = spearman(tt["late_action_pp"], tt["pct_excess_rate"])
    rest_rate = float(t[t.cbes_sector == "Rest of economy"]["pct_excess_rate"].iloc[0])
    print(f"\nrho | rate-based excess, official, 2021Q3-2024Q4 (n=7): "
          f"{r_rate:+.3f} (p={p_rate:.2f})")
    print(f"Rest-of-economy rate-based excess: {rest_rate:+.1f}%")
    check("Rate-based backtest rho", "not asserted by referees", None, r_rate)

    # section-level gradient on rates (referee 3 MAJOR 4 second half)
    act["section"] = act["division"].map(
        lambda d: next((s for lo, hi, s in
                        [(1, 3, "A"), (5, 9, "B"), (10, 33, "C"), (35, 35, "D"),
                         (36, 39, "E"), (41, 43, "F"), (45, 47, "G"),
                         (49, 53, "H"), (55, 56, "I"), (58, 63, "J"),
                         (64, 66, "K"), (68, 68, "L"), (69, 75, "M"),
                         (77, 82, "N"), (84, 84, "O"), (85, 85, "P"),
                         (86, 88, "Q"), (90, 93, "R"), (94, 96, "S"),
                         (97, 98, "T"), (99, 99, "U")] if lo <= int(d) <= hi), "V"))
    sden = (act.groupby(["section", "year"], as_index=False)["active_companies"].sum()
              .pivot(index="year", columns="section", values="active_companies"))
    spiv = sec.pivot(index="quarter", columns="section", values="n_official")
    srows = []
    for s in sorted(set(spiv.columns) - EXCLUDE_SECTIONS):
        if s not in sden.columns:
            continue
        a19 = float(sden.loc[2019, s])
        rate19 = float(spiv.loc[BASE_Q, s].sum()) / a19
        exp = sum(rate19 * float(sden.loc[int(q[:4]), s]) / 4 for q in CRISIS_Q)
        actual = float(spiv.loc[CRISIS_Q, s].sum())
        srows.append([s, 100 * (sden.loc[2024, s] / a19 - 1),
                      excess_pct(actual, exp)])
    st = pd.DataFrame(srows, columns=["section", "pop_growth_pct",
                                      "pct_excess_rate"])
    st = st.merge(inten[["section", "intensity_2019_tj_per_gbp_m"]], on="section")
    st = st.dropna(subset=["intensity_2019_tj_per_gbp_m"])
    r_grad, p_grad = spearman(st["intensity_2019_tj_per_gbp_m"],
                              st["pct_excess_rate"])
    print(f"\nrho | energy-intensity gradient on RATES (n={len(st)}): "
          f"{r_grad:+.3f} (p={p_grad:.2f})   [count-based was -0.189]")
    print("\nSection company-population growth 2019->2024 (drives the "
          "count-vs-rate wedge):")
    print(st.sort_values("pop_growth_pct", ascending=False)
            .round(2).to_string(index=False))

    t.round(3).to_csv(os.path.join(PROC, "redteam_rates_cbes.csv"), index=False)
    st.round(3).to_csv(os.path.join(PROC, "redteam_rates_section.csv"), index=False)
    return t, r_rate, rest_rate, r_grad


# ===================================================================== 7
def exposure_weighted(m):
    """Referee 3 MAJOR 5 — exposure-weighted rank statistic."""
    print("\n" + "=" * 78)
    print("7. EXPOSURE-WEIGHTED RANK STATISTIC (referee 3 MAJOR 5)")
    print("=" * 78)

    def wcorr(x, y, w):
        x, y, w = map(np.asarray, (x, y, w))
        mx = np.average(x, weights=w)
        my = np.average(y, weights=w)
        cov = np.average((x - mx) * (y - my), weights=w)
        vx = np.average((x - mx) ** 2, weights=w)
        vy = np.average((y - my) ** 2, weights=w)
        return float(cov / np.sqrt(vx * vy))

    rows = []
    for col, lab in [("pct_excess", "official headline"),
                     ("pct_excess_2022Q2on", "official post-CIGA"),
                     ("pct_excess_broad", "broad headline")]:
        v = m[col].to_numpy(float)
        ok = np.isfinite(v)
        rx = stats.rankdata(m["late_action_pp"].to_numpy()[ok])
        ry = stats.rankdata(v[ok])
        w = m["exposure_share_pct"].to_numpy(float)[ok]
        rw = wcorr(rx, ry, w)
        ru = wcorr(rx, ry, np.ones_like(w))
        rows.append([lab, ru, rw])
        print(f"  {lab:<22s}: unweighted rho {ru:+.3f}  ->  "
              f"exposure-weighted rho {rw:+.3f}")
    print("\n  Exposure shares (% of participating banks' corporate loan books, "
          "end-2020):")
    for _, r in m.iterrows():
        print(f"    {r.cbes_sector:<48s} {r.exposure_share_pct:>5.2f}%   "
              f"realised {r.pct_excess:+6.1f}%")
    t = pd.DataFrame(rows, columns=["variant", "rho_unweighted", "rho_exposure_weighted"])
    t.round(4).to_csv(os.path.join(PROC, "redteam_exposure_weighted.csv"),
                      index=False)
    check("Exposure-weighted rho (headline)", "not asserted by referees", None,
          rows[0][2])
    return t


# ===================================================================== 8
def window_grid(cb, chart):
    """Referee 1 M2(iv) and referee 3 MAJOR 1 — window start/end grid."""
    print("\n" + "=" * 78)
    print("8. WINDOW START/END GRID (referee 1 M2(iv); referee 3 MAJOR 1)")
    print("=" * 78)
    sectors = chart["cbes_sector"].tolist()
    piv = cb[cb["cbes_sector"].isin(sectors)].pivot(
        index="quarter", columns="cbes_sector", values="n_official").sort_index()
    allq = [q for q in piv.index if q >= "2021Q1"]
    rows = []
    starts = [("2021Q3 (shock onset)", "2021Q3"),
              ("2022Q2 (post-CIGA)", "2022Q2"),
              ("2022Q3 (post-publication)", "2022Q3")]
    ends = ["2023Q4", "2024Q4", "2025Q4"]
    for slab, s0 in starts:
        for e0 in ends:
            win = [q for q in allq if s0 <= q <= e0]
            pe, la = [], []
            for s in sectors:
                exp = piv.loc[BASE_Q, s].mean() * len(win)
                act = piv.loc[win, s].sum()
                if exp <= 0:
                    continue
                pe.append(excess_pct(act, exp))
                la.append(chart.set_index("cbes_sector").loc[s, "late_action_pp"])
            r, p = spearman(la, pe)
            rows.append([slab, e0, len(win), r, p])
            print(f"  start {slab:<26s} end {e0}: {len(win):2d} quarters  "
                  f"rho = {r:+.3f} (p={p:.2f})")
    t = pd.DataFrame(rows, columns=["window_start", "window_end", "n_quarters",
                                    "spearman_rho", "p_value"])
    t.round(4).to_csv(os.path.join(PROC, "redteam_window_grid.csv"), index=False)
    npos = int((t.spearman_rho > 0).sum())
    print(f"\n  positive in {npos} of {len(t)} window combinations")
    return t


# ===================================================================== main
def main():
    cb = pd.read_csv(os.path.join(PROC, "insolvency_cbes_sector_quarter.csv"))
    cb = cb[~cb["cbes_sector"].isin(DROP_CBES)]
    gp = pd.read_csv(os.path.join(PROC, "insolvency_group_quarter.csv"))
    chart = pd.read_csv(os.path.join(PROC, "cbes_chart44_sectoral.csv"))
    ex_cbes = pd.read_csv(os.path.join(PROC, "excess_by_cbes_sector.csv"))
    sec = pd.read_csv(os.path.join(PROC, "insolvency_section_quarter.csv"))
    inten = pd.read_csv(os.path.join(PROC, "energy_intensity_section.csv"))

    m = chart.merge(ex_cbes, on="cbes_sector")
    assert len(m) == 7

    sector_pretrend_baselines(cb, chart)

    variant_cols = ["pct_excess", "pct_excess_2022Q2on", "pct_excess_broad",
                    "pct_excess_broad_2022Q2on", "pct_excess_cvl_only",
                    "pct_excess_comp_2023on"]
    evidential_quantification(m, variant_cols)
    flagged_vs_rest(gp, chart)
    leave_one_out(m)
    mapping_perturbation(gp, chart)
    insolvency_rates(cb, gp, chart, sec, inten)
    exposure_weighted(m)
    window_grid(cb, chart)

    ck = pd.DataFrame(CHECKS, columns=["item", "source", "referee_value",
                                       "computed", "verdict"])
    ck.to_csv(os.path.join(PROC, "redteam_referee_checks.csv"), index=False)
    print("\n" + "=" * 78)
    print("REFEREE VALUE CHECKS")
    print("=" * 78)
    print(ck.to_string(index=False))
    n_dis = int((ck.verdict == "DISAGREE").sum())
    n_agr = int((ck.verdict == "AGREE").sum())
    print(f"\nAGREE {n_agr} | DISAGREE {n_dis} | "
          f"no referee value {int((ck.verdict=='no referee value').sum())}")


if __name__ == "__main__":
    main()
