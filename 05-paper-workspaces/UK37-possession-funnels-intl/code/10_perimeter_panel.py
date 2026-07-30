"""UK-37 rebuild: the regulatory perimeter as a first-class scope dimension,
and the full year panel on both perimeters.

WHY THIS SCRIPT EXISTS. The round-1 draft measured England and Wales on MLAR
table 1.7 section C, which POOLS the FCA-regulated and the non-regulated
residential book, and compared it against the whole Irish book. The red team
showed that this is not a like-for-like comparison of two conduct-regulated
systems, because section B (non-regulated, outside MCOB and outside the
Mortgage Charter) supplies a majority of the English possession numerator
from a fifth of the English arrears stock, while Ireland's out-of-perimeter
segment (BTL, outside the CCMA) runs the other way. The perimeter is the one
scope dimension the round-1 convention grid omitted, and it is the dimension
the companion study [1] identifies as decisive.

The second omission was the calendar. The round-1 draft reported 2024 and
2025 only. Both series cover sixteen common years, and the ratio over those
years ranges from below 1 to above 18 on the identical construction.

WHAT IT COMPUTES.

  PART 1  perimeter x perimeter crossing of the named Q4 construction:
          MLAR sections A (regulated), B (non-regulated), C (pooled)
          against CBI PDH (CCMA-covered), BTL (outside the CCMA) and
          PDH+BTL (pooled), for 2024 and 2025.

  PART 2  the convention grid of the round-1 Attack 2 (denominator quarter,
          England and Wales in-possession scope, Irish numerator scope)
          RE-RUN INSIDE each of the three like-for-like perimeter pairings,
          so that perimeter enters the grid rather than sitting outside it.

  PART 3  matched-severity cells (the round-1 Attack 1 arithmetic) computed
          on each perimeter, so the reader can see that the matched cells
          move with the perimeter exactly as the unmatched cells do.

  PART 4  the full year panel, every year both series cover, on the
          conduct-regulated and the pooled perimeter, at the named Q4
          convention, with both systems' intensities beside the ratio.

  PART 5  the least favourable defensible cut over the whole enlarged space
          (perimeter x convention x matched severity x year).

Deterministic, SEED=0. Output: results/perimeter_panel.json.
"""

import itertools
import json

import numpy as np

from common37 import (RESULTS, SEED, load_cbi, cbi_stocks, cbi_series,
                      CBI_LBL, poisson_ci, poisson_rate_ratio_ci)

import mlar  # noqa: E402

out = {"script": "10_perimeter_panel.py", "seed": SEED}

# --------------------------------------------------------------- definitions
# England and Wales perimeter: MLAR table 1.7 sections.
EW_PERIM = {
    "regulated": "A",        # FCA-regulated residential lending: MCOB applies
    "non_regulated": "B",    # outside MCOB and outside the Mortgage Charter
    "pooled": "C",           # A + B, the round-1 headline scope
}
# Irish perimeter: CBI mortgage formats.
IE_PERIM = {
    "regulated": ("PDH",),           # primary dwelling house: CCMA applies
    "non_regulated": ("BTL",),       # buy-to-let: outside the CCMA
    "pooled": ("PDH", "BTL"),        # the round-1 headline scope
}
PAIRINGS = ["regulated", "non_regulated", "pooled"]

BANDS = {21: 1.5, 22: 2.5, 23: 5.0, 24: 7.5, 25: 10.0}

# --------------------------------------------------------------------- inputs
cbi = load_cbi()
t17 = mlar.load()

ie_stocks = {p: cbi_stocks(cbi, formats=f) for p, f in IE_PERIM.items()}
ie_repo_tot, ie_repo_ord = {}, {}
for p, f in IE_PERIM.items():
    on = cbi_series(cbi, CBI_LBL["repo_on_order"], formats=f)
    vol = cbi_series(cbi, CBI_LBL["repo_voluntary"], formats=f)
    ie_repo_tot[p] = on.add(vol, fill_value=0).groupby(lambda q: q[:4]).sum()
    ie_repo_ord[p] = on.groupby(lambda q: q[:4]).sum()

