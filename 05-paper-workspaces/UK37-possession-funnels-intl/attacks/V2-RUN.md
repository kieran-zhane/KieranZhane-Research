# UK-37 adversarial protocol v2: ANALYST run

Run 2026-07-31 on the shared venv
(`05-paper-workspaces/_shared-credit-data/.venv`, Python 3.13, numpy 2.x,
pandas 2.x), SEED=0, no new packages. Every number below is computed by the
scripts in `code/v2/` on files already on disk. Two consecutive runs produce
byte-identical JSON for all five attacks.

Machine-readable output: `attacks/v2_results.json`. Per-attack logs and JSON:
`attacks/v2_intermediate/`.

Scripts, in run order: `code/v2/v2common.py` (loaders), `code/v2/gridcore.py`
(the definitional grid shared by A2 and A3), `code/v2/a1_flow_matched.py`,
`code/v2/a2_grid.py`, `code/v2/a3_measurement_variance.py`,
`code/v2/a4_us_censoring.py`, `code/v2/a5_ew_perimeter.py`,
`code/v2/run_all.py`, `code/v2/assemble.py`.

## Verdict table

| attack | positive control | admissible | verdict on the real data |
|---|---|---|---|
| A1 stock saturation and duration composition | OVERTURNED | yes | OVERTURNED (WEAKENED under the alternative reading of the falsification clause, see A1 below) |
| A2 definitional degrees of freedom | OVERTURNED | yes | OVERTURNED |
| A3 measurement variance against institutional variance | OVERTURNED | yes | OVERTURNED |
| A4 United States censoring, portfolio exit and classification | OVERTURNED | yes | WEAKENED |
| A5 regulated against non-regulated inside England and Wales | OVERTURNED | yes | SURVIVES |

All five attacks fired OVERTURNED on their constructed cases before any
real-data number was produced, so all five results are admissible under
protocol v2 section 2.

---

## A1. Stock saturation and duration composition

### Positive control 1, synthetic four-regime panel

Built as registered: one common true dispossession probability of 0.06 per
entrant in every regime, regime-specific cure hazards giving mean arrears-stock
durations of 12.00, 8.67, 5.33 and 2.00 quarters, Poisson entries with mean
10,000 per quarter over 80 quarters, SEED=0. By construction the stock-based
rate differs across regimes by a factor near 6 (measured 5.68 to 6.31 across
years) while the flow-matched rate is common.

A1 run unchanged returns OVERTURNED on the control: the cohort form at H=5
falls below 2.0 in 16 of 16 covered years and the flow-matched four-regime
spread falls below 2.0 in 18 of 20 covered years. Pooled P_flow is 1.141,
inside the register's [0.8, 1.25].

Recorded departure from the register's descriptive sub-criterion: the pooled
bootstrap interval is [1.125, 1.156] and does not cover 1.0. The residual 14
per cent is end-of-panel right censoring that the construction itself
generates. Over 80 quarters the slow regime loses about 12/80 of its entrants'
eventual dispossessions to the panel edge against about 2/80 in the fast
regime, which predicts 0.975/0.85 = 1.147 against the measured 1.141, and at
about 41,000 events per regime the Poisson bootstrap interval is 0.03 wide.
The attack still returns OVERTURNED, which is the protocol's admissibility
test.

### Positive control 2, Irish over-10-year subpopulation

Irish PDH, over-10-year bucket, published from 2019Q3. Entry flow into the
over-10-year state uses the band immediately below it (5 to 10 years, width 20
quarters), because the deepest bucket has no published upper edge and therefore
no shallower qualifying band of its own.

| year | over-10y stock | entry flow per year | stock-based rate | flow-matched rate | ratio |
|---|---:|---:|---:|---:|---:|
| 2020 | 4,808 | 2,325 | 32.86 | 67.95 | 2.07 |
| 2021 | 5,610 | 1,956 | 18.54 | 53.16 | 2.87 |
| 2022 | 5,819 | 1,598 | 13.92 | 50.69 | 3.64 |
| 2023 | 4,842 | 1,316 | 19.41 | 71.40 | 3.68 |
| 2024 | 4,558 | 1,090 | 20.62 | 86.23 | 4.18 |
| 2025 | 4,188 | 913 | 25.31 | 116.11 | 4.59 |

