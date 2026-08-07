# UK-17 (CR-2) RESULTS: the price of a fresh start

G2 stage. Every number below is computed by the numbered scripts in `code/` from the
open Insolvency Service and MHCLG files manifested in `data/raw/DATA-MANIFEST.md`,
and written to `results/*.json`. SEED = 0 throughout; the four analysis scripts
reproduce byte-identical JSON on re-run (verified).

Pipeline: `code/01_build_panel.py` (ingest and panel build) ->
`code/02_headline.py` (name and compute the abstract-carrying statistic) ->
`code/03_attack.py` (the G2 attack, run before any construction defence) ->
`code/04_supporting.py` (supporting findings) ->
`code/9x_redteam_fixes.py` (corrections forced by adversarial verification).
Shared estimator in `code/common.py`.
Machine-readable: `results/build_panel.json`, `results/headline.json`,
`results/attack.json`, `results/supporting.json`, `results/redteam_fixes.json`.

READ THE RED-TEAM CORRECTIONS SECTION AT THE END OF THIS FILE BEFORE QUOTING
ANYTHING FROM FINDING 2 OR FINDING 8. An adversarial verification pass found three
material errors, all reproduced on re-running this pipeline. Finding 8's headline
claim is withdrawn in full; Finding 2's admissibility rule is demoted to a post hoc
diagnostic; Finding 2's robustness envelope is restated in two dimensions. The
corrected numbers are in `results/redteam_fixes.json` and are the ones the
manuscript uses.

Estimator, used identically everywhere: quasi-Poisson interrupted time series on
monthly counts, log link, linear trend, eleven month indicators, a log
working-days term, dated step indicators for the three earlier reforms (June 2021
criteria widening, February 2023 DRO hubs, October 2023 debt-packager referral
ban) and an indicator for March 2024, the month between announcement and
implementation. HAC covariance at six lags. Fitted on pre-treatment months only,
with 2020-03 to 2021-05 dropped, then projected forward. Intervals are a seeded
4,000-draw bootstrap combining a parameter draw from the HAC covariance with
gamma-Poisson overdispersion at the fitted Pearson dispersion.

Treatment dates are taken from the publication's own note 2: the GBP90 DRO
administration fee was abolished on 6 April 2024 following an announcement on
6 March 2024, and in June 2024 the debt threshold rose from GBP30,000 to
GBP50,000 and the exempt vehicle value from GBP2,000 to GBP4,000.

---

## Finding 0 (the G2 result that came first) - the statistic we named is not identified

The statistic named to carry the abstract was the net-entry share of the surge:
the fraction of the excess debt relief orders in the twelve months from April 2024
that is net new entry into statutory debt relief rather than switching out of
own-petition bankruptcy or an IVA. It was computed before anything else. It does
not survive its own standard error.

| series, 12 months from 2024-04 | actual | counterfactual | excess | 95% interval | dispersion |
|---|---:|---:|---:|---|---:|
| debt relief orders | 45,925 | 36,834 | +9,091 | [+7,416, +10,864] | 12.6 |
| own-petition bankruptcies | 5,473 | 6,816 | -1,343 | [-1,772, -912] | 5.3 |
| IVAs | 65,587 | 71,851 | -6,264 | [-16,515, +2,862] | 147.9 |
| all three, debtor-initiated | 116,985 | 115,824 | +1,161 | [-7,986, +9,942] | 89.9 |

Net-entry share = 12.8 per cent, 95 per cent interval -89.1 to +111.1 per cent.
The interval spans everything. The cause is the monthly IVA registration series,
whose Pearson dispersion is 147.9 and whose 95 per cent interval on the twelve-month
excess is 19,377 orders wide, more than twice the entire DRO excess it is supposed
to offset. The minimum detectable IVA offset at 95 per cent is 9,628 orders against
a DRO excess of 9,091, so "all substitution" and "all net entry" are observationally
equivalent on this margin.

The point estimate is also not stable. Under the interrupted time series it is
12.8 per cent; under a flat pre-period mean, or a seasonal-naive prior-year
counterfactual, it is 118.6 per cent, because those counterfactuals put the IVA
excess at +3,109 rather than -6,264.

The cross-section does not rescue it either (Finding 5): across 294 local
authorities the reform-year slope of the change in IVAs on the change in DROs is
+0.202 while the placebo-year slope is -0.200, so the cross-sectional relationship
is not stable enough to identify a share.

Reported, not repaired. The decomposition of the surge into substitution and net
entry is beyond what the published monthly series can support, and the paper must
say so rather than quote 12.8 per cent. What the cross-section does establish is a
one-sided bound, and that is Finding 5.

---

## Finding 1 (headline, surviving) - abolishing a GBP90 fee raised take-up by a quarter

The identified component, and the statistic the abstract can carry:

Abolishing the GBP90 debt relief order fee on 6 April 2024 produced 9,091 extra
debt relief orders in England and Wales in the following twelve months
(95 per cent interval 7,409 to 10,864, the wider envelope across the 2,000- and
4,000-draw runs of the identical specification; the 4,000-draw run alone gives
7,416 to 10,864), which is 24.7 per cent above the counterfactual (19.24 to 30.99
per cent), or 758 extra orders per month. That is the primary specification only;
Finding 2 and the red-team corrections report what it does under ten alternatives,
and the answer is that it moves a great deal.

The raw twelve-month change was larger, from 32,902 to 45,925, or +39.6 per cent.
The interrupted time series attributes 3,932 of that 13,023-order increase to
pre-existing trend and seasonal structure and 9,091 to the reform.

In the full-sample dated-step model, which estimates all five reforms jointly on
2015-01 to 2026-06, the fee step is +29.7 per cent (95 per cent interval +24.2 to
+35.5, z = 11.80). The other dated steps in the same model: February 2023 DRO hubs
+27.3 per cent (z = 6.92), October 2023 debt-packager referral ban +13.0 per cent
(z = 4.58), June 2021 criteria widening -22.8 per cent (z = -6.30, the COVID-exit
period, which the model dates as a step but which the dropped-COVID sample makes
hard to read), March 2024 announcement month -17.7 per cent (z = -6.21).

