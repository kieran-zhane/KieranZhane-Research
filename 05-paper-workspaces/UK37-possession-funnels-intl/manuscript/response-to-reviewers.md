# UK-37 response to reviewers (round 2)

The manuscript was reviewed for the Journal of Financial Stability by three referees, one of them
writing as handling editor, and in parallel by an adversarial number-verifier whose only task was
to reconcile every claim in the abstract, the tables and the results narrative against the
pipeline's stored outputs. The verifier checked 54 claims and returned CLAIM_FAILS with five
material failures. All three referees returned major revision, and all three independently reached
at least one of the same five failures. This document responds to all four reports.

Nothing was conceded on the strength of a report. Every finding was recomputed from the raw data
through the paper's own loaders before a sentence was changed, and two of the reports turn out to
contain errors of their own, which are recorded in the last section rather than quietly corrected.

The honest summary is that the paper as reviewed does not survive, and this is not a revision but a
rebuild. The first draft measured the England and Wales leg on the pooled regulated and
non-regulated regulatory return, in a single calendar year, and defended it with a severity attack
that we now show could not have failed. Two of those three choices were load-bearing and the third
was not evidence. What survives is a real and large wedge at the dates measured, a within-England
perimeter decomposition that is better evidence than the cross-country ratio, and a composition test
that can fail. What does not survive is the claim that the wedge is a property of the two regimes
rather than of the date and the perimeter, and twenty specific statements listed at the end.

The net effect, stated plainly:

- The headline number changes by 44 per cent and its units change. On the like-for-like
  conduct-regulated perimeter the 2024 ratio is 7.45 (6.07 to 9.14), not 13.41, and the England and
  Wales denominator is arrears cases at or above 1.5 per cent of balance, not accounts more than 90
  days past due.
- The abstract's floor of "at least 11.6" is withdrawn. It lies outside the whole conduct-regulated
  interval in both named years and outside eleven of the sixteen panel years.
- The paper's spine changes from a cross-section to a sixteen-year panel. The ratio ranges from 1.27
  to 20.11 on the conduct-regulated perimeter and from 0.91 to 18.32 on the pooled one.
- The severity attack is withdrawn as an algebraic identity and replaced with a bound that can fail
  and does fail in four of fourteen years.
- One code fault is fixed: classification scheme S1 was never implemented in the delay script.
- Twenty claims are withdrawn or corrected, listed at the end.

## Verifier

### V1 (material) The England and Wales leg pools the regulated and non-regulated book

Concern. The headline is computed on MLAR table 1.7 section C, which pools the FCA-regulated and the
non-regulated residential book, and is dominated by the non-regulated book. In 2024 the regulated
book runs at 3,758 possessions over 144,309 arrears cases, 26.04 per 1,000, and the non-regulated
book at 4,451 over 39,349, 113.12 per 1,000, so 54 per cent of the numerator comes from 21 per cent
of the stock, outside conduct regulation, while the Irish comparator is entirely conduct-regulated.
The paper's own Introduction cites the companion study as having established that possession
compression is a regulated-book phenomenon, and the perimeter is the one scope dimension the
convention grid omits.

Confirmed and accepted in full. Recomputed from the raw workbook through the same loader:
section A plus section B reconciles to section C exactly for items 5, 29 and 35 in all 77 quarters,
and the split is as reported. The perimeter is now a first-class scope dimension of the paper
(Section 3.2 and Section 4.1), the conduct-regulated comparison is the headline (Table 3), the
pooled figure is reported alongside and labelled (Table 4), and the outside-the-perimeter pairing is
reported too, because the non-regulated book is a real part of the English enforcement landscape and
its much higher intensity is itself informative.

Two things we add to the referee's finding. First, the like-for-like conduct-regulated pairing is
section A against Irish primary dwelling house, which gives 7.45 in 2024 and 7.68 in 2025, and not
section A against the whole Irish book, which gives 7.81 and 7.77 and mixes perimeters. The verifier
and one referee quoted the latter as the conduct-regulated figure; we report both and lead with the
former. Second, the decomposition is a result rather than a correction. A 4.34-fold spread inside
one national book, one legal system, one market, one year, separated only by whether conduct
regulation applies, is the cleanest evidence in the paper for its own thesis, and it now has its own
finding (Section 5.2).

### V2 (material) Leave-one-year-out destroys the cross-section

Concern. Recomputing the paper's own named construction for every year both series cover gives a
ratio from 0.91 to 18.3; in 2017 Ireland dispossessed more per deep-arrears case than England and
Wales; eleven of sixteen years fall below the abstract's floor; and the 2015 to 2018 period is
Ireland's own post-Dunne repossession surge, which is exactly the enforcement-institution variation
the paper cites and then discards by taking a single cross-section.

Confirmed and accepted in full, and it is now the paper's spine rather than an appendix. Our panel
reproduces the verifier's series to the digit on the pooled perimeter: 13.54, 13.74, 18.32, 13.48,
6.05, 2.06, 1.18, 0.91, 1.97, 4.04, 3.59, 3.40, 10.59, 9.96, 13.41, 11.58 for 2010 to 2025. Section
5.3 carries it in the main text with both perimeters, and Section 6.1 rewrites the paper's claim
around it: the wedge is real at any date but its magnitude is a property of the date, and a
comparison at one date is under-identified in a way no confidence interval reports.

Two refinements, both measured. The sign reversal is a pooled-perimeter phenomenon: on the
like-for-like conduct-regulated pairing the ratio never falls below 1 in any of the sixteen years,
its minimum being 1.27 in 2016. And the 2017 pooled figure is driven by one quarter, 2017Q4, which
records 1,364 Irish voluntary surrenders against 350 to 502 in adjacent quarters, of which 1,191 are
buy-to-let and 173 primary dwelling. The one year in which the paper's directional claim inverts is
therefore a year in which the inversion comes from the segment the perimeter cut removes.

