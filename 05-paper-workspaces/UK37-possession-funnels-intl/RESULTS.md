# UK-37 RESULTS - matched-severity dispossession intensity in three enforcement systems (G1+G2, rebuilt)

All numbers below are computed by the pipeline in `code/` on real downloaded
data (provenance in `data/raw/MANIFEST.md`). Nothing is estimated, assumed or
carried over without recomputation. SEED=0, deterministic; the only stochastic
elements are the seeded bootstraps on the US statistics.

This file was rebuilt after the round-1 red team returned CLAIM_FAILS on 54
claims with five material failures, all independently confirmed by the
verifier and by at least one of three referees, all three of whom returned
major revision. The rebuild is not a patch. The round-1 framing, a single
2024 cross-section of a pooled regulated-plus-non-regulated English book,
with a severity attack that could not fail, did not survive, and it is
withdrawn. The claims list at the end of this file records every withdrawal.

Scripts, run in order: `01_fhfa_tables.py`, `02_ie_orders_transcribe.py`,
`03_us_classification.py`, `04_severity_crosswalk.py`,
`05_cbi_reconciliation.py`, `06_headline.py`, `07_attack.py` (round-1
attacks, Attack 1 retained only as the withdrawn diagnostic), `08_support.py`,
`09_us_km.py` (censoring-aware US delay signature; the S1 classification bug
is fixed at rebuild), `10_perimeter_panel.py` (new: the regulatory perimeter
as a first-class scope dimension, and the full year panel),
`11_attack_composition_bound.py` (new: the replacement severity attack).
Machine-readable outputs: `results/fhfa_extract.json`, `results/ie_orders.json`,
`results/us_leg.json`, `results/crosswalk.json`,
`results/cbi_reconciliation.json`, `results/headline.json`,
`results/attack.json`, `results/support.json`, `results/us_km.json`,
`results/perimeter_panel.json`, `results/attack_composition_bound.json`.

Scope carried from Stage 0 and binding: the matched-severity funnel is a
THREE-system claim (Ireland, England and Wales, United States). Spain has no
public account-level arrears stock and enters as a flows-and-events panel only.

---

## What the rebuild changed

Five material failures, each verified against the artefacts before any code
was written:

- F1 PERIMETER. The England and Wales leg used MLAR table 1.7 section C,
  which pools the FCA-regulated and the non-regulated residential book. The
  non-regulated book is 21.4 per cent of the 2024 arrears stock and supplies
  54.2 per cent of the possessions, and it sits outside MCOB and outside the
  Mortgage Charter, while the Irish comparator is entirely conduct-regulated.
  The perimeter is now a scope dimension of the grid and the conduct-regulated
  comparison is the paper's like-for-like headline.
- F2 CALENDAR. Both series cover sixteen common years. The identical
  construction gives a ratio from 0.91 to 18.32 on the pooled perimeter and
  1.27 to 20.11 on the conduct-regulated perimeter. The round-1 abstract
  quoted a floor of 11.6 from two hand-picked years. The panel is now the
  paper's spine.
- F3 THE ATTACK COULD NOT FAIL. Round-1 Attack 1 held both numerators fixed
  and shrank both denominators, making the matched ratio an algebraic
  identity in the two stock distributions. Verified to 3.55e-15 in all seven
  cells on both perimeters. Withdrawn and replaced.
- F4 UNITS. The abstract and conclusion stated the England and Wales figure
  as dispossessions per 1,000 accounts more than 90 days past due. The
  denominator is MLAR item 5, all arrears cases at or above 1.5 per cent of
  the outstanding balance, which the paper's own crosswalk maps to about 75
  days past due centrally and 41 days at the grid minimum. Corrected
  everywhere.
- F5 CODE BUG. `09_us_km.py` did not implement classification scheme S1: its
  `classify()` omitted the ALT_ASSIGN union line that `03_us_classification.py`
  carries, so Maryland fell through to non-judicial and S1 was byte-for-byte
  S3. Fixed and re-run.

## The statistic, restated

Fixed in `code/06_headline.py` and now qualified by perimeter and by year:
completed dispossessions per 1,000 deep-arrears cases, with the two
abstract-carrying compressions.

- The England and Wales over Ireland intensity ratio. England and Wales:
  MLAR new lender possessions in the calendar year per 1,000 MLAR arrears
  cases at the Q4 stock, where an arrears case is an account whose arrears
  balance is at least 1.5 per cent of the outstanding balance, about 75 days
  past due under the central annuity case and 41 days at the grid minimum.
  Ireland: completed repossessions including voluntary surrender per 1,000
  accounts more than 90 days past due at the Q4 stock. The two severity units
  are not the same, which is why the crosswalk and the matched cells exist,
  and the ratio is now reported at the conduct-regulated perimeter as the
  like-for-like cut with the pooled perimeter beside it.