The registered threshold (stock-based rate at least three times smaller than
the flow-matched rate) holds in 2022 to 2025 and not in 2020 and 2021, where
the ratio is 2.07 and 2.87. Reported as measured. The primary control fires,
so A1 is admissible.

### A1 on the real data

Scope cut is the pipeline's central cell, read from `code/06_headline.py` and
`code/10_perimeter_panel.py`: Ireland PDH (banks and non-banks) against MLAR
table 1.7 sub-table A. Band widths as registered: Ireland w = 0.9863 quarters
(91 to 180 days); England and Wales w = 0.5500 quarters, recomputed from the
crosswalk cell in force (rate 0.04, remaining term 20 years: months-equivalent
2.48 at the 1.5 per cent edge and 4.13 at the 2.5 per cent edge). United States
entries and completions are loan-level from
`_shared-credit-data/data/processed/freddie_sample_parts`; panel end 202509;
181,514 severity entrants, 171,475 in the two classified regimes.

Both registered England and Wales entry-flow estimators were computed. The
shallowest-band estimator runs 3.5 to 5.0 times the published new-cases-in-
quarter series, so it is the estimator less favourable to the claim and it
binds. The published-new-cases estimator is reported beside it.

| year | R_IE | R_EW | F_IE | F_EW | P_stock | P_flow | P at H=5 | G_flow | rho |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2010 | 9.42 | 131.58 | 7.48 | 59.88 | 13.97 | 8.01 | 4.56 | 49.31 | 0.79 |
| 2011 | 10.23 | 139.67 | 9.23 | 62.95 | 13.65 | 6.82 | 2.88 | 69.63 | 0.73 |
| 2012 | 7.09 | 130.94 | 7.84 | 55.78 | 18.48 | 7.11 | 1.68 | 93.30 | 0.67 |
| 2013 | 7.88 | 115.42 | 11.15 | 48.75 | 14.64 | 4.37 | 0.94 | 68.04 | 0.55 |
| 2014 | 15.11 | 97.12 | 28.20 | 40.98 | 6.43 | 1.45 | 0.56 | 39.17 | 0.20 |
| 2015 | 22.55 | 56.28 | 52.53 | 24.19 | 2.50 | 0.46 | 0.42 | 41.18 | -0.85 |
| 2016 | 29.34 | 39.77 | 68.11 | 20.41 | 1.36 | 0.30 | 0.43 | 37.94 | -3.96 |
| 2017 | 27.40 | 36.46 | 60.23 | 20.30 | 1.33 | 0.34 | 0.51 | 31.02 | -3.81 |
| 2018 | 18.67 | 33.58 | 40.81 | 19.44 | 1.80 | 0.48 | 0.78 | 21.55 | -1.26 |
| 2019 | 12.15 | 39.64 | 26.63 | 23.32 | 3.26 | 0.88 | 1.23 | 19.65 | -0.11 |
| 2020 | 3.93 | 11.28 | 8.70 | 7.03 | 2.87 | 0.81 | 1.93 | 4.46 | -0.20 |
| 2021 | 2.93 | 10.53 | 7.08 | 7.43 | 3.59 | 1.05 | 2.58 | 7.28 | 0.04 |
| 2022 | 2.58 | 26.96 | 5.84 | 18.94 | 10.47 | 3.24 | . | 21.47 | 0.50 |
| 2023 | 3.21 | 21.80 | 5.72 | 14.10 | 6.78 | 2.47 | . | 29.14 | 0.47 |
| 2024 | 3.37 | 25.58 | 6.02 | 17.78 | 7.59 | 2.95 | . | 22.22 | 0.53 |
| 2025 | 4.41 | 36.39 | 8.49 | 25.85 | 8.25 | 3.04 | . | . | 0.53 |

Rates are per 1,000. No regime-year fell below the 20-event floor, so no year
was excluded from any majority count.

Registered falsification clauses, read mechanically:

- P at H=5 (the cohort-completion form the falsification clause names) falls
  below 2.0 in 9 of 12 covered entry years, that is 75.0 per cent, above the
  registered 50 per cent. OVERTURNED.
- The pooled P_flow bootstrap interval is [1.706, 1.778] and does not include
  1.0. Clause not triggered.
