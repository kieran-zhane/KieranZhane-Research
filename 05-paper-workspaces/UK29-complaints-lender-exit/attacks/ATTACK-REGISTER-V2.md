# UK-29 attack register, protocol v2

Written 2026-08-06 by the ADVERSARY. Append only. Later amendments are appended with
reasons and dates, never overwritten.

Role discipline. The author of this file has read `SPEC.md`, `RESULTS.md`, `STAGE0.md`,
`DATA-MANIFEST.md`, `manuscript/MANUSCRIPT.md`, `manuscript/response-to-reviewers.md`, and
the column headers and coverage counts of `data/processed/cc_panel.csv` and
`data/processed/fos_panel.csv`. The author has NOT opened `code/*.py` or `results/*.json`.
Where a computation below needs a knob that lives in the code, the register specifies the
procedure by which the ANALYST must discover it, not the value.

House rules for every attack below: shared venv
`_shared-credit-data/.venv/bin/python`, SEED=0, Python only, public data only, no pip
installs, no git. Big intermediates outside `results/` or under 50 MB.

---

## Part 1. Audit of the attacks this paper already passed

Three attack objects exist: Attack 1 (reverse causality and wind-down mechanics, the h = 0
to h = 4 timing ladder), Attack 2 (denominator and size, three limbs), and the post-review
recomputation round (`code/9x_redteam_fixes.py`). Judged on whether each was CAPABLE of
returning a result that contradicts the claim it was said to test.

### A1-audit. Attack 1's verdict was never applied to the number the abstract carries

The manuscript states, in Section 4.4, that "the attack's coded pass and fail criteria
condition on the h = 2 and h = 3 rungs and were fixed before the run", and that "the h = 4
rung enters the abstract not through those criteria but through the programme's standing
rule". The abstract's carrier is 3.12, the h = 4 value. So no coded criterion was ever
evaluated against the abstract's number. The rungs the verdict does condition on return
5.43 and 4.94, both roughly twice the relevant detectability floor.

Worse, no threshold is published. Neither the manuscript nor `RESULTS.md` states what value
of the h = 2 or h = 3 odds ratio would have produced OVERTURNED. The verdict is therefore
unauditable from the reader-visible record. Signature: verdict criteria not exposed, and a
decision boundary that the observed values are nowhere near.

### A2-audit. The timing ladder cannot fail against the confound it names