The effect is a level shift, not a pull-forward. Excess per month by post-window
length, primary specification:

| post window | months | excess | 95% interval | per month | per cent |
|---|---:|---:|---|---:|---:|
| 2024-04 to 2024-06 | 3 | 2,690 | [1,892, 3,438] | 897 | +29.9 |
| 2024-04 to 2024-09 | 6 | 5,874 | [4,625, 7,041] | 979 | +32.5 |
| 2024-04 to 2025-03 | 12 | 9,091 | [7,409, 10,837] | 758 | +24.7 |
| 2024-04 to 2025-09 | 18 | 14,445 | [11,830, 16,802] | 803 | +26.1 |
| 2024-04 to 2026-03 | 24 | 19,518 | [16,401, 22,608] | 813 | +26.1 |
| 2024-04 to 2026-06 | 27 | 21,707 | [18,334, 24,845] | 804 | +25.8 |

Twenty-seven months after the reform the excess is still 804 orders a month and
+25.8 per cent. An acceleration or timing story requires the excess to decay; it
does not. The acceleration component of RQ1's decomposition is therefore bounded
near zero over this horizon, and the surge is a permanent change in the level of
statutory debt relief.

---

## Finding 2 (the attack, part one) - pre-existing trend and seasonality: the sign survives, the magnitude does not

This is the confound most likely to destroy the headline, because DRO volumes were
already growing hard: calendar-year totals 24,221 (2022), 31,717 (2023, +30.9 per
cent), 43,249 (2024, +36.4 per cent), 46,939 (2025, +8.5 per cent). A reform-year
growth rate of +36.4 per cent against a prior-year rate of +30.9 per cent is not,
on its face, a treatment effect at all.

Counterfactual fit-window sweep, all ending 2024-03, all evaluated on the same
twelve-month post window:

| fit window starts | months | counterfactual | excess | 95% interval | per cent | flagged by the diagnostic |
|---|---:|---:|---:|---|---:|---|
| 2015-01 | 96 | 36,834 | 9,091 | [7,409, 10,837] | +24.7 | no |
| 2016-01 | 84 | 36,982 | 8,943 | [7,177, 10,718] | +24.2 | no |
| 2017-01 | 72 | 37,612 | 8,313 | [6,463, 10,144] | +22.1 | no |
| 2018-01 | 60 | 36,804 | 9,121 | [7,018, 11,148] | +24.8 | no |
| 2019-01 | 48 | 37,713 | 8,212 | [5,314, 10,805] | +21.8 | no |
| 2021-06 | 34 | 37,379 | 8,546 | [5,692, 11,205] | +22.9 | no |
| 2022-01 | 27 | 34,029 | 11,896 | [7,606, 15,937] | +35.0 | no |
| 2022-07 | 21 | 40,911 | 5,014 | [417, 9,516] | +12.3 | yes |
| 2023-01 | 15 | 43,320 | 2,605 | [-5,270, 9,084] | +6.0 | yes |

Across all nine specifications the point excess runs from 2,605 to 11,896, and
the shortest window cannot reject zero. That is the weakening, and it is real: a
counterfactual fitted only to the fifteen months to March 2024 extrapolates the
2023 recovery so steeply that it absorbs most of the step.

SUPERSEDED AS AN ENVELOPE (v2 envelope check, 2026-08-07). The one-at-a-time
range above is per-cell data, not a bound: the full product space derived from
the analysis code by the shared tool (attacks/ENVELOPE-CHECK.md,
results/envelope/product_space.json) holds 6,516 admissible cells, whose
twelve-month excess runs from -1,605,906 (2023-01 start, cubic, no seasonality,
working days on, announcement on, COVID drop, NSA, step 2023-10 only; a
converged fit the registered retention rule keeps) to +38,908 (2022-07 start,
cubic, two harmonics, SA series, working days off, step 2023-02). 1,844 cells
sit below 2,605 and 1,971 above 11,896, 58.5 per cent of the space is outside
the published range, 1,414 cells are non-positive, and the published minimum
2,605 comes from a cell the registered dof rule rejects (n_F 15 < 2p 20). The
median of the space is 9,259 with quartiles +1,230 and +12,753. The only
examined family with a strictly positive floor is long-window linear (start
2019-01 or earlier, trend order 1): [3,854, 20,297] over 1,920 cells, minimum
at 2019-01 with month dummies, no working-day term, steps 2021-06 and 2023-10,
maximum at 2018-01 on the SA series with COVID kept and step 2021-06. Long
windows alone reach -57,047 (2018-01 cubic, COVID kept) and linear alone
reaches -3,522 (2022-07, two harmonics, no steps). One-at-a-time trend orders
four and five, admissible under the condition-number rule but not code-named
levels, give 5,747 and 4,100; the model-free counterfactuals in 02 give 13,023.
The manuscript now reports the location (median 9,259) and the family-
conditional floor and no unconditional envelope.

CORRECTION (see Red-team corrections, M2 and M3). This sweep holds the trend
LINEAR throughout, so its range is the range attributable to the fit window alone.
Adding trend order as a second dimension moves the estimate almost as much: on the
same 96-month primary window a quadratic trend gives 7,687 [4,214, 10,819] and a
cubic 6,421 [408, 11,391]. The admissibility rule below is NOT pre-committed and
is no longer used to bound the estimate; it is reported as a post hoc diagnostic.
Projecting each specification to 2025-04 to 2026-06, against an observed 59,941
orders:

| fit window starts | projected 2025-04 to 2026-06 | implied later effect |
|---|---:|---:|
| 2015-01 | 47,325 | +12,616 |
| 2016-01 | 47,347 | +12,594 |
| 2017-01 | 49,319 | +10,622 |
| 2018-01 | 47,030 | +12,911 |
| 2019-01 | 49,891 | +10,050 |
| 2021-06 | 49,860 | +10,081 |
| 2022-01 | 39,755 | +20,186 |
| 2022-07 | 61,326 | -1,385 |
| 2023-01 | 69,715 | -9,774 |

