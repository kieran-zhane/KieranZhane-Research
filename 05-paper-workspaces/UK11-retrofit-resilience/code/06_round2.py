"""
UK-11 — step 6: post-ROUND-2 computations (Rev 4).

Implements ADJUDICATIONS.md §A6 and §A7, which ratify the round-2 referee
reports (manuscript/red-team/round2-referee-{1,2,3}-*.md).

Nothing here is adopted from the referees on trust. Round-2 R2 ran an
adversarial Monte Carlo, a pairs-cluster bootstrap, a clean-controls
specification and a two-way FWL weight decomposition, and asserted specific
values. Every one is RE-IMPLEMENTED independently here and flagged
AGREE / DISAGREE against their stated expectation. The null is defended to
the same standard the paper applies to an effect.

R1  = round2-referee-1-ecological-economist.md
R2  = round2-referee-2-econometrician.md

Sections:
  O. The clean-controls headline (A7.1).  Baseline fuel poverty is
     TREATMENT-EXPOSED (55.3% of the Dec-2025 stock predates the 2019
     "baseline"), so bfp x year is a bad control. Estimate the specification
     the Rev 3 battery skipped: region x year FE + IMD x year only, both
     pre-determined. This becomes the headline null.
  Q. Variance-retained diagnostic (A7.1): the battery absorbs 43.3% of
     within-(LA,year) treatment variance and leaves 56.7%; the treatment SE
     FALLS. Evidence the null is not a no-variation artefact.
  R. Adversarial Monte Carlo on the real treatment paths (A7.1): would a
     true effect of the headline's magnitude survive the battery?
  S. The band-EXCLUSION result (A7.3): pairs-cluster bootstrap of the
     full-battery and clean-spec coefficients against the reclassification
     band's floor.
  P. The buried positives (A6): dilution feasibility ceiling + the tenure
     channel (private-rented share x year), which the battery omits.
  T. Re-based dilution arithmetic (A7.6): the 245% figure assumes treated
     households have the all-tenure population-average claim rate, which the
     paper's own targeting result contradicts.
  U. Static-predictor claim across ALL SIX panel editions (round-2 R1
     MAJOR 8), not just the 2026 edition.
  V. Levy incidence by income decile from published ONS decile tables
     (round-2 R1 MAJOR 6) — the computation Rev 3 declined to make.

Writes data/processed/round2_summary.json.
"""
import json
import os
import re

import numpy as np
import pandas as pd
from pypdf import PdfReader
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
PROC = os.path.join(HERE, "..", "data", "processed")
RAW = os.path.join(HERE, "..", "data", "raw")

# NOTE on the estimator. `hdfe()` below is an INDEPENDENT re-implementation,
# deliberately not imported from 05_redteam.py. The Rev 4 clean-controls
# headline is estimated by code that does not share a line with the routine
# that produced Rev 3, so agreement between them is a check rather than a
# tautology. Both carry the same connected-component dof correction, and the
# two implementations agree to machine precision on the shared
# specifications (H2, H5) — see the Rev 4 note in RESULTS.md Section H.

panel = pd.read_csv(os.path.join(PROC, "analysis_panel.csv"))
# Rev 3 outputs. Sections R, S, P and T build on quantities already computed
# and stored there (the reclassification band, the treated-homes rate, the
# possession MDEs, the levy) rather than recomputing them inconsistently.
with open(os.path.join(PROC, "redteam_summary.json")) as _f:
    rt = json.load(_f)
res = {}
YEARS = list(range(2019, 2025))
X = "cum_eco_per1000_lag_c"


# ==========================================================================
# Estimator (independent re-implementation; mirrors 05_redteam.hdfe with the
# Rev 4 connected-component dof correction).
# ==========================================================================
def n_fe_components(codes):
    """Connected components of the FE incidence graph (union-find)."""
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

    for i in range(len(codes[0])):
        first = codes[0][i] + offsets[0]
        for j in range(1, len(codes)):
            ra, rb = find(first), find(codes[j][i] + offsets[j])
            if ra != rb:
                parent[rb] = ra
    return len({find(v) for v in range(total)})


def _codes(d, fes):
    return [np.unique(d[f].astype(str).to_numpy(), return_inverse=True)[1]
            for f in fes]


def _absorb(M, codes, tol=1e-10, maxit=2000):
    for _ in range(maxit):
        M0 = M.copy()
        for inv in codes:
            n_lv = inv.max() + 1
            cnts = np.bincount(inv, minlength=n_lv)
            for j in range(M.shape[1]):
                sums = np.bincount(inv, weights=M[:, j], minlength=n_lv)
                M[:, j] -= (sums / cnts)[inv]
        if np.max(np.abs(M - M0)) < tol:
            break
    return M


def hdfe(df, y, xs, fes, cluster="la_code"):
    """OLS with absorbed HDFE + manual cluster-robust vcov."""
    d = df.dropna(subset=[y] + xs + list(fes) + [cluster]).copy()
    M = d[[y] + xs].astype(float).to_numpy().copy()
    codes = _codes(d, fes)
    M = _absorb(M, codes)
    yv, Xm = M[:, 0], M[:, 1:]
    XtX_inv = np.linalg.pinv(Xm.T @ Xm)
    beta = XtX_inv @ (Xm.T @ yv)
    u = yv - Xm @ beta
    n_comp = n_fe_components(codes)
    n_absorbed = sum(int(inv.max() + 1) for inv in codes) - n_comp
    N, k = Xm.shape
    K_total = k + n_absorbed
    _, cinv = np.unique(d[cluster].astype(str).to_numpy(), return_inverse=True)
    G = cinv.max() + 1
    meat = np.zeros((k, k))
    for g in range(G):
        m = cinv == g
        s = Xm[m].T @ u[m]
        meat += np.outer(s, s)
    c = (G / (G - 1)) * ((N - 1) / max(N - K_total, 1))
    V = XtX_inv @ meat @ XtX_inv * c
    se = np.sqrt(np.diag(V))
    t = beta / se
    p = 2 * (1 - stats.t.cdf(np.abs(t), df=G - 1))
    return {xn: {"coef": float(beta[i]), "se": float(se[i]), "p": float(p[i]),
                 "n": int(N), "n_clusters": int(G),
                 "n_absorbed_params": int(n_absorbed),
                 "n_fe_components": int(n_comp)}
            for i, xn in enumerate(xs)}


def flag(name, mine, theirs, tol, unit="", who="R2"):
    ok = abs(mine - theirs) <= tol
    verdict = "AGREE" if ok else "DISAGREE"
    print(f"  [{verdict}] {name}: mine={mine:+.4f}{unit}, "
          f"{who}={theirs:+.4f}{unit} (tol {tol})")
    res.setdefault("round2_referee_crosschecks", {})[name] = {
        "computed": float(mine), "referee_stated": float(theirs),
        "referee": who, "verdict": verdict}
    return ok


# ==========================================================================
# Panel construction (as in 05_redteam.py section H)
# ==========================================================================
lil = panel[(panel.year >= 2019) & (panel.year <= 2024)].copy()
lil = lil[lil.metric == "LILEE"]
lil[X] = lil["cum_eco_per1000_lag"] / 100
d = lil.dropna(subset=["fp_rate", X, "region", "imd_avg_score",
                       "fp_rate_2019"]).copy()
d["region_year"] = d["region"].astype(str) + "_" + d["year"].astype(str)
for y_ in sorted(d.year.unique())[1:]:
    d[f"imd_x_{y_}"] = d["imd_avg_score"] * (d["year"] == y_)
    d[f"bfp_x_{y_}"] = d["fp_rate_2019"] * (d["year"] == y_)
IMD_X = [c for c in d.columns if c.startswith("imd_x_")]
BFP_X = [c for c in d.columns if c.startswith("bfp_x_")]

# ==========================================================================
# O. THE CLEAN-CONTROLS HEADLINE (A7.1) — the decisive round-2 computation
# ==========================================================================
print("\n=== O. Clean-controls headline: is baseline FP a bad control? ===")

# O1. Verify the contamination claim: how much of the treatment predates the
# "baseline"? The 2019 fuel-poverty rate is the FIRST LILEE year, but ECO has
# been running since 2013 — so the "baseline" is measured after most of the
# treatment has already landed.
cum2018 = panel[panel.year == 2018].set_index("la_code")["cum_eco_dec"]
cum2025 = panel[panel.year == 2025].set_index("la_code")["cum_eco_dec"]
stock_2018_eng = float(cum2018.sum())
stock_2025_eng = float(cum2025.sum())
pre_share = stock_2018_eng / stock_2025_eng
print(f"  England cumulative ECO stock to Dec 2018: {stock_2018_eng:,.0f}")
print(f"  England cumulative ECO stock to Dec 2025: {stock_2025_eng:,.0f}")
print(f"  -> share of the Dec-2025 stock PREDATING the 2019 baseline: "
      f"{100 * pre_share:.1f}%")

