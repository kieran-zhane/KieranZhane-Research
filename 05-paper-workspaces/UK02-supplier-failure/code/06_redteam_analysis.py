#!/usr/bin/env python3
"""06_redteam_analysis.py, Rev 3 computations demanded by the G5 red team.

Rev 4 note (adversarial protocol v2): R4 below deletes one admissible crisis window.
It is one member of the 33-member deletion family enumerated in code/v2/a3_leaveout_windows.py,
not a decisive robustness result; 7 of the 33 members return p >= 0.05. R9's composition
covariate is a deterministic function of the exposure offset and carries no cohort or
frailty content (see code/v2/a2_composition.py and Section 6.4).

Every referee-supplied expected value is RE-COMPUTED here from the committed data,
never adopted on trust; the script prints my value beside the referee's and flags
agreement/disagreement automatically.

Sections
  R1  covariate definition: signed vs clipped (shortfall-only) squeeze
  R2  margin restriction: cost and allowance as separate covariates; Wald test
  R3  collinearity done right: mu-weighted correlation; joint-HR instability
  R4  M2a excluding one admissible crisis window (one member of the 33-window family)
  R5  early-warning re-scoping: L1b excluding the crisis window
  R6  inference: HAC (Newey-West) and moving-block bootstrap
  R7  scan-corrected concentration p-value
  R8  momentum horse race (cap-free trailing-average momentum vs the cap squeeze)
  R9  the 2022 counterexample: hazard dispersion at equal squeeze; the exposure covariate;
      quarter-by-quarter audit of the "2022 resets raised the allowance" claim
  R10 negative binomial with ESTIMATED alpha
  R11 identification simulation (gas-only DGP vs squeeze-only DGP)

Primary exposure convention is START-of-quarter (SOQ) per adjudication A10.7;
EOQ reported alongside.
"""
import pathlib
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats

warnings.filterwarnings("ignore")
rng = np.random.default_rng(20260716)

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RAW = ROOT / "data" / "raw"

CRISIS = (pd.Period("2021Q3", "Q"), pd.Period("2022Q1", "Q"))  # quarters covering Aug-21..Feb-22


def cmp(label, mine, ref, tol=0.06):
    """Print my computed value against the referee's expected value."""
    if ref is None:
        print(f"    {label}: mine = {mine:.4g}  (no referee value)")
        return
    rel = abs(mine - ref) / max(abs(ref), 1e-12)
    tag = "AGREE" if rel <= tol else "*** DISAGREE ***"
    print(f"    {label}: mine = {mine:.4g} | referee = {ref:.4g} | {tag} (rel diff {rel:.1%})")


def load():
    cq = pd.read_csv(PROC / "census_quarterly.csv")
    cq["quarter"] = pd.PeriodIndex(cq["quarter"], freq="Q")
    cq = cq[(cq["quarter"] >= "2016Q1") & (cq["quarter"] <= "2025Q4")].reset_index(drop=True)
    cq["cap_in_force"] = cq["cap_in_force"].fillna(False).astype(int)
    # signed squeeze (as published in Rev 1/2): positive = shortfall
    cq["squeeze_500"] = (-cq["cap_squeeze_gbp"].fillna(0)) / 500.0
    # clipped: shortfall only, 0 when the allowance is in surplus or pre-cap
    cq["squeeze_clip_500"] = np.where(cq["squeeze_500"] > 0, cq["squeeze_500"], 0.0)
    cq["surplus_500"] = np.where(cq["squeeze_500"] < 0, -cq["squeeze_500"], 0.0)
    cq["gas_50gbp"] = cq["gas_gbp_mwh"] / 50.0
    cq["cost_500"] = cq["market_wholesale_cost_gbp"] / 500.0
    cq["allow_500"] = cq["cap_wholesale_gbp"].fillna(0) / 500.0
    cq["mom6_500"] = cq["momentum_gap6_gbp"] / 500.0
    cq["mom12_500"] = cq["momentum_gap12_gbp"] / 500.0
    for c in ["gas_50gbp", "squeeze_500", "squeeze_clip_500", "mom6_500", "mom12_500"]:
        cq[c + "_l1"] = cq[c].shift(1)
        cq[c + "_l2"] = cq[c].shift(2)
    # entrant-pool share of the at-risk pool = max(0, 1 - 40/N), a function of N
    cq["entrant_share_soq"] = (cq["entrant_pool_soq"] / cq["active_suppliers_soq"]) * 10.0
    cq["in_crisis"] = ((cq["quarter"] >= CRISIS[0]) & (cq["quarter"] <= CRISIS[1])).astype(int)
    return cq