The two specifications that weakened the headline are exactly the two that fail:
they project 61,326 and 69,715 orders for a fifteen-month window in which 59,941
actually occurred, implying that a price cut to zero reduced take-up. On the
linear-only sweep the seven unflagged specifications range 8,212 to 11,896 with a
lowest 95 per cent lower bound of 5,314. THAT ENVELOPE IS SUPERSEDED. Once trend
order enters, the unflagged one-at-a-time range is 6,421 to 11,896 with a lowest
lower bound of 408, and the flagging statistic correlates with the estimate it
screens at Spearman 0.983 and Pearson 0.996, so it can only ever delete low
estimates. See M2 and M3 below.

Placebo reform dates, same machinery, fake 6 April reform in each pre-treatment
year:

| placebo date | excess | 95 per cent interval | per cent |
|---|---:|---|---:|
| 2016-04 | -2,306 | [-3,618, -979] | -8.3 |
| 2017-04 | -515 | [-3,593, +2,201] | -2.0 |
| 2018-04 | +2,015 | [+523, +3,482] | +7.7 |
| 2019-04 | -1,079 | [-2,651, +532] | -3.8 |
| 2022-04 | +804 | [-1,319, +2,875] | +3.4 |
| 2023-04 | +3,390 | [+917, +5,896] | +11.5 |

Placebo mean +1.4 per cent, standard deviation 7.4; the true reform at +24.7 per
cent sits 3.12 placebo standard deviations above the mean and 13.2 percentage
points above the largest placebo. THREE of the six intervals exclude zero, not two:
2016-04 on the negative side, 2018-04 and 2023-04 on the positive. The realised
two-sided false-positive rate of this machinery on this series is therefore 3 of 6
against a nominal 5 per cent, and the positive false-positive rate is 2 of 6,
reaching +11.5 per cent. Two consequences: the headline should be read as roughly
13 percentage points of clear space rather than 24.7 points, and every nominal 95
per cent interval in this file should be read as an understatement of the true
uncertainty. The 2023-04 placebo is not a pure placebo: the February 2023 DRO hub
reform sits two months before it and is only partly absorbed.

Two further robustness passes leave the estimate alone. The Insolvency Service's
own X-13 seasonally adjusted DRO series, run through the same estimator without
month terms or the working-day term, gives 9,499 [7,766, 11,180], +26.1 per cent;
its raw twelve-month means move 2,766 to 3,824 per month, +38.2 per cent. Dropping
the working-day control gives 8,857 [7,064, 10,805], +23.9 per cent.

Verdict on attack one, restated a second time after the v2 envelope check: the
sign holds on the long-window linear family (floor 3,854 over 1,920 cells) and
the centre of the derived space sits at the headline (median 9,259, within 170
of 9,091); the design has NO unconditional envelope, since its own registered
rule retains cells from -1,605,906 to +38,908 and 1,414 non-positive cells. The
earlier restatement, "the point excess runs 2,605 to 11,896 across the eleven,
least favourable unflagged 6,421 with lower bound 408", is withdrawn as an
envelope and survives only as per-cell data in the tables above.

---

## Finding 3 (the attack, part two) - a contemporaneous distress shock: disfavoured, not decisively rejected (restated after v2 A4)

If cost-of-living distress rose in 2024, take-up of every debt-relief route would
have risen regardless of price. Three gateways the England and Wales fee abolition
did not touch say otherwise.

Breathing Space registrations are the natural first control: free before and
after, statutory, and entered through the same FCA-authorised debt adviser who
initiates a DRO. Annual totals 70,787 (2022), 88,390 (2023), 89,020 (2024), 89,130
(2025). Over the matched twelve-month windows, 89,352 before against 89,042 after,
a ratio of 0.997 (95 per cent interval 0.987 to 1.006). Over the same windows DROs
went 32,902 to 45,925, a ratio of 1.396. The RAW difference-in-differences of DROs
against Breathing Space is 1.401 (95 per cent interval 1.377 to 1.425), against a
minimum detectable ratio at 80 per cent power of 1.024.

RESTATED after v2 attack A4 (results/v2/a4.json). The earlier reading, that
demand for debt advice was flat while orders rose 40 per cent, is withdrawn as a
decisive-control claim. The 1.401 divides a raw DRO ratio that still contains
the pre-existing trend by a raw control ratio never asked about its own trend.
On the shared trend-adjusted estimator, with the Breathing Space fit window
chosen by the registered ramp test (9 of 23 starts pass, earliest 2021-06, 34
fitted months), the control's own counterfactual ratio is B = 0.826, and B lies
between 0.810 and 0.868 at all nine admissible windows, outside the registered
flatness band [0.893, 1.12] everywhere: Breathing Space ran about 17 per cent
short of its own trend (actual 89,042 against counterfactual 107,740), because
the raw flatness is saturation, not stability. The trend-adjusted DiD*, the DRO
counterfactual ratio 1.247 over B = 0.826, is 1.509 [1.402, 1.628] with a
minimum detectable ratio of 1.113: larger than the raw 1.401 and excluding
parity, but resting on a control that fails its own flatness test. The
differential survives; the decisiveness does not. Comparators on the same
estimator, for scale: Northern Ireland B = 2.090, DiD* = 0.597 [0.380, 0.871]
(a series at twice its own trend as it recovers from a historic low; reported
for scale, not inference); Scotland admits no quarterly fit window under the
ramp test at all.

Scotland, which has no DRO and whose nearest instrument is minimal-asset-process
bankruptcy, moved the other way over the same twelve months: MAP bankruptcies 1,410
to 1,310 (ratio 0.929, interval 0.86 to 1.00) and all individual insolvencies 8,082
to 7,403 (ratio 0.916, interval 0.89 to 0.95).

