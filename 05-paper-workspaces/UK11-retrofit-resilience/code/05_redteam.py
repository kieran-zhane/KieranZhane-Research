"""
UK-11 — step 5: post-red-team computations (G5).

Implements the computations required by the three referee reports and
ADJUDICATIONS.md A4. Nothing here is adopted from the referees on trust:
every number the referees assert is recomputed independently and flagged
as AGREE / DISAGREE against their stated expectation.

R1  = referee-1-ecological-economist.md
R2  = referee-2-econometrician.md
R3  = referee-3-editor.md

Sections:
  H. Region x year FE and attribute x year controls (R1 M1b, R2 M1b, R3 M2)
     — the decisive test of whether the headline survives.
  I. Threshold sensitivity p70/p75/p80 + always-treated characterisation
     (R2 M3, R3 M6).
  J. Definitional-channel accounting bound (R1 M3, R3 M5).
  K. Possessions: MDE, CS design, claim-type decomposition, COVID exclusion
     (R1 M2, R3 M4).
  L. Pre-trend composition by cohort (R2 M2).
  M. TWFE-implied dose vs CS profile (R2 M5).
  N. Cost side: ECO levy incidence from published scheme costs (R1 M5).

Writes data/processed/redteam_summary.json.
"""
import json
import os

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
PROC = os.path.join(HERE, "..", "data", "processed")
RAW = os.path.join(HERE, "..", "data", "raw")

panel = pd.read_csv(os.path.join(PROC, "analysis_panel.csv"))
res = {}
YEARS = list(range(2019, 2025))


def fit(formula, df):
    return smf.ols(formula, data=df).fit(
        cov_type="cluster", cov_kwds={"groups": df["la_code"]})


def n_fe_components(codes):
    """Number of connected components of the FE incidence graph.

    Rev 4 fix (round-2 R2 Minor 1). The absorbed-parameter count for a set
    of fixed-effect groupings is  sum(levels) - C , where C is the number of
    connected components of the graph whose vertices are FE levels (across
    all groupings) and whose edges join the levels an observation belongs
    to. The Rev 3 code used C = 1 unconditionally. That is right for
    LA + year (every LA appears in every year, so the graph is connected)
    but WRONG for LA + region x year: a region x year cell only ever
    connects authorities within its own region, so the graph splits into one
    component per region — nine, for England's nine government office
    regions. The result was an overcount of the absorbed parameters
    (349 instead of 341), an inflated dof correction, and SEs ~0.3% too
    large. Direction was conservative but the formula was wrong.

    Union-find over all FE levels, offsetting each grouping's codes into a
    disjoint block of vertex ids (Abowd-Creecy-Kramarz style).
    """
    offsets, total = [], 0
    for inv in codes:
        offsets.append(total)
        total += int(inv.max() + 1)
    parent = np.arange(total)

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for i in range(len(codes[0])):
        first = codes[0][i] + offsets[0]
        for j in range(1, len(codes)):
            union(first, codes[j][i] + offsets[j])
    return len({find(v) for v in range(total)})


def hdfe(df, y, xs, fes, cluster="la_code", tol=1e-10, maxit=2000):
    """OLS with high-dimensional fixed effects absorbed by alternating
    projections, cluster-robust SEs computed manually.

    Needed because LA FE (296) + region x year FE (54) exceeds the number
    of clusters (296): statsmodels' cluster vcov is then singular and
    returns NaN SEs. Absorbing the FE leaves k = len(xs) parameters, so the
    cluster-robust vcov is well-defined; the dof correction below counts
    the absorbed parameters explicitly, netting off the connected
    components of the FE incidence graph (see n_fe_components).

    Returns dict with coef/se/p/n/r2_within for each x in xs.
    """
    d = df.dropna(subset=[y] + xs + fes + [cluster]).copy()
    cols = [y] + xs
    M = d[cols].astype(float).to_numpy().copy()
    groups = [d[f].astype(str).to_numpy() for f in fes]
    codes = []
    for g in groups:
        _, inv = np.unique(g, return_inverse=True)
        codes.append(inv)
    # alternating projections (Frisch-Waugh-Lovell)
    for _ in range(maxit):
        M0 = M.copy()
        for inv in codes:
            n_lv = inv.max() + 1
            for j in range(M.shape[1]):
                sums = np.bincount(inv, weights=M[:, j], minlength=n_lv)
                cnts = np.bincount(inv, minlength=n_lv)
                M[:, j] -= (sums / cnts)[inv]
        if np.max(np.abs(M - M0)) < tol:
            break
    yv = M[:, 0]
    X = M[:, 1:]
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ (X.T @ yv)
    u = yv - X @ beta
    # absorbed parameter count = sum(levels) - (number of connected
    # components of the FE incidence graph). Rev 4: components are counted,
    # not assumed to be 1 (round-2 R2 Minor 1).
    n_comp = n_fe_components(codes)
    n_absorbed = sum(int(inv.max() + 1) for inv in codes) - n_comp
    N, k = X.shape
    K_total = k + n_absorbed
    cl = d[cluster].astype(str).to_numpy()
    _, cinv = np.unique(cl, return_inverse=True)
    G = cinv.max() + 1
    meat = np.zeros((k, k))
    for g in range(G):
        m = cinv == g
        Xg, ug = X[m], u[m]
        s = Xg.T @ ug
        meat += np.outer(s, s)
    c = (G / (G - 1)) * ((N - 1) / max(N - K_total, 1))
    V = XtX_inv @ meat @ XtX_inv * c
    se = np.sqrt(np.diag(V))
    tstat = beta / se
    pval = 2 * (1 - stats.t.cdf(np.abs(tstat), df=G - 1))
    tss = float(((yv - yv.mean()) ** 2).sum())
    out = {}
    for i, xn in enumerate(xs):
        out[xn] = {"coef": float(beta[i]), "se": float(se[i]),
                   "p": float(pval[i]), "n": int(N),
                   "r2_within": float(1 - (u ** 2).sum() / tss),
                   "n_clusters": int(G), "n_absorbed_params": int(n_absorbed),
                   "n_fe_components": int(n_comp)}
    return out


def rep(m, var, label, store=None):
    out = {"coef": float(m.params[var]), "se": float(m.bse[var]),
           "p": float(m.pvalues[var]), "n": int(m.nobs),
           "r2": float(m.rsquared)}
    (res if store is None else store)[label] = out
    print(f"  {label}: b={out['coef']:+.4f} (se {out['se']:.4f}, "
          f"p={out['p']:.4f}), N={out['n']}")
    return out