def fit(formula, data, offset_col, family=None, cov="HC0", cov_kwds=None):
    fam = family or sm.families.Poisson()
    raw = formula.replace("~", "+").replace("*", "+").replace(":", "+")
    terms = sorted({t.strip() for t in raw.split("+")} - {"", "1"})
    dd = data.dropna(subset=terms + [offset_col]).copy()
    m = smf.glm(formula, data=dd, family=fam, offset=np.log(dd[offset_col]))
    res = m.fit(cov_type=cov, cov_kwds=cov_kwds) if cov_kwds else m.fit(cov_type=cov)
    return res, dd


def hr(res, term):
    ci = res.conf_int()
    return (np.exp(res.params[term]), np.exp(ci.loc[term, 0]),
            np.exp(ci.loc[term, 1]), res.pvalues[term])


def line(tag, res, term):
    h, lo, hi, p = hr(res, term)
    print(f"    {tag:<46} HR = {h:7.3f}  (95% CI {lo:6.3f}-{hi:8.3f})  p = {p:.3g}")
    return h


d = load()
OFFS = [("active_suppliers_soq", "SOQ"), ("active_suppliers", "EOQ")]

print("=" * 96)
print("R1. THE COVARIATE DEFINITION: signed vs clipped (referees 1 & 2, adjudication A10.3)")
print("=" * 96)
print(f"  signed squeeze_500 range: {d['squeeze_500'].min():.2f} to {d['squeeze_500'].max():.2f}; "
      f"negative in {(d['squeeze_500'] < 0).sum()}/{len(d)} quarters "
      f"(referee: -4.21 to +1.95, 22/40 negative)")
cmp("min(signed)", d["squeeze_500"].min(), -4.21)
cmp("max(signed)", d["squeeze_500"].max(), 1.95)
for off, tag in OFFS:
    m, dd = fit("failures_domestic ~ squeeze_500 + cap_in_force", d, off)
    line(f"M2a signed  [{tag}]", m, "squeeze_500")
    mc, dd = fit("failures_domestic ~ squeeze_clip_500 + cap_in_force", d, off)
    h = line(f"M2a CLIPPED (shortfall only) [{tag}]", mc, "squeeze_clip_500")
    cmp(f"M2a-clip {tag}", h, 3.31 if tag == "SOQ" else 3.76)
# split specification: shortfall and surplus separately (R2 MAJOR 1)
for off, tag in OFFS:
    ms, dd = fit("failures_domestic ~ squeeze_clip_500 + surplus_500 + cap_in_force", d, off)
    line(f"split: shortfall arm [{tag}]", ms, "squeeze_clip_500")
    line(f"split: surplus arm  [{tag}]", ms, "surplus_500")

print()
print("=" * 96)
print("R2. THE MARGIN RESTRICTION: cost and allowance separately (adjudication A10: THE FINDING)")
print("=" * 96)
print("  Sample: cap era only (2019Q1+), where both components are observed; the pure-margin")
print("  restriction is beta_cost + beta_allowance = 0 (equal and opposite).")
cap_era = d[d["cap_in_force"] == 1].copy()
for off, tag in OFFS:
    m, dd = fit("failures_domestic ~ cost_500 + allow_500", cap_era, off)
    hc = line(f"cost, per +GBP500/yr [{tag}]", m, "cost_500")
    ha = line(f"allowance, per +GBP500/yr [{tag}]", m, "allow_500")
    cmp(f"cost HR {tag}", hc, 3.19 if tag == "SOQ" else 3.67)
    cmp(f"allowance HR {tag}", ha, 0.07 if tag == "SOQ" else 0.06, tol=0.20)
    w = m.wald_test("cost_500 + allow_500 = 0", scalar=True)
    print(f"    Wald test of pure-margin restriction (b_cost + b_allow = 0) [{tag}]: "
          f"chi2 = {float(w.statistic):.3f}, p = {float(w.pvalue):.4g}")
    cmp(f"restriction p {tag}", float(w.pvalue), 0.003 if tag == "SOQ" else 0.002, tol=0.60)
    print(f"    |log HR| allowance = {abs(np.log(ha)):.3f}  vs  |log HR| cost = {abs(np.log(hc)):.3f} "
          f"-> ratio {abs(np.log(ha))/abs(np.log(hc)):.2f}x")
    print(f"      (adjudication A10: allowance ~2.8 vs cost ~1.16 => the ALLOWANCE is the dominant lever)")