ew_arrears = {p: t17.item(s, 5) for p, s in EW_PERIM.items()}
ew_poss = {p: t17.item(s, 29) for p, s in EW_PERIM.items()}
ew_bands = {p: {it: t17.band_counts(s, it) for it in BANDS}
            for p, s in EW_PERIM.items()}


def ew_band_stock(perim: str, min_item: int, quarter: str) -> float:
    return float(sum(ew_bands[perim][it][quarter]
                     for it in BANDS if it >= min_item))


# The BTL reporting population phases in: CBI publishes no BTL cells before
# 2012Q2, so the pooled Irish series is PDH-only in 2010 and 2011. Measured
# here rather than assumed, and carried on every affected panel row.
btl_first = cbi_series(cbi, CBI_LBL["arrears_total"],
                       formats=("BTL",)).dropna().index[0]
out["btl_coverage_starts"] = btl_first

# =========================================================== PART 1: crossing
print("=" * 76)
print("PART 1  perimeter x perimeter crossing, named Q4 construction")
print("=" * 76)

cross = {}
for year in ["2024", "2025"]:
    q4 = f"{year}Q4"
    cross[year] = {}
    for ew_p, ie_p in itertools.product(PAIRINGS, PAIRINGS):
        k_ew = t17.year_sum(ew_poss[ew_p], int(year))
        e_ew = float(ew_arrears[ew_p][q4])
        k_ie = float(ie_repo_tot[ie_p][year])
        e_ie = float(ie_stocks[ie_p].loc[q4, "gt90"])
        ratio, lo, hi = poisson_rate_ratio_ci(k_ew, e_ew, k_ie, e_ie)
        plo, phi = poisson_ci(k_ie)
        cross[year][f"EW_{ew_p}|IE_{ie_p}"] = {
            "ew_possessions": k_ew, "ew_arrears_q4": e_ew,
            "ew_per_1000": round(1000 * k_ew / e_ew, 2),
            "ie_repossessions": k_ie, "ie_gt90_q4": e_ie,
            "ie_per_1000": round(1000 * k_ie / e_ie, 2),
            "ie_per_1000_poisson95": [round(1000 * plo / e_ie, 2),
                                      round(1000 * phi / e_ie, 2)],
            "ew_over_ie": round(ratio, 2), "ci95": [round(lo, 2), round(hi, 2)]}
    for key in ["EW_regulated|IE_regulated", "EW_pooled|IE_pooled",
                "EW_non_regulated|IE_non_regulated",
                "EW_regulated|IE_pooled"]:
        v = cross[year][key]
        print(f"{year} {key:38s} EW {v['ew_per_1000']:7.2f} "
              f"IE {v['ie_per_1000']:5.2f}  ratio {v['ew_over_ie']:6.2f} "
              f"[{v['ci95'][0]:.2f}, {v['ci95'][1]:.2f}]")

# the within-England-and-Wales perimeter spread, itself a finding
for year in ["2024", "2025"]:
    q4 = f"{year}Q4"
    reg = cross[year]["EW_regulated|IE_regulated"]
    non = cross[year]["EW_non_regulated|IE_non_regulated"]
    pool = cross[year]["EW_pooled|IE_pooled"]
    share_num = non["ew_possessions"] / pool["ew_possessions"]
    share_den = non["ew_arrears_q4"] / pool["ew_arrears_q4"]
    cross[year]["_ew_perimeter_spread"] = {
        "regulated_per_1000": reg["ew_per_1000"],
        "non_regulated_per_1000": non["ew_per_1000"],
        "internal_ratio_nonreg_over_reg":
            round(non["ew_per_1000"] / reg["ew_per_1000"], 2),
        "non_regulated_share_of_possessions": round(share_num, 4),
        "non_regulated_share_of_arrears_stock": round(share_den, 4)}
    ie_reg, ie_non = reg["ie_per_1000"], non["ie_per_1000"]
    cross[year]["_ie_perimeter_spread"] = {
        "pdh_per_1000": ie_reg, "btl_per_1000": ie_non,
        "internal_ratio_btl_over_pdh": round(ie_non / ie_reg, 2),
        "btl_share_of_repossessions":
            round(non["ie_repossessions"] / pool["ie_repossessions"], 4),
        "btl_share_of_gt90_stock":
            round(non["ie_gt90_q4"] / pool["ie_gt90_q4"], 4)}
    s = cross[year]["_ew_perimeter_spread"]
    print(f"{year} E&W internal: regulated {s['regulated_per_1000']:.2f} vs "
          f"non-regulated {s['non_regulated_per_1000']:.2f} per 1,000 "
          f"({s['internal_ratio_nonreg_over_reg']:.2f}x); non-regulated is "
          f"{s['non_regulated_share_of_arrears_stock']:.1%} of the stock and "
          f"{s['non_regulated_share_of_possessions']:.1%} of possessions")
    t = cross[year]["_ie_perimeter_spread"]
    print(f"{year} IE  internal: PDH {t['pdh_per_1000']:.2f} vs BTL "
          f"{t['btl_per_1000']:.2f} per 1,000 "
          f"({t['internal_ratio_btl_over_pdh']:.2f}x)")