def flag(name, mine, theirs, tol, unit=""):
    """Compare an independently computed number to a referee's assertion."""
    ok = abs(mine - theirs) <= tol
    verdict = "AGREE" if ok else "DISAGREE"
    print(f"  [{verdict}] {name}: mine={mine:+.3f}{unit}, "
          f"referee={theirs:+.3f}{unit} (tol {tol})")
    res.setdefault("referee_crosschecks", {})[name] = {
        "computed": float(mine), "referee_stated": float(theirs),
        "verdict": verdict}
    return ok


# ==========================================================================
# H. THE DECISIVE TEST: region x year FE, attribute x year controls
# ==========================================================================
print("\n=== H. Region x year FE / attribute x year (R1 M1b, R2 M1b, R3 M2) ===")
lil = panel[(panel.year >= 2019) & (panel.year <= 2024)].copy()
lil = lil[lil.metric == "LILEE"]
lil["cum_eco_per1000_lag_c"] = lil["cum_eco_per1000_lag"] / 100
d = lil.dropna(subset=["fp_rate", "cum_eco_per1000_lag_c", "region",
                       "imd_avg_score", "fp_rate_2019"]).copy()

d["region_year"] = d["region"].astype(str) + "_" + d["year"].astype(str)
X = "cum_eco_per1000_lag_c"


def show(tag, out, note=""):
    o = out[X]
    res[tag] = o
    print(f"  {tag}: b={o['coef']:+.4f} (se {o['se']:.4f}, p={o['p']:.4f}), "
          f"N={o['n']}, absorbed={o['n_absorbed_params']} {note}")
    return o


# H1 validates the HDFE routine against the known statsmodels B1 estimate.
print("H1 baseline (LA + year FE) — must reproduce B1 = -1.7587 (se 0.3146):")
h1 = hdfe(d, "fp_rate", [X], ["la_code", "year"])
o1 = show("H1_twfe_baseline", h1)
sm1 = fit("fp_rate ~ cum_eco_per1000_lag_c + C(la_code) + C(year)", d)
print(f"    [validation] statsmodels b={sm1.params[X]:+.4f} "
      f"se={sm1.bse[X]:.4f} | hdfe b={o1['coef']:+.4f} se={o1['se']:.4f} "
      f"-> match={abs(sm1.params[X] - o1['coef']) < 1e-6}")
res["H1_hdfe_validates_against_statsmodels"] = bool(
    abs(sm1.params[X] - o1["coef"]) < 1e-6
    and abs(sm1.bse[X] - o1["se"]) < 1e-3)

print("H2 + region x year FE (absorbs the regional-total channel):")
o2 = show("H2_twfe_region_x_year",
          hdfe(d, "fp_rate", [X], ["la_code", "region_year"]))

print("H3 + IMD x year (attribute-composition channel):")
for y_ in sorted(d.year.unique())[1:]:
    d[f"imd_x_{y_}"] = d["imd_avg_score"] * (d["year"] == y_)
imd_x = [c for c in d.columns if c.startswith("imd_x_")]
o3 = show("H3_twfe_imd_x_year",
          hdfe(d, "fp_rate", [X] + imd_x, ["la_code", "year"]))

print("H4 + baseline-fp x year:")
for y_ in sorted(d.year.unique())[1:]:
    d[f"bfp_x_{y_}"] = d["fp_rate_2019"] * (d["year"] == y_)
bfp_x = [c for c in d.columns if c.startswith("bfp_x_")]
o4 = show("H4_twfe_basefp_x_year",
          hdfe(d, "fp_rate", [X] + bfp_x, ["la_code", "year"]))

print("H5 FULL: region x year FE + IMD x year + baseline-fp x year:")
o5 = show("H5_twfe_full",
          hdfe(d, "fp_rate", [X] + imd_x + bfp_x, ["la_code", "region_year"]))

b1, b5 = o1["coef"], o5["coef"]
res["H_survival"] = {
    "baseline_coef": float(b1), "region_year_coef": float(o2["coef"]),
    "full_coef": float(b5),
    "share_of_baseline_retained_region_year": float(o2["coef"] / b1),
    "share_of_baseline_retained_full": float(b5 / b1),
    "headline_survives_region_year_FE": bool(o2["p"] < 0.05
                                             and o2["coef"] < 0),
    "headline_survives_full": bool(o5["p"] < 0.05 and o5["coef"] < 0)}
print(f"  -> region x year retains {100 * o2['coef'] / b1:.1f}% of baseline "
      f"({b1:+.3f} -> {o2['coef']:+.3f}), p={o2['p']:.4f}")
print(f"  -> FULL model retains {100 * b5 / b1:.1f}% of baseline "
      f"({b1:+.3f} -> {b5:+.3f}), p={o5['p']:.4f}")
print(f"  -> HEADLINE SURVIVES region x year FE? "
      f"{res['H_survival']['headline_survives_region_year_FE']}")
print(f"  -> HEADLINE SURVIVES full controls? "
      f"{res['H_survival']['headline_survives_full']}")

# ==========================================================================
# I. CS estimator with threshold sensitivity + conditioning
# ==========================================================================
print("\n=== I. CS design: thresholds p70/p75/p80 (R2 M3, R3 M6) ===")
Y = lil.pivot_table(index="la_code", columns="year", values="fp_rate")
Fw = lil.pivot_table(index="la_code", columns="year",
                     values="eco_flow_per1000")
Y, Fw = Y.align(Fw, join="inner", axis=0)
meta = (panel[panel.year == 2021]
        .set_index("la_code")[["imd_avg_score", "region", "cum_eco_per1000",
                               "fp_rate"]]
        .reindex(Y.index))


def onset(Fwide, q):
    tau = float(np.nanquantile(Fwide.values.ravel(), q))
    g = pd.Series(0, index=Fwide.index)
    for la in Fwide.index:
        hits = [y for y in YEARS if Fwide.loc[la, y] >= tau]
        if hits:
            g[la] = min(hits)
    return tau, g


def cs_aggregates(Yw, G, resid=False):
    """Group-time ATTs vs never-treated; event-time aggregation.
    resid=True runs the outcome through LA-level conditioning first."""
    nev = Yw[G == 0]
    ev_num, ev_den, ev_units = {}, {}, {}
    post_vals, post_wts = [], []
    for g in sorted(x for x in G.unique() if x > 0):
        tr = Yw[G == g]
        if len(tr) == 0 or len(nev) == 0:
            continue
        for t in YEARS:
            if t >= g:
                base = g - 1
                if base not in Yw.columns:
                    continue
                att = (tr[t] - tr[base]).mean() - (nev[t] - nev[base]).mean()
            else:
                if t - 1 not in Yw.columns:
                    continue
                att = (tr[t] - tr[t - 1]).mean() - (nev[t] - nev[t - 1]).mean()
            e = t - g
            w = len(tr)
            ev_num[e] = ev_num.get(e, 0.0) + w * att
            ev_den[e] = ev_den.get(e, 0) + w
            ev_units.setdefault(e, []).append((int(g), int(t), int(w)))
            if t >= g:
                post_vals.append(att)
                post_wts.append(w)
    ev = {e: ev_num[e] / ev_den[e] for e in ev_num}
    overall = float(np.average(post_vals, weights=post_wts))
    return ev, overall, ev_units