Attack 1's stated confound is reverse causation: a firm already dying generates complaints.
The covariate is the within-period standardised log complaint volume, which for a firm is
close to its rank in the published cross-section and is strongly persistent across
half-years by construction (a firm's complaint book does not re-rank in six months). A world
in which distress at time t causes complaints at time t, and complaint volume is
autocorrelated, produces a large odds ratio at h = 4 as well. Stepping the covariate back
therefore tests the persistence of a rank, not the absence of reverse causation, and there
is no configuration of a reverse-causal world in which this ladder returns OVERTURNED. The
attack has no positive control and, as specified, cannot have one. Attack A2 below is the
repair: a null that holds the firm's earlier size fixed.

### A3-audit. Attack 2's per-account limb is inadmissible by its own reported coverage

The limb reports that the FCA per-1,000-accounts metric exists for 0 of 12 event rows and 0
of all 83 exiter pre-exit rows. An attack with zero coverage on every treated unit cannot
return OVERTURNED under any data-generating process. Under protocol v2 section 2 it is not
an attack; it is an untestable confound, and the honest record is "not testable". The
manuscript prose is close to honest ("recorded as unavailable rather than passed") while the
section heading reads "Outcome: survives" and `RESULTS.md` records "attack 2 SURVIVES" in
the verdict object. The verdict must be reclassified.

### A4-audit. Attack 2's scale-versus-surge limb is an algebraic reparameterisation, and its
### stated conclusion inverts its own arithmetic

Defined in Methods 4.2 as scale = mean of the firm's prior z and surge = z minus scale, so
scale plus surge equals z exactly and span{scale, surge} = span{scale, z}. Fitting
logit = a scale + b surge is identical to fitting logit = b z + (a - b) scale. The reported
joint estimates are 6.79 and 6.32, so b = log 6.32 = 1.8437 and the conditional scale
coefficient is a - b = log 6.79 - log 6.32 = 0.0719, an odds ratio of 1.075 per standard
deviation. In other words, once the current z is in the model, persistent scale adds about 7
per cent to the odds. Near-equality of the two joint coefficients is the exact signature of
a model in which the current covariate carries everything and the decomposition adds
nothing. The paper reads the same two numbers as "Both components carry independent signal"
and describes the exiting lender as "a firm with persistently outsized complaint flow and an
abnormal surge on top". That sentence is not supported by the arithmetic of its own two
numbers. Signature: an algebraic identity presented as a test.

### A5-audit. Attack 2's big-book limb has no point between its own decision boundaries

The restriction is to same-period firms in the top HALF of the intensity distribution. The
twelve exiters sit at within-period percentiles 0.352 to 1.000 with a mean of 0.847
(Table 1). Removing the bottom half removes controls that were never competitive with the
exiters and leaves the exiters at the top of what remains, so the statistic can only rise,
and it does: AUC 0.846 to 0.869, odds ratio 6.61 to 9.87. A restriction whose direction of
effect is fixed in advance is not an attack. The candidate grid contains no restriction
severe enough to reach the region where the claim could fail (top quintile, top decile, top
5 per cent). Signature: a grid with no point between the decision boundaries.

### A6-audit. Both permutation nulls are size-uninformed, so their agreement is not evidence

The row-level scheme permutes event labels within period across all active firms; the
firm-level scheme reassigns each exit identity to a distinct active firm and rebuilds the
risk set. Both draw the pseudo-exiter uniformly from a period containing 31 to 154 firms.
With the real exiters at mean percentile 0.847, any statistic that separates large from
small complaint books returns a large observed value against either null. Both nulls test
"are the exiters unusual in size", which nobody disputes, rather than "are the exiters
unusual given their size". The response to reviewers presents the two nulls' agreement
(null maximum 1.10 against 1.12, both p = 0.0005) as having ruled out a fragility. It shows
only that the two schemes share the same blind spot. Attack A2 below supplies the null that
does not.

### A7-audit. The least-favourable rule was minimised over one dimension while the paper's
### own text prints two lower values

The abstract calls 3.12 "the least favourable pre-specified robustness cut". Section 5.2
prints, at the same h = 4 horizon, an odds ratio of 2.98 on the administrations-plus-CVA
subset and 2.63 on the leave-Amigo-out set. The abstract discloses the 2.63 in a later
sentence but retains the description of 3.12 as the least favourable cut. The candidate
space over which the minimum was taken is the timing ladder alone. This is the defect class
found in batch A and wave 3 and it is visible without running anything. Attack A1 below
derives the space programmatically.

### What was genuine

The post-review round was not empty. Three claims were withdrawn on recomputation and the
withdrawals are real and correctly reasoned: "outside the permutation null at every horizon"
(the coefficient permutation had never been run for the ladder), "predates any public
distress" (the anchor is the exit year, and Amigo's h = 4 window sits inside its public
crisis), and "the claims-management contamination story is tested and fails" (the PPI test
addresses a different channel). The MDE correction from 2.25 to 2.33 at the 11-event cuts is
right, the Schoenfeld arithmetic reproduces exactly at every event count quoted in the paper
(12, 11, 10, 24, 50, 6, 165), the estimand relabelling from hazard to case-control odds ratio
is right, and Appendix A's name-match audit is the correct disclosure for an alias matcher.

But every one of those changes concerns uncertainty reporting, labels or scope. The response
to reviewers says so itself: "The revision changes no headline point estimate." Consistent
with the batch A finding, a three-referee read plus an adversarial verifier moved no number
and left all five defects above standing.

Verdict on the prior attacks: Attack 1 not admissible as specified (no published
falsification threshold, verdict evaluated on rungs other than the one the abstract carries,
and structurally incapable of failing against reverse causation). Attack 2 limb 1 not
admissible (zero coverage on treated units). Attack 2 limb 2 admissible in form but its
reported conclusion contradicts its own coefficients. Attack 2 limb 3 not admissible (fixed
direction of effect). The permutation nulls are admissible tests of a claim the paper does
not need. The post-review round was genuine on uncertainty and labels and touched none of
this.

---

## Part 2. What this paper inherits

UK-29 imports nothing from `_shared-credit-data/` or `_shared-infrastructure/`. A recursive
name-only search of `code/` for those paths, for `sys.path` manipulation and for a
`shared_` prefix returns no file. The batch A propagation channel (the shared Freddie
regime function) is absent here. That is a real point in this paper's favour and it means
the inherited-defect risk is entirely internal.

The internal backbone is `code/uk29lib.py`, 414 lines, imported by all five analysis
scripts (`01_panel.py`, `02_headline.py`, `03_attack.py`, `04_support.py`,
`9x_redteam_fixes.py`), and the two panels it builds,
`data/processed/cc_panel.csv` (2,647 rows, 315 firms, 20 periods) and
`data/processed/fos_panel.csv` (6,696 rows, 696 businesses). Every finding in the paper
reads those two files. Four objects inside that backbone are load-bearing for claims that
never test them.

1. The roster and alias matcher (`FAILED_LENDERS`). The event set is a hand-assembled list
   of 13 named lenders. Two exposures follow. First, provenance: the roster was assembled
   from contemporary accounts of failures that the same accounts attribute to complaints,
   so the event set may be selected on the very mechanism the paper measures. Nothing in
   the paper addresses this; pre-specification addresses when the list was fixed, not how it
   was chosen. Second, false negatives: Appendix A audits which published names each alias
   matched, which catches over-matching, but no check exists for a roster entity trading
   under an unmatched legal name, or for a genuine consumer-credit failure the roster never
   named. Such a firm sits in the control pool. Effect of a defect: an unmatched roster
   entity moves an event row; an unnamed true exit contaminates controls, which the paper
   correctly argues attenuates.