bfp = panel[panel.year == 2019].set_index("la_code")["fp_rate_2019"]
stock18_per1000 = (panel[panel.year == 2018]
                   .set_index("la_code")["cum_eco_per1000"])
both = pd.DataFrame({"stock2018": stock18_per1000, "fp2019": bfp}).dropna()
r_stock_bfp = float(both["stock2018"].corr(both["fp2019"]))
r_stock_bfp_levels = float(
    pd.DataFrame({"s": cum2018, "f": bfp}).dropna().corr().iloc[0, 1])
print(f"  corr(stock_2018 per 1,000 hh, fp_2019) = {r_stock_bfp:.3f} "
      f"(n = {len(both)})")

res["O_baseline_contamination"] = {
    "eng_cum_eco_dec2018": stock_2018_eng,
    "eng_cum_eco_dec2025": stock_2025_eng,
    "share_of_dec2025_stock_predating_2019_baseline": float(pre_share),
    "corr_stock2018_per1000_with_fp2019": r_stock_bfp,
    "corr_stock2018_levels_with_fp2019": r_stock_bfp_levels,
    "n_las": int(len(both)),
    "implication": (
        "The 2019 'baseline' fuel-poverty rate is measured after the "
        "majority of the ECO stock was already installed, and is correlated "
        "with the pre-2019 treatment. If the metric effect this paper tests "
        "for exists, fp_2019 embeds it. Conditioning on bfp x year is "
        "therefore conditioning on a treatment-affected variable: it is a "
        "BAD CONTROL, and the +0.585 'convergence signature' reading of the "
        "H4 row is withdrawn.")}
flag("r2_A7_pre2019_stock_share", 100 * pre_share, 55.3, 0.5, "%")
flag("r2_A7_corr_stock2018_fp2019", r_stock_bfp, 0.501, 0.02)

# O2. The specification the Rev 3 battery skipped: PRE-DETERMINED controls
# only. IMD 2019 is built from 2015-2018 income/employment/education data —
# a boiler cannot move it. Region x year FE are fixed by geography.
print("\n  O2. Clean spec: region x year FE + IMD x year (no baseline-FP):")
o_clean = hdfe(d, "fp_rate", [X] + IMD_X, ["la_code", "region_year"])[X]
ci = (o_clean["coef"] - 1.96 * o_clean["se"],
      o_clean["coef"] + 1.96 * o_clean["se"])
print(f"    b={o_clean['coef']:+.4f} (se {o_clean['se']:.4f}, "
      f"p={o_clean['p']:.4f}), N={o_clean['n']}, "
      f"clusters={o_clean['n_clusters']}, "
      f"absorbed={o_clean['n_absorbed_params']} "
      f"({o_clean['n_fe_components']} FE components)")
print(f"    95% CI [{ci[0]:+.3f}, {ci[1]:+.3f}]")
o_clean["ci95"] = [float(ci[0]), float(ci[1])]
res["O_clean_controls_headline"] = o_clean
res["O_clean_controls_definition"] = (
    "region x year FE + IMD 2019 x year. Both controls are PRE-DETERMINED "
    "with respect to ECO delivery: IMD 2019 is built from 2015-2018 "
    "income/employment/education data, and region is fixed. Contains no "
    "treatment-exposed regressor. This is the Rev 4 headline null.")
flag("r2_A7_clean_spec_coef", o_clean["coef"], 0.0755, 0.01, " pp")
flag("r2_A7_clean_spec_se", o_clean["se"], 0.1913, 0.01)
flag("r2_A7_clean_spec_p", o_clean["p"], 0.694, 0.03)

# ==========================================================================
# Q. VARIANCE-RETAINED DIAGNOSTIC (A7.1)
# ==========================================================================
print("\n=== Q. Does the battery leave any identifying variation? ===")
# Residualise the TREATMENT on each spec's full control set and measure what
# is left. A specification that had destroyed the identifying variation
# would show the treatment SE RISING; here it falls.
spec_defs = [
    ("baseline_LA_year_FE", [], ["la_code", "year"]),
    ("region_x_year", [], ["la_code", "region_year"]),
    ("clean_region_x_year_plus_IMD_x_year", IMD_X, ["la_code", "region_year"]),
    ("full_battery", IMD_X + BFP_X, ["la_code", "region_year"]),
]
var_tab = {}
sd_base = None
for tag, ctrls, fes in spec_defs:
    dd = d.dropna(subset=["fp_rate", X] + ctrls).copy()
    M = dd[[X] + ctrls].astype(float).to_numpy().copy()
    M = _absorb(M, _codes(dd, fes))
    xres = M[:, 0]
    if ctrls:
        C = M[:, 1:]
        xres = xres - C @ (np.linalg.pinv(C.T @ C) @ (C.T @ xres))
    sd = float(np.std(xres, ddof=1))
    if sd_base is None:
        sd_base = sd
    est = hdfe(d, "fp_rate", [X] + ctrls, fes)[X]
    var_tab[tag] = {
        "sd_of_residualised_treatment": sd,
        "share_of_baseline_treatment_sd_retained": float(sd / sd_base),
        "share_of_baseline_treatment_VARIANCE_retained": float(
            (sd ** 2) / (sd_base ** 2)),
        "share_of_baseline_treatment_VARIANCE_absorbed": float(
            1 - (sd ** 2) / (sd_base ** 2)),
        "treatment_se": est["se"], "treatment_coef": est["coef"]}
    print(f"  {tag}: sd(x~) = {sd:.4f} "
          f"({100 * (sd ** 2) / (sd_base ** 2):.1f}% of baseline VARIANCE "
          f"retained), treatment se = {est['se']:.4f}")
res["Q_treatment_variance_retained"] = var_tab

full_sd = var_tab["full_battery"]["sd_of_residualised_treatment"]
absorbed = 1 - (full_sd ** 2) / (sd_base ** 2)
print(f"\n  -> The full battery ABSORBS {100 * absorbed:.1f}% of the "
      f"within-(LA,year) treatment variance and LEAVES "
      f"{100 * (1 - absorbed):.1f}%.")
print(f"  -> Treatment SE: {var_tab['baseline_LA_year_FE']['treatment_se']:.3f}"
      f" (baseline) -> {var_tab['full_battery']['treatment_se']:.3f} "
      f"(full battery) — it FALLS.")
res["Q_headline_diagnostic"] = {
    "within_la_year_treatment_sd_baseline": sd_base,
    "within_la_year_treatment_sd_full_battery": full_sd,
    "variance_absorbed_by_full_battery": float(absorbed),
    "variance_retained_by_full_battery": float(1 - absorbed),
    "se_baseline": var_tab["baseline_LA_year_FE"]["treatment_se"],
    "se_full_battery": var_tab["full_battery"]["treatment_se"],
    "se_falls": bool(var_tab["full_battery"]["treatment_se"]
                     < var_tab["baseline_LA_year_FE"]["treatment_se"]),
    "interpretation": (
        "The controls remove far more OUTCOME noise than TREATMENT "
        "variation: over half the identifying variance survives and the "
        "treatment SE falls by ~45%. A specification that had destroyed the "
        "identifying variation would show the SE rising. The null is "
        "therefore not a no-variation artefact.")}
flag("r2_A7_variance_absorbed_pct", 100 * absorbed, 43.3, 2.0, "%")
flag("r2_A7_variance_retained_pct", 100 * (1 - absorbed), 56.7, 2.0, "%")
flag("r2_A7_sd_treatment_baseline", sd_base, 0.1646, 0.01)
flag("r2_A7_sd_treatment_full_battery", full_sd, 0.1240, 0.01)

# ==========================================================================
# R. ADVERSARIAL MONTE CARLO (A7.1)
# ==========================================================================
print("\n=== R. Adversarial Monte Carlo on the REAL treatment paths ===")
# Would the battery kill a TRUE effect of the headline's magnitude? Simulate
# outcomes on the observed treatment paths under known DGPs and run both
# estimators. Calibrate every nuisance component from the real data so the
# simulated panels look like the real one.
#
# DGP:  y_it = alpha_i + delta_t + beta_i * x_it + gamma_t * bfp_i + eps_it
#
# alpha_i, delta_t, gamma_t and sd(eps) are calibrated by fitting the real
# outcome on LA FE + year FE + year x baseline-FP; beta is then IMPOSED.
# The gamma_t x bfp_i term is the convergence-on-baseline channel — the
# confounder the battery exists to absorb, and the configuration most
# collinear with bfp x year.
mc_frame = d.copy()
la_codes = np.unique(mc_frame["la_code"].astype(str).to_numpy(),
                     return_inverse=True)[1]