- The flow-matched four-regime spread G_flow never falls below 2.0 (minimum
  4.46 in 2020). Clause not triggered.

Alternative reading recorded, not chosen: if "P_flow(y) at H=5" is read as the
annual flow-matched form F rather than the cohort form C at H=5, then P_flow
falls below 2.0 in exactly 8 of 16 covered years, that is 50.0 per cent and not
more than 50 per cent, so the OVERTURNED clause does not trigger; rho falls
below 0.5 in 9 of 16 years (56.2 per cent), which triggers the WEAKENED clause.
Under that reading the verdict is WEAKENED. The primary verdict follows the
literal register text, which qualifies the ratio "at H=5", and step 4 of the
registered computation is the only place H appears.

rho, the share of the log gap that survives the change of denominator, is below
0.5 in 9 of 16 years and is negative in six years (2015 to 2020), meaning the
flow-matched ratio inverts relative to the stock-based ratio in those years.

---

## A2. Definitional degrees of freedom

### Grid

Enumerated programmatically by `gridcore.discover_dimensions`, which reads the
crosswalk CSV's own rows, the CBI Row / Entity Group / Format value sets, the
MLAR workbook sheet list and item labels, the Freddie terminal_zb value set,
and the perimeter dimension varied by `code/10_perimeter_panel.py`. No
hand-written candidate list is used.

| dimension | levels | source |
|---|---:|---|
| D1 severity crosswalk cell | 100 | all rows of `data/processed/severity_crosswalk.csv` |
| D2 Irish numerator | 3 | CBI "Repossessions: properties ..." row labels |
| D3 England and Wales numerator | 3 | MLAR items 29 and 30, MoJ mortgage Repossessions |
| D4 England and Wales instrument | 3 | MLAR sheets 1.4, 1.6, 1.7 |
| D5 United States zero-balance set | 3 | observed terminal_zb values 01, 02, 03, 09, 15, 16, 96 |
| D6 Irish entity and format scope | 4 | CBI Entity Group and Format value sets |
| D7 Irish over-720 splice | 2 | the two published bucket regimes |
| D8 denominator base | 3 | MLAR items 27, 26 and 35 |
| D10 regulatory perimeter (discovered) | 3 | MLAR sub-tables A, B, C, varied by `10_perimeter_panel.py` |

Enumerated grid excluding the calendar dimension: 583,200 cells. The
anti-truncation guard (at least 24 non-year cells, and none of D1 to D8
dropped) passes.

### Positive control

Synthetic grid built as registered: every regime at a true 12 per 1,000, then
the Irish numerator inflated 2.2, the United States numerator deflated 0.55 and
the England and Wales denominator inflated 1.8, with the correctly matched cell
present in the grid and Poisson noise at the implied event counts. A2 run
unchanged returns OVERTURNED: min-over-grid P is 0.21 to 0.23 in every year and
min-over-grid G is 1.02 to 1.07 in every year, and order reversal fires in all
16 years.

Second control: the definitional filters were permuted across the four regimes
500 times, SEED=0. min-over-grid P exceeded 2.0 in a majority of years in 0 of
500 permutations, that is 0.00 per cent against the registered ceiling of 5 per
cent.

### A2 on the real data

| year | min-over-grid P | min-over-grid G |
|---|---:|---:|
| 2010 | 2.182 | 12.238 |
| 2011 | 1.454 | 8.658 |
| 2012 | 0.831 | 5.920 |
| 2013 | 0.555 | 3.482 |
| 2014 | 0.285 | 2.443 |
| 2015 | 0.083 | 1.179 |
| 2016 | 0.054 | 1.051 |
| 2017 | 0.049 | 1.022 |
| 2018 | 0.087 | 1.085 |
| 2019 | 0.131 | 1.021 |
| 2020 | 0.081 | 1.422 |
| 2021 | 0.065 | 1.651 |
| 2022 | 0.252 | 1.266 |
| 2023 | 0.430 | 1.164 |
| 2024 | 0.559 | 1.186 |
| 2025 | 0.777 | not computed (no 2025 United States year) |

