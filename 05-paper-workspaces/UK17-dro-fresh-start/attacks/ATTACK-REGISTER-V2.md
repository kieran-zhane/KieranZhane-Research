# UK-17 attack register, protocol v2

Written 2026-08-06 by the ADVERSARY under ADVERSARIAL-PROTOCOL-V2.md.
APPEND ONLY after this point. Amendments are appended with reasons, never overwritten.

Role separation. The author of this file has read SPEC.md, STAGE0.md, RESULTS.md,
manuscript/MANUSCRIPT.md, manuscript/response-to-reviewers.md,
data/raw/DATA-MANIFEST.md, the column headers and row counts of data/processed/*.csv,
and the text layer of manuscript/UK17.docx. The author has NOT opened code/*.py or
results/*.json. Nothing forbidden was opened.

Every attack below carries two positive controls. The ANALYST runs the attack unchanged
on a case built so the claim is FALSE and must obtain OVERTURNED, and on a case built so
the claim is TRUE and must obtain SURVIVES. An attack that fails either gate is
inadmissible and its claim is recorded as UNTESTED, which is not the same as true.

House rules for the ANALYST: shared venv
`/Users/kieranzhane/Desktop/Desktop - Kieran's MacBook Air/Portfolio/Summer 2026 Research/05-paper-workspaces/_shared-credit-data/.venv/bin/python`,
SEED = 0, deterministic, no pip installs, public data only, real computed numbers only.
Every synthetic construction below is seeded at 0 and must be written to
`results/attacks_v2_controls.json` alongside the attack output so the adjudication can
be replayed.

---

# PART ONE. AUDIT OF THE EXISTING ATTACKS

The paper carries eight pre-specified or pre-named adversarial elements. Four of them
were genuinely capable of contradicting the claim they tested and one of those actually
did, which is a materially better record than the wave-3 base rate. Four carry a
wave-3 signature. One pre-specified attack was never executed at all. The audit is
element by element.

## A. Genuinely capable, and one of them fired

**P1. The named abstract-carrying statistic (net-entry share), RESULTS Finding 0.**
CAPABLE, AND IT FAILED. The statistic was named before estimation, computed first in a
script the manuscript states contains no robustness checks, and returned a 95 per cent
interval of -89.1 to +111.1 per cent against a minimum detectable IVA offset of 9,628
orders on a DRO excess of 9,091. The paper reports it as unidentified and does not
repair it. This is the single clearest instance in the reverified corpus of a
pre-registered headline dying in the open. No signature.

**P2. Fit-window sweep, nine windows, RESULTS Finding 2 / manuscript Table 4.**
CAPABLE. One cell (2023-01, fifteen months) returned +6.0 per cent with an interval of
-5,270 to +9,084 that cannot reject zero, and the paper carries it into the abstract.
The attack could and did produce a weakening. SIGNATURE PRESENT NONETHELESS: the
candidate list is hand-written and its cadence is irregular. Annual January starts run
2015 through 2019, then the list jumps to 2021-06, 2022-01, 2022-07, 2023-01. There is
no start between 2019-01 and 2021-06 other than the COVID hole, no start between
2022-01 and 2022-07 at either end of a six-month gap that is elsewhere twelve, and
nothing shorter than fifteen months although the design admits shorter. The abstract's
phrase "the least favourable is a fifteen-month fit window at 6.0 per cent" is
therefore a minimum over a hand-picked set, which is the exact defect the protocol
names as this programme's most frequent. Attack A1 below replaces the list with a
derived one.

**P3. Placebo distribution, six fake April reforms, RESULTS Finding 2 / Table 6.**
CAPABLE, AND IT FIRED. Three of six intervals exclude zero and the paper states the
consequence in the abstract and in Section 6.5, namely that every nominal interval in
the paper understates the true uncertainty. SIGNATURE PRESENT: the six dates are
hand-written and are all Aprils, six cells of a space of roughly a hundred admissible
fake-reform months. The certifying statistics, "3.12 placebo standard deviations" and
"13.2 percentage points above the largest placebo", are computed on six hand-chosen
points. Attack A6 below derives the placebo space.

**P4. Common-distress-shock comparators, RESULTS Finding 3, Northern Ireland leg.**
CAPABLE. The twelve-month Northern Ireland difference-in-differences returned
x1.021 [0.835, 1.248], a null, and the paper reports it rather than dropping the
horizon. No signature on this leg.

## B. Wave-3 signatures

**P5. The out-of-sample sign diagnostic, manuscript Section 4.4.**
UNFAILABLE IN THE DIRECTION THAT MATTERS, AND ALREADY CAUGHT. The prior red team
established that the rule is post hoc, appears in no design document, is computed after
the quantities it screens, and correlates with them at Spearman 0.983 and Pearson 0.996,
so it can only ever delete low estimates. Its threshold, flag when G_f is at or below
zero, is chosen rather than derived. The demotion is correct and is reported honestly.
RESIDUE: the abstract still carries "the least favourable that survives an out-of-sample
sign diagnostic is a cubic trend on the primary window at 6,421 orders", which is a
minimum defined by the device the same sentence says is not a filter. A number a reader
takes away is still defined by a demoted rule. Attack A1 replaces it with a derived
minimum that does not use G_f at all.

**P6. Trend-order extension, three orders, RESULTS M3 / manuscript Table 5a.**
CAPABLE BUT TRUNCATED, AND THE TRUNCATION IS EXACTLY WHERE THE NUMBER WOULD FALL. The
extension was run only at the twelve-month post window and only on the ninety-six-month
fit window. The pipeline demonstrably varies post-window length across six values
(Table 3) and trend order across three (Table 5a), so a six-by-three cross of eighteen
cells exists in the dimensions the pipeline already computes. Eight of the eighteen are
reported. The ten that are not include the corner that carries the paper's persistence
claim. This is the UK-35 signature reproduced one level down inside a fix for the same
defect class: the earlier fix added trend order to the fit-window sweep and did not add
it to the post-window sweep. Read off the paper's own published numbers, the cubic
projects 57,526 orders for 2025-04 to 2026-06 against a linear 47,325, which would put
the twenty-seven-month excess near 8,836 rather than 21,707 and the per-month figure
near 327 rather than 804. The attack is live and is registered as A2.

**P7. The June 2024 ceiling check, RESULTS Finding 4 / manuscript Section 5.7.**
CAPABLE IN PRINCIPLE, BUT ITS SUPPORTING COMPARISON IS UNCORRECTED FOR A CONFOUND THE
SAME SECTION MEASURES. The ceiling step could have returned positive and did not. The
comparison that carries the argument in the introduction and the abstract's framing,
"the three-month fee-only window gives 897 extra orders a month against a pooled
twelve-month figure of 758", does not net off the 600 orders that the same section
measures as deferred out of March 2024 and that must land inside the fee-only quarter.
The two auxiliary checks are computed independently and never crossed. On the paper's
own numbers, netting the deferral moves the fee-only proportional excess from +29.9 to
about +23.2 per cent against a deferral-netted pooled figure of about +23.1, which
removes the margin the argument rests on. Registered as A3.

**P8. Breathing Space as the decisive control, RESULTS Finding 3.**
ROLE REVERSAL, AND A DIFFERENT ESTIMATOR FROM THE TREATED SERIES. SPEC.md registers
"Breathing Space recomposition" as one of four pre-specified attacks on the
abstract-carrying statistic. The paper never runs it as an attack. The series appears
instead as the control the paper calls "the sharpest available" and "decisive". A series
pre-registered as a threat and delivered as the defence cannot fail as the attack it was
registered as. Separately, the difference-in-differences of 1.401 divides a raw ratio by
a raw ratio: the DRO side is 1.396, the untrended figure that Section 5.4 spends its
length removing, not the counterfactual-adjusted 1.247, and the control side is
certified flat by a ratio of totals while the paper's own note says the ITS on that
series over-predicts by -18.8 per cent because it was still ramping through the fit
window. The control is handled by an estimator the paper rejects for it. Registered as
A4.

**P9. The deprivation-gradient null, RESULTS Finding 6 / manuscript Section 5.8.**
NO POSITIVE CONTROL. The Poisson growth model with the prior year's count as an offset
has never been shown to detect a deprivation gradient of any size on this panel. The
reform year gives z = 1.75, the placebo year z = 0.91, the following year z = -0.12: the
instrument has not fired anywhere it has been pointed. UK-36 is the programme's own
model for what licenses reading a null, a deprivation gradient firing at a rate ratio of
2.04, and there is no analogue here. The reported MDE of 2.97 per cent per standard
deviation is moreover computed by the same machinery the placebo test shows returns
intervals that are too narrow, so it is an underestimate of what the design can actually
detect. Registered as A5.

## C. Registered and not executed

**P10. The November 2025 administrative change.** SPEC.md guardrails name four attacks
on the abstract-carrying statistic: seasonality, the June 2024 ceiling, Breathing Space
recomposition, and "the administrative-system change of November 2025 (registration
backlog note in the IVA publication)". The fourth is disposed of by assertion in both
RESULTS and the manuscript, on the ground that it "falls outside the headline window".
The headline window is twelve months, but the persistence claim runs to 2026-06,
thirteen months past the change, and the paper's own Breathing Space series carries an
unexplained level break from 2025-12 that the paper flags and does not test. An attack
declared out of scope by assertion is not an attack. Folded into A2 as a required leg.

## D. What is genuinely clean, stated plainly because it is a real result

**Withdrawal completeness. PASS, repository-wide.** A grep of RESULTS.md, SPEC.md,
STAGE0.md, MANUSCRIPT.md, response-to-reviewers.md, cover-letter.md and the extracted
text layer of UK17.docx for the six withdrawn items returns no surviving instance
outside a withdrawal or correction context. "58.2" survives once in each of RESULTS and
the manuscript, in both cases inside the row of Table 12 that is labelled withdrawn and
argued against in the surrounding paragraph. "2.39", "5,314" and "pre-committed"
likewise. The docx counts match the markdown counts exactly. Wave 3 produced at least
three claims recorded as withdrawn that survived verbatim elsewhere; this paper produced
none.

**Deliverable fidelity. PASS.** The abstract in manuscript/UK17.docx is byte-identical
to the abstract in MANUSCRIPT.md, 2,307 characters, and neither file contains an em dash
or an en dash.

**Internal arithmetic. PASS on every check available without opening code.** The
ninety-six-month fit sample reconciles (111 months January 2015 to March 2024, less the
fifteen-month COVID block). The parameter counts reconcile (18, 19, 20 against residual
degrees of freedom 78, 77, 76). MDE equals half the interval width throughout (1,709
against 1,714; 8,863 against 8,895; 9,628 against 9,689). The persistence table ties to
the diagnostic table (9,091 plus 12,616 equals 21,707; 45,925 plus 59,941 equals 105,866
against a twenty-seven-month actual of 105,843 implied by Table 3). The three
attribution factors, the menu-adjusted changes, the placebo mean and standard deviation,
the 3.12 standard deviations, the 122.6 per cent cross-sectional share, the 1.77
pre-reform rate ratio and the 93.4 per cent deferral retention all reproduce from the
published inputs.

**One trivial disclosure defect.** The minimum detectable IVA offset is printed as 9,627
three times and 9,628 seven times across RESULTS and the manuscript. One quantity, two
numbers. Not material, but it should be made one number before submission.

## Audit conclusion

Four of the eight executed elements were capable of contradicting the claim they tested
and two of them did. That is not a paper whose attacks were uniformly decorative. But
three of the four capable ones report their headline number as a minimum over a
hand-written candidate list, the trend-order fix truncates the one dimension that
carries the persistence claim, the decisive control is a series pre-registered as an
attack, one pre-specified attack was never run, and one null has no positive control.
The paper is honest about what it found. It is not yet verified to the v2 standard, and
the six attacks below decide that.

---

# PART TWO. REGISTERED ATTACKS

Claims are attacked in the order of what a reader takes away. C1 and C2 are the
abstract's arithmetic headline. C3 is the claim that makes the paper a contribution
rather than a description. C4 to C6 are the supports that, if they fall, change what the
paper is.

Claim register:

- **C1.** 9,091 excess debt relief orders in the twelve months from April 2024,
  24.7 per cent above counterfactual, interval 7,409 to 10,864 (abstract, Section 5.2).
- **C2.** Across eleven one-at-a-time perturbations the excess ranges 2,605 to 11,896;
  the least favourable is +6.0 per cent and cannot reject zero; the least favourable
  unflagged is 6,421 orders with a lower bound of 408 (abstract, Section 5.4).
- **C3.** The effect is a permanent level shift, not a cleared queue: twenty-seven
  months on the excess is still 804 orders a month and +25.8 per cent, so the
  acceleration component is bounded near zero (abstract, Section 5.3, contribution two).
- **C4.** The twelve-month headline is fee-attributable despite pooling the June 2024
  eligibility expansion: the ceiling step is -4.1 per cent and the three-month fee-only
  window gives 897 orders a month against a pooled 758 (Section 5.7, contribution three).
- **C5.** A common contemporaneous distress shock is rejected, decisively by Breathing
  Space at a difference-in-differences of 1.401 [1.377, 1.425] against a minimum
  detectable ratio of 1.024 (Section 5.5, contribution four).
- **C6.** The fee did not bind detectably harder in deprived areas: reform-specific
  gradient +0.57 per cent per standard deviation, z = 0.38, against an MDE of 2.97 per
  cent per standard deviation (Section 5.8, and the answer offered to the ordeal
  literature in Section 2.3).

---

## A1. The specification space is larger than two dimensions, and the reported envelope is a minimum over a hand-written list

**Attacks C2, and through C2 the credibility of C1.**

**Confound.** The estimator has at least eight free choices. The reported envelope varies
two of them. If the six that are held fixed move the estimate as much as trend order did
(2,670 orders on the primary window), the published range of 2,605 to 11,896 is not the
range of the design, and the abstract's least-favourable numbers are artefacts of which
cells were written down.

**Exact computation.**

1. DERIVE the dimension set programmatically. Read the signature of the estimator entry
   point in `code/common.py` and enumerate every keyword argument. Read
   `code/03_attack.py` and `code/9x_redteam_fixes.py` and enumerate every literal that
   appears as a loop variable or as an argument overridden away from its default. The
   union is the dimension set D. Print D and its cardinality. Do not add or remove a
   dimension by hand. The expected members, stated here so a discrepancy is visible and
   not so the ANALYST can substitute them for the derivation, are: fit-window start,
   trend order, COVID drop block, HAC lag length, the set of pre-entered dated steps, the
   March-2024 announcement indicator, the working-day term, the seasonality
   parameterisation, and the outcome series (NSA or X-13 SA).

2. DERIVE the candidate values for each dimension mechanically:
   - fit-window start: every calendar month m in the DRO series such that the fit sample
     [m, 2024-03] minus the COVID block leaves n_F at least 2p, where p is the parameter
     count of the cell. Enumerate from 2009-04 forward. Print the count.
   - trend order: 1 to K, where K is the largest order for which the design matrix
     condition number on the primary window stays below 1e12.
   - COVID drop block: the cross of start in the observed months of 2020 and end in the
     observed months of 2020 to 2021 for which the block is contiguous and at most
     twenty-four months, plus the no-drop cell. Enumerate; do not list.
   - HAC lags: 0 to 2 times the Newey-West automatic bandwidth
     floor(4 (n_F/100)^(2/9)), in steps of 1.
   - pre-entered dated step set: all 2^k subsets of the k steps found in the code.
   - announcement indicator, working-day term, outcome series: the binary or enumerated
     values found in the code.
   - seasonality parameterisation: every value the code implements, evaluated
     independently of window length wherever the cell is identified.

3. Build the ONE-AT-A-TIME set S: from the primary specification, vary exactly one
   dimension to each of its other derived values. Retain a cell only if its residual
   degrees of freedom are at least p, its design matrix condition number is below 1e12
   and its forward projection is finite. Print the number retained and the number
   dropped, with reasons.

4. On every cell in S compute the twelve-month excess, its seeded bootstrap 95 per cent
   interval at 4,000 draws and its proportional excess. Print the winning and losing cell
   identifiers beside every reported number. Do not compute G_f and do not use it.

**Falsification condition.** Let m = min over S of the point excess and let z = the
share of cells in S whose 95 per cent interval contains zero. The published values are
m = 2,605 and z = 1/11 = 0.091.

- OVERTURNED if m is at or below 0, or if z is at or above 0.25.
- WEAKENED if m is in (0, 2,605), or if z is in [0.10, 0.25).
- SURVIVES if m is at or above 2,605 and z is below 0.10.

Thresholds are derived from the published claim itself: 2,605 is the published minimum,
0.091 is the published zero-spanning share, and the bands are that share doubled and
that share times 2.75 (one cell, two to three cells, four or more cells out of eleven,
rescaled to the derived cell count).

**Positive control, claim FALSE.** Fit the primary specification to 2015-01 to 2026-06
with the fee and ceiling steps omitted, take the fitted mean path, and draw a synthetic
DRO series from the gamma-Poisson at the fitted dispersion, seed 0. There is no reform
effect by construction. Run A1 unchanged. It MUST return OVERTURNED.

**Positive control, claim TRUE.** The same construction, then multiply the fitted mean
by 1.247 for every month from 2024-04 onward before drawing, seed 0. A 24.7 per cent
level shift exists by construction. Run A1 unchanged. It MUST return SURVIVES.

---

## A2. The persistence claim is computed in one corner of a cross the pipeline already varies

**Attacks C3, the paper's second stated contribution and the load-bearing argument that
this is a price effect and not a cleared queue.**

**Confound.** The twenty-seven-month excess is a log-linear trend extrapolated
twenty-seven months beyond the fit window. If the true pre-period process was
accelerating, and the calendar-year growth rates of +20.3, +30.9 and +36.4 per cent for
2022, 2023 and 2024 are consistent with acceleration, then a log-linear counterfactual
under-projects by an amount that grows with horizon, and persistence is manufactured by
the functional form. The paper has already shown that trend order costs 2,670 orders at
twelve months. It has never computed the twenty-seven-month figure under any trend order
other than linear. Separately, months from 2025-12 onward sit after the November 2025
administrative change that SPEC.md registered as an attack and no one ran.

**Exact computation.**

1. Derive the post-window candidate set from the code, not by hand: every post-window
   end month the pipeline evaluates in `code/02_headline.py` and `code/03_attack.py`,
   which is expected to be six values. Derive the trend-order set as in A1. Compute the
   full cross on the primary ninety-six-month fit window. Retain cells by the same
   admissibility rule as A1. Print every cell.
2. For the longest post window, repeat the cross with all months from 2025-12 onward
   dropped from the evaluation, and separately with a step indicator for 2025-12 entered
   in the projection. Report both.
3. For each trend order t, report E27(t), the per-month figure E27(t)/27, the proportional
   excess, the 95 per cent interval, and r(t) = (E27(t)/27) / (E12(t)/12).

Published values under linear: E27 = 21,707, per month 804, +25.8 per cent, r = 1.061.

**Falsification condition.**

- OVERTURNED if for any admissible trend order the twenty-seven-month excess has a
  95 per cent interval containing zero, or if min over t of r(t) is below 0.50, or if
  min over t of E27(t)/27 is below 402 orders a month.
- WEAKENED if min over t of E27(t)/27 is in [402, 500) while every interval excludes
  zero, or if min over t of r(t) is in [0.50, 0.80).
- SURVIVES if for every admissible t the twenty-seven-month interval excludes zero,
  E27(t)/27 is at or above 500 and r(t) is at or above 0.80.

Thresholds are derived from the published numbers: 402 is half the published 804, 500 is
the published 804 less half the published twelve-month-to-twenty-seven-month gap rounded
to the nearest hundred, 0.80 and 0.50 are four fifths and one half of parity, and parity
is what "the excess does not decay" means.

**Positive control, claim FALSE (pure pull-forward).** Take the primary counterfactual
mean path over 2024-04 to 2026-06. Add 9,091 orders distributed across months 1 to 12 in
proportion to the counterfactual, and subtract 9,091 across months 13 to 27 in the same
proportion, so the reform moves orders forward and repays them exactly. Draw at the
fitted dispersion, seed 0. The level shift is zero by construction and the queue is
cleared. Run A2 unchanged. It MUST return OVERTURNED.

**Positive control, claim TRUE (permanent level shift).** The same mean path multiplied
by 1.247 for all twenty-seven post months, drawn at the fitted dispersion, seed 0. Run
A2 unchanged. It MUST return SURVIVES.

---

## A3. The fee-only window is not deferral-adjusted, and the ceiling step is identified off two steps two months apart

**Attacks C4.**

**Confound.** Two independent problems, both testable. First, the comparison that
licenses "the ceiling adds nothing", that the fee-only quarter yields more per month
than the pooled year, does not remove the 600 orders the same section measures as
deferred out of March 2024, all of which must land inside the fee-only quarter and none
of which is a fee effect on the margin the comparison is about. Second, the ceiling step
is estimated in a joint model in which it sits two months after the fee step on a monthly
series; the two step columns are near-collinear and the partialling that produces
-4.1 per cent may not be identified. Neither the collinearity nor the deferral is
reported.

**Exact computation.**

1. Deferral leg. Recompute the March-2024 shortfall D under the primary specification
   rather than the 2015-01 to 2024-02 variant used in Section 5.7, and report both.
   Derive the landing grid from the pipeline's own post-window granularity: for each
   h in the set of post-window lengths the code evaluates, allocate D across the first h
   post-treatment months in proportion to those months' observed excesses. For each h
   compute
   p3'(h) = (E3 - D3(h)) / C3 and p12'(h) = (E12 - D) / C12,
   where D3(h) is the part of D landing in April to June 2024, and
   R(h) = p3'(h) / p12'(h).
   Published unadjusted R = 29.9 / 24.7 = 1.211.
2. Collinearity leg. Refit the full-sample joint dated-step model over the derived cross
   of pre-entered step subsets (all 2^k), announcement indicator in or out, and trend
   order, retaining admissible cells by the A1 rule. For each cell report the fee step,
   the ceiling step, both 95 per cent intervals, and the variance inflation factor
   between the fee and ceiling step columns.

**Falsification condition.**

- OVERTURNED if R(h) is below 1.00 for the h at which all of D lands inside the fee-only
  quarter, or if in at least 25 per cent of admissible joint-model cells the ceiling
  step's 95 per cent interval lies wholly above zero, or if the fee step point estimate
  falls below +15 per cent in any admissible cell whose fee-ceiling VIF is below 10.
- WEAKENED if R(h) is in [1.00, 1.10) for any h at or below three months, or if the
  ceiling step point estimate is positive in at least 25 per cent of admissible cells.
- SURVIVES if R(h) is at or above 1.10 for every h in the derived grid and the ceiling
  step interval contains zero in every admissible cell.

The 1.10 threshold is derived as parity plus half the published excess over parity,
1 + (1.211 - 1)/2 = 1.106, rounded down.

**Positive control, claim FALSE.** Synthetic series with a fee step of +25 per cent from
2024-04 and a genuine ceiling step of +20 per cent from 2024-07 on the primary
counterfactual mean path, no deferral, drawn at the fitted dispersion, seed 0. The
twelve-month headline is then not fee-attributable by construction. Run A3 unchanged. It
MUST return OVERTURNED.

**Positive control, claim TRUE.** Synthetic series with a fee step of +30 per cent from
2024-04 decaying log-linearly to +24 per cent by month twelve and holding, a ceiling
step of exactly zero, and 600 orders moved from March 2024 into April 2024, drawn at the
fitted dispersion, seed 0. The claim holds by construction and the deferral is present
for the attack to remove. Run A3 unchanged. It MUST return SURVIVES.

---

## A4. The decisive control is compared on a different estimator from the treated series

**Attacks C5.**

**Confound.** The difference-in-differences of 1.401 divides the RAW DRO ratio of 1.396
by the RAW Breathing Space ratio of 0.997. The DRO numerator therefore contains the
entire pre-existing trend that Section 5.4 exists to remove; the trend-adjusted ratio is
45,925 / 36,834 = 1.247. The denominator certifies the control as flat with a ratio of
totals, on a series the paper's own note says the ITS over-predicts by -18.8 per cent
because it was still ramping through the fit window, and whose annual totals of 70,787,
88,390, 89,020 and 89,130 describe a series that saturated in 2023 and would be flat in
2024 whatever distress did. A control that is flat because it has saturated cannot
certify that advice demand was flat.

**Exact computation.**

1. Derive the admissible Breathing Space fit windows: every start month s from 2021-05
   to 2023-03 such that the fitted model's trend coefficient over the first half of the
   fit sample and over the second half are not significantly different at 5 per cent
   (a ramp test). If the set is empty, record the control as unusable under the shared
   estimator and say so.
2. For each admissible s, fit the shared estimator to Breathing Space and compute the
   control's counterfactual ratio B = actual / counterfactual over the matched
   twelve-month post window.
3. Form the trend-adjusted difference-in-differences
   DiD* = (45,925 / C_DRO) / B, with a seeded 4,000-draw interval that draws both
   numerator and denominator from their own fitted parameter and overdispersion
   distributions, and an 80 per cent-power minimum detectable ratio on the same scale.
4. Run steps 1 to 3 for the Scotland and Northern Ireland comparators under the identical
   estimator so all three controls are reported on one scale, and print the estimator and
   window used for each beside its number.

**Falsification condition.** The trend-adjusted DRO effect is 1.247, so a
difference-in-differences that retains at least half of it on the log scale is
exp(0.5 ln 1.247) = 1.117, which sets the threshold at 1.12.

- OVERTURNED if the control's own counterfactual ratio B falls outside [0.893, 1.12]
  (that is, the control is not flat once its own trend is removed and cannot certify
  flat advice demand), or if the 95 per cent interval on DiD* contains 1.00.
- WEAKENED if DiD* is below 1.12 while its interval excludes 1.00, or if the ramp test
  admits no fit window so the control can only be used raw.
- SURVIVES if DiD* is at or above 1.12, its interval excludes 1.00, and B lies in
  [0.893, 1.12].

**Positive control, claim FALSE (a genuine common distress shock).** Take the fitted
counterfactual mean paths of the DRO series and the Breathing Space series, apply the
SAME +24.7 per cent multiplicative shock to both from 2024-04, draw each at its own
fitted dispersion, seed 0. The confound is real by construction. Run A4 unchanged. It
MUST return OVERTURNED.

**Positive control, claim TRUE (a price effect only).** The same two mean paths, with
+24.7 per cent applied to the DRO series from 2024-04 and exactly zero applied to
Breathing Space, drawn at their own dispersions, seed 0. Run A4 unchanged. It MUST
return SURVIVES.

---

## A5. The deprivation-gradient null has never been shown to be capable of detecting a gradient

**Attacks C6.**

**Confound.** The growth model carries the prior year's count as an offset. Deprived
authorities have higher prior counts by construction, so the offset absorbs the level
signal the deprivation score would otherwise carry, and the model may be structurally
unable to detect a proportional gradient of the size the paper says it could. The
instrument has returned z = 1.75, 0.91 and -0.12 on the three years it has been pointed
at and has never fired. The reported MDE of 2.97 per cent per standard deviation is
produced by machinery the paper's own placebo test shows returns intervals that are too
narrow, so it is an underestimate of what the design can actually resolve.

**Exact computation.**

1. Refit the published reform-specific gradient model exactly as Section 4.5 specifies
   and record Delta and z(Delta). This step exists so the positive controls bite.
2. Empirical MDE ladder. On the observed `data/processed/la_panel.csv`, for a ladder of
   true gradients derived as the deciles of the absolute theta values found in step 3
   plus zero, construct synthetic 2024 DRO counts
   N*_i ~ Poisson(N_{i,2023} g exp(theta z_i)) at seed 0, with g fixed so the national
   total matches the observed 2024 total. Fit the identical difference-of-gradients model
   with the placebo year left at its observed values. Record the smallest theta at which
   |z(Delta)| reaches 1.96. Call it MDE_emp.
3. Live-instrument scan. Derive the candidate space from the panel columns
   programmatically: every adjacent-year pair (2015-16 through 2024-25) crossed with
   every instrument prefix present in the file (dro, bnk, iva, tot). This is expected to
   be forty cells. Fit the same single-year gradient model on each and print theta and z.
   Record F, the number of cells with |z| at or above 1.96.

**Falsification condition.** Under a true null the expected number of firing cells among
forty at a 5 per cent level is two, and the binomial upper tail gives P(F >= 6) below
0.05, so six is the smallest count distinguishable from chance.

- OVERTURNED if |z(Delta)| from step 1 is at or above 1.96 on the case being run, or if
  MDE_emp exceeds 4.46 per cent per standard deviation (1.5 times the reported 2.97), or
  if F is at or below 2 (the instrument fires no more often than chance and the null is a
  dead instrument, so C6 is UNTESTED rather than true).
- WEAKENED if MDE_emp is in (2.97, 4.46], or if F is in [3, 5].
- SURVIVES if |z(Delta)| is below 1.96, MDE_emp is at or below 2.97 and F is at least 6.

**Positive control, claim FALSE.** Replace the 2024 DRO column of the panel with
N*_i ~ Poisson(N_{i,2023} g exp(0.06 z_i)) at seed 0, g fixed to preserve the national
total; leave every other column observed so the live-instrument scan is untouched. A
reform-specific gradient of 6 per cent per standard deviation, twice the reported MDE,
exists by construction. Run A5 unchanged. It MUST return OVERTURNED.

**Positive control, claim TRUE.** Replace the 2024 DRO column with
N*_i ~ Poisson(N_{i,2023} g) at seed 0, gradient exactly zero, g fixed to preserve the
national total; leave every other column observed. Run A5 unchanged. It MUST return
SURVIVES.

---

## A6. The placebo distribution is six hand-chosen Aprils

**Attacks C1 directly, by testing whether the reform is distinguishable from the noise
of its own machinery.**

**Confound.** The certifying statistics, "3.12 placebo standard deviations above the
mean" and "13.2 percentage points above the largest placebo", are computed on six
hand-written dates, all Aprils, drawn from a space of roughly a hundred admissible fake
reform months. A placebo set that happens to omit the months on which the machinery
misbehaves overstates the clear space by an unknown amount, and this machinery is already
known to misbehave on half the placebos that were run.

**Exact computation.**

1. Derive the placebo space P programmatically: every month tau in the DRO series such
   that (a) the fit sample from the primary start to tau minus one, less the COVID block,
   leaves n_F at least 2p; (b) the twelve-month evaluation window ending before 2024-03
   contains no month of the COVID block; (c) tau is at least three months away from every
   real dated reform in the pipeline's step set and from 2024-04. Print |P| and the
   exclusion reason for every month rejected. Do not restrict to April and do not list
   dates by hand.
2. On every tau in P run the primary specification unchanged and record the twelve-month
   proportional excess and its seeded interval.
3. Report the empirical distribution: mean, standard deviation, maximum, 95th and 99th
   percentiles, the share of intervals excluding zero, and the percentile rank of the
   true +24.7 per cent within it.

**Falsification condition.** Let q95 and q99 be the 95th and 99th percentiles of the
derived placebo proportional-excess distribution and M its maximum.

- OVERTURNED if +24.7 per cent is at or below q95, or if at least 5 per cent of derived
  placebos exceed +24.7 per cent.
- WEAKENED if +24.7 per cent lies strictly between q95 and q99, or if M exceeds
  +18.1 per cent.
- SURVIVES if +24.7 per cent exceeds q99 and M is at or below +18.1 per cent.

The 18.1 threshold is derived from the published claim: the paper claims 13.2 percentage
points of clear space above its largest placebo of +11.5; halving the claimed clear space
gives a largest tolerable placebo of 24.7 - 6.6 = 18.1.

**Positive control, claim FALSE.** The no-step synthetic series of A1's claim-false
control (fitted 2015-01 to 2026-06 with the fee and ceiling steps omitted, drawn at the
fitted dispersion, seed 0). April 2024 is then a placebo like any other. Run A6
unchanged. It MUST return OVERTURNED.

**Positive control, claim TRUE.** The same series with a +24.7 per cent step imposed from
2024-04 before drawing, seed 0. Run A6 unchanged. It MUST return SURVIVES.

---

# PART THREE. MANDATED MECHANICAL CHECKS

**M-A. Withdrawal sweep, repository-wide.** Already run by the ADVERSARY over all
markdown and the docx text layer: PASS, no surviving instance of any withdrawn claim
outside a withdrawal context. The ANALYST re-runs it over `code/` and `results/` as well,
which the ADVERSARY could not open. OVERTURNED if any withdrawn number is emitted as a
live value by any script or appears in any JSON key or comment presented as current.

**M-B. Methods against code.** For every statistic named in Sections 4.1 to 4.5, record
the script and line that computes it and confirm agreement on scale, estimator and
window. Named targets, chosen because each is a place where a wave-3 defect would hide:
the ninety-six-month fit sample and the exact COVID drop bounds; the Bartlett weights
1 - l/7 at six lags; the dispersion floor max{1, .}; the gamma parameterisation
Gamma(mu/(phi-1), phi-1), which must deliver Var = phi mu and not phi^2 mu; the MDE
definition 1.96 sd(E); the claim that the primary and sweep runs differ only in
bootstrap draws; and the claim in Appendix A that the four analysis scripts reproduce
byte-identical output. OVERTURNED if any disagreement changes a number quoted in the
abstract by more than 1 per cent.

**M-C. Consistency.** The minimum detectable IVA offset is printed as both 9,627 and
9,628. Resolve to one number and correct both files.

---

# PART FOUR. CLAIMS RECORDED AS UNTESTABLE, NOT REGISTERED

Two claims are deliberately not given attacks, because no attack on them could return a
verdict that makes the paper wrong, and registering a decorative attack is the defect
this protocol exists to remove.

**U1. The net-entry share is not identified (abstract, Section 5.1).** Every attack
available would widen the interval further, because the placebo evidence says the
intervals are too narrow and a wider interval makes the non-identification more certain.
An attack that can only confirm is not an attack. The claim stands as reported.

**U2. The supply-side description (Section 5.10).** The paper explicitly declines to
attribute the two Herfindahl movements to any cause and reports them as published counts.
There is no causal claim to overturn. If a later draft attributes the movement, this
entry must be reopened.

---

END OF REGISTER AS AT 2026-08-06. APPEND ONLY BELOW THIS LINE.