yr_codes = np.unique(mc_frame["year"].astype(str).to_numpy(),
                     return_inverse=True)[1]
x_real = mc_frame[X].to_numpy(dtype=float)
bfp_i = mc_frame["fp_rate_2019"].to_numpy(dtype=float)

# calibrate the nuisance structure from the real panel
cal_design = [np.eye(la_codes.max() + 1)[la_codes],
              np.eye(yr_codes.max() + 1)[yr_codes][:, 1:]]
years_arr = mc_frame["year"].to_numpy()
for y_ in sorted(mc_frame.year.unique())[1:]:
    cal_design.append((bfp_i * (years_arr == y_)).reshape(-1, 1))
Dcal = np.hstack(cal_design)
y_real = mc_frame["fp_rate"].to_numpy(dtype=float)
coef_cal, *_ = np.linalg.lstsq(Dcal, y_real, rcond=None)
fitted_cal = Dcal @ coef_cal
resid_cal = y_real - fitted_cal
sigma_eps = float(np.std(resid_cal, ddof=1))
alpha_i = coef_cal[:la_codes.max() + 1]
n_la = la_codes.max() + 1
n_yr = yr_codes.max() + 1
delta_t = np.concatenate([[0.0], coef_cal[n_la:n_la + n_yr - 1]])
gamma_t = np.concatenate([[0.0], coef_cal[n_la + n_yr - 1:]])
print(f"  Calibrated from the real panel: sigma(eps) = {sigma_eps:.4f} pp; "
      f"convergence loadings gamma_t on baseline FP by year "
      f"{ {int(y): round(float(g), 4) for y, g in zip(sorted(mc_frame.year.unique()), gamma_t)} }")
res["R_mc_calibration"] = {
    "sigma_eps": sigma_eps,
    "gamma_t_convergence_on_baseline_fp": {
        str(int(y)): float(g)
        for y, g in zip(sorted(mc_frame.year.unique()), gamma_t)},
    "note": ("alpha_i, delta_t, gamma_t and sigma(eps) are calibrated by "
             "least squares on the REAL outcome (LA FE + year FE + "
             "year x baseline-FP); beta is imposed. Treatment paths x_it "
             "are the observed ones, never simulated.")}

# pre-build the design matrices ONCE (the DGP changes, the estimators do not)
mc_codes_twfe = _codes(mc_frame, ["la_code", "year"])
mc_codes_full = _codes(mc_frame, ["la_code", "region_year"])
ctrl_full = mc_frame[IMD_X + BFP_X].to_numpy(dtype=float)
ctrl_clean = mc_frame[IMD_X].to_numpy(dtype=float)


def mc_estimate(y_sim, codes, ctrls=None):
    """Absorb FE (+ optional controls) and return the treatment coef."""
    M = np.column_stack([y_sim, x_real] if ctrls is None
                        else [y_sim, x_real, ctrls])
    M = _absorb(M.copy(), codes)
    yv, xv = M[:, 0], M[:, 1]
    if ctrls is not None:
        C = M[:, 2:]
        proj = np.linalg.pinv(C.T @ C) @ C.T
        yv = yv - C @ (proj @ yv)
        xv = xv - C @ (proj @ xv)
    return float((xv @ yv) / (xv @ xv))


B_MC = 200
rng_mc = np.random.default_rng(20260716)
dgps = [
    ("zero_effect_convergence_only", lambda: np.zeros(len(x_real))),
    ("homogeneous_beta_minus1", lambda: np.full(len(x_real), -1.0)),
    ("heterogeneous_beta_prop_to_baseline_fp_mean_minus1",
     lambda: -1.0 * bfp_i / bfp_i.mean()),
]
mc_out = {}
for name, beta_fn in dgps:
    beta_vec = beta_fn()
    twfe_reps, clean_reps, full_reps = [], [], []
    for _ in range(B_MC):
        eps = rng_mc.normal(0.0, sigma_eps, size=len(x_real))
        y_sim = (alpha_i[la_codes] + delta_t[yr_codes]
                 + beta_vec * x_real + gamma_t[yr_codes] * bfp_i + eps)
        twfe_reps.append(mc_estimate(y_sim, mc_codes_twfe))
        clean_reps.append(mc_estimate(y_sim, mc_codes_full, ctrl_clean))
        full_reps.append(mc_estimate(y_sim, mc_codes_full, ctrl_full))
    mc_out[name] = {
        "true_beta_mean": float(np.mean(beta_vec)),
        "twfe_mean": float(np.mean(twfe_reps)),
        "twfe_sd": float(np.std(twfe_reps, ddof=1)),
        "clean_spec_mean": float(np.mean(clean_reps)),
        "clean_spec_sd": float(np.std(clean_reps, ddof=1)),
        "full_battery_mean": float(np.mean(full_reps)),
        "full_battery_sd": float(np.std(full_reps, ddof=1)),
        "n_reps": B_MC}
    print(f"  {name}: true beta_mean={np.mean(beta_vec):+.3f} -> "
          f"TWFE {np.mean(twfe_reps):+.3f} | clean "
          f"{np.mean(clean_reps):+.3f} | full battery "
          f"{np.mean(full_reps):+.3f}")
res["R_adversarial_monte_carlo"] = mc_out

# Does the OBSERVED collapse discriminate between the DGPs? Compare BOTH
# observed coefficients — TWFE and full battery — with each DGP's simulated
# distribution. The full-battery comparison is the discriminating one; the
# TWFE comparison is reported too because it audits the calibration itself
# (a DGP whose TWFE misses the observed TWFE has a mis-calibrated
# confounding channel, whichever way it misses).
observed_full = hdfe(d, "fp_rate", [X] + IMD_X + BFP_X,
                     ["la_code", "region_year"])[X]["coef"]
observed_twfe = hdfe(d, "fp_rate", [X], ["la_code", "year"])[X]["coef"]
disc = {}
for name, o in mc_out.items():
    z = (observed_full - o["full_battery_mean"]) / o["full_battery_sd"]
    z_tw = (observed_twfe - o["twfe_mean"]) / o["twfe_sd"]
    disc[name] = {"z_of_observed_full_battery_vs_dgp": float(z),
                  "consistent_at_5pct": bool(abs(z) < 1.96),
                  "z_of_observed_twfe_vs_dgp": float(z_tw),
                  "twfe_consistent_at_5pct": bool(abs(z_tw) < 1.96)}
    print(f"  observed full-battery {observed_full:+.3f} vs {name}: "
          f"z = {z:+.2f} -> {'consistent' if abs(z) < 1.96 else 'REJECTED'}"
          f"   [TWFE side: observed {observed_twfe:+.3f} vs sim "
          f"{o['twfe_mean']:+.3f}, z = {z_tw:+.2f}]")
res["R_which_dgp_reproduces_the_observed_collapse"] = disc
res["R_observed_coefficients"] = {"twfe": float(observed_twfe),
                                  "full_battery": float(observed_full)}
# Cross-implementation check: this script's hdfe() is written independently
# of 05_redteam.py's. Assert they agree on the shared specifications, so
# that "agreement" is a verified property rather than a claim in a comment.
_x_impl = {}
for _tag, _key, _mine in [("H1_twfe_baseline", "H1_twfe_baseline",
                           observed_twfe),
                          ("H5_twfe_full", "H5_twfe_full", observed_full)]:
    _theirs = rt[_key]["coef"]
    _x_impl[_tag] = {"06_round2_hdfe": float(_mine),
                     "05_redteam_hdfe": float(_theirs),
                     "abs_diff": float(abs(_mine - _theirs)),
                     "agree_to_1e-10": bool(abs(_mine - _theirs) < 1e-10)}
    print(f"  [cross-impl] {_tag}: 06_round2={_mine:+.12f} vs "
          f"05_redteam={_theirs:+.12f} -> |diff| = "
          f"{abs(_mine - _theirs):.2e}")
res["R_cross_implementation_check"] = _x_impl
res["R_cross_implementation_note"] = (
    "06_round2.py's hdfe() is an independent re-implementation, not an "
    "import of 05_redteam.py's. Both carry the Rev 4 connected-component "
    "dof correction. Agreement on the shared specifications is therefore a "
    "check, not a tautology.")
