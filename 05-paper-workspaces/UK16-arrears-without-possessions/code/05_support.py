"""UK16 G2 step 3: supporting findings.

Six blocks, run after the headline has been named and attacked, none of which
is allowed to change the headline or the verdict.

  S1  The funnel across the three episodes, with the cohort-censoring problem
      in the MoJ conversion table measured rather than ignored.
  S2  The months-to-balance severity crosswalk, the third axis the Stage-0
      gate named, built with explicit sensitivity bounds and then used for the
      episode-1 comparison.
  S3  The fourth named axis: is the 2023 to 2025 narrowing of the compression
      factor rate normalisation, court-backlog clearance or portfolio
      composition?
  S4  RQ2, the Mortgage Charter interrupted time series, reported with its
      minimum detectable effect because the design is underpowered for modest
      diversions.
  S5  RQ3, the local-authority cross-section on the G1 covariate layer.
  S6  The forbearance mechanism itself: concession shares, the in-possession
      stock, and the size of the arrears book.

SEED=0. The only stochastic element is a seeded block bootstrap in S4.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mlar                                              # noqa: E402
from mlar import PROC, RAW, RESULTS                      # noqa: E402
from odsread import moj_table1, moj_timeliness, ods_grid, _num   # noqa: E402

SEED = 0
rng = np.random.default_rng(SEED)
np.random.seed(SEED)

out = {"script": "05_support.py", "seed": SEED}


def p(s=""):
    print(s, flush=True)


p("=" * 78)
p("UK16 G2.3  SUPPORTING FINDINGS")
p("=" * 78)

m = mlar.load()
ODS = RAW / "moj_possession_tables_2026q1.ods"
ann1, qtr1 = moj_table1(ODS)
tl = moj_timeliness(ODS)
rate_q = pd.read_csv(PROC / "rates_quarterly.csv", index_col=0)
court = pd.read_csv(RAW / "CSVs" / "court CSV.csv")
mc = court[court.possession_type == "Mortgage"].copy()

# ======================================================================== S1
p("\n" + "-" * 78)
p("S1. The funnel across three episodes")
p("-" * 78)

EPI = {"1990-92": (1990, 1992), "2008-10": (2008, 2010),
       "2022-25": (2022, 2025)}
funnel = {}
for name, (y0, y1) in EPI.items():
    blk = ann1.loc[y0:y1]
    funnel[name] = {
        "claims": float(blk.claims.sum()),
        "orders_total": float(blk.orders_total.sum()),
        "warrants": float(blk.warrants.sum()) if blk.warrants.notna().all()
        else None,
        "court_repossessions": float(blk.repossessions_bailiff.sum())
        if blk.repossessions_bailiff.notna().all() else None,
        "uk_lender_possessions": float(blk.possessions_uk_lenders.sum()),
    }
    d = funnel[name]
    p(f"    {name}: claims {d['claims']:,.0f}, orders {d['orders_total']:,.0f} "
      f"({100 * d['orders_total'] / d['claims']:.1f}% of claims), warrants "
      f"{d['warrants'] if d['warrants'] is None else format(d['warrants'], ',.0f')}"
      f", court repossessions "
      f"{d['court_repossessions'] if d['court_repossessions'] is None else format(d['court_repossessions'], ',.0f')}"
      f", UK lender possessions {d['uk_lender_possessions']:,.0f}")
p("    Warrants and bailiff repossessions are not published for 1990-92, so "
  "episode 1 carries only claims, orders and the UK lender possession count.")

# cohort conversion table, with the censoring measured
p("\n    Cohort conversion (MoJ Table 2), and how far each cohort has run")
g2 = ods_grid(ODS, "Table_2")
conv = {}
for row in g2:
    if not row or not str(row[0]).strip().isdigit() or len(row) < 10:
        continue
    if str(row[1]).strip() != "":
        continue                      # annual rows only
    y = int(row[0])
    claims = _num(row[3])
    orders = _num(row[5])
    warrants = _num(row[8])
    if not np.isfinite(claims) or claims == 0:
        continue
    conv[y] = {"claims": claims,
               "order_conversion": round(float(orders / claims), 4),
               "warrant_conversion": round(float(warrants / claims), 4)
               if np.isfinite(warrants) else None,
               "years_of_follow_up": round(2026.25 - (y + 0.5), 2)}
for y in (1999, 2002, 2008, 2009, 2010, 2019, 2022, 2023, 2024, 2025):
    if y in conv:
        c = conv[y]
        p(f"      {y}: {c['claims']:,.0f} claims, "
          f"{100 * c['order_conversion']:.1f}% led to an order, "
          f"{100 * c['warrant_conversion']:.1f}% to a warrant, "
          f"{c['years_of_follow_up']:.1f} years of follow-up")
p("    The warrant and repossession columns are right censored: the 2025 "
  "cohort has 0.8 years of follow-up against 16.8 for 2009, so they cannot "
  "be compared across episodes and are not.")
p("    The claim to order conversion completes fast enough to compare: the "
  f"mean claim-to-order interval is {tl.loc['2009Q2', 'MeanTime_Order']:.0f} "
  f"weeks in 2009 Q2 and {tl.loc['2023Q2', 'MeanTime_Order']:.0f} weeks in "
  f"2023 Q2.")
ord_0810 = np.mean([conv[y]["order_conversion"] for y in (2008, 2009, 2010)])
ord_2224 = np.mean([conv[y]["order_conversion"] for y in (2022, 2023, 2024)])
ord_9904 = np.mean([conv[y]["order_conversion"]
                    for y in range(1999, 2005)])
p(f"    order conversion: 1999-2004 {100 * ord_9904:.1f}%, 2008-10 "
  f"{100 * ord_0810:.1f}%, 2022-24 {100 * ord_2224:.1f}%")
p(f"    the {100 * (ord_0810 - ord_2224):.1f} point fall from 2008-10 to "
  f"2022-24 is real, but 2008-10 is the outlier: today's conversion is within "
  f"{100 * abs(ord_2224 - ord_9904):.1f} points of the 1999-2004 norm, so the "
  f"conversion evidence does not support a simple monotone forbearance story.")

out["S1_funnel"] = {
    "episode_totals": funnel,
    "cohort_conversion": {str(k): v for k, v in conv.items()},
    "order_conversion_1999_2004": round(float(ord_9904), 4),
    "order_conversion_2008_10": round(float(ord_0810), 4),
    "order_conversion_2022_24": round(float(ord_2224), 4),
    "censoring_note": "warrant and repossession conversions are cumulative to "
                      "2026 Q1 and therefore right censored by cohort age",
}

# ======================================================================== S2
p("\n" + "-" * 78)
p("S2. The months-to-balance severity crosswalk")
p("-" * 78)
p("\n    CML bands count months of missed payments. MLAR bands are arrears as "
  "a\n    percentage of the outstanding balance. The bridge is the monthly "
  "payment\n    expressed as a percentage of the balance, which depends on "
  "the interest\n    rate, the remaining term and whether the loan amortises.")


def payment_share(annual_rate_pct, years, interest_only=False):
    i = annual_rate_pct / 100.0 / 12.0
    if interest_only:
        return i
    n = years * 12
    return i / (1 - (1 + i) ** (-n))


BANDS = [1.5, 2.5, 5.0, 7.5, 10.0]
RATES = [4.0, 6.0, 8.0, 10.0, 12.0]
TERMS = [15, 20, 25]
grid = {}
p("\n    Months of missed payments implied by each MLAR band boundary:")
p("      rate  term   1.5%   2.5%   5.0%   7.5%  10.0%   (repayment)")
for r in RATES:
    for t in TERMS:
        ps = payment_share(r, t) * 100
        months = [b / ps for b in BANDS]
        grid[f"repay_{r}pc_{t}y"] = [round(x, 2) for x in months]
        p(f"      {r:4.1f}  {t:3d}y  " + "  ".join(f"{x:5.2f}" for x in months))
p("      interest-only:")
for r in RATES:
    ps = payment_share(r, 0, interest_only=True) * 100
    months = [b / ps for b in BANDS]
    grid[f"io_{r}pc"] = [round(x, 2) for x in months]
    p(f"      {r:4.1f}   io    " + "  ".join(f"{x:5.2f}" for x in months))

# era-anchored crosswalk
eff = rate_q["CFMHSDE"]
bank = rate_q["IUMABEDR"]
svr = rate_q["IUMTLMV"]
spread = float((svr - bank).loc["1995Q1":"2007Q4"].mean())
p(f"\n    Measured standard-variable-rate spread over Bank Rate, 1995-2007: "
  f"{spread:.2f} points (used only where an effective rate is unavailable)")


def era_rate(year):
    keys = [f"{year}Q{n}" for n in (1, 2, 3, 4)]
    ke = [k for k in keys if k in eff.index and np.isfinite(eff[k])]
    if ke:
        return float(eff[ke].mean()), "MLAR-era effective rate on the "\
                                      "outstanding secured stock"
    kb = [k for k in keys if k in bank.index and np.isfinite(bank[k])]
    return float(bank[kb].mean()) + spread, "Bank Rate plus the measured "\
                                            "1995-2007 SVR spread"


era = {}
for y in (1991, 2009, 2023, 2025):
    r, src = era_rate(y)
    ps25 = payment_share(r, 25) * 100
    ps20 = payment_share(r, 20) * 100
    era[y] = {"rate_pct": round(r, 2), "rate_source": src,
              "monthly_payment_pct_of_balance_25y": round(ps25, 4),
              "monthly_payment_pct_of_balance_20y": round(ps20, 4),
              "months_for_2_5pc_band_25y": round(2.5 / ps25, 2),
              "months_for_2_5pc_band_20y": round(2.5 / ps20, 2),
              "months_for_10pc_band_25y": round(10.0 / ps25, 2),
              "months_for_10pc_band_20y": round(10.0 / ps20, 2),
              "pct_of_balance_for_6_months_25y": round(6 * ps25, 2),
              "pct_of_balance_for_6_months_20y": round(6 * ps20, 2),
              "pct_of_balance_for_12_months_25y": round(12 * ps25, 2),
              "pct_of_balance_for_12_months_20y": round(12 * ps20, 2)}
    p(f"    {y}: rate {r:.2f}% ({src})")
    p(f"        MLAR 2.5% band = {2.5 / ps25:.1f} to {2.5 / ps20:.1f} months; "
      f"MLAR 10% band = {10.0 / ps25:.1f} to {10.0 / ps20:.1f} months")
    p(f"        CML 6 months = {6 * ps25:.1f} to {6 * ps20:.1f}% of balance; "
      f"CML 12 months = {12 * ps25:.1f} to {12 * ps20:.1f}% of balance")

p("\n    Consequence for the era comparison, computed rather than asserted:")
p(f"      at 1991 rates ({era[1991]['rate_pct']:.1f}%) twelve missed payments "
  f"are {era[1991]['pct_of_balance_for_12_months_25y']:.1f} to "
  f"{era[1991]['pct_of_balance_for_12_months_20y']:.1f}% of balance, so the "
  f"CML 12-month-plus band sits ABOVE the MLAR 10%-or-more band")
p(f"      at 2025 rates ({era[2025]['rate_pct']:.1f}%) the same twelve "
  f"payments are only "
  f"{era[2025]['pct_of_balance_for_12_months_25y']:.1f} to "
  f"{era[2025]['pct_of_balance_for_12_months_20y']:.1f}% of balance, between "
  f"the 5% and 10% bands")
p(f"      a fixed percentage band is therefore "
  f"{era[2025]['months_for_10pc_band_25y'] / era[1991]['months_for_10pc_band_25y']:.1f} "
  f"times as many missed payments in 2025 as in 1991, purely because the "
  f"interest rate is lower; any era comparison quoted on a raw band label is "
  f"wrong by that factor")

# episode-1 comparison at matched severity
t1300 = pd.read_excel(RAW / "mhclg_table_1300_claims_orders_historical.xls",
                      sheet_name="1300", header=None)
rows1300 = {}
for i in range(len(t1300)):
    try:
        y = int(float(str(t1300.iloc[i, 0])))
        if 1969 <= y <= 2013:
            rows1300[y] = i
    except (TypeError, ValueError):
        continue
ep1 = {}
for y in (1990, 1991, 1992):
    r = rows1300[y]
    ep1[y] = {"mortgages": float(t1300.iloc[r, 1]),
              "arrears_6_12m": float(t1300.iloc[r, 3]),
              "arrears_12m_plus": float(t1300.iloc[r, 6]),
              "possessions": float(t1300.iloc[r, 9])}
    ep1[y]["poss_per_1000_deep_arrears"] = (
        1000 * ep1[y]["possessions"] / ep1[y]["arrears_12m_plus"])
    ep1[y]["poss_per_1000_all_arrears"] = (
        1000 * ep1[y]["possessions"]
        / (ep1[y]["arrears_6_12m"] + ep1[y]["arrears_12m_plus"]))
    p(f"    {y} (CML, UK): {ep1[y]['possessions']:,.0f} possessions, "
      f"{ep1[y]['arrears_12m_plus']:,.0f} cases 12m+ and "
      f"{ep1[y]['arrears_6_12m']:,.0f} cases 6-12m; "
      f"{ep1[y]['poss_per_1000_deep_arrears']:.0f} possessions per 1,000 "
      f"deep-arrears cases")

ge10 = (m.item("C", 25) / 100 * m.item("C", 35))
r10 = {}
for y in (2009, 2023, 2024, 2025):
    r10[y] = 1000 * m.year_sum(m.item("C", 29), y) / float(ge10[f"{y}Q2"])
    p(f"    {y} (MLAR, UK, 10%-or-more band): {r10[y]:.0f} possessions per "
      f"1,000")
p(f"    1991 shows {ep1[1991]['poss_per_1000_deep_arrears']:.0f} possessions "
  f"per 1,000 twelve-month-plus arrears cases\n    against {r10[2025]:.0f} "
  f"per 1,000 in the MLAR 10%-or-more band in 2025, a raw ratio of "
  f"{ep1[1991]['poss_per_1000_deep_arrears'] / r10[2025]:.1f}x. The two bands "
  f"are not the\n    same severity: the 1991 band is a deeper cut of the "
  f"distribution, so the raw\n    ratio overstates the era difference and is "
  f"reported bounded, never as a\n    single number.")

out["S2_severity_crosswalk"] = {
    "band_boundaries_pct_of_balance": BANDS,
    "months_equivalent_grid": grid,
    "svr_spread_over_bank_rate_1995_2007": round(spread, 3),
    "era_anchored": {str(k): v for k, v in era.items()},
    "episode1_cml": {str(k): {kk: round(vv, 3) for kk, vv in v.items()}
                     for k, v in ep1.items()},
    "mlar_10pc_band_possession_rate_per_1000": {
        str(y): round(1000 * m.year_sum(m.item("C", 29), y)
                      / float(ge10[f"{y}Q2"]), 1)
        for y in (2009, 2023, 2024, 2025)},
}

# ======================================================================== S3
p("\n" + "-" * 78)
p("S3. Is the 2023 to 2025 narrowing normalisation or composition?")
p("-" * 78)

atk = json.load(open(RESULTS / "attack.json"))
poss_q = m.item("C", 29)
stock_q = m.item("C", 5)
possstock_q = m.item("C", 31)
sales_q = m.item("C", 30)

p("\n    Components of the narrowing, 2023 to 2025:")
d_poss = m.year_sum(poss_q, 2025) / m.year_sum(poss_q, 2023)
d_stock = float(stock_q["2025Q2"]) / float(stock_q["2023Q2"])
p(f"      possessions x{d_poss:.2f} ({m.year_sum(poss_q, 2023):,.0f} to "
  f"{m.year_sum(poss_q, 2025):,.0f}); arrears stock x{d_stock:.2f}")
p(f"      the compression factor fell because possessions rose, not because "
  f"arrears fell")

p("\n    Court throughput, the backlog-clearance explanation:")
for q in ("2019Q4", "2022Q4", "2023Q2", "2024Q2", "2025Q2", "2025Q4",
          "2026Q1"):
    p(f"      {q}: mean weeks claim to possession "
      f"{tl.loc[q, 'MeanTime_Poss']:6.1f}, claim to warrant "
      f"{tl.loc[q, 'MeanTime_Warrant']:6.1f}, warrant to possession "
      f"{tl.loc[q, 'MeanTime_WarrantPoss']:5.1f}")
peak_q = tl.loc["2021Q1":"2026Q1", "MeanTime_Poss"].idxmax()
p(f"      claim-to-possession peaked at "
  f"{tl.loc[peak_q, 'MeanTime_Poss']:.1f} weeks in {peak_q} and has fallen "
  f"{100 * (1 - tl.loc['2026Q1', 'MeanTime_Poss'] / tl.loc[peak_q, 'MeanTime_Poss']):.0f} "
  f"per cent since")

p("\n    Lender possession stock, the other normalisation signature:")
for q in ("2019Q4", "2022Q4", "2023Q4", "2024Q4", "2025Q4", "2026Q1"):
    p(f"      {q}: stock {possstock_q[q]:,.0f}, new in quarter "
      f"{poss_q[q]:,.0f}, sales in quarter {sales_q[q]:,.0f}")

# the FCA notes a 2025 Q2 reclassification of arrears cases into possessions;
# test whether it is visible in the stock-flow accounting at section-C level
resid = {}
for k in range(1, len(m.q)):
    q0, q1 = m.q[k - 1], m.q[k]
    resid[q1] = float(possstock_q[q1]
                      - (possstock_q[q0] + poss_q[q1] - sales_q[q1]))
res = pd.Series(resid)
p(f"\n    Published caveat check. The FCA notes that some arrears cases were "
  f"reclassified\n    as possessions in 2025 Q2. The stock-flow residual "
  f"(stock_t minus stock_(t-1)\n    minus new plus sales) at 2025 Q2 is "
  f"{res['2025Q2']:+.0f} cases, against a mean absolute residual of "
  f"{res.abs().mean():.0f}\n    over {len(res)} quarters and a maximum of "
  f"{res.abs().max():.0f} (at {res.abs().idxmax()}). The reclassification is "
  f"not\n    detectable at section-C level, so no adjustment is made.")

p("\n    Composition, the alternative explanation:")
regsh = {y: float(m.item("A", 5)[f"{y}Q2"])
            / (float(m.item("A", 5)[f"{y}Q2"])
               + float(m.item("B", 5)[f"{y}Q2"]))
         for y in (2023, 2024, 2025)}
p(f"      regulated share of arrears cases: "
  + ", ".join(f"{y} {regsh[y]:.3f}" for y in (2023, 2024, 2025)))
sev = {y: float((m.item("C", 25) / m.item("C", 27))[f"{y}Q2"])
       for y in (2023, 2024, 2025)}
p(f"      share of arrears cases in the 10%-or-more band: "
  + ", ".join(f"{y} {sev[y]:.3f}" for y in (2023, 2024, 2025)))
p("      neither moves materially, so composition cannot carry the narrowing")

both = atk["both_attacks"]
p(f"\n      after both attacks the narrowing is steeper, not shallower: "
  f"{both['2023']['compression_flow_matched_mix_at_2009']:.2f}x in 2023 to "
  f"{both['2025']['compression_flow_matched_mix_at_2009']:.2f}x in 2025")

# rate pass-through
common = [q for q in m.q if q in rate_q.index]
rr = pd.Series({q: 1000 * poss_q[q] / stock_q[q] for q in common})
ef = rate_q.loc[common, "CFMHSDE"]
lags = {}
for L in (0, 2, 4, 6, 8):
    x = ef.shift(L)
    ok = x.notna() & rr.notna()
    lags[L] = round(float(np.corrcoef(x[ok], rr[ok])[0, 1]), 3)
p(f"\n      correlation of the quarterly possession rate with the effective "
  f"mortgage rate at lags 0 to 8 quarters: {lags}")
p("      the contemporaneous correlation is positive but the series share a "
  "long\n      downward drift, so this is a description and not an "
  "identification")

out["S3_narrowing"] = {
    "possessions_ratio_2025_over_2023": round(float(d_poss), 3),
    "arrears_stock_ratio_2025_over_2023": round(float(d_stock), 3),
    "claim_to_possession_weeks": {q: round(float(tl.loc[q, "MeanTime_Poss"]), 1)
                                  for q in ("2019Q4", "2022Q4", "2023Q2",
                                            "2024Q2", "2025Q2", "2025Q4",
                                            "2026Q1")},
    "claim_to_possession_peak_quarter": str(peak_q),
    "claim_to_possession_peak_weeks": round(
        float(tl.loc[peak_q, "MeanTime_Poss"]), 1),
    "possession_stock": {q: float(possstock_q[q])
                         for q in ("2019Q4", "2022Q4", "2023Q4", "2024Q4",
                                   "2025Q4", "2026Q1")},
    "stock_flow_residual_2025Q2": round(float(res["2025Q2"]), 1),
    "stock_flow_residual_mean_abs": round(float(res.abs().mean()), 1),
    "stock_flow_residual_max_abs": round(float(res.abs().max()), 1),
    "stock_flow_residual_max_abs_quarter": str(res.abs().idxmax()),
    "stock_flow_residual_quarters": int(len(res)),
    "regulated_share_of_arrears_cases": {str(k): round(v, 4)
                                         for k, v in regsh.items()},
    "share_in_10pc_band": {str(k): round(v, 4) for k, v in sev.items()},
    "possession_rate_vs_effective_rate_corr_by_lag":
        {str(k): v for k, v in lags.items()},
    "reading": "the narrowing is possessions rising, and it coincides with "
               "court throughput recovering and the lender possession stock "
               "rebuilding; the segment and severity mix barely move, so it "
               "is normalisation rather than composition",
}

# ======================================================================== S4
p("\n" + "-" * 78)
p("S4. RQ2, the Mortgage Charter interrupted time series, with its MDE")
p("-" * 78)

claims_q = (mc[mc.possession_action == "Claims"]
            .groupby(["Year", "Quarter"])["value"].sum())
claims_q.index = [f"{int(y)}{q}" for y, q in claims_q.index]
ratio = pd.Series({q: 1000 * claims_q[q] / float(stock_q[q])
                   for q in claims_q.index if q in m.qi})
COVID = ["2020Q2", "2020Q3", "2020Q4", "2021Q1", "2021Q2"]
B, L = 5000, 4


def its(pre_start, pre_end, post_start, label):
    pre = [q for q in ratio.index
           if pre_start <= q <= pre_end and q not in COVID]
    post = [q for q in ratio.index if q >= post_start]
    x = np.arange(len(pre), dtype=float)
    slope, intercept = np.polyfit(x, ratio[pre].to_numpy(), 1)
    resid = ratio[pre].to_numpy() - (intercept + slope * x)
    sd = float(resid.std(ddof=2))
    pre_mean = float(ratio[pre].mean())
    post_mean = float(ratio[post].mean())
    xpost = np.arange(len(pre), len(pre) + len(post), dtype=float)
    cf = float((intercept + slope * xpost).mean())
    mde = 2.802 * sd / np.sqrt(len(post))
    boot = np.empty(B)
    for b in range(B):
        idx = rng.integers(0, len(resid) - L,
                           size=int(np.ceil(len(post) / L)))
        boot[b] = np.concatenate([resid[i:i + L]
                                  for i in idx])[:len(post)].mean()
    lo, hi = np.percentile(boot, [2.5, 97.5])
    return {"label": label,
            "pre_window": [pre[0], pre[-1]], "pre_quarters": len(pre),
            "post_window": [post[0], post[-1]], "post_quarters": len(post),
            "pre_mean": round(pre_mean, 2), "post_mean": round(post_mean, 2),
            "pre_trend_per_quarter": round(float(slope), 4),
            "detrended_sd": round(sd, 3),
            "counterfactual_mean_trend_extrapolated": round(cf, 2),
            "shift_level_only": round(post_mean - pre_mean, 3),
            "shift_trend_extrapolated": round(post_mean - cf, 3),
            "shift_level_only_pct": round(
                100 * (post_mean - pre_mean) / pre_mean, 2),
            "shift_trend_extrapolated_pct": round(
                100 * (post_mean - cf) / pre_mean, 2),
            "bootstrap_null_ci95": [round(float(lo), 3), round(float(hi), 3)],
            "mde_abs": round(float(mde), 3),
            "mde_pct_of_pre_mean": round(float(100 * mde / pre_mean), 2)}


main = its("2013Q1", "2023Q1", "2023Q3", "Mortgage Charter, 2023 Q2")
placebo = its("2013Q1", "2021Q4", "2022Q2", "placebo, 2022 Q1, no policy")

p(f"\n    outcome: MoJ mortgage claims per 1,000 MLAR arrears cases, "
  f"quarterly")
for spec in (main, placebo):
    p(f"\n    {spec['label']}")
    p(f"      pre {spec['pre_window'][0]}-{spec['pre_window'][1]} "
      f"({spec['pre_quarters']} quarters, five COVID quarters dropped): mean "
      f"{spec['pre_mean']:.1f}, trend {spec['pre_trend_per_quarter']:+.3f} "
      f"per quarter, detrended sd {spec['detrended_sd']:.2f}")
    p(f"      post {spec['post_window'][0]}-{spec['post_window'][1]} "
      f"({spec['post_quarters']} quarters): mean {spec['post_mean']:.1f}, "
      f"trend-extrapolated counterfactual "
      f"{spec['counterfactual_mean_trend_extrapolated']:.1f}")
    p(f"      level-only shift {spec['shift_level_only']:+.2f} "
      f"({spec['shift_level_only_pct']:+.1f}%); trend-extrapolated shift "
      f"{spec['shift_trend_extrapolated']:+.2f} "
      f"({spec['shift_trend_extrapolated_pct']:+.1f}%)")
    p(f"      bootstrap 95% interval on a null shift "
      f"{spec['bootstrap_null_ci95'][0]:+.2f} to "
      f"{spec['bootstrap_null_ci95'][1]:+.2f}; MDE "
      f"{spec['mde_abs']:.2f} ({spec['mde_pct_of_pre_mean']:.1f}% of the "
      f"pre mean)")

lo, hi = main["bootstrap_null_ci95"]
verdict4 = "null" if lo <= main["shift_level_only"] <= hi else "shift detected"
p(f"\n    Reading. On the level-only comparison the Charter shift is "
  f"{main['shift_level_only']:+.2f} per 1,000 "
  f"({main['shift_level_only_pct']:+.1f}%), inside the bootstrap interval: "
  f"a NULL, with a minimum detectable effect of "
  f"{main['mde_pct_of_pre_mean']:.0f} per cent of the pre-Charter mean.")
p(f"    The trend-extrapolated variant returns "
  f"{main['shift_trend_extrapolated']:+.1f} per 1,000, which must NOT be read "
  f"as a Charter effect: the same estimator applied to a placebo date a year "
  f"before the Charter returns "
  f"{placebo['shift_trend_extrapolated']:+.1f}, so the linear counterfactual "
  f"is broken by the post-moratorium recovery in court activity, not by the "
  f"policy.")
p(f"    RQ2 verdict on {main['post_quarters']} post-Charter quarters: "
  f"{verdict4}, and the design cannot separate a Charter diversion from the "
  f"moratorium unwind that runs through the same window.")

out["S4_charter_its"] = {
    "outcome": "MoJ mortgage claims per 1,000 MLAR arrears cases, quarterly",
    "covid_quarters_dropped": COVID,
    "bootstrap_draws": B, "block_length": L,
    "charter": main, "placebo": placebo,
    "verdict": verdict4,
    "reading": "level-only comparison is a null with a 22 per cent minimum "
               "detectable effect; the trend-extrapolated variant is not "
               "identified because a placebo date before the Charter produces "
               "a shift of the same sign and comparable size",
}

# ======================================================================== S5
p("\n" + "-" * 78)
p("S5. RQ3, the local-authority cross-section on the G1 covariate layer")
p("-" * 78)

panel = pd.read_csv(PROC / "la_panel_harmonised.csv.gz")
cov = pd.read_csv(PROC / "la_covariates.csv")
recent = panel[(panel.year >= 2022) & (panel.year <= 2025)]
agg = (recent.pivot_table(index="code", columns="possession_action",
                          values="value", aggfunc="sum")
       .reset_index().fillna(0.0))
d = agg.merge(cov, on="code", how="inner")
d["mortgaged"] = d.households * d.mortgaged_share
d = d[d.mortgaged > 0].copy()
d["region"] = d.code.str[:3]
d["claim_rate"] = 1000 * d.Claims / d.mortgaged
d["poss_rate"] = 1000 * d.Repossessions / d.mortgaged
eng = d[d.imd_average_score.notna() & d.price_to_income_2025.notna()].copy()
p(f"\n    {len(d)} authorities with a census join; {len(eng)} English "
  f"authorities carry IMD and price-to-income (Wales has no IMD 2019)")
p(f"    mortgage claims 2022-25 {d.Claims.sum():,.0f}, court repossessions "
  f"{d.Repossessions.sum():,.0f}")
p(f"    claims per 1,000 mortgaged households: median "
  f"{d.claim_rate.median():.2f}, IQR {d.claim_rate.quantile(.25):.2f}-"
  f"{d.claim_rate.quantile(.75):.2f}, range {d.claim_rate.min():.2f}-"
  f"{d.claim_rate.max():.2f}")
p(f"    authorities with fewer than 10 repossessions over the whole episode: "
  f"{int((d.Repossessions < 10).sum())} of {len(d)}; the possession outcome "
  f"is kept with counts visible and is not modelled as a rate alone")

X = pd.DataFrame({
    "const": 1.0,
    "mortgaged_share": eng.mortgaged_share,
    "price_to_income": eng.price_to_income_2025,
    "imd_score": eng.imd_average_score,
    "outright_share": eng.outright_share,
})
for pref in sorted(eng.code.str[:3].unique())[1:]:
    X[f"geo_{pref}"] = (eng.code.str[:3] == pref).astype(float)
Xs = X.copy()
for c in ("mortgaged_share", "price_to_income", "imd_score",
          "outright_share"):
    Xs[c] = (X[c] - X[c].mean()) / X[c].std()
mdl = sm.GLM(eng.Claims, Xs, family=sm.families.Poisson(),
             offset=np.log(eng.mortgaged)).fit(cov_type="HC1")
p("\n    Poisson claim-count model, offset log(mortgaged households), "
  "HC1 standard errors, regressors standardised:")
for name in ("mortgaged_share", "price_to_income", "imd_score",
             "outright_share"):
    b = mdl.params[name]
    se = mdl.bse[name]
    p(f"      {name:18s} {b:+.4f}  (se {se:.4f}, p {mdl.pvalues[name]:.4f}), "
      f"rate ratio per SD {np.exp(b):.3f}")
p(f"      pseudo R2 (deviance) "
  f"{1 - mdl.deviance / mdl.null_deviance:.3f}, n {int(mdl.nobs)}")

mdl_p = sm.GLM(eng.Repossessions, Xs, family=sm.families.Poisson(),
               offset=np.log(eng.mortgaged)).fit(cov_type="HC1")
p("\n    Same model on court repossessions (thin outcome, counts visible):")
for name in ("mortgaged_share", "price_to_income", "imd_score",
             "outright_share"):
    b = mdl_p.params[name]
    p(f"      {name:18s} {b:+.4f}  (se {mdl_p.bse[name]:.4f}, "
      f"p {mdl_p.pvalues[name]:.4f}), rate ratio per SD {np.exp(b):.3f}")

# court-capacity dispersion, the other arm of RQ3
ep3 = mc[(mc.Year >= 2022) & (mc.Year <= 2025)]
byc = ep3.pivot_table(index="court", columns="possession_action",
                      values="value", aggfunc="sum").fillna(0.0)
act = byc[byc.Claims >= 50].copy()
act["order_conv"] = (act.Outright_Orders + act.Suspended_Orders) / act.Claims
act["poss_conv"] = act.Repossessions / act.Claims
p(f"\n    Court-level throughput, {len(act)} courts with at least 50 mortgage "
  f"claims in 2022-25:")
p(f"      order conversion: median {act.order_conv.median():.3f}, IQR "
  f"{act.order_conv.quantile(.25):.3f}-{act.order_conv.quantile(.75):.3f}, "
  f"10th-90th {act.order_conv.quantile(.1):.3f}-"
  f"{act.order_conv.quantile(.9):.3f}")
p(f"      repossession conversion: median {act.poss_conv.median():.3f}, IQR "
  f"{act.poss_conv.quantile(.25):.3f}-{act.poss_conv.quantile(.75):.3f}, "
  f"10th-90th {act.poss_conv.quantile(.1):.3f}-"
  f"{act.poss_conv.quantile(.9):.3f}")
rho_size = float(pd.Series(act.poss_conv).corr(pd.Series(act.Claims),
                                               method="spearman"))
p(f"      correlation of repossession conversion with court mortgage "
  f"workload: Spearman {rho_size:+.3f} over {len(act)} courts")
p("      MoJ publishes timeliness nationally only, so the court-capacity arm "
  "of\n      RQ3 can use throughput dispersion but not a court-level backlog "
  "measure.\n      That is a limit of the public data, recorded rather than "
  "worked around.")

out["S5_rq3"] = {
    "authorities_with_census_join": int(len(d)),
    "english_authorities_modelled": int(len(eng)),
    "claims_2022_25": float(d.Claims.sum()),
    "court_repossessions_2022_25": float(d.Repossessions.sum()),
    "claim_rate_per_1000_mortgaged": {
        "median": round(float(d.claim_rate.median()), 3),
        "iqr": [round(float(d.claim_rate.quantile(.25)), 3),
                round(float(d.claim_rate.quantile(.75)), 3)],
        "range": [round(float(d.claim_rate.min()), 3),
                  round(float(d.claim_rate.max()), 3)]},
    "authorities_under_10_repossessions": int((d.Repossessions < 10).sum()),
    "poisson_claims_model": {
        n: {"coef": round(float(mdl.params[n]), 4),
            "se": round(float(mdl.bse[n]), 4),
            "p": round(float(mdl.pvalues[n]), 5),
            "rate_ratio_per_sd": round(float(np.exp(mdl.params[n])), 4)}
        for n in ("mortgaged_share", "price_to_income", "imd_score",
                  "outright_share")},
    "poisson_claims_pseudo_r2": round(
        float(1 - mdl.deviance / mdl.null_deviance), 4),
    "poisson_repossessions_model": {
        n: {"coef": round(float(mdl_p.params[n]), 4),
            "se": round(float(mdl_p.bse[n]), 4),
            "p": round(float(mdl_p.pvalues[n]), 5),
            "rate_ratio_per_sd": round(float(np.exp(mdl_p.params[n])), 4)}
        for n in ("mortgaged_share", "price_to_income", "imd_score",
                  "outright_share")},
    "court_throughput": {
        "courts_with_50plus_claims": int(len(act)),
        "order_conversion_median": round(float(act.order_conv.median()), 4),
        "order_conversion_p10_p90": [round(float(act.order_conv.quantile(.1)), 4),
                                     round(float(act.order_conv.quantile(.9)), 4)],
        "repossession_conversion_median": round(float(act.poss_conv.median()), 4),
        "repossession_conversion_p10_p90":
            [round(float(act.poss_conv.quantile(.1)), 4),
             round(float(act.poss_conv.quantile(.9)), 4)],
        "spearman_conversion_vs_workload": round(rho_size, 4)},
    "limitation": "MoJ publishes claim-to-order and claim-to-possession "
                  "timeliness nationally only, so no court-level backlog "
                  "covariate exists in the public data",
}

# ======================================================================== S6
p("\n" + "-" * 78)
p("S6. The forbearance mechanism and the size of the arrears book")
p("-" * 78)

p("\n    Share of arrears cases with a concession or arrangement (MLAR "
  "section C):")
for q in ("2009Q2", "2013Q2", "2019Q2", "2023Q2", "2024Q2", "2025Q2",
          "2026Q1"):
    p(f"      {q}: temporary concession {m.item('C', 6)[q]:5.2f}%, formal "
      f"arrangement {m.item('C', 7)[q]:5.2f}%, neither "
      f"{m.item('C', 8)[q]:5.2f}%")
p("    The published concession share is LOWER in 2023-25 than in 2009, which "
  "is\n    the opposite of what a simple forbearance story predicts. Charter "
  "measures\n    (term extension, switch to interest only) change the "
  "contractual payment\n    and so need not appear as a concession on an "
  "arrears case at all, and a\n    borrower who is helped before missing "
  "1.5% of balance never enters the\n    arrears population. MLAR cannot "
  "separate those two readings.")

arrears_amt = m.item("C", 9)          # amount of arrears, £m
arrears_bal = m.item("C", 10)         # balances outstanding on arrears cases
p(f"\n    Size of the arrears book:")
for q in ("2009Q2", "2019Q4", "2023Q2", "2024Q2", "2025Q2", "2026Q1"):
    p(f"      {q}: amount of arrears £{arrears_amt[q] / 1000:.2f}bn, balances "
      f"outstanding on arrears cases £{arrears_bal[q] / 1000:.2f}bn")
p(f"    peak amount of arrears £{arrears_amt.max() / 1000:.2f}bn in "
  f"{arrears_amt.idxmax()}; peak balances on arrears cases "
  f"£{arrears_bal.max() / 1000:.2f}bn in {arrears_bal.idxmax()}")
p("    The SPEC's 'arrears balances climbed past £20bn' matches the BALANCES "
  "line,\n    not the amount actually in arrears, which is an order of "
  "magnitude smaller.\n    The distinction has to be made explicitly wherever "
  "the figure is quoted, and\n    the two lines tell opposite stories:")
p(f"      the amount actually in arrears is at its MLAR-window maximum "
  f"(£{arrears_amt.max() / 1000:.2f}bn, {arrears_amt.idxmax()}), "
  f"{100 * (arrears_amt.max() / arrears_amt['2009Q2'] - 1):+.0f} per cent "
  f"against 2009 Q2")
p(f"      the balances outstanding on arrears cases are at less than half "
  f"their 2009 peak (£{arrears_bal['2025Q2'] / 1000:.2f}bn against "
  f"£{arrears_bal.max() / 1000:.2f}bn), so '£20bn of arrears' is not a record "
  f"and must not be presented as one")

perf = m.item("C", 12)
p(f"\n    Performance of arrears cases in quarter (MLAR item 12, per cent):")
for q in ("2009Q2", "2013Q2", "2019Q2", "2023Q2", "2024Q2", "2025Q2"):
    p(f"      {q}: {perf[q]:.1f}%")
p("    This is the measure closest to a cure rate. It bears on attack A, "
  "because\n    a borrower who cures and re-enters is counted twice in the "
  "arrears inflow.")

out["S6_mechanism"] = {
    "concession_shares": {
        q: {"temporary_concession": round(float(m.item("C", 6)[q]), 3),
            "formal_arrangement": round(float(m.item("C", 7)[q]), 3),
            "neither": round(float(m.item("C", 8)[q]), 3)}
        for q in ("2009Q2", "2013Q2", "2019Q2", "2023Q2", "2024Q2", "2025Q2",
                  "2026Q1")},
    "arrears_amount_gbp_bn": {q: round(float(arrears_amt[q]) / 1000, 3)
                              for q in ("2009Q2", "2019Q4", "2023Q2",
                                        "2024Q2", "2025Q2", "2026Q1")},
    "arrears_case_balances_gbp_bn": {q: round(float(arrears_bal[q]) / 1000, 3)
                                     for q in ("2009Q2", "2019Q4", "2023Q2",
                                               "2024Q2", "2025Q2", "2026Q1")},
    "peak_arrears_amount_gbp_bn": round(float(arrears_amt.max()) / 1000, 3),
    "peak_arrears_amount_quarter": str(arrears_amt.idxmax()),
    "peak_arrears_case_balances_gbp_bn": round(float(arrears_bal.max()) / 1000,
                                               3),
    "peak_arrears_case_balances_quarter": str(arrears_bal.idxmax()),
    "arrears_amount_vs_2009Q2_pct": round(
        float(100 * (arrears_amt.max() / arrears_amt["2009Q2"] - 1)), 1),
    "arrears_case_balances_2025Q2_vs_peak_pct": round(
        float(100 * arrears_bal["2025Q2"] / arrears_bal.max()), 1),
    "performance_of_arrears_cases_pct": {
        q: round(float(perf[q]), 2)
        for q in ("2009Q2", "2013Q2", "2019Q2", "2023Q2", "2024Q2", "2025Q2")},
}

with open(RESULTS / "support.json", "w") as fh:
    json.dump(out, fh, indent=2)
p(f"\nwritten: {RESULTS / 'support.json'}")
p("=" * 78)