print()
print("=" * 96)
print("R3. COLLINEARITY DONE RIGHT: mu-weighted correlation + joint-HR instability")
print("=" * 96)
for off, tag in OFFS:
    m2, dd = fit("failures_domestic ~ gas_50gbp + squeeze_500 + cap_in_force", d, off)
    mu = m2.fittedvalues
    g, s = dd["gas_50gbp"], dd["squeeze_500"]
    wm_g = np.average(g, weights=mu); wm_s = np.average(s, weights=mu)
    cov = np.average((g - wm_g) * (s - wm_s), weights=mu)
    wcorr = cov / np.sqrt(np.average((g - wm_g) ** 2, weights=mu)
                          * np.average((s - wm_s) ** 2, weights=mu))
    unw = np.corrcoef(g, s)[0, 1]
    print(f"  [{tag}] unweighted corr(gas, squeeze) = {unw:.3f} | "
          f"mu-WEIGHTED corr = {wcorr:.3f}")
    if tag == "EOQ":
        cmp("weighted corr", wcorr, 0.97, tol=0.05)
    top = dd.assign(mu=mu).nlargest(2, "mu")[["quarter", "mu"]]
    print(f"       share of total fitted mu in the top 2 quarters "
          f"({', '.join(str(q) for q in top['quarter'])}): {top['mu'].sum()/mu.sum():.1%}")

print("\n  Joint-model (M2) squeeze HR across defensible specifications [EOQ]:")
spec_hrs = {}
m, _ = fit("failures_domestic ~ gas_50gbp + squeeze_500 + cap_in_force", d, "active_suppliers")
spec_hrs["signed Poisson"] = line("signed, Poisson", m, "squeeze_500")
m, _ = fit("failures_domestic ~ gas_50gbp + squeeze_clip_500 + cap_in_force", d, "active_suppliers")
spec_hrs["clipped Poisson"] = line("clipped, Poisson", m, "squeeze_clip_500")
cmp("joint clipped", spec_hrs["clipped Poisson"], 23.97, tol=0.15)
m, _ = fit("failures_domestic ~ gas_50gbp + squeeze_500 + cap_in_force", d, "active_suppliers",
           family=sm.families.NegativeBinomial(alpha=1.0))
spec_hrs["NB alpha=1"] = line("signed, NB(alpha=1)", m, "squeeze_500")

print()
print("=" * 96)
print("R4. M2a EXCLUDING ONE ADMISSIBLE CRISIS WINDOW (one member of the 33-window family)")
print("=" * 96)
no_crisis = d[d["in_crisis"] == 0].copy()
print(f"  sample: {len(no_crisis)} quarters, {int(no_crisis['failures_domestic'].sum())} failures "
      f"(dropping {int(d['in_crisis'].sum())} crisis quarters holding "
      f"{int(d.loc[d['in_crisis']==1,'failures_domestic'].sum())} failures)")
for off, tag in OFFS:
    m, dd = fit("failures_domestic ~ squeeze_500 + cap_in_force", no_crisis, off)
    h = line(f"M2a excl. crisis window [{tag}]", m, "squeeze_500")
    cmp(f"M2a no-crisis {tag}", h, 1.66 if tag == "SOQ" else 1.68, tol=0.12)
# also drop only 2021Q4
no_q4 = d[d["quarter"] != pd.Period("2021Q4", "Q")]
for off, tag in OFFS:
    m, dd = fit("failures_domestic ~ squeeze_500 + cap_in_force", no_q4, off)
    line(f"M2a excl. 2021Q4 only [{tag}]", m, "squeeze_500")

print()
print("=" * 96)
print("R5. EARLY-WARNING RE-SCOPING: does the lagged signal survive without the episode?")
print("=" * 96)
for off, tag in OFFS:
    m, dd = fit("failures_domestic ~ squeeze_500_l1 + cap_in_force", d, off)
    line(f"L1b full sample [{tag}]", m, "squeeze_500_l1")
m, dd = fit("failures_domestic ~ squeeze_500_l1 + cap_in_force", no_crisis, "active_suppliers_soq")
h, lo, hi, p = hr(m, "squeeze_500_l1")
line("L1b EXCLUDING crisis window [SOQ]", m, "squeeze_500_l1")
cmp("L1b no-crisis HR", h, 1.16, tol=0.20)
cmp("L1b no-crisis p", p, 0.42, tol=0.45)
m, dd = fit("failures_domestic ~ squeeze_500_l2 + cap_in_force", no_crisis, "active_suppliers_soq")
line("L2b EXCLUDING crisis window [SOQ]", m, "squeeze_500_l2")
m, dd = fit("failures_domestic ~ squeeze_500_l1 + cap_in_force", no_q4, "active_suppliers_soq")
line("L1b excl. 2021Q4 only [SOQ]", m, "squeeze_500_l1")