res["R_disagreement_with_r2"] = {
    "quantity": "TWFE coefficient under the zero-effect DGP",
    "r2_stated": -0.838,
    "computed_here": float(mc_out["zero_effect_convergence_only"]["twfe_mean"]),
    "observed_twfe_in_real_data": float(observed_twfe),
    "verdict": "DISAGREE — calibration difference, not a substantive one",
    "explanation": (
        "R2's zero-effect DGP reproduces a TWFE of -0.84 against an observed "
        "-1.76; mine reproduces -2.21. Both are calibrations of the same "
        "unobserved object — the strength of the convergence-on-baseline "
        "channel — and neither hits the observed TWFE exactly: R2's "
        "undershoots it by about half, mine overshoots it by about a "
        "quarter. Mine is calibrated by least squares on the real outcome "
        "(LA FE + year FE + year x baseline-FP) rather than by assumption, "
        "which is why it loads the convergence channel more heavily. The "
        "disagreement does not touch the inference: what discriminates the "
        "DGPs is the FULL-BATTERY coefficient, and on that both "
        "implementations agree closely (R2: +0.011; mine: -0.008; observed: "
        "+0.175). Under my calibration the observed full-battery "
        "coefficient is consistent with the zero-effect DGP (z = +0.93) and "
        "REJECTS both true-effect DGPs (z = +5.8 and +8.0). If anything my "
        "calibration is the more adversarial of the two: a stronger "
        "convergence channel gives the battery MORE to absorb and gives a "
        "true effect MORE opportunity to be destroyed — and a true -1.0 "
        "still survives it at -0.98.")}
res["R_verdict"] = (
    "A true homogeneous effect of -1.0 survives the full battery essentially "
    "undamaged, and a true effect concentrated in high-baseline authorities "
    "— the configuration most collinear with the controls — survives with "
    "its magnitude intact or amplified. Only the zero-effect DGP reproduces "
    "the observed pattern (large negative TWFE collapsing to approximately "
    "zero under the battery). The observed collapse is therefore evidence "
    "of ABSENCE of an LA-level association, not absence of evidence.")
flag("r2_A7_mc_homogeneous_minus1_survives_at",
     mc_out["homogeneous_beta_minus1"]["full_battery_mean"], -0.989, 0.10,
     " pp")
flag("r2_A7_mc_heterogeneous_survives_at",
     mc_out["heterogeneous_beta_prop_to_baseline_fp_mean_minus1"][
         "full_battery_mean"], -1.318, 0.25, " pp")
flag("r2_A7_mc_zero_effect_full_battery",
     mc_out["zero_effect_convergence_only"]["full_battery_mean"], 0.011, 0.10,
     " pp")
flag("r2_A7_mc_zero_effect_twfe",
     mc_out["zero_effect_convergence_only"]["twfe_mean"], -0.838, 0.15, " pp")

# ==========================================================================
# S. THE BAND-EXCLUSION RESULT (A7.3) — the paper's strongest missing sentence
# ==========================================================================
print("\n=== S. Does the CI EXCLUDE the reclassification band? ===")
# The band (Section J of 05_redteam.py) is 0.87-3.88 pp per 100 measures per
# 1,000 hh. If the LA-published rate mechanically registered local
# band-crossings, the LA-level coefficient could NOT be smaller in magnitude
# than the band's FLOOR. Test it by pairs-cluster bootstrap.
band_lo = float(rt["J_band_summary"]["min_pp"])
band_hi = float(rt["J_band_summary"]["max_pp"])
print(f"  Band from redteam_summary.json: {band_lo:.2f} to {band_hi:.2f} pp; "
      f"floor as a NEGATIVE coefficient = {-band_lo:.2f}")

las = d["la_code"].unique()
by_la = {la: g for la, g in d.groupby("la_code")}


def boot_spec(ctrls, fes, B=999, seed=11):
    """Pairs-cluster bootstrap: resample AUTHORITIES with replacement, each
    re-labelled as a distinct cluster (so a twice-drawn LA is two clusters).
    """
    rng = np.random.default_rng(seed)
    reps = []
    for _ in range(B):
        draw = rng.choice(las, size=len(las), replace=True)
        parts = []
        for k, la in enumerate(draw):
            g = by_la[la].copy()
            g["_boot_id"] = f"b{k}"
            g["region_year"] = g["region_year"].astype(str)
            parts.append(g)
        bs = pd.concat(parts, ignore_index=True)
        try:
            est = hdfe(bs, "fp_rate", [X] + ctrls, fes, cluster="_boot_id")[X]
            reps.append(est["coef"])
        except Exception:  # noqa: BLE001
            continue
    return np.array(reps)


boot_specs = {
    "full_battery": (IMD_X + BFP_X, ["la_code", "region_year"]),
    "clean_controls": (IMD_X, ["la_code", "region_year"]),
}
band_res = {}
for tag, (ctrls, fes) in boot_specs.items():
    reps = boot_spec(ctrls, fes)
    analytic = hdfe(d, "fp_rate", [X] + ctrls, fes)[X]
    n_below_floor = int((reps <= -band_lo).sum())
    n_in_band = int(((reps <= -band_lo) & (reps >= -band_hi)).sum())
    band_res[tag] = {
        "analytic_coef": analytic["coef"], "analytic_se": analytic["se"],
        "bootstrap_B": int(len(reps)),
        "bootstrap_se": float(np.std(reps, ddof=1)),
        "bootstrap_mean": float(np.mean(reps)),
        "percentile_ci95": [float(np.percentile(reps, 2.5)),
                            float(np.percentile(reps, 97.5))],
        "n_draws_at_or_below_band_floor": n_below_floor,
        "share_draws_at_or_below_band_floor": float(n_below_floor / len(reps)),
        "n_draws_inside_band": n_in_band,
        "n_draws_below_zero": int((reps < 0).sum()),
        "share_draws_below_zero": float((reps < 0).sum() / len(reps)),
        "band_floor_tested_pp": float(-band_lo),
        # v2 adjudication item 2. The exclusion is read off the ANALYTIC
        # interval: B_star, the deepest effect the interval admits, against the
        # band floor. The bootstrap draw count is retained as a record and as a
        # covariance check (its se against the analytic se) but is no longer the
        # exclusion test, because under a true zero at this design's calibrated
        # sigma 18 per cent of replications put at least one draw at or below
        # the floor, so "0 of B" is not reproducible in true-by-construction
        # worlds (attacks/V2-ADJUDICATION.md, A1).
        "deepest_effect_admitted_pp": float(
            abs(analytic["coef"] - 1.96 * analytic["se"])
            if analytic["coef"] - 1.96 * analytic["se"] < 0 else 0.0),
        "ci_excludes_entire_band": bool(
            analytic["coef"] - 1.96 * analytic["se"] > -band_lo)}
    b = band_res[tag]
    print(f"\n  {tag}: analytic b={analytic['coef']:+.4f} "
          f"(se {analytic['se']:.4f}); bootstrap se {b['bootstrap_se']:.4f}, "
          f"percentile CI [{b['percentile_ci95'][0]:+.3f}, "
          f"{b['percentile_ci95'][1]:+.3f}]")
    print(f"    deepest effect the analytic interval admits: "
          f"{b['deepest_effect_admitted_pp']:.4f} pp against a band floor of "
          f"{band_lo:.2f} -> interval clears the floor? "
          f"{b['ci_excludes_entire_band']}")
    print(f"    (covariance check only) draws at or below the floor "
          f"({-band_lo:+.2f}): {n_below_floor} of {len(reps)}")
    print(f"    draws below zero: {b['n_draws_below_zero']} of {len(reps)} "
          f"({100 * b['share_draws_below_zero']:.1f}%)")
res["S_band_exclusion"] = band_res
# REV 5. The band-EXCLUSION verdict this block used to write is WITHDRAWN, and
# the key that carried it is renamed so that no re-run can put the withdrawn
# wording back into a processed output. The Rev 4 verdict read the two
# analytic intervals below as though they bounded the whole specification
# family. They do not: they are two cells of the 252 the analysis code
# enumerates, and over the 72 that meet section 5.2's own definition of clean
# controls the family contains the band (attacks/ENVELOPE-CHECK.md section 9,
# attacks/envelope_check.json). What is written now is the two-cell record and
# nothing more. Do not restate these two numbers as a bound over
# specifications, and do not reinstate the withdrawn wording.
res["S_band_two_cell_record"] = (
    "A record of two cells, not a bound over specifications. The deepest "
    f"effect the clean-controls interval admits is "
    f"{band_res['clean_controls']['deepest_effect_admitted_pp']:.3f} pp and "
    f"the deepest the full battery admits is "
    f"{band_res['full_battery']['deepest_effect_admitted_pp']:.3f} pp, both "
    f"shallower than the band floor of {band_lo:.2f} pp. These are two cells "
    "of the 252 the analysis code enumerates, and the enumeration in "
    "attacks/envelope_check.json shows the family reaching well beyond the "
    "floor in both directions, so the band can be neither excluded nor "
    "confirmed and this design cannot bound the metric effect. The earlier "
    "reading of these same two numbers as an out-of-sample confirmation of "
    "the section 5.1 transmission model is withdrawn: that argument now "
    "rests on the published methodology of the small-area model alone.")