2. The window parser (`months`, `exposure_src`). Every volume is rescaled by 6/m, so a
   defect moves every intensity, every log intensity, every within-period z and every
   percentile, hence Findings 1 to 4 and the whole ladder. 2,506 windows parse from
   published fields, 141 come from the frequency label, 94 rows are twelve-month and 26 are
   other lengths. The paper bounds the exposure of the twelve EVENT rows (all
   window-parsed, none frequency-labelled) but not that of the CONTROL rows, whose
   distribution sets the standardisation the events are scored against.

3. The within-period standardiser (`z`, `pctl`). Mean and standard deviation are taken over
   all firms reporting in period t, the exiter included. Period sizes run 31 to 154 firms,
   so an exiter's self-contribution to its own period moment is not uniform across events,
   and it is largest exactly where the risk set is smallest. Direction is conservative
   (self-inclusion shrinks a high z) but the magnitude is unmeasured and the covariate is
   not comparable across periods of very different width.

4. The uphold crosswalk (`upheld_rate`, `upheld_src`). 2,102 rows fraction-form and 525
   derived from counts in the 2021 H2, 2022 H1, 2022 H2 and 2023 H2 vintages. Finding 5 and
   the uphold ladder rest on it. Two of the twelve event returns (Amigo and Morses Club,
   both 2022 H2) sit inside a count-form vintage, so a crosswalk defect lands directly on
   event rows.

Attacks A6 and A8 below test objects 2, 3 and 4. Attack A3 tests object 1 as far as public
data permits.

---

## Part 3. Registered attacks

Falsification conditions are numbers and are fixed here. The ANALYST may not alter them. If
an attack cannot be implemented as written, the ANALYST records why and returns to this
register for an appended amendment.

Every attack carries two positive controls. Control-F is a case built so the claim is FALSE
by construction; the attack run unchanged must return OVERTURNED. Control-T is a case built
so the claim is TRUE by construction; the attack run unchanged must return SURVIVES. An
attack failing either control is inadmissible and its claim is recorded UNTESTED, which is
not the same as true.

Synthetic panels used as controls are built by copying the real `cc_panel.csv` row and
period structure exactly (2,647 rows, 20 periods, the observed z column) and regenerating
only the event labels from a stated model at SEED=0, so the control shares the real panel's
imbalance, period widths and serial structure.

---

### Attack A1. The least-favourable cut, minimised over a derived candidate space

TARGET CLAIM. Abstract: "Under the least favourable pre-specified robustness cut, measuring
complaints four returns earlier, at least two years before the exit year for every event,
the odds ratio falls to 3.12 (Firth 3.01; 95 per cent interval 1.65 to 5.90; coefficient
permutation p = 0.0015)". Also Section 5.2 and Section 6.1, which repeat 3.12 as the
strictest cut.

CONFOUND. "Least favourable" is a minimum over a candidate space. The reported minimum was
taken over the timing horizon alone. The pipeline demonstrably varies at least five further
dimensions that change the estimate, two of which the paper itself reports as producing
values below 3.12.

EXACT COMPUTATION.
1. Discovery, not listing. Parse `code/01_panel.py`, `code/02_headline.py`,
   `code/03_attack.py`, `code/04_support.py`, `code/9x_redteam_fixes.py` and
   `code/uk29lib.py` with the standard-library `ast` module. Collect (a) every module-level
   or function-level literal list, tuple, set, dict or `range` that appears as the iterable
   of a `for` statement whose body contains a call to the odds-ratio fitting routine, (b)
   every keyword argument of that routine whose default is a bool or a literal, and (c)
   every named constant used in a comparison that subsets the event set or the control set.
   Write the discovered dimensions and their levels to
   `attacks/derived_space.json` before fitting anything. The list is whatever the parser
   finds; do not add or remove levels by hand. If the parser finds a dimension the ADVERSARY
   did not anticipate, it is in the space.
2. Union with the dimensions the panel itself exposes, enumerated from
   `cc_panel.csv` columns rather than written out: for each of the 12 events, the
   leave-one-event-out sets (12 levels); the estimator level {MLE, Firth}; the risk-set
   convention level {headline risk set, case-control}; the balanced-composition level
   {all events at that rung, the 11 firms observable at every rung}; and the control-pool
   level {all controls, controls at or above the exiters' minimum within-period percentile
   in that period}.
3. Form the full Cartesian product. Fit the odds ratio per within-period standard deviation
   of z in every cell that retains at least 6 events and at least 200 control rows. Record
   for every cell: the odds ratio, the firm-clustered 95 per cent interval, the event count,
   the Schoenfeld floor at that event count, and the cell's coordinates.
4. Print the argmin cell beside every number the manuscript reports as least favourable,
   and print the count of cells, the minimum, the 5th percentile, the median and the
   maximum.