- The US judicial over non-judicial delay signature at matched D180 severity
  on the Freddie loan-level panel, measured censoring-aware.

## Finding 1 (rebuilt headline) - the like-for-like conduct-regulated comparison

Conduct-regulated perimeter: MLAR section A (FCA-regulated residential
lending, MCOB and the Mortgage Charter apply) against CBI PDH (primary
dwelling house, CCMA applies). Q4 convention, counts beside rates.

| year | system | dispossessions | deep-arrears stock | per 1,000 | 95% CI |
|---|---|---:|---:|---:|---|
| 2024 | Ireland PDH, more than 90 days past due | 94 | 26,899 | 3.49 | 2.82 to 4.28 (Poisson) |
| 2024 | England and Wales regulated, arrears cases at or above 1.5 per cent of balance | 3,758 | 144,309 | 26.04 | 25.22 to 26.89 (Poisson) |
| 2025 | Ireland PDH, more than 90 days past due | 106 | 21,833 | 4.86 | 3.97 to 5.87 (Poisson) |
| 2025 | England and Wales regulated | 4,940 | 132,424 | 37.30 | 36.27 to 38.36 (Poisson) |

Conduct-regulated ratio: 7.45 (6.07 to 9.14) in 2024 and 7.68 (6.34 to 9.31)
in 2025.

Pooled perimeter, reported alongside and clearly labelled, since the
non-regulated book is a real part of the English enforcement landscape:
44.70 against 3.33 per 1,000, ratio 13.41 (11.10 to 16.19) in 2024; 55.59
against 4.80, ratio 11.58 (9.72 to 13.79) in 2025.

The mixed pairing that English regulated book against the whole Irish book
gives 7.81 (6.46 to 9.45) in 2024 and 7.77 (6.52 to 9.26) in 2025. It is
reported because the red team quoted it, but it is not the like-for-like cut:
it compares a conduct-regulated English book with a blended Irish book.

The round-1 abstract's floor of 11.6 is outside the entire 2024 and 2025
conduct-regulated interval, and the "order of magnitude" claim fails: 7.45
and 7.68 are both below 10. Both are withdrawn.

## Finding 2 - the perimeter decomposition is itself a result

The full three-by-three crossing of MLAR sections A, B and C with CBI PDH,
BTL and PDH+BTL is in `results/perimeter_panel.json`. The like-for-like
diagonal, 2024 and 2025:

| pairing | 2024 E&W per 1,000 | 2024 IE per 1,000 | 2024 ratio | 2025 ratio |
|---|---:|---:|---:|---:|
| conduct-regulated (A vs PDH) | 26.04 | 3.49 | 7.45 [6.07, 9.14] | 7.68 [6.34, 9.31] |
| outside the conduct perimeter (B vs BTL) | 113.12 | 2.59 | 43.70 [26.46, 72.17] | 26.60 [17.38, 40.71] |
| pooled (C vs PDH+BTL) | 44.70 | 3.33 | 13.41 [11.10, 16.19] | 11.58 [9.72, 13.79] |

Inside England and Wales the perimeter spread is 4.34-fold in 2024 (113.12
against 26.04 per 1,000) and 3.24-fold in 2025 (121.02 against 37.30). The
non-regulated book is 21.4 per cent of the arrears stock and 54.2 per cent of
the possessions in 2024, and 21.8 per cent and 47.5 per cent in 2025.

Inside Ireland the spread runs the other way and is small: BTL 2.59 against
PDH 3.49 per 1,000 in 2024 (0.74x) and 4.55 against 4.86 in 2025 (0.94x).
Pooling therefore raises the English numerator relative to Ireland's and does
not raise Ireland's, which is why the pooled ratio is roughly 1.8 times the
conduct-regulated ratio in 2024.

A 4.3-fold spread inside one national book, under one legal system, one
housing market and one calendar year, separated only by whether conduct
regulation applies, is direct evidence for the paper's own proposition that
enforcement institutions rather than arrears depth set the outcome. It is
stronger evidence than the cross-country ratio, because everything except the
perimeter is held fixed.

## Finding 3 (the spine) - the sixteen-year panel

Both series cover 2010 to 2025 on both perimeters. Identical construction to
Finding 1, Q4 convention, every year.

Conduct-regulated perimeter (MLAR section A over CBI PDH):