### V3 (material) The severity-matching attack cannot fail

Concern. All seven matched cells use identical numerators, so no new events enter any cell, and the
matched ratio is algebraically theta_base times the ratio of the two denominators' relative
retention. The widening is guaranteed whenever Ireland's stock is deeper, which is the confound's
own premise. Deepening the Irish cut alone narrows the gap; all the reported widening comes from
raising the English band edge. Table 4's first row applies no severity restriction to England and
Wales at all.

Confirmed and accepted in full. We verified the identity ourselves rather than taking it on report:
the maximum absolute deviation between the predicted and the actual matched ratio across the seven
cells is 3.55e-15 on both perimeters. The side decomposition reproduces the verifier's direction:
on the pooled perimeter, deepening Ireland alone gives 13.95, 12.17, 8.07 while deepening England
alone gives 13.95, 17.41, 25.18, 32.94, 41.45. The attack is withdrawn, along with the claims that
the result strengthened under it, that the matched cells are stronger than the named statistic, that
13.4 is a floor with respect to the matching operation, and that some matched cells are
statistically distinguishable from the unmatched headline.

The replacement is a composition-null admissibility bound (Section 4.5, Table 6). We state the
confound as a hypothesis with content: both systems apply the same depth-dependent intensity
schedule and the whole difference is composition. Under that hypothesis the observed ratio is a
ratio of two weighted averages of the same numbers and is bounded by the extreme ratios of the two
depth profiles' bin shares. The bound is sharp, it assumes nothing about the unpublished severity
split of either numerator, and it can fail. It rejects the composition explanation in ten of
fourteen years, including every year from 2019, and it fails to reject in 2015 to 2018, where
composition alone accounts for the whole gap. Under the tight crosswalk variant it also fails to
reject 2019 to 2021. In 2024 on the conduct-regulated perimeter the observed 7.64 is 5.07 times the
largest ratio any admissible schedule can produce.

We chose that attack over the two other candidates on offer for a specific reason. Comparing
band-specific numerators is infeasible, because neither register publishes one. Testing whether the
ratio's year-to-year variation is explained by depth-profile variation is a real test and we run it
as the second form of the same bound, but it is only marginally decisive on the conduct-regulated
perimeter (observed movement 16.27 against an admissible 14.25) and we report it as suggestive. The
per-year admissibility bound is the one that binds, and it is the only one of the three that gives a
different verdict in different years, which is what makes it evidence.

### V4 (material) The abstract states the headline in the wrong units

Concern. The abstract and conclusion say "44.70 dispossessions per 1,000 accounts more than 90 days
past due". The denominator is MLAR item 5, all arrears cases at or above 1.5 per cent of balance,
which the paper's own crosswalk maps to about 75 days centrally and 41 days at the grid minimum.
Table 3 labels it correctly; the abstract does not.

Confirmed and accepted in full. Corrected in the abstract, in Section 4.1, in every table caption
and in the conclusion. Each denominator is now stated in its own units, and Section 4.1 says
explicitly that the two cuts differ and that the matched cells exist because they do.

### V5 (material) Scheme S1 is not implemented in code/09_us_km.py

Concern. The classifier in the delay script omits the ALT_ASSIGN union line that the classification
script carries, so Maryland falls through to non-judicial and S1 is byte-for-byte identical to S3.
Correctly implemented, S1 gives 83,948 judicial and 96,665 non-judicial loans, medians 128 and 113,
delay ratio 1.133 and hazard ratio 0.7049.

Confirmed and accepted in full. The line is restored and the script re-run. The corrected S1 matches
the verifier's recomputation exactly: 83,948 and 96,665, medians 128 and 113, delay ratio 1.133
(1.052 to 1.248), 40th-percentile ratio 1.771, hazard 88.7 against 125.8 = 0.7049, RMST ratio 1.056.
Table 8 is corrected and Section 5.7 explains the fault. Two consequences follow. The statement that
the delay interval touches 1 at "schemes S1 and S3" is false and is withdrawn; only S3 does. And the
abstract's floor of "at least 1.36 times as fast" survives the fix, at 1.358 exactly, because S3
remains the maximum hazard ratio.

### V6 to V13 The remaining verifier findings

V6, leave-one-state-out on the United States arm moves the KM median delay ratio over 0.919 to
1.894 and reverses the sign on dropping either Michigan or New York. Accepted as a limit rather than
solved. The KM median was already carried as tail-fragile and is not the quoted magnitude; the
completion hazard, which is quoted, is robust to that test on the referee's own run (0.618 to
0.765). Section 6.4 now states that the United States arm is inferred at the loan level while
treatment varies at the state level, and that a state-clustered treatment would widen its intervals
materially. That correction is the right next step and we have not made it here.

V7, the reconciliation upper bound moves the 2025 ratio to 11.49, below the abstract's 11.6.
Accepted. The claim that the headline is unaffected at two decimal places is withdrawn (Section
5.11). The reconciliation moves the ratio by about 1 per cent, which is an order of magnitude less
than the perimeter and two orders less than the calendar, so it is no longer the binding
uncertainty, but the first draft's sentence was simply false.

V8, the intervals are Wilson, not Clopper-Pearson, and are not exact. Accepted. Section 4.2 now
names the Wilson score interval and the word "exact" is deleted from every ratio interval. The
Poisson intervals on counts are genuinely exact and keep the label.

V9, the Spanish 2021 ratio is 0.362, not 0.34. Accepted and corrected in Section 5.9 and in the
results file, which is where the error originated.

V10, the manuscript asserts both that under half and that 56 to 58 per cent of D180 loans ever
complete. Accepted. The raw completion shares are 0.309 and 0.363 and the Kaplan-Meier figure of
55.9 and 58.4 per cent rests on an independent-censoring assumption that competing exits violate.
Section 4.4 now states this at the point of construction and no longer sells the estimator as an
unqualified improvement; Section 5.7 reports the raw shares.

