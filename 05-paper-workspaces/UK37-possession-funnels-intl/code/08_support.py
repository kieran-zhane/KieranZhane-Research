"""UK-37 G2: supporting findings around the attacked headline.

  S1 the three-system funnel-stage matrix for 2024 (and 2025 where
     complete): stock -> proceedings -> orders -> dispossession, each
     stage per 1,000 of the matched deep-arrears stock, with the Irish
     orders-granted stage from the 02 transcription.
  S2 the Irish shadow stock: duration-in-legal-proceedings distribution
     (share of in-court cases more than 2 and more than 5 years past
     first hearing).
  S3 Spain flows panel refresh: filings, mortgage evictions, same-year
     conversion, 2013-2025.
  S4 the updated four-system annual funnel table with the G1 columns
     (orders granted, matched E&W band stocks) merged in.

Output: results/support.json, data/processed/funnel_annual_g2.csv.
"""

import json

import numpy as np
import pandas as pd

from common37 import (PROC, RESULTS, SEED, load_cbi, cbi_stocks, cbi_series,
                      CBI_LBL, UK16, wilson)

import mlar  # noqa: E402

out = {"script": "08_support.py", "seed": SEED}

cbi = load_cbi()
stocks = cbi_stocks(cbi)
repo_on_y = (cbi_series(cbi, CBI_LBL["repo_on_order"])
             .groupby(lambda q: q[:4]).sum())
repo_tot_y = (cbi_series(cbi, CBI_LBL["repo_on_order"])
              .add(cbi_series(cbi, CBI_LBL["repo_voluntary"]), fill_value=0)
              .groupby(lambda q: q[:4]).sum())

orders = pd.read_csv(PROC / "ie_possession_orders.csv").set_index("year")
t17 = mlar.load()
arrears_c5 = t17.item("C", 5)
poss_c29 = t17.item("C", 29)

moj = pd.read_csv(UK16 / "data" / "raw" / "CSVs" / "court CSV.csv")
moj.columns = [c.strip().lower() for c in moj.columns]
mo = moj[moj["possession_type"] == "Mortgage"]
ew_court = (mo.groupby(["year", "possession_action"])["value"].sum()
            .unstack(fill_value=0))
ew_court.columns = [c.lower().replace(" ", "_") for c in ew_court.columns]

us = json.load(open(RESULTS / "us_leg.json"))
st0 = json.load(open(RESULTS / "stage0.json"))

# ------------------------------------------------- S1 funnel-stage matrix
s1 = {}
for year in [2024]:
    q4 = f"{year}Q4"
    ie_gt90 = float(stocks.loc[q4, "gt90"])
    ie_legal = float(stocks.loc[q4, "legal_in_progress"])
    ie_orders = float(orders.loc[year, "cc_orders_granted"])
    ie_dec = ie_orders + float(orders.loc[year, "cc_orders_not_granted"])
    ie_inc = float(orders.loc[year, "csv_incoming_all_courts"])
    ie = {
        "stock_gt90": ie_gt90,
        "legal_proceedings_stock": ie_legal,
        "court_incoming": ie_inc,
        "cc_orders_granted": ie_orders,
        "p_order_given_decided": round(
            ie_orders / ie_dec, 3),
        "p_order_given_decided_wilson95": [
            round(x, 3) for x in wilson(ie_orders, ie_dec)],
        "repossessions_on_order": float(repo_on_y[str(year)]),
        "repossessions_total": float(repo_tot_y[str(year)]),
        "per_1000_gt90": {
            "in_legal_proceedings": round(1000 * ie_legal / ie_gt90, 1),
            "new_proceedings": round(1000 * ie_inc / ie_gt90, 1),
            "orders_granted": round(1000 * ie_orders / ie_gt90, 1),
            "dispossessions": round(1000 * float(repo_tot_y[str(year)])
                                    / ie_gt90, 1)},
    }
    ew_arr = float(arrears_c5[q4])
    ew_claims = float(ew_court.loc[year].filter(like="claim").sum())
    ew_orders = float(ew_court.loc[year].filter(like="order").sum())
    ew_repo_court = float(ew_court.loc[year, "repossessions"])
    ew_poss = t17.year_sum(poss_c29, year)
    ew = {
        "arrears_cases_q4": ew_arr,
        "moj_claims": ew_claims, "moj_orders": ew_orders,
        "moj_county_court_repossessions": ew_repo_court,
        "mlar_new_possessions": ew_poss,
        "p_order_given_claim_same_year": round(ew_orders / ew_claims, 3),
        "per_1000_arrears": {
            "claims": round(1000 * ew_claims / ew_arr, 1),
            "orders": round(1000 * ew_orders / ew_arr, 1),
            "dispossessions": round(1000 * ew_poss / ew_arr, 1)},
        "scope": "MoJ claims/orders are England and Wales; MLAR arrears "
                 "stock and possessions are UK: stage ratios mix scopes "
                 "and are labelled accordingly (UK-16 wedge, documented)"}
    s0 = us["schemes"]["S0_baseline"]
    s1[str(year)] = {
        "ireland": ie, "england_wales": ew,
        "us_judicial": {
            "p_completion_given_d180": s0["judicial"]["p_completion_given_d180"],
            "median_months": s0["judicial"]["median_months_d180_to_completion"],
            "per_1000_loanyears": s0["judicial"]
                ["completions_per_1000_loanyears_postD180"]},
        "us_non_judicial": {
            "p_completion_given_d180":
                s0["non_judicial"]["p_completion_given_d180"],
            "median_months":
                s0["non_judicial"]["median_months_d180_to_completion"],
            "per_1000_loanyears": s0["non_judicial"]
                ["completions_per_1000_loanyears_postD180"]},
    }
    print(f"S1 {year}: IE per-1000 gt90 stages "
          f"{ie['per_1000_gt90']} | EW per-1000 arrears "
          f"{ew['per_1000_arrears']} | IE P(order|decided) "
          f"{ie['p_order_given_decided']}")