FALSIFICATION CONDITION.
- The description "least favourable ... 3.12" is OVERTURNED if the minimum odds ratio over
  the derived space, restricted to cells with at least 6 events, is at or below 3.00.
- It is WEAKENED if that minimum lies strictly between 3.00 and 3.12.
- It SURVIVES only if the minimum is at or above 3.12.
- Separately, the abstract's direction claim is OVERTURNED if at least 10.0 per cent of
  cells with at least 6 events have a firm-clustered 95 per cent interval containing 1.00.
- Prior expectation recorded before the run, from the manuscript's own text: 2.98 and 2.63
  are already in the space, so the first condition is expected to trigger. The number that
  matters is how far below 3.00 the derived minimum goes and whether any cell crosses 1.00.

CONTROL-F (claim false by construction). Build 200 synthetic panels at SEED=0 on the real
row and period structure. In each, draw 12 within-period events from a logistic model with
log odds ratio log(6.5) per standard deviation of z in all cells EXCEPT that, for one
randomly chosen event-type subset of size 6, the event identities are redrawn uniformly at
random over active firms. The true least-favourable value over the space is then near 1.00.
The enumerator must report a minimum at or below 1.50 on at least 190 of the 200 panels and
must name the redrawn subset as the argmin cell on at least 180. Failure means the
enumerator cannot find a low cell that is there.

CONTROL-T (claim true by construction). Build 200 synthetic panels the same way but with the
SAME log odds ratio log(3.5) in every cell and no redrawn subset. The enumerator must report
a minimum at or above 3.12 on at least 190 of 200. Failure means the enumerator manufactures
low minima out of small-sample noise and its verdict against the real panel is worthless.

---

### Attack A2. The size-matched placebo null

TARGET CLAIM. Abstract: "one within-period standard deviation of log
reporting-window-adjusted complaints intensity multiplies the odds of exit by 6.50
(firm-clustered 95 per cent interval 2.69 to 15.69; within-period permutation p = 0.0005)",
and Section 5.1's "permutation evidence is unambiguous at this cut".

CONFOUND. Both nulls the paper runs draw the pseudo-exiter uniformly over the 31 to 154
firms active in the period. The real exiters sit at a mean within-period percentile of
0.847. Any statistic separating large from small complaint books beats such a null. The
question the paper needs answered is whether exit is predicted CONDITIONAL on already being
a large complaint book, and no registered test asks it. The paper's own big-book limb (A5
audit above) cannot, because its restriction only ever raises the statistic.

EXACT COMPUTATION. A size-matched permutation null, 2,000 seeded draws at SEED=0.
1. For each real event i with event return tau_i in period p_i, compute the firm's within-
   period percentile FIVE returns earlier, pct_i(tau_i - 5), from `cc_panel.csv`. Where a
   firm has fewer than five prior returns, use its earliest observed percentile and record
   which events that affects.
2. Bin percentiles into deciles within period. Where a period has fewer than 50 active
   firms, use quintiles instead, and print the bin widths actually used for every event.
3. In each draw, reassign each exit identity to a DISTINCT firm active in the same period
   whose lagged percentile falls in the same bin, drop that pseudo-exiter's later rows, and
   rebuild the risk set exactly as the real one is built. If a bin contains fewer than 3
   eligible firms, widen to the adjacent bin and record how often that happens.
4. Refit the h = 0 odds ratio and the h = 4 odds ratio in every draw. Report the null median,
   the null 95th percentile, the observed value's matched-null p under the add-one
   convention, and the same for the AUC.

FALSIFICATION CONDITION.
- The headline is OVERTURNED if the size-matched null's MEDIAN odds ratio at h = 0 is at or
  above 2.25 (the design's own 12-event floor), or if the observed 6.50 has matched-null
  p greater than 0.05.
- It is WEAKENED if the null median lies in [1.50, 2.25) or the matched-null p lies in
  (0.005, 0.05].
- It SURVIVES if the null median is below 1.50 and the matched-null p is at or below 0.005.
- The same three conditions apply separately at h = 4 against the floor 2.33 and the
  observed 3.12.

CONTROL-F. Synthetic panels at SEED=0 in which exit is generated from LAGGED size alone:
logit = -6 + 3.0 z(tau - 5), with no dependence on z at the event return. The claim
"complaints intensity at the event return predicts exit" is false by construction here in
the sense that matters. The attack must return OVERTURNED (null median at or above 2.25, or
matched-null p above 0.05) on at least 190 of 200 panels.

CONTROL-T. Synthetic panels in which exit is generated from the event-return covariate alone
with the lagged position broken: assign each firm an independent draw for z(tau - 5), then
generate logit = -6 + 1.87 z(tau). The attack must return SURVIVES (null median below 1.50
and matched-null p at or below 0.005) on at least 190 of 200 panels.

---

### Attack A3. The segment confound, with the segment derived rather than judged

TARGET CLAIM. Abstract and Section 5.1: complaints intensity predicts verified exit. Section
6.4 concedes that "all twelve exits are high-cost or subprime lenders while the controls
span the whole published consumer-credit sheet" and calls the confound unmeasurable. It is
partly measurable on data already on disk.

CONFOUND. If high-cost lending was extinguished by policy and high-cost lenders carry large
complaint books, then a covariate that ranks firms by complaint book ranks segments, and the
odds ratio measures "high-cost lenders died", not "complained-about lenders died".

EXACT COMPUTATION.
1. Derive a segment label without naming any firm. For each of the 315 firms take its
   EARLIEST observed return and build the feature vector (FOS Banking and Credit share of
   total new cases from `fos_panel.csv` via the existing join, firm-reported uphold rate,
   closed over received ratio, log received). Standardise, impute missing FOS share by the
   period median, and fit k-means with k = 2, 3 and 4 at SEED=0 with 50 restarts. Report
   cluster sizes and the exiters' cluster membership. The label is whatever k-means returns;
   no firm is assigned by hand.
2. Refit the headline with the derived cluster entered as fixed effects:
   logit = alpha_cluster + beta z. Report beta's odds ratio and firm-clustered interval at
   k = 2, 3 and 4, at h = 0 and at h = 4.
3. Report the cluster-only model's own discrimination (the odds ratio for the exiters'
   modal cluster) so the reader can see how much the segment alone buys.