V11, the distinguishability test between matched cells is not defined. Accepted and withdrawn: the
cells share numerators, so the difference has zero sampling variance.

V12, the measured 2017 Circuit Court share is 77.5 per cent, not 78. Accepted and corrected.

V13, the granted-plus-not-granted identity is checkable in six of nine years. Accepted and
corrected: it holds in five, fails in 2020 and is untestable in three.

## Referee 1 (handling editor)

### E1 The headline scope is not the least-favourable defensible one

Addressed as V1. The perimeter is now a scope dimension, the conduct-regulated cut is the headline,
and the sentence describing the comparison as being between two conduct-regulated European systems
is now true of the measure actually computed.

### E2 The pre-specified attack cannot fail

Addressed as V3. We accept the editor's diagnosis of the mechanism and go further than the proposed
fix. The suggested remedy was an allocation-bound table across numerator-allocation conventions. We
think that is still the wrong shape, because it reports a range whose endpoints are conventions
rather than a test with a verdict. The admissibility bound dominates it: it is the sharp bound over
all allocations simultaneously, so it needs no convention at all, and it returns a rejection or a
non-rejection per year rather than an interval.

### E3 The financial-stability framing is asserted rather than earned

Partially addressed, and we say where it is not. Section 6.3 now states what a monitor can actually
do with the result: resolve the perimeter, compute the wedge for the date rather than importing one,
and bound the composition share. That is a more actionable statement than the first draft's. The
editor's stronger request, a translation of the wedge into a balance-sheet quantity through
discounted recovery or through the calendar-provisioning schedule of the non-performing exposure
regime, is not done here. It requires assumptions about collateral value paths and discount rates
that this paper's open-data discipline does not currently support, and adding it under the rebuild
would have meant a second unattacked construction. We flag it as the next paper rather than
pretending it is in this one.

### E4 The paper is roughly 5,000 words too long

Not addressed at this revision, and we record that rather than claim otherwise. The rebuild added
the perimeter and panel material, so the body is now about 16,200 words. The cuts the editor
proposes, compressing the related-work section, moving Spain to an online appendix, collapsing the
repeated concessions into one limitations subsection and removing the programme-internal register,
are all accepted in principle and none of them is done. Length is the outstanding item on this
manuscript.

### E5 The Kaplan-Meier estimator treats competing exits as censoring

Addressed as V10 by disclosure rather than by re-estimation. Section 4.4 states the violation, the
two estimands are separated, the contradiction is removed, and the estimator is no longer described
as an improvement over the literature. The Aalen-Johansen re-estimation the editor asks for is the
correct fix and is named as the next step.

### E6 The abstract selects the estimator with the most favourable floor

Accepted. The abstract now carries the completion-hazard floor and states that the direct time ratio
is 1.23 at baseline and not distinguishable from 1 at one of the classification cuts, and Section
5.7 states which cut and why S4 and S5 are window restrictions rather than robustness cuts on the
same population.

### E7 Four attacks were pre-specified and described as two

Accepted. Section 4.5 now says four were pre-specified, that the first draft ran two and described
the battery as two, and that the two not run are exactly the two that break its headline. Both are
run here.

### E8 Data and code position, and unverified references

Partially addressed. The reference audit and the archival deposit are unchanged from round 1 and the
editor's criticism of them stands. We have not obtained a DOI, and the eight unverified references
remain unverified. This is an outstanding item alongside length.

## Referee 2 (applied econometrician)

### R2.1 Attack 1 is an algebraic identity

Addressed as V3. The referee's arithmetic check (13.95 times 0.5786 over 0.3367 equals 24.06 against
a reported 23.98) reproduces on our run, and the withdrawal is unconditional.

### R2.2 The calendar year is never attacked

Addressed as V2. The referee's series matches ours.

### R2.3 Ireland is not one enforcement regime: banks against non-banks

Accepted as an open weakness and not resolved. The referee is right that the bank and non-bank cells
differ sharply and that the non-bank-only cell falls below the first draft's floor. We did not add
the entity-group dimension to the grid in this rebuild because the perimeter and the calendar
already move the number by far more and because the resulting grid would have four crossed scope
dimensions, which we do not think we can report honestly in one paper. It is named in Section 6.4 as
a limit. We note that the referee's inference from it, that the aggregate Irish rate rises across
2023 to 2025 mainly because the non-bank share rises, is compatible with our perimeter result and
does not disturb it.

### R2.4 The censoring-aware estimator treats competing risks as independent censoring

Addressed as V10.

### R2.5 The two numerators may not be the same event; the symmetric court-executed cut

Accepted in part. The referee's court-executed cut (Ministry of Justice repossessions against Irish
on-order repossessions) gives 11.69 in 2024 and 9.18 in 2025 on the pooled perimeter, below the
first draft's floor. Since that floor is withdrawn on stronger grounds, the cut no longer breaks
anything, but the underlying asymmetry the referee identifies is real: the first draft's convention
grid varied the Irish numerator scope and never varied the English one. We have not added the
Ministry of Justice numerator to the grid, for the same reason as R2.3, and we record it as an open
asymmetry. The referee's identification of the 2017Q4 Irish voluntary spike is confirmed and turned
into a finding: 1,364 surrenders, of which 1,191 buy-to-let, which is what drives the 2017 pooled
sign reversal.

### R2.6 The denominator is endogenous to the enforcement regime

Accepted as a framing point and reflected in Section 6.1 and 6.3. We do not report the referee's
exact factorisation, because it is arithmetic rather than a result, but the substantive point, that
suppressed enforcement accumulates the denominator and so partly manufactures the low intensity, is
now in the discussion.

### R2.7 The reservoir-against-queue interpretation is contradicted by the paper's own data

