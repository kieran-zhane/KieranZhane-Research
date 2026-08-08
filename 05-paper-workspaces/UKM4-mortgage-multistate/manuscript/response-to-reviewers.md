# UK-M4 response to reviewers (round 1)

Note added after round 2. This section is left as written, because it is the record of what
we said at the time, but two of its statements were themselves corrected in the round-2
revision below and should not be read as current. Under R2.3 we wrote that the linear
family "retains ranking on foreclosure (0.582 to 0.626) that the flexible family has lost";
the correct range is 0.573 to 0.626, and, more importantly, the neural family reaches 0.627
to 0.757 on the same cell, so the underlying claim that the data carry no ranking
information was wrong. Under "the central decision" we dated the state's transition to
multi-month spells to 2011; the correct year is 2014. Both corrections are set out in round 2.

Three referee reports (one reject, two major revision) and an independent QA audit of the
draft's numbers (verdict: material errors) were received on the draft titled
"Transition-Specific Calibration Fails Where Pooled Calibration Passes". Rather than argue
with the reports, we re-tested the most damaging claims directly against the panel and the
released JSONs (`code/06_verify_referee_claims.py`, output in `RED-TEAM-VERIFICATION.md`).
All of them held. The paper has therefore been rewritten rather than revised: the previous
headline is withdrawn and is now reported, with the evidence that retired it, as Appendix B.

We are grateful for the reports. They prevented the submission of a finding that was an
artefact, and three of the four constraints that now constitute the paper came directly
from them.

## The central decision

Referee 1 held that the headline forbearance failure was a covariate-support failure, and
Referee 3 that the composition result rested on a change in the data-collection instrument.
Both are correct, and we verified both before acting.

- Referee 3's claim: the borrower-assistance trigger records zero loan-months in every year
  from 1999 through 2013 and first appears in 2014; payment deferral first appears in 2016.
  CONFIRMED by direct count from the panel (Table 1 of the new manuscript). The
  "composition inversion" the previous draft interpreted economically is substantially a
  recording change.
- Referee 1's claim: the forbearance state has a degenerate one-month sojourn in the
  calibration era. CONFIRMED and stronger than stated: every one of the 87 calm-control and
  2,896 crisis person-months has a duration of exactly one month, and the state becomes
  multi-month only from 2011, which coincides with the instrument change so that the two
  are not separable in this data (Table 2).

Because the two constraints jointly dissolve the previous headline, the paper is now a
measurement and evaluation contribution: four checkable properties of this panel that bound
what any multistate model estimated on it can establish, evidence that each bites on real
results including our own, and a statement of what the panel does robustly support.

## Point-by-point

### R1.1 / R3.1 (support and instrument)

Accepted and now Sections 5.1 and 5.2, with sojourn-time distributions and
field-availability counts promoted to first-class tables as requested. The calibration-era
training cell sizes are also published (Table 3): 280 person-months for forbearance against
5,019,324 for current.

### R1.2 (the withdrawn "all three families reproduce this pattern")

Accepted; the claim was false and is withdrawn. Verified: the multinomial hazard
over-predicts the credit-event transition in all six regimes and never flips sign; only the
boosted family showed the described pattern. Every such sentence is deleted. Section 4.1
now states explicitly that agreement across our three families bounds functional-form
dependence only, since all three share one design matrix, and does not license a claim
about the regime.

### R1.3 / R2.5 (no in-distribution benchmark)

Accepted, and this materially changed the conclusions. The held-out calm control is now the
benchmark throughout: Table 5 reports the change in the calibration index against it. Two
of the previous claims reverse. The rare transitions are already substantially miscalibrated
in-distribution (0.0796 and 0.0991 on the two cure transitions), and on the credit-event
transition calibration is better out of regime than in it, by 0.011 to 0.027. Reporting the
difference rather than the level is now one of the paper's four recommendations.

### R1.4 (only six of ten transitions reported)

Accepted. `results/reframe_tables.json` now carries all ten transitions for all three
families with n, events, frequency, mean prediction, AUC, ICI and the delta against the
control.

### R1.7 / QA (biased ICI reservoir)

Accepted and fixed in code. The first-come cap filled each buffer in parquet row-group
order, which is origination-quarter ascending, so capped cells were measured on the oldest
vintages alone. It is replaced by an adaptive Bernoulli scheme that yields a uniform random
sample of each cell in one streaming pass, and the realised sampling rate is recorded per
cell in the released output. The headline figures moved by at most 0.0012 after the fix,
which we state rather than suppress.

### R2.3 / R3.7 (discrimination computed and never reported)

