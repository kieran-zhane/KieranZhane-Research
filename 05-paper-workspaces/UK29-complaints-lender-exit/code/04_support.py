"""UK29 G2: supporting findings around the attacked headline.

S1. The panel-wide disappearance-proxy arm: the same hazard fitted on ALL
    disappearances from the published sheet (an upper bound on exit that
    Stage-0 check C8 showed is dominated by publication-threshold churn),
    with the large-firm robust cut, plus class-conditional precision and
    recall of a simple top-quintile flag.
S2. The uphold-rate differential, FCA firm-reported side, with Wilson
    intervals on the pooled rates (denominators are closed complaints).
S3. The ombudsman (FOS) uphold differential for the roster, the
    quality-adjusted redress signal, with its denominator caveat stated.
S4. MDE statements for every null claimed anywhere in the pipeline.

Writes results/support.json. Deterministic, SEED=0.
"""

import json
import os
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats as sps

import uk29lib as L

warnings.filterwarnings("ignore")
np.random.seed(L.SEED)


def p(line=""):
    print(line, flush=True)


cc = pd.read_csv(os.path.join(L.PROCESSED, "cc_panel.csv"))
fos = pd.read_csv(os.path.join(L.PROCESSED, "fos_panel.csv"))

out = {}

p("=" * 78)
p("UK29 G2 support")
p("=" * 78)

# ---------------------------------------------------- S1 proxy-disappearance
last_pidx = cc["pidx"].max()
lastobs = cc.sort_values("pidx").groupby("nk").tail(1)
proxy_idx = lastobs[lastobs["pidx"] < last_pidx].index
cc["proxy_event"] = cc.index.isin(proxy_idx).astype(int)

exiter_nks = set()
roster_nks = {}
for key, (label, exit_year, aliases) in L.FAILED_LENDERS.items():
    sub = cc[L.alias_mask(cc["firm_name"].str.lower(), aliases)]
    exiter_nks |= set(sub["nk"])
    roster_nks[key] = set(sub["nk"])
proxy_nk_set = set(lastobs[lastobs["pidx"] < last_pidx]["nk"])
overlap = int(sum(1 for key, nks in roster_nks.items()
                  if nks and nks & proxy_nk_set))

d = cc[cc["z"].notna()].copy()
n_ev = int(d["proxy_event"].sum())
rate, rlo, rhi = L.wilson(n_ev, len(d))


def logit_or(df, ycol, xcol):
    X = sm.add_constant(df[[xcol]].astype(float))
    m = sm.Logit(df[ycol].astype(float), X).fit(
        disp=0, cov_type="cluster", cov_kwds={"groups": np.asarray(df["nk"])})
    return (float(np.exp(m.params.iloc[1])), float(m.bse.iloc[1]),
            float(m.pvalues.iloc[1]))


or_all, se_all, p_all = logit_or(d, "proxy_event", "z")

# Large-firm robust cut: proxy events whose final-row volume was >= 1,000
# complaints received (these cannot be publication-threshold churn).
big_ev_idx = lastobs[(lastobs["pidx"] < last_pidx)
                     & (lastobs["received"] >= 1000)].index
d_big = d[(d["proxy_event"] == 0) | (d.index.isin(big_ev_idx))].copy()
d_big["proxy_event"] = d_big.index.isin(big_ev_idx).astype(int)
n_ev_big = int(d_big["proxy_event"].sum())
or_big, se_big, p_big = logit_or(d_big, "proxy_event", "z")

p(f"S1 proxy arm: {n_ev} disappearance events on {len(d)} rows "
  f"(positive rate {rate:.2%}, Wilson {rlo:.2%} to {rhi:.2%}); "
  f"{overlap} of the 12 FCA-observable roster lenders have a firm key "
  f"inside the proxy event set")
p(f"  all events:   OR/sd {or_all:.3f} (p {p_all:.2e})")
p(f"  >=1000 cut:   {n_ev_big} events, OR/sd {or_big:.3f} (p {p_big:.2e})")