print()
print("=" * 96)
print("R6. INFERENCE: HAC (Newey-West) and moving-block bootstrap")
print("=" * 96)
for off, tag in OFFS:
    m_hc0, dd = fit("failures_domestic ~ squeeze_500 + cap_in_force", d, off)
    resid = m_hc0.resid_pearson
    ac1 = pd.Series(resid).autocorr(1)
    print(f"  [{tag}] M2a Pearson-residual lag-1 autocorrelation = {ac1:.3f}")
    m_hac, _ = fit("failures_domestic ~ squeeze_500 + cap_in_force", d, off,
                   cov="HAC", cov_kwds={"maxlags": 4, "use_correction": True})
    line(f"M2a HC0 [{tag}]", m_hc0, "squeeze_500")
    line(f"M2a HAC(4) [{tag}]", m_hac, "squeeze_500")
for spec, term in [("failures_domestic ~ squeeze_500_l1 + cap_in_force", "squeeze_500_l1"),
                   ("failures_domestic ~ squeeze_500_l2 + cap_in_force", "squeeze_500_l2")]:
    m_hc0, _ = fit(spec, d, "active_suppliers_soq")
    m_hac, _ = fit(spec, d, "active_suppliers_soq", cov="HAC",
                   cov_kwds={"maxlags": 4, "use_correction": True})
    line(f"{term} HC0 [SOQ]", m_hc0, term)
    line(f"{term} HAC(4) [SOQ]", m_hac, term)

# moving-block bootstrap (block length 4 quarters) for M2a and L1b
def block_boot(formula, term, data, offset_col, B=2000, L=4):
    base, dd = fit(formula, data, offset_col)
    n = len(dd)
    idx = np.arange(n)
    coefs = []
    nblocks = int(np.ceil(n / L))
    for _ in range(B):
        starts = rng.integers(0, n - L + 1, size=nblocks)
        take = np.concatenate([idx[s:s + L] for s in starts])[:n]
        bs = dd.iloc[take]
        if bs["failures_domestic"].sum() < 3:
            continue
        try:
            r = smf.glm(formula, data=bs, family=sm.families.Poisson(),
                        offset=np.log(bs[offset_col])).fit()
            coefs.append(r.params[term])
        except Exception:
            continue
    c = np.array(coefs)
    return np.exp(base.params[term]), np.exp(np.percentile(c, [2.5, 97.5])), len(c)

for formula, term, label in [
        ("failures_domestic ~ squeeze_500 + cap_in_force", "squeeze_500", "M2a"),
        ("failures_domestic ~ squeeze_500_l1 + cap_in_force", "squeeze_500_l1", "L1b")]:
    pt, ci, nb = block_boot(formula, term, d, "active_suppliers_soq")
    print(f"  moving-block bootstrap (L=4, {nb} reps) {label} [SOQ]: "
          f"HR = {pt:.3f}, 95% CI {ci[0]:.3f}-{ci[1]:.3f}"
          f"{'  <-- CI includes 1' if ci[0] <= 1 <= ci[1] else ''}")

print()
print("=" * 96)
print("R7. SCAN-CORRECTED CONCENTRATION p (referee 2 m1)")
print("=" * 96)
ev = pd.read_csv(RAW / "supplier_failures.csv", parse_dates=["failure_date"])
dom = ev[ev["domestic_supplier"]].copy()
dom["month"] = dom["failure_date"].dt.to_period("M")
months = pd.period_range("2016-01", "2025-12", freq="M")
n_tot = len(dom)
for off, tag in OFFS:
    # monthly exposure = that quarter's count (constant within quarter)
    expo = {}
    for m_ in months:
        q = m_.asfreq("Q")
        v = d.loc[d["quarter"] == q, off]
        expo[m_] = float(v.iat[0]) if len(v) and pd.notna(v.iat[0]) else np.nan
    sm_tot = np.nansum(list(expo.values()))
    best = None
    nwin = 0
    for i in range(len(months) - 6):
        win = months[i:i + 7]
        nwin += 1
        k = int(((dom["month"] >= win[0]) & (dom["month"] <= win[-1])).sum())
        e = np.nansum([expo[m_] for m_ in win])
        p0 = e / sm_tot
        pv = stats.binomtest(k, n_tot, p0, alternative="greater").pvalue
        if best is None or pv < best[0]:
            best = (pv, str(win[0]), str(win[-1]), k, e)
    pv, lo, hi, k, e = best
    print(f"  [{tag}] scanned {nwin} seven-month windows; argmin p = {lo}..{hi} "
          f"({k}/{n_tot} failures, exposure {e:.0f} supplier-months)")
    print(f"       raw p = {pv:.3g}; Bonferroni x {nwin} => p_corrected = {min(1.0, pv*nwin):.3g}")
    if tag == "EOQ":
        cmp("scan-corrected p (EOQ)", min(1.0, pv * nwin), 2.6e-20, tol=0.35)
    else:
        cmp("scan-corrected p (SOQ)", min(1.0, pv * nwin), 1.7e-17, tol=0.35)