| year | IE per 1,000 (n / stock) | E&W per 1,000 (n / stock) | ratio |
|---|---|---|---:|
| 2010 | 8.13 (362 / 44,508) | 133.90 (27,163 / 202,864) | 16.46 |
| 2011 | 8.77 (608 / 69,354) | 144.06 (27,098 / 188,103) | 16.43 |
| 2012 | 6.53 (603 / 92,349) | 131.30 (23,709 / 180,565) | 20.11 |
| 2013 | 7.94 (766 / 96,467) | 123.06 (20,173 / 163,932) | 15.50 |
| 2014 | 16.66 (1,311 / 78,699) | 104.69 (14,254 / 136,159) | 6.28 |
| 2015 | 24.79 (1,535 / 61,931) | 58.57 (7,077 / 120,836) | 2.36 |
| 2016 | 30.79 (1,693 / 54,977) | 39.27 (5,874 / 149,586) | 1.27 |
| 2017 | 28.69 (1,417 / 49,384) | 37.76 (5,156 / 136,541) | 1.32 |
| 2018 | 19.11 (878 / 45,946) | 33.48 (4,620 / 138,005) | 1.75 |
| 2019 | 12.72 (535 / 42,065) | 41.08 (5,271 / 128,301) | 3.23 |
| 2020 | 4.07 (158 / 38,785) | 11.23 (1,459 / 129,940) | 2.76 |
| 2021 | 3.05 (104 / 34,096) | 10.98 (1,309 / 119,166) | 3.60 |
| 2022 | 2.71 (81 / 29,841) | 26.68 (3,168 / 118,757) | 9.83 |
| 2023 | 3.24 (94 / 29,034) | 20.21 (2,946 / 145,751) | 6.24 |
| 2024 | 3.49 (94 / 26,899) | 26.04 (3,758 / 144,309) | 7.45 |
| 2025 | 4.86 (106 / 21,833) | 37.30 (4,940 / 132,424) | 7.68 |

Range 1.27 (2016) to 20.11 (2012), a factor of 15.8; median 6.26. Twelve of
sixteen years fall below the round-1 abstract floor of 11.6.

Pooled perimeter (MLAR section C over CBI PDH+BTL):

| year | IE per 1,000 | E&W per 1,000 | ratio |
|---|---:|---:|---:|
| 2010 | 8.13 | 110.11 | 13.54 |
| 2011 | 8.77 | 120.43 | 13.74 |
| 2012 | 6.34 | 116.07 | 18.32 |
| 2013 | 8.25 | 111.18 | 13.48 |
| 2014 | 16.41 | 99.33 | 6.05 |
| 2015 | 27.86 | 57.42 | 2.06 |
| 2016 | 37.43 | 43.98 | 1.18 |
| 2017 | 49.90 | 45.19 | 0.91 |
| 2018 | 20.94 | 41.18 | 1.97 |
| 2019 | 12.83 | 51.77 | 4.04 |
| 2020 | 4.63 | 16.60 | 3.59 |
| 2021 | 5.00 | 17.03 | 3.40 |
| 2022 | 3.37 | 35.71 | 10.59 |
| 2023 | 3.11 | 30.95 | 9.96 |
| 2024 | 3.33 | 44.70 | 13.41 |
| 2025 | 4.80 | 55.59 | 11.58 |

Range 0.91 (2017) to 18.32 (2012), a factor of 20.2; median 8.01. Eleven of
sixteen years fall below 11.6. In 2017 the sign reverses: Ireland dispossessed
more per deep-arrears case than England and Wales, 49.90 against 45.19 per
1,000.

Two measured facts govern how the panel is read.

- The sign reversal is a POOLED-PERIMETER artefact. On the like-for-like
  conduct-regulated pairing the ratio never falls below 1 in any of the
  sixteen years; its minimum is 1.27 in 2016. The 2017 pooled reversal is
  driven by Irish BTL: 2017Q4 records 1,364 voluntary surrenders against 350
  to 502 in adjacent quarters, of which 1,191 are BTL and 173 PDH, and the
  BTL segment sits outside the CCMA. So the one year in which the paper's
  directional claim inverts is a year in which the inversion comes from the
  segment the perimeter cut removes.
- The Irish pooled series is PDH-only in 2010 and 2011, because the CBI
  publishes no BTL cells before 2012Q2. Those two rows are marked in the
  JSON and are not used for any perimeter statement.

The movements track identifiable institutional events rather than noise. The
2014 to 2018 collapse of the ratio is Ireland's own post-Dunne repossession
surge: the 2011 Dunne judgment opened a lacuna in the statutory basis for
possession orders, the 2013 Land and Conveyancing Law Reform Act closed it,
and Irish completions rose from 362 in 2010 to 3,413 in 2017 before falling
back to 109 in 2024. The 2020 to 2021 trough is the COVID possession
moratorium in both systems, with English possessions falling to 1,309
(regulated book) in 2021. The 2022 to 2025 recovery is the post-moratorium
English restart under the 2023 Mortgage Charter. That the ratio moves by a
factor of sixteen to twenty under an unchanged CCMA and an unchanged MCOB is
the paper's central finding at rebuild: the wedge is not a regime constant,
and a single cross-section can be made to yield almost any answer.