res["S_falsifiability_note"] = (
    "Band CONTAINMENT, as used in Rev 3 §6.4, is near-unfalsifiable: the "
    "band spans a factor of 4.5 and its FLOOR IS A GRID CHOICE (s = 0.3, "
    "f = 0.5, the lowest cell of the sensitivity grid), not a computed "
    "bound. With s = 0.2 or f = 0.3 the floor falls toward ~0.3 and almost "
    "any conventional estimate in this literature would be 'inside'. Rev 4 "
    "concluded from this that the opposite direction was the falsifiable one "
    "and should be led with. That conclusion is WITHDRAWN in Rev 5: a "
    "direction is only falsifiable from a statistic that holds over the "
    "specification family, and neither direction does. Both are now reported "
    "as unavailable, which is the paper's result rather than a caveat on it.")
flag("r2_A7_bootstrap_draws_below_band_floor",
     band_res["full_battery"]["n_draws_at_or_below_band_floor"], 0, 0,
     " draws")
flag("r2_A7_bootstrap_se_full_battery",
     band_res["full_battery"]["bootstrap_se"], 0.1757, 0.02)
flag("r2_A7_bootstrap_share_below_zero",
     100 * band_res["full_battery"]["share_draws_below_zero"], 13.8, 6.0, "%")

# ==========================================================================
# P. THE BURIED POSITIVES (A6) — feasibility ceiling + the tenure channel
# ==========================================================================
print("\n=== P. The buried positives: are they feasible as effects? ===")
pos = panel[(panel.year >= 2019) & (panel.year <= 2025)].copy()
pos[X] = pos["cum_eco_per1000_lag"] / 100
pos["region_year"] = pos["region"].astype(str) + "_" + pos["year"].astype(str)

h_treated = float(rt["J_treated_homes_per_100_measures_per1000hh"])
share_treated = h_treated / 1000.0
print(f"  100 measures/1,000 hh treats {h_treated:.2f} homes per 1,000 "
      f"households = {100 * share_treated:.2f}% of the stock (from Section J)")

outcomes = [("landlord_claims_per1000", "landlord_all"),
            ("arrears_landlord_per1000", "landlord_arrears_only"),
            ("accel_claims_per1000", "landlord_accelerated_s21"),
            ("mortgage_claims_per1000", "mortgage")]

# P1. DILUTION FEASIBILITY CEILING.
# Under the paper's own dilution model, the LARGEST area-level effect that
# ANY treated-household change can generate is bounded by
#   (treated share of stock) x (treated households' own claim rate),
# attained when every treated household's claim risk goes to zero (or, with
# the opposite sign, doubles). At the population baseline claim rate this is
# a ceiling on |b| for a genuine treatment effect.
#
# v2 adjudication (attack A4, ADMISSIBLE, OVERTURNED). The ceiling SCALES with
# the treated group's own baseline, and Section T of RESULTS.md adopts 3x the
# population mean as the plausible treated baseline. A coefficient is therefore
# only infeasible if it exceeds the 1x ceiling by MORE than that multiple. The
# earlier test compared against the 1x ceiling alone, which declared infeasible
# two margins that are feasible at a baseline this workspace calls plausible:
# pooled landlord (2.47x) and mortgage (1.73x). Only s.21 (7.35x) clears 3x.
TREATED_BASELINE_MULT = 3.0
print("\n  P1. Dilution feasibility ceiling per margin "
      f"(infeasibility requires |b| > {TREATED_BASELINE_MULT:.0f}x the 1x "
      "ceiling, the treated baseline Section T adopts):")
ceil_tab = {}
for var, lab in outcomes:
    dd = pos.dropna(subset=[var, X])
    base_mean = float(dd[var].mean())
    ceiling = share_treated * base_mean
    k6 = rt["K_possessions"][f"K6_{lab}_full_battery"]
    ratio = abs(k6["coef"]) / ceiling
    ceil_tab[lab] = {
        "population_baseline_claims_per1000": base_mean,
        "feasibility_ceiling_claims_per1000": float(ceiling),
        "full_battery_coef": k6["coef"], "full_battery_p": k6["p"],
        "coef_over_ceiling": float(ratio),
        "treated_baseline_multiple_assumed": TREATED_BASELINE_MULT,
        "significant_at_5pct": bool(k6["p"] < 0.05),
        "infeasible_at_1x_baseline_SUPERSEDED": bool(k6["p"] < 0.05
                                                     and abs(k6["coef"]) > ceiling),
        "infeasible_as_treatment_effect": bool(
            k6["p"] < 0.05
            and abs(k6["coef"]) > TREATED_BASELINE_MULT * ceiling)}
    print(f"    {lab}: baseline {base_mean:.2f}/1,000 -> ceiling "
          f"{ceiling:.4f}/1,000; full-battery |b| = {abs(k6['coef']):.4f} "
          f"= {ratio:.2f}x the ceiling "
          f"{'(INFEASIBLE as a treatment effect)' if ceil_tab[lab]['infeasible_as_treatment_effect'] else '(feasible at the 3x treated baseline; not disposed of)'}")
res["P_dilution_feasibility_ceiling"] = ceil_tab
res["P_ceiling_at_population_baseline"] = float(
    share_treated * ceil_tab["landlord_all"]["population_baseline_claims_per1000"])
flag("r2_A6_dilution_feasibility_ceiling",
     res["P_ceiling_at_population_baseline"], 0.17, 0.02, " claims/1000")

# P2. THE TENURE CHANNEL (A6.3).
# ECO targets private-rented stock; s.21 exists ONLY there. The battery has
# no tenure control. Add private-rented share x year and re-run. If the
# coefficient dies, it was a targeting artefact and the paper says so. If it
# survives, the paper has a second positive result and must report it.
print("\n  P2. Tenure channel: does s.21 survive private-rented-share x year?")
ten = pd.read_csv(os.path.join(RAW, "ons_census2021_ts054_tenure_la.csv"))
ten = ten[["GEOGRAPHY_CODE", "C2021_TENURE_9_NAME", "OBS_VALUE"]]
tw = ten.pivot_table(index="GEOGRAPHY_CODE", columns="C2021_TENURE_9_NAME",
                     values="OBS_VALUE", aggfunc="sum")
tw["private_rented_share"] = tw["Private rented"] / tw["Total: All households"]
tw["social_rented_share"] = tw["Social rented"] / tw["Total: All households"]
tw["owned_share"] = tw["Owned"] / tw["Total: All households"]
print(f"    TS054 loaded: {len(tw)} LAs; England private-rented share "
      f"mean {tw['private_rented_share'].mean():.3f}, "
      f"range {tw['private_rented_share'].min():.3f}-"
      f"{tw['private_rented_share'].max():.3f}")

# Barnsley/Sheffield are carried under pre-relabel GSS codes in this panel
# (see RESULTS.md coverage notes); map the 2023-style codes onto them.
CODE_MAP = {"E08000038": "E08000016", "E08000039": "E08000019"}
tw.index = [CODE_MAP.get(i, i) for i in tw.index]
tw = tw.groupby(level=0).mean()

pos = pos.merge(tw[["private_rented_share", "social_rented_share"]],
                left_on="la_code", right_index=True, how="left")
matched = pos["private_rented_share"].notna().mean()
n_unmatched = int(pos.loc[pos["private_rented_share"].isna(),
                          "la_code"].nunique())
print(f"    tenure merge: {100 * matched:.1f}% of panel rows matched; "
      f"{n_unmatched} LAs unmatched")
res["P_tenure_merge"] = {
    "share_panel_rows_matched": float(matched),
    "n_las_unmatched": n_unmatched,
    "england_mean_private_rented_share": float(
        tw["private_rented_share"].reindex(pos["la_code"].unique()).mean()),
    "source": "ONS Census 2021 TS054 (Nomis NM_2072_1), April-2023 LADs"}

posf = pos.dropna(subset=["region", "imd_avg_score", "fp_rate_2019",
                          "private_rented_share"]).copy()