def boot_cs(Yk, Gk, B=999, seed=11):
    rng = np.random.default_rng(seed)
    las = Yk.index.to_numpy()
    reps = []
    for _ in range(B):
        s = rng.choice(las, size=len(las), replace=True)
        try:
            evb, attb, _ = cs_aggregates(Yk.loc[s], Gk.loc[s])
        except Exception:  # noqa: BLE001
            continue
        reps.append((evb, attb))
    return reps


thresh_tab = {}
for q, name in [(0.70, "p70"), (0.75, "p75"), (0.80, "p80")]:
    tau, g = onset(Fw, q)
    keep = g != 2019
    Yk, Gk = Y[keep], g[keep]
    ev, att, _ = cs_aggregates(Yk, Gk)
    reps = boot_cs(Yk, Gk)
    se = float(np.std([a for _, a in reps], ddof=1))
    cohorts = {int(c): int((Gk == c).sum())
               for c in sorted(x for x in Gk.unique() if x > 0)}
    always = int((~keep).sum())
    thresh_tab[name] = {
        "threshold_per1000": tau, "overall_att": float(att), "boot_se": se,
        "p_normal": float(2 * (1 - stats.norm.cdf(abs(att / se)))),
        "cohorts": cohorts, "n_always_treated_excluded": always,
        "n_never_treated": int((Gk == 0).sum())}
    print(f"  {name} (tau={tau:.2f}): ATT={att:+.3f} (boot se {se:.3f}), "
          f"cohorts={cohorts}, always-excl={always}, never={int((Gk==0).sum())}")
res["I_threshold_sensitivity"] = thresh_tab

# independent verification of R2's asserted ATT values
flag("R2_M3_att_p70", thresh_tab["p70"]["overall_att"], -0.62, 0.05, " pp")
flag("R2_M3_att_p75", thresh_tab["p75"]["overall_att"], -0.76, 0.05, " pp")
flag("R2_M3_att_p80", thresh_tab["p80"]["overall_att"], -1.26, 0.05, " pp")
rng_att = [thresh_tab[k]["overall_att"] for k in thresh_tab]
res["I_headline_range"] = {"min": float(min(rng_att)),
                           "max": float(max(rng_att)),
                           "ratio_p80_over_p70": float(
                               thresh_tab["p80"]["overall_att"]
                               / thresh_tab["p70"]["overall_att"])}
print(f"  -> headline RANGE {min(rng_att):+.2f} to {max(rng_att):+.2f} pp; "
      f"p80/p70 ratio = {res['I_headline_range']['ratio_p80_over_p70']:.2f}x")

# --- estimand: who is excluded / covered (R2 M3, R3 M6) ---
tau75, g75 = onset(Fw, 0.75)
grp = pd.DataFrame({"g": g75}).join(meta)
grp["class"] = np.where(grp.g == 2019, "always_treated_excluded",
                        np.where(grp.g == 0, "never_treated", "treated_cohort"))
bal = grp.groupby("class").agg(
    n=("g", "size"), mean_imd=("imd_avg_score", "mean"),
    mean_fp2021=("fp_rate", "mean"),
    mean_cum_stock_dec2021=("cum_eco_per1000", "mean"))
res["I_balance_table"] = json.loads(bal.to_json(orient="index"))
print("\n  Covariate balance across CS groups (R2 M1c):")
print(bal.round(2).to_string())
flag("R2_M1_never_treated_mean_IMD",
     float(bal.loc["never_treated", "mean_imd"]), 15.9, 0.3)
flag("R2_M1_treated_mean_IMD",
     float(bal.loc["treated_cohort", "mean_imd"]), 22.2, 0.3)
flag("R2_M3_always_treated_mean_stock",
     float(bal.loc["always_treated_excluded", "mean_cum_stock_dec2021"]),
     223.5, 3.0)
flag("R2_M3_treated_cohort_mean_stock",
     float(bal.loc["treated_cohort", "mean_cum_stock_dec2021"]), 121.7, 3.0)

# TWFE weight check: which LAs actually drive the TWFE coefficient?
# The TWFE estimator's FWL weights come from residualising the regressor on
# the FULL FE set — LA *and* year. Rev 3 demeaned within LA only, which
# leaves the common national growth of the cumulative stock in the
# regressor and mis-splits the weights across classes (round-2 R2 MAJOR 5).
# Rev 4 partials out both FE by alternating projections, and reports the
# Rev 3 (within-LA-only) split alongside it as the superseded quantity.
dv = d.copy()
dv["x_dm_la_only"] = dv["cum_eco_per1000_lag_c"] - dv.groupby("la_code")[
    "cum_eco_per1000_lag_c"].transform("mean")


def twoway_resid(frame, col, fes=("la_code", "year"), tol=1e-12, maxit=5000):
    """Residual of `col` on the two-way FE set, by alternating projections."""
    v = frame[col].astype(float).to_numpy().copy()
    invs = [np.unique(frame[f].astype(str).to_numpy(), return_inverse=True)[1]
            for f in fes]
    for _ in range(maxit):
        v0 = v.copy()
        for inv in invs:
            n_lv = inv.max() + 1
            sums = np.bincount(inv, weights=v, minlength=n_lv)
            cnts = np.bincount(inv, minlength=n_lv)
            v -= (sums / cnts)[inv]
        if np.max(np.abs(v - v0)) < tol:
            break
    return v


dv["x_dm_twoway"] = twoway_resid(dv, "cum_eco_per1000_lag_c")
cls = grp["class"]
twfe_weights = {}
for tag, col in [("twoway_FWL", "x_dm_twoway"),
                 ("within_LA_only_SUPERSEDED", "x_dm_la_only")]:
    wt = dv.groupby("la_code")[col].apply(lambda s: float((s ** 2).sum()))
    wt = wt / wt.sum()
    w_by_class = wt.groupby(cls.reindex(wt.index)).sum()
    twfe_weights[tag] = {k: float(v) for k, v in w_by_class.items()}
    print(f"\n  TWFE weight by CS class — {tag} "
          f"(share of residual regressor variance):")
    print((100 * w_by_class).round(1).to_string())