Northern Ireland runs the same instrument under a separate devolved regime that the
England and Wales reform does not reach. The result depends on the horizon:

| window | E&W | Northern Ireland | difference-in-differences | MDE at 80 per cent power |
|---|---|---|---|---:|
| fee-only 3 months | 7,209 to 11,683 (x1.621) | 55 to 41 (x0.745) | x2.174 [1.449, 3.261] | x1.79 |
| 6 months | 15,503 to 23,958 (x1.545) | 96 to 100 (x1.042) | x1.484 [1.120, 1.964] | x1.49 |
| 12 months | 32,902 to 45,925 (x1.396) | 166 to 227 (x1.367) | x1.021 [0.835, 1.248] | x1.33 |

Northern Ireland DROs fell 25 per cent in the clean fee-only quarter while England
and Wales rose 62 per cent, and the differential is significant at three and six
months. At twelve months Northern Ireland has caught up and the differential is
gone. Two readings are consistent with the data and this file cannot choose between
them: Northern Ireland may have made its own DRO changes later in 2024, which the
Insolvency Service publication does not document, or the twelve-month convergence
may be a common recovery from a historic low (Northern Ireland DROs fell from 515
in 2019 to 168 in 2023). The series is too small to arbitrate: 227 orders in the
post window give a minimum detectable differential of x1.33 at twelve months.

Verdict on attack two, restated after v2 A4: the demand-shock confound is
DISFAVOURED, not decisively rejected, and the earlier sentence "Breathing Space
and Scotland are decisive and both are large-sample" is withdrawn. No untreated
gateway shows anything like the DRO rise, the raw differentials are large where
the fee is the only change, and the trend-adjusted differential against the
sharpest control excludes parity (1.509 [1.402, 1.628]); but none of the three
comparators certifies its own flatness under the shared estimator, so none can
do the decisive job the earlier draft assigned. The Northern Ireland comparator
supports the fee effect at the horizons where the fee is the only change and
goes null at twelve months, which is a statement about power as much as about
Northern Ireland.

---

## Finding 4 (the two named auxiliary checks) - the ceiling adds nothing, the announcement costs 7 per cent

The June 2024 ceiling confound. The clean fee-only window is 2024-04 to 2024-06,
because the debt threshold and vehicle limit rose on 28 June 2024 with two working
days of that month left. In that window the excess is 2,690 orders
[1,892, 3,438], +29.9 per cent, or 897 per month, which is larger than the pooled
twelve-month figure of 758 per month, not smaller. In the full-sample model with
both steps entered separately, the fee step is +29.7 per cent [+24.2, +35.5] and
the ceiling step is -4.1 per cent [-8.2, +0.2], z = -1.85. Raising the debt ceiling
from GBP30,000 to GBP50,000 and the vehicle exemption from GBP2,000 to GBP4,000
added nothing measurable to DRO volumes. The eligibility expansion and the price
cut bind on different populations, and only the price cut moved the count. The
twelve-month headline is therefore fee-attributable despite pooling the two
reforms.

The announcement confound. The abolition was announced on 6 March 2024 and took
effect on 6 April 2024, giving applicants a month in which to wait. March is
normally a high month for DROs: year-on-year March growth was +11.0, -2.5, -3.6,
+2.6 per cent in 2016 to 2019, +57.7 in 2022, +34.6 in 2023, +43.2 in 2025 and
+24.9 in 2026. March 2024 was -23.4 per cent, the only March decline in the modern
series. Against a counterfactual fitted only to 2015-01 to 2024-02, March 2024
came in at 2,592 against 3,192, a shortfall of 600 orders, -18.8 per cent. If every
one of those deferred orders is treated as a mechanical addition to the post
window, the twelve-month excess falls from 9,091 to 8,491, which retains 93.4 per
cent of the headline. The deferral is real, visible and small.

Channel recomposition. The step is not one authorising body. Of ten bodies with at
least 100 orders in either window, eight grew by more than 10 per cent: National
Association of Citizens Advice Bureau x1.58, National Debt Line x1.60, AdviceUK
x1.44, The Institute of Money Advisers x1.43, Benesse Advice Ltd x1.37, Community
Money Advice x1.27, Payplan Partnership Limited x1.20, Moneyplus x5.72, against
Christians Against Poverty x0.97 and StepChange Debt Charity x0.00. The StepChange
line is a
transfer of its DRO book that completed in mid-2023, before the window. The
Herfindahl index of the intermediary channel is essentially unchanged across the
reform, 3,544 before against 3,651 after.

---

## Finding 5 - the cross-section rules out large substitution but cannot price it

The time-series substitution margin failed (Finding 0). The cross-section of 294
English local authorities has far more power and differences out the national
trend. Population-weighted regressions of the change in one instrument on the
change in DROs, both per 10,000 adults, 2023 to 2024:

| relationship | slope | standard error | 95 per cent interval | MDE at 95 per cent |
|---|---:|---:|---|---:|
| d(IVA) on d(DRO), reform year | +0.202 | 0.064 | [+0.076, +0.328] | 0.126 |
| d(bankruptcy) on d(DRO), reform year | +0.024 | 0.015 | [-0.005, +0.053] | 0.029 |
| d(IVA) on d(DRO), 2022 to 2023 placebo | -0.200 | 0.125 | [-0.444, +0.044] | 0.244 |

A slope of -1 is one-for-one substitution and 0 is none. In the reform year both
slopes are positive and one-for-one substitution is rejected by an enormous margin:
the reform-year IVA interval excludes any slope below +0.076, so it excludes any
substitution at all. But the placebo year gives -0.200, so the cross-sectional
DRO-IVA relationship is not stable from year to year and the positive reform-year
slope cannot be cleanly separated from a common local demand component. The
cross-section therefore delivers a one-sided bound, that substitution is not large,
and not a net-entry share.

---

## Finding 6 - the incidence is progressive in levels and flat in proportions