print()
print("=" * 96)
print("R8. THE MOMENTUM HORSE RACE (referees 1 & 3; adjudication A10.10)")
print("=" * 96)
print("  momentum = market wholesale cost - its strictly-backward trailing average,")
print("  same GBP/yr basis, defined over the FULL 2016-2025 sample (squeeze == 0 pre-cap).")
print(f"  corr(squeeze_500, mom6_500) = {d['squeeze_500'].corr(d['mom6_500']):.3f}; "
      f"corr(squeeze_500, mom12_500) = {d['squeeze_500'].corr(d['mom12_500']):.3f}")
cap_only = d[d["cap_in_force"] == 1]
print(f"  within the cap era only: corr(squeeze, mom6) = "
      f"{cap_only['squeeze_500'].corr(cap_only['mom6_500']):.3f}")
for off, tag in OFFS:
    print(f"\n  --- [{tag}]")
    ms, dd = fit("failures_domestic ~ squeeze_500 + cap_in_force", d, off)
    line("A: squeeze only (M2a)", ms, "squeeze_500")
    m6, dd6 = fit("failures_domestic ~ mom6_500", d, off)
    line("B: momentum-6m only (cap-free)", m6, "mom6_500")
    m12, dd12 = fit("failures_domestic ~ mom12_500", d, off)
    line("C: momentum-12m only (cap-free)", m12, "mom12_500")
    mb6, ddb = fit("failures_domestic ~ squeeze_500 + mom6_500 + cap_in_force", d, off)
    line("D: HORSE RACE squeeze vs mom6 -> squeeze", mb6, "squeeze_500")
    line("D: HORSE RACE squeeze vs mom6 -> mom6", mb6, "mom6_500")
    mb12, _ = fit("failures_domestic ~ squeeze_500 + mom12_500 + cap_in_force", d, off)
    line("E: HORSE RACE squeeze vs mom12 -> squeeze", mb12, "squeeze_500")
    line("E: HORSE RACE squeeze vs mom12 -> mom12", mb12, "mom12_500")
    print(f"    AIC: squeeze-only {ms.aic:.1f} | mom6-only {m6.aic:.1f} | mom12-only {m12.aic:.1f} "
          f"| squeeze+mom6 {mb6.aic:.1f} | squeeze+mom12 {mb12.aic:.1f}")
    win6 = "MOMENTUM-6m" if m6.aic < ms.aic else "SQUEEZE"
    win12 = "MOMENTUM-12m" if m12.aic < ms.aic else "SQUEEZE"
    print(f"    -> lower AIC wins: vs mom6 the winner is {win6} "
          f"(dAIC = {ms.aic - m6.aic:+.1f} for squeeze); vs mom12 the winner is {win12} "
          f"(dAIC = {ms.aic - m12.aic:+.1f}).")

print()
print("-" * 96)
print("R8b. HORSE-RACE DIAGNOSTICS: applying to myself the standard referee 2 imposed on M2")
print("-" * 96)
print("  The head-to-head coefficients (spec D/E) are only interpretable if squeeze and momentum")
print("  are not effectively collinear where the Poisson likelihood carries its information.")
for off, tag in OFFS:
    mb6, ddb = fit("failures_domestic ~ squeeze_500 + mom6_500 + cap_in_force", d, off)
    mu = mb6.fittedvalues
    a, b = ddb["squeeze_500"], ddb["mom6_500"]
    wa, wb = np.average(a, weights=mu), np.average(b, weights=mu)
    wc = (np.average((a - wa) * (b - wb), weights=mu)
          / np.sqrt(np.average((a - wa) ** 2, weights=mu) * np.average((b - wb) ** 2, weights=mu)))
    print(f"  [{tag}] corr(squeeze, mom6): unweighted {a.corr(b):.3f} | mu-WEIGHTED {wc:.3f}")