res["I_twfe_weight_by_class"] = twfe_weights["twoway_FWL"]
res["I_twfe_weight_by_class_within_LA_only_superseded"] = twfe_weights[
    "within_LA_only_SUPERSEDED"]
res["I_twfe_weight_definition"] = (
    "Share of the TWFE regressor's residual variance after two-way "
    "(LA and year) FWL partialling. Rev 3 used within-LA demeaning only; "
    "that column is retained under "
    "I_twfe_weight_by_class_within_LA_only_superseded and is superseded.")
# independent verification of R2 MAJOR 5's asserted two-way split
_tw = twfe_weights["twoway_FWL"]
flag("R2_r2M5_twoway_weight_always_treated",
     100 * _tw["always_treated_excluded"], 72.0, 1.0, "%")
flag("R2_r2M5_twoway_weight_cohorts",
     100 * _tw["treated_cohort"], 9.0, 1.0, "%")
flag("R2_r2M5_twoway_weight_never_treated",
     100 * _tw["never_treated"], 19.0, 1.0, "%")

# --- CS conditional on region (R2 M1a): residualise outcome on region x year
print("\n  CS with region x year removed from the outcome (R2 M1a):")
lil_r = lil.dropna(subset=["fp_rate", "region"]).copy()
mres = smf.ols("fp_rate ~ C(region):C(year)", data=lil_r).fit()
lil_r["fp_resid"] = mres.resid
Yr = lil_r.pivot_table(index="la_code", columns="year", values="fp_resid")
Yr = Yr.reindex(Y.index).dropna()
gk = g75.reindex(Yr.index)
keep_r = gk != 2019
ev_r, att_r, _ = cs_aggregates(Yr[keep_r], gk[keep_r])
reps_r = boot_cs(Yr[keep_r], gk[keep_r])
se_r = float(np.std([a for _, a in reps_r], ddof=1))
res["I_cs_region_x_year_residualised"] = {
    "overall_att": float(att_r), "boot_se": se_r,
    "p_normal": float(2 * (1 - stats.norm.cdf(abs(att_r / se_r)))),
    "event_time": {str(e): float(v) for e, v in sorted(ev_r.items())}}
print(f"    ATT = {att_r:+.3f} (boot se {se_r:.3f}); "
      f"event-time: {{{', '.join(f'{e}: {v:+.2f}' for e, v in sorted(ev_r.items()))}}}")

# ==========================================================================
# L. Pre-trend composition by cohort (R2 M2)
# ==========================================================================
print("\n=== L. Pre-trend composition (R2 M2) ===")
keep75 = g75 != 2019
Yk75, Gk75 = Y[keep75], g75[keep75]
ev75, att75, units75 = cs_aggregates(Yk75, Gk75)
comp = {}
for e in sorted(units75):
    cells = units75[e]
    comp[str(e)] = {
        "cohorts": sorted({c for c, _, _ in cells}),
        "calendar_years": sorted({t for _, t, _ in cells}),
        "n_treated_LAs": int(sum(w for _, _, w in cells)),
        "att": float(ev75[e])}
    print(f"  e={e:+d}: cohorts {comp[str(e)]['cohorts']}, "
          f"calendar {comp[str(e)]['calendar_years']}, "
          f"n_treated={comp[str(e)]['n_treated_LAs']}, ATT={ev75[e]:+.3f}")
res["L_event_composition"] = comp
cohort_pre = {}
for g in sorted(x for x in Gk75.unique() if x > 0):
    pres = [e for e in sorted(units75)
            if e < 0 and any(c == g for c, _, _ in units75[e])]
    cohort_pre[int(g)] = {"n_LAs": int((Gk75 == g).sum()),
                          "pre_event_times_contributed": pres,
                          "contributes_any_placebo": bool(pres)}
    print(f"  cohort {g} (n={int((Gk75 == g).sum())}): "
          f"pre-placebos at {pres if pres else 'NONE'}")
res["L_cohort_pretrend_contribution"] = cohort_pre
c2020_zero = not cohort_pre[2020]["contributes_any_placebo"]
res["L_cohort2020_contributes_zero_placebos"] = bool(c2020_zero)
print(f"  [{'AGREE' if c2020_zero else 'DISAGREE'}] R2 M2: cohort 2020 "
      f"({cohort_pre[2020]['n_LAs']} LAs) contributes "
      f"{'ZERO' if c2020_zero else 'some'} pre-onset placebos")
e4 = comp.get("4", {})
res["L_e4_single_cohort"] = {"cohorts": e4.get("cohorts"),
                             "n_treated_LAs": e4.get("n_treated_LAs")}
# power of the pre-test: MDE on the joint Wald at 80% power
reps75 = boot_cs(Yk75, Gk75)
pre_es = [e for e in sorted(ev75) if e < 0]
aligned = [[ev[e] for e in pre_es] for ev, _ in reps75
           if all(e in ev for e in pre_es)]
Vpre = np.cov(np.array(aligned).T)
pre_vec = np.array([ev75[e] for e in pre_es])
wald = float(pre_vec @ np.linalg.solve(Vpre, pre_vec))
p_pre = float(1 - stats.chi2.cdf(wald, df=len(pre_es)))
# per-event-time MDE (80% power, 5% two-sided) from bootstrap SEs
pre_se = {e: float(np.std([ev[e] for ev, _ in reps75 if e in ev], ddof=1))
          for e in pre_es}
pre_mde = {str(e): 2.80 * s for e, s in pre_se.items()}
res["L_pretrend_test"] = {
    "wald": wald, "df": len(pre_es), "p": p_pre,
    "per_event_se": {str(e): s for e, s in pre_se.items()},
    "per_event_mde_80pct_power": pre_mde,
    "n_LAs_behind_each_pre_e": {str(e): comp[str(e)]["n_treated_LAs"]
                                for e in pre_es}}
print(f"  joint Wald = {wald:.2f} (df {len(pre_es)}), p = {p_pre:.3f}")
print(f"  per-event pre-trend MDE (80% power): "
      f"{ {k: round(v, 2) for k, v in pre_mde.items()} }")
print(f"  -> the pre-test can only detect pre-trends larger than "
      f"{min(pre_mde.values()):.2f}-{max(pre_mde.values()):.2f} pp; the "
      f"overall ATT is {att75:+.2f} pp")