FALSIFICATION CONDITION.
- OVERTURNED if, at any of k = 2, 3, 4, the cluster-adjusted h = 0 odds ratio falls to at or
  below 2.25 or its firm-clustered 95 per cent interval contains 1.00.
- WEAKENED if the cluster-adjusted h = 0 odds ratio lies in (2.25, 4.00].
- SURVIVES if it exceeds 4.00 at every k with an interval excluding 1.00.

CONTROL-F. Synthetic panels at SEED=0 in which exit depends only on the derived cluster:
logit = -6 + 2.5 * 1{firm in the exiters' modal cluster}, with z left at its observed values.
The attack must return OVERTURNED on at least 190 of 200 panels.

CONTROL-T. Synthetic panels in which exit depends only on z, with cluster membership
independently reshuffled across firms so that segment and exit are orthogonal. The attack
must return SURVIVES on at least 190 of 200, and the cluster-adjusted odds ratio must sit
within 15 per cent of the unadjusted one.

---

### Attack A4. The 1,000-complaint recovery is selection on the regressor

TARGET CLAIM. Section 5.4: "Restricting to the 50 disappearances with at least 1,000
complaints in the final observed return, which cannot be threshold churn ..., the gradient
flips to an odds ratio of 2.32 ($p = 1.7 \times 10^{-7}$), consistent with the verified arm
after label-noise attenuation; the remaining unverified labels attenuate this estimate
toward zero, so it is a lower bound on the true-exit gradient in that stratum." Also the
abstract's framing of the 0.605 inversion as a publication-threshold artefact.

CONFOUND. The 2.32 is obtained by selecting EVENTS on high final-return complaint volume,
which is the regressor, while leaving the control pool unselected. Under pure threshold
churn with no true complaints-to-exit relation, that selection mechanically produces an odds
ratio above 1. The manuscript reads the same number as a conservative lower bound on a true
gradient.

EXACT COMPUTATION.
1. Fit an AR(1) to log intensity within firm on the real panel (pooled, with period effects),
   at SEED=0. Record the coefficient and residual scale actually estimated.
2. Simulate 2,000 panels: keep the real firm and period structure and the first observed log
   intensity of every firm, propagate the AR(1) forward, and declare a firm "disappeared"
   at the first return after which its simulated intensity would fall below the published
   naming floor (500 on a six-month window, 1,000 on a twelve-month window, using each row's
   own `months`). No dependence on any true exit process is introduced: the true odds ratio
   is 1 by construction.
3. In each simulated panel, apply the manuscript's exact restriction (final observed return
   with at least 1,000 received) and refit the odds ratio per standard deviation of z.
4. Report the simulated null distribution of the restricted odds ratio, and the observed
   2.32's p-value against it.
5. Second limb, on the same simulations: report the UNrestricted naive odds ratio, to
   establish how much of the 0.605 inversion is mechanically forced by the naming floor
   alone.

FALSIFICATION CONDITION.
- The "lower bound on the true-exit gradient" reading is OVERTURNED if the simulated
  no-effect null's MEDIAN restricted odds ratio is at or above 2.00, or if the observed 2.32
  has p greater than 0.05 against that null.
- WEAKENED if the null median lies in [1.40, 2.00).
- SURVIVES if the null median is below 1.40 and p is at or below 0.01.
- Second limb, reported not adjudicated: the fraction of the log(0.605) inversion reproduced
  by the naming floor with a true odds ratio of 1. If the simulated median unrestricted odds
  ratio is at or below 0.70, the manuscript must say that the inversion is largely mechanical
  rather than an empirical discovery about label noise, which strengthens the disclosure
  lesson and weakens the "difference between a result and its inversion" framing.