print("\n  Horse race restricted to the CAP ERA only (2019Q1+), where the squeeze is a")
print("  meaningful regulatory object rather than a definitional zero:")
for off, tag in OFFS:
    ms, _ = fit("failures_domestic ~ squeeze_500", cap_era, off)
    m6, _ = fit("failures_domestic ~ mom6_500", cap_era, off)
    mb, _ = fit("failures_domestic ~ squeeze_500 + mom6_500", cap_era, off)
    line(f"cap-era squeeze only [{tag}]", ms, "squeeze_500")
    line(f"cap-era mom6 only [{tag}]", m6, "mom6_500")
    line(f"cap-era joint -> squeeze [{tag}]", mb, "squeeze_500")
    line(f"cap-era joint -> mom6 [{tag}]", mb, "mom6_500")
    print(f"    AIC cap-era: squeeze {ms.aic:.1f} | mom6 {m6.aic:.1f} -> "
          f"winner {'MOMENTUM' if m6.aic < ms.aic else 'SQUEEZE'} (dAIC {ms.aic - m6.aic:+.1f})")

print("\n  Does momentum's advantage come from the PRE-CAP era (where squeeze == 0 by")
print("  construction and cannot explain the 2016-2018 failures)? Same race, pre-cap only:")
pre_cap = d[d["cap_in_force"] == 0]
print(f"    pre-cap sample: {len(pre_cap)} quarters, "
      f"{int(pre_cap['failures_domestic'].sum())} failures")
m6p, _ = fit("failures_domestic ~ mom6_500", pre_cap, "active_suppliers_soq")
line("pre-cap era: mom6 alone [SOQ]", m6p, "mom6_500")

print("\n  SHARPEST TEST of cap-specificity (referee 1 MAJOR 1(b)): decompose the regulatory")
print("  allowance into the part predictable from a mechanical trailing average of cost, and")
print("  a REGULATORY RESIDUAL (the discreteness / reset-lag component that momentum cannot")
print("  mimic). If the cap qua cap matters, the residual carries hazard information.")
ce = cap_era.dropna(subset=["cap_wholesale_gbp", "trail6", "active_suppliers_soq"]).copy() \
    if "trail6" in cap_era.columns else None
mp = pd.read_csv(PROC / "monthly_panel.csv")
mp["month"] = pd.PeriodIndex(mp["month"], freq="M")
mp["quarter"] = mp["month"].dt.asfreq("Q")
tq = mp.groupby("quarter")[["trail6_cost_gbp", "trail12_cost_gbp"]].mean().reset_index()
ce = cap_era.merge(tq, on="quarter", how="left").dropna(
    subset=["cap_wholesale_gbp", "trail6_cost_gbp", "active_suppliers_soq"]).copy()
aux = smf.ols("cap_wholesale_gbp ~ trail6_cost_gbp", data=ce).fit()
ce["allow_resid_500"] = aux.resid / 500.0
print(f"    auxiliary regression allowance ~ trailing-6m cost: R2 = {aux.rsquared:.3f} "
      f"(the allowance is {aux.rsquared:.0%} explained by mechanical momentum inputs)")
for off, tag in OFFS:
    mr, _ = fit("failures_domestic ~ mom6_500 + allow_resid_500", ce, off)
    line(f"cap-era: momentum + regulatory residual [{tag}] -> mom6", mr, "mom6_500")
    line(f"cap-era: momentum + regulatory residual [{tag}] -> reg. residual", mr, "allow_resid_500")

print("\n  FAIREST RACE: both benchmarks given the composition control that section R9 shows")
print("  the data demand (entrant-pool share). Non-nested comparison by AIC:")
for off, tag in OFFS:
    a, _ = fit("failures_domestic ~ squeeze_500 + entrant_share_soq + cap_in_force", d, off)
    b, _ = fit("failures_domestic ~ mom6_500 + entrant_share_soq + cap_in_force", d, off)
    c, _ = fit("failures_domestic ~ squeeze_500 + mom6_500 + entrant_share_soq + cap_in_force", d, off)
    print(f"    [{tag}] AIC squeeze+comp {a.aic:.1f} | mom6+comp {b.aic:.1f} | both+comp {c.aic:.1f}"
          f"  -> winner {'MOMENTUM' if b.aic < a.aic else 'SQUEEZE'} (dAIC {a.aic - b.aic:+.1f})")
    line(f"      both+comp -> squeeze [{tag}]", c, "squeeze_500")
    line(f"      both+comp -> mom6 [{tag}]", c, "mom6_500")