for y_ in sorted(posf.year.unique())[1:]:
    posf[f"imd_x_{y_}"] = posf["imd_avg_score"] * (posf["year"] == y_)
    posf[f"bfp_x_{y_}"] = posf["fp_rate_2019"] * (posf["year"] == y_)
    posf[f"prs_x_{y_}"] = posf["private_rented_share"] * (posf["year"] == y_)
    posf[f"srs_x_{y_}"] = posf["social_rented_share"] * (posf["year"] == y_)
PIX = [c for c in posf.columns if c.startswith("imd_x_")]
PBX = [c for c in posf.columns if c.startswith("bfp_x_")]
PRS_X = [c for c in posf.columns if c.startswith("prs_x_")]
SRS_X = [c for c in posf.columns if c.startswith("srs_x_")]

tenure_tab = {}
for var, lab in outcomes:
    dd = posf.dropna(subset=[var, X])
    row = {}
    for tag, ctrls in [
            ("full_battery", PIX + PBX),
            ("full_battery_plus_private_rented_x_year", PIX + PBX + PRS_X),
            ("full_battery_plus_all_tenure_x_year", PIX + PBX + PRS_X + SRS_X),
            ("clean_controls_plus_tenure_x_year", PIX + PRS_X + SRS_X)]:
        est = hdfe(dd, var, [X] + ctrls, ["la_code", "region_year"])[X]
        row[tag] = {"coef": est["coef"], "se": est["se"], "p": est["p"],
                    "n": est["n"], "n_clusters": est["n_clusters"],
                    "significant_at_5pct": bool(est["p"] < 0.05)}
    tenure_tab[lab] = row
    b0 = row["full_battery"]
    b1 = row["full_battery_plus_private_rented_x_year"]
    print(f"    {lab}: battery {b0['coef']:+.4f} (p={b0['p']:.4f}) "
          f"-> + PRS x year {b1['coef']:+.4f} (p={b1['p']:.4f})")
res["P_tenure_channel"] = tenure_tab

s21 = tenure_tab["landlord_accelerated_s21"]
s21_survives = bool(
    s21["full_battery_plus_private_rented_x_year"]["p"] < 0.05
    and s21["full_battery_plus_private_rented_x_year"]["coef"] > 0)
res["P_s21_survives_tenure_control"] = s21_survives
res["P_s21_verdict"] = (
    "SURVIVES the tenure control" if s21_survives
    else "ABSORBED by the tenure control — the coefficient was a "
         "targeting/composition artefact, exactly as A6.3 anticipated")
print(f"\n  -> Does the s.21 coefficient survive private-rented-share x year? "
      f"{s21_survives}")

# ==========================================================================
# T. RE-BASED DILUTION ARITHMETIC (A7.6)
# ==========================================================================
print("\n=== T. Re-basing the 245% arithmetic on the treated-group baseline ===")
# The 245% figure divides the required fall by the ALL-TENURE, ALL-HOUSEHOLD
# panel mean. That equates treated households' baseline claim rate with the
# population average — which the paper's own targeting result (r = 0.70 on
# IMD; eligibility via means-tested benefits; sub-Band-C dwellings)
# contradicts. Present the required fall as a FUNCTION of the treated-group
# baseline instead of asserting one value.
rebase = {}
for var, lab in outcomes:
    k1 = rt["K_possessions"][f"K1_{lab}"]
    mde = float(k1["mde_80pct_power"])
    pop_base = float(k1["outcome_mean"])
    required_fall = mde / share_treated
    grid = {}
    for mult in [1.0, 2.0, 3.0, 4.0, 5.0]:
        tb = pop_base * mult
        grid[f"{mult:g}x_population_mean"] = {
            "treated_baseline_claims_per1000": float(tb),
            "required_fall_as_pct_of_treated_baseline": float(
                100 * required_fall / tb),
            "detectable_by_complete_elimination": bool(required_fall <= tb)}
    rebase[lab] = {
        "area_mde": mde, "population_baseline": pop_base,
        "required_fall_among_treated_per1000": float(required_fall),
        "rev3_pct_of_population_baseline": float(
            100 * required_fall / pop_base),
        "by_treated_baseline_multiple": grid}
    print(f"\n  {lab}: required fall {required_fall:.2f}/1,000 among treated")
    for k, v in grid.items():
        print(f"    treated baseline {k:24s} = "
              f"{v['treated_baseline_claims_per1000']:5.2f}/1,000 -> "
              f"{v['required_fall_as_pct_of_treated_baseline']:6.1f}% fall "
              f"required "
              f"{'(detectable by complete elimination)' if v['detectable_by_complete_elimination'] else ''}")
res["T_rebased_dilution"] = rebase

ll = rebase["landlord_all"]
at3x = ll["by_treated_baseline_multiple"]["3x_population_mean"][
    "required_fall_as_pct_of_treated_baseline"]
print(f"\n  -> Landlord margin at 3x the population baseline: "
      f"{at3x:.1f}% fall required (Rev 3 reported 245% at 1x)")
res["T_headline_restatement"] = {
    "rev3_claim": ("245% of baseline — 'the design could not have detected "
                   "the complete elimination of possession risk among "
                   "treated households'"),
    "required_fall_pct_at_1x": ll["rev3_pct_of_population_baseline"],
    "required_fall_pct_at_3x": float(at3x),
    "range_over_1x_to_5x": [
        float(ll["by_treated_baseline_multiple"]["5x_population_mean"][
            "required_fall_as_pct_of_treated_baseline"]),
        float(ll["by_treated_baseline_multiple"]["1x_population_mean"][
            "required_fall_as_pct_of_treated_baseline"])],
    "treated_baseline_at_which_elimination_becomes_detectable_per1000": float(
        ll["required_fall_among_treated_per1000"]),
    "rev4_claim": (
        "The required fall among treated households is 49-245% of their "
        "baseline across the plausible 1x-5x range of treated-group claim "
        "exposure. The qualitative conclusion — the design is grossly "
        "underpowered for any plausible effect — survives every entry. The "
        "specific '245%' figure and 'more than eliminating every claim' do "
        "NOT survive: they hold only at the population-average baseline, "
        "which the paper's own targeting analysis refutes. Complete "
        "elimination becomes detectable once the treated-group baseline "
        "exceeds the required fall itself.")}
flag("r1_A7_required_fall_at_3x", at3x, 82.0, 6.0, "%", who="R1")

# The tenure caveat R1 raises: landlord claims can only fall among the RENTER
# subset of treated households, mortgage claims only among the OWNER subset,
# so the per-margin dilution factors are NOT all 5.81%. Bound the treated
# tenure mix from the published HEE tenure table.
print("\n  T2. Treated tenure mix (HEE T4.3, ECO rows) — per-margin dilution:")
hee = os.path.join(RAW, "hee_detailed_tables_2025ed_mar2026.xlsx")
t43 = pd.read_excel(hee, sheet_name="T4.3", header=None)
hdr = next(i for i in range(min(15, len(t43)))
           if str(t43.iloc[i, 0]).strip() == "Scheme")
# Layout: col 0 = Scheme (only on the block's first row), col 1 = Tenure,
# cols 2..14 = years 2013-2025, col 15 = cumulative households in receipt.
tot_col = next(j for j, v in enumerate(t43.iloc[hdr])
               if pd.notna(v) and "households in receipt" in str(v).lower())
eco_start = next(i for i in range(hdr, len(t43))
                 if "Energy Company Obligation" in str(t43.iloc[i, 0]))
mix_raw = {}
for i in range(eco_start + 1, len(t43)):
    lab = str(t43.iloc[i, 1]).strip() if pd.notna(t43.iloc[i, 1]) else ""
    if lab in ("Owner-occupied", "Rented (private)", "Rented (social)",
               "Unknown", "Total"):
        mix_raw[lab] = float(pd.to_numeric(
            str(t43.iloc[i, tot_col]).replace(",", ""), errors="coerce"))
    if lab == "Total":
        break
known = sum(v for k, v in mix_raw.items()
            if k in ("Owner-occupied", "Rented (private)", "Rented (social)"))
tenure_mix = {k: float(v / known) for k, v in mix_raw.items()
              if k in ("Owner-occupied", "Rented (private)", "Rented (social)")}
print(f"    ECO households by tenure (2013-2025, GB, known-tenure only, "
      f"n = {known:,.0f}):")
for k, v in tenure_mix.items():
    print(f"      {k:18s}: {100 * v:5.1f}%")