# ==========================================================================
# M. TWFE-implied dose vs CS profile (R2 M5)
# ==========================================================================
print("\n=== M. TWFE-implied dose vs CS event profile (R2 M5) ===")
S = lil.pivot_table(index="la_code", columns="year", values="cum_eco_per1000")
S = S.reindex(Yk75.index)
b_twfe = float(o1["coef"]) / 100  # per measure/1,000 hh (baseline TWFE)
nev_idx = Gk75[Gk75 == 0].index
rows = {}
for e in [0, 1, 2, 3, 4]:
    num, den = 0.0, 0
    for g in sorted(x for x in Gk75.unique() if x > 0):
        t = g + e
        if t not in S.columns or (g - 1) not in S.columns:
            continue
        tr_idx = Gk75[Gk75 == g].index
        d_tr = (S.loc[tr_idx, t] - S.loc[tr_idx, g - 1]).mean()
        d_nv = (S.loc[nev_idx, t] - S.loc[nev_idx, g - 1]).mean()
        num += len(tr_idx) * (d_tr - d_nv)
        den += len(tr_idx)
    if den:
        extra = num / den
        rows[e] = {"extra_stock_per1000": float(extra),
                   "twfe_implied_att": float(b_twfe * extra),
                   "cs_att": float(ev75[e]),
                   "ratio_cs_over_twfe": float(ev75[e] / (b_twfe * extra))}
        print(f"  e={e}: extra stock {extra:6.2f}/1,000hh -> "
              f"TWFE-implied {b_twfe * extra:+.2f} pp vs CS {ev75[e]:+.2f} pp "
              f"(ratio {rows[e]['ratio_cs_over_twfe']:.2f}x)")
res["M_implied_dose"] = {str(k): v for k, v in rows.items()}
for e, exp in [(0, -0.19), (1, -0.40), (2, -0.46), (3, -0.61), (4, -0.89)]:
    if e in rows:
        flag(f"R2_M5_twfe_implied_e{e}", rows[e]["twfe_implied_att"], exp,
             0.06, " pp")

# ==========================================================================
# J. Definitional-channel accounting bound (R1 M3, R3 M5)
# ==========================================================================
print("\n=== J. Definitional-channel calibration (R1 M3, R3 M5) ===")
# Input 1: measures per treated household, from HEE T1.4 (measures) and
# T1.6 (households receiving measures), England row, ECO column.
hee = os.path.join(RAW, "hee_detailed_tables_2025ed_mar2026.xlsx")


def england_row_value(sheet, col_predicate):
    raw = pd.read_excel(hee, sheet_name=sheet, header=None)
    hdr = None
    for i in range(min(len(raw), 15)):
        vals = [str(v) for v in raw.iloc[i] if pd.notna(v)]
        if any("area code" in v.lower() for v in vals):
            hdr = i
            break
    if hdr is None:
        raise ValueError(f"{sheet}: header row not found")
    df = raw.iloc[hdr + 1:].copy()
    df.columns = [str(c) for c in raw.iloc[hdr]]
    eng = df[df.iloc[:, 0].astype(str).str.strip() == "E92000001"]
    cols = [c for c in df.columns if col_predicate(str(c))]
    if not cols:
        raise ValueError(f"{sheet}: no column matched among "
                         f"{[str(c)[:60] for c in df.columns]}")
    return float(pd.to_numeric(
        eng[cols[0]].astype(str).str.replace(",", ""), errors="coerce").iloc[0])


eco_measures_eng = england_row_value(
    "T1.4", lambda c: "Energy Company Obligation (ECO) measures installed" == c)
eco_households_eng = england_row_value(
    "T1.6", lambda c: "receipt of energy company obligation" in c.lower()
    and "%" not in c and "per 1,000" not in c.lower())
mpr = eco_measures_eng / eco_households_eng
print(f"  ECO measures (England, to Dec 2025): {eco_measures_eng:,.0f}")
print(f"  ECO households (England, to Dec 2025): {eco_households_eng:,.0f}")
print(f"  -> measures per treated household m = {mpr:.3f} "
      f"(computed, not assumed)")

res["J_inputs"] = {"eco_measures_england_dec2025": eco_measures_eng,
                   "eco_households_england_dec2025": eco_households_eng,
                   "measures_per_treated_household": mpr,
                   "measures_per_household_source": "HEE 2025 ed T1.4 / T1.6, "
                                                    "England rows"}
flag("R1_M3_measures_per_treated_home", mpr, 1.4, 0.3)

# Input 2: share of treated sub-C dwellings crossing to Band C or better.
# IMPORTANT (computed finding): HEE T4.4 publishes pre/post EPC band
# matrices for the Exchequer-funded schemes ONLY (LAD Phases 1-3, HUG
# Phases 1-2, SHDF Waves 1-2.2). There is NO ECO band matrix in the 2024 or
# 2025 editions. The ECO-specific band-crossing share is therefore NOT
# published; the grant-scheme matrices are used as a labelled ANALOGUE and
# the calibration is presented as a grid over s.
t44 = pd.read_excel(hee, sheet_name="T4.4", header=None)
subtables = [(i, str(t44.iloc[i, 0])) for i in range(len(t44))
             if pd.notna(t44.iloc[i, 0]) and str(t44.iloc[i, 0]).startswith("T4.4")]
res["J_t44_subtables_published"] = [t for _, t in subtables]
res["J_eco_band_matrix_published"] = any(
    "eco" in t.lower() for _, t in subtables)
print(f"  T4.4 sub-tables published: {[t.split(':')[0] for _, t in subtables]}")
print(f"  ECO band matrix published in T4.4? "
      f"{res['J_eco_band_matrix_published']}  <-- key data gap")

BANDS = list("ABCDEFG")


def parse_band_block(raw, start, end):
    """Parse one pre/post band matrix block; returns {pre: {post: n}}."""
    hdr = None
    for i in range(start, min(end, len(raw))):
        vals = [str(v).strip() for v in raw.iloc[i] if pd.notna(v)]
        if sum(v in BANDS for v in vals) >= 4:
            hdr = i
            break
    if hdr is None:
        return None
    cols = {str(v).strip(): j for j, v in enumerate(raw.iloc[hdr])
            if pd.notna(v) and str(v).strip() in BANDS}
    out = {}
    for i in range(hdr + 1, min(end, len(raw))):
        lab = str(raw.iloc[i, 0]).strip() if pd.notna(raw.iloc[i, 0]) else ""
        if lab in BANDS:
            out[lab] = {b: pd.to_numeric(str(raw.iloc[i, j]).replace(",", ""),
                                         errors="coerce")
                        for b, j in cols.items()}
    return out or None