Accepted, and this is now Section 5.3, one of the four constraints. The AUCs existed in our
own output and were not reported. They are decisive: the boosted model attains 0.491 to
0.498 on the credit-event transition, exactly 0.500 on the transition into forbearance and
0.509 to 0.524 on cure. We now state the consequence plainly, that a calibration statistic
on a score that does not rank is a statement about a constant, and we add the observation
that the linear family retains ranking on foreclosure (0.582 to 0.626) that the flexible
family has lost.

### R2.1 / R2.2 / R3.2 (the pooled comparison and the "factor of sixteen")

Accepted and withdrawn. The comparison was not like-for-like: the pooled figure is a
top-label confidence error dominated by the current-to-current mass, and the numerator was
a conditional index on a rare cell. The claim appears nowhere in the new paper except in
Appendix B, where it is recorded as withdrawn along with the reason. Section 2 now states
that the general observation, that an aggregate reliability statistic can pass while a
conditional one fails, is definitional in the calibration-refinement decomposition and that
we make no novelty claim on it.

### R2.4 (headline estimated from 280 training person-months)

Accepted; the 280-person-month training cell is now published in Table 3 and referenced in
the limits.

### R2.6 / R2.7 / R3.3 (portfolio loss: channel attribution, censored numerator, severity estimator, one family only)

Accepted. Because the loss arm inherited the problems of the transition it rests on, and
because the cancellation result was not robust across families (0.976, 1.123 and 0.696 for
the three), it no longer carries a headline. The spatial arm, which is unaffected by the
four constraints, is retained as a secondary result in Section 5.6 with its magnitudes
corrected (a factor of roughly four to seven, not three to six, and the out-of-regime base
range corrected to exclude the in-sample control value).

### R3.6 (OTHER_EXIT censoring)

Accepted as a limitation rather than repaired. Its volume is in the released output and
Section 5.7 states the assumption and its selection concern rather than defending it.

### R1.6 / R3.13 (forecast-verification literature; thin positioning)

Accepted. Section 2 is rewritten to state our position precisely, to disclaim novelty on
the general pooled-versus-conditional point, and to state exactly which constraint applies
to which neighbouring design.

### QA material errors

All corrected. "A fifth of movements out of serious delinquency" used a hazard as if it
were a share of exits and is removed. "Within 2 per cent" was 2.43 per cent and one family
only; the claim is withdrawn. "Loss fields populated on 87 to 97 per cent" omitted the
materially lower population rate of the rate-shock vintages. "All six states countable in
every regime" contradicted STAGE0's own marginal verdict at its stated loan-count
threshold. The overlapping trigger columns are no longer labelled as a total.

## Not accepted

### R3.10 (add a rolling or expanding origin) and R2.8 / R3.4 (add a macro-augmented specification)

Both are good suggestions and both are declined for this paper, with reasons stated in
Section 5.7. A frozen-at-2006 model isolates the four diagnostics cleanly, which is what
this paper is for; a rolling origin would confound the diagnostics with refitting. A
specification with time-varying covariates such as current loan-to-value or a refinancing
incentive is the obvious next paper and, importantly, would strengthen rather than
contradict Section 5.3, since it would locate the information the current covariate set
lacks. Adding either now would convert a diagnostic paper into a modelling paper without
answering the diagnostic question.

### R1.8 (make the trigger sources mutually exclusive)

Partly declined. The overlap is now reported rather than engineered away, because the
overlap is itself a property of the administrative flags and a reader assembling this state
faces it.

---

# UK-M4 response to reviewers (round 2)

The reframed paper was sent to three fresh referees (two returned major revision, both
judging it not yet publishable) and to an adversarial verifier whose sole task was to try
to refute the four replacement claims, on the reasoning that a paper whose first headline
collapsed should have its second one attacked before submission rather than after. The
verifier worked through the paper's checkable claims and returned four material failures.
Every one was re-tested against the stored output before we acted, and every one held. The
paper has been revised accordingly.

## The material correction, which is the same error twice

The verifier refuted Section 5.3 using our own output. We had claimed that the covariate
set carries no ranking information about which seriously delinquent loans complete a
foreclosure, on the evidence that the gradient-boosted hazard attains an area under the
curve of 0.491 to 0.498 and the multinomial 0.573 to 0.626. Table 4 omitted the third
family. On identical rows with an identical design matrix the neural hazard attains 0.717,
0.665, 0.627, 0.678, 0.633 and 0.757 across the six regimes, on 244,346 rows and 7,894
events in the post-crisis regime alone, and 0.628 to 0.714 on the transition into
forbearance where the boosted model returns exactly 0.500.