# Class-conditional precision and recall of the top-quintile flag on the
# proxy labels (and recall on the verified 12 comes from headline.json).
flag = d["pctl"] >= 0.8
prec_k = int((d["proxy_event"] == 1)[flag].sum())
prec_n = int(flag.sum())
prec, plo, phi = L.wilson(prec_k, prec_n)
rec_k = int(flag[d["proxy_event"] == 1].sum())
rec_n = n_ev
rec, rrlo, rrhi = L.wilson(rec_k, rec_n)
p(f"  top-quintile flag on proxy labels: precision {prec:.2%} "
  f"(Wilson {plo:.2%} to {phi:.2%}, {prec_k}/{prec_n}), recall {rec:.2%} "
  f"(Wilson {rrlo:.2%} to {rrhi:.2%}, {rec_k}/{rec_n}); base rate {rate:.2%}")

out["s1_proxy_arm"] = {
    "events": n_ev, "rows": int(len(d)),
    "positive_rate": rate, "positive_rate_wilson": [rlo, rhi],
    "verified_exiters_inside_proxy_set": overlap,
    "or_per_sd_all": or_all, "p_all": p_all,
    "events_ge_1000": n_ev_big, "or_per_sd_ge_1000": or_big,
    "p_ge_1000": p_big,
    "top_quintile_flag": {
        "precision": prec, "precision_wilson": [plo, phi],
        "precision_counts": [prec_k, prec_n],
        "recall": rec, "recall_wilson": [rrlo, rrhi],
        "recall_counts": [rec_k, rec_n]},
    "caveat": ("Disappearance from the published sheet is an exit PROXY "
               "contaminated by the FCA publication threshold: Stage-0 C8 "
               "measured 102 of 315 firms (32.4 per cent) disappearing and "
               "reappearing inside the panel. On the raw labels the "
               "complaints gradient REVERSES (small books drop below the "
               "threshold), so the naive panel-wide hazard is upside-down. "
               "The >=1,000 cut removes the churn-dominated stratum and the "
               "positive gradient reappears; the remaining label noise "
               "plausibly attenuates that estimate toward zero, but the "
               "selection induced by conditioning on a large final return "
               "is untested here, so no bound is claimed for the stratum "
               "and the all-events row must never be quoted as an exit "
               "hazard."),
}

# --------------------------------------------------- S2 FCA uphold (Wilson)
events = {}
for key, (label, exit_year, aliases) in L.FAILED_LENDERS.items():
    sub = cc[L.alias_mask(cc["firm_name"].str.lower(), aliases)]
    pre = sub[sub["end_year"] < exit_year].sort_values("pidx")
    if len(pre):
        events[key] = pre.tail(3)

ex_rows = pd.concat(events.values())
ex_periods = sorted(ex_rows["period"].unique(), key=L.pidx)
ctl_rows = cc[cc["period"].isin(ex_periods)
              & ~cc["nk"].isin(exiter_nks)]

ex_k = float((ex_rows["upheld_rate"] * ex_rows["upheld_n"]).sum())
ex_n = float(ex_rows["upheld_n"].sum())
ct_k = float((ctl_rows["upheld_rate"] * ctl_rows["upheld_n"]).sum())
ct_n = float(ctl_rows["upheld_n"].sum())
exr, exlo, exhi = L.wilson(ex_k, ex_n)
ctr, ctlo, cthi = L.wilson(ct_k, ct_n)
ex_med = float(ex_rows["upheld_rate"].median())
ct_med = float(ctl_rows.groupby("nk")["upheld_rate"].median().median())
mw = sps.mannwhitneyu(ex_rows["upheld_rate"].dropna(),
                      ctl_rows["upheld_rate"].dropna(),
                      alternative="two-sided")
p(f"\nS2 FCA firm-reported uphold, exiters' last three pre-exit returns vs "
  f"all other firms in the same periods:")
p(f"  exiters pooled {exr:.1%} (Wilson {exlo:.1%} to {exhi:.1%}, "
  f"n={ex_n:,.0f} closed complaints)")
p(f"  others  pooled {ctr:.1%} (Wilson {ctlo:.1%} to {cthi:.1%}, "
  f"n={ct_n:,.0f})")
p(f"  medians: exiter rows {ex_med:.1%} vs other firms {ct_med:.1%} "
  f"(Mann-Whitney p {mw.pvalue:.4f})")
out["s2_fca_uphold"] = {
    "exiter_pooled": exr, "exiter_wilson": [exlo, exhi],
    "exiter_n_closed": ex_n,
    "others_pooled": ctr, "others_wilson": [ctlo, cthi],
    "others_n_closed": ct_n,
    "exiter_median_row": ex_med, "others_median_firm": ct_med,
    "mannwhitney_p": float(mw.pvalue),
    "note": ("Firm-reported uphold on the FCA consumer-credit return, last "
             "three returns ending before the exit year, pooled with closed "
             "complaints as denominators. Exiting lenders upheld a LOWER "
             "share of the complaints they closed than the surviving "
             "market while the surge was building."),
}