pooled = {}
per_scheme = {}
for idx, (row, title) in enumerate(subtables):
    end = subtables[idx + 1][0] if idx + 1 < len(subtables) else len(t44)
    blk = parse_band_block(t44, row, end)
    if not blk:
        continue
    sub = {k: r for k, r in blk.items() if k in ("D", "E", "F", "G")}
    tot = np.nansum([[v for v in r.values()] for r in sub.values()])
    crossed = np.nansum([[v for b, v in r.items() if b in ("A", "B", "C")]
                         for r in sub.values()])
    if tot > 0:
        per_scheme[title.split(":")[0]] = {
            "n_subC_dwellings": float(tot),
            "share_crossing_to_C_plus": float(crossed / tot)}
        print(f"    {title.split(':')[0]}: n={tot:,.0f} sub-C dwellings, "
              f"s={crossed / tot:.3f}")
    for pre, r in blk.items():
        for post, v in r.items():
            if pd.notna(v):
                pooled[(pre, post)] = pooled.get((pre, post), 0.0) + float(v)

sub_tot = sum(v for (pre, _), v in pooled.items() if pre in ("D", "E", "F", "G"))
sub_cross = sum(v for (pre, post), v in pooled.items()
                if pre in ("D", "E", "F", "G") and post in ("A", "B", "C"))
s_analogue = sub_cross / sub_tot if sub_tot else None
res["J_inputs"]["grant_scheme_analogue"] = {
    "per_scheme": per_scheme,
    "pooled_n_subC_dwellings": float(sub_tot),
    "pooled_share_crossing_to_C_plus": float(s_analogue),
    "caveat": "LAD/HUG/SHDF only — ECO band matrix is not published; "
              "used as a labelled analogue for s, not as an ECO figure."}
print(f"  Pooled grant-scheme analogue: {sub_tot:,.0f} sub-C dwellings, "
      f"s_analogue = {s_analogue:.3f} (NOT an ECO figure)")
s_subc = s_analogue

# The bound: per 100 measures/1,000 households,
#   treated homes/1,000 hh   h = 100 / m
#   mechanical LILEE exits   = h * s * f   (f = share of treated households
#                                            LILEE-counted pre-treatment)
# expressed in pp of the LA fuel-poverty rate (per 1,000 hh -> /10).
h_treated = 100.0 / mpr
print(f"  100 measures/1,000 hh treats h = {h_treated:.1f} homes per "
      f"1,000 households ({h_treated / 10:.2f}% of stock)")
res["J_treated_homes_per_100_measures_per1000hh"] = float(h_treated)

f_grid = [0.5, 0.7, 0.9]
s_grid = ([round(s_subc, 3)] if s_subc else []) + [0.3, 0.4, 0.5]
band = {}
for s in s_grid:
    for f in f_grid:
        pp = h_treated * s * f / 10.0
        band[f"s={s}_f={f}"] = float(pp)
        print(f"    s={s:.3f}, f={f:.1f} -> mechanical exits = "
              f"{pp:.2f} pp per 100 measures/1,000 hh")
res["J_reclassification_band_pp"] = band
lo, hi = min(band.values()), max(band.values())
res["J_band_summary"] = {"min_pp": lo, "max_pp": hi,
                         "headline_twfe_pp": float(b1),
                         "headline_inside_band": bool(lo <= abs(b1) <= hi)}
print(f"  -> PURE-RECLASSIFICATION BAND: {lo:.2f} to {hi:.2f} pp per 100 "
      f"measures/1,000 hh")
print(f"  -> headline TWFE = {abs(b1):.2f} pp; inside band? "
      f"{res['J_band_summary']['headline_inside_band']}")
flag("R1_M3_band_low", lo, 1.0, 0.6, " pp")
flag("R1_M3_band_high", hi, 3.0, 1.2, " pp")
# R3's exits-per-measure framing
exits_per_measure = abs(b1) * 10 / 100  # pp per 100 measures -> exits/measure
res["J_exits_per_measure_implied"] = float(exits_per_measure)
print(f"  R3 M5 framing: headline implies {exits_per_measure:.3f} LILEE "
      f"exits per measure")
flag("R3_M5_exits_per_measure", exits_per_measure, 0.18, 0.02)

# ==========================================================================
# K. Possessions: MDE, CS design, decomposition, COVID exclusion
# ==========================================================================
print("\n=== K. Possessions (R1 M2, R3 M4) ===")
pos = panel[(panel.year >= 2019) & (panel.year <= 2025)].copy()
pos["cum_eco_per1000_lag_c"] = pos["cum_eco_per1000_lag"] / 100
K = {}

outcomes = [("landlord_claims_per1000", "landlord_all"),
            ("arrears_landlord_per1000", "landlord_arrears_only"),
            ("accel_claims_per1000", "landlord_accelerated_s21"),
            ("mortgage_claims_per1000", "mortgage")]
print("\n  K1. TWFE by outcome + MDE (80% power, 5% two-sided):")
for var, lab in outcomes:
    dd = pos.dropna(subset=[var, "cum_eco_per1000_lag_c"])
    m = fit(f"{var} ~ cum_eco_per1000_lag_c + C(la_code) + C(year)", dd)
    o = rep(m, "cum_eco_per1000_lag_c", f"K1_{lab}", store=K)
    mde = 2.80 * o["se"]
    o["mde_80pct_power"] = float(mde)
    o["outcome_mean"] = float(dd[var].mean())
    o["outcome_sd"] = float(dd[var].std())
    o["mde_as_pct_of_mean"] = float(100 * mde / dd[var].mean())
    o["ci95"] = [float(o["coef"] - 1.96 * o["se"]),
                 float(o["coef"] + 1.96 * o["se"])]
    print(f"       mean={o['outcome_mean']:.2f}/1,000hh, MDE={mde:.3f} "
          f"({o['mde_as_pct_of_mean']:.1f}% of mean), "
          f"95% CI [{o['ci95'][0]:+.3f}, {o['ci95'][1]:+.3f}]")

# Dilution arithmetic (R1 M2): what household-level effect would the area
# MDE require, given only h/1,000 households are treated?
share_treated = h_treated / 1000.0
print(f"\n  K2. Dilution: 100 measures/1,000 hh treats {share_treated:.3%} "
      f"of the stock")
for var, lab in outcomes:
    o = K[f"K1_{lab}"]
    implied = o["mde_80pct_power"] / share_treated
    o["implied_required_fall_among_treated_per1000"] = float(implied)
    o["implied_required_fall_vs_baseline_pct"] = float(
        100 * implied / o["outcome_mean"])
    print(f"    {lab}: area MDE {o['mde_80pct_power']:.3f}/1,000 hh requires "
          f"treated-household claims to fall by {implied:.2f}/1,000 "
          f"= {100 * implied / o['outcome_mean']:.0f}% of the "
          f"{o['outcome_mean']:.2f}/1,000 baseline")