Winning cell for min-over-grid P in most years: D1 = (rate 0.02, term 10, band
edge 1.5), D8 = total accounts outstanding, Irish side D2 = on order plus
voluntary plus disposed with the Banks-and-Non-Banks, PDH-and-BTL scope and the
spliced over-720 series, England and Wales side D3 = MoJ court repossessions on
the table 1.7 pooled sub-table. Every winning cell is printed beside its number
in `attacks/v2_intermediate/a2_log.txt`.

Registered falsification clauses:

- min-over-grid P falls below 2.0 in 15 of 16 covered years, that is 93.8 per
  cent. OVERTURNED.
- min-over-grid P falls below 1.0 with both numerators above 30 events in 14
  separate years (2012 to 2025). OVERTURNED.
- min-over-grid G falls below 2.0 in 10 of 15 covered years, that is 66.7 per
  cent. OVERTURNED.

Diagnostics, which do not enter the verdict. The verdict is unchanged with the
discovered dimension D10 pinned to the pipeline's own perimeter A
(min-over-grid P below 2.0 in 15 of 16 years), and unchanged under each single
D8 level taken alone: arrears cases 11 of 16, arrears cases excluding cases in
possession 11 of 16, total accounts outstanding 15 of 16. Order reversal fires
under every one of those restrictions.

---

## A3. Measurement variance against institutional variance

Central cell read from the pipeline and printed, not chosen by the attack:
crosswalk cell (0.04, 20) at the 1.5 per cent band edge from
`04_severity_crosswalk.py` and `results/crosswalk.json`; Irish numerator on
order plus voluntary on the PDH banks-and-non-banks scope with the spliced
over-720 series, from `06_headline.py` and `10_perimeter_panel.py`; England and
Wales numerator MLAR item 29 on table 1.7 sub-table A with item 5 as the
denominator; United States forced sale terminal_zb in {02, 09} from
`09_us_km.py`.

Free dimensions per regime exactly as registered: D1 and D8 for all four, plus
D2, D6, D7 for Ireland, plus D3, D4 for England and Wales, plus D5 for the two
United States legs.

### Positive control

Synthetic panel with all four regimes at one true rate and each regime's
definitional variants spanning a factor of 5. A3 run unchanged returns
OVERTURNED: T is 0.48 to 0.57 and below 1.0 in 16 of 16 years, pooled T 0.505,
with Dw measured at 1.570 to 1.628 against the constructed log 5 = 1.609.

### A3 on the real data

| year | Db | Dw | T |
|---|---:|---:|---:|
| 2010 | 3.363 | 4.548 | 0.739 |
| 2011 | 3.357 | 4.217 | 0.796 |
| 2012 | 3.650 | 4.144 | 0.881 |
| 2013 | 3.141 | 4.428 | 0.709 |
| 2014 | 2.382 | 4.485 | 0.531 |
| 2015 | 1.697 | 4.417 | 0.384 |
| 2016 | 1.119 | 4.884 | 0.229 |
| 2017 | 0.978 | 5.180 | 0.189 |
| 2018 | 1.273 | 5.659 | 0.225 |
| 2019 | 1.647 | 6.231 | 0.264 |
| 2020 | 1.982 | 6.353 | 0.312 |
| 2021 | 1.314 | 5.956 | 0.221 |
| 2022 | 2.348 | 5.879 | 0.399 |
| 2023 | 1.914 | 5.521 | 0.347 |
| 2024 | 2.027 | 5.832 | 0.348 |

T is below 1.0 in 15 of 15 covered years, that is 100 per cent. Pooled T on
inverse-variance weighted log rates is 0.516 (Db 2.432, Dw 4.711).
OVERTURNED.

Permutation control on the real grid, 1,000 draws, SEED=0: the null on the
median-over-years T has mean 0.605 and median 0.605, that is centred below 1.0,
so the statistic is not mis-specified and A3 is not void. The observed median T
is 0.348 and the permutation p-value is 1.000, meaning the observed
between-regime signal is smaller than under random reassignment of the regime
labels. The permutation null on the synthetic control panel is centred at 1.193
rather than below 1.0, which is an artefact of that panel's equal and small
per-regime cell counts (three cells each); the register's void test is stated
against the observed T, and it passes on the real data.