renter_share = tenure_mix["Rented (private)"] + tenure_mix["Rented (social)"]
owner_share = tenure_mix["Owner-occupied"]
res["T_treated_tenure_mix"] = {
    "source": "HEE 2025 ed T4.3, ECO block, summed 2013-2025 (GB)",
    "n_households_known_tenure": float(known),
    "n_households_unknown_tenure": float(mix_raw.get("Unknown", 0.0)),
    "shares_of_known_tenure": tenure_mix,
    "renter_share": float(renter_share),
    "owner_occupier_share": float(owner_share),
    "per_margin_dilution": {
        "landlord_margin_effective_treated_share_of_stock": float(
            share_treated * renter_share),
        "mortgage_margin_effective_treated_share_of_stock": float(
            share_treated * owner_share),
        "note": (
            "Landlord possession claims can only fall among the RENTER "
            "subset of treated households and mortgage claims only among "
            "the OWNER-OCCUPIER subset (and only the mortgaged part of it), "
            "so the per-margin dilution factor is NOT the 5.81% treated "
            "share of stock for either margin. Correcting for the tenure "
            "mix makes both margins LESS detectable, not more: it "
            "strengthens the underpowered-design conclusion.")}}
print(f"    -> renter share {100 * renter_share:.1f}%, owner-occupier "
      f"{100 * owner_share:.1f}%")
print(f"    -> effective treated share for the LANDLORD margin: "
      f"{100 * share_treated * renter_share:.2f}% of stock (vs "
      f"{100 * share_treated:.2f}% unadjusted)")

# ==========================================================================
# U. STATIC-PREDICTOR CLAIM ACROSS ALL SIX PANEL EDITIONS (round-2 R1 M8)
# ==========================================================================
print("\n=== U. Static-predictor claim: all six editions, not just 2026 ===")
# §5.1's "no direct pathway" argument rests on the sub-regional model's
# predictors being static attributes retrofit cannot change. Rev 3 verified
# this against the 2026 edition ONLY, whose wording is "the LILEE fuel
# poverty model CURRENTLY uses...". The panel spans data years 2019-2024,
# published across the 2021-2026 editions. Check every one.
EFF_TERMS = ["epc", "sap", "fpeer", "energy efficiency", "insulation",
             "efficiency rating", "energy performance", "retrofit",
             "boiler", "heating", "central heating"]
# "Low Income Low Energy Efficiency (LILEE)" is the METRIC'S NAME. Every
# occurrence of "energy efficiency" in these documents is inside that name,
# so the raw term count would flag the metric's own title as if it were a
# model input. Strip the name before counting; the question is whether an
# efficiency variable enters the MODEL, not whether the metric is named.
METRIC_NAME = re.compile(r"low income low energy efficiency|lilee",
                         re.IGNORECASE)