out["part1_perimeter_crossing"] = cross

# ================================================ PART 2: convention x perimeter
print("\n" + "=" * 76)
print("PART 2  stock-flow convention grid re-run inside each perimeter")
print("=" * 76)

QUARTER_CONV = ["Q1", "Q2", "Q3", "Q4", "mean4Q", "prevQ4"]


def stock_at(fn, year: int, conv: str):
    if conv == "mean4Q":
        vals = [fn(f"{year}Q{n}") for n in (1, 2, 3, 4)]
        vals = [v for v in vals if np.isfinite(v)]
        return float(np.mean(vals)) if len(vals) == 4 else np.nan
    if conv == "prevQ4":
        return fn(f"{year-1}Q4")
    return fn(f"{year}{conv}")


grid = {}
for year in [2024, 2025]:
    grid[str(year)] = {}
    for perim in PAIRINGS:
        ew_p, ie_p = perim, perim
        k_ew = t17.year_sum(ew_poss[ew_p], year)
        st = ie_stocks[ie_p]
        rows = []
        for conv, ew_scope, ie_num in itertools.product(
                QUARTER_CONV, ["incl_in_possession", "excl_in_possession"],
                ["incl_voluntary", "on_order_only"]):
            if ew_scope == "incl_in_possession":
                e_ew = stock_at(lambda q: float(ew_arrears[ew_p][q]),
                                year, conv)
            else:
                e_ew = stock_at(lambda q: ew_band_stock(ew_p, 21, q),
                                year, conv)
            e_ie = stock_at(lambda q: float(st.loc[q, "gt90"])
                            if q in st.index else np.nan, year, conv)
            k_ie = float((ie_repo_tot[ie_p] if ie_num == "incl_voluntary"
                          else ie_repo_ord[ie_p])[str(year)])
            ratio, lo, hi = poisson_rate_ratio_ci(k_ew, e_ew, k_ie, e_ie)
            rows.append({"denominator_quarter": conv, "ew_scope": ew_scope,
                         "ie_numerator": ie_num,
                         "ie_per_1000": round(1000 * k_ie / e_ie, 2),
                         "ew_per_1000": round(1000 * k_ew / e_ew, 2),
                         "ew_over_ie": round(ratio, 2),
                         "ci95": [round(lo, 2), round(hi, 2)]})
        grid[str(year)][perim] = rows
        like = [r["ew_over_ie"] for r in rows
                if r["ie_numerator"] == "incl_voluntary"]
        print(f"{year} {perim:14s} like-for-like cells "
              f"{min(like):6.2f} to {max(like):6.2f}  (all {len(rows)} cells "
              f"{min(r['ew_over_ie'] for r in rows):.2f} to "
              f"{max(r['ew_over_ie'] for r in rows):.2f})")
out["part2_convention_grid_by_perimeter"] = grid

# ============================================ PART 3: matched severity by perimeter
print("\n" + "=" * 76)
print("PART 3  matched-severity cells recomputed on each perimeter")
print("=" * 76)

MATCHED = {
    "gt90": {"ie": "gt90", "ew_cuts": {"loose_ge1.5": 21, "tight_ge2.5": 22,
                                       "gridmax_ge5.0": 23}},
    "gt180": {"ie": "gt180", "ew_cuts": {"loose_ge2.5": 22, "tight_ge5.0": 23,
                                         "gridmax_ge7.5": 24}},
    "gt720": {"ie": "gt720", "ew_cuts": {"only_ge10": 25}},
}