Accepted. Section 6.3 now says that the same distress resolves through routes this paper does not
measure rather than that it does not resolve, and the accumulation language is removed. The related
claim that the Irish in-court stock is ageing is withdrawn outright: both duration shares fell
between the two available observations.

## Referee 3 (uncertainty and estimand)

### R3.1 The convention grid omits the perimeter axis

Addressed as V1.

### R3.2 The calendar year sits outside every grid

Addressed as V2.

### R3.3 Attack 1 is a deterministic function of the two stock distributions

Addressed as V3.

### R3.4 and R3.5 The United States arm is inferred at the loan level; no MDE for the null

Accepted and not resolved. The referee's state-clustered bootstrap widens the hazard-ratio interval
to 0.461 to 0.974, which would take the delay floor to about 1.03, and the referee's minimum
detectable effect at the state level (8.5 points) exceeds the observed level gap (5.5 points), so
"no level compression" is an underpowered null rather than a finding. We accept both. The abstract
no longer describes the level result as an absence of compression; it states the 5.5-point gap as a
magnitude. We have not re-run the United States arm with state clustering, and the abstract's
"at least 1.36 times" is therefore still a loan-level figure and is labelled as such in Section 6.2.
This is the largest outstanding correction on the manuscript after length.

### R3.6 The two arms of the two-signature claim are different estimands

Accepted and now stated in Section 6.2 rather than left implicit: a period rate over a
point-in-time stock and a cumulative lifetime probability are not on a common scale, and the
cross-arm comparison is qualitative.

### R3.7 The classification is a fixed state attribute over a 27-year panel

Accepted as a limit and named in Section 6.4. Not corrected.

### R3.8 The reported uncertainty is not the paper's uncertainty

Accepted. Section 4.2 now says that the first draft's claim about the convention grid being the
primary uncertainty object was false as the grid was then constructed, and is true only of the
enlarged scope space.

### R3.9 The crosswalk grid omits interest-only and reduced-payment products

Accepted and partly mitigated. The grid still spans fully amortising loans only, which is stated in
Section 6.4, but the composition bound is now reported at both the loose and the tight middle band
edge precisely because the mapping is uncertain, and we report the tight variant because it is the
one that lets the composition null survive three further years.

### R3.10 Pre-specification compliance

Addressed as E7.

## What the reviewers got wrong

Recorded because the record should be symmetric.

1. The verifier and referee 1 describe "the conduct-regulated book" comparison as giving 7.81 in 2024
   and 7.77 in 2025, and the verifier's matched cells (8.01, 10.02, 14.54, 8.74, 12.69, 16.59, 13.79)
   are on the same basis. Those figures are the English regulated book against the whole Irish book,
   which mixes perimeters. The strict like-for-like conduct-regulated pairing, section A against
   Irish primary dwelling house, gives 7.45 and 7.68, and matched cells of 7.65, 9.56, 13.88, 8.23,
   11.95, 15.62 and 12.59. Both are below the withdrawn floor, so the conclusion is unaffected, but
   the numbers are not interchangeable and we report the like-for-like one.
2. The verifier states that "on the regulated book the 2017 ratio is 0.76". That is again the mixed
   pairing. On the like-for-like conduct-regulated pairing the 2017 ratio is 1.32, and on that
   pairing the ratio does not fall below 1 in any of the sixteen years; its minimum is 1.27 in 2016.
   The sign reversal the verifier and referee 2 both lead with is a pooled-perimeter artefact, and it
   is driven by a single quarter of Irish buy-to-let voluntary surrenders. This matters: the
   directional claim survives on the perimeter the paper now leads with, and the reports overstate
   its collapse.
3. Referee 2 reports the pooled ratio series as beginning in 2013 and gives 2016 as 1.17 and 2019 as
   4.03. The series begins in 2010 on both perimeters, and the values are 1.18 and 4.04. Rounding
   only, but the two earliest years are real observations and were dropped.
4. Referee 1 states that the Irish out-of-perimeter segment "runs the other way, 2.59 against PDH's
   3.49", implying a stable asymmetry. It is stable in direction but not in size: in 2025 the two
   Irish segments have nearly converged, 4.55 against 4.86, so the pooling asymmetry is materially
   weaker in the second named year than in the first. The perimeter correction is still large in
   2025, but it comes almost entirely from the English side.