## Replacement attack - the composition-null admissibility bound

Round-1 Attack 1 is withdrawn as uninformative (see the next section). Its
replacement is a test of the same confound that is capable of overturning the
claim.

The null. H_comp: there is no enforcement-regime difference. Both systems
apply the same dispossession-intensity schedule, which depends only on arrears
depth, and the entire observed difference is the composition of the two
arrears books.

The test. Under H_comp there exist non-negative bin intensities lambda_b,
COMMON to both systems, with aggregate intensity lambda_c = sum_b w_cb
lambda_b, where w_cb is system c's share of its deep-arrears stock in depth
bin b. The observed ratio is then a ratio of two weighted averages of the same
numbers, so for every admissible schedule

    min_b (w_EW,b / w_IE,b) <= theta <= max_b (w_EW,b / w_IE,b).

The upper bound U is sharp, attained by concentrating all intensity in one
bin, so no schedule whatever can beat it. It requires no assumption about how
either dispossession numerator is distributed over severity, which is exactly
the unpublished quantity round-1 had to assume. If the observed theta exceeds
U, composition cannot generate the gap. If theta lies at or below U, H_comp
survives and that year's gap is fully attributable to composition.

Bins are the paper's own loose crosswalk used as a partition: 91 to 180 days
against 1.5 to 2.5 per cent of balance; 181 to 720 days against 2.5 to 10 per
cent; more than 720 days against 10 per cent or more. The Irish over-720-day
bucket begins 2012Q3, so the three-bin form runs 2012 to 2025 and a two-bin
form runs the whole panel. Both intensities are taken on the stock the bins
partition, that is the England and Wales arrears stock excluding cases already
in possession, so the theta in this table is the excluding-in-possession cell
(13.95 pooled in 2024, not 13.41).

Conduct-regulated perimeter, three-bin loose crosswalk:

| year | theta observed | 95% CI | admissible band under H_comp | theta / U | verdict |
|---|---:|---|---|---:|---|
| 2012 | 21.07 | 19.43 to 22.84 | 0.374 to 1.691 | 12.46 | REJECTED |
| 2013 | 16.12 | 15.00 to 17.33 | 0.284 to 2.137 | 7.54 | REJECTED |
| 2014 | 6.51 | 6.15 to 6.88 | 0.229 to 2.957 | 2.20 | REJECTED |
| 2015 | 2.42 | 2.29 to 2.55 | 0.220 to 3.136 | 0.77 | NULL SURVIVES |
| 2016 | 1.29 | 1.23 to 1.37 | 0.423 to 2.355 | 0.55 | NULL SURVIVES |
| 2017 | 1.34 | 1.26 to 1.42 | 0.459 to 2.217 | 0.60 | NULL SURVIVES |
| 2018 | 1.78 | 1.65 to 1.91 | 0.505 to 2.201 | 0.81 | NULL SURVIVES |
| 2019 | 3.29 | 3.01 to 3.60 | 0.497 to 2.067 | 1.59 | REJECTED |
| 2020 | 2.78 | 2.36 to 3.27 | 0.526 to 1.938 | 1.43 | REJECTED |
| 2021 | 3.63 | 2.98 to 4.44 | 0.560 to 1.866 | 1.95 | REJECTED |
| 2022 | 9.98 | 8.01 to 12.44 | 0.554 to 1.836 | 5.44 | REJECTED |
| 2023 | 6.38 | 5.20 to 7.83 | 0.544 to 1.698 | 3.75 | REJECTED |
| 2024 | 7.64 | 6.23 to 9.38 | 0.607 to 1.508 | 5.07 | REJECTED |
| 2025 | 7.96 | 6.57 to 9.64 | 0.578 to 1.655 | 4.81 | REJECTED |

Pooled perimeter, three-bin loose: rejected in the same ten years, null
survives in the same four; 2024 theta 13.95 against U 1.583, theta/U 8.82.

Outcome. The attack CAN fail and it DOES fail, in 2015 to 2018 on both
perimeters, where the observed ratio lies inside the admissible band and
composition alone accounts for the whole gap. Under the tight band-edge
variant of the crosswalk (middle bin opening at 5.0 per cent rather than 2.5)
the null also survives 2019 to 2021, so seven of fourteen years. In 2024, on
the conduct-regulated perimeter, the observed ratio of 7.64 is 5.07 times the
largest ratio any common depth schedule can produce, and the 95 per cent lower
bound of 6.23 is more than four times U. The composition confound is therefore
rejected in the years the paper's headline is drawn from and NOT rejected in
the mid-decade parity years, which is exactly the discrimination the round-1
attack was incapable of.

