# UK-37 attack register

Written under adversarial protocol v2 (00-strategy/ADVERSARIAL-PROTOCOL-V2.md) by the
ADVERSARY role on 2026-07-31, before any analysis result was seen.

Registered blind. The ADVERSARY read only SPEC.md, STAGE0.md, data/raw/MANIFEST.md, the
schemas of the raw and Stage-0 inputs, the UK-16 DATA-MANIFEST.md (data dictionary for the
England and Wales input), the MLAR workbook sheet and row structure, and the Freddie sample
column schema. RESULTS.md, results/*.json, manuscript/, response-to-reviewers.md and every
script under code/ were not opened.

This file is not editable after registration. Amendments are appended below with reasons and
a date, never overwritten.

## The claim under test

1. Cross-regime claim. Mortgage dispossession intensity differs substantially across
   enforcement regimes on a matched-severity basis, comparing Ireland, England and Wales, and
   the United States judicial versus non-judicial split.
2. Within-country claim. Within England and Wales the conduct-regulated and non-regulated
   books differ substantially from each other.

Spain is a conversion-and-events panel per STAGE0.md thin point 1 and is outside the claim as
given to the ADVERSARY. No attack here is directed at the Spanish leg.

## Registered operationalisations, binding on all five attacks

These fix the words in the claim so that adjudication is mechanical. The ANALYST may not
change them.

- Regime set r in {IE, EW, US_JUD, US_NONJUD}.
- Matched-severity dispossession rate R(r, y) = completed dispossessions in calendar year y
  per 1,000 accounts at matched arrears severity, denominator taken as the mean of the four
  quarter-end stocks in year y unless the attack text specifies otherwise.
- Named pair ratio P(y) = R(EW, y) / R(IE, y). This is the paper's headline cross-regime
  contrast.
- Four-regime spread G(y) = max_r R(r, y) / min_r R(r, y).
- Within-country estimand Q(Y) = CF_reg(Y) / CF_nonreg(Y), where the compression factor for a
  book is CF_book(Y) = [possessions per 1,000 arrears cases in 2009] divided by [possessions
  per 1,000 arrears cases in year Y], for Y in {2023, 2024, 2025}.
- "Substantially" is operationalised as a factor of 2.0 for cross-regime rate ratios and
  spreads, and as a factor of 1.5 for the ratio-of-ratios Q, which is already a second-order
  quantity.
- All intervals are 95 per cent, from a Poisson bootstrap on numerator and denominator counts,
  2,000 draws, SEED=0.
- Count floor. Any regime-year in which the dispossession numerator is below 20 events is
  computed and reported but is excluded from every "majority of years" count. The excluded set
  must be printed. Ireland is near this floor: STAGE0.md records 109 repossessions in 2024 and
  127 in 2025, so the floor will bind on some cuts and must not be applied silently.
- Every attack script prints, beside each reported number, the exact cut that produced it.
- Candidate sets are derived programmatically from the dimensions the pipeline varies,
  discovered by inspecting the build scripts and source schemas. Hand-written candidate lists
  are inadmissible. Each attack that enumerates a grid asserts a minimum grid size and aborts
  if the assertion fails.

## Verdict rule

For every attack the ADJUDICATOR reads the computed statistic and the registered threshold and
records SURVIVES, WEAKENED or OVERTURNED. No judgement about whether the finding is really
fine is admissible. An attack whose positive control does not return OVERTURNED is deleted
from the register and the paper reports the confound as untestable.

---

## A1. Stock saturation and duration composition

Confound. Ireland's over-90-day and over-720-day stocks are dominated by long-duration
legacy cases that are structurally non-terminating: STAGE0.md records that 63 per cent of the
Irish over-90 stock is more than two years deep. A rate whose denominator is a saturated,
slow-turning stock is small by construction, whatever the enforcement regime does. England and
Wales and the United States denominators refresh far faster. The reported cross-regime gap may
therefore measure denominator turnover rather than dispossession propensity. This is the
SPEC's own attack 3 promoted to a falsifiable test.

Computation.

1. Build an entry-flow denominator per regime, constructed identically in each.
   - Shallowest-band estimator, used in all three legs. For a severity ladder whose shallowest
     qualifying band has width w quarters, the quarterly entry flow into the matched-severity
     state is estimated as (shallowest-band stock) / w.
     - Ireland: shallowest qualifying band is "Arrears: Total mortgage accounts in arrears -
       91 to 180 days" from data/raw/moa-open-data.csv, Observation Type "Number", summed over
       the Entity Group and Format cells selected by the scope cut. Width w = (180 - 90) /
       91.25 = 0.986 quarters.
     - England and Wales: shallowest qualifying band is MLAR table 1.7 row "1.5 < 2.5 % in
       arrears" under "(ii) Number of cases in arrears as % total number of loans", multiplied
       by the book's "Loan book: number of loan accounts". Width w in quarters is taken from
       data/processed/severity_crosswalk.csv as (months_equivalent at band_edge_pct 2.5 minus
       months_equivalent at band_edge_pct 1.5) / 3, evaluated at the crosswalk cell in force.
       The width therefore varies across crosswalk cells and must be recomputed per cell.
     - United States: direct from the loan-level panel, count of loans first attaining the
       matched severity in the quarter.
   - Direct check for England and Wales. MLAR table 1.7 publishes "New cases in quarter (i.e.
     moving into 1.5 < 2.5% band)" for sub-tables A, B and C. Compute the entry flow both from
     the published new-cases row and from the shallowest-band estimator, report both, and use
     whichever is less favourable to the claim.
2. Flow-matched rate F(r, y) = completed dispossessions in year y divided by entry flow into
   matched severity in year y, per 1,000. Compute F for all four regimes.
3. Cohort-completion form. For entry year y and horizon H in {3, 5, 8} years:
   - United States, exact: of loans first attaining matched severity in year y, the share
     terminating with a forced sale within H years of entry.
   - Ireland and England and Wales, aggregate convolution: C(y, H) = [dispossessions summed
     over years y to y+H-1] / [entry flow summed over years y to y+H-1], restricted to entry
     years with complete horizon coverage.
4. Recompute P(y) and G(y) on F and on C at H = 5. Bootstrap as registered.
5. Report, per year, the ratio of the flow-matched log gap to the stock-based log gap:
   rho(y) = log P_flow(y) / log P_stock(y).

Falsification condition.

- OVERTURNED if the flow-matched England and Wales to Ireland ratio P_flow(y) falls below 2.0
  in more than 50 per cent of covered years at H = 5.
- OVERTURNED if the 95 per cent interval for the pooled flow-matched P_flow includes 1.0.
- OVERTURNED if the flow-matched four-regime spread G_flow(y) falls below 2.0 in more than 50
  per cent of covered years.
- WEAKENED if P_flow(y) falls below 2.0 in at least one but not more than 50 per cent of
  covered years, or if rho(y) is below 0.5 in more than 50 per cent of covered years, meaning
  more than half the log gap was denominator saturation.
- SURVIVES otherwise.

Positive control. Simulate a four-regime panel with one common true dispossession hazard of
0.06 per year applied to entrants in every regime, and regime-specific cure hazards chosen so
that the mean duration of the arrears stock is 12 quarters in regime A and 2 quarters in
regime D, with B and C interpolating. Entries are Poisson with mean 10,000 per quarter, run
for 80 quarters, SEED=0. By construction the stock-based rate differs across regimes by a
factor near 6 while the flow-matched rate is identical. Run A1 unchanged on this panel. It
must return OVERTURNED, that is P_flow within [0.8, 1.25] with an interval covering 1.0 and
G_flow below 2.0. If it does not, A1 is void and is deleted.

Second control, real subpopulation. Restrict the Irish leg to the "over 10 yrs" arrears bucket
published from 2019Q3, a subpopulation in which duration saturation is known to dominate.
Confirm the stock-based rate there is at least three times smaller than the flow-matched rate
computed on the same subpopulation.

Why it can fail. If Ireland's very low dispossession rate is chiefly an artefact of a large,
slow, legacy denominator, then measuring the same quantity on fresh entrants collapses the
gap toward 1 and the central cross-regime claim dies. A ratio of 1.4 on entry cohorts, against
a 13-fold stock-based figure, would mean the paper measured Irish history rather than Irish
enforcement.

---

## A2. Least-favourable joint scope factorial

Confound. Matched severity is an assumption, not a measurement. The crosswalk in
data/processed/severity_crosswalk.csv maps a balance-arrears percentage to days past due under
an assumed interest rate and remaining term, and its own contents show the mapping is wide: the
1.5 per cent band edge spans 41 to 108 days across the grid, and the 10 per cent band edge
spans 274 to 718 days. Dispossession is also defined differently in each source. Ireland's
count includes voluntary surrender and abandonment; MLAR new possessions include voluntary
cases; MoJ court repossessions exclude them; the Freddie forced-sale set excludes short sale,
note sale and reperforming-loan sale. The reported gap may live entirely inside these
degrees of freedom.

Computation. Enumerate the grid programmatically. The script discovers the dimensions by
inspecting the build scripts and the source schemas, prints the enumerated grid size, and
prints the winning cut beside every reported number. The following dimensions and levels are
the registered minimum; if the pipeline varies further dimensions they are added, never
removed.

- D1 severity crosswalk cell: all 100 rows of data/processed/severity_crosswalk.csv, that is
  rate in {0.02, 0.03, 0.04, 0.05, 0.06} crossed with remaining term in {10, 15, 20, 25} years
  crossed with band edge in {1.5, 2.5, 5.0, 7.5, 10.0}. Each cell fixes which CBI day bucket is
  treated as equivalent to which MLAR balance band and which Freddie days-past-due threshold.
- D2 Ireland numerator: {on foot of an order only} or {on order plus voluntarily
  surrendered/abandoned} or {on order plus voluntary plus properties disposed}.
- D3 England and Wales numerator: {MLAR new possessions in quarter} or {MLAR possession sales
  in quarter} or {MoJ court repossessions, England and Wales, mortgage possession type only}.
- D4 England and Wales instrument: {MLAR table 1.7, unsecuritised and securitised} or {MLAR
  table 1.4, unsecuritised} or {MLAR table 1.6, securitised}.
- D5 United States forced-sale set, by zero-balance code: {02, 09} or {02, 09, 03} or
  {02, 09, 03, 15, 16}.
- D6 Ireland entity and format scope: {Banks and Non-Banks, PDH and BTL} or {Banks only} or
  {PDH only} or {Banks and PDH only}.
- D7 Ireland over-720 splice handling: {spliced, direct bucket to 2019Q2 then sum of the 2-5,
  5-10 and over-10-year buckets} or {series broken at 2019Q2, comparisons only within
  segments}.
- D8 denominator base: {arrears-case count} or {arrears-case count excluding cases already in
  possession} or {total accounts outstanding}.
- D9 calendar year y over the covered set.

Anti-truncation guard. The script asserts that the enumerated grid excluding D9 has at least
24 cells and aborts otherwise. Silently dropping any of D1 to D8 voids the attack.

For every cell compute R(r, y), P(y) and G(y). Report the minimum over cells of P(y) and of
G(y) for each year, with the winning cell printed.

Falsification condition.

- OVERTURNED if min-over-grid P(y) falls below 2.0 in more than 50 per cent of covered years.
- OVERTURNED if min-over-grid P(y) falls below 1.0, an order reversal, in any single year in
  which both the Irish and the England and Wales numerators exceed 30 events.
- OVERTURNED if min-over-grid G(y) falls below 2.0 in more than 50 per cent of covered years.
- WEAKENED if min-over-grid P(y) lies in [1.0, 2.0) in at least one but not more than 50 per
  cent of covered years.
- SURVIVES if min-over-grid P(y) is at or above 2.0 in every covered year and min-over-grid
  G(y) is at or above 2.0 in more than 50 per cent of covered years.
- VOID and re-registered if the enumerated grid has fewer than 24 non-year cells.

Positive control. Build a synthetic four-regime panel in which every regime has the same true
dispossession rate of 12 per 1,000 matched-severity accounts per year, then pass each regime
through its own definitional filter with a known multiplier: the Irish numerator inflated by
2.2 by adding voluntary events that are not dispossessions elsewhere; the United States
numerator deflated by 0.55 by dropping short sales and note sales; the England and Wales
denominator inflated by 1.8 by using a shallower band than the matched one. By construction the
central cell shows a spurious spread near 7 while the correctly matched cell shows 1.0. Run A2
unchanged. It must return OVERTURNED, that is min-over-grid P below 2.0 in a majority of years.

Second control. Permute the assignment of definitional filters across regimes 500 times,
SEED=0, and confirm that the min-over-grid P exceeds 2.0 in a majority of years in fewer than
5 per cent of permutations.

Why it can fail. If some admissible combination of published definitions puts England and
Wales, Ireland and the two United States regimes inside a factor of two of each other, or
reverses their order at non-trivial counts, then the headline is a report of the authors' scope
choices rather than of enforcement institutions. The Stage-0 numbers are already built on a
denominator mismatch that this grid is designed to price: Ireland counted on days past due,
England and Wales counted on a 1.5 per cent balance threshold.

---

## A3. Between-regime versus within-regime dispersion

Confound. The paper asserts that institutions drive the differences. The rival explanation is
that national statistical agencies count differently, and that the spread produced by
defensible measurement choices inside a single country is as large as the spread across
countries. If so, "enforcement regimes differ" is not distinguishable from "the instruments
differ" and the comparison is not identified. This attack is deliberately aimed at the paper's
central rhetorical move and cannot be satisfied by any construction defence.

Computation. Reuse the grid enumerated in A2. For each covered year y:

- Between-regime dispersion Db(y) = max_r log R(r, y) minus min_r log R(r, y), evaluated at
  the single central cell the paper uses for its headline. The central cell is read from the
  pipeline, not chosen by the attack, and is printed.
- Within-regime dispersion Dw(y) = median over the four regimes of
  [max_cell log R(r, y, cell) minus min_cell log R(r, y, cell)], where cell ranges over the
  grid dimensions that are admissible for that regime: D1, D8 for all regimes, plus D2, D6, D7
  for Ireland, plus D3, D4 for England and Wales, plus D5 for the two United States regimes.
- Statistic T(y) = Db(y) / Dw(y).

Report T(y) for every covered year, the pooled T using inverse-variance weighted log rates,
and the permutation p-value described in the second positive control.

Falsification condition.

- OVERTURNED if T(y) is below 1.0 in more than 50 per cent of covered years, that is
  measurement choice moves the number at least as much as the institution does.
- WEAKENED if T(y) lies in [1.0, 2.0) in more than 50 per cent of covered years.
- SURVIVES if T(y) is at or above 2.0 in more than 50 per cent of covered years.

Positive control. Synthetic panel in which all four regimes have the same true dispossession
rate, so Db is zero in expectation, and each regime's definitional variants span a factor of 5,
so Dw is log 5. Sampling noise is added at the observed event counts. Run A3 unchanged. It must
return OVERTURNED, T below 1.0 in a majority of years.

Second control. Permutation. Randomly reassign the four regime labels across the
regime-by-definition cells 1,000 times, SEED=0, recomputing T each time, and report the
permutation null distribution and the p-value of the observed T against it. The null must be
centred below 1.0; if it is not, the statistic is mis-specified and A3 is void.

Why it can fail. If the definitional spread inside Ireland alone, or inside England and Wales
alone, is as wide as the spread between them, the paper's four-system table is a table of
measurement conventions. A pooled T below 1.0 would mean the institutional signal does not
exceed the instrument noise, and there is no cross-regime finding to report.

---

## A4. United States cell: differential censoring, portfolio exit and classification

Confound. The judicial versus non-judicial contrast in STAGE0.md is a lifetime probability
computed against a fixed panel end. Judicial states are slower by construction, so at any fixed
data cut their completions are systematically under-observed for recent entrants, which
manufactures exactly the reported signature of long duration with a slightly lower level.
Non-random portfolio exit compounds it: loans leaving the Freddie book through short sale or
charge-off (zero-balance code 03), note sale (15), reperforming-loan sale (16) and code 96, and
loans still active at the cut (null terminal code), are removed precisely when foreclosure is
pending, and such transfers were concentrated in slow judicial states. The assignment of the
five ambiguous states is a third lever. This attack targets what the SPEC calls the decisive
fourth cell.

Computation, on the shared Freddie sample at
_shared-credit-data/data/processed/freddie_sample_parts (107 origination quarters, 50,000
loans each; fields property_state, ever_d180, default_period, terminal_zb, last_reporting).

1. Equalise follow-up. Restrict to loans with ever_d180 true whose severity-entry period is at
   least H = 60 months before the panel's last observation date. The severity-entry period is
   the field the shared builder uses to mark first attainment of the matched severity; the
   ANALYST confirms its definition against the shared builder and records it.
2. Outcome at H = 60 months from severity entry: forced sale is terminal code in {02, 09} with
   termination within 60 months of entry.
3. Competing-risk bounding. For loans whose observed terminal state is an exit without an
   observed dispossession outcome, that is terminal code in {03, 15, 16, 96} or null with
   last_reporting before entry plus 60 months, compute the outcome under both extremes:
   extreme (a) all such exits counted as forced sales, extreme (b) all counted as not forced
   sales. Report the judicial minus non-judicial level difference under both.
4. Timing. Median and 75th percentile months from severity entry to forced sale on the
   follow-up-equalised sample, and a Kaplan-Meier median with exits censored. Duration ratio is
   judicial divided by non-judicial.
5. Classification. Repeat the whole computation under four assignments of HI, MA, MD, NE and
   RI: all judicial, all non-judicial, excluded, and the alt_assignment column of
   data/processed/us_state_classification.csv.
6. Composition. Repeat with severity-entry-year strata, and leave-one-state-out over every
   state contributing more than 5 per cent of severity entries in either class.

Falsification condition. Two-sided, because the design claims delay without severity-matched
level compression for this cell.

- OVERTURNED if the judicial to non-judicial median-months-to-forced-sale ratio on the
  follow-up-equalised sample falls below 1.25 in more than 50 per cent of severity-entry years
  under any of the four ambiguous-state assignments.
- OVERTURNED if the sign of the judicial minus non-judicial level difference in P(forced sale
  within 60 months given severity entry) flips between competing-risk extremes (a) and (b) in
  more than 50 per cent of severity-entry years.
- OVERTURNED if the absolute level difference exceeds 10 percentage points in more than 50 per
  cent of severity-entry years under the central competing-risk treatment, since the cell would
  then be a level-compression cell and the predicted four-regime ordering in RQ2 cannot hold.
- WEAKENED if any of the three conditions holds in at least one but not more than 50 per cent
  of severity-entry years, or if leave-one-state-out moves the duration ratio by more than 25
  per cent for any single state.
- SURVIVES otherwise.

Positive control. Simulate two state groups with identical true forced-sale hazard and
identical true timing distributions, then impose the confound at known magnitude: truncate
group J's observation window 18 months earlier than group N's, mimicking slower resolution
against a fixed panel end, and convert 25 per cent of group J's pending cases into note sales.
The uncorrected lifetime estimator must show a spurious level gap of at least 5 percentage
points and a spurious duration ratio above 1.5. Run A4 unchanged on this simulation. It must
return OVERTURNED, that is the duration ratio at equalised follow-up below 1.25 and the level
sign flipping between competing-risk extremes.

Second control. Permute judicial and non-judicial state labels 1,000 times, SEED=0, holding
the state-level sample sizes fixed, and report the observed duration ratio and level difference
against the permutation null.

Why it can fail. If the 1.9-fold duration ratio recorded at Stage-0 is an artefact of censoring
against a fixed panel end, or if the small level gap reverses sign depending on how portfolio
exits are treated, the procedural-friction-without-conduct-regulation cell disappears. Without
it, the paper cannot separate courts are slow from regulation rewired the pipeline, and RQ2's
ordering claim has no anchor at the uncompressed end.

---

## A5. Within England and Wales: product mix, moving regulatory boundary, geographic scope

Confound. The MLAR non-regulated book is not a conduct-regulation counterfactual. Three rival
explanations, each sufficient on its own.

- Product mix. The non-regulated book is predominantly buy-to-let plus legacy specialist and
  second-charge lending. Buy-to-let enforcement runs through different routes and different
  incentives; a regulated versus non-regulated contrast may be an owner-occupier versus
  landlord contrast. The 2009 non-regulated book and the 2024 non-regulated book are not the
  same population.
- Moving boundary. On 21 March 2016 the Mortgage Credit Directive brought second-charge
  lending into regulation and carved out consumer buy-to-let. Accounts moved between the two
  books mid-window, so a compression factor anchored on 2009 and read in 2023 to 2025 compares
  two differently constituted books.
- Geographic scope. MLAR is a United Kingdom book, not an England and Wales book. Scotland and
  Northern Ireland run different enforcement systems and are roughly a tenth of the United
  Kingdom stock. The Stage-0 column name EW_arrears_stock_MLAR_UK records the mismatch; the
  claim as stated does not.

Computation, on MLAR table 1.7 sub-table A (Regulated, rows 15 to 75) and sub-table B
(Non-regulated, rows 77 to 136) of mlar-statistics-detailed-long-run.xlsx.

1. Base. Numerator is "New possessions in quarter" summed to the year; denominator is "Arrears
   cases at end of quarter: Number of loan accounts" averaged over the year's quarters. Compute
   Q(Y) for Y in {2023, 2024, 2025} with the registered bootstrap interval.
2. Severity standardisation. Using the band shares under "(ii) Number of cases in arrears as %
   total number of loans" for bands {1.5 to 2.5, 2.5 to 5, 5 to 7.5, 7.5 to 10, 10 or more},
   direct-standardise each book-year to the 2009 regulated-book band distribution, and
   separately to the 2009 non-regulated-book band distribution. Report Q(Y) under both.
3. Product-mix standardisation. Using the buy-to-let share of balances by book from MLAR table
   1.33, reweight each book-year to a common buy-to-let share equal to the 2009 regulated-book
   share. Since the buy-to-let split is not published at arrears-case level, apply the
   reweighting as a bound under two assumptions: the buy-to-let possession rate equals the
   owner-occupier rate, and the buy-to-let possession rate is three times the owner-occupier
   rate. Report Q(Y) under both.
4. Moving boundary. (a) Recompute Q on a pre-boundary basis, comparing 2009 with 2014 and 2015
   and excluding all quarters from 2016Q2 onward. (b) Test each book's log possessions per
   arrears case for a level break at 2016Q2 against a linear trend, and report the break
   magnitude and its interval for each book separately.
5. Geographic bound. Adversarially move a fraction f of the regulated book's possessions into
   the non-regulated numerator, subtracting the same absolute count from the regulated
   numerator, for f in {0, 0.05, 0.10, 0.15}, standing in for the unobservable Scotland and
   Northern Ireland component. Report Q(Y) at each f.
6. Securitisation scope. Repeat steps 1 to 3 with table 1.4 (unsecuritised only) and table 1.6
   (securitised only) in place of table 1.7.

Falsification condition.

- OVERTURNED if the 95 per cent interval for Q(Y) includes 1.0 in at least 2 of the 3
  comparison years under any one of: the severity-standardised specification of step 2 under
  either standard, the product-mix-standardised specification of step 3 under the equal-rate
  assumption, or the f = 0.10 geographic bound of step 5.
- OVERTURNED if the point estimate of Q(Y) falls below 1.5 in at least 2 of the 3 comparison
  years under the severity-standardised specification.
- OVERTURNED if the 2016Q2 break test finds an absolute break in the non-regulated book's log
  possessions per arrears case exceeding 0.35, a factor of about 1.42, while the regulated
  book's absolute break is below 0.15. The non-regulated book's episode parity would then be
  dated to the boundary change rather than to the absence of conduct regulation.
- WEAKENED if any of the above holds in exactly 1 of the 3 comparison years, or if Q(Y) under
  the securitised-only instrument of step 6 differs from the table 1.7 result by more than a
  factor of 2 in at least 2 of the 3 comparison years.
- SURVIVES otherwise.

Positive control. Synthetic two-book quarterly panel, 2007Q1 to 2025Q4, in which the regulated
and non-regulated books have identical true possession propensity conditional on severity band,
so the true Q is 1 by construction, and in which two confounds are imposed at known magnitude:
the non-regulated book's share in the 10 per cent or more band falls from 0.40 in 2009 to 0.12
in 2024, and 20 per cent of its accounts are reclassified into the regulated book at 2016Q2.
The unstandardised Q must then differ from 1 by a factor near 3. Run A5 unchanged. It must
return OVERTURNED, that is the severity-standardised interval for Q covering 1.0 and the
2016Q2 break in the non-regulated book exceeding 0.35.

Second control, real subpopulation. Restrict both books to the deepest published band, 10 per
cent or more in arrears, where the composition confound is largely removed by construction, and
confirm that the standardised Q moves toward 1 relative to the unstandardised Q by at least 25
per cent of the log distance.

Why it can fail. If the within-country contrast is a buy-to-let versus owner-occupier contrast,
or is dated to the March 2016 regulatory-boundary change, or does not survive the fact that the
instrument is a United Kingdom book while the claim is about England and Wales, then the second
headline is about product mix and definitional boundaries and carries no conduct-regulation
content. An interval on Q that covers 1.0 after severity standardisation would end that claim
outright.

---

## What the ADVERSARY expects to be argued back, and why it does not count

- That Irish counts are small so intervals are wide. Wide intervals are the finding, not an
  excuse; the count floor of 20 events is registered above and applies symmetrically.
- That the least-favourable cut is unrealistic. The grid contains only definitions published by
  the source agencies. If the paper wishes to exclude a cell it must exclude it before seeing
  the result and record the reason here as an appended amendment.
- That the crosswalk assumptions are conservative. The crosswalk file's own contents span 41 to
  108 days at the 1.5 per cent edge and 274 to 718 days at the 10 per cent edge. That spread is
  the object A1 and A2 price, not a nuisance to be waved through.
- That the United States leg is a sample so only ratios travel. Agreed, and every United States
  quantity in this register is a ratio or a probability.

## Amendments

None. Append below with date and reason.