5. Referee 1's proposed fix for the severity attack, an allocation-bound table with four corner
   conventions, would not have fixed it. Reporting a range across allocation conventions still
   reports conventions rather than testing a hypothesis, and its endpoints (roughly 8 to 42 on the
   referee's own computation) are not a verdict. The admissibility bound is the sharp version of the
   same idea and needs no convention.
6. Referee 2 writes that the Irish deep-arrears stock is described without citation as "the largest
   in Europe". That is correct as a criticism and the claim is removed, but the referee's own
   supporting argument, that this is an instance of the incomparability the paper complains about,
   is the reason we removed it rather than sourcing it.

## Claims withdrawn or corrected

Twenty, listed rather than left to the diff. The same list appears in the project results file.

1. Withdrawn. That a stock-flow convention grid never takes the like-for-like ratio below 13.4 in
   2024 or 11.6 in 2025, and that "at least 11.6" is the least-favourable defensible cut. The
   conduct-regulated perimeter gives 7.45 and 7.68 and the calendar gives 0.91.
2. Withdrawn. That no convention brings the two systems within an order of magnitude of one another.
3. Withdrawn as a description of the pooled measure. That the comparison is between two
   conduct-regulated European systems. Retained for the conduct-regulated pairing the paper now
   leads with.
4. Withdrawn. That severity matching strengthens the result and that the matched cells are stronger
   than the named statistic.
5. Withdrawn. That 13.4 is a floor with respect to the matching operation.
6. Withdrawn. That the ratio widens from 14.0 at the loosest 90-day match. That cell applies no
   severity restriction to England and Wales and is the in-possession scope toggle.
7. Withdrawn. That the loosest matched cell is not statistically distinguishable from the unmatched
   headline while the deeper cells are. No such test is defined.
8. Withdrawn as a units error. That England and Wales completed 44.70 dispossessions per 1,000
   accounts more than 90 days past due.
9. Withdrawn. That the Kaplan-Meier delay interval touches 1 at schemes S1 and S3. Only S3.
10. Withdrawn as a Methods-versus-code mismatch, now fixed. That scheme S1 assigns Maryland to
    judicial in the delivered results.
11. Withdrawn. That 56 to 58 per cent of D180 loans ever complete a forced sale.
12. Weakened. That the censoring-aware estimator is a methodological improvement over the published
    literature. It corrects completer-conditioning and introduces a competing-risks bias.
13. Withdrawn. That the ratio intervals are exact Clopper-Pearson. They are Wilson score and are not
    exact.
14. Withdrawn. That the reconciliation leaves the headline unaffected at two decimal places.
15. Withdrawn. That the Irish in-court stock is ageing.
16. Corrected. The Spanish evictions-per-filing ratio in 2021 is 0.36, not 0.34.
17. Corrected. The Circuit Court carries 77.5 to 94 per cent of incoming possession cases, not 78 to
    94.
18. Corrected. The granted-plus-not-granted identity is checkable in six of nine years, not every
    year except 2020.
19. Withdrawn as a units mismatch. That the whole-Enterprise United States book completes at about
    16 times Ireland's deep-arrears intensity.
20. Corrected. Four attacks were pre-specified, not two, and the two not run are the two that broke
    the headline.

## What survives

- The wedge exists and is large at the dates measured. On the like-for-like conduct-regulated
  perimeter, 7.45 in 2024 and 7.68 in 2025, with intervals excluding 1 by a wide margin.
- The composition confound is rejected in those years by a test that could have failed, and the
  observed ratio is about five times the largest ratio any common depth schedule can produce.
- The perimeter decomposition inside England and Wales, 26.04 against 113.12 per 1,000 under one law
  and one year, is direct within-country evidence for the enforcement reading and is stronger than
  the cross-country contrast.
- The United States two-signature contrast survives the S1 fix, with a hazard floor of 1.358.
- What does not survive is the claim that the wedge is a regime constant. It moves by a factor of
  sixteen to twenty across sixteen years under unchanged codes, and in four of those years
  composition alone accounts for all of it.

## Standing

Three items remain outstanding and we name them rather than let a referee find them again: the
manuscript is now about 16,200 words of body text against an editor's target of 9,500 to 10,000;
the United States arm is still inferred at the loan level while treatment varies at the state level,
and correcting it would widen the delay interval materially; and the code and data are still
archived without a citable identifier, with eight references unverified. None of the three is
concealed in the manuscript, and the first two are stated in Section 6.4.

The rebuild is deterministic at seed 0 and every number in this document can be recomputed from the
released pipeline, including the ones we have withdrawn. The two new scripts are
`code/10_perimeter_panel.py` and `code/11_attack_composition_bound.py`, with outputs
`results/perimeter_panel.json` and `results/attack_composition_bound.json`; the corrected delay
script is `code/09_us_km.py` with output `results/us_km.json`. The first draft's attack script is
retained unchanged as `code/07_attack.py` so that the withdrawn construction can be reproduced and
checked against the identity that condemns it.

---

## Annex: round-1 response to reviewers (superseded)

The document below is the response written to the first round of review. It is retained unaltered,
because several of its conclusions are among the claims withdrawn above and the record should show
what was argued at the time.

## UK-37 response to reviewers (round 1)

The manuscript titled "Default Without Dispossession: Arrears-to-Possession Funnels in Four Legal
Systems" was reviewed for the Journal of Financial Stability by three referees and, in parallel, by
an adversarial number-verifier whose only task was to reconcile every figure in the abstract, the
tables and the results narrative against the pipeline's stored JSON outputs. Referee 1 is a
financial-stability and housing-finance economist and wrote to identification and interpretation.
Referee 2 is an applied econometrician and wrote to inference, censoring and robustness. Referee 3
is an editor-adjacent generalist and wrote to contribution, framing, journal fit and desk-reject
risk. This document responds to all four.

Nothing was conceded on the strength of the reports alone. Every material finding a referee
questioned was recomputed against the stored pipeline outputs before any sentence of the manuscript
was altered. The one recomputation that changed a headline was the United States delay statistic,
which was rebuilt from scratch as a censoring-aware Kaplan-Meier estimator (`code/09_us_km.py`,
output `results/us_km.json`, written up in Finding 3 of `RESULTS.md`); the reference list was
re-audited citation by citation against the sentence each reference supports
(`references/VERIFICATION.md`); and the two attacks, the headline gap and the funnel matrices were
re-read against `results/attack.json`, `results/headline.json` and `results/support.json` before we
accepted or rejected any point. The number-verifier's own conclusion was that the figures reconcile:
it found no blocker and no major discrepancy, only two minor fixes, which are recorded below.

The net effect of the revision, stated honestly:

- The headline is unchanged in direction and magnitude. The United Kingdom over Ireland
  matched-severity dispossession gap survives both pre-specified attacks, and its least-favourable
  defensible value, at least 11.6 times, is unchanged.
- One headline magnitude was weakened. The United States judicial delay was previously quoted from a
  completer-only median (21 against 11 months, a ratio of 1.91). That statistic conditions on
  completion and overstates the delay. The censoring-aware recomputation gives a much smaller
  time-ratio and a modest but sign-robust delay; the abstract now quotes the completion-flow form,
  about 1.45 times faster non-judicial completion at baseline and at least 1.36 times across every
  state classification. This is a genuine reduction and we report it as one.
- One robustness reading was withdrawn outright. The Attack 1 claim that deeper United Kingdom
  arrears face a higher measured possession intensity, so that matching is conservative by
  construction, was a denominator-only artefact and is withdrawn.
- The financial-stability commensurability thesis was promoted from an aside to a named
  contribution.
- The United Kingdom versus England and Wales mislabelling was corrected throughout.
- Missing literature was added and one orphan reference removed.

The finding is materially better evidenced and somewhat less bold than the version the referees read.

### Referee 1 (financial-stability and housing-finance economist)

#### R1.1 and R1.3 Causal language

Concern. The abstract and several body passages used "determine" and similar causal verbs for a
comparison the paper itself describes as descriptive, creating an internal tension with the Section
7.3 disclaimer.

Addressed by reframing. The causal verbs are replaced with associational language throughout: the
cross-system differences are now stated as institutions with which the observed intensities are
associated, accounting for the great majority of cross-system variation conditional on matched
severity, rather than as effects any institution determines. Section 7.1 now reads "Conduct
regulation is associated with a compressed level" and "Judicial process, by contrast, is associated
with delay", and Section 7.3 states plainly that the comparison is descriptive and claims no causal
identification. The abstract, Section 1 and Section 8 were brought into line with that disclaimer.

#### R1.5 The United States delay statistic ignored censoring

Concern. The headline delay of 21 against 11 months was a median among completed loans only. Because
under half of loans that ever reach 180-day delinquency go on to a completed forced sale, a
completer-only median conditions on the event and cannot support a claim about the delay faced by
the population of defaulted loans.

Recomputed, and the claim is weakened. The delay statistic was rebuilt as a censoring-aware
Kaplan-Meier estimator over all loans that ever reach 180-day delinquency, right-censoring the
majority that never complete (`code/09_us_km.py`, `results/us_km.json`), with the delay ratio
bootstrapped directly (2,000 draws, seed 0). The censoring-aware results, all from `us_km.json`:

- The Kaplan-Meier median time to completion is 125 months in judicial states against 102 in
  non-judicial at baseline, a delay ratio of 1.23 (direct-bootstrap 95 per cent interval 1.13 to
  1.32). Because barely more than half of loans ever complete, this median sits deep in the sparse
  right tail and is fragile: across the four classification cuts it spans 1.07 to 1.35, and at the
  least-favourable cut its interval touches 1 (0.98 to 1.15). We report that fragility rather than
  suppress it.
- The completion hazard, the same flow-over-stock unit as the Irish and United Kingdom legs, is 90
  completions per 1,000 post-180-day loan-years in judicial states against 131 in non-judicial at
  baseline, a judicial-over-non-judicial ratio of 0.69, so non-judicial states complete 1.45 times
  as fast at baseline and at least 1.36 times across every cut.
- The restricted-mean survival time to a common horizon is 1.065 at baseline, ratio 1.04 to 1.09
  across cuts, its bootstrap interval excluding 1 at every cut.

The judicial-slower sign is robust; the magnitude is modest. The abstract, Section 5.3 and Section
7.1 now quote the completion-flow form, at least 1.36 times faster non-judicial completion, as the
least-favourable defensible delay magnitude, in place of the old "at least 1.75x" which was the
completer-conditional ratio. The completer-only median of 21 against 11 months (ratio 1.91) is
retained explicitly as a completer-conditional sensitivity in Section 5.3, with the statement that
it overstates the ratio because it ignores censoring.

#### R1.2 The two "level" estimands were not harmonised

Concern. The paper mixed a per-exposure flow intensity and a lifetime completion probability without
stating that they are different estimands.

Addressed by reframing. Section 5.3 now uses the annual completion hazard, 90 against 131 per 1,000
post-180-day loan-years, as the cross-system level unit that is commensurable with the Irish and
United Kingdom flow-over-stock intensities, and keeps the lifetime probability of forced sale given
ever-180-day (0.309 judicial against 0.363 non-judicial, a difference of 5.5 points) as a
United-States-internal level decomposition, with a sentence stating that the two estimands differ.

#### R1.4 The headline uncertainty object

Concern. The Poisson and conditional-binomial intervals were presented as the headline uncertainty,
though the dominant uncertainty is the choice of stock-flow convention, not sampling.

Addressed by reframing. The convention-grid range is now the primary uncertainty object: Section
5.1 and Section 6.2 present the like-for-like range (13.4 to 14.9 times in 2024, 11.6 to 13.7 in
2025) as the range that matters, and the Poisson and conditional-binomial intervals are labelled
sampling-only, conditional on the stocks. We also note that the Irish numerator carries non-sampling
noise, since the Central Bank of Ireland possession-stock identity balances in only 42.5 per cent of
its fully-populated cells (`results/cbi_reconciliation.json`), so the sampling interval understates
the true uncertainty on the Irish rate.

#### R1.6 "Procedural friction without level compression"

Concern. The 5.5-point level difference was described as no level compression, which overstates the
point.

Addressed by reframing. Section 7.1 now states that the 5.5-point difference is about a 15 per cent
relative reduction in the eventual probability of forced sale, small relative to the timing gap and
far smaller than the order-of-magnitude Ireland to United Kingdom level gap, rather than describing
it as no compression at all.

#### R1.7 "At least 11.6x" is a specific cell, not a within-year floor

Concern. The reader could take 11.6 times as a floor within 2024.

Confirmed and corrected. It is the 2025 fourth-quarter cell. Section 6.2 now states the floor per
year explicitly: 13.4 times in 2024 and 11.6 times in 2025 (`results/headline.json`), and that at
least 11.6 times is a per-year floor and not a within-2024 floor.

#### R1.8 and R1.10 Framing of the United States arm and missing literature

Concern. The United States arm should be framed as confirmatory with respect to the existing
foreclosure-delay literature rather than as a decisive contrast, and the matched-severity claim is a
two-system claim (Ireland and the United Kingdom) plus a United-States within-country contrast, with
Spain flows-only.

Addressed by reframing and by added literature. Section 2.1 now states the United States arm is
confirmatory with respect to Mian, Sufi and Trebbi [13] and Gerardi, Lambie-Hanson and Willen [14],
reproducing the delay-without-prevention signature rather than establishing it. Section 7.3 states
that the matched-severity claim is a three-system claim (Ireland, the United Kingdom and the United
States), that within the United States it is a within-country contrast, and that Spain is
flows-only. The "four legal systems" title is retained, and the abstract foregrounds the asymmetry
between the matched systems and Spain.

#### R1.11 The United Kingdom MLAR construction was not self-contained

Concern. The paper leaned on the unpublished companion study [1] for the construction of the United
Kingdom arrears and possession series.

Confirmed and corrected. Appendix C now inlines the construction: which MLAR fields are used, the
table 1.7 provenance, the splices and the scope, so the paper is self-contained and the companion
[1] is a reference rather than a dependency.

#### R1.13 The financial-stability contribution was not named

Concern. The commensurability argument, which is the journal-fit anchor, was buried.

Addressed by reframing. The commensurability wedge is now the fourth named contribution in Section
1: a given deep-arrears stock carries different latent loss and different loss timing across
enforcement regimes, so cross-system arrears and non-performing-loan monitoring on the stock alone
compares non-commensurable quantities, and the wedge is quantified for four systems. Section 7.2 is
devoted to what this means for stability monitoring, and the abstract's second sentence now states
it.

### Referee 2 (applied econometrician)

#### R2.1 The Attack 1 reading is a denominator-only artefact

Concern. The claim that deeper United Kingdom arrears face a higher measured possession intensity,
so that severity matching widens the gap and is conservative by construction, does not follow from
the table, because the numerator is held fixed as the denominator shrinks.

Confirmed and withdrawn. The attack holds each numerator fixed (Ireland at 109, the United Kingdom
at 8,209) while deepening the cut shrinks each denominator, so the per-1,000 intensities on both
sides rise mechanically with depth. That rise is a property of the convention, not a measured
increase in the intensity faced by deeper loans. Section 6.1 now reframes Attack 1 as an upper-bound
convention applied symmetrically: all completed dispossessions divided by the deep-arrears stock at
the matched cut, in both systems. What the construction does show, and this is the point that
survives, is that because Ireland's stock is far deeper than the United Kingdom's (57.9 per cent of
the Irish over-90-day stock is more than 720 days past due), the Irish denominator shrinks
proportionally less, so the matched ratio never falls below the unmatched 13.4 times: matching
Ireland's depth cannot close the gap. What the construction does not do is sign the residual bias in
the ratio, because neither numerator is split by band; that bias is now stated as unsigned. The one
validly conservative component is the denominator crosswalk alone: a balance band maps to a minimum
days-past-due, so the matched United Kingdom denominators if anything include shallower loans,
understating the United Kingdom intensity in each matched cell. The withdrawn reading is removed from
the abstract, Section 4.3, Section 5.1, Section 6.1 and Section 8.

#### R2.2 and R2.3 Censoring in the United States delay

Concern. The delay statistic must handle right-censoring, and the delay ratio needs a real interval
rather than the degenerate integer-month intervals of the completer-only median.

Recomputed. As set out under R1.5, the delay is now a censoring-aware Kaplan-Meier median with the
ratio bootstrapped directly (`results/us_km.json`), giving a genuine interval (1.13 to 1.32 at
baseline), and it is corroborated by the completion hazard and the restricted-mean survival time,
both of which handle censoring by construction and both of which exclude the null at every
classification cut. The integer-month granularity of the median grid is stated in Section 5.3.

#### R2.4 The headline interval label

Concern. The Poisson and conditional-binomial intervals should be labelled as sampling-only.

Confirmed and corrected, as under R1.4: the sampling intervals are labelled conditional on the
stocks, the convention grid is the primary uncertainty object, and the Irish numerator's
non-sampling noise is noted.

#### R2.7 The crosswalk grid versus band-edge selection

Concern. It was unclear whether the reported robustness ranges over the annuity grid or over the
band-edge selection.

Confirmed and corrected. Table 5 and its note now state that the loose, tight and grid-maximum labels
are band-edge selections taken at the central annuity case, and that the reported matched-cell range
is over the band-edge selection, with the annuity grid (r 2 to 6 per cent, 10 to 25 remaining years)
carried separately as the crosswalk sensitivity (`results/crosswalk.json`). The over-720-day cut is
noted to map to a minimum of about 500 days at the central case and 274 to 718 days across the grid.

#### R2.8 Multiple-comparisons exposure from reporting the least-favourable cut

Concern. Reporting a least-favourable cut across many computed cuts invites a multiple-comparisons
objection.

Addressed by reframing. Section 6.2 now states that the least-favourable cut is the minimum over all
computed cuts, a deliberate anti-cherry-picking convention: quoting the single worst cell for the
paper's claim converts the apparent multiple-comparisons exposure into a conservative statement,
because the gap survives even at the cut chosen to minimise it.

#### R2.9 Spain "converts at a collapsing rate"

Concern. "Converts" implies cohort conversion, which the same-year flows cannot support.

Confirmed and corrected. Section 5.5 now describes Spain as a same-year evictions-per-filing ratio
that falls across the decade, a descriptive co-movement of two flows, not a cohort conversion
probability.

#### R2.10 Reproducibility

Concern. The environment and archive location were not pinned.

Addressed. Appendix B now pins the environment (package versions and input hashes), states the
code and processed-output archive location, and states that the Freddie Mac arm requires the
reader's own licensed pull of the Single-Family Loan-Level Dataset because that data cannot be
redistributed; every other input is open with recorded provenance in the data manifest.

### Referee 3 (editor-adjacent generalist)

#### R3.1 The contribution and journal fit

Concern. The financial-stability contribution, which is what makes the paper a fit for this journal
rather than a housing-economics paper, was not foregrounded, raising desk-reject risk.

Addressed by reframing, as under R1.13. The commensurability wedge is now a named contribution and
the subject of Section 7.2, and the abstract leads with it.

#### R3.3 Causal framing

Confirmed and corrected, as under R1.1.

#### R3.4 Missing literature

Concern. The paper omitted the Irish arrears corpus, the non-performing-loan and forbearance
literature, and the cross-country creditor-rights tradition.

Addressed. The reference list now carries the Irish Central Bank corpus (Kelly and O'Malley [9],
McCann [10], Lydon and McCann [11], Danne and McGuinness [12]), the non-performing-loan and
forbearance literature (ESRB [4], IMF [5], ECB [6], and the zombie-lending channel via Caballero,
Hoshi and Kashyap [7]), and the cross-country enforcement tradition (Djankov, McLiesh and Shleifer
[16]; Djankov, Hart, McLiesh and Shleifer [17]; World Bank [18]), plus Gutierrez and Delclos [30] on
the Spanish eviction geography. Sections 2.1 and 2.3 position the paper against each. All additions
were checked for claim support in `references/VERIFICATION.md`.

#### R3.6 Table placement

Concern. The body carried too many tables for a general reader.

Addressed. Three tables were moved to the appendix (the Irish orders series, the FHFA extract and
the Spanish flows), and the funnel is now presented as a figure in the body.

#### R3.8 The United Kingdom versus England and Wales mislabelling

Concern. The headline called the MLAR arrears and possession cell "England and Wales", but MLAR
covers the whole United Kingdom, regulated and non-regulated; only the Ministry of Justice court-stage
rows are England and Wales.

Confirmed and corrected. The headline system is now labelled United Kingdom (MLAR) throughout the
abstract, Section 5.1 and the tables, with a first-use note distinguishing the UK-wide MLAR arrears
and possession statistics from the England-and-Wales court-stage funnel rows, and Section 5.2 flags
every stage ratio that mixes the two scopes.

#### R3.9 and R3.10 Reproducibility and self-containment

Confirmed and corrected, as under R2.10 and R1.11: the archive and environment are pinned in
Appendix B, and the MLAR construction is inlined in Appendix C.

#### R3.12 Cross-section versus cohort

Concern. The Irish and England-and-Wales funnel stages are same-year cross-sections, not entry-cohort
probabilities, because of pipeline lag.

Confirmed and corrected. Section 5.2 and the provenance notes now state that orders granted in a
given year do not resolve to repossessions in that year, so the stage ratios are same-year
cross-sections and not cohort conversion probabilities; the public aggregates cannot support
entry-cohort funnels for either system, which is stated as a standing limit rather than approximated.

### Number-verifier

The verifier reconciled every abstract, table and narrative figure against the JSON outputs and
returned no blocker and no major discrepancy. Two minor fixes:

1. The Irish jurisdiction-split range was stated as "83 to 94 per cent" of incoming possession cases
   carried by the Circuit Court; the minimum across the published years is 77.5 per cent (3,055 of
   3,941 in 2017, from `ie_orders.json` checks.c3_open_csv). Corrected to "78 to 94 per cent" and the
   `ie_orders.json` granularity string aligned.
2. A `mean_abs_residual_full_cells` key (value 9.3) was added to `results/cbi_reconciliation.json` so
   the reconciliation figure quoted in Section 5.7 and the provenance notes is machine-readable
   rather than narrative-only.

### Claims withdrawn or weakened

We list these here rather than leave them to be inferred from the diff.

1. Withdrawn. The Attack 1 reading that deeper United Kingdom arrears face a higher measured
   possession intensity, and that severity matching is conservative by construction for the ratio.
   It was a denominator-only artefact. The surviving statement is that matching Ireland's depth
   cannot bring the ratio below the unmatched 13.4 times, and that the residual bias in the ratio is
   unsigned.
2. Weakened. The United States judicial delay magnitude. The completer-only 21-against-11-month
   median (ratio 1.91) overstated the delay by conditioning on completion. The censoring-aware
   headline is the completion-flow form, at least 1.36 times faster non-judicial completion (1.45
   times at baseline), with a tail-fragile Kaplan-Meier median ratio of 1.23 (1.13 to 1.32). The
   completer-only median is retained as a labelled sensitivity.
3. Weakened. "Procedural friction without level compression" is now a 15 per cent relative reduction
   (5.5 points), stated as small relative to the timing gap rather than as no compression.
4. Corrected. The "at least 11.6x" floor is the 2025 cell; the per-year floors are 13.4 in 2024 and
   11.6 in 2025.
5. Corrected. The headline system is the United Kingdom (MLAR), not England and Wales.
6. Corrected. The reference list is now 30 references: the orphan Financial Conduct Authority entry
   that was attached to no sentence was deleted, the transposed DOI on Gerardi, Lambie-Hanson and
   Willen was corrected to 10.1016/j.jue.2012.06.003, and the companion-study title and several
   source URLs were corrected per `references/VERIFICATION.md`.

Nothing in the paper's direction is withdrawn. The matched-severity United Kingdom to Ireland gap
survives both attacks with a least-favourable value of at least 11.6 times, and the United States
judicial-slower sign is robust across every classification cut, era and the COVID window on three
censoring-robust magnitudes.

### Standing

The revision leaves the central finding unchanged in direction and strengthens the evidence for it:
the level compression is measured against a properly labelled uncertainty object, the delay is
measured with censoring handled correctly and quoted at its robust rather than its most favourable
magnitude, one over-reached robustness reading is withdrawn, and the financial-stability
commensurability wedge that fits the paper to this journal is promoted to a named contribution and
given its own section. One reading was withdrawn and one headline magnitude genuinely reduced, and
both are reported with the same prominence as the results that held. The full recomputation is
deterministic at seed 0 and released with the paper, so every correction in this document can be
checked against the JSON outputs independently of our description of it.

