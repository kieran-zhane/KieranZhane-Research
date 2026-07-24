"""UK-37 G2: the named abstract statistic, computed before the attack.

NAMED STATISTIC (fixed here, before any attack is run): the matched-
severity dispossession intensity across the three systems with a public
arrears-severity stock, 2024, expressed per 1,000 deep-arrears cases:

  Ireland:            completed repossessions (on foot of order plus
                      voluntary surrender, PDH+BTL, banks+non-banks) per
                      1,000 accounts more than 90 days past due (Q4 stock);
  England and Wales:  MLAR new lender possessions (UK, regulated plus
                      non-regulated) per 1,000 MLAR arrears cases
                      (>=1.5 per cent of balance, Q4 stock);
  United States:      the Freddie loan-level leg at matched D180 severity,
                      judicial versus non-judicial: the delay signature
                      (ratio of median months from D180 entry to completed
                      forced sale) and the level gap.

The abstract carries (a) the E&W over Ireland intensity ratio and (b) the
US delay ratio. Uncertainty: exact Poisson intervals on dispossession
counts, a conditional-binomial (Wilson) interval on the cross-system rate
ratio, seeded bootstrap intervals on the US medians (from 03).

Output: results/headline.json.
"""

import json

import numpy as np

from common37 import (RESULTS, SEED, load_cbi, cbi_stocks,
                      poisson_ci, poisson_rate_ratio_ci)

import mlar  # noqa: E402  UK-16 parser, on sys.path via common37

out = {"script": "06_headline.py", "seed": SEED}

# ------------------------------------------------------------------ Ireland
cbi = load_cbi()
stocks = cbi_stocks(cbi)
from common37 import cbi_series, CBI_LBL  # noqa: E402
repo = (cbi_series(cbi, CBI_LBL["repo_on_order"])
        .add(cbi_series(cbi, CBI_LBL["repo_voluntary"]), fill_value=0))
repo_y = repo.groupby(repo.index.str[:4]).sum()
repo_order_y = (cbi_series(cbi, CBI_LBL["repo_on_order"])
                .groupby(lambda q: q[:4]).sum())

ie = {}
for year in ["2024", "2025"]:
    q4 = f"{year}Q4"
    k = float(repo_y[year])
    row = {"repossessions_total": k,
           "repossessions_on_order": float(repo_order_y[year]),
           "stock_gt90_q4": float(stocks.loc[q4, "gt90"]),
           "stock_gt180_q4": float(stocks.loc[q4, "gt180"]),
           "stock_gt720_q4": float(stocks.loc[q4, "gt720"]),
           "arrears_total_q4": float(stocks.loc[q4, "arrears_total"])}
    for cut in ["gt90", "gt180", "gt720"]:
        e = row[f"stock_{cut}_q4"]
        lo, hi = poisson_ci(k)
        row[f"per_1000_{cut}"] = round(1000 * k / e, 2)
        row[f"per_1000_{cut}_poisson95"] = [round(1000 * lo / e, 2),
                                            round(1000 * hi / e, 2)]
    ie[year] = row
    print(f"IE {year}: {k:.0f} repossessions "
          f"({row['repossessions_on_order']:.0f} on order); per 1,000: "
          f"gt90 {row['per_1000_gt90']:.2f} "
          f"{row['per_1000_gt90_poisson95']}, "
          f"gt180 {row['per_1000_gt180']:.2f}, "
          f"gt720 {row['per_1000_gt720']:.2f}")
out["ireland"] = ie

# deep-arrears composition (the severity signature the attack turns on)
for year in ["2024"]:
    q4 = f"{year}Q4"
    out["ireland"][year]["share_gt720_of_gt90"] = round(
        float(stocks.loc[q4, "gt720"] / stocks.loc[q4, "gt90"]), 3)
print(f"IE deep signature: {out['ireland']['2024']['share_gt720_of_gt90']:.1%} "
      f"of the >90dpd stock is >720dpd (2024Q4)")

# ---------------------------------------------------------- England & Wales
t17 = mlar.load()
arrears = t17.item("C", 5)      # arrears cases at end quarter (incl in poss)
poss = t17.item("C", 29)        # new possessions in quarter
ew = {}
for year in [2024, 2025]:
    k = t17.year_sum(poss, year)
    e = float(arrears[f"{year}Q4"])
    lo, hi = poisson_ci(k)
    ew[str(year)] = {
        "new_possessions": k, "arrears_cases_q4": e,
        "per_1000_arrears": round(1000 * k / e, 2),
        "per_1000_poisson95": [round(1000 * lo / e, 2),
                               round(1000 * hi / e, 2)]}
    print(f"E&W {year}: {k:.0f} MLAR new possessions / {e:,.0f} arrears "
          f"cases = {ew[str(year)]['per_1000_arrears']:.2f} per 1,000 "
          f"{ew[str(year)]['per_1000_poisson95']}")
out["england_wales"] = ew