print()
print("=" * 96)
print("R9. THE 2022 COUNTEREXAMPLE (referee 1 MAJOR 2; adjudication A10.8)")
print("=" * 96)
sel = d[d["quarter"].isin([pd.Period(q, "Q") for q in
                           ["2021Q3", "2021Q4", "2022Q1", "2022Q2", "2022Q3", "2022Q4"]])]
print("  quarter | squeeze GBP/yr | allowance | failures | SOQ at risk | rate/100 sup-months | entrant pool (SOQ)")
for _, r in sel.iterrows():
    rate = r["failures_domestic"] / (r["active_suppliers_soq"] * 3) * 100
    print(f"  {str(r['quarter']):>7} | {r['cap_squeeze_gbp']:14.1f} | {r['cap_wholesale_gbp']:9.0f} | "
          f"{int(r['failures_domestic']):8d} | {r['active_suppliers_soq']:11.0f} | {rate:19.2f} | "
          f"{r['entrant_pool_soq']:6.0f}")
deep = d[(d["cap_squeeze_gbp"] < -900) & (d["cap_squeeze_gbp"].notna())]
print(f"\n  Quarters at deep shortfall (< -GBP900/yr): {list(map(str, deep['quarter']))}"
      f"  (squeeze spans just {deep['cap_squeeze_gbp'].min():.0f} to {deep['cap_squeeze_gbp'].max():.0f} GBP/yr)")
for off, tag in OFFS:
    rates = deep["failures_domestic"] / (deep[off] * 3) * 100
    print(f"  [{tag}] realised hazard per 100 supplier-months: {[round(x, 2) for x in rates]} "
          f"-> max/min = {rates.max()/max(rates.min(), 1e-9):.1f}x")
n_q4 = int(d.loc[d["quarter"] == pd.Period("2021Q4", "Q"), "failures_domestic"].iat[0])
n_q3 = int(d.loc[d["quarter"] == pd.Period("2022Q3", "Q"), "failures_domestic"].iat[0])
print(f"  raw failure counts at the same squeeze depth: 2021Q4 = {n_q4}, 2022Q3 = {n_q3} "
      f"-> {n_q4/max(n_q3,1):.0f}x on counts")
print("  (referee 1 quotes ~13x: that is the EOQ hazard ratio; on the SOQ convention the")
print("   gap is smaller because the EOQ denominator already nets out 2021Q4's own failures.)")

print("\n  Composition test: add the entrant-pool share (an exact function of the")
print("  at-risk count N, SOQ) to M2a. This relaxes the offset unit exposure elasticity.")
for off, tag in OFFS:
    m, dd = fit("failures_domestic ~ squeeze_500 + cap_in_force + entrant_share_soq", d, off)
    line(f"M2a + entrant share [{tag}] -> squeeze", m, "squeeze_500")
    line(f"M2a + entrant share [{tag}] -> entrant share", m, "entrant_share_soq")
    print(f"      AIC with composition control: {m.aic:.1f}")
mbase, _ = fit("failures_domestic ~ squeeze_500 + cap_in_force", d, "active_suppliers_soq")
print(f"      (M2a baseline AIC [SOQ]: {mbase.aic:.1f})")
# interaction: margin by exposure (the share is a function of N, not of frailty)
mi, _ = fit("failures_domestic ~ squeeze_500 * entrant_share_soq + cap_in_force",
            d, "active_suppliers_soq")
print("    interaction squeeze x entrant share [SOQ]:")
for t in mi.params.index:
    if t != "Intercept":
        line(f"      {t}", mi, t)

print("\n  Quarter-by-quarter audit of the manuscript claim that the 2022 resets")
print("  'raised the allowance substantially' (referee 1: FALSE for Q3 2022):")
q22 = d[(d["quarter"] >= "2021Q4") & (d["quarter"] <= "2023Q1")]
prev = None
for _, r in q22.iterrows():
    chg = "" if prev is None else f"change {r['cap_wholesale_gbp']-prev:+.0f}"
    verdict = ""
    if r["cap_squeeze_gbp"] < -900:
        verdict = "  <-- allowance RAISED but squeeze still at 2021Q4 depth" if (prev is not None and r["cap_wholesale_gbp"] > prev) else "  <-- DEEP SQUEEZE"
    print(f"    {str(r['quarter']):>7}: allowance GBP{r['cap_wholesale_gbp']:6.0f} {chg:>14} | "
          f"squeeze GBP{r['cap_squeeze_gbp']:8.1f}{verdict}")
    prev = r["cap_wholesale_gbp"]