The claim was therefore false, and false in a specific and embarrassing way: it
generalised one estimator's failure into a property of the data, which is precisely the
error that destroyed this paper's original headline and which its own Appendix B
documents. We made it twice.

Section 5.3 is rewritten. The finding is now that discrimination on the rare
loss-relevant transitions is an artefact of the estimator rather than a property of the
data, with three families spanning 0.49 to 0.76 in area under the curve on the same cell,
and the practical warning is sharper than the one it replaces: a study that fits a single
flexible model, observes chance-level discrimination on the loss-relevant transitions and
concludes that the data carry no signal will be wrong, and its error will be invisible
because the calibration statistics on those cells look entirely reasonable. Under the
paper's own evidence standard, stated in Section 4.1, disagreement across families
licenses no claim about the data, only a claim about estimators. Appendix B now records
that the error was made twice, which is the strongest argument the paper can offer for
the discipline it recommends.

## The other three material corrections

The positive result was over-generalised. The bound of 0.0008 on the change in the
calibration index for the current-to-early-delinquency transition holds for the boosted
family only. The neural family moves by 0.0020 and the multinomial by 0.0094, twelve
times the stated bound, with a mean predicted probability rising to 0.0147 in the pandemic
against a realised 0.0042. The abstract, Section 5.5 and the conclusion had attached the
bound to a sentence that also claimed the result held for the linear family. The result is
now stated family by family: the discrimination half is family-independent, the
calibration half is not.

A wrong instrument date in a paper about instrument dates. We stated that the
forbearance state becomes multi-month from 2011. Taken year by year rather than by regime
bucket, the panel's maximum spell is one month in every year before 2014 and its first
year containing any multi-month spell is 2014. The 2011 figure was an artefact of the
post-crisis regime bucket absorbing later spells, and it contradicted the paper's own
adjacent observation that the state becomes multi-month at almost exactly the point the
assistance field begins to be populated, which is correct and is now stated with the
right year.