ll = K["K1_landlord_all"]
res["K_landlord_mde_exceeds_elimination"] = bool(
    ll["implied_required_fall_vs_baseline_pct"] > 100)
print(f"  -> R1 M2 claim: design cannot detect COMPLETE elimination of "
      f"possession risk among treated households? "
      f"{res['K_landlord_mde_exceeds_elimination']} "
      f"(requires {ll['implied_required_fall_vs_baseline_pct']:.0f}% > 100%)")
flag("R1_M2_landlord_MDE", ll["mde_80pct_power"], 0.41, 0.06, " claims/1000")
flag("R1_M2_landlord_baseline_mean", ll["outcome_mean"], 5.0, 1.5,
     " claims/1000")

# K3. COVID moratorium exclusion (R1 M2b)
print("\n  K3. Excluding the 2020-21 possession moratorium:")
pos_nc = pos[~pos.year.isin([2020, 2021])]
for var, lab in outcomes:
    dd = pos_nc.dropna(subset=[var, "cum_eco_per1000_lag_c"])
    m = fit(f"{var} ~ cum_eco_per1000_lag_c + C(la_code) + C(year)", dd)
    rep(m, "cum_eco_per1000_lag_c", f"K3_{lab}_ex_covid", store=K)

# K4. Region x year FE on possessions (HDFE — cluster count < params)
print("\n  K4. Possessions with region x year FE:")
pos["region_year"] = pos["region"].astype(str) + "_" + pos["year"].astype(str)
for var, lab in outcomes:
    dd = pos.dropna(subset=[var, "cum_eco_per1000_lag_c", "region"])
    out = hdfe(dd, var, ["cum_eco_per1000_lag_c"], ["la_code", "region_year"])
    o = out["cum_eco_per1000_lag_c"]
    K[f"K4_{lab}_region_x_year"] = o
    print(f"  K4_{lab}_region_x_year: b={o['coef']:+.4f} (se {o['se']:.4f}, "
          f"p={o['p']:.4f}), N={o['n']}")

# K6. The SAME control battery that was applied to the metric outcome,
# applied to the possessions outcomes. The claim-type decomposition (K1)
# produced a significant negative arrears coefficient and a significant
# positive accelerated (s.21) coefficient that cancel in the pooled series;
# both must face the H5 battery before either is reported as a finding.
print("\n  K6. Claim-type results under the full H5 control battery:")
posf = pos.dropna(subset=["region", "imd_avg_score", "fp_rate_2019"]).copy()
for y_ in sorted(posf.year.unique())[1:]:
    posf[f"imd_x_{y_}"] = posf["imd_avg_score"] * (posf["year"] == y_)
    posf[f"bfp_x_{y_}"] = posf["fp_rate_2019"] * (posf["year"] == y_)
ix = [c for c in posf.columns if c.startswith("imd_x_")]
bx = [c for c in posf.columns if c.startswith("bfp_x_")]
for var, lab in outcomes:
    dd = posf.dropna(subset=[var, "cum_eco_per1000_lag_c"])
    out = hdfe(dd, var, ["cum_eco_per1000_lag_c"] + ix + bx,
               ["la_code", "region_year"])
    o = out["cum_eco_per1000_lag_c"]
    K[f"K6_{lab}_full_battery"] = o
    base = K[f"K1_{lab}"]["coef"]
    print(f"  K6_{lab}_full: b={o['coef']:+.4f} (se {o['se']:.4f}, "
          f"p={o['p']:.4f}) [K1 was {base:+.4f}]")
# Rev 4 (ADJUDICATIONS A6): the Rev 3 flag was named
# `K_arrears_survives_full_battery`. It was TRUE-but-PARTIAL: it described
# the arrears margin only, and the manuscript then generalised one margin's
# collapse to the whole table — while two OTHER margins survived the same
# battery with positive signs. A boolean summary flag must name its scope,
# and a "fragile"/"null" label must be applied per-margin, never per-table.
# The flag is therefore renamed to name its scope, and every margin gets its
# own explicit verdict.
res["K_arrears_ONLY_margin_survives_full_battery_negative"] = bool(
    K["K6_landlord_arrears_only_full_battery"]["p"] < 0.05
    and K["K6_landlord_arrears_only_full_battery"]["coef"] < 0)
res["K_full_battery_verdict_by_margin"] = {}
for _var, _lab in outcomes:
    _o = K[f"K6_{_lab}_full_battery"]
    _sig = _o["p"] < 0.05
    res["K_full_battery_verdict_by_margin"][_lab] = {
        "coef": _o["coef"], "p": _o["p"],
        "significant_at_5pct": bool(_sig),
        "sign": "positive" if _o["coef"] > 0 else "negative",
        "verdict": ("survives_positive" if _sig and _o["coef"] > 0 else
                    "survives_negative" if _sig else "collapses")}
res["K_scope_note"] = (
    "Rev 3 exported `K_arrears_survives_full_battery=False`. True of the "
    "arrears margin; FALSE of the table — landlord_all and "
    "landlord_accelerated_s21 both survive the battery with positive "
    "coefficients. The flag is renamed to name its scope and per-margin "
    "verdicts are exported. See K_full_battery_verdict_by_margin and "
    "section P (feasibility ceiling + tenure channel) in 06_round2.py.")
print("\n  Per-margin full-battery verdicts (Rev 4 — flag scope named):")
for _lab, _v in res["K_full_battery_verdict_by_margin"].items():
    print(f"    {_lab}: b={_v['coef']:+.4f} (p={_v['p']:.4f}) "
          f"-> {_v['verdict']}")
print(f"  -> arrears margin ONLY, survives full battery negative? "
      f"{res['K_arrears_ONLY_margin_survives_full_battery_negative']}")

# K5. CS-style design on possessions (R3 M4.3)
print("\n  CS-style onset design on possessions (R3 M4.3):")
POS_YEARS = list(range(2019, 2026))


def cs_generic(Yw, G, years):
    nev = Yw[G == 0]
    pv, pw = [], []
    ev_n, ev_d = {}, {}
    for g in sorted(x for x in G.unique() if x > 0):
        tr = Yw[G == g]
        if len(tr) == 0 or len(nev) == 0:
            continue
        for t in years:
            if t >= g:
                base = g - 1
                if base not in Yw.columns:
                    continue
                att = (tr[t] - tr[base]).mean() - (nev[t] - nev[base]).mean()
                pv.append(att)
                pw.append(len(tr))
                e = t - g
                ev_n[e] = ev_n.get(e, 0.0) + len(tr) * att
                ev_d[e] = ev_d.get(e, 0) + len(tr)
    return ({e: ev_n[e] / ev_d[e] for e in ev_n},
            float(np.average(pv, weights=pw)))