matched = {}
for year in ["2024", "2025"]:
    q4 = f"{year}Q4"
    matched[year] = {}
    for perim in PAIRINGS:
        k_ie = float(ie_repo_tot[perim][year])
        k_ew = t17.year_sum(ew_poss[perim], int(year))
        cells = {}
        for sev, spec in MATCHED.items():
            e_ie = float(ie_stocks[perim].loc[q4, spec["ie"]])
            for cut_name, min_item in spec["ew_cuts"].items():
                e_ew = ew_band_stock(perim, min_item, q4)
                ratio, lo, hi = poisson_rate_ratio_ci(k_ew, e_ew, k_ie, e_ie)
                cells[f"{sev}|{cut_name}"] = {
                    "ie_per_1000": round(1000 * k_ie / e_ie, 2),
                    "ew_per_1000": round(1000 * k_ew / e_ew, 2),
                    "ew_over_ie": round(ratio, 2),
                    "ci95": [round(lo, 2), round(hi, 2)]}
        matched[year][perim] = cells
        rr = [c["ew_over_ie"] for c in cells.values()]
        print(f"{year} {perim:14s} matched cells {min(rr):6.2f} to {max(rr):6.2f}")
out["part3_matched_severity_by_perimeter"] = matched

# ======================================================= PART 4: the year panel
print("\n" + "=" * 76)
print("PART 4  full year panel, both perimeters, named Q4 construction")
print("=" * 76)

# every year for which BOTH series carry a complete four-quarter flow and a
# Q4 stock, on the given perimeter
def panel_years(perim: str):
    st = ie_stocks[perim]
    ys = []
    for y in range(2007, 2027):
        q4 = f"{y}Q4"
        if q4 not in st.index or not np.isfinite(st.loc[q4, "gt90"]):
            continue
        if str(y) not in ie_repo_tot[perim].index:
            continue
        # Irish flow must have all four quarters reported
        on = cbi_series(cbi, CBI_LBL["repo_on_order"], formats=IE_PERIM[perim])
        if sum(1 for q in on.index if q.startswith(str(y))) < 4:
            continue
        k_ew = t17.year_sum(ew_poss[perim], y)
        if not np.isfinite(k_ew) or q4 not in t17.qi:
            continue
        ys.append(y)
    return ys


panel = {}
for perim in ["regulated", "pooled"]:
    years = panel_years(perim)
    rows = []
    for y in years:
        q4 = f"{y}Q4"
        k_ie = float(ie_repo_tot[perim][str(y)])
        e_ie = float(ie_stocks[perim].loc[q4, "gt90"])
        k_ew = t17.year_sum(ew_poss[perim], y)
        e_ew = float(ew_arrears[perim][q4])
        ratio, lo, hi = poisson_rate_ratio_ci(k_ew, e_ew, k_ie, e_ie)
        rows.append({
            "year": y,
            "ie_repossessions": k_ie, "ie_gt90_q4": e_ie,
            "ie_per_1000": round(1000 * k_ie / e_ie, 2),
            "ew_possessions": k_ew, "ew_arrears_q4": e_ew,
            "ew_per_1000": round(1000 * k_ew / e_ew, 2),
            "ew_over_ie": round(ratio, 3),
            "ci95": [round(lo, 3), round(hi, 3)],
            "ie_btl_reported": bool(y >= int(btl_first[:4])
                                    or perim == "regulated")})
    panel[perim] = rows
    rr = [r["ew_over_ie"] for r in rows]
    print(f"\n{perim}: {rows[0]['year']}-{rows[-1]['year']}, "
          f"{len(rows)} years, ratio {min(rr):.2f} to {max(rr):.2f} "
          f"(factor {max(rr)/min(rr):.1f})")
    for r in rows:
        flag = "" if r["ie_btl_reported"] else "  [IE = PDH only, BTL not yet reported]"
        print(f"   {r['year']}  IE {r['ie_per_1000']:6.2f} ({r['ie_repossessions']:5.0f}"
              f"/{r['ie_gt90_q4']:7.0f})   EW {r['ew_per_1000']:6.2f} "
              f"({r['ew_possessions']:6.0f}/{r['ew_arrears_q4']:7.0f})   "
              f"ratio {r['ew_over_ie']:7.2f}{flag}")