The degenerate sojourn is forced by our own rule. The verifier established that before
2014 the only available trigger is the modification flag, which the data dictionary defines
as a modification in the current period: on the full raw 2005Q1 performance file,
consecutive-month pairs are 0.04 per cent of flagged loan-months against 60 to 92 per cent
for the borrower-assistance code once it exists. The one-month sojourn is therefore a joint
property of the field design and of any state rule using that field, not an empirical
finding about how long forbearance lasted in 2005. Section 5.2 now states the mechanism.
The modelling consequence, that duration is constant on the calibration-era training cell
so out-of-time evaluation extrapolates, is unaffected and remains the point of the section.
(Round 3 below sharpens this correction again: the verifier's "cannot arise by
construction" wording was itself too strong and is withdrawn on the population evidence.)

## Minor corrections

Four cells in Table 4 were marked unavailable although the values exist in our own output
and are now reported (0.821, 0.762, 0.709 and 0.573); the transcription had followed a
console print that suppressed the control column. The multinomial's range on the
credit-event transition is 0.573 to 0.626, not 0.582 to 0.626, the lower endpoint having
silently dropped the control value. The forbearance-exit area under the curve is below
chance in four regimes, not two.

## Standing

Two referees judged the reframed paper not yet publishable, and their principal objections
concerned exactly the claims the verifier refuted. With those corrected we regard the
paper as materially stronger than the version they read, and we would welcome a further
round. We note that the corrections were generated by the paper's own recommended
protocol, applied to itself, which we take to be evidence for the protocol rather than
against it.

---

# UK-M4 response to reviewers (round 3): the protocol-v2 adversarial rerun and the envelope check

After round 2 the paper went through a registered adversarial rerun of its six checkable
claims against a full rebuild of the panel from the raw files (attacks/ATTACK-REGISTER-V2.md,
attacks/V2-RUN.md), followed by a specification-envelope check that derived the product
space under the paper's one positive result from the pipeline source by automated
inspection (attacks/ENVELOPE-CHECK.md). One claim survived outright and was strengthened,
one was overturned as written, the positive result's published range was overturned at both
ends, and two claims were weakened in ways the paper now states. Every change is
incorporated in the manuscript; the substance is as follows.

## The published discrimination range was the extreme of a truncated grid and is withdrawn

The abstract, Sections 5.3 and 5.5 and the conclusion asserted that the
current-to-early-delinquency transition discriminates within a printed range of 0.745 to
0.843 for a quantifier spanning three families by six regimes, eighteen cells, while
Table 4 printed ten of them, omitting the whole neural row and the post column. The printed
endpoints reproduce to the digit as the extremes of the printed ten-cell subset, and the
true maximum lies in the omitted cells: the corrected envelope over all eighteen cells,
evaluated with none skipped, is 0.74344 to 0.87210 on every row the pipeline scores and
0.74545 to 0.87186 on the released subsampled statistic, minimum in the boosted family in
the pandemic window and maximum in the neural family in the post-crisis window under both
statistics. The 200-draw bootstrap interval at the winning maximum, 0.8710 to 0.8733,
excludes the earlier ceiling of 0.843 decisively; the earlier floor of 0.745 remains within
the interval 0.7392 to 0.7476 at the winning minimum. The earlier range is withdrawn at
all four sites, Table 4 now prints every family in all six regimes for the transition, and
Section 5.5 reports the envelope with winning cells and both evaluation supports (Table 6).
Honestly in the other
direction: every one of the eighteen cells sits at or above 0.743, so the qualitative
claim survives; it was the published range, offered as a bound over the asserted space,
that was false.

## The pre-2014 one-month spell claim is false in the population and is restated

The rerun scanned all 2,800,558,227 loan-months of the 107 raw performance files. The
pre-2014 window carries 315,681 flagged loan-months under the modification trigger, which
form 315,611 one-month spells and 35 two-month spells, the 35 all in 2008 to 2013. The
round-2 statements that every pre-2014 calendar year has a maximum spell of exactly one
month, and that a current-period event flag cannot generate consecutive months by
construction, are therefore both withdrawn: the first is true of the panel but false of
the population for 2008 to 2013, and the mechanism makes multi-month spells rare (0.02 per
cent of flagged loan-months), not impossible. The panel's calibration cell remains exactly
degenerate, and the rerun also resolved a one-row discrepancy: the calm era carries 368
forbearance person-months, of which 280 enter training, 87 the held-out control, and one,
with a censored other-exit destination, enters neither. The panel cell's own degeneracy is
additionally shown to be uninformative at its size: at the measured population rate a
368-month cell shows no multi-month spell 92 per cent of the time. Section 5.2 and both
table captions now state all of this, and the modelling consequence, extrapolation beyond
training support, is unchanged.

## The field-availability constraint survived on the whole population and is now stated at full strength

The borrower-assistance code is non-blank in 9,336,014 loan-months, none before January
2014 for any of its three active values; the payment-deferral flag is non-blank in
15,137,229 loan-months, none before November 2016. Section 5.1 now reports the
population-level count beside the panel count and adds the reconciliation a reader needs:
these are calendar-month counts, so vintage-level tabulations showing assistance codes on
pre-2014 vintages are consistent with them.

## The calibration bounds and the sign-reversal claim are qualified as measured

The three family maxima of the calibration-index drift on the early-delinquency transition
are 0.0008 (boosted, arising in the post window, which Table 5 previously omitted), 0.0020
(neural, crisis) and 0.0094 (multinomial, pandemic); before rounding the multinomial
maximum exceeds 0.0094 in the fifth decimal, so the manuscript now reports these as
measured maxima with the exact values printed rather than as ceilings. Table 5 gains the
post column. On the credit-event transition, the improvement out of regime holds on the
printed index in every window but is metric-dependent: the predicted-to-realised ratio
swings from 0.298 to 3.213, a scale-free reading deteriorates in the post-crisis window
(1.319 against 1.211), and the calibration slope is negative in all six cells, between
-0.120 and -0.014. Section 5.4 now says exactly this.

## The estimator-spread constraint is scoped to the paper's own event floor

The row-identity checks behind Table 4 pass exactly (evaluation-row intersection 1.0000 in
every cell), and the three family ranges on the credit-event transition reproduce to the
third decimal. A label-permutation check fails only in the two serious-to-forbearance cells below
the twenty-event floor that Table 4 marks n.a., at the 0.19 and 0.14 quantiles of the
null, so Section 5.3 now states that no family's ranking is established below the floor
and scopes the disagreement finding to cells at or above it.

## Reporting disclosures added

Discrimination statistics are computed on the recorded uniform reservoir subsample of each
cell; on subsampled cells the AUC moves across draws by up to 0.0091 against the full-cell
value, which is why the envelope of Section 5.5 carries both statistics and names its
evaluation support (Section 4.2). The out-of-time columns displace calendar, vintage
composition and seasoning jointly, so the positive result is worded throughout as stability
under joint calendar-and-vintage displacement rather than regime-robustness on a fixed
population (Sections 4.1, 5.5, 5.7). The retitled third element of the paper's subtitle,
estimator-dependent discrimination, replaces the earlier wording, which read as the
withdrawn no-signal claim.
