"""UK-37 G2: the two pre-specified attacks on the named statistic, run
before any defence is written.

ATTACK 1, severity-mix matching. The named 13.4x gap compares Ireland's
>90dpd stock with E&W's full MLAR arrears-case stock (>=1.5 per cent of
balance). Ireland's stock is far deeper (57.9 per cent of >90dpd cases are
>720dpd at 2024Q4), so if deep cases are harder to dispossess everywhere,
the unmatched ratio could be manufactured by composition. Recompute the
gap at matched arrears depth using the 04 crosswalk: at >90dpd, >180dpd
and >720dpd equivalents, E&W denominators built from the MLAR severity
bands (loose and tight variants per crosswalk grid bounds, in-possession
cases excluded). The E&W numerator is not published by severity band, so
all possessions are attributed to each matched denominator in both
systems alike (the same upper-bound convention on both sides; Ireland's
numerator gets the identical treatment against its matched stocks).

ATTACK 2, stock-flow consistency (the UK-16 lesson). Both intensities must
be flow-over-stock under one convention, and the convention must be shown
not to drive the result. Grid: denominator quarter (Q1-Q4, four-quarter
mean, prior-year Q4), E&W denominator scope (arrears cases including
versus excluding cases already in possession), Ireland numerator scope
(including versus excluding voluntary surrender; MLAR possessions include
voluntary possession, so including is the matched convention and
excluding is reported as the direction-of-scope sensitivity).

Standing rule applied at the end: the least favourable defensible cut is
the abstract's number. Output: results/attack.json.
"""

import itertools
import json

import numpy as np

from common37 import (RESULTS, SEED, load_cbi, cbi_stocks, cbi_series,
                      CBI_LBL, poisson_rate_ratio_ci)

import mlar  # noqa: E402

out = {"script": "07_attack.py", "seed": SEED}

# ------------------------------------------------------------------ inputs
cbi = load_cbi()
stocks = cbi_stocks(cbi)
repo_on = cbi_series(cbi, CBI_LBL["repo_on_order"])
repo_vol = cbi_series(cbi, CBI_LBL["repo_voluntary"])
repo_tot_y = (repo_on.add(repo_vol, fill_value=0)
              .groupby(lambda q: q[:4]).sum())
repo_ord_y = repo_on.groupby(lambda q: q[:4]).sum()

t17 = mlar.load()
arrears_c5 = t17.item("C", 5)
poss_c29 = t17.item("C", 29)
BANDS = {21: 1.5, 22: 2.5, 23: 5.0, 24: 7.5, 25: 10.0}
band_counts = {it: t17.band_counts("C", it) for it in BANDS}


def ew_band_stock(min_item: int, quarter: str) -> float:
    """E&W arrears cases in bands >= min_item's edge, count of accounts."""
    return float(sum(band_counts[it][quarter]
                     for it in BANDS if it >= min_item))


# =========================================================== ATTACK 1
print("=" * 72)
print("ATTACK 1: severity-mix matching (crosswalk cuts, 2024 and 2025)")
print("=" * 72)

# matched cells: severity threshold -> (IE stock col, E&W cut variants)
MATCHED = {
    "gt90": {"ie": "gt90", "ew_cuts": {"loose_ge1.5": 21, "tight_ge2.5": 22,
                                       "gridmax_ge5.0": 23}},
    "gt180": {"ie": "gt180", "ew_cuts": {"loose_ge2.5": 22, "tight_ge5.0": 23,
                                         "gridmax_ge7.5": 24}},
    "gt720": {"ie": "gt720", "ew_cuts": {"only_ge10": 25}},
}

a1 = {}
for year in ["2024", "2025"]:
    q4 = f"{year}Q4"
    k_ie = float(repo_tot_y[year])
    k_ew = t17.year_sum(poss_c29, int(year))
    a1[year] = {}
    for sev, spec in MATCHED.items():
        e_ie = float(stocks.loc[q4, spec["ie"]])
        ie_rate = 1000 * k_ie / e_ie
        for cut_name, min_item in spec["ew_cuts"].items():
            e_ew = ew_band_stock(min_item, q4)
            ew_rate = 1000 * k_ew / e_ew
            ratio, lo, hi = poisson_rate_ratio_ci(k_ew, e_ew, k_ie, e_ie)
            a1[year][f"{sev}|{cut_name}"] = {
                "ie_stock": e_ie, "ie_per_1000": round(ie_rate, 2),
                "ew_stock": round(e_ew, 0), "ew_per_1000": round(ew_rate, 2),
                "ew_over_ie": round(ratio, 2),
                "ci95": [round(lo, 2), round(hi, 2)]}
            print(f"{year} {sev:6s} {cut_name:14s} IE {ie_rate:6.2f} "
                  f"(n={e_ie:8,.0f})  EW {ew_rate:7.2f} (n={e_ew:9,.0f})  "
                  f"ratio {ratio:6.1f}x [{lo:5.1f}, {hi:5.1f}]")

ratios_24 = {k: v["ew_over_ie"] for k, v in a1["2024"].items()}
least_24 = min(ratios_24, key=ratios_24.get)
most_24 = max(ratios_24, key=ratios_24.get)
print(f"\n2024 matched-severity range: {ratios_24[least_24]:.1f}x "
      f"({least_24}) to {ratios_24[most_24]:.1f}x ({most_24}); "
      f"named unmatched figure was 13.4x")