Diagnostic, not part of the verdict: with D8 pinned to the pipeline's own
arrears-case denominator, T falls below 1.0 in 6 of 15 years, lies in [1, 2) in
6 and reaches 2.0 or above in 3, pooled T 1.404, which would read WEAKENED. The
registered A3 admits D8 for all four regimes, and on the registered
specification the verdict is OVERTURNED.

---

## A4. United States censoring, portfolio exit and classification

Severity-entry field confirmed against the shared builder
(`_shared-credit-data/code/gse_freddie.py`, `compute_default_labels`):
`default_period` is the yyyymm of the first credit-event month, the earliest of
the first month at CLDS at or above 6 (180 days past due, with the RA REO
acquisition token mapped to a sentinel) and the first month carrying a
zero-balance code in {02, 03, 09}; `ever_d180` is max(CLDS) at or above 6. The
frame is restricted to `ever_d180` loans, so `default_period` is at or before
the D180 month. Termination month is `last_reporting`, the sample carrying no
separate zero-balance effective date.

Panel end 202509. 181,514 severity entrants, of which 145,112 have at least 60
months of follow-up and enter the equalised sample.

### Positive control

Two state groups with identical true forced-sale probability (0.35) and
identical true timing (lognormal, median 14 months), group J truncated 18
months earlier against a fixed panel end and 25 per cent of J's pending cases
converted to note sales, 150,000 loans per group, SEED=0.

A4 run unchanged returns OVERTURNED on the control under the registered
criterion: the duration ratio at equalised follow-up is below 1.25 in 16 of 16
severity-entry years under all four ambiguous-state assignments. The level sign
flips between competing-risk extremes in 1 of 16 years.

Recorded departure: the register's two stated preconditions on the simulation
are not produced by the construction as specified. The uncorrected spurious
level gap is -2.38 points against an expected 5 or more, and the uncorrected
duration ratio is 1.000 on both the Kaplan-Meier and the completer-conditional
form against an expected 1.5 or more. Truncating the observation window
shortens observed durations rather than lengthening them, so the two named
mechanisms cannot manufacture a duration ratio above 1.5 with identical true
timing. The attack fires on the control regardless.

### A4 on the real data

Uncorrected lifetime estimator, for reference: Kaplan-Meier median 125 against
102 months (ratio 1.225), completer-conditional median 21 against 11 months
(ratio 1.909, the Stage-0 figure), lifetime P(forced sale) 0.3087 against
0.3634, gap -5.48 points.

Follow-up-equalised results, by ambiguous-state assignment, over 22
severity-entry years (1999 to 2020):

| assignment | duration ratio below 1.25 | level sign flips | absolute level gap above 10 points |
|---|---:|---:|---:|
| all judicial | 1 of 22 (4.5 per cent) | 6 of 22 (27.3 per cent) | 9 of 22 (40.9 per cent) |
| all non-judicial | 1 of 22 (4.5 per cent) | 5 of 22 (22.7 per cent) | 7 of 22 (31.8 per cent) |
| excluded | 1 of 22 (4.5 per cent) | 6 of 22 (27.3 per cent) | 9 of 22 (40.9 per cent) |
| alt_assignment | 1 of 22 (4.5 per cent) | 6 of 22 (27.3 per cent) | 8 of 22 (36.4 per cent) |

The equalised duration ratio is 1.33 to 2.25 in every entry year from 2000 to
2019, is 13.75 in the thin 1999 cohort (9 and 6 loans), and falls below 1.25
only in the 2020 entry cohort (1.03 to 1.15, depending on assignment). None of
the three OVERTURNED clauses reaches the 50 per cent threshold; each holds in
at least one year, so the WEAKENED clause triggers.

Leave-one-state-out over the thirteen states above 5 per cent of severity
entries in either class (AZ, CA, FL, GA, IL, IN, MI, NC, NJ, NY, OH, PA, TX):
baseline pooled duration ratio 1.727, largest single-state movement 10.5 per
cent (Florida), well inside the registered 25 per cent.

Permutation control, 1,000 draws, SEED=0, state-level sample sizes fixed: the
observed pooled duration ratio 1.727 lies outside the null interval [0.750,
1.417] with p = 0.000; the observed pooled level difference -9.66 points lies
inside the null interval [-10.45, +11.62] with p = 0.083.