DRO rate per 10,000 adults by IMD 2019 quintile, population-weighted, 294 English
lower-tier authorities (quintile 5 is most deprived):

| IMD quintile | LADs | 2022 | 2023 | 2024 | 2025 | 2023 to 2024 ratio | change per 10,000 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 (least deprived) | 59 | 3.38 | 4.38 | 5.86 | 6.40 | 1.336 | +1.47 |
| 2 | 59 | 4.30 | 5.72 | 7.78 | 8.57 | 1.361 | +2.06 |
| 3 | 58 | 4.69 | 6.04 | 8.16 | 8.76 | 1.351 | +2.12 |
| 4 | 59 | 5.29 | 7.05 | 9.59 | 10.30 | 1.360 | +2.54 |
| 5 (most deprived) | 59 | 5.87 | 7.76 | 10.96 | 12.06 | 1.412 | +3.20 |

The proportional response is nearly flat across the deprivation distribution: the
most deprived quintile grew x1.412 against x1.336 in the least deprived, a ratio of
ratios of 1.057 (95 per cent interval 1.001 to 1.116). A Poisson growth model with
deprivation entered continuously gives +1.64 per cent per standard deviation in the
reform year (z = 1.75) against +1.06 per cent in the 2022-to-2023 placebo year
(z = 0.91). The reform-specific gradient is the difference, +0.57 per cent per
standard deviation, z = 0.38, with a minimum detectable effect at 95 per cent of
2.97 per cent per standard deviation. This is a null: the fee did not bind
disproportionately harder in deprived areas conditional on the size of the eligible
population, and the design could not have detected a reform-specific gradient
smaller than about 3 per cent per standard deviation of deprivation.

The absolute incidence is another matter. Because the pre-reform rate was already
1.77 times higher in the most deprived quintile, a roughly proportional response
delivers more than twice the absolute gain: +3.20 against +1.47 orders per 10,000
adults, a gap of +1.72. The reform was progressive in levels through the
composition of the eligible population, not through a differential behavioural
response to price.

In the following year, 2024 to 2025, the gradient disappears entirely
(-0.11 per cent per standard deviation, z = -0.12).

---

## Finding 7 - the supply side moved in opposite directions on the two instruments

The free route concentrated and the fee-charging route fragmented.

| year | IVA registrations | active firms | top-1 | top-5 | HHI |
|---|---:|---:|---:|---:|---:|
| 2022 | 87,848 | 23 | 29.1% | 64.2% | 1,278 |
| 2023 | 64,018 | 27 | 20.7% | 56.8% | 940 |
| 2024 | 67,089 | 28 | 14.1% | 51.6% | 775 |
| 2025 | 71,855 | 25 | 19.8% | 46.4% | 769 |

| year | DRO orders | authorising bodies | top-1 | HHI |
|---|---:|---:|---:|---:|
| 2023 | 31,717 | 12 | 44.5% | 2,911 |
| 2024 | 43,249 | 10 | 51.0% | 3,644 |
| 2025 | 46,939 | 10 | 53.4% | 3,797 |

The DRO share of DRO-plus-IVA volume rose from 34.5 per cent in the twelve months
before the reform to 41.2 per cent after, and stands at 38.1 per cent in the latest
twelve months to 2026-06.

Scope note carried from Stage-0 and confirmed here: firm-level IVA termination
rates are not published in the 2025 edition, so RQ3's provider-outcome arm is
limited to registration dynamics and market structure. No provider-level failure
statistic is computed anywhere in this file.

---

## Finding 8 (WITHDRAWN and replaced) - the published total's composition moved, its level did not

The original claim was that more than half of the published rise in individual
insolvency is the fee, not distress. IT IS WITHDRAWN. See Red-team corrections, M1.

Published individual insolvencies in England and Wales, 2024-04 to 2025-03: 118,941,
against 103,330 in the preceding twelve months, a rise of 15,611 or +15.11 per cent.
Three attributions of that rise to the reform, all computed with the same estimator:

| what is subtracted | excess | 95 per cent interval | share of the 15,611 rise | menu-adjusted | factor | factor interval |
|---|---:|---|---:|---:|---:|---|
| gross DRO excess (WITHDRAWN) | 9,091 | [7,416, 10,864] | 58.2% | +6.31% | 2.39 | [1.90, 3.29] |
| published total series | 1,786 | [-7,355, +10,434] | 11.4% | +13.38% | 1.13 | [0.68, 2.98] |
| debtor-initiated total | 1,161 | [-7,986, +9,942] | 7.4% | +13.98% | 1.08 | [0.66, 2.69] |

The first row assumes the modelled offsets on the other two instruments are exactly
zero, which this file's own Finding 0 contradicts: bankruptcies came in 1,343 below
counterfactual and IVAs 6,264 below. Subtracting the gross DRO excess from a total
containing those series double-counts the switching that could not be priced.

The second row is the correct comparison and it is a null: the published total shows
an excess of 1,786 [-7,355, +10,434], +1.5 per cent, against an MDE of 8,863; the
share of the rise is 11.4 per cent with an interval of -47.1 to +66.8 per cent; and
the overstatement factor is 1.13 with an interval of 0.68 to 2.98 that spans one.

What survives: composition moved sharply (DROs +9,091, own-petition bankruptcies
-1,343, IVAs -6,264 against counterfactual), the level did not detectably move at
all, and the design could not have detected a level distortion smaller than the
9,628-order minimum detectable IVA offset. The RQ4 measurement-validity result is a
null about levels and a live warning about instrument mix, not a factor of 2.4.

The local geography is less stable than it looks: the Spearman correlation of local
authority rankings by DRO rate between 2023 and 2024 is 0.892, and 148 of 294
authorities move more than 20 places.

---

## Provenance, caveats and known limits