# ------------------------------------------------- the named gap, 2024/2025
gap = {}
for year in ["2024", "2025"]:
    k_ie = ie[year]["repossessions_total"]
    e_ie = ie[year]["stock_gt90_q4"]
    k_ew = ew[year]["new_possessions"]
    e_ew = ew[year]["arrears_cases_q4"]
    ratio, lo, hi = poisson_rate_ratio_ci(k_ew, e_ew, k_ie, e_ie)
    gap[year] = {"ew_over_ie_ratio": round(ratio, 2),
                 "ci95": [round(lo, 2), round(hi, 2)]}
    print(f"named gap {year}: E&W/IE = {ratio:.1f}x  "
          f"[{lo:.1f}, {hi:.1f}]")
out["named_gap_ew_over_ie"] = gap

# --------------------------------------------------------------- US leg
us = json.load(open(RESULTS / "us_leg.json"))
s0 = us["schemes"]["S0_baseline"]
out["us_delay_signature"] = {
    "delay_ratio_median_months": s0["delay_ratio_median_months"],
    "judicial_median_months": s0["judicial"]["median_months_d180_to_completion"],
    "judicial_median_boot95": s0["judicial"]["median_months_boot95"],
    "non_judicial_median_months":
        s0["non_judicial"]["median_months_d180_to_completion"],
    "non_judicial_median_boot95":
        s0["non_judicial"]["median_months_boot95"],
    "level_gap_p_completion": s0["level_gap_p_completion"],
    "p_completion_judicial": s0["judicial"]["p_completion_given_d180"],
    "p_completion_judicial_wilson95": s0["judicial"]["p_completion_wilson95"],
    "p_completion_non_judicial":
        s0["non_judicial"]["p_completion_given_d180"],
    "p_completion_non_judicial_wilson95":
        s0["non_judicial"]["p_completion_wilson95"],
    "completions_per_1000_loanyears_postD180": {
        "judicial": s0["judicial"]["completions_per_1000_loanyears_postD180"],
        "non_judicial":
            s0["non_judicial"]["completions_per_1000_loanyears_postD180"]},
    "range_across_classification_schemes":
        us["delay_ratio_range_across_classifications"],
}
print(f"US: delay ratio {s0['delay_ratio_median_months']}x "
      f"(medians {s0['judicial']['median_months_d180_to_completion']:.0f} vs "
      f"{s0['non_judicial']['median_months_d180_to_completion']:.0f} months), "
      f"level gap {s0['level_gap_p_completion']:+.3f}; post-D180 intensity "
      f"{s0['judicial']['completions_per_1000_loanyears_postD180']:.0f} vs "
      f"{s0['non_judicial']['completions_per_1000_loanyears_postD180']:.0f} "
      f"per 1,000 loan-years")

# --------------------------------------- context rows carried from G1 files
fhfa = json.load(open(RESULTS / "fhfa_extract.json"))
out["us_population_benchmark_2024"] = \
    fhfa["population_benchmark_per_1000_60plus"]["2024"]
st0 = json.load(open(RESULTS / "stage0.json"))
es = st0["checks"]["spain"]["cgpj"]
lanz24 = es["lanzamientos_mortgage"]["annual"]["2024"]
fil24 = es["eh_filings"]["annual"]["2024"]
out["spain_flows_2024"] = {
    "eh_filings": fil24, "lanzamientos_mortgage": lanz24,
    "lanz_per_same_year_filing": round(lanz24 / fil24, 3),
    "scope": "flows/events panel only; Spain has no public account-level "
             "arrears stock, so it sits outside the matched-severity claim"}
print(f"context: US whole-Enterprise book 2024: "
      f"{out['us_population_benchmark_2024']['sales_per_1000_60plus']:.1f} "
      f"forced sales per 1,000 60+dpd loans; Spain 2024: "
      f"{out['spain_flows_2024']['lanz_per_same_year_filing']:.3f} "
      f"mortgage evictions per same-year filing")

out["named_statistic"] = {
    "definition": "matched-severity dispossession intensity, 2024: "
                  "completed dispossessions per 1,000 deep-arrears cases "
                  "(IE: repossessions incl voluntary per 1,000 accounts "
                  ">90dpd at Q4; E&W: MLAR new possessions per 1,000 MLAR "
                  "arrears cases at Q4), the E&W/IE ratio, and the US "
                  "judicial/non-judicial delay ratio at matched D180",
    "ie_per_1000_gt90_2024": ie["2024"]["per_1000_gt90"],
    "ew_per_1000_arrears_2024": ew["2024"]["per_1000_arrears"],
    "ew_over_ie_2024": gap["2024"]["ew_over_ie_ratio"],
    "ew_over_ie_2024_ci95": gap["2024"]["ci95"],
    "us_delay_ratio": s0["delay_ratio_median_months"],
}
out["pass"] = True
with open(RESULTS / "headline.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"written: {RESULTS / 'headline.json'}")