Verdict WEAKENED. The delay signature survives follow-up equalisation and
survives all four classification choices; the level contrast does not, both
because its sign flips between competing-risk extremes in a quarter of entry
years and because it exceeds 10 points in a third to two fifths of them, and
because it is not distinguishable from a random relabelling of states.

---

## A5. Regulated against non-regulated inside England and Wales

Estimand as registered: Q(Y) = CF_reg(Y)/CF_nonreg(Y) where CF_book(Y) is the
2009 possession rate per 1,000 arrears cases divided by the year-Y rate;
numerator MLAR item 29 summed over the year, denominator MLAR item 5 averaged
over the year's quarters; Poisson bootstrap, 2,000 draws, SEED=0.

### Positive control

Synthetic two-book quarterly panel, 2007Q1 to 2025Q4, one common true band
schedule so the true Q is 1, the non-regulated 10 per cent or more share
falling from 0.40 in 2009 to 0.12 in 2024, and 20 per cent of its accounts
(deepest first) reclassified into the regulated book at 2016Q2.

A5 run unchanged returns OVERTURNED on the control on both registered
criteria: the severity-standardised interval for Q covers 1.0 in 3 of 3
comparison years (Q = 1.053, 1.001, 0.938), and the 2016Q2 break in the
non-regulated book is -0.711, above 0.35 in absolute value, while the regulated
book's break is +0.143, below 0.15. The unstandardised Q is 0.148 to 0.189, a
factor of 5.3 to 6.8 from 1 against the register's expected factor near 3.

### A5 on the real data

| specification | 2023 | 2024 | 2025 |
|---|---|---|---|
| base | 6.454 [6.118, 6.828] | 7.674 [7.313, 8.059] | 5.697 [5.445, 5.968] |
| severity standardised, 2009 regulated standard | 4.281 [4.058, 4.529] | 5.600 [5.336, 5.880] | 4.148 [3.965, 4.346] |
| severity standardised, 2009 non-regulated standard | 4.281 [4.058, 4.529] | 5.600 [5.336, 5.880] | 4.148 [3.965, 4.346] |
| severity standardised, fixed schedule 1:2:4:8:16 | 12.960 | 14.654 | 10.836 |
| severity standardised, band-midpoint schedule | 10.226 | 11.672 | 8.648 |
| product mix, buy-to-let rate equal to owner-occupier | 6.454 [6.118, 6.828] | 7.674 [7.313, 8.059] | 5.697 [5.445, 5.968] |
| product mix, buy-to-let rate three times owner-occupier | 3.957 [3.751, 4.186] | 4.673 [4.453, 4.907] | 3.450 [3.298, 3.614] |
| geographic bound f = 0.05 | 6.078 | 7.169 | 5.388 |
| geographic bound f = 0.10 | 5.774 [5.462, 6.100] | 6.759 [6.441, 7.107] | 5.137 [4.917, 5.371] |
| geographic bound f = 0.15 | 5.521 | 6.419 | 4.929 |
| table 1.4, unsecuritised only, base | 5.737 | 6.432 | 6.879 |
| table 1.6, securitised only, base | 8.147 | 9.759 | 3.994 |
| deepest band only (10 per cent or more denominator) | 34.168 | 39.440 | 29.524 |

Pre-boundary basis (2009 against 2014 and 2015, no quarter from 2016Q2 onward):
Q = 1.564 [1.511, 1.621] in 2014 and 1.687 [1.614, 1.763] in 2015, both above
1.5 and both excluding 1.0.

2016Q2 break in log possessions per arrears case against a linear trend, table
1.7: regulated -0.978 [-1.447, -0.508]; non-regulated -0.487 [-0.836, -0.138].
Table 1.4: regulated -0.978, non-regulated -0.593. Table 1.6: regulated -1.084,
non-regulated -0.131.

Buy-to-let share of balances (MLAR 1.33): regulated 0.0032 in 2009 falling to
0.0013 in 2025; non-regulated 0.3841 in 2009 rising to 0.9547 in 2025.

Registered falsification clauses, read mechanically:

- The interval for Q covers 1.0 in 0 of 3 comparison years under the
  severity-standardised specification (either standard), under the
  product-mix equal-rate specification, and under the f = 0.10 geographic
  bound. Clause not triggered.