Second form, on the panel. Under H_comp with a schedule stable over time, all
movement in theta must come from movement in the two depth profiles. The
largest multiplicative movement any fixed admissible schedule can produce
across the panel is max_t U_t / min_t L_t. Observed movement is 16.27 against
an admissible 14.25 on the conduct-regulated perimeter and 20.75 against 8.31
on the pooled perimeter. Composition cannot generate the observed time
variation on either perimeter, but the margin on the conduct-regulated
perimeter is narrow (1.14x) and this form of the test is reported as
suggestive rather than decisive. The per-year form above is the binding one.

## Withdrawn - round-1 Attack 1 was an algebraic identity

Verified, not asserted. With both numerators held fixed at every cut,

    theta_s = theta_base x (N_IE,s / N_IE,90) / (N_EW,s / N_EW,all),

and the maximum absolute deviation between the predicted and the actual value
across all seven cells is 3.55e-15 on the pooled perimeter and 3.55e-15 on the
conduct-regulated perimeter. No dispossession count enters the comparison of
one cell with another, so the table carries no information about dispossession
propensity conditional on depth, and the widening is guaranteed whenever
Ireland's stock is the deeper of the two, which is the confound's own premise.

The decomposition by side shows where the widening came from. On the pooled
perimeter in 2024, deepening the IRISH cut alone NARROWS the ratio, 13.95 to
12.17 at more than 180 days to 8.07 at more than 720 days; deepening the
ENGLISH band edge alone WIDENS it, 13.95 to 17.41 to 25.18 to 32.94 to 41.45.
On the conduct-regulated perimeter the same pattern holds, 7.65 to 6.58 to
4.23 on the Irish side and 7.65 to 9.56 to 13.88 to 18.14 to 22.74 on the
English side. All of the reported widening came from raising the English band
edge.

Two further round-1 statements about that table fail. The first row of round-1
Table 4, more than 90 days matched to at least 1.5 per cent, applies no
severity restriction to England and Wales at all: bands at or above 1.5 per
cent is every published band, and 176,451 is item 5 (183,658) minus the
in-possession band. It is numerically the same cell as the convention grid's
Q4 excluding-in-possession cell, 13.95. The "widens from 14.0 at the loosest
90-day match" claim therefore attributed a scope change to severity matching.
The second is the claim that the loosest matched cell is not statistically
distinguishable from the unmatched headline while the deeper cells are: every
cell shares the identical numerators, so the difference between any two of
them has zero sampling variance and no such test is defined.

For completeness the matched cells are recomputed on each perimeter, and they
move with the perimeter exactly as the unmatched cells do. Conduct-regulated,
2024: 7.65, 9.56, 13.88 at the 90-day match; 8.23, 11.95, 15.62 at 180 days;
12.59 at more than 720 days. Pooled, 2024: 13.95, 17.41, 25.18; 15.18, 21.97,
28.73; 23.98. They are reported as a description of the two books' relative
depth, which is what they are, and not as evidence.

## Attack 2 (retained) - stock-flow consistency, now run inside each perimeter

The round-1 convention grid varied the denominator quarter, the England and
Wales in-possession scope and the Irish numerator scope. It is retained and
re-run inside each perimeter, so the perimeter enters the grid rather than
sitting outside it. Like-for-like cells (Irish numerator including voluntary
surrender, matching MLAR voluntary possession):

| year | conduct-regulated | pooled | outside the perimeter |
|---|---|---|---|
| 2024 | 7.45 to 8.13 | 13.41 to 14.91 | 43.70 to 53.32 |
| 2025 | 7.68 to 8.91 | 11.58 to 13.74 | 26.24 to 34.53 |

The least favourable like-for-like cell on each perimeter remains the named Q4
convention itself. The convention grid moves the ratio by at most 9 per cent
in 2024; the perimeter moves it by 80 per cent and the calendar by a factor of
sixteen. Attack 2 outcome: SURVIVES, but it is no longer the paper's primary
uncertainty object, because it varies the two things that barely matter.

## The least favourable defensible cut

Over the enlarged space of 164 candidate cuts (perimeter pairing x convention
x matched severity x year):

- over everything: 0.91, the 2017 pooled-perimeter Q4 cell, in which Ireland
  dispossessed more per deep-arrears case than England and Wales;
- over everything on the conduct-regulated perimeter: 1.27, the 2016 cell;
- over 2024 and 2025, all perimeters and conventions: 7.45, the 2024
  conduct-regulated Q4 cell including in-possession cases;
- over 2022 to 2025 on the conduct-regulated perimeter: 6.24, the 2023 cell.