CONTROL-F. The step-2 simulation IS the false case: it contains no true gradient. If the
attack returns a restricted odds ratio distribution centred at or above 2.00 there, the
manuscript's reading is overturned; if it returns one centred at 1.00, the attack has shown
it can distinguish. Either way the control is informative only if the second control passes.

CONTROL-T. Re-simulate with a true relation injected: generate disappearance from
logit = c + log(2.32) z on top of the same AR(1) and naming floor, calibrated so that 50
events survive the 1,000-complaint restriction. The attack must recover a restricted odds
ratio whose 95 per cent interval contains 2.32 on at least 190 of 200 panels, and must
return p at or below 0.05 against the no-effect null on at least 190. Failure means the
simulation machinery cannot see a real gradient and the attack is inadmissible.

---

### Attack A5. The uphold divergence is mechanically induced and compared to the wrong market

TARGET CLAIM. Abstract: "Dying lenders also fought their complaints: they upheld 25.5 per
cent of the complaints they closed against 41.6 per cent for the surviving market, while the
ombudsman upheld a median 56.9 per cent of cases against them versus 36.1 per cent
elsewhere." Section 5.5: "The divergence is the signature of the redress-driven death ... a
quality-adjusted signal that no volume metric carries."

CONFOUND, two limbs. (i) A complaint reaches the ombudsman largely because the firm rejected
it. A firm with a low own-uphold rate therefore sends the ombudsman a sample composed of
cases it refused, which raises the ombudsman's uphold rate against it. The two halves of the
"divergence" are two views of one quantity and the gap is partly an identity. (ii) The
comparators are unmatched: the FCA side compares the exiters to the whole published
consumer-credit sheet, and the FOS side to all named FOS businesses, mostly insurers and
banks. Product mix and book size are uncontrolled.

EXACT COMPUTATION.
1. Limb one. On the 1,242 firm-period rows of `cc_panel.csv` carrying both `upheld_rate` and
   `fos_bc_upheld`, regress `fos_bc_upheld` on `upheld_rate` with period fixed effects.
   Report the slope and its firm-clustered interval. Then compute the exiters' mean residual
   over their pre-exit rows with a firm-clustered 95 per cent interval on 12 clusters, and
   convert it to percentage points.
2. Limb two, FCA side. Recompute the firm-side gap against comparators matched within period
   on within-period intensity DECILE (quintile where a period has fewer than 50 firms).
   Report the matched gap in percentage points with a firm-clustered interval, against the
   unmatched 27.2 versus 43.4 row-level gap of 16.2 points.
3. Limb two, FOS side. Recompute the ombudsman gap using only FOS businesses whose Banking
   and Credit share of total new cases is at least 0.9 (1,674 rows, 252 businesses in
   `fos_panel.csv`), and additionally matched on decile of total new cases within period.
   Report the matched gap against the unmatched 20.8-point gap.

FALSIFICATION CONDITION.
- The "signature" claim is OVERTURNED if EITHER the exiters' ombudsman-uphold residual after
  conditioning on their own firm-reported uphold rate and period falls below 5.0 percentage
  points or its 95 per cent interval contains 0, OR the intensity-decile-matched firm-side
  gap falls below 5.0 percentage points or its interval contains 0.
- WEAKENED if the residual lies in [5.0, 10.0) points or the matched firm-side gap lies in
  [5.0, 10.0) points.
- SURVIVES if the residual is at or above 10.0 points with an interval excluding 0 AND the
  matched firm-side gap is at or above 10.0 points with an interval excluding 0.

CONTROL-F. Synthetic firm-period data at SEED=0 in which the ombudsman rate is generated as
a deterministic decreasing function of the firm rate plus noise,
fos = 0.75 - 0.6 * firm_rate + N(0, 0.08), and the exiters differ from the market ONLY in
having a firm rate 16 points lower. The residual is 0 by construction. The attack must
return OVERTURNED on at least 190 of 200 replicates.

CONTROL-T. The same generator with an extra +20 percentage points added to the exiters'
ombudsman rate beyond the mechanical relation. The attack must return SURVIVES, with the
recovered residual at or above 15.0 points and its interval excluding 0, on at least 190 of
200.

---

### Attack A6. Manuscript against results objects, and the calendar arithmetic

TARGET CLAIM. Every number in the abstract, Tables 1, 2 and 3, Sections 5.1 to 5.6, the
Discussion and the Conclusion; and specifically the abstract's "at least two years before the
exit year for every event" and Section 6.3's "25 to 55 months".

CONFOUND. Batch A found the recorded headline of UK-16 wrong on its face against its own
published cuts. A manuscript number with no counterpart in a results object is unverifiable
regardless of how good the pipeline is.