- Q falls below 1.5 in 0 of 3 comparison years under the severity-standardised
  specification (minimum 4.148). Clause not triggered.
- The 2016Q2 break in the non-regulated book is -0.487, above 0.35 in absolute
  value, but the regulated book's break is -0.978, not below 0.15. The clause
  requires both, so it is not triggered. The break is larger in the regulated
  book than in the non-regulated book, which is the opposite of the pattern the
  attack was written to catch.
- WEAKENED clause on the securitised-only instrument: table 1.6 differs from
  table 1.7 by factors of 1.26, 1.27 and 1.43, below the registered factor of
  2, in all three years. Clause not triggered.

Verdict SURVIVES.

Second control, real subpopulation. Restricting both books to the deepest
published band moves Q away from 1 rather than toward it: 34.2, 39.4 and 29.5
against a base of 6.5, 7.7 and 5.7, that is -89.4, -80.3 and -94.6 per cent of
the log distance. The severity standardisation closes 22.0, 15.5 and 18.2 per
cent of the log distance, short of the registered 25 per cent. The registered
second control therefore fails, and it fails in the direction that makes the
composition explanation less plausible rather than more: with the composition
confound largely removed by construction the contrast widens. The primary
synthetic control fires OVERTURNED, so A5 is admissible.

A property of the estimator worth recording. Because the standardisation
adjustment enters Q as a ratio of ratios, the reference distribution cancels
exactly, so the 2009 regulated and 2009 non-regulated standards give identical
Q by construction; only the assumed band schedule matters. Q exceeds 1.5 and
excludes 1.0 under the fitted schedule and under both fixed schedules.

A second property. The common band schedule fitted by non-negative least
squares on the real two-book MLAR panel is economically perverse: it loads 326
per 1,000 on the 1.5 to 2.5 per cent band, 47 on the 2.5 to 5.0 per cent band
and zero on the three deepest bands. That is itself evidence against the
common-schedule null the standardisation assumes, and it is reported rather
than repaired.

---

## Implementation deviations

Recorded in full, in the order the attacks were run.

1. A2 and A3, D1 United States leg. The register's D1 fixes "which Freddie
   days-past-due threshold" is matched to each crosswalk cell. The shared
   50,000-loans-per-origination-quarter sample carries only `ever_d180` and
   `default_period`, so only the 180-day threshold exists in it. Re-deriving
   90-day and 120-day first-attainment months requires streaming the raw SFLLD
   monthly performance files (37 GB, 107 origination quarters). The extraction
   was attempted and reached 20 of 107 quarters in about 45 minutes before
   being abandoned as out of budget; the partial output was deleted so the run
   is reproducible. The United States severity threshold is therefore held at
   D180 across D1, while D5 and D8 still vary. Effect on the verdicts: the two
   United States legs contribute less within-regime spread than the registered
   grid would give them, which raises min-over-grid G in A2 and lowers Dw in
   A3, both of which make OVERTURNED harder. Both attacks returned OVERTURNED
   regardless. The clause that decides A2 first, min-over-grid P, does not
   involve the United States at all.
2. A2 and A3, D8 level "arrears cases excluding cases already in possession"
   for the United States legs. The sample carries no REO-held flag, so that
   level is not separately identifiable and equals the arrears-case level for
   the two United States legs. The third level (total accounts outstanding) is
   computed directly from `first_reporting` and `last_reporting`.
3. A2 and A3, added dimension. Following the register's instruction that
   further pipeline dimensions are added and never removed, the MLAR sub-table
   (regulatory perimeter A, B, C) was discovered in `10_perimeter_panel.py` and
   added as D10. A2 reports the verdict with D10 pinned to the pipeline's own
   level A as a diagnostic; it is unchanged. A3's free-dimension list is the
   registered one, which does not include D10, so D10 is held at the central
   level A for A3.
4. A1, reading of the falsification clause. "P_flow(y) ... at H=5" is
   implemented as the registered cohort-completion form C(y, 5) and is the
   primary statistic. The annual flow-matched form F is reported beside it and
   its verdict (WEAKENED) is recorded in full. The two readings disagree, which
   is flagged here for the ADJUDICATOR rather than resolved by the ANALYST.