The paper quotes 7.45 (6.07 to 9.14) as the 2024 like-for-like figure, 6.24 as
the least favourable cut in the post-moratorium window it is willing to
defend, and 0.91 as the least favourable cut over the whole panel, and it
states plainly that there is no single defensible floor because the quantity is
not a constant.

## Finding 4 - the US delay signature, with the S1 bug fixed

`09_us_km.py`'s `classify()` omitted the line that assigns Maryland to the
judicial set under scheme S1, so S1 was byte-for-byte identical to S3 in the
round-1 `us_km.json`. Fixed; every S1 figure is recomputed.

| scheme | n judicial / non-judicial | KM median (months) | KM delay ratio (95% CI) | hazard per 1,000 loan-years (ratio) | q40 ratio | RMST ratio | P(completion) |
|---|---|---|---|---|---:|---:|---|
| S0 baseline | 79,790 / 91,685 | 125 / 102 | 1.226 (1.125 to 1.316) | 90.1 / 130.7 (0.690) | 1.968 | 1.065 | 0.309 / 0.363 |
| S1 practice, Maryland judicial | 83,948 / 96,665 | 128 / 113 | 1.133 (1.052 to 1.248) | 88.7 / 125.8 (0.705) | 1.771 | 1.056 | 0.305 / 0.356 |
| S2 ambiguous to judicial | 88,928 / 91,685 | 138 / 102 | 1.353 (1.240 to 1.471) | 86.9 / 130.7 (0.665) | 2.065 | 1.086 | 0.301 / 0.363 |
| S3 ambiguous to non-judicial | 79,790 / 100,823 | 125 / 117 | 1.068 (0.976 to 1.147) | 90.1 / 122.4 (0.736) | 1.605 | 1.040 | 0.309 / 0.351 |
| S4 excluding COVID entries | 64,558 / 72,158 | 65 / 30 | 2.167 (2.065 to 2.233) | 109.8 / 171.5 (0.640) | 2.222 | 1.162 | 0.377 / 0.457 |
| S5 GFC-era entries only | 36,833 / 43,763 | 59 / 24 | 2.458 (2.375 to 2.609) | 108.5 / 179.3 (0.605) | 2.438 | 1.258 | 0.444 / 0.541 |

Round-1 reported S1 as KM medians 125/117, delay ratio 1.07 (0.98 to 1.15),
hazard 90/122 = 0.74. Every one of those was S3. The corrected S1 gives
medians 128/113, delay ratio 1.133 (1.052 to 1.248) and hazard ratio 0.705.

Consequences. The round-1 statement that the KM delay interval touches 1 at
"schemes S1 and S3" is false: only S3 touches 1. The judicial-slower sign is
robust at every classification cut on all four magnitudes. The hazard-ratio
range across the four classification cuts is 0.665 to 0.736, so non-judicial
states complete forced sales 1.36 to 1.50 times as fast; the round-1 abstract
floor of "at least 1.36 times" survives the fix, at 1.358 exactly.

Correction carried from round 1: the manuscript asserted both that under half
of D180 loans ever complete and that 56 to 58 per cent do. The raw completion
share is 0.309 and 0.363; 1 - S_min is 0.441 and 0.416, so the Kaplan-Meier
curve implies 55.9 and 58.4 per cent eventual completion under an
independent-censoring assumption that non-foreclosure terminations violate.
The two are different estimators and only the raw share is assumption-free.
The manuscript now reports the raw shares and states that the KM quantities
are cause-specific under an independent-censoring assumption that competing
exits (prepayment, cure, modification, short sale) do not satisfy, and no
longer describes the estimator as an unqualified improvement over the
literature.

## Finding 5 - the Irish funnel is saturated, not empty (unchanged)

Per 1,000 accounts more than 90 days past due, 2024: 141 in legal proceedings
(stock), 35 new possession proceedings lodged in the year, 4.3 possession
orders granted, 3.3 completed dispossessions of which 1.6 on foot of an order.
The probability that a decided Circuit Court possession case ends in a granted
order is 0.472 (Wilson 0.416 to 0.528) in 2024. Orders granted fell 87 per
cent from 2016 to 2024, from 1,088 to 141.

Corrections carried from round 1. The measured 2017 Circuit Court share of
incoming possession cases is 77.5 per cent (3,055 / 3,941), not 78; the range
is 77.5 to 94 per cent. The granted-plus-not-granted identity is checkable in
six of the nine years in the orders table, holds in five, fails in one (2020,
where the published table is internally short by 20 cases) and is untestable
in three (2016 and 2019 have no published Circuit Court resolved-by-court
count; 2018 has no published not-granted figure). The round-1 phrasing
"exactly in every year except 2020" overstated the coverage of the check.

## Finding 6 - the whole-Enterprise US book (unchanged)