out["s1_funnel_stage_matrix"] = s1

# ------------------------------------------------- S2 Irish shadow stock
dur_rows = {
    "le1y": "Up to 1 year since first court hearing",
    "y1_2": "Over 1 year and up to 2 years since first court hearing",
    "y2_5": "Over 2 years and up to 5 years since first court hearing",
    "gt5y": "Over 5 years since first court hearing"}
dur = {k: cbi_series(cbi, v) for k, v in dur_rows.items()}
s2 = {}
for q in ["2024Q4", "2025Q4"]:
    vals = {k: float(s.get(q, np.nan)) for k, s in dur.items()}
    tot = np.nansum(list(vals.values()))
    if np.isfinite(tot) and tot > 0:
        s2[q] = {"counts": vals, "total_with_hearing": tot,
                 "share_gt2y": round((vals["y2_5"] + vals["gt5y"]) / tot, 3),
                 "share_gt5y": round(vals["gt5y"] / tot, 3)}
        print(f"S2 {q}: {tot:,.0f} in-court cases past first hearing; "
              f"{s2[q]['share_gt2y']:.1%} more than 2 years past it, "
              f"{s2[q]['share_gt5y']:.1%} more than 5 years")
out["s2_ireland_duration_in_proceedings"] = s2

# ------------------------------------------------- S3 Spain flows panel
es = st0["checks"]["spain"]["cgpj"]
fil = es["eh_filings"]["annual"]
lanz = es["lanzamientos_mortgage"]["annual"]
s3 = {y: {"filings": fil[y], "evictions_mortgage": lanz.get(y),
          "evictions_per_filing": (round(lanz[y] / fil[y], 3)
                                   if y in lanz else None)}
      for y in sorted(fil) if "2013" <= y <= "2025"}
out["s3_spain_flows"] = s3
print("S3 Spain evictions per same-year filing: "
      + "  ".join(f"{y}:{v['evictions_per_filing']}"
                  for y, v in s3.items() if v["evictions_per_filing"]))

# ------------------------------------------------- S4 updated annual table
tab = pd.read_csv(PROC / "stage0_funnel_annual.csv").set_index("year")
tab["IE_cc_orders_granted"] = orders["cc_orders_granted"]
BANDS = {21: 1.5, 22: 2.5, 23: 5.0, 24: 7.5, 25: 10.0}
for it, edge in BANDS.items():
    bc = t17.band_counts("C", it)
    q4 = {int(q[:4]): float(bc[q]) for q in t17.q if q.endswith("Q4")}
    tab[f"EW_band_ge{edge}_q4"] = pd.Series(q4)
tab.to_csv(PROC / "funnel_annual_g2.csv")
print(f"S4 written: {PROC / 'funnel_annual_g2.csv'}  shape={tab.shape}")

out["pass"] = True
with open(RESULTS / "support.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"written: {RESULTS / 'support.json'}")