out["attack1_severity_matching"] = {
    "cells": a1,
    "range_2024": {"min": ratios_24[least_24], "min_cut": least_24,
                   "max": ratios_24[most_24], "max_cut": most_24},
    "reading": "matching on arrears depth does not close the gap"
               if ratios_24[least_24] > 5 else
               "matching on arrears depth materially closes the gap",
}

# companion statistic: US delay ratio across classification schemes (03)
us = json.load(open(RESULTS / "us_leg.json"))
out["attack1_us_classification"] = {
    "delay_ratio_range": us["delay_ratio_range_across_classifications"],
    "ex_covid": us["schemes"]["S4_ex_covid"]["delay_ratio_median_months"],
    "gfc_only": us["schemes"]["S5_gfc_only"]["delay_ratio_median_months"]}

# =========================================================== ATTACK 2
print("\n" + "=" * 72)
print("ATTACK 2: stock-flow convention grid")
print("=" * 72)

QUARTER_CONV = ["Q1", "Q2", "Q3", "Q4", "mean4Q", "prevQ4"]


def stock_at(series_by_q, year: int, conv: str):
    if conv == "mean4Q":
        vals = [series_by_q(f"{year}Q{n}") for n in (1, 2, 3, 4)]
        vals = [v for v in vals if np.isfinite(v)]
        return float(np.mean(vals)) if len(vals) == 4 else np.nan
    if conv == "prevQ4":
        return series_by_q(f"{year-1}Q4")
    return series_by_q(f"{year}{conv}")


grid = {}
for year in [2024, 2025]:
    k_ew = t17.year_sum(poss_c29, year)
    rows = []
    for conv, ew_scope, ie_num in itertools.product(
            QUARTER_CONV, ["incl_in_possession", "excl_in_possession"],
            ["incl_voluntary", "on_order_only"]):
        # E&W denominator
        if ew_scope == "incl_in_possession":
            e_ew = stock_at(lambda q: float(arrears_c5[q]), year, conv)
        else:
            e_ew = stock_at(lambda q: ew_band_stock(21, q), year, conv)
        # IE
        e_ie = stock_at(lambda q: float(stocks.loc[q, "gt90"])
                        if q in stocks.index else np.nan, year, conv)
        k_ie = float((repo_tot_y if ie_num == "incl_voluntary"
                      else repo_ord_y)[str(year)])
        ratio, lo, hi = poisson_rate_ratio_ci(k_ew, e_ew, k_ie, e_ie)
        rows.append({"denominator_quarter": conv, "ew_scope": ew_scope,
                     "ie_numerator": ie_num,
                     "ie_per_1000": round(1000 * k_ie / e_ie, 2),
                     "ew_per_1000": round(1000 * k_ew / e_ew, 2),
                     "ew_over_ie": round(ratio, 2),
                     "ci95": [round(lo, 2), round(hi, 2)]})
    grid[str(year)] = rows
    rr = [r["ew_over_ie"] for r in rows]
    matched_rows = [r for r in rows if r["ie_numerator"] == "incl_voluntary"]
    mr = [r["ew_over_ie"] for r in matched_rows]
    print(f"{year}: full grid ({len(rows)} cells) ratio "
          f"{min(rr):.1f}x to {max(rr):.1f}x; matched-numerator cells "
          f"{min(mr):.1f}x to {max(mr):.1f}x")
    worst = min(matched_rows, key=lambda r: r["ew_over_ie"])
    print(f"  least favourable matched-numerator cell: "
          f"{worst['denominator_quarter']}/{worst['ew_scope']}: "
          f"{worst['ew_over_ie']:.1f}x {worst['ci95']}")

out["attack2_convention_grid"] = grid

# --------------------------------------- the abstract number (standing rule)
# least favourable defensible cut across BOTH attacks, 2024, holding the
# matched numerator convention (voluntary included on both sides, which is
# the like-for-like scope):
candidates = {}
for cell, v in a1["2024"].items():
    candidates[f"matched|{cell}"] = v["ew_over_ie"]
for r in grid["2024"]:
    if r["ie_numerator"] == "incl_voluntary":
        candidates[f"convention|{r['denominator_quarter']}|{r['ew_scope']}"] \
            = r["ew_over_ie"]
abstract_cut = min(candidates, key=candidates.get)
abstract_val = candidates[abstract_cut]
# recover its CI
ci = None
if abstract_cut.startswith("matched|"):
    ci = a1["2024"][abstract_cut.split("|", 1)[1]]["ci95"]
else:
    _, conv, scope = abstract_cut.split("|")
    ci = next(r["ci95"] for r in grid["2024"]
              if r["denominator_quarter"] == conv and r["ew_scope"] == scope
              and r["ie_numerator"] == "incl_voluntary")
print(f"\nleast favourable defensible cut (2024): {abstract_cut} = "
      f"{abstract_val:.1f}x {ci}")

named = 13.4
verdict = ("OVERTURNED" if abstract_val <= 1.5 else
           "WEAKENED" if abstract_val < (2 / 3) * named else "SURVIVES")
out["abstract_number"] = {
    "least_favourable_cut": abstract_cut,
    "ew_over_ie": abstract_val, "ci95": ci,
    "named_unmatched_2024": named,
    "all_candidate_cuts": candidates,
    "verdict": verdict}
print(f"attack outcome on the named gap: {verdict} "
      f"(named 13.4x; least favourable {abstract_val:.1f}x)")

out["pass"] = True
with open(RESULTS / "attack.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"written: {RESULTS / 'attack.json'}")