On the combined Fannie Mae and Freddie Mac book of 30.9 million loans, the
Enterprises completed 12,059 forced sales in 2024 against a mean 60-plus-day
stock of 230,250, or 52.4 per 1,000, ranging 46.9 to 62.7 across 2022 to 2025,
with 343 foreclosure starts per 1,000. The severity grain (60 days) is
shallower than the Irish cut (90 days), so the comparison is reported
qualitatively and the round-1 "about 16 times Ireland's deep-arrears
intensity" multiple is dropped.

## Finding 7 - Spain as a flows panel (unchanged, one correction)

Mortgage evictions carried out per same-year foreclosure filing: 0.31 in 2013,
peak 0.82 in 2019, 0.36 in 2021, 0.27 in 2023, 0.22 in 2024, 0.14 in 2025,
with 23,164 filings and 5,073 mortgage evictions in 2024. The round-1 text
gave 0.34 for 2021; the measured value is 0.362 (27,874 filings, 10,103
evictions) and the round-1 appendix table already printed 0.36. Corrected.

## Finding 8 - Ireland's shadow stock inside the courts (one correction)

Of in-court possession cases past their first hearing at 2024Q4, on a base of
4,615, 39.7 per cent had been past that hearing for more than two years and
23.6 per cent for more than five. At 2025Q4, on a base of 5,039, the figures
are 38.0 and 18.5 per cent. Both shares FELL between the two observations, and
the count above five years fell from 1,088 to 933 while the under-one-year
count rose from 1,842 to 2,067. The round-1 claim that the in-court stock is
ageing is therefore not supported by the two available observations and is
withdrawn; the stock is getting younger on this window.

## Finding 9 - the CBI repossession-series reconciliation

The published possession-stock identity balances exactly in 42.5 per cent of
the 186 fully populated cells, maximum residual 260, mean absolute residual
9.3. Of the 58 partially populated cells, 24 are zero-consistent and 34 carry
a residual the absent cell would absorb. Reconstructing them bounds the annual
flows: the largest understatement is 78 properties in 2018; in the named years
the bound is a single property, 109 against 110 in 2024 and 127 against 128 in
2025.

Correction. The round-1 claim that the headline is "unaffected at two decimal
places" is false. On the pooled perimeter the upper bound moves the 2024 Irish
rate from 3.3339 to 3.3645 (3.33 to 3.36) and the ratio from 13.4067 to
13.2848; in 2025 the ratio moves from 11.5767 to 11.4862. Under the round-1
least-favourable-cut rule the abstract should have read 11.5, not 11.6. The
claim is withdrawn; the reconciliation bound is now reported as moving the
ratio by about 1 per cent, which is an order of magnitude smaller than the
perimeter and two orders smaller than the calendar, and it is not the binding
uncertainty.

## Claims withdrawn at rebuild

1. That a stock-flow convention grid never takes the like-for-like ratio below
   13.4 in 2024 or 11.6 in 2025, and that "at least 11.6" is the
   least-favourable defensible cut. Withdrawn: the conduct-regulated perimeter
   gives 7.45 and 7.68, outside the entire quoted interval, and the calendar
   gives 0.91.
2. That no convention brings the two systems within an order of magnitude of
   one another. Withdrawn: 7.45 and 7.68 are below 10, and eleven of sixteen
   panel years are below 11.6.
3. That the comparison is between two conduct-regulated European systems.
   Withdrawn as a description of the pooled measure; retained only for the
   section-A against PDH cut, which the paper now leads with.
4. That severity matching strengthens the result and that the matched cells
   are stronger than the named statistic. Withdrawn: the matched cells are an
   algebraic identity in the two stock distributions, verified to 3.55e-15.
5. That 13.4 is a floor with respect to the matching operation. Withdrawn for
   the same reason; deepening the Irish cut alone narrows the ratio to 8.07
   pooled and 4.23 conduct-regulated.
6. That the ratio widens from 14.0 at the loosest 90-day match. Withdrawn:
   that cell applies no severity restriction to England and Wales and is the
   in-possession scope toggle, not matching.
7. That the loosest matched cell is not statistically distinguishable from the
   unmatched headline while the deeper cells are. Withdrawn: the cells share
   numerators, so no such test is defined.
8. That England and Wales completed 44.70 dispossessions per 1,000 accounts
   more than 90 days past due. Withdrawn as a units error: the denominator is
   arrears cases at or above 1.5 per cent of balance, about 75 days past due
   centrally and 41 at the grid minimum.
9. That the KM delay interval touches 1 at schemes S1 and S3. Withdrawn: only
   S3, after the S1 code bug is fixed.
10. That the S1 practice convention assigns Maryland to judicial in the
    delivered results. Withdrawn as a Methods-versus-code mismatch, now fixed.