Sample construction. All monthly England and Wales figures come from the long-run
CSV of the Individual Insolvency Statistics June 2026 release, 318 months from
2000-01 to 2026-06 with zero calendar gaps; the DRO series begins 2009-04 at the
instrument's introduction. Northern Ireland is Table 9 of the same release, 90
monthly rows from 2019-01, sourced by the Insolvency Service from the Department
for the Economy. Scotland is Table 8, quarterly only, sourced from the Accountant
in Bankruptcy. Breathing Space is inside the long-run CSV from 2021-05. The
local-authority panel is Tables 1a, 2a, 3a, 3b and 4a of the Individual
Insolvencies by Location 2015 to 2025 release: 294 English lower-tier authorities,
zero suppressed or missing DRO cells in 2023, 2024 or 2025. Coherence is reported
at three levels, because the published 100.00 per cent figure was not a check on
the rows used: the location release's own England and Wales total row for 2024
(43,249) reconciles to the long-run CSV at 100.00 per cent, but that compares two
published national totals; the 316 England and Wales lower-tier rows sum to 43,016,
or 99.46 per cent; and the 294 English rows that actually enter the panel sum to
40,811, or 94.36 per cent of the England and Wales total and 94.87 per cent of the
lower-tier row sum, the difference being 2,205 orders in the 22 Welsh authorities
that the England-only IMD excludes. Provider tables are the IVA Outcomes and
Providers 2025 release and Tables 7a and 7b of the monthly workbook.

The IMD join. IMD 2019 is England only, so 22 Welsh authorities leave the
distributional arm. 285 of 294 English authorities match IMD 2019 on exact code.
The nine that do not are post-2019 mergers and recodes: Buckinghamshire, North and
West Northamptonshire, Cumberland, Westmorland and Furness, North Yorkshire and
Somerset are aggregated from their constituent 2019 districts by an unweighted mean
of the IMD average score, because File 10 carries no LSOA counts with which to
weight; Barnsley and Sheffield are pure ONS recodes with unchanged boundaries and
are exact. The unweighted-mean aggregation is an approximation affecting seven of
294 authorities and is flagged in the panel by the `imd_exact_match` column.

Thin cells. Eighteen of 294 English authorities have fewer than 30 DROs in 2023;
the smallest has 13. The quintile analysis is population-weighted, so these carry
little weight, but the Poisson gradient model treats them as independent
observations. The Northern Ireland series is the thinnest thing in this file: 166
orders in the pre window and 227 in the post, 41 in the fee-only quarter, which is
why its difference-in-differences is reported with an explicit minimum detectable
ratio at every horizon.

The working-day covariate is our own deterministic construction (weekdays less
England and Wales bank holidays, with Easter by the anonymous Gregorian algorithm
and the documented one-off holidays of 2020, 2022 and 2023), not a published
series. Dropping it changes the headline from 9,091 to 8,857.

What the design cannot support. It cannot decompose the surge into substitution and
net entry (Finding 0); the published monthly IVA series is too volatile and the
cross-section too unstable. It cannot separate the fee from the June 2024 ceiling
change beyond the three-month fee-only window, although within that window and in
the joint step model the ceiling contributes nothing. It cannot establish the
Northern Ireland policy timeline, which the Insolvency Service publication does not
document, so the twelve-month Northern Ireland null cannot be attributed to a cause.
It cannot speak to informal debt arrangements, which are not in any official
series, so "net entry" here means net of the two statutory alternatives only. It
cannot say anything about provider-level IVA outcomes, which are not published.
And it is a national policy change with no untreated England and Wales comparison
group, so every estimate rests on a modelled counterfactual, which is why 27 of
them are reported and none is suppressed.

Two further data caveats carried from the source publications. Registrations by
firm may be unreliable where IVAs transferred between providers, and a November
2025 case-management migration caused a temporary registration backlog; both fall
outside the headline window but touch Finding 7's 2025 column. The Breathing Space
series shows an unexplained level break from 2025-12 (3,884 registrations against
around 7,700 in preceding months, and 4,495 to 5,464 through 2026); this is after
the control window used in Finding 3, which ends 2025-03, but it means the
Breathing Space series should not be used past 2025-11 without investigation.

One estimator caveat. The bootstrap uses the same seed for every series, so the
parameter draws are aligned across series rather than independent. This matters
only for the draw-by-draw net-entry share in Finding 0, which is reported as
unidentified in any case; every single-series interval is unaffected.

## Attack summary, for the record

| element | result |
|---|---|
| statistic named first | net-entry share of the surge |
| its outcome | not identified, 95 per cent interval -89.1 to +111.1 per cent; reported, not repaired |
| statistic that survives | 9,091 extra DROs in 12 months [7,409, 10,864], +24.7 per cent [19.24, 30.99] |
| attack 1, trend and seasonality | superseded one-at-a-time reading withdrawn; full derived space of 6,516 cells runs -1,605,906 to +38,908 with 1,414 non-positive; family-conditional floor 3,854 over the 1,920 long-window linear cells; space median 9,259 |
| placebo machinery | 3 of 6 intervals exclude zero at a nominal 5 per cent; nominal intervals are too narrow; the 6 dates are hand-chosen Aprils out of 38 admissible months |
| attack 2, common distress shock | disfavoured, not decisively rejected (v2 A4): raw Breathing Space x0.997 but B = 0.826 on the shared estimator; trend-adjusted DiD* 1.509 [1.402, 1.628]; Scotland x0.916 raw, no admissible window; fee-only Northern Ireland difference x2.174 |
| ceiling confound | ceiling step -4.1 per cent; the fee carries the whole effect |
| announcement confound | 600 orders deferred; 93.4 per cent of the headline retained |
| measurement validity (Finding 8) | WITHDRAWN: published-total excess 1,786 [-7,355, +10,434], factor 1.13 [0.68, 2.98], both spanning the null |
| overall | after v2: primary estimate exact and independently rebuilt; envelope replaced by the derived product space with no unconditional bound; decisive-control claim withdrawn; C1 placebo support, C3, C4 and C6 untested; see the protocol v2 section below |

---

## Red-team corrections

