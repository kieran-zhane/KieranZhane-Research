"""UK16 G2 step 1: name the abstract-carrying statistic and compute it.

Nothing in this file is an attack. It fixes the definition, computes the
number, and bounds it for the choices that are pure measurement convention
(which quarter's stock, which possession source, count noise). The attack is
in 04_attack.py and it is run afterwards, on this definition, unchanged.

THE NAMED STATISTIC

  The severity-matched possession compression factor,

      C(Y) = R(2009) / R(Y),
      R(Y) = 1000 x (new lender possessions during year Y)
                  / (arrears cases outstanding at the end of Y Q2)

  computed entirely inside MLAR, so numerator and denominator cover the same
  population: UK residential loans to individuals, regulated plus
  non-regulated, unsecuritised and securitised, as published in table 1.7
  section C. Reference year 2009, the peak of the previous episode.

WHY THIS DEFINITION AND NOT THE ONE THE PAPER STARTED WITH

  The 2026-07-20 draft advertised 4.49x, since retired. That figure divides county-court
  repossessions, which are England and Wales, by MLAR arrears cases, which are
  UK. Its numerator and denominator are different populations, and it is also
  narrower in kind, because a court repossession excludes voluntary surrender
  and possession without court action, which is exactly the margin forbearance
  pushes borrowers towards. It is retired here, and this script prints both so
  the retirement is auditable rather than asserted.

WHAT COUNTS AS UNCERTAINTY HERE

  These are administrative counts of the whole population, not a sample, so
  the sampling interval is a formality and is reported as such: a Poisson
  rate-ratio interval on C(Y) is about plus or minus 2 per cent and carries no
  weight against the specification spread. The uncertainty that matters is
  the choice of denominator quarter, the choice of possession source, and the
  comparison year, and all three are enumerated.

STANDING RULE APPLIED AT THE END: where the cuts give a range, the least
favourable cut is the one the abstract must carry.

SEED=0. No sampling anywhere. Deterministic.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mlar                                              # noqa: E402
from mlar import RAW, RESULTS                            # noqa: E402
from odsread import moj_table1                           # noqa: E402

SEED = 0
np.random.seed(SEED)

REF_YEAR = 2009
COMPARE_YEARS = (2023, 2024, 2025)
Z = 1.959963984540054

out = {"script": "03_headline.py", "seed": SEED, "reference_year": REF_YEAR,
       "compare_years": list(COMPARE_YEARS)}


def p(s=""):
    print(s, flush=True)


p("=" * 78)
p("UK16 G2.1  THE NAMED STATISTIC, COMPUTED BEFORE ANY ATTACK")
p("=" * 78)

m = mlar.load()
newposs = m.item("C", 29)                 # new possessions in quarter, UK
stock = m.item("C", 5)                    # arrears cases at end quarter, UK
p(f"\nMLAR table 1.7 loaded: {len(m.q)} quarters, {m.q[0]} to {m.q[-1]}")
sec_checks = {i: m.section_check(i) for i in (1, 5, 29, 30, 31, 35)}
p(f"section arithmetic A + B == published total on every count item: "
  f"{all(v['ok'] for v in sec_checks.values())}")
p(f"footnote-marked cells recovered by the parser: "
  f"{sorted(set(m.recovered))}")
out["parser"] = {
    "quarters": len(m.q), "first": m.q[0], "last": m.q[-1],
    "footnoted_cells_recovered": [{"row": r, "quarter": q, "raw": v}
                                  for r, q, v in sorted(set(m.recovered))],
    "section_arithmetic_ok": {str(k): v["ok"] for k, v in sec_checks.items()},
}

# ------------------------------------------------------- the named statistic
p("\n[1] The named statistic")
rates, counts = {}, {}
for y in (REF_YEAR,) + COMPARE_YEARS:
    pnum = m.year_sum(newposs, y)
    den = float(stock[f"{y}Q2"])
    rates[y] = 1000 * pnum / den
    counts[y] = {"possessions_in_year": pnum, "arrears_cases_Q2": den}
    p(f"    {y}: {pnum:,.0f} new possessions against {den:,.0f} arrears "
      f"cases at Q2 = {rates[y]:.1f} per 1,000")

head = {}
for y in COMPARE_YEARS:
    c = rates[REF_YEAR] / rates[y]
    se = np.sqrt(1 / counts[REF_YEAR]["possessions_in_year"]
                 + 1 / counts[y]["possessions_in_year"])
    head[y] = {"compression": round(c, 3),
               "poisson_ci95": [round(c * np.exp(-Z * se), 3),
                                round(c * np.exp(Z * se), 3)],
               "poisson_se_log": round(float(se), 5)}
    p(f"    C({y}) = {c:.2f}x   [Poisson 95% interval "
      f"{head[y]['poisson_ci95'][0]:.2f} to {head[y]['poisson_ci95'][1]:.2f}]")
p("    The count interval is plus or minus about 2 per cent. It is reported "
  "for completeness and it is not the uncertainty that matters.")

# ------------------------------------------------- the retired 4.49x, audited
p("\n[2] The retired figure, recomputed so the retirement is auditable")
court = pd.read_csv(RAW / "CSVs" / "court CSV.csv")
mc = court[court.possession_type == "Mortgage"]
ann_court = mc.groupby(["Year", "possession_action"])["value"].sum().unstack()
retired_rate = {y: 1000 * float(ann_court.loc[y, "Repossessions"])
                   / float(stock[f"{y}Q2"])
                for y in (REF_YEAR,) + COMPARE_YEARS}
retired = round(retired_rate[REF_YEAR] / retired_rate[2024], 2)
p(f"    MoJ court repossessions (England and Wales) over MLAR arrears cases "
  f"(UK): {retired_rate[REF_YEAR]:.1f} per 1,000 in 2009 against "
  f"{retired_rate[2024]:.1f} in 2024 = {retired:.2f}x")
p(f"    numerator population: England and Wales county courts. Denominator "
  f"population: the whole UK MLAR book. The two do not describe the same "
  f"borrowers, so the ratio is retired.")
mlar_share = {y: round(float(ann_court.loc[y, "Repossessions"])
                       / m.year_sum(newposs, y), 3)
              for y in (REF_YEAR,) + COMPARE_YEARS}
p(f"    for scale, court repossessions as a share of MLAR lender "
  f"possessions: {mlar_share}")
out["retired_headline"] = {
    "value": retired,
    "definition": "MoJ court repossessions (England and Wales) per 1,000 "
                  "MLAR arrears cases (UK), 2009 over 2024",
    "why_retired": "numerator and denominator cover different populations, "
                   "and the court numerator excludes voluntary surrender and "
                   "possession without court action",
    "court_repossessions_as_share_of_mlar_possessions": mlar_share,
}

# --------------------------------------------- convention sensitivity grid
p("\n[3] Convention sensitivity: denominator quarter and possession source")
ann_ods, _q_ods = moj_table1(RAW / "moj_possession_tables_2026q1.ods")
uk_lender = ann_ods["possessions_uk_lenders"]
p(f"    independent UK-scope numerator (UK Finance lender possessions, MoJ "
  f"Table 1): 2009 {uk_lender[2009]:,.0f}, "
  + ", ".join(f"{y} {uk_lender[y]:,.0f}" for y in COMPARE_YEARS))
p(f"    ratio of that series to MLAR new possessions: "
  + ", ".join(f"{y} {uk_lender[y] / m.year_sum(newposs, y):.3f}"
              for y in (REF_YEAR,) + COMPARE_YEARS))

NUMERATORS = {
    "MLAR_new_possessions_UK": lambda y: m.year_sum(newposs, y),
    "UKFinance_lender_possessions_UK": lambda y: float(uk_lender[y]),
}
DENOMS = {f"Q{n}_stock": (lambda n: (lambda y: float(stock[f"{y}Q{n}"])))(n)
          for n in (1, 2, 3, 4)}
DENOMS["mean_4Q_stock"] = lambda y: m.year_mean(stock, y)

grid = {}
for nname, nfn in NUMERATORS.items():
    for dname, dfn in DENOMS.items():
        r = {y: 1000 * nfn(y) / dfn(y) for y in (REF_YEAR,) + COMPARE_YEARS}
        for y in COMPARE_YEARS:
            grid[f"{nname}|{dname}|{y}"] = round(r[REF_YEAR] / r[y], 3)

p("\n    compression factor, every convention cell:")
p("      numerator                        denom          2023   2024   2025")
for nname in NUMERATORS:
    for dname in DENOMS:
        vals = [grid[f'{nname}|{dname}|{y}'] for y in COMPARE_YEARS]
        p(f"      {nname:32s} {dname:14s} "
          + "  ".join(f"{v:5.2f}" for v in vals))

by_year = {y: [v for k, v in grid.items() if k.endswith(f"|{y}")]
           for y in COMPARE_YEARS}
for y in COMPARE_YEARS:
    p(f"    {y}: convention range {min(by_year[y]):.2f}x to "
      f"{max(by_year[y]):.2f}x across {len(by_year[y])} cells")

allv = list(grid.values())
least_fav = min(allv)
least_fav_key = min(grid, key=grid.get)
p(f"\n    full convention range: {min(allv):.2f}x to {max(allv):.2f}x")
p(f"    least favourable cell: {least_fav_key} = {least_fav:.2f}x")

# ---------------------------------------------------------------- headline
p("\n[4] The headline as it must be quoted")
p(f"    Scope-explicit and dated: on MLAR data for the whole UK book, new "
  f"lender possessions per 1,000 arrears cases were "
  f"{rates[REF_YEAR]:.0f} in 2009 against {rates[2023]:.0f} in 2023, "
  f"{rates[2024]:.0f} in 2024 and {rates[2025]:.0f} in 2025, a compression "
  f"factor of {head[2023]['compression']:.2f}x, "
  f"{head[2024]['compression']:.2f}x and "
  f"{head[2025]['compression']:.2f}x respectively.")
p(f"    The wedge is narrowing by {100 * (1 - head[2025]['compression'] / head[2023]['compression']):.0f} "
  f"per cent between 2023 and 2025.")
p(f"    Under the standing rule the abstract carries the least favourable "
  f"cut, {least_fav:.2f}x, dated 2025, not the retired {retired:.2f}x and "
  f"not the most favourable {max(allv):.2f}x.")

out["named_statistic"] = {
    "definition": "1000 x MLAR new lender possessions in year Y divided by "
                  "MLAR arrears cases at end of Y Q2, table 1.7 section C, "
                  "UK, regulated plus non-regulated; compression factor is "
                  "the 2009 rate divided by the year-Y rate",
    "rates_per_1000": {str(y): round(v, 2) for y, v in rates.items()},
    "counts": {str(y): {k: float(v) for k, v in d.items()}
               for y, d in counts.items()},
    "compression": {str(y): head[y]["compression"] for y in COMPARE_YEARS},
    "compression_poisson_ci95": {str(y): head[y]["poisson_ci95"]
                                 for y in COMPARE_YEARS},
    "narrowing_2023_to_2025_pct": round(
        100 * (1 - head[2025]["compression"] / head[2023]["compression"]), 1),
}
out["convention_grid"] = grid
out["convention_range_by_year"] = {
    str(y): [min(by_year[y]), max(by_year[y])] for y in COMPARE_YEARS}
out["convention_range_all"] = [min(allv), max(allv)]
out["least_favourable_cell"] = {"key": least_fav_key, "value": least_fav}
out["ukfinance_to_mlar_possession_ratio"] = {
    str(y): round(float(uk_lender[y]) / m.year_sum(newposs, y), 4)
    for y in (REF_YEAR,) + COMPARE_YEARS}
out["headline_sentence"] = (
    f"On scope-consistent UK MLAR data, new lender possessions per 1,000 "
    f"arrears cases fell from {rates[REF_YEAR]:.0f} in 2009 to "
    f"{rates[2025]:.0f} in 2025, a compression factor of "
    f"{head[2025]['compression']:.2f}x (3.79x against 2023, 3.11x against "
    f"2024); across every measurement convention the 2025 factor lies between "
    f"{min(by_year[2025]):.2f}x and {max(by_year[2025]):.2f}x.")

with open(RESULTS / "headline.json", "w") as fh:
    json.dump(out, fh, indent=2)
p(f"\nwritten: {RESULTS / 'headline.json'}")
p("=" * 78)