EXACT COMPUTATION.
1. Extract every numeric literal from `manuscript/MANUSCRIPT.md` with its surrounding 120
   characters. Flatten `results/panel.json`, `results/headline.json`, `results/attack.json`,
   `results/support.json` and `results/redteam_fixes.json` to leaf paths. Match each
   manuscript literal to the nearest leaf value by relative tolerance 5e-3. Report every
   manuscript number with NO match, and every manuscript number whose nearest match differs
   by more than display rounding.
2. Recompute the h = 4 calendar gaps directly from `cc_panel.csv` (`end_year`, `end_month`,
   `months`) and the roster exit years in Table 1, without using any stored gap value, and
   check the minimum against the abstract's "at least two years".
3. Named checks the ADVERSARY flags in advance, to be reported explicitly whatever the sweep
   returns: the big-book restriction p-value 3.7e-07 in Section 5.3, which does not appear in
   `RESULTS.md`; the row-level null maximum 1.12 in Section 5.1; the 6,696 FOS rows and 2,651
   Banking and Credit uphold rows of Section 3.2; and the Section 5.4 parenthetical that a
   final return of at least 1,000 received "sits at or above twice the six-month naming
   floor on any window", which is false for a twelve-month return whose floor is itself
   1,000.

FALSIFICATION CONDITION.
- OVERTURNED if any number in the ABSTRACT has no matching leaf in any results object, or
  differs from its match by more than display rounding.
- OVERTURNED if the minimum recomputed h = 4 calendar gap is below 24 months.
- WEAKENED if between 1 and 5 numbers outside the abstract fail to match.
- SURVIVES if every abstract number matches and at most 5 non-abstract numbers are
  unmatched, each with a stated reason.

CONTROL-F. Copy the manuscript, perturb 10 numbers at random by between 1 and 20 per cent at
SEED=0, and run the sweep. It must flag at least 9 of the 10. Failure means the matcher is
too loose to detect the defect it exists to detect.

CONTROL-T. Run the sweep on the unmodified manuscript against results objects regenerated by
a full clean pipeline re-run. Any flag raised here that is not raised against the stored
objects indicates non-determinism rather than a manuscript error, and must be reported
separately.

---

### Attack A7. The scale-and-surge decomposition and the ladder-shape claims

TARGET CLAIM, three sentences. Section 5.3: "Both components carry independent signal, and
the case means (scale +0.85, surge +0.28) describe the exiting lender as a firm with
persistently outsized complaint flow and an abnormal surge on top." Section 5.2: "the signal
peaks one return before the final pre-exit-year return: the odds ratio is 7.91 at h = 1
against 6.61 at h = 0 ... The lead is not manufactured by the last observation." Section 5.2:
"the decline with horizon is decay, not composition."

CONFOUND. The first is an algebraic reparameterisation reported as a finding (see A4-audit).
The second and third compare point estimates from heavily overlapping fits on 11 or 12 events
with no test of the difference.

EXACT COMPUTATION.
1. Refit the joint model in the equivalent basis logit = b z + g scale, and report g's odds
   ratio and its firm-clustered interval directly. This is the quantity the sentence claims
   is large.
2. Paired firm-cluster bootstrap at SEED=0, 2,000 resamples, of the difference
   log OR(h = 1) minus log OR(h = 0), on the SAME resampled firms in both fits. Report the
   95 per cent interval of the difference.
3. Paired firm-cluster bootstrap of log OR(h = 0) minus log OR(h = 4) on the balanced
   11-firm set, and of the mixed-minus-balanced difference at h = 0, to test whether the
   "decay, not composition" statement is distinguishable.

FALSIFICATION CONDITION.
- "Both components carry independent signal" is OVERTURNED if the conditional scale odds
  ratio g has a 95 per cent interval containing 1.00, or a point estimate below 1.50.
  Prior expectation from the paper's own numbers: g = exp(log 6.79 minus log 6.32) = 1.075,
  so this is expected to trigger.
- "The signal peaks at h = 1" is OVERTURNED if the paired bootstrap interval for
  log OR(h = 1) minus log OR(h = 0) contains 0.
- "Decay, not composition" is OVERTURNED if the paired bootstrap interval for
  log OR(h = 0) minus log OR(h = 4) on the balanced set contains 0; it is UNTESTED as a
  comparative claim if the mixed-minus-balanced interval at h = 0 also contains 0, since in
  that case the design cannot separate the two explanations at all.

CONTROL-F. Synthetic panels at SEED=0 with exit generated from z alone (no separate scale
effect) and with the horizon profile flat by construction (the same log odds ratio at every
h). All three sentences are false there. The attack must return OVERTURNED on all three, on
at least 190 of 200 panels.

CONTROL-T. Synthetic panels with (a) a genuine additional scale effect of odds ratio 2.0
conditional on z, and (b) a genuine horizon profile with log odds ratios 1.6, 2.1, 1.6, 1.4,
1.1 at h = 0 to 4. The attack must return SURVIVES on the scale sentence and on the peak
sentence on at least 190 of 200 panels. Failure means the bootstrap has no power at 12 events
and the comparative sentences are UNTESTED rather than false, which must be recorded as such.