11. That 56 to 58 per cent of D180 loans ever complete a forced sale.
    Withdrawn as an estimator confusion; the raw completion shares are 0.309
    and 0.363, and the KM figure rests on an independent-censoring assumption
    that competing exits violate.
12. That the censoring-aware estimator is a methodological improvement over
    the published literature. Weakened: it corrects completer-conditioning but
    treats competing risks as independent censoring, so it substitutes one
    bias for another. Now stated as such.
13. That the ratio intervals are exact Clopper-Pearson. Withdrawn:
    `common37.poisson_rate_ratio_ci` inverts a Wilson score interval. Text
    corrected to "Wilson score" and "exact" deleted from every ratio interval.
    The Poisson intervals on counts are genuinely exact (Garwood) and keep the
    label.
14. That the reconciliation leaves the headline unaffected at two decimal
    places. Withdrawn: it moves the 2024 Irish rate from 3.33 to 3.36.
15. That the Irish in-court stock is ageing. Withdrawn: both duration shares
    fell between the two available observations.
16. That the Spanish evictions-per-filing ratio was 0.34 in 2021. Corrected to
    0.36.
17. That the Circuit Court carries 78 to 94 per cent of incoming possession
    cases. Corrected to 77.5 to 94 per cent.
18. That granted plus not-granted equals the Circuit Court resolved count in
    every year except 2020. Corrected: checkable in six of nine years.
19. That the US whole-Enterprise book completes at about 16 times Ireland's
    deep-arrears intensity. Withdrawn as a units mismatch (60-day against
    90-day denominators); the qualitative statement is kept.
20. That two attacks were pre-specified. Corrected: SPEC.md pre-specified
    four. Attack 2 of the four (least-favourable scope cut) and the feasible
    half of Attack 3 (BTL against PDH, regulated against non-regulated) were
    not run in round 1 and are the two cuts that broke the headline. Both are
    run now.

## What survives

- The wedge exists and is large at the dates the paper measures. On the
  like-for-like conduct-regulated perimeter, England and Wales completed 7.45
  dispossessions per Irish one per deep-arrears case in 2024 and 7.68 in 2025,
  with intervals excluding 1 by a wide margin.
- The composition confound is rejected in those years by a test that could
  have failed and does fail elsewhere: the observed ratio is five times the
  largest ratio any common depth schedule can produce.
- The perimeter decomposition inside England and Wales, a 4.3-fold spread
  under one legal system and one calendar year separated only by whether
  conduct regulation applies, is direct within-country evidence for the
  enforcement-institution reading.
- The US two-signature contrast survives the S1 fix: non-judicial states
  complete forced sales at least 1.36 times as fast, with a level gap of 5.5
  points.
- What does not survive is the claim that the wedge is a property of the two
  regimes rather than of the date. It moves by a factor of sixteen to twenty
  across sixteen years under unchanged codes on both sides, and in four of
  those years composition alone accounts for all of it.

## Provenance, caveats and known limits

- The perimeter split is read from MLAR table 1.7 sections A, B and C through
  the UK-16 loader. A plus B equals C exactly for items 5, 29 and 35 in all 77
  quarters (maximum absolute difference 0.0).
- England and Wales band denominators are not published counts: MLAR items 21
  to 26 are percentages of the loan book and `mlar.band_counts` reconstructs
  counts as percentage times item 35, which is why the panel carries values
  such as 59,404.19.
- The Irish pooled series is PDH-only before 2012Q2 because the CBI publishes
  no BTL cells before then; 2010 and 2011 pooled rows are marked.
- Numerator and denominator units differ within each system: Ireland's count
  is properties repossessed against a denominator of accounts in arrears;
  MLAR's is properties taken into possession against a denominator of loan
  accounts. The mismatch is present on both sides and largely cancels in the
  ratio.
- Ratio intervals are Wilson score, inverted through the conditional binomial;
  they are not exact. Count intervals are exact Poisson (Garwood).
- The comparison is descriptive. No causal identification of any institution's
  effect is claimed, and the institutional events named against the panel are
  a reading of the timing, not an estimate.
- MLAR is a United Kingdom-basis return; the England and Wales label carries a
  Scotland and Northern Ireland wedge, marked on every affected table.
- The severity crosswalk is annuity arithmetic with no loan-level anchor, and
  its grid spans fully amortising repayment loans only. Interest-only and
  reduced-payment products, which are common in the non-regulated book and in
  restructured Irish arrears, sit outside it. The composition-bound attack is
  reported at both the loose and the tight middle band edge for that reason,
  and the tight variant lets the null survive three more years.
- The US arm is inferred at the loan level while judicial status varies at the
  state level. That remains an open weakness flagged by the round-1 referees
  and is stated as a limit rather than corrected here.
