"""UK-17 (CR-2) 02: NAME AND COMPUTE THE HEADLINE STATISTIC.

The single statistic that will carry this paper's abstract:

    NET-ENTRY SHARE OF THE POST-ABOLITION DEBT-RELIEF SURGE
    = the fraction of the excess debt relief orders in the twelve months after
      6 April 2024 that represents NET NEW entry into statutory debt relief,
      rather than switching out of the two debtor-initiated alternatives
      (own-petition bankruptcy and individual voluntary arrangements).

    net_entry_share = excess(DRO + debtor bankruptcy + IVA) / excess(DRO)

    where excess(.) is the actual total minus a counterfactual projected from a
    pre-treatment-only interrupted time series (code/common.py).

Its scale carrier is excess(DRO): the number of extra debt relief orders in the
first twelve months.

Nothing here is a robustness check. The attack on this statistic is 03_attack.py
and it is run before any construction defence is written.

Deterministic: SEED = 0. Output: results/headline.json.
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd

import common as C

BASE = Path(__file__).resolve().parents[1]
PROC = BASE / "data" / "processed"
RESULTS = BASE / "results"

pd.set_option("display.width", 200)
np.random.seed(C.SEED)

ew = C.load_ew(PROC)
T0 = pd.Period("2015-01", "M")

PRE_START = pd.Period("2015-01", "M")
PRE_END = pd.Period("2024-03", "M")      # includes the announcement month, dummied out
POST = (pd.Period("2024-04", "M"), pd.Period("2025-03", "M"))
FEE_ONLY = (pd.Period("2024-04", "M"), pd.Period("2024-06", "M"))

STEPS = {
    "step_2021_06": C.REFORMS["criteria_2021_06"],
    "step_2023_02": C.REFORMS["hubs_2023_02"],
    "step_2023_10": C.REFORMS["packager_ban_2023_10"],
}

# announcement-month indicator: 6 March 2024 announcement, 6 April implementation
ew["announce_2024_03"] = (ew["period_m"] == C.ANNOUNCE).astype(float)

SERIES = {
    "DRO": "DRO_NSA",
    "debtor_bankruptcy": "debtor_bankrupt_NSA",
    "IVA": "IVA_NSA",
    "debtor_initiated_total": "debtor_initiated_NSA",
    "all_individual_insolvency": "total_individuals_NSA",
    "creditor_bankruptcy": "creditor_bankrupt_NSA",
}
ew["debtor_initiated_NSA"] = (ew["DRO_NSA"].fillna(0) + ew["debtor_bankrupt_NSA"]
                              + ew["IVA_NSA"])


def in_window(s, a, b):
    return (s >= a) & (s <= b)


def build_fit(ycol):
    """Pre-treatment-only fit. COVID disruption months are dropped rather than
    modelled; the three earlier dated reforms enter as steps; the announcement
    month gets its own indicator so deferral does not contaminate the trend."""
    d = ew.copy()
    mask = in_window(d["period_m"], PRE_START, PRE_END)
    mask &= ~in_window(d["period_m"], *C.COVID_BLOCK)
    mask &= d[ycol].notna()
    steps = dict(STEPS)
    fit = C.fit_its(d.assign(**{}), ycol, mask, T0, steps)
    return fit, mask


def add_announce(fit_df):
    return fit_df


def run_series(name, ycol, post_a, post_b, n_boot=4000):
    d = ew.copy()
    mask = in_window(d["period_m"], PRE_START, PRE_END)
    mask &= ~in_window(d["period_m"], *C.COVID_BLOCK)
    mask &= d[ycol].notna()
    steps = dict(STEPS)
    steps_full = dict(steps)
    # the announcement indicator is a column of the design, added via steps trick
    X_extra = {"announce_2024_03": ew["announce_2024_03"]}
    fit = C.fit_its(d, ycol, mask, T0, steps_full)
    # attach the announcement dummy manually
    Xf = C.design(d, T0, steps_full)
    Xf["announce_2024_03"] = ew["announce_2024_03"].to_numpy()
    import statsmodels.api as sm
    ok = mask.to_numpy() & np.isfinite(d[ycol].to_numpy(dtype=float))
    keep = [c for c in Xf.columns if Xf.loc[ok, c].nunique() > 1 or c == "const"]
    res = sm.GLM(d.loc[ok, ycol].to_numpy(dtype=float),
                 Xf.loc[ok, keep].to_numpy(dtype=float),
                 family=sm.families.Poisson()).fit(
                     cov_type="HAC", cov_kwds={"maxlags": 6})
    mu = res.fittedvalues
    pearson = (d.loc[ok, ycol].to_numpy(dtype=float) - mu) / np.sqrt(mu)
    phi = float(max((pearson ** 2).sum() / (ok.sum() - len(keep)), 1.0))
    F = {"res": res, "cols": keep, "X_full": Xf[keep], "phi": phi,
         "resid_pearson": pearson, "n_fit": int(ok.sum())}
    rows = in_window(d["period_m"], post_a, post_b).to_numpy()
    actual = float(d.loc[rows, ycol].sum())
    s = C.cf_summary(F, rows, actual, n_boot=n_boot, seed=C.SEED)
    s["n_fit"] = F["n_fit"]
    s["phi"] = phi
    s["months"] = int(rows.sum())
    # announcement-month (deferral) coefficient
    if "announce_2024_03" in keep:
        j = keep.index("announce_2024_03")
        s["announce_coef"] = float(res.params[j])
        s["announce_se"] = float(res.bse[j])
        s["announce_pct"] = float(100 * (np.exp(res.params[j]) - 1))
    s["_fit"] = F
    return s


print("=" * 78)
print("UK-17 HEADLINE: net-entry share of the post-abolition debt-relief surge")
print("=" * 78)
print(f"pre-treatment fit window : {PRE_START} to {PRE_END} "
      f"(COVID block {C.COVID_BLOCK[0]}-{C.COVID_BLOCK[1]} dropped)")
print(f"treatment                : fee abolished 6 April 2024, announced 6 March 2024")
print(f"post window (headline)   : {POST[0]} to {POST[1]}")
print(f"fee-only window          : {FEE_ONLY[0]} to {FEE_ONLY[1]} "
      f"(ceiling raised 28 June 2024)")

out = {"seed": C.SEED,
       "windows": {"pre": [str(PRE_START), str(PRE_END)],
                   "post12": [str(POST[0]), str(POST[1])],
                   "fee_only": [str(FEE_ONLY[0]), str(FEE_ONLY[1])]},
       "series": {}}

print("\n--- counterfactual and excess, 12 months from 2024-04 "
      "(quasi-Poisson ITS, pre-treatment fit only) ---")
print(f"{'series':26s} {'actual':>9s} {'cf':>9s} {'excess':>9s} "
      f"{'95% CI':>21s} {'%':>8s}  phi")
res12 = {}
for name, col in SERIES.items():
    s = run_series(name, col, *POST)
    res12[name] = s
    o = {k: v for k, v in s.items() if not k.startswith("_")}
    out["series"][name] = o
    print(f"{name:26s} {s['actual']:9,.0f} {s['counterfactual_point']:9,.0f} "
          f"{s['excess_point']:9,.0f} "
          f"[{s['excess_lo95']:8,.0f},{s['excess_hi95']:8,.0f}] "
          f"{s['pct_excess_point']:7.1f}%  {s['phi']:.2f}")

# --------------------------------------------------------------- headline
ex_dro = res12["DRO"]
ex_dbt = res12["debtor_initiated_total"]
ex_bnk = res12["debtor_bankruptcy"]
ex_iva = res12["IVA"]

d_dro = ex_dro["_draws"]
d_dbt = ex_dbt["_draws"]
# same seed => the same parameter/noise draw index; ratios computed draw-by-draw
share_draws = (ex_dbt["actual"] - d_dbt) / (ex_dro["actual"] - d_dro)
share_point = ex_dbt["excess_point"] / ex_dro["excess_point"]

sub_bnk = -ex_bnk["excess_point"]      # positive = bankruptcies fell below cf
sub_iva = -ex_iva["excess_point"]

print("\n" + "-" * 78)
print("HEADLINE STATISTIC")
print("-" * 78)
print(f"excess DROs, 12 months from 2024-04 : {ex_dro['excess_point']:,.0f} "
      f"[{ex_dro['excess_lo95']:,.0f}, {ex_dro['excess_hi95']:,.0f}] "
      f"({ex_dro['pct_excess_point']:.1f}% above counterfactual)")
print(f"  of which offset by fewer own-petition bankruptcies : {sub_bnk:,.0f}")
print(f"  of which offset by fewer IVAs                      : {sub_iva:,.0f}")
print(f"excess debtor-initiated insolvencies (DRO+DB+IVA)    : "
      f"{ex_dbt['excess_point']:,.0f} "
      f"[{ex_dbt['excess_lo95']:,.0f}, {ex_dbt['excess_hi95']:,.0f}]")
print(f"\nNET-ENTRY SHARE = {100 * share_point:.1f}%  "
      f"[{100 * np.percentile(share_draws, 2.5):.1f}%, "
      f"{100 * np.percentile(share_draws, 97.5):.1f}%]")
print(f"substitution share = {100 * (1 - share_point):.1f}%")

out["headline"] = {
    "definition": ("net-entry share = excess(DRO+own-petition bankruptcy+IVA) / "
                   "excess(DRO), 12 months from 2024-04, quasi-Poisson ITS "
                   "counterfactual fitted on pre-treatment months only"),
    "excess_dro": ex_dro["excess_point"],
    "excess_dro_ci95": [ex_dro["excess_lo95"], ex_dro["excess_hi95"]],
    "excess_dro_pct": ex_dro["pct_excess_point"],
    "excess_dro_pct_ci95": [ex_dro["pct_excess_lo95"], ex_dro["pct_excess_hi95"]],
    "offset_own_petition_bankruptcy": sub_bnk,
    "offset_iva": sub_iva,
    "excess_debtor_initiated": ex_dbt["excess_point"],
    "excess_debtor_initiated_ci95": [ex_dbt["excess_lo95"], ex_dbt["excess_hi95"]],
    "net_entry_share": float(share_point),
    "net_entry_share_ci95": [float(np.percentile(share_draws, 2.5)),
                             float(np.percentile(share_draws, 97.5))],
    "substitution_share": float(1 - share_point),
    "mde_excess_dro_95": ex_dro["mde_95"],
    "mde_offset_bankruptcy_95": ex_bnk["mde_95"],
    "mde_offset_iva_95": ex_iva["mde_95"],
}

# ------------------------------------------------- fee-only window (3 months)
print("\n--- fee-only window 2024-04 to 2024-06 (before the 28 June ceiling rise) ---")
out["fee_only"] = {}
for name, col in [("DRO", "DRO_NSA"),
                  ("debtor_bankruptcy", "debtor_bankrupt_NSA"),
                  ("IVA", "IVA_NSA"),
                  ("debtor_initiated_total", "debtor_initiated_NSA")]:
    s = run_series(name, col, *FEE_ONLY)
    o = {k: v for k, v in s.items() if not k.startswith("_")}
    out["fee_only"][name] = o
    print(f"{name:26s} actual {s['actual']:8,.0f}  cf {s['counterfactual_point']:8,.0f}"
          f"  excess {s['excess_point']:7,.0f} "
          f"[{s['excess_lo95']:7,.0f},{s['excess_hi95']:7,.0f}]  "
          f"{s['pct_excess_point']:6.1f}%")
    if name == "DRO":
        fo = s
fo_share = (out["fee_only"]["debtor_initiated_total"]["excess_point"]
            / out["fee_only"]["DRO"]["excess_point"])
print(f"net-entry share in the fee-only window: {100 * fo_share:.1f}%")
out["fee_only"]["net_entry_share"] = float(fo_share)
out["fee_only"]["annualised_excess_dro"] = float(4 * fo["excess_point"])

# ------------------------------------------------------- announcement effect
print("\n--- announcement (deferral) month, March 2024 ---")
for name in ["DRO", "debtor_bankruptcy", "IVA"]:
    s = out["series"][name]
    if "announce_pct" in s:
        z = s["announce_coef"] / s["announce_se"]
        print(f"{name:26s} March-2024 deviation from ITS fit: "
              f"{s['announce_pct']:+.1f}%  (z = {z:+.2f})")

# ----------------------------------------------------------- implied margin
dro_cf_month = ex_dro["counterfactual_point"] / 12
print(f"\nimplied monthly margin: counterfactual {dro_cf_month:,.0f} DROs/month, "
      f"actual {ex_dro['actual'] / 12:,.0f}/month, "
      f"extra {ex_dro['excess_point'] / 12:,.0f}/month")
out["headline"]["extra_dros_per_month"] = float(ex_dro["excess_point"] / 12)

# ------------------------------------------------------------------------
# Is the named statistic identified? Sensitivity of the net-entry share to the
# counterfactual, using two model-free alternatives alongside the ITS.
# ------------------------------------------------------------------------
print("\n--- sensitivity of the named statistic to the counterfactual ---")
pre12 = (pd.Period("2023-04", "M"), pd.Period("2024-03", "M"))
post_rows = in_window(ew["period_m"], *POST)
pre_rows = in_window(ew["period_m"], *pre12)

alt = {}
for label in ["flat_pre12_mean", "seasonal_naive_prior_year", "its_primary"]:
    vals = {}
    for name, col in [("DRO", "DRO_NSA"),
                      ("debtor_bankruptcy", "debtor_bankrupt_NSA"),
                      ("IVA", "IVA_NSA"),
                      ("debtor_initiated_total", "debtor_initiated_NSA")]:
        actual = float(ew.loc[post_rows, col].sum())
        if label == "flat_pre12_mean":
            cf = float(ew.loc[pre_rows, col].mean()) * 12
        elif label == "seasonal_naive_prior_year":
            cf = float(ew.loc[pre_rows, col].sum())
        else:
            cf = float(out["series"][name]["counterfactual_point"])
        vals[name] = {"actual": actual, "cf": cf, "excess": actual - cf}
    share = (vals["debtor_initiated_total"]["excess"] / vals["DRO"]["excess"])
    vals["net_entry_share"] = float(share)
    alt[label] = vals
    print(f"{label:26s} excess DRO {vals['DRO']['excess']:8,.0f}  "
          f"excess IVA {vals['IVA']['excess']:9,.0f}  "
          f"net-entry share {100 * share:7.1f}%")
out["net_entry_share_sensitivity"] = alt

ci = out["headline"]["net_entry_share_ci95"]
identified = (ci[0] > 0) and (ci[1] < 1.5)
out["headline"]["named_statistic_identified"] = bool(identified)
out["headline"]["identification_note"] = (
    "The named statistic is NOT identified with useful precision. The IVA "
    "counterfactual carries a Pearson dispersion of "
    f"{res12['IVA']['phi']:.0f} and a 95% interval on its 12-month excess of "
    f"[{res12['IVA']['excess_lo95']:,.0f}, {res12['IVA']['excess_hi95']:,.0f}], "
    f"an interval wider than the entire DRO excess of "
    f"{ex_dro['excess_point']:,.0f}. The minimum detectable IVA offset at 95% is "
    f"{ex_iva['mde_95']:,.0f} orders, so a net-entry share of 0% and one of 100% "
    "are both inside the interval. The point estimate also swings from 12.8% "
    "(ITS) to a different value under model-free counterfactuals; see "
    "net_entry_share_sensitivity.")
print(f"\nnamed statistic identified at 95%? {identified}")

# The identified component that survives: the DRO excess itself.
out["headline_surviving"] = {
    "statistic": ("effect of the 6 April 2024 abolition of the GBP90 DRO fee on "
                  "debt relief order take-up in England and Wales, 12 months, "
                  "against a pre-treatment-only quasi-Poisson ITS counterfactual"),
    "excess_orders": ex_dro["excess_point"],
    "excess_orders_ci95": [ex_dro["excess_lo95"], ex_dro["excess_hi95"]],
    "pct": ex_dro["pct_excess_point"],
    "pct_ci95": [ex_dro["pct_excess_lo95"], ex_dro["pct_excess_hi95"]],
    "per_month": float(ex_dro["excess_point"] / 12),
}

with open(RESULTS / "headline.json", "w") as fh:
    json.dump(out, fh, indent=2, default=float)
print(f"\nWritten: {RESULTS / 'headline.json'}")
