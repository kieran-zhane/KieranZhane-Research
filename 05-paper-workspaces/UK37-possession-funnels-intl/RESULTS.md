# UK-37 RESULTS - the conduct-regulation perimeter and mortgage possession compression inside one country

All numbers below are computed by `code/12_within_perimeter.py` on the open FCA
and Bank of England Mortgage Lenders and Administrators Return, and by
`code/v2/a4_us_censoring.py` on the shared Freddie Mac loan-level sample.
SEED=0, deterministic; the only stochastic elements are the seeded Poisson
bootstraps. A second end-to-end run reproduced the results file byte-identically.

This file was rebuilt after adversarial protocol v2 certification
(`00-strategy/ADVERSARIAL-PROTOCOL-V2.md`). The certification is recorded in
`attacks/ATTACK-REGISTER.md` (written blind by the ADVERSARY before any result
was seen) and `attacks/V2-RUN.md` (the ANALYST run and the ADJUDICATOR's
verdicts). The paper's subject changed as a result. What follows is the
surviving claim, the evidence for it, the evidence against it, and the record
of what was withdrawn.

Scripts, run in order: `12_within_perimeter.py` (the paper's pipeline),
`13_withdrawal_sweep.py` (the repository-wide withdrawal sweep),
`14_methods_code_check.py` (the Methods-versus-code map),
`9v_visual_abstract.py` (the figure). Machine-readable outputs:
`results/within_perimeter.json`, `results/withdrawal_sweep.json`,
`results/methods_code_map.json`. Scripts `01` to `11` are the withdrawn arm's
pipeline and are retained unaltered as the audit trail; nothing in this file is
computed by them.

---

## What certification changed

Five attacks were registered blind against this project. All five fired
OVERTURNED on their constructed cases before any real number was produced, so
all five results are admissible under protocol v2 section 2. The adjudicated
verdicts were:

| attack | subject | verdict |
|---|---|---|
| A1 stock saturation and duration composition | the cross-country comparison | OVERTURNED |
| A2 definitional degrees of freedom | the cross-country comparison | OVERTURNED |
| A3 measurement variance against institutional variance | the cross-country comparison | OVERTURNED |
| A4 censoring, portfolio exit and classification | the United States contrast | WEAKENED |
| A5 product mix, moving boundary, geographic scope | the within-country contrast | SURVIVES |

Consequences, in order of size:

- W1 THE CROSS-COUNTRY ARM IS WITHDRAWN IN FULL. A1, A2 and A3 overturned it
  three independent ways. It is not retained as a weakened claim, an
  illustration or a motivating example, and none of its numbers is restated
  anywhere in this file, in the manuscript, in the response to reviewers or in
  the figure. `13_withdrawal_sweep.py` checks that assertion mechanically.
- W2 THE PAPER'S SUBJECT IS NOW THE WITHIN-COUNTRY CONTRAST. What changes when
  the same legal system, the same market and the same period are split by
  regulatory perimeter. The sixteen-year panel, the severity schedules and the
  geographic bound now carry this claim, which is what they were always
  measuring.
- W3 THE UNITED STATES ARM IS RETAINED AS A SECONDARY AND EXPLICITLY WEAKER
  CONTRAST, restricted to the timing statistic that survived A4. Its level
  contrast is dropped, because A4 could not distinguish it from a random
  relabelling of states.
- W4 THREE MECHANICAL FAILURES ARE FIXED. The least-favourable cut is now
  computed over a candidate space derived by parsing the pipeline sources; the
  withdrawal is executed and checked repository-wide; and the two statistics
  described in Methods differently from the way the code computes them are
  corrected with script and line named.

## The statistic

For book b in {regulated, non-regulated} and year Y, with F the possession
flow in the calendar year and N the arrears stock:

    R(b, Y)  = 1000 * F(b, Y) / N(b, Y)
    CF(b, Y) = R(b, 2009) / R(b, Y)
    Q(Y)     = CF(regulated, Y) / CF(non-regulated, Y)

The regulated book is return table 1.7 sub-table A (FCA-regulated residential
lending, to which MCOB and the Mortgage Charter apply). The non-regulated book
is sub-table B (outside both). A plus B reconciles to C exactly for items 5, 29
and 35 in all 77 quarters, at a maximum absolute difference of 0.0.

Registered convention: numerator is item 29 summed over the four quarters of
the calendar year (`12_within_perimeter.py:352`); denominator is item 5
averaged over the four quarter-end stocks (`12_within_perimeter.py:356`); base
year 2009, fixed by the ADVERSARY before any result was seen. Intervals are a
Poisson bootstrap redrawing all eight counts at their observed values, 2,000
draws, SEED=0 (`a5_ew_perimeter.py:111`).

Q is a ratio of ratios, so anything scaling both books equally in a year, and
anything fixed within a book across the window, cancels.

## Finding 1 - the two-book level panel, 2007 to 2025

| year | regulated per 1,000 (n / stock) | non-regulated per 1,000 (n / stock) | spread |
|---|---|---|---:|
| 2007 | 145.54 (14,502 / 99,644) | 77.79 (13,407 / 172,346) | 0.535 |
| 2008 | 191.22 (30,803 / 161,088) | 94.51 (16,143 / 170,809) | 0.494 |
| 2009 | 169.78 (36,978 / 217,797) | 93.85 (15,985 / 170,320) | 0.553 |
| 2010 | 131.58 (27,163 / 206,443) | 74.02 (10,654 / 143,938) | 0.563 |
| 2011 | 139.67 (27,098 / 194,019) | 80.01 (10,625 / 132,791) | 0.573 |
| 2012 | 130.94 (23,709 / 181,074) | 91.03 (10,830 / 118,975) | 0.695 |
| 2013 | 115.42 (20,173 / 174,783) | 84.16 (9,142 / 108,630) | 0.729 |
| 2014 | 97.12 (14,254 / 146,760) | 83.95 (7,399 / 88,140) | 0.864 |
| 2015 | 56.28 (7,077 / 125,754) | 52.49 (4,050 / 77,151) | 0.933 |
| 2016 | 39.77 (5,874 / 147,695) | 55.12 (3,291 / 59,703) | 1.386 |
| 2017 | 36.46 (5,156 / 141,418) | 62.07 (3,297 / 53,116) | 1.702 |
| 2018 | 33.58 (4,620 / 137,601) | 62.76 (2,973 / 47,368) | 1.869 |
| 2019 | 39.64 (5,271 / 132,964) | 80.66 (3,555 / 44,073) | 2.035 |
| 2020 | 11.28 (1,459 / 129,331) | 32.92 (1,376 / 41,793) | 2.919 |
| 2021 | 10.53 (1,309 / 124,260) | 35.04 (1,321 / 37,703) | 3.326 |
| 2022 | 26.96 (3,168 / 117,525) | 67.24 (2,224 / 33,074) | 2.495 |
| 2023 | 21.80 (2,946 / 135,139) | 77.77 (2,901 / 37,302) | 3.568 |
| 2024 | 25.58 (3,758 / 146,895) | 108.53 (4,451 / 41,012) | 4.242 |
| 2025 | 36.39 (4,940 / 135,746) | 114.59 (4,478 / 39,077) | 3.149 |

Cut: sheet 1.7, item 29, item 5 denominator, four-quarter mean.

The ordering REVERSES in 2016. From 2007 to 2015 the regulated book converted
arrears into possession faster than the non-regulated book; from 2016 it
converts more slowly, and the gap reaches 4.242 in 2024 (bootstrap 4.069 to
4.427). This is a divergence in trajectory, not a standing gap, and reporting
the 2024 level gap alone would misdescribe it.

Composition of the two books over the same window: the non-regulated share of
combined arrears cases fell from 0.439 (2009) to 0.218 (2024) while its share
of combined possessions rose from 0.302 to 0.542. Between 2009 and 2024 its
arrears stock fell 76 per cent against the regulated book's 33 per cent.

## Finding 2 (the headline) - the compression ratio, sixteen years

| year | CF regulated | CF non-regulated | Q(Y) | 95% CI |
|---|---:|---:|---:|---|
| 2010 | 1.290 | 1.268 | 1.018 | 0.985 to 1.049 |
| 2011 | 1.216 | 1.173 | 1.036 | 1.005 to 1.069 |
| 2012 | 1.297 | 1.031 | 1.258 | 1.219 to 1.297 |
| 2013 | 1.471 | 1.115 | 1.319 | 1.276 to 1.363 |
| 2014 | 1.748 | 1.118 | 1.564 | 1.511 to 1.621 |
| 2015 | 3.017 | 1.788 | 1.687 | 1.614 to 1.763 |
| 2016 | 4.269 | 1.703 | 2.507 | 2.387 to 2.630 |
| 2017 | 4.657 | 1.512 | 3.080 | 2.935 to 3.232 |
| 2018 | 5.057 | 1.495 | 3.382 | 3.215 to 3.559 |
| 2019 | 4.283 | 1.164 | 3.681 | 3.511 to 3.862 |
| 2020 | 15.050 | 2.851 | 5.280 | 4.884 to 5.741 |
| 2021 | 16.117 | 2.679 | 6.017 | 5.547 to 6.529 |
| 2022 | 6.298 | 1.396 | 4.513 | 4.240 to 4.788 |
| 2023 | 7.788 | 1.207 | 6.454 | 6.118 to 6.828 |
| 2024 | 6.637 | 0.865 | 7.674 | 7.313 to 8.059 |
| 2025 | 4.665 | 0.819 | 5.697 | 5.445 to 5.968 |

Cut printed beside every row in `results/within_perimeter.json`: sheet 1.7,
item 29, item 5 denominator, four-quarter mean, no schedule, f=0.00, no
product-mix adjustment.

Range 1.018 (2010) to 7.674 (2024), median 3.231. The interval excludes 1 in
15 of 16 years (the exception is 2010) and Q is at or above the ADVERSARY's
substantiality floor of 1.5 in 12 of 16. Q rises in 13 of the 15 year-on-year
steps; the two falls are 2022 and 2025.

The decomposition matters more than the ratio. By 2024 the regulated book's
possession rate per arrears case had fallen 6.637-fold since 2009. The
non-regulated book's had NOT fallen: CF is 0.865 in 2024 and 0.819 in 2025,
that is its 2025 rate is 22 per cent ABOVE its 2009 rate. The compression is a
trend in one book and its absence in the other, not a shared trend of which one
book got more.

## Finding 3 - the least favourable cut over a DERIVED candidate space

Protocol v2: candidate sets are derived, not listed. The space is enumerated by
parsing the pipeline sources with `ast` (`12_within_perimeter.py:135`): module
constants, literal for-loop iterables, keyword arguments at call sites and
function-argument defaults. Eight dimensions discovered:

| dimension | levels | discovered from |
|---|---:|---|
| instrument | 3 | `book_panel(sheet=)` default plus the step-6 loop: 1.7, 1.4, 1.6 |
| possession numerator | 2 | items whose verified label names a possession flow: 29, 30 |
| denominator base | 4 | item 5; sum of bands 21 to 25; item 35; deepest band alone (`deep_only`) |
| denominator convention | 6 | `QUARTER_CONV` in `10_perimeter_panel.py` |
| severity schedule | 4 | none; NNLS-fitted; the two `FIXED_SCHEDULES` entries |
| reference distribution | 2 | the two `standard=` arguments at the compression call sites |
| geographic reallocation | 4 | the literal `for f in [0.0, 0.05, 0.10, 0.15]` |
| product-mix multiplier | 3 | the `btl_rate_mult=` literals 1.0 and 3.0, plus unadjusted |

Naive product excluding the year: 13,824. Admissible non-year cells: 6,720
(the product-mix dimension varies on the pooled instrument only, as the
pipeline varies it, and the reference distribution is inert without a
schedule). With 16 comparison years: 107,520 cells. Anti-truncation guard (at
least 24 non-year cells) passes.

| year | min Q | 95% CI | median over cells | winning cut |
|---|---:|---|---:|---|
| 2010 | 0.633 | 0.601 to 0.667 | 1.122 | 1.6 / 29 / item 35 / prevQ4 / 1:2:4:8:16 / reg2009 / f=0.00 / none |
| 2011 | 0.576 | 0.544 to 0.611 | 1.197 | 1.6 / 29 / bands / Q3 / 1:2:4:8:16 / reg2009 / f=0.00 / none |
| 2012 | 0.693 | 0.639 to 0.750 | 1.407 | 1.6 / 29 / deepest band / Q4 / 1:2:4:8:16 / reg2009 / f=0.00 / none |
| 2013 | 0.591 | 0.542 to 0.645 | 1.530 | 1.6 / 29 / deepest band / Q3 / 1:2:4:8:16 / reg2009 / f=0.00 / none |
| 2014 | 0.630 | 0.573 to 0.694 | 1.745 | 1.6 / 29 / deepest band / Q1 / 1:2:4:8:16 / reg2009 / f=0.00 / none |
| 2015 | 0.401 | 0.360 to 0.448 | 1.928 | 1.6 / 29 / deepest band / Q4 / 1:2:4:8:16 / reg2009 / f=0.00 / none |
| 2016 | 0.297 | 0.262 to 0.339 | 2.988 | 1.6 / 29 / deepest band / prevQ4 / 1:2:4:8:16 / non2009 / f=0.00 / none |
| 2017 | 0.694 | 0.617 to 0.774 | 3.912 | 1.6 / 29 / item 35 / Q4 / fitted / reg2009 / f=0.00 / none |
| 2018 | 0.576 | 0.513 to 0.647 | 4.340 | 1.6 / 29 / item 35 / Q2 / fitted / reg2009 / f=0.00 / none |
| 2019 | 0.973 | 0.888 to 1.066 | 4.741 | 1.6 / 29 / item 35 / Q4 / fitted / reg2009 / f=0.15 / none |
| 2020 | 1.046 | 0.889 to 1.239 | 6.370 | 1.6 / 29 / item 35 / Q2 / fitted / reg2009 / f=0.15 / none |
| 2021 | 1.224 | 1.051 to 1.422 | 8.076 | 1.6 / 29 / item 35 / Q4 / fitted / reg2009 / f=0.15 / none |
| 2022 | 1.392 | 1.239 to 1.573 | 5.973 | 1.6 / 29 / item 35 / Q2 / fitted / non2009 / f=0.15 / none |
| 2023 | 1.650 | 1.544 to 1.760 | 8.149 | 1.7 / 30 / item 5 / Q4 / fitted / reg2009 / f=0.15 / k=3 |
| 2024 | 2.512 | 2.363 to 2.661 | 10.090 | 1.7 / 30 / item 5 / Q4 / fitted / reg2009 / f=0.15 / k=3 |
| 2025 | 1.647 | 1.526 to 1.797 | 8.699 | 1.6 / 29 / item 5 / Q2 / fitted / non2009 / f=0.15 / none |

The claim is stated at this boundary and not at a flattering scope:

- In the three comparison years the ADVERSARY registered, 2023 to 2025, the
  least-favourable cell of 6,720 gives 1.650, 2.512 and 1.647, every interval
  excludes 1, and 100 per cent of cells in each of those years are at or above
  1.5.
- Over the whole sixteen-year panel it does NOT hold: min Q falls below 1.5 in
  13 of 16 years and below 1.0 in 10, and the least favourable cell over
  everything is 0.297 (2016).
- The pre-2019 winning cells all use the securitised instrument together with
  either the deepest-band or the loan-book denominator. No cell is excluded.
  They are published definitions applied to published data.

## Finding 4 - the registered specification battery

| specification | 2023 | 2024 | 2025 |
|---|---|---|---|
| base | 6.454 [6.118, 6.828] | 7.674 [7.313, 8.059] | 5.697 [5.445, 5.968] |
| severity standardised, fitted, reg2009 standard | 4.281 [4.058, 4.529] | 5.600 [5.336, 5.880] | 4.148 [3.965, 4.346] |
| severity standardised, fitted, non2009 standard | 4.281 [4.058, 4.529] | 5.600 [5.336, 5.880] | 4.148 [3.965, 4.346] |
| severity standardised, geometric 1:2:4:8:16 | 12.960 [12.286, 13.711] | 14.654 [13.963, 15.388] | 10.836 [10.358, 11.352] |
| severity standardised, band midpoints | 10.226 [9.695, 10.818] | 11.672 [11.122, 12.257] | 8.648 [8.266, 9.060] |
| product mix, BTL rate = owner-occupier | 6.454 [6.118, 6.828] | 7.674 [7.313, 8.059] | 5.697 [5.445, 5.968] |
| product mix, BTL rate = 3x owner-occupier | 3.957 [3.751, 4.186] | 4.673 [4.453, 4.907] | 3.450 [3.298, 3.614] |
| geographic bound f = 0.05 | 6.078 [5.751, 6.451] | 7.169 [6.836, 7.551] | 5.388 [5.143, 5.659] |
| geographic bound f = 0.10 | 5.774 [5.462, 6.100] | 6.759 [6.441, 7.107] | 5.137 [4.917, 5.371] |
| geographic bound f = 0.15 | 5.521 [5.212, 5.859] | 6.419 [6.117, 6.743] | 4.929 [4.707, 5.165] |
| numerator item 30 (possession sales) | 5.060 [4.731, 5.390] | 6.613 [6.229, 7.038] | 5.872 [5.551, 6.211] |
| denominator item 35 (whole loan book) | 6.249 [5.930, 6.603] | 8.028 [7.669, 8.432] | 6.603 [6.313, 6.901] |
| denominator excluding in-possession | 6.831 [6.470, 7.228] | 8.340 [7.948, 8.769] | 6.361 [6.072, 6.660] |
| denominator deepest band only | 34.168 [32.177, 36.459] | 39.440 [37.270, 41.760] | 29.524 [28.052, 31.099] |
| instrument 1.4 (unsecuritised) | 5.737 [5.326, 6.168] | 6.432 [6.043, 6.849] | 6.879 [6.495, 7.293] |
| instrument 1.6 (securitised) | 8.147 [7.356, 9.020] | 9.759 [8.996, 10.635] | 3.994 [3.683, 4.328] |
| convention Q4 | 5.561 [5.272, 5.891] | 7.267 [6.919, 7.642] | 5.428 [5.185, 5.679] |
| convention Q1 | 7.471 [7.082, 7.895] | 8.249 [7.865, 8.673] | 6.076 [5.797, 6.359] |
| convention Q2 | 7.064 [6.694, 7.472] | 7.825 [7.462, 8.219] | 5.769 [5.515, 6.037] |
| convention Q3 | 5.987 [5.678, 6.340] | 7.347 [7.017, 7.732] | 5.508 [5.260, 5.770] |
| convention prevQ4 | 7.892 [7.473, 8.341] | 8.696 [8.288, 9.143] | 7.231 [6.901, 7.569] |

Pre-boundary basis (2009 against 2014 and 2015, no quarter from 2016Q2 on):
1.564 [1.511, 1.621] and 1.687 [1.614, 1.763]. Both above 1.5, both excluding
1: the divergence was already open before the perimeter moved.

2016Q2 level break in log possessions per arrears case against a linear trend:

| instrument | regulated | non-regulated |
|---|---|---|
| 1.7 | -0.978 [-1.447, -0.508] | -0.487 [-0.836, -0.138] |
| 1.4 | -0.978 [-1.467, -0.489] | -0.593 [-0.929, -0.258] |
| 1.6 | -1.084 [-1.526, -0.641] | -0.131 [-0.586, +0.325] |

Registered falsification clauses, read mechanically:

- Interval covers 1.0 in 0 of 3 comparison years under severity
  standardisation (either standard), under the product-mix equal-rate
  specification, and at f = 0.10. NOT TRIGGERED.
- Q below 1.5 in 0 of 3 comparison years under severity standardisation
  (minimum 4.148). NOT TRIGGERED.
- The 2016Q2 clause required the non-regulated break above 0.35 in absolute
  value WHILE the regulated break was below 0.15. The regulated break is
  -0.978 and the non-regulated -0.487: the break is TWICE AS LARGE in the
  regulated book, the opposite of the pattern the attack was written to catch.
  NOT TRIGGERED.
- WEAKENED clause on the securitised instrument: 1.6 differs from 1.7 by
  factors of 1.262, 1.272 and 1.426, inside the registered factor of 2. NOT
  TRIGGERED.

Verdict SURVIVES.

Two properties of the estimator, reported rather than repaired:

- The reference distribution cancels EXACTLY, because the standardisation
  enters Q as a ratio of ratios, so the 2009 regulated and 2009 non-regulated
  standards give identical Q by construction. Only the assumed band schedule
  matters, which is why three are reported.
- The NNLS-fitted common schedule is economically perverse: on 38 book-years it
  loads 326.30 per 1,000 on the 1.5 to 2.5 per cent band, 47.19 on the 2.5 to
  5.0 per cent band and ZERO on the three deepest bands. That is evidence
  against the common-schedule null the standardisation assumes.

Positive control (required before the result is admissible). Synthetic two-book
quarterly panel 2007Q1 to 2025Q4, true Q = 1 by construction, non-regulated
deepest-band share falling 0.40 to 0.12 and 20 per cent of its accounts
reclassified into the regulated book at 2016Q2. A5 run unchanged returns
OVERTURNED on both criteria: severity-standardised Q covers 1.0 in 3 of 3 years
(1.053, 1.001, 0.938) and the 2016Q2 break is -0.711 non-regulated against
+0.143 regulated. Unstandardised Q on the control is 0.148 to 0.189.

Registered SECOND control FAILED, and is reported as a failed prediction.
Restricting both books to the deepest published band was predicted to move Q
toward 1 by at least 25 per cent of the log distance. It moves Q AWAY from 1
by 0.894, 0.803 and 0.946 of that distance. The severity standardisation closes
only 0.220, 0.155 and 0.182 of it. The prediction about the direction of
the composition confound was wrong; the primary control fires, so A5 is
admissible.

## Finding 5 - what does NOT survive: the level contrast

Applying the same least-favourable rule to the LEVEL spread (non-regulated rate
over regulated rate in the same year) over the same 6,720 cells:

| year | min spread | 95% CI | winning cut |
|---|---:|---|---|
| 2010 | 0.034 | 0.033 to 0.035 | 1.7 / 30 / deepest band / prevQ4 / 1:2:4:8:16 / reg2009 / f=0.00 / k=3 / 2010 |
| 2011 | 0.039 | 0.038 to 0.040 | 1.7 / 29 / deepest band / prevQ4 / 1:2:4:8:16 / reg2009 / f=0.00 / k=3 / 2011 |
| 2012 | 0.048 | 0.047 to 0.050 | 1.7 / 30 / deepest band / Q2 / 1:2:4:8:16 / non2009 / f=0.00 / k=3 / 2012 |
| 2013 | 0.050 | 0.049 to 0.052 | 1.7 / 29 / deepest band / Q1 / 1:2:4:8:16 / non2009 / f=0.00 / k=3 / 2013 |
| 2014 | 0.058 | 0.056 to 0.060 | 1.7 / 30 / deepest band / Q1 / 1:2:4:8:16 / non2009 / f=0.00 / k=3 / 2014 |
| 2015 | 0.048 | 0.044 to 0.053 | 1.6 / 29 / deepest band / Q4 / 1:2:4:8:16 / non2009 / f=0.00 / none / 2015 |
| 2016 | 0.038 | 0.034 to 0.042 | 1.6 / 29 / deepest band / prevQ4 / 1:2:4:8:16 / reg2009 / f=0.00 / none / 2016 |
| 2017 | 0.354 | 0.339 to 0.371 | 1.7 / 30 / deepest band / prevQ4 / 1:2:4:8:16 / non2009 / f=0.00 / k=3 / 2017 |
| 2018 | 0.351 | 0.334 to 0.368 | 1.7 / 30 / deepest band / prevQ4 / 1:2:4:8:16 / non2009 / f=0.00 / k=3 / 2018 |
| 2019 | 0.473 | 0.452 to 0.495 | 1.7 / 30 / deepest band / prevQ4 / 1:2:4:8:16 / reg2009 / f=0.00 / k=3 / 2019 |
| 2020 | 0.602 | 0.569 to 0.635 | 1.7 / 30 / deepest band / Q1 / 1:2:4:8:16 / reg2009 / f=0.00 / k=3 / 2020 |
| 2021 | 0.818 | 0.755 to 0.882 | 1.7 / 29 / deepest band / prevQ4 / 1:2:4:8:16 / reg2009 / f=0.00 / k=3 / 2021 |
| 2022 | 0.602 | 0.561 to 0.645 | 1.7 / 30 / deepest band / prevQ4 / 1:2:4:8:16 / reg2009 / f=0.00 / k=3 / 2022 |
| 2023 | 0.744 | 0.699 to 0.789 | 1.7 / 30 / deepest band / prevQ4 / 1:2:4:8:16 / non2009 / f=0.00 / k=3 / 2023 |
| 2024 | 0.961 | 0.910 to 1.015 | 1.7 / 30 / item 5 / prevQ4 / fitted / reg2009 / f=0.00 / k=3 / 2024 |
| 2025 | 0.954 | 0.905 to 1.003 | 1.7 / 30 / item 5 / Q1 / fitted / reg2009 / f=0.00 / k=3 / 2025 |

The minimum is below 1.0 in ALL 16 years. The 4.242 level spread of Finding 1
can be driven to 0.961 in 2024 and to 0.034 in 2010. The paper therefore does
NOT claim that the non-regulated book dispossesses more per arrears case; it
claims that its conversion of arrears into possession did not fall while the
regulated book's fell six to seven-fold, which is what survives.

The asymmetry is structural. The level spread compares two books at one date,
so any reweighting between them moves it directly. Q is a ratio of ratios, so
only an adjustment that changes DIFFERENTLY in the two books over time can
move it.

## Finding 6 (secondary, WEAKENED) - procedural friction without conduct regulation

Purpose: to separate "any friction between arrears and sale compresses the
level" from "a conduct perimeter compresses the level". Judicial foreclosure is
procedural friction with no conduct-regulation content.

Freddie loan-level sample, panel end 202509. 181,514 severity entrants;
145,112 with at least 60 months of follow-up. A4 verdict: WEAKENED.

WHAT SURVIVED, and is used:

- Follow-up-equalised judicial over non-judicial median months from severity
  entry to forced sale within 60 months: 1.33 to 2.25 in every entry year 2000
  to 2019; below the registered 1.25 threshold only in the 2020 cohort, 1 of 22
  years, under all four assignments of the five contested states.
- Pooled duration ratio 1.727. Leave-one-state-out over the 13 states above 5
  per cent of severity entries: largest movement 10.5 per cent (Florida),
  inside the registered 25 per cent.
- Permutation control, 1,000 draws, SEED=0: observed 1.727 outside the null
  interval [0.750, 1.417], p = 0.000.

WHAT DID NOT SURVIVE, and is DROPPED:

- The level difference in P(forced sale within 60 months of entry). Its sign
  flips between the two competing-risk extremes in 5 to 6 of 22 entry years
  depending on classification; its absolute value exceeds 10 percentage points
  in 7 to 9 of them; and the pooled difference of -9.66 points lies INSIDE the
  permutation null interval [-10.45, +11.62] with p = 0.083. A contrast a
  random relabelling of states reproduces is not evidence. No level statement
  is made from this arm.

Limits stated rather than buried: different estimand from the main arm (cohort
duration against period rate, so no number crosses between them); inference at
loan level while judicial status varies at state level; and the arm is
WEAKENED by its own adjudication.

## Finding 7 - what could not be identified

The cross-country comparison is withdrawn. The reason, without restating any of
its numbers:

- A1 replaced the stock denominator with an identically constructed entry-flow
  denominator and recomputed on entry cohorts. The registered cohort statistic
  fell below the registered threshold in 9 of 12 covered entry years (75.0 per
  cent, above the registered 50 per cent ceiling), and the flow-matched ratio
  inverted relative to the stock-based one in 6 of 16 years. OVERTURNED.
- A2 enumerated the published definitional choices on both sides (583,200
  non-year cells, derived programmatically). The min-over-grid ratio fell below
  the registered substantiality threshold in 15 of 16 years (93.8 per cent) and
  reversed the ordering of the two countries, at counts above 30 events on both
  sides, in 14 years. OVERTURNED.
- A3 compared between-country dispersion with the dispersion produced inside
  each country by defensible measurement choices alone. The statistic was below
  1.0 in 15 of 15 covered years, pooled 0.516, and the permutation p-value
  against random reassignment of country labels was 1.000, meaning the observed
  between-country signal is SMALLER than under random relabelling. OVERTURNED.

Reading: on published aggregates with incompatible severity units bridged by a
crosswalk, the comparison is not identified. Instrument noise exceeds
institutional signal. That is a result about the design, and it is why this
paper is a within-country paper.

## Mechanical fixes recorded

(a) THE LEAST-FAVOURABLE CUT NOW USES A DERIVED CANDIDATE SPACE. The previous
draft's space of 164 cuts was hand-written and omitted dimensions the pipeline
varies, including the possession-sales numerator, the loan-book denominator and
the severity schedule. The new space is parsed out of the sources
(`12_within_perimeter.py:135`) and has 6,720 non-year cells. Those omitted
dimensions are exactly the ones that produce the least-favourable value in the
pre-2019 years, so the omission was not harmless. The winning cut is printed
beside every reported number, in the tables above and in
`results/within_perimeter.json`.

(b) WITHDRAWAL IS EXECUTED REPOSITORY-WIDE AND CHECKED.
`13_withdrawal_sweep.py` harvests the withdrawn claims' distinctive numbers
from the artefacts that computed them, rather than from a typed list, adds a
register of distinctive phrases, and greps every markdown, Python, text, CSV,
JSON and Word file in the workspace. Surfaces are classified. CLAIM-BEARING
surfaces (this file, `manuscript/MANUSCRIPT.md`,
`manuscript/response-to-reviewers.md`, `code/9v_visual_abstract.py`,
`references/VERIFICATION.md`) must carry no withdrawn number and no hard
phrase, and the sweep exits non-zero if they do. AUDIT-TRAIL surfaces (the
attack register, the run logs, the withdrawn pipeline's scripts and JSON) are
expected to carry them and are counted, not cleaned, because they are the
record. `figures/visual_abstract.png` was regenerated from
`code/9v_visual_abstract.py`, which was rewritten to read only
`results/within_perimeter.json`; the figure previously carried four withdrawn
claims (the cross-country point estimate, the quoted floor, the Irish funnel
stages and the withdrawn severity-matching cells) and now carries none.

ONE ARTEFACT IS KNOWINGLY STALE. `manuscript/UK37.docx` was NOT regenerated at
this revision, by instruction. It still contains the withdrawn cross-country
claim. The sweep reports it under `stale_by_instruction`. It should not be
circulated, and it must be regenerated from the current
`manuscript/MANUSCRIPT.md` before any submission.

(c) METHODS NOW MATCH THE CODE. `14_methods_code_check.py` resolves each of 17
statistics named in the manuscript's Method section to exactly one line of
source by regular expression, so the map cannot go stale silently. Two carried
corrections, both in the United States arm:

1. SEVERITY ENTRY (window). Methods said the duration runs from the month the
   loan reaches 180 days past due. The code runs it from `default_period`,
   which the shared builder defines as the FIRST CREDIT-EVENT month, the
   earlier of the first month at CLDS >= 6 and the first month carrying a
   zero-balance code in {02, 03, 09}
   (`_shared-credit-data/code/gse_freddie.py:495`). On the ever-D180
   restriction used here it is at or before the D180 month, so the window opens
   at or before the stated point. Methods corrected.
2. THE LOWER COMPLETION QUANTILE (estimator). Methods named the 40th percentile
   of time to completion as the estimand. The code applies a data-adaptive rule
   that takes the HIGHEST candidate quantile reached in both arms from
   `FALLBACK_Q_CANDIDATES = [0.40, 0.25]` (`code/09_us_km.py:52`). This draft
   does not report that quantile at all, and Methods records the selection rule
   rather than the realised value.

## Claims withdrawn at this rebuild

1. The entire England and Wales against Ireland matched-severity comparison, at
   every perimeter pairing, in every year, at every convention and at every
   matched-severity cell. Withdrawn: A1, A2 and A3 all returned OVERTURNED.
2. The least-favourable-cut statements attached to that comparison, at every
   scope. Withdrawn with it, and in any case computed over a hand-written
   candidate space.
3. The composition-null bound that tested it, and its per-year verdicts.
   Withdrawn: it bounded the withdrawn ratio, so with the ratio withdrawn it
   has no claim to bound.
4. The Irish funnel-stage description (proceedings, orders and completions per
   1,000 accounts). Withdrawn: it existed to interpret the withdrawn gap.
   Ireland now appears only as a comparison that could not be identified.
5. The Irish court-list, orders-granted and repossession-reconciliation
   findings, and the Spanish flows panel. Withdrawn: all were support for the
   withdrawn arm and none bears on the within-country claim.
6. The whole-Enterprise FHFA benchmark. Withdrawn: it existed to locate the
   withdrawn cross-country comparison against a United States population.
7. The United States LEVEL contrast (the difference in eventual probability of
   forced sale). Withdrawn: A4 found the sign flips between competing-risk
   extremes in a quarter of entry years and the pooled difference is inside the
   permutation null (p = 0.083).
8. The 40th-percentile time-to-completion statistic. Withdrawn as a
   Methods-versus-code mismatch: the code selects the quantile adaptively.
9. The description of the United States duration as running from 180-day entry.
   Corrected to the first credit-event month, per the shared builder.
10. The claim that the previous draft's least-favourable cut was computed over
    the space the pipeline varies. Withdrawn: it was hand-written and omitted
    at least three dimensions the pipeline varies.

## What survives

- Between 2009 and 2024 the FCA-regulated book's possession rate per arrears
  case fell 6.637-fold, from 169.78 to 25.58 per 1,000, while the non-regulated
  book's did not fall, moving from 93.85 to 108.53 per 1,000. Q(2024) = 7.674
  [7.313, 8.059].
- Run on every year the return covers, Q rises from 1.018 (2010) to 7.674
  (2024), excludes 1 in 15 of 16 years and reaches 1.5 in 12.
- It survives severity standardisation under three schedules, a product-mix
  bound at three times the buy-to-let possession rate, a geographic
  reallocation of up to 15 per cent, both securitisation instruments, all six
  denominator conventions, both possession numerators and all four denominator
  bases.
- The 2016 regulatory-boundary move does not explain it: the estimated break is
  twice as large in the regulated book, and the pre-boundary basis already
  gives 1.564 and 1.687 with intervals excluding 1.
- Over 6,720 derived definitional cells the least-favourable cell in the
  registered comparison window is 1.647.
- What does NOT survive is the level contrast between the two books, which can
  be pushed below 1 in every year of the panel, and the cross-country
  comparison, which three registered attacks overturned.

## Provenance, caveats and known limits

- The return is a United Kingdom book. A common jurisdictional scope error
  cancels in Q; a differential one does not, and the f-bound is a one-sided
  adversarial stand-in for it, not an elimination.
- Band counts are reconstructed, not published: the band rows are percentages
  of the loan book and the counts are percentage times item 35
  (`v2common.py:240`), which is why denominators carry fractional values.
- The severity standardisation is NOT a direct standardisation. The return does
  not publish possessions by band, so band-specific intensities are not
  identified; the adjustment is multiplicative under an assumed common
  schedule, and the fitted schedule is perverse.
- The buy-to-let share used in the product-mix bound is a share of BALANCES
  (table 1.33, regulated item 16, non-regulated item 13, component rows are
  percentages of the book), not of arrears cases, which the return does not
  publish.
- The base year 2009 was fixed by the ADVERSARY before any result was seen. No
  base-year sensitivity is reported, and adding one would be a post-hoc
  dimension the register does not contain.
- 2020 and 2021 carry the least information in the panel, because a moratorium
  applied to both books.
- The comparison is descriptive. No causal identification of conduct
  regulation's effect is claimed, and the dates named against the panel are a
  reading of the timing.
- The United States arm is a sample, is inferred at loan level while judicial
  status varies at state level, and is WEAKENED by its own adjudication.
- Five of the manuscript's 25 references are marked UNVERIFIED in
  `references/verified.csv`, and the March 2016 boundary instrument is stated
  from the return's structure and the conduct sourcebook rather than from an
  independently verified citation.