An adversarial verification pass checked 63 claims in this file and the manuscript
and returned CLAIM_FAILS on three material findings and five minor ones. All eight
were re-tested by re-running this pipeline. All eight are confirmed. The corrections
are computed by `code/9x_redteam_fixes.py` and written to
`results/redteam_fixes.json`. Nothing below is a new finding; everything below is a
correction to, or a withdrawal of, a claim made earlier in this file.

### M1 (WITHDRAWN) - the 58 per cent claim and the overstatement factor of 2.4

The withdrawn claim was that 58 per cent of the published rise in individual
insolvency over the reform year is the fee rather than distress, and that an
analyst reading the official series as a distress indicator overstates the change
by a factor of about 2.4 (both withdrawn). Both numbers arise from subtracting the GROSS DRO excess of 9,091 from the
published individual-insolvency total, which assumes the modelled offsets on
own-petition bankruptcy (-1,343) and IVAs (-6,264) are exactly zero. Finding 0 of
this file says they are not, and says the IVA offset cannot be priced at all.

Applying the identical estimator to the published total gives an excess of 1,786
orders with a 95 per cent interval of -7,355 to +10,434, which SPANS ZERO. That is
11.4 per cent of the 15,611-order published rise, with an interval of -47.1 to +66.8
per cent, and an overstatement factor of 1.13 with an interval of 0.68 to 2.98 that
SPANS ONE. The debtor-initiated total gives 1,161 [-7,986, +9,942], 7.4 per cent of
the rise, and a factor of 1.08 [0.66, 2.69]. Full table in Finding 8 above.

Withdrawn: the 58 per cent, the factor of 2.4, and every sentence that reads the
published series as demonstrably distorted in level. Retained: the composition
result, which is unaffected, and the warning that the design could not have
detected a level distortion smaller than the 9,628-order minimum detectable IVA
offset.

### M2 (RELABELLED) - the admissibility rule is post hoc and is one-sided

Three claims about the rule are withdrawn: that it is pre-committed, that it is
pre-specified, and that it can be checked before the excess is seen. The rule
appears nowhere in `SPEC.md` or `STAGE0.md`. It was introduced in `03_attack.py`
section 1(a2), and in that script it is computed AFTER the sweep excesses of section
1(a) have been computed and printed.

It is also not independent of what it screens. Across the nine linear specifications
the 12-month excess and the screening statistic correlate at Spearman 0.983
(p < 0.0001) and Pearson 0.996; across the 11 one-at-a-time cells, Spearman 0.991
and Pearson 0.996; across the 26 non-divergent cells of the full cross, Spearman
0.994, while the Pearson there falls to 0.644, so the one-sidedness is a rank
property and the 0.996 is quoted only for the sets on which it holds. Both quantities are monotone functions of the same extrapolated trend, so
the rule can only ever delete a specification whose counterfactual is steep, which
is exactly a specification whose estimate is low. It cannot delete one that
under-projects: 2022-01 is retained with an implied later effect of +20,186 over 15
months, or 1,346 orders a month, against this file's own 27-month persistence
estimate of 804 a month, and on the full cross the rule retains a cell implying
+544 per cent.

The rule is therefore reported as a post hoc diagnostic describing each
counterfactual's out-of-sample behaviour, with its correlation with the estimate
printed beside it, and is no longer used to define the headline envelope or to
exclude low estimates.

### M3 (RESTATED) - the robustness envelope was one-dimensional

All nine specifications of Finding 2's sweep hold the trend LINEAR and vary only the
fit-window start, so the published range measured one thing. Trend order is now
swept as a second dimension. On the same 96-month primary window:

| trend | parameters | residual dof | counterfactual | excess | 95 per cent interval | per cent | screening statistic |
|---|---:|---:|---:|---:|---|---:|---:|
| linear | 18 | 78 | 36,834 | 9,091 | [7,409, 10,837] | +24.7 | +12,616 |
| quadratic | 19 | 77 | 38,238 | 7,687 | [4,214, 10,819] | +20.1 | +7,834 |
| cubic | 20 | 76 | 39,504 | 6,421 | [408, 11,391] | +16.3 | +2,415 |

None of the three is flagged by the diagnostic. Trend order therefore costs 2,670
orders of the estimate on the primary window, against a fit-window range of 3,684
orders among the unflagged linear specs.

Restated envelopes (11 one-at-a-time perturbations: 9 fit windows at linear trend,
plus quadratic and cubic on the primary window):

| envelope | point range | lowest 95 per cent lower bound | cannot reject zero |
|---|---|---:|---:|
| linear only and unflagged (as published, SUPERSEDED) | 8,212 to 11,896 | 5,314 | 0 of 7 |
| linear only, all nine | 2,605 to 11,896 | -5,270 | 1 of 9 |
| one-at-a-time, unflagged | 6,421 to 11,896 | 408 | 0 of 9 |
| one-at-a-time, all eleven | 2,605 to 11,896 | -5,270 | 1 of 11 |
| full 9 x 3 cross, unflagged | 6,205 to 38,793 | -20,227 | 3 of 19 |
| full 9 x 3 cross, all 27 | -23,661 to 38,793 | -72,627 | 9 of 26 |

The full cross is reported for completeness and is not a usable envelope: short
windows cannot carry high-order trends. The 15-month window with a cubic trend
leaves 3 residual degrees of freedom and its projection diverges to a 65-digit
number, so 26 of 27 cells are point-estimable. The 5,314 figure the abstract
previously called the least favourable cut is withdrawn. SUPERSEDED 2026-08-07:
the closing statement this correction originally carried, that the operative
statement is the one-at-a-time envelope quoted in the abstract, is itself
superseded by the v2 product-space check; the abstract now carries the
whole-space extremes and the family-conditional floor (see the protocol v2
section below), and no envelope defined by the eleven perturbations, and no
diagnostic-defined least favourable cut, is quoted anywhere.

### Minor corrections, all confirmed