5. A1, cohort form for Ireland and England and Wales. Implemented as the
   registered aggregate convolution. For the two United States legs the exact
   loan-level form is used, as registered: the share of loans first attaining
   D180 in year y that terminate with a forced sale within H years of entry,
   restricted to entry years with complete horizon coverage against the 202509
   panel end.
6. A1, second control. The Irish over-10-year bucket has no published upper
   edge and therefore no shallower qualifying band of its own, so the entry
   flow into that state is estimated from the band immediately below it (5 to
   10 years, width 20 quarters). This is an estimator and not a measurement, as
   the ADVERSARY flagged in the register's own notes.
7. A1, reading of the synthetic control's hazard. "One common true
   dispossession hazard of 0.06 per year applied to entrants" is implemented as
   a per-entrant terminal dispossession probability of 0.06. This is the only
   reading under which the control's own stated signature holds, namely
   stock-based rates differing across regimes by a factor near 6 while
   flow-matched rates are identical. Under a per-period stock-hazard reading
   the stock-based rates would be identical across regimes and the control
   could not embody the confound it was written to embody.
8. A1, control sub-criterion not met. See the A1 section: the pooled bootstrap
   interval on the control does not cover 1.0 because of end-of-panel right
   censoring intrinsic to the 80-quarter construction. The control still
   returns OVERTURNED.
9. A1, control 2 threshold not met in two of six years. See the A1 section.
10. A4, severity-entry field. `default_period` is the earliest of the first
    D180 month and the first credit-event zero-balance month, not the D180
    month alone; on the `ever_d180` restriction used here it is at or before
    the D180 month. Confirmed against the shared builder and recorded, as the
    register required.
11. A4, central competing-risk treatment. Taken to be the registered step-2
    outcome, that is ambiguous exits counted as not forced sales, which is
    extreme (b). Both extremes are reported per year.
12. A4, ambiguous-exit definition. Implemented literally: `terminal_zb` in {03,
    15, 16, 96} regardless of timing, or a null terminal code with
    `last_reporting` before entry plus 60 months.
13. A4, control preconditions not met. See the A4 section.
14. A5, severity standardisation. MLAR does not publish possessions by
    severity band, so a textbook direct standardisation is not computable. It
    is implemented as a multiplicative composition adjustment under a common
    band schedule, the schedule being identified from the pooled two-book panel
    by non-negative least squares under the register's own common-schedule
    null, and it is run under both registered reference distributions plus two
    fixed schedules as sensitivity. The two properties of this estimator
    recorded in the A5 section (the reference distribution cancels; the fitted
    schedule is perverse) are reported rather than repaired.
15. A5, product-mix step. Kept as the registered two-sided bound, because MLAR
    1.33 publishes the buy-to-let split on balances at book level and not at
    arrears-case level. No arrears-level split was found. Measured workbook
    fact recorded: in the Balances block of table 1.33 the component rows are
    percentages of the book and only the TOTAL row carries the pounds-million
    amount, so the share is the component row divided by 100 (regulated item
    16, non-regulated item 13).
16. A5, geographic bound. The reallocation of a fraction f of regulated
    possessions into the non-regulated numerator is applied uniformly in every
    year, including the 2009 base year, since it stands for an unobservable
    standing scope mismatch rather than a one-off event.
17. A5, second control threshold not met. See the A5 section.
18. Event floors. A1 and A2 apply the registered 20-event floor; in A2 it is
    applied at each year's winning cell. No year was excluded under either
    attack. The register specifies no floor for A4 or A5, and none was added.
19. United States denominators in A1 and A2. The matched-severity stock is
    loans with severity entry at or before the quarter end and `last_reporting`
    at or after it. The Freddie sample is 50,000 loans per origination quarter,
    so levels are sample-scaled; every rate used is a within-regime ratio, in
    which the sampling rate cancels.

## What the ANALYST did not do

No falsification condition was altered, softened or qualified. No statistic was
substituted. Where the register admitted two readings (A1's H=5 clause) both
were computed and both verdicts are recorded. Where a registered sub-criterion
of a positive control was not met (A1 control 1 interval, A1 control 2
threshold, A4 control preconditions, A5 control 2 threshold) the failure is
reported rather than worked around, and admissibility is decided on the
protocol's own rule, that the attack run unchanged on the constructed case
returns OVERTURNED. All five did.