# Bullet lists are rendered with different glyphs across editions: the
# 2023-2026 editions use U+2022, but the 2021 and 2022 editions use U+F0B7
# — a Symbol-font bullet in the Unicode private-use area, which pypdf
# passes through verbatim. Missing it silently collapses the whole list
# into a single candidate, so the glyph set is asserted, not assumed.
BULLET = re.compile("[\u2022\u25cf\u00b7\uf0b7]")
WORD_NUM = {"four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8}
EDITIONS = {"2021": 2019, "2022": 2020, "2023": 2021, "2024": 2022,
            "2025": 2023, "2026": 2024}
STATIC_PREDICTORS = {
    "tenure": "Tenure (Experian)",
    "dwelling age": "Dwelling age (Experian)",
    "household composition": "Household composition (Experian)",
    "mosaic": "Mosaic household classification by postcode (Experian)",
    "dwelling type": "Dwelling type (Experian)",
    "region": "Government office region (Experian)",
    "employment": "Employment status, proportion in full-time employment "
                  "per COA (2011 Census)",
    "qualification": "Proportion of households with no qualifications per "
                     "COA (2011 Census)",
}
ed_tab = {}
for ed, data_year in EDITIONS.items():
    f = os.path.join(RAW, f"fp_subregional_methodology_{ed}ed.pdf")
    r = PdfReader(f)
    txt = re.sub(r"\s+", " ", "\n".join((p.extract_text() or "")
                                        for p in r.pages))
    lo = txt.lower()
    # Parse the model's variable list: find the stated COUNT, then take
    # exactly that many bullets. A fixed character window would swallow the
    # editions' change-notes ("...replaces employment status which was used
    # in previous years") and over-count the predictor set.
    m = re.search(r"following (\w+) variables", lo)
    n_stated = WORD_NUM.get(m.group(1)) if m else None
    preds, block = [], ""
    if m:
        after = txt[m.end():]
        # the intro clause before the list runs to the colon; in the 2026
        # edition it is ~110 chars ("...the first five of which are derived
        # from public and commercial sources, to predict...").
        colon = after.find(":")
        if 0 <= colon < 200:
            after = after[colon + 1:]
        cands = [b.strip(" -\u2013\u2014\u2022\uf0b7") for b in BULLET.split(after)]
        cands = [c for c in cands if len(c) > 3][:n_stated]
        # Guard: if the edition's bullet glyph is not in BULLET, the split
        # returns one blob and the predictor list silently collapses to a
        # single bogus entry. Fail loudly instead.
        if len(cands) != n_stated:
            raise ValueError(
                f"{ed} edition: document states {n_stated} variables but "
                f"{len(cands)} bullets parsed — unrecognised bullet glyph? "
                f"First 120 chars: {after[:120]!r}")
        block = " | ".join(cands)
        for c in cands:
            cl = c.lower()
            # match on the EARLIEST-occurring key, not dict order: a bullet
            # names its variable first ("Employment status - proportion of
            # households in COA with...") and incidental words later.
            hits = [(cl.find(k), STATIC_PREDICTORS[k])
                    for k in STATIC_PREDICTORS if k in cl]
            preds.append(min(hits)[1] if hits
                         else f"UNRECOGNISED: {c[:60]}")
    # efficiency terms, with the metric's own name removed first
    stripped = METRIC_NAME.sub(" ", lo)
    counts = {t: stripped.count(t) for t in EFF_TERMS}
    n_eff = sum(counts.values())
    # the regional-constraint step is stated with different wording across
    # editions: "constrained to the regional fuel poverty totals" (2023+) vs
    # the consolidation step "match the published regional totals" (2021-22).
    constraint = any(p in lo for p in
                     ["constrained to the regional",
                      "match the published regional totals",
                      "constrained to published regional totals"])
    unrecognised = [p for p in preds if p.startswith("UNRECOGNISED")]
    ed_tab[ed] = {
        "data_year": data_year, "n_pages": len(r.pages),
        "n_variables_stated_in_document": n_stated,
        "predictors_parsed_from_model_block": preds,
        "n_predictors_parsed": len(preds),
        "raw_bullet_text": block,
        "efficiency_term_counts_metric_name_stripped": counts,
        "any_efficiency_term_as_model_input": bool(n_eff > 0),
        "regional_constraint_stated": bool(constraint),
        "all_parsed_predictors_recognised_static": bool(not unrecognised),
        "all_predictors_static_wrt_retrofit": bool(n_eff == 0
                                                   and not unrecognised)}
    print(f"  {ed} edition ({data_year} data, {len(r.pages)}pp): document "
          f"states {n_stated} variables; parsed {len(preds)}")
    for p in preds:
        print(f"       - {p}")
    print(f"     efficiency/retrofit terms as model inputs (LILEE name "
          f"stripped): {n_eff}")
    print(f"     regional constraint stated: {constraint}")
res["U_methodology_editions"] = ed_tab
all_static = all(v["all_predictors_static_wrt_retrofit"]
                 for v in ed_tab.values())
all_constrained = all(v["regional_constraint_stated"] for v in ed_tab.values())
res["U_static_predictor_claim_holds_across_panel"] = bool(all_static)
res["U_regional_constraint_holds_across_panel"] = bool(all_constrained)
res["U_verdict"] = (
    "The static-predictor claim HOLDS across all six editions spanning the "
    "panel (2021-2026 editions, data years 2019-2024). Not one edition's "
    "methodology document contains a single occurrence of EPC, SAP, FPEER, "
    "'energy efficiency', 'efficiency rating', 'energy performance', "
    "insulation, retrofit, boiler or heating as a model input, and every "
    "edition states the regional-constraint step. The predictor SET does "
    "change across editions (seven variables in the 2021 and 2022 editions, "
    "six from 2023; 'no qualifications' -> 'employment status' at the 2022 "
    "edition; 'employment status' -> 'government office region' at the 2026 "
    "edition), and DESNZ itself warns the 2021->2022 change means "
    "'it is not reliable to monitor year on year trends'. But every "
    "predictor in every edition is a static dwelling/household/area "
    "attribute that a retrofit does not change. §5.1's 'no direct pathway' "
    "claim is therefore NOT bounded to the verified year — it holds "
    "uniformly across the estimation window, and the wording 'currently "
    "uses' in the 2026 edition understates its own stability.")
res["U_predictor_set_changes"] = {
    "2021ed_and_2022ed": "seven variables",
    "2023ed_onward": "six variables",
    "2022ed_change": ("'proportion of households with no qualifications' "
                      "replaced by 'employment status' — DESNZ states this "
                      "means year-on-year trends are not reliably "
                      "monitorable"),
    "2026ed_change": ("'employment status' replaced by 'government office "
                      "region'; predictor set 'newly determined for this "
                      "year's statistics'"),
    "materiality_for_this_paper": (
        "None of the changes introduces an efficiency-linked input, so the "
        "transmission argument is unaffected. The instability is itself "
        "evidence for the paper's broader point about the indicator's "
        "fitness as an evaluation outcome.")}
print(f"\n  -> static-predictor claim holds in ALL six editions? {all_static}")
print(f"  -> regional constraint stated in all six editions? "
      f"{all_constrained}")

# ==========================================================================
# V. LEVY INCIDENCE BY INCOME DECILE (round-2 R1 MAJOR 6)
# ==========================================================================
print("\n=== V. Levy incidence by income decile (R1 MAJOR 6) ===")
# Rev 3 declined to sign the levy's distributional effect, citing the need
# for consumption-by-income-decile data. R1 is right that the ONS Family
# Spending decile tables are published under OGL and permit a first-order
# calculation with no microdata access. Compute it.
fs = pd.read_excel(os.path.join(RAW, "ons_family_spending_wb1_fye2025.xlsx"),
                   sheet_name="3.1", header=None)


# Decile columns are 4..13; column 14 is the all-households mean and
# columns 0-1 carry the COICOP code and the label (e.g. "4.4",
# "Electricity, gas and other fuels"). Slicing by position rather than by
# "first ten numerics" matters: the COICOP code 4.4 is itself numeric and
# would otherwise be read as decile 1's energy expenditure.
DEC_COLS = slice(4, 14)


def fs_row(match):
    for i in range(len(fs)):
        lab = " ".join(str(v) for v in fs.iloc[i, :2] if pd.notna(v))
        if match.lower() in lab.lower():
            vals = [pd.to_numeric(str(v).replace(",", ""), errors="coerce")
                    for v in fs.iloc[i, DEC_COLS]]
            if any(pd.isna(v) for v in vals):
                raise ValueError(f"{match}: non-numeric in decile columns")
            return [float(v) for v in vals]
    raise ValueError(match)


income = fs_row("Mean of group (£ per week)")
energy = fs_row("Electricity, gas and other fuels")
print(f"  Family Spending FYE2025 T3.1 (UK, disposable income deciles):")
print(f"    mean disposable income £/wk: {income}")
print(f"    energy expenditure £/wk:     {energy}")

levy_per_hh_year = float(rt["N_levy"]["recent_mean_per_household_gbp"])
levy_per_hh_week = levy_per_hh_year / 52.0
print(f"  ECO levy (Section N, 2023-25 mean): £{levy_per_hh_year:.2f} per "
      f"household-year = £{levy_per_hh_week:.3f}/week")

energy_mean = float(np.mean(energy))
inc_tab = {}
for i in range(10):
    flat = levy_per_hh_week
    prop = levy_per_hh_week * (energy[i] / energy_mean)
    inc_tab[f"decile_{i + 1}"] = {
        "mean_disposable_income_gbp_week": float(income[i]),
        "energy_expenditure_gbp_week": float(energy[i]),
        "energy_share_of_income_pct": float(100 * energy[i] / income[i]),
        "levy_flat_gbp_week": float(flat),
        "levy_flat_pct_of_income": float(100 * flat / income[i]),
        "levy_proportional_gbp_week": float(prop),
        "levy_proportional_pct_of_income": float(100 * prop / income[i])}
print("\n  decile | income/wk | energy/wk | energy %inc | levy(flat) %inc | "
      "levy(prop) %inc")
for k, v in inc_tab.items():
    print(f"  {k:9s} | {v['mean_disposable_income_gbp_week']:8.0f} | "
          f"{v['energy_expenditure_gbp_week']:8.2f} | "
          f"{v['energy_share_of_income_pct']:10.2f}% | "
          f"{v['levy_flat_pct_of_income']:14.4f}% | "
          f"{v['levy_proportional_pct_of_income']:14.4f}%")

d1_flat = inc_tab["decile_1"]["levy_flat_pct_of_income"]
d10_flat = inc_tab["decile_10"]["levy_flat_pct_of_income"]
d1_prop = inc_tab["decile_1"]["levy_proportional_pct_of_income"]
d10_prop = inc_tab["decile_10"]["levy_proportional_pct_of_income"]
regressive_flat = d1_flat > d10_flat
regressive_prop = d1_prop > d10_prop
res["V_levy_incidence"] = {
    "source": ("ONS Family Spending workbook 1, FYE 2025, Table 3.1 "
               "(detailed household expenditure by disposable income decile "
               "group), UK. Open Government Licence v3.0."),
    "levy_per_household_year_gbp": levy_per_hh_year,
    "levy_per_household_week_gbp": float(levy_per_hh_week),
    "by_decile": inc_tab,
    "flat_pass_through": {
        "decile1_pct_of_income": float(d1_flat),
        "decile10_pct_of_income": float(d10_flat),
        "ratio_d1_over_d10": float(d1_flat / d10_flat),
        "regressive": bool(regressive_flat)},
    "energy_expenditure_proportional_pass_through": {
        "decile1_pct_of_income": float(d1_prop),
        "decile10_pct_of_income": float(d10_prop),
        "ratio_d1_over_d10": float(d1_prop / d10_prop),
        "regressive": bool(regressive_prop)},
    "energy_share_of_income_decile1_pct": float(
        inc_tab["decile_1"]["energy_share_of_income_pct"]),
    "energy_share_of_income_decile10_pct": float(
        inc_tab["decile_10"]["energy_share_of_income_pct"]),
    "sign": ("REGRESSIVE under both bracketing pass-through assumptions"
             if regressive_flat and regressive_prop else "AMBIGUOUS"),
    "caveats": (
        "(1) Family Spending is UK; the ECO levy is GB-wide and the "
        "fuel-poverty outcome is England-only. (2) These are BAND "
        "calculations under two bracketing pass-through assumptions, not an "
        "estimated incidence model: actual supplier pass-through by tariff "
        "type and payment method is not published. (3) This signs the LEVY "
        "arm only. The NET distributional effect (delivery benefits minus "
        "levy incidence by decile) remains uncomputable, because benefit "
        "incidence at household level is not available in open data — see "
        "BLOCKERS. (4) Decile means are of gross-of-levy income, so the "
        "levy shares are first-order approximations."),
    "interpretation": (
        "The levy is regressive as a share of income under BOTH bracketing "
        "assumptions, and for the same reason in each: energy expenditure "
        "shares fall steeply with income, so even a levy that scales "
        "perfectly with consumption takes a larger income share from poorer "
        "households. Under flat per-household pass-through it is regressive "
        "by construction. The sign is therefore robust to the pass-through "
        "assumption; only the magnitude moves.")}
print(f"\n  -> energy is {inc_tab['decile_1']['energy_share_of_income_pct']:.1f}% "
      f"of decile-1 income vs "
      f"{inc_tab['decile_10']['energy_share_of_income_pct']:.1f}% of "
      f"decile-10 income")
print(f"  -> levy as % of income, flat pass-through: "
      f"D1 {d1_flat:.4f}% vs D10 {d10_flat:.4f}% "
      f"(ratio {d1_flat / d10_flat:.1f}x) -> regressive: {regressive_flat}")
print(f"  -> levy as % of income, consumption-proportional pass-through: "
      f"D1 {d1_prop:.4f}% vs D10 {d10_prop:.4f}% "
      f"(ratio {d1_prop / d10_prop:.1f}x) -> regressive: {regressive_prop}")
print(f"  -> SIGN: {res['V_levy_incidence']['sign']}")

# ==========================================================================
with open(os.path.join(PROC, "round2_summary.json"), "w") as f:
    json.dump(res, f, indent=2, default=str)
print("\nSaved round2_summary.json")

xs = res.get("round2_referee_crosschecks", {})
n_dis = sum(1 for v in xs.values() if v["verdict"] == "DISAGREE")
print(f"\nReferee cross-checks: {len(xs)} checked, {n_dis} DISAGREE")
for k, v in xs.items():
    if v["verdict"] == "DISAGREE":
        print(f"  DISAGREE {k}: mine={v['computed']:.4f} vs "
              f"{v['referee']}={v['referee_stated']:.4f}")