1. Placebo count. Three of six placebo intervals exclude zero (2016-04 negative,
   2018-04 and 2023-04 positive), not two. The realised two-sided false-positive
   rate of this machinery on this series is 3 of 6 at a nominal 5 per cent level,
   and the positive rate is 2 of 6. Consequence stated in Finding 2: every nominal
   95 per cent interval in this file is an understatement of the true uncertainty.

2. Bootstrap envelope. The abstract quoted [7,416, 10,864] and [19.3, 31.0] from the
   4,000-draw run while the paper's own rule is to quote the wider envelope across
   the 2,000- and 4,000-draw runs of the identical specification, which is
   [7,409, 10,864] and [19.24, 30.99]. Corrected throughout.

3. Table 2 reconciliation. The debtor-initiated excess of 1,161 does not equal
   9,091 - 1,343 - 6,264 = 1,484. The gap of 324 is exactly the difference between
   the sum of the three separate counterfactuals (115,501) and the counterfactual of
   the summed series fitted directly (115,824): the counterfactual of a sum is not
   the sum of the counterfactuals under a multiplicative log-linear model. The
   directly fitted figure is the one reported, because its interval is estimated on
   the series it describes. Now stated explicitly in Section 5.1 of the manuscript.

4. "Stated beside every appearance of the gross figure" was false. Sections 5.2,
   5.3, 5.7, 5.11, 6.1 and the conclusion quoted the gross figure alone, and in the
   revised manuscript the gross count still appears 26 times against 8 for the net
   count. The claim is deleted and replaced by an accurate statement of where the
   net figure is reported, plus an instruction to the reader to carry it.

5. LA coherence. The 100.00 per cent figure compares the location release's own
   England and Wales total row with the long-run CSV, that is, two published
   national totals; it is not a check on the panel. The 316 England and Wales
   lower-tier rows sum to 43,016, or 99.46 per cent; the 294 English rows actually
   used sum to 40,811, or 94.36 per cent of the England and Wales total and 94.87
   per cent of the lower-tier row sum, the residual being 2,205 Welsh orders that
   the England-only IMD excludes. All three figures are now reported.

### What the corrections do not touch

Findings 1, 4, 5, 6 and 7 are unaffected by the red-team corrections above. The
persistence result (804 orders a month at 27 months), the ceiling and
announcement checks, the channel decomposition, the cross-sectional substitution
bound, the incidence result and the supply-side description are all computed
from series and windows that none of the three material findings touches, and
none of them was queried by that verification pass. NOTE, added 2026-08-07: the
sentence that previously closed this section, that Finding 3's three comparator
rejections were among the untouched results, is superseded; the protocol v2
round below overturned Finding 3's decisive-control reading and left four other
claims untested.

---

## Protocol v2 reverification and the product-space envelope (2026-08-07)

A second adversarial round ran under ADVERSARIAL-PROTOCOL-V2 (register at
attacks/ATTACK-REGISTER-V2.md, run log at attacks/V2-RUN.md, envelope check at
attacks/ENVELOPE-CHECK.md; outputs in results/v2/ and results/envelope/). Every
attack was run unchanged on a claim-false and a claim-true synthetic control
before the real series; an attack failing either gate is inadmissible and its
claim is UNTESTED, which is not the same as true.

| attack | claim | verdict |
|---|---|---|
| A1 derived one-at-a-time space (390 cells) | C2 envelope | admissible; SURVIVES its registered thresholds (min 4,100 at trend order 5, z 1/390), then superseded by the full product-space check below |
| A2 post-window x trend-order cross | C3 persistence | inadmissible (claim-true control OVERTURNED at trend orders 4 and 5); C3 UNTESTED |
| A3 deferral-netted fee window | C4 fee attribution | inadmissible (claim-true control gives R(3) = 0.870 < 1.00, structurally biased down); C4 UNTESTED |
| A4 matched-estimator control | C5 distress shock | admissible; OVERTURNED (B = 0.826 outside [0.893, 1.12] at all nine windows) |
| A5 deprivation-gradient power | C6 deprivation null | inadmissible (claim-true control WEAKENED: MDE_emp crosses between 2.58 and 3.32, above analytic 2.97); C6 UNTESTED |
| A6 derived placebo space (38 months) | C1 placebo support | inadmissible (claim-true control WEAKENED: derived placebo max +20.3 on the no-step synthetic exceeds the 18.1 ceiling); placebo support UNTESTED |

Mechanical: M-A withdrawal sweep found two live superseded 5,314 summary keys in
results/attack.json, now renamed with superseded markers and regenerated by
03_attack.py (values unchanged, 5,314.2 retained only as the 2019-01 per-cell
datum and under superseded-marked keys); M-B methods-against-code PASS on every
named target; M-C the minimum detectable IVA offset is 9,627.76 in
headline.json, so 9,628 is the correct rounding, corrected in the three places
that carried 9,627.

The envelope check (ENVELOPE-CHECK.md) derived the full product space from the
paper's own code with candidate_space.py: 13,824 combinations, 6,516 admissible
under the registered retention rule, zero skips, 6,518 GLM fits. Its numbers are
carried in Finding 2 above and in Sections 5.4 and 6.5 of the manuscript. The
primary cell was independently rebuilt by hand-written IRLS on numpy alone:
excess 9,090.9070, difference 4.5e-08 from the recorded value; 24.680687 per
cent, difference 1.5e-10 (results/envelope/e0_primary_rebuild.json).

Actions taken in the manuscript: the abstract and Section 5.4 replace the
one-at-a-time envelope with the whole-space extremes, their winning cells, the
space median and the family-conditional floor; Section 5.5 withdraws the
decisive-control claim and reports B = 0.826 [0.810, 0.868 across windows],
DiD* = 1.509 [1.402, 1.628], MDR 1.113, NI B = 2.090 with DiD* = 0.597
[0.380, 0.871], Scotland no admissible window; Sections 5.3, 5.7, 5.8 and 5.4's
placebo paragraph disclose the four UNTESTED claims and their control-gate
failures; Section 6.5 carries the eighth limitation stating all of this
together.