# --------------------------------------------------- S3 FOS ombudsman uphold
ex_fos_rows = []
for key, (label, exit_year, aliases) in L.FAILED_LENDERS.items():
    sub = fos[L.alias_mask(fos["business"].str.lower(), aliases)]
    pre = sub[sub["pidx"] < L.pidx(f"{exit_year}_h1")]
    ex_fos_rows.append(pre)
ex_fos = pd.concat(ex_fos_rows, ignore_index=True)
ex_fos_u = ex_fos["bankcredit_upheld"].dropna()
fos_same = fos[fos["pidx"].isin(sorted(ex_fos["pidx"].unique()))]
exiter_bnames = set(ex_fos["nk"])
ctl_fos_u = fos_same[~fos_same["nk"].isin(exiter_bnames)][
    "bankcredit_upheld"].dropna()
mw2 = sps.mannwhitneyu(ex_fos_u, ctl_fos_u, alternative="two-sided")
p(f"\nS3 FOS ombudsman Banking-and-Credit uphold rate, exiter "
  f"business-periods before the exit year vs all other businesses in the "
  f"same periods:")
p(f"  exiters: median {ex_fos_u.median():.1%} mean {ex_fos_u.mean():.1%} "
  f"(n={len(ex_fos_u)} business-periods)")
p(f"  others:  median {ctl_fos_u.median():.1%} mean {ctl_fos_u.mean():.1%} "
  f"(n={len(ctl_fos_u)})")
p(f"  Mann-Whitney p {mw2.pvalue:.2e}")
p("  Denominator caveat: FOS publishes the percentage upheld but not the "
  "resolved-case count per business, so no exact Wilson interval exists; "
  "the publication floor is 30 resolved cases per product group, so each "
  "business-period rate carries a binomial standard error of at most about "
  "9.1 percentage points.")
out["s3_fos_uphold"] = {
    "exiter_median": float(ex_fos_u.median()),
    "exiter_mean": float(ex_fos_u.mean()),
    "exiter_n_business_periods": int(len(ex_fos_u)),
    "others_median": float(ctl_fos_u.median()),
    "others_mean": float(ctl_fos_u.mean()),
    "others_n_business_periods": int(len(ctl_fos_u)),
    "mannwhitney_p": float(mw2.pvalue),
    "denominator_caveat": ("FOS publishes the uphold percentage but not the "
                           "resolved-case denominator; the 30-case "
                           "publication floor bounds the per-observation "
                           "binomial se at about 9.1pp (=sqrt(0.25/30))."),
}

# --------------------------------------------------------- S4 MDE statements
mde_verified = L.mde_hazard_ratio(12)
mde_proxy = L.mde_hazard_ratio(n_ev)
mde_proxy_big = L.mde_hazard_ratio(n_ev_big)
mde_per1000 = L.mde_hazard_ratio(24)
p(f"\nS4 MDE (Schoenfeld, standardised covariate, alpha 0.05, power 0.80):")
p(f"  verified arm, 12 events: HR {mde_verified:.2f}")
p(f"  proxy arm, {n_ev} events: HR {mde_proxy:.2f}; >=1000 cut "
  f"{n_ev_big} events: HR {mde_proxy_big:.2f}")
p(f"  per-1,000 covered-subsample null (24 proxy events): HR "
  f"{mde_per1000:.2f}; the observed OR 0.861 is inside the undetectable "
  f"zone, so that null is 'no detectable effect below HR {mde_per1000:.2f}'")
out["s4_mde"] = {
    "verified_12_events": mde_verified,
    "proxy_all_events": {"events": n_ev, "mde_hr": mde_proxy},
    "proxy_big_events": {"events": n_ev_big, "mde_hr": mde_proxy_big},
    "per1000_covered_null": {"events": 24, "mde_hr": mde_per1000},
}

with open(os.path.join(L.RESULTS, "support.json"), "w") as fh:
    json.dump(out, fh, indent=2, default=str)
p(f"\nWrote {os.path.join(L.RESULTS, 'support.json')}")