for var, lab in [("landlord_claims_per1000", "landlord_all"),
                 ("arrears_landlord_per1000", "landlord_arrears_only"),
                 ("mortgage_claims_per1000", "mortgage")]:
    Yp = pos.pivot_table(index="la_code", columns="year", values=var)
    Yp = Yp.reindex(Y.index).dropna()
    gp = g75.reindex(Yp.index)
    kp = gp != 2019
    _, attp = cs_generic(Yp[kp], gp[kp], POS_YEARS)
    rng2 = np.random.default_rng(11)
    lasp = Yp[kp].index.to_numpy()
    bb = []
    for _ in range(999):
        s = rng2.choice(lasp, size=len(lasp), replace=True)
        try:
            _, a = cs_generic(Yp[kp].loc[s], gp[kp].loc[s], POS_YEARS)
            bb.append(a)
        except Exception:  # noqa: BLE001
            continue
    sep = float(np.std(bb, ddof=1))
    K[f"K5_cs_{lab}"] = {
        "overall_att": float(attp), "boot_se": sep,
        "p_normal": float(2 * (1 - stats.norm.cdf(abs(attp / sep)))),
        "mde_80pct_power": float(2.80 * sep)}
    print(f"    {lab}: CS ATT = {attp:+.4f} (boot se {sep:.4f}, "
          f"p={K[f'K5_cs_{lab}']['p_normal']:.3f}), "
          f"MDE={2.80 * sep:.3f}/1,000 hh")
res["K_possessions"] = K

# ==========================================================================
# N. Cost side: ECO levy incidence (R1 M5)
# ==========================================================================
print("\n=== N. Cost side: ECO levy incidence (R1 M5) ===")
# Published supplier-reported ECO costs, HEE T5.1 (GB scheme totals).
# ECO is a supplier obligation recovered through energy bills, so these
# costs are the levy borne by GB bill-payers.
t51 = pd.read_excel(hee, sheet_name="T5.1", header=None)
hdr = None
for i in range(min(len(t51), 15)):
    vals = [str(v) for v in t51.iloc[i] if pd.notna(v)]
    if any("installation year" in v.lower() for v in vals):
        hdr = i
        break
cols = {str(v).replace("\n", " ").strip(): j
        for j, v in enumerate(t51.iloc[hdr]) if pd.notna(v)}
tot_col = [j for c, j in cols.items()
           if "total delivery and administrative" in c.lower()][0]
costs = {}
for i in range(hdr + 1, len(t51)):
    lab = str(t51.iloc[i, 0]).strip() if pd.notna(t51.iloc[i, 0]) else ""
    yr = lab.split(" ")[0]
    if yr.isdigit():
        v = pd.to_numeric(str(t51.iloc[i, tot_col]).replace(",", ""),
                          errors="coerce")
        if pd.notna(v):
            costs[int(yr)] = float(v)
    elif lab.lower().startswith("total costs"):
        v = pd.to_numeric(str(t51.iloc[i, tot_col]).replace(",", ""),
                          errors="coerce")
        cum_total = float(v)
# GB households (denominator for a GB-wide bill levy), HEE T1.4 GB row
gb_hh = england_row_value.__wrapped__ if False else None
raw14 = pd.read_excel(hee, sheet_name="T1.4", header=None)
h14 = next(i for i in range(15)
           if any("area code" in str(v).lower() for v in raw14.iloc[i]
                  if pd.notna(v)))
df14 = raw14.iloc[h14 + 1:].copy()
df14.columns = [str(c) for c in raw14.iloc[h14]]
gb_row = df14[df14.iloc[:, 0].astype(str).str.strip() == "K03000001"]
hh_col = [c for c in df14.columns if "usual resident" in c.lower()][0]
gb_hh = float(pd.to_numeric(gb_row[hh_col].astype(str).str.replace(",", ""),
                            errors="coerce").iloc[0])
print(f"  GB households (HEE T1.4, K03000001): {gb_hh:,.0f}")
print(f"  ECO delivery+admin costs by installation year (GB, supplier-"
      f"reported):")
levy = {}
for y in sorted(costs):
    per_hh = costs[y] / gb_hh
    levy[y] = {"total_cost_gbp": costs[y], "per_household_gbp": per_hh}
    if y >= 2019:
        print(f"    {y}: GBP {costs[y] / 1e9:.3f}bn -> GBP {per_hh:.2f} "
              f"per GB household-year")
res["N_levy"] = {
    "gb_households": gb_hh,
    "cumulative_total_cost_gbp": cum_total,
    "by_year": levy,
    "source": "HEE 2025 ed T5.1 (supplier-reported ECO delivery + "
              "administrative costs), GB households from T1.4 K03000001",
    "note": "ECO is a supplier obligation recovered through energy bills; "
            "per-household figures are the mean levy burden across GB "
            "households, NOT an incidence estimate by income decile "
            "(that requires consumption-by-decile data — see BLOCKERS)."}
recent = [levy[y]["per_household_gbp"] for y in (2023, 2024, 2025) if y in levy]
res["N_levy"]["recent_mean_per_household_gbp"] = float(np.mean(recent))
print(f"  -> mean 2023-25 ECO levy: GBP "
      f"{np.mean(recent):.2f} per GB household-year")
print(f"  -> cumulative ECO cost 2013-2025: GBP {cum_total / 1e9:.2f}bn")
flag("R1_M5_levy_per_household_per_year",
     res["N_levy"]["recent_mean_per_household_gbp"], 37.5, 7.5, " GBP")
flag("R1_M5_annual_programme_cost_gbp_bn",
     float(np.mean([costs[y] for y in (2023, 2024, 2025) if y in costs]) / 1e9),
     1.0, 0.3, " bn")

# What the levy does to the LILEE income arm, in the paper's own units:
# the levy is a bill increase; LILEE's income test is net of housing and
# modelled fuel costs, so a levy raises modelled required fuel spend.
res["N_levy"]["interpretation"] = (
    "ECO's own cost, spread evenly, is roughly the same order of magnitude "
    "per household-year as the annual bill saving DESNZ attributes to a "
    "typical ECO measure package for the minority who receive one; the levy "
    "falls on all bill-payers including sub-Band-C low-income households "
    "who never receive a measure. The net distributional effect is the "
    "delivery gradient MINUS the levy incidence, and the paper's data "
    "cannot sign it.")

with open(os.path.join(PROC, "redteam_summary.json"), "w") as f:
    json.dump(res, f, indent=2, default=str)
print("\nSaved redteam_summary.json")