---

### Attack A8. Panel-build defects: exposure, self-inclusion and the uphold crosswalk

TARGET CLAIM. Every finding, through the shared panel identified in Part 2.

CONFOUND. Three construction choices are load-bearing and untested.

EXACT COMPUTATION.
1. Exposure. Refit the headline and the full ladder with (a) `months` forced to 6 for every
   row, (b) the 141 frequency-label rows dropped, (c) the 94 twelve-month rows dropped, and
   (d) volumes converted per month rather than per six months. Report the four odds ratios
   against 6.50 and 3.12.
2. Self-inclusion. Recompute z with leave-one-out period moments (mean and standard
   deviation computed excluding the row itself) and refit. Report the odds ratio and the
   change in each exiter's percentile.
3. Period width. Regress the exiters' z on the number of active firms in their period and
   report the slope; refit the headline restricted to periods with at least 100 active firms.
4. Uphold crosswalk. For every firm observed on both sides of a vintage boundary into or out
   of 2021 H2, 2022 H1, 2022 H2 and 2023 H2, compute the within-firm jump in `upheld_rate`
   across the boundary, and compare the median jump at crosswalk boundaries with the median
   jump at non-crosswalk boundaries. Refit Finding 5's firm-side gap excluding count-form
   rows.

FALSIFICATION CONDITION.
- The headline is OVERTURNED if any single one of the four exposure variants moves the h = 0
  odds ratio outside [4.00, 10.00] or the h = 4 odds ratio outside [2.00, 5.00].
- It is OVERTURNED if leave-one-out standardisation moves the h = 0 odds ratio by more than
  25 per cent in either direction.
- The uphold crosswalk is OVERTURNED if the median within-firm jump at crosswalk boundaries
  exceeds the median jump at non-crosswalk boundaries by more than 5.0 percentage points, or
  if excluding count-form rows moves Finding 5's firm-side gap below 8.0 percentage points.
- WEAKENED if any variant moves an estimate by 15 to 25 per cent.
- SURVIVES if every variant sits inside the ranges above.

CONTROL-F. Rebuild the panel with a deliberately corrupted window parser: set `months` to 12
for a random 10 per cent of rows at SEED=0. The attack must flag the exposure limb as
OVERTURNED, or must report a movement it can attribute to the corruption, on at least 190 of
200 replicates.

CONTROL-T. Rebuild the panel with the window parser intact but with an irrelevant column
permuted (for example `firm_group`), so nothing that matters changes. The attack must return
SURVIVES on all four limbs on at least 190 of 200 replicates. Failure means the attack fires
on noise.

---

## Part 4. Claims registered, and what falls with what

| Claim | Where | Attacks |
|---|---|---|
| C1 least favourable cut is 3.12 (1.65 to 5.90) | Abstract, 5.2, 6.1 | A1, A7 |
| C2 headline odds ratio 6.50, AUC 0.85 | Abstract, 5.1 | A2, A3, A8 |
| C3 naive proxy inverts to 0.605; restricted 2.32 is a lower bound | Abstract, 5.4, 6.2 | A4 |
| C4 uphold divergence is the signature of redress-driven death | Abstract, 5.5, 7 | A5 |
| C5 the headline is not book size | 5.3, 6.1 | A2, A3, A7 |
| C6 decay not composition; signal peaks at h = 1 | 5.2 | A7 |
| C7 lead of at least two years on the exit year for every event | Abstract, 6.3, 7 | A6 |
| C8 every manuscript number reproduces from a results object | whole paper | A6 |
| C9 panel construction is not load-bearing | 3.1, 4.1 | A8 |

If A1 triggers, the abstract's least-favourable sentence must be restated over the derived
space and the paper's calibration language rewritten; nothing else falls.
If A2 triggers, C2 and C5 fall together and the paper becomes a measurement paper about
which firms were large, not about which were complained about.
If A3 triggers, the contribution narrows to a segment statement and the motor-finance
transfer argument of Section 6.3 goes with it.
If A4 triggers, Section 5.4's "lower bound" sentence goes and the methodological
contribution changes from a discovery to a mechanical caveat, which is still publishable.
If A5 triggers, C4 goes and with it the paper's only quality-adjusted claim, the one that
distinguishes the UK registers from the CFPB database.
If A7 triggers on the scale sentence alone, one sentence of Section 5.3 is wrong and the
attack-2 verdict must be restated; the headline is untouched.

## Part 5. Registered expectations

Recorded before any run so that the adjudication cannot be reread as prediction. From the
manuscript's own printed numbers the ADVERSARY expects A1 and the scale limb of A7 to
trigger. A2 is the attack most likely to change the paper and its outcome is genuinely
unknown to the ADVERSARY. A6 is expected to return one or two unmatched non-abstract numbers.
A4 and A5 are open. A8 is expected to survive, and if it does that is worth stating, because
the panel build is the one part of this paper with no external dependency at all.