out["part4_year_panel"] = panel

# years in which Ireland dispossessed at or above the English rate
for perim in ["regulated", "pooled"]:
    inv = [r["year"] for r in panel[perim] if r["ew_over_ie"] < 1.0]
    below = [r["year"] for r in panel[perim] if r["ew_over_ie"] < 11.6]
    out.setdefault("part4_summary", {})[perim] = {
        "n_years": len(panel[perim]),
        "min_ratio": min(r["ew_over_ie"] for r in panel[perim]),
        "min_year": min(panel[perim], key=lambda r: r["ew_over_ie"])["year"],
        "max_ratio": max(r["ew_over_ie"] for r in panel[perim]),
        "max_year": max(panel[perim], key=lambda r: r["ew_over_ie"])["year"],
        "years_ireland_at_or_above_ew": inv,
        "n_years_below_round1_abstract_floor_11_6": len(below),
        "median_ratio": round(float(np.median(
            [r["ew_over_ie"] for r in panel[perim]])), 3)}
    s = out["part4_summary"][perim]
    print(f"\n{perim}: min {s['min_ratio']:.2f} ({s['min_year']}), max "
          f"{s['max_ratio']:.2f} ({s['max_year']}), median "
          f"{s['median_ratio']:.2f}; Ireland at or above E&W in "
          f"{s['years_ireland_at_or_above_ew']}; "
          f"{s['n_years_below_round1_abstract_floor_11_6']} of "
          f"{s['n_years']} years below the round-1 abstract floor of 11.6")

# ============================================ PART 5: least favourable cut
print("\n" + "=" * 76)
print("PART 5  least favourable defensible cut over the enlarged space")
print("=" * 76)

candidates = {}
for year in ["2024", "2025"]:
    for perim in PAIRINGS:
        for r in grid[year][perim]:
            if r["ie_numerator"] == "incl_voluntary":
                candidates[f"convention|{perim}|{year}|"
                           f"{r['denominator_quarter']}|{r['ew_scope']}"] = \
                    r["ew_over_ie"]
        for cell, v in matched[year][perim].items():
            candidates[f"matched|{perim}|{year}|{cell}"] = v["ew_over_ie"]
        for ew_p in PAIRINGS:
            for ie_p in PAIRINGS:
                candidates[f"crossing|{year}|EW_{ew_p}|IE_{ie_p}"] = \
                    cross[year][f"EW_{ew_p}|IE_{ie_p}"]["ew_over_ie"]
for perim in ["regulated", "pooled"]:
    for r in panel[perim]:
        candidates[f"year|{perim}|{r['year']}|Q4"] = r["ew_over_ie"]

lf_key = min(candidates, key=candidates.get)
# the least favourable cut restricted to the two named years, all perimeters
named_years = {k: v for k, v in candidates.items()
               if "|2024|" in k or "|2025|" in k or k.endswith("|2024|Q4")
               or k.endswith("|2025|Q4")}
lf_named = min(named_years, key=named_years.get)
# and restricted to the conduct-regulated perimeter in the two named years
reg_named = {k: v for k, v in named_years.items()
             if "regulated" in k and "non_regulated" not in k}
lf_reg = min(reg_named, key=reg_named.get)

out["part5_least_favourable"] = {
    "over_everything": {"cut": lf_key, "ratio": candidates[lf_key]},
    "over_2024_2025_all_perimeters": {"cut": lf_named,
                                      "ratio": named_years[lf_named]},
    "over_2024_2025_conduct_regulated": {"cut": lf_reg,
                                         "ratio": reg_named[lf_reg]},
    "n_candidate_cuts": len(candidates),
    "all_candidates": candidates}
print(f"least favourable over everything            : {lf_key} = "
      f"{candidates[lf_key]:.2f}")
print(f"least favourable over 2024-25, all perimeters: {lf_named} = "
      f"{named_years[lf_named]:.2f}")
print(f"least favourable over 2024-25, conduct-reg.  : {lf_reg} = "
      f"{reg_named[lf_reg]:.2f}")

out["pass"] = True
with open(RESULTS / "perimeter_panel.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"\nwritten: {RESULTS / 'perimeter_panel.json'}")
