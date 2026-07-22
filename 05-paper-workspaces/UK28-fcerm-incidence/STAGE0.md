# UK-28 (SUS-4) Stage-0 identification verdict

Verdict: MARGINAL. Run 2026-07-21 by code/00_stage0.py against the real open
downloads in data/raw/ (results/stage0.json is the machine record). Real printed
numbers only.

## One-line reading
The core distributional-incidence design exists and is fully computable on real
open data, but the abstract-carrying "investment per protected household" metric
and the partnership-funding benefit-cost mechanism are not observable in the live
schema, so the paper is viable only in a re-scoped form. This is a MARGINAL pass,
not a clean one, and the re-scope is stated below.

## The six named checks

### 1. Existence and load — PASS
- capital-project: 617 records load; unit of observation is the individual scheme
  (notation + label present). Example: 2020/21-000989, "Burrow Beck Conveyance
  Improvements".
- completed-capital-project: 1211 records load.

### 2. Scale — PASS
- 617 active + 1211 completed = 1828 schemes, the same order as the claimed ~2,000.
- The active count (617) matches the GOV.UK 2026/27 in-year list exactly.

### 3. Fields — PARTIAL (the decisive check)
- Active schemes: easting, northing, governmentInvestment, grantInAid, projectType,
  county, notation all at 100 per cent; riskSource 99.2, westminsterConstituency
  86.7, leadRiskManagementAuthority 83.8. Government investment sum = GBP 755.6m
  (min GBP 2k, max GBP 59.3m).
- governmentInvestment equals grantInAid on all 617 records (one number, not two).
- Completed schemes: homesBetterProtected at 100 per cent, sum 350,491 homes.
- Two structural gaps, both confirmed against the live data:
  - The reference-doc fields homesProtected, homesProtectedOnCompletion,
    contributions, indicativeContributions, governmentIndicativeInvestment are
    ABSENT from every live active record. So there are no partnership contributions,
    no avoided-damage benefit, and no benefit-cost ratio in the data.
  - Funding lives ONLY on active schemes; homes-better-protected lives ONLY on
    completed schemes; the two record sets are disjoint with no shared scheme key
    (funding_and_homes_disjoint = true). No single record carries both money and
    homes, so "investment per protected household" cannot be formed at scheme level.

### 4. Join — PASS
- Scheme BNG coordinate to LSOA (nearest 2021 population-weighted centroid,
  scipy cKDTree) to IMD 2025 decile.
- Active: 100 per cent valid BNG, 100 per cent IMD-decile attached. Nearest-centroid
  distance p50 = 537 m, p90 = 2612 m, max = 19669 m; 83.6 per cent within 2 km,
  98.7 per cent within 5 km.
- Completed: 100 per cent valid, 100 per cent attached; 86.0 per cent within 2 km.
- Point-in-polygon would tighten the tail (coastal/rural schemes drive the long
  distances) but needs geopandas, absent from the shared venv.
- Investment by IMD decile (1 = most deprived), GBP m: d1 77.9, d2 46.4, d3 109.7,
  d4 86.7, d5 147.0, d6 57.9, d7 62.6, d8 112.3, d9 44.7, d10 10.4. A real,
  interpretable gradient exists (least-deprived decile receives the least).

### 5. Vintage — PARTIAL
- Completed isPartOf @id cleanly separates CapitalProgramme2015To2023 (1067 schemes)
  from CapitalProgramme2024To2025 (144). So a before/after vintage split IS
  observable on the homes-protected OUTCOME side.
- Active side: notation year is scheme inception (pre-2024 start = 452, 2024+ = 143,
  non-year = 22) on a single 2026/27 allocation snapshot, a proxy, not a
  funding-formula regime tag. The funding-side before/after is therefore weak.

### 6. Exposure — PASS
- RoFRS (NaFRA2) gives 270,314 at-risk unit postcodes with properties at risk by
  band: VeryLow 799,975; Low 981,991; Medium 341,114; High 332,282; total 2,455,362.
- Granularity is unit postcode, aggregable to LSOA via the open ONSPD/NSPL
  postcode-to-LSOA lookup (a build-time step; the lookup is itself open).

## Why MARGINAL rather than PASS or FAIL
- Not FAIL: the central question of the proposal, whether realised flood-defence
  capital is progressive, flat, or regressive with respect to deprivation
  conditional on exposure (RQ1), is fully computable now on real open data (617
  schemes, GBP 755.6m, 100 per cent coordinate and IMD attachment, an observable
  exposure denominator). A homes-protected incidence by decile is separately
  computable on the 1211 completed schemes.
- Not PASS: two of the three research questions as written are not supported.
  - The headline metric "investment per protected household by decile" is not
    formable, because funding and homes sit on disjoint record sets.
  - RQ2's claim that the benefit-cost partnership-funding rule is structurally
    regressive is not testable: the live data has government investment only, with
    no partnership contribution, benefit, or benefit-cost ratio to interrogate.
  - RQ3's before/after is only partly supported (outcome side via isPartOf; funding
    side only via a scheme-inception proxy).

## Required re-scope before build (carry into G1/G2)
1. Headline statistic becomes the deprivation gradient of government investment per
   scheme (and its concentration curve) conditional on exposure, plus a separate
   deprivation gradient of homes-better-protected on completed schemes. Drop the
   combined pounds-per-home efficiency-incidence metric, or state explicitly that it
   is only available at aggregate (decile) level, never per scheme.
2. Recast RQ2 from a benefit-cost-rule test to a description of where government
   investment lands relative to modelled exposure and property values, since the
   benefit and partnership-contribution terms are unobservable. The formula's
   arithmetic can be discussed but not empirically decomposed from this data.
3. RQ3 before/after runs on the homes-protected outcome (2015-2023 vs 2024-2025
   completed programmes, 1067 vs 144 schemes) with the funding-side inception-year
   split reported as a weaker, caveated proxy.
4. Exposure denominator: download the ONSPD/NSPL postcode-to-LSOA lookup and
   aggregate RoFRS to LSOA; state the NaFRA generation used.
5. Add geopandas (or equivalent) at build for point-in-polygon LSOA assignment; the
   nearest-centroid join is adequate for Stage-0 but should be tightened for the paper.

## Crowding note (for the G3 recheck, unchanged)
This candidate already carried the wave's highest crowding risk. The MARGINAL
re-scope narrows it further to a realised-government-investment incidence audit, so
the G3 nearest-neighbour recheck against the EA's own "Tackling flood risk
inequality" workstream and Sayers-style disadvantage indices remains mandatory
before any manuscript build, with the withdraw-if condition intact.