print()
print("=" * 96)
print("R10. NEGATIVE BINOMIAL WITH ESTIMATED ALPHA (referees 1 & 2)")
print("=" * 96)
dd = d.dropna(subset=["gas_50gbp", "squeeze_500", "active_suppliers"]).copy()
X = sm.add_constant(dd[["gas_50gbp", "squeeze_500", "cap_in_force"]].astype(float))
nb = sm.NegativeBinomial(dd["failures_domestic"], X,
                         offset=np.log(dd["active_suppliers"]), loglike_method="nb2").fit(disp=0)
alpha_hat = float(nb.params["alpha"])
print(f"  estimated alpha (NB2 MLE) = {alpha_hat:.3f}   (referee: 0.49)")
cmp("alpha_hat", alpha_hat, 0.49, tol=0.15)
for off, tag in OFFS:
    m, _ = fit("failures_domestic ~ gas_50gbp + squeeze_500 + cap_in_force", d, off,
               family=sm.families.NegativeBinomial(alpha=alpha_hat))
    h = line(f"M3 joint NB(alpha_hat) [{tag}] -> squeeze", m, "squeeze_500")
    line(f"M3 joint NB(alpha_hat) [{tag}] -> gas", m, "gas_50gbp")
    if tag == "EOQ":
        cmp("NB(alpha_hat) joint squeeze", h, 7.29, tol=0.15)
    m2a, _ = fit("failures_domestic ~ squeeze_500 + cap_in_force", d, off,
                 family=sm.families.NegativeBinomial(alpha=alpha_hat))
    line(f"M2a NB(alpha_hat) [{tag}]", m2a, "squeeze_500")

print()
print("=" * 96)
print("R11. IDENTIFICATION SIMULATION (verifying referee 2's central defence of the paper)")
print("=" * 96)
dd = d.dropna(subset=["gas_50gbp", "squeeze_500", "active_suppliers"]).copy()
off = np.log(dd["active_suppliers"])
m1_f = smf.glm("failures_domestic ~ gas_50gbp", data=dd,
               family=sm.families.Poisson(), offset=off).fit()
m2a_f = smf.glm("failures_domestic ~ squeeze_500 + cap_in_force", data=dd,
                family=sm.families.Poisson(), offset=off).fit()
B = 2000
for dgp_name, fitted in [("gas-only DGP (M1)", m1_f), ("squeeze-only DGP (M2a)", m2a_f)]:
    mu = fitted.fittedvalues
    both_sig = sign_only = 0
    sq_hrs = []
    for _ in range(B):
        y = rng.poisson(mu)
        sim = dd.assign(failures_domestic=y)
        try:
            r = smf.glm("failures_domestic ~ gas_50gbp + squeeze_500 + cap_in_force",
                        data=sim, family=sm.families.Poisson(), offset=off).fit(cov_type="HC0")
        except Exception:
            continue
        gh, sh = np.exp(r.params["gas_50gbp"]), np.exp(r.params["squeeze_500"])
        sq_hrs.append(sh)
        if gh < 1 and sh > 1:
            sign_only += 1
            if r.pvalues["gas_50gbp"] < 0.05 and r.pvalues["squeeze_500"] < 0.05:
                both_sig += 1
    print(f"  {dgp_name}: observed M2 configuration (gas HR<1 & squeeze HR>1) in "
          f"{sign_only}/{B} = {sign_only/B:.1%}; with BOTH significant: {both_sig}/{B}")
    print(f"      median refitted squeeze HR = {np.median(sq_hrs):.2f} "
          f"(IQR {np.percentile(sq_hrs,25):.2f}-{np.percentile(sq_hrs,75):.2f})")
    if "gas-only" in dgp_name:
        print("      referee 2: sign pattern 0.1%, both-significant 0/2000 -> "
              f"{'AGREE' if both_sig == 0 else '*** DISAGREE ***'}")
    else:
        print("      referee 2: sign pattern 54%, median squeeze HR 3.1")
        cmp("      squeeze-DGP sign-pattern rate", sign_only / B, 0.54, tol=0.20)
        cmp("      squeeze-DGP median squeeze HR", float(np.median(sq_hrs)), 3.1, tol=0.25)

print("\nDone. Rev 3 computations complete.")
