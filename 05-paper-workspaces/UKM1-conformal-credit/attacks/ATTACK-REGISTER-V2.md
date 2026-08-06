# UK-M1 attack register, protocol v2

Paper: "Marginal Coverage Is Not Reliability: Class-Conditional Conformal Default
Prediction Across Macroeconomic Regimes". Target: European Journal of Operational Research.

Role: ADVERSARY. Written blind to `code/*.py` and to `results/*.json`. Sources read:
`SPEC.md`, `RESULTS.md`, `BUILD-STATUS.md`, `manuscript/MANUSCRIPT.md`,
`manuscript/response-to-reviewers.md`, `_shared-credit-data/docs/FOUNDATION-RESULTS.md`,
`_shared-credit-data/code/GSE_INGEST_README.md` (data dictionary), and the processed
panel itself (`data/processed/freddie_sample_parts/*.parquet`, schema and aggregates only).
No analysis script and no results JSON was opened.

Registered 2026-08-06. APPEND ONLY after this date. Amendments go at the foot with reasons.

---

## Part 1. Audit of the attacks this paper already carries

There is no `attacks/` directory prior to this file and no pre-registered falsification
condition anywhere in the workspace. `SPEC.md` names two attacks to be run "BEFORE writing
prose": label timing and delayed defaults, and origination mix shift versus true covariate
shift. Neither was ever registered with a number it had to beat. What follows judges the
eight checks the paper does carry, by whether each was CAPABLE of returning a verdict
contradicting the claim it is offered against.

### E1. Within-source-era control. GENUINE.
Section 4.9 attaches a pre-crisis calibrate / pre-crisis test control to every coverage
figure. It returns 0.908 (60m) and 0.918 (36m) at the 0.90 target while every shifted cell
collapses. A broken machinery, a leaking split or a mis-specified per-class quantile would
have shown here as a collapsed control, and it did not. This is a real claim-true positive
control and it is the strongest thing in the file.

### E2. Horizon-spill check at K = 36. UNFAILABLE. Arithmetically pinned.
Section 5.1 and RESULTS.md Finding 8.3 report that "0.0 per cent of the pre-crisis
calibration defaults have their credit event fall in the crisis calendar window (from
200712 onward)" and read it as clearing the label-timing confound.

That result is forced by the design and cannot take any other value. The latest pre-crisis
origination month in the panel is 200410. A 36-month outcome window from 200410 closes at
200710. The test asks for credit events at or after 200712. No dataset carrying this regime
taxonomy and this horizon can return a non-zero figure. Verified directly on the panel:
7,213 pre-crisis defaults fall inside the 36-month window, the share with a credit event at
or after 200712 is 0.0000, and the maximum event month observed is 200710.

This is the wave-3 "algebraic identity presented as a check" signature exactly.

The same computation at K = 60 returns 15.50 per cent (13,017 pre-crisis defaults inside
the window, 2,017 of them with a credit event at or after 200712, latest 200910). That
number appears nowhere in the manuscript, and the 60-month arm carries Table 1, Table 2,
Table 4b, Table 5 and the whole of the equal-reliability arm in Table 6. The manuscript
asserts the direction of the K = 60 bias ("imports harder, later defaults into the calm
calibration ... makes the measured out-of-time collapse smaller") and never computes it.
Attack A3 below computes it.

### E3. Spill-free control at 0.852. UNFAILABLE AS USED.
Offered as reassurance that the calm-calibration narrative survives. It has no
pre-registered pass line, and 0.852 sits 4.8 points below the 0.90 target it is read
against yet is reported as holding. A control that can be read as passing at any value it
returns is not a control. It is also a within-source control, so it does not bear on the
cross-boundary claim it is offered to protect.

### E4. Weighted-CP marginal leg (SPEC attack 2, round 1). WRONG ESTIMAND, UNDER-POWERED.
This one did fail, in the sense that it returned a result the authors acted on, but it
returned it about the wrong quantity: it tested marginal coverage while the claim is about
default-class coverage, so it was incapable of contradicting the default-class claim in
either direction. It nonetheless drove the concept-shift reading that shipped in an earlier
draft and was later retracted. Separately it is under-powered by construction: n = 3,000
against a 60,000-loan baseline, Monte-Carlo standard error near 0.6 points, and the gap it
reports (0.852 against 0.858) is one standard error. The manuscript now concedes both
points, which is the right outcome, but the check should never have been admissible as a
mechanism test.

### E5. Weighted-CP defaulter-class leg (round 2, Table 4a). UNFAILABLE AS CONSTRUCTED.
This is the corrected mechanism test and it carries the abstract's third clause. It has
only a positive arm. Both columns of Table 4a are repairs that use crisis-era information
(the manuscript concedes the domain classifier is fit on the crisis defaulter slice), and
nothing in the design returns a verdict contradicting "covariate shift". In particular a
degenerate weighting returns the same "repair": Appendix B states that when the calibration
mass does not reach 1 minus alpha the residual sits on the test point's atom at plus
infinity, so the prediction set becomes {0, 1} and covers trivially. No abstention rate, no
mean set size, no effective sample size of the weighted calibration and no placebo
weighting is reported for this arm, and the manuscript's own identification argument
requires a case in which the weighting FAILS to repair. No such case is run. Attack A4
supplies one.

### E6. Marginal decomposition identity (Sections 6.2 and 7.1). IDENTITY, correctly used.
`marginal = (1 - pi) * cov_nondefault + pi * cov_default` holds by definition and cannot
fail. Sections 6.2 and 7.1 present it as an explanation rather than as a test, which is
legitimate. Its use in response R1-Major-1 to establish which predictor's marginal sits in
Table 3 does have discriminating power and is also legitimate. Recorded so that it is not
later re-presented as a robustness check.

### E7. Eight-seed repetition. GENUINE, and it bit.
It retired the fine ordering among the shocked regimes (post-crisis and COVID intervals
overlap) while leaving the collapse standing. An attack that changes the paper is an attack.
This is the second real control in the file.

### E8. Wilson binomial intervals. NOT AN ATTACK.
A deterministic function of a point estimate and a count. Correctly not offered as an
attack, though response R1-Major-2 leans on them as the substitute for the declined
multi-seed run.

### Audit verdict
Two of the eight checks (E1, E7) are genuine and one of those changed the paper. Three
(E2, E3, E5) were structurally incapable of returning a verdict contradicting the claim
they are offered against, and E2 is pinned by arithmetic in the strict wave-3 sense. E4 was
capable of failing but about a different quantity from the one claimed. The two attacks the
SPEC actually mandated are, on this reading, both unsatisfied: label timing was tested only
at the horizon where it cannot exist, and covariate versus concept shift was tested first at
the wrong estimand and then with a one-sided experiment.

### Documentation defects found without computation
- D1. Section 5.1 states "All numbers in this paper are single-sample (seed 0) point
  estimates ... multi-seed replication is left to future work" while Sections 6.3 and 7.4
  report an eight-seed repetition. Round-one text survived in a section the round-two
  rebuild did not edit. Wave-3 withdrawal-sweep signature.
- D2. `response-to-reviewers.md` is stale against the manuscript it accompanies. It declines
  outstanding items 1 and 2 as impossible ("sklearn is unavailable in the revision
  environment") when the manuscript reports both as done (eight seeds; weighted per-class
  threshold on default-class coverage). It also states that every number traces to one of
  "four results JSON files" when there are five.
- D3. Section 5.1 states the stratified sample is "roughly 4.2 million loans". The panel on
  disk is 107 quarter files at exactly 50,000 rows each, 5,350,000 loans, a 27 per cent
  mismatch. This is the backbone shared with UK-M2, UK-M3 and UK-M4. Attack A7 formalises it.
- D4. House rule is SEED = 0. Appendix E discloses `random_state = 1` for the crisis draw in
  the repair, fairness and survival arms, so Table 5's baseline (0.786) is a different draw
  from Table 2's headline (0.779) and the repair curve does not start from the headline.
  Disclosed, therefore not concealed, but it means the repair claim and the collapse claim
  are not measured on the same crisis sample.
- D5. The abstract states that split-conformal sets "keep marginal coverage and over-cover
  after a shock (0.90 to 0.99)". Table 4b row 1 reports split-conformal marginal coverage of
  0.858 against a 0.90 target at the crisis boundary, with the note "loses marginal coverage
  across boundary". The 0.90 to 0.99 band is Table 3's column, which the Table 3 caption
  states explicitly "is not the split-conformal marginal". The abstract therefore attributes
  the label-conditional predictor's marginal to split conformal. Attack A1 settles it.

---

## Part 2. Registered attacks

Common rules for the ANALYST.

- Shared venv only: `_shared-credit-data/.venv/bin/python`. SEED = 0 unless an attack fixes
  a seed sequence. Deterministic. No installs.
- CANDIDATE SPACES ARE DERIVED, NOT LISTED. Wherever an attack takes a minimum or a range
  over cells, the cell set is enumerated at run time from dimensions read off the artefacts,
  never typed out: regimes from `sorted(frame['regime'].cat.categories)` on the panel;
  origination quarters from the part-file listing; feature columns from the parquet dtypes;
  alpha levels and score names from the pipeline's own configuration and the public surface
  of `_shared-credit-data/code/conformal.py` discovered by reflection (`dir()` / registry),
  not by transcription. Every reported minimum or maximum is printed together with the cut
  that produced it.
- GRIDS MUST CONTAIN INTERIOR POINTS. Any budget or threshold grid must carry at least three
  points strictly between the decision boundaries the claim names.
- TWO CONTROLS PER ATTACK, RUN WITH THE ATTACK CODE UNCHANGED. The claim-false control must
  return OVERTURNED and the claim-true control must return SURVIVES. If either gate fails,
  the attack is inadmissible, its result is discarded, and the claim is recorded as UNTESTED,
  which is not the same as true.
- The synthetic constructions below use `generate_regime_panel` from
  `_shared-credit-data/code/data.py`, which `BUILD-STATUS.md` records as carrying a known
  covariate shift and a known macro-shock concept shift as independently switchable
  components with stored ground-truth PD. If either component cannot be switched
  independently, the ANALYST does not improvise: record the blocker and return to the
  ADVERSARY for an amendment in the open.

---

### A1. The abstract's marginal-coverage clause is measured on the wrong predictor

CLAIM UNDER ATTACK. Abstract, sentence 3: "Split-conformal probability-of-default sets
calibrated on a calm pre-crisis era keep marginal coverage and over-cover after a shock
(0.90 to 0.99 across the 2008, post-crisis, COVID-19 and 2022 rate-shock regimes)." Repeated
in Highlight 1, Section 1 paragraph 3 and the Conclusion.

CONFOUND. The 0.90 to 0.99 band is Table 3's marginal column, which the Table 3 caption
states is the LABEL-CONDITIONAL predictor's marginal and "not the split-conformal marginal".
Split conformal's own marginal is reported at exactly one boundary, the 60-month crisis
boundary in Table 4b, where it is 0.858 against a 0.90 target. Whether split conformal's own
marginal holds across the four 36-month boundaries is unmeasured anywhere in the paper.

COMPUTATION. Rerun the 36-month multi-regime design. For the SPLIT construction (single
pooled quantile) compute marginal coverage for every cell in the derived candidate set:
{out-of-time regimes present in the panel with at least 200 realised defaults in the test
cell} x {alpha levels the pipeline exposes} x {nonconformity scores the conformal module
exposes}, plus the in-regime control cell. Repeat at the 60-month horizon. Report the
minimum over the candidate set together with its winning cut, and the full cell table.

FALSIFICATION CONDITION. Let m be the minimum split-conformal marginal coverage over the
candidate set and let (1 - a) be that winning cell's own nominal level.
- OVERTURNED if m < (1 - a) - 0.010.
- WEAKENED if (1 - a) - 0.010 <= m < (1 - a).
- SURVIVES if m >= (1 - a) for every cell AND the maximum over out-of-time cells is at
  least 0.98, so that "over-cover after a shock" is also supported.

CONTROL, CLAIM FALSE, must return OVERTURNED. Build a target era by resampling the
pre-crisis held-out test set with selection probability proportional to the base model's
predicted PD raised to a power tuned so that realised split-conformal marginal coverage
lands near 0.80 at alpha = 0.1. Marginal coverage is then broken by construction. Run A1
unchanged.

CONTROL, CLAIM TRUE, must return SURVIVES. Calibrate and test on a uniform random split of
pre-crisis loans only, exchangeable by construction, where split conformal's marginal
coverage is guaranteed at least 1 minus alpha. Run A1 unchanged.

---

### A2. The abstract's "14 to 45 points" range rests on the cell the paper disclaims

CLAIM UNDER ATTACK. Abstract and Conclusion: default-class coverage "collapses across every
boundary, in both macro directions, by 14 to 45 points".

CONFOUND. Two. First, the 45-point endpoint is supplied by the COVID cell (0.452 against
0.90), and Section 5.1 declares that cell confounded by CARES-Act forbearance, flags it in
Table 3, and says it is "given a reduced role in the headline". A range whose upper endpoint
is the disclaimed cell is not supported by the evidence the paper is willing to stand
behind. Second, the gaps are measured against the nominal 0.90 rather than against the
realised in-regime control (0.918 at 36 months), so the boundary effect is confounded with
any in-regime shortfall.

COMPUTATION. Over a candidate set derived programmatically as {regimes from the panel's own
categories, excluding the calibration regime, retaining cells with at least 200 realised
defaults} x {alphas the pipeline exposes} x {horizons the pipeline computes}, compute
default-class coverage per cell with Wilson intervals, then form three ranges:
(i) as printed, nominal minus coverage, all cells;
(ii) confound-screened, dropping every cell the manuscript flags as confounded, nominal
minus coverage;
(iii) control-referenced, in-regime control coverage minus cell coverage, on the screened
set. Print the winning cut for each endpoint.

FALSIFICATION CONDITION. Let [L, U] be range (ii) at alpha = 0.1 in percentage points.
- OVERTURNED if U < 40.0 or L > 18.0.
- WEAKENED if 40.0 <= U < 45.0, or if L differs from 14.0 by more than 2.0, or if range
  (iii)'s upper endpoint is below 40.0.
- SURVIVES if L is within 2.0 of 14.0 and U is at least 45.0 on the screened set.

CONTROL, CLAIM FALSE, must return OVERTURNED. Synthetic regime panel with the covariate
tilt calibrated so that true default-class coverage lands at 0.70 in every shifted regime,
so the true range is [20, 20] and a claim of 14 to 45 is false by construction. Run A2
unchanged against the claim.

CONTROL, CLAIM TRUE, must return SURVIVES. Same generator, two shifted regimes tuned so
default-class coverage lands at 0.76 and 0.45, so the true range is [14, 45]. Run A2
unchanged.

---

### A3. The 60-month arm's label spill, which the SPEC mandated and the paper never measured

CLAIM UNDER ATTACK. Sections 3, 5.1 and 7.4: the fixed-horizon spill "imports harder, later
defaults into the calm calibration, which raises the calm-era default threshold and thereby
makes the measured out-of-time collapse smaller than it would be under strictly
within-regime labelling; the direction of the headline is therefore conservative". Also the
60-month results themselves: Tables 1, 2, 4b, 5 and 6.

CONFOUND. Measured directly on the panel: at K = 60, 15.50 per cent of pre-crisis defaults
inside the outcome window have their credit event at or after 200712, that is, inside the
crisis calendar window, with the latest at 200910. The direction of the resulting bias is
asserted and never computed, and the only spill check the paper runs is at K = 36, where the
answer is pinned at zero by arithmetic (audit item E2).

COMPUTATION. Derive the spill-free calibration set programmatically: from the panel's own
`date` column and the crisis start month implied by the Section 4.8 taxonomy, retain
pre-crisis vintages satisfying `date + K months < crisis_start`, with K read from the
pipeline's horizon setting rather than typed. Refit the base model, the split quantile and
both per-class quantiles on that restricted calm set only. Recompute, at alpha 0.1 and 0.2:
in-regime control default-class coverage, crisis default-class coverage, post-crisis
default-class coverage, and the base-model AUC and ECE of Table 1. Report each against its
printed counterpart, with the retained-vintage span printed.

FALSIFICATION CONDITION. Let c60 be spill-free crisis default-class coverage at alpha = 0.1
and ctrl60 the spill-free in-regime control.
- OVERTURNED (conservativeness claim false) if c60 > 0.799, that is, more than 0.02 above
  the printed 0.779, since that direction means the spill was inflating the measured
  collapse rather than damping it.
- OVERTURNED (headline claim false) if ctrl60 < 0.850 while c60 >= ctrl60, that is, if the
  control-versus-crisis ordering does not survive removal of the spill.
- WEAKENED if |c60 - 0.779| > 0.020 in the conservative direction, or if ctrl60 falls below
  0.870.
- SURVIVES if c60 <= 0.779 + 0.020 and ctrl60 >= 0.870 and the ordering holds.

CONTROL, CLAIM FALSE, must return OVERTURNED. Synthetic 60-month panel in which the calm
calibration is deliberately contaminated with a known 30 per cent share of EASY late
defaults, drawn from the low-nonconformity tail, so the spill LOWERS the calm per-class
quantile and inflates the measured collapse. Removing them must raise the measured crisis
coverage by more than 0.02, so the conservativeness claim is false by construction.

CONTROL, CLAIM TRUE, must return SURVIVES. Same generator, same 30 per cent share, but the
contaminant drawn from the HIGH-nonconformity tail, so the spill raises the calm quantile
and damps the measured collapse, exactly as the manuscript asserts. Removing it must move
crisis coverage down or by less than 0.02 upward.

---

### A4. The mechanism claim has no negative arm

CLAIM UNDER ATTACK. Abstract: "The collapse is a covariate shift in the defaulters' feature
distribution ... Reweighting the defaulter calibration repairs default-class coverage (crisis
0.769 to 0.921)". Sections 6.4, 7.2, Highlight 3, Conclusion, and contribution 3 of Section 1.

CONFOUND. The identification rests entirely on the weighting succeeding. It cannot
distinguish "the shift is covariate in P(x given default)" from "the weights are degenerate
and coverage was bought with abstention". Appendix B makes the degenerate route explicit:
unreached calibration mass puts the quantile at plus infinity and the set becomes {0, 1},
which covers trivially. The arm reports no abstention rate, no mean set size, no effective
sample size and no placebo.

COMPUTATION. At the 36-month crisis boundary, at alpha 0.1 and 0.2, for the
weighted-defaulter-class arm and, side by side, the in-regime recalibration arm:
(a) mean set size and abstention rate, the fraction of test cases receiving {0, 1};
(b) the fraction of test cases whose weighted quantile is plus infinity;
(c) effective sample size of the weighted calibration, ESS = (sum w)^2 / sum(w^2), as a
    fraction of the defaulter calibration count, and the maximum normalised weight;
(d) PLACEBO: refit the identical domain classifier separating two random halves of the
    PRE-CRISIS defaulter calibration set, where no real shift exists, and rerun the
    weighted-defaulter arm on the crisis test cell unchanged.

FALSIFICATION CONDITION.
- OVERTURNED if the placebo weighting lifts crisis default-class coverage above 0.850 at
  alpha = 0.1, OR if the weighted arm's abstention rate exceeds the in-regime
  recalibration arm's by more than 0.100, OR if ESS is below 0.100 of the defaulter
  calibration count.
- WEAKENED if the plus-infinity quantile fraction exceeds 0.020, or the abstention gap lies
  in (0.050, 0.100], or ESS lies in [0.100, 0.200).
- SURVIVES if placebo coverage stays below 0.850, ESS is at least 0.200, abstention gap is
  at most 0.050 and the plus-infinity fraction is at most 0.020.

CONTROL, CLAIM FALSE, must return OVERTURNED. `generate_regime_panel` with the covariate
component switched OFF and the macro-shock concept component switched ON, so P(x given
Y = 1) is identical across regimes by construction and the shift is pure concept shift. The
mechanism claim is then false by construction. A sound weighted-defaulter arm must fail to
repair; if it nonetheless "repairs", A4's placebo and ESS diagnostics must fire and return
OVERTURNED.

CONTROL, CLAIM TRUE, must return SURVIVES. Same generator with the covariate component ON
and the concept component OFF, a pure covariate shift within the defaulter class. A4 must
return SURVIVES.

---

### A5. The equal-reliability spread is a max-minus-min over four groups, two of them tiny

CLAIM UNDER ATTACK. Abstract and Highlight 4: group-conditional calibration "equalises
default-class coverage across credit-score bands (0.617 spread to 0.064)", a roughly tenfold
reduction. Table 6, Sections 6.5 and 7.3.

CONFOUND. Max minus min over four groups has a large null expectation driven by sample size
alone. The bands carry 438, 265, 88 and 47 realised defaulters; at p = 0.9 and n = 47 the
binomial standard deviation alone is 0.044, and the manuscript's own interval for the
highest band is [0.258, 0.526], a width of 0.27. Mondrian calibration pins each group at its
own quantile and therefore shrinks max minus min mechanically, whether or not any true group
heterogeneity exists. The tenfold reduction is not by itself evidence that real
heterogeneity was removed.

COMPUTATION. Permutation null with the identical code path. Holding the four band sizes
fixed, permute the band labels across the pre-crisis held-out defaulters B times with B at
least 1000 and the seed sequence fixed and printed. For each permutation recompute the
pooled default-class coverage spread and the Mondrian spread. Report the observed pooled
spread's percentile in the permuted pooled-spread null and the observed reduction ratio
(pooled divided by Mondrian) percentile in the permuted ratio null. Band edges are read from
the pipeline's own banding rule rather than retyped.

FALSIFICATION CONDITION.
- OVERTURNED if the observed pooled spread sits below the 95th percentile of its
  permutation null, OR the observed reduction ratio sits below the 95th percentile of its
  permutation null.
- WEAKENED if either percentile lies in [90, 95).
- SURVIVES if both exceed the 95th percentile.

CONTROL, CLAIM FALSE, must return OVERTURNED. Assign the four groups at random once, with
the same four sizes, so group carries no information about coverage by construction. A5 must
return OVERTURNED.

CONTROL, CLAIM TRUE, must return SURVIVES. Define four groups by binning on the loan's own
LAC nonconformity score relative to the pooled quantile, tuned so that true default-class
coverage is approximately 0.98, 0.90, 0.70 and 0.55 by construction, with the same four
sizes. A5 must return SURVIVES.

---

### A6. "About two thousand loans suffice" is a minimum-budget claim made from one draw

CLAIM UNDER ATTACK. Abstract and Highlight 3: re-estimating the per-class threshold on
"about two thousand in-regime loans (roughly 140 realised defaults)" restores default-class
coverage to 0.904 / 0.901. Table 5, Sections 4.6, 6.4, 7.2, Conclusion.

CONFOUND. Two. First, 140 realised defaults give a per-class quantile whose realised
coverage carries a Monte-Carlo standard deviation near 0.025, so 0.901 at 2,000 loans,
0.904 at 10,000 and 0.913 at 40,000 are not separable, and each is one draw. Second, and
decisively for a claim about a MINIMUM budget, Table 5's grid jumps from 0 to 2,000 with no
point in between, so the printed curve contains no evidence that 2,000 is where the repair
happens rather than 500 or 250. A grid with no point between its own decision boundaries
cannot locate a threshold.

COMPUTATION. Repeat the recalibration curve over R independent draws of the crisis
recalibration slice, R at least 50, with the seed sequence generated programmatically and
printed. Budgets form a geometric grid generated from the available crisis slice size, from
250 up to the full slice, and must contain at least three points strictly between 0 and
2,000. At each budget report the median, the 10th and the 90th percentile of default-class
coverage at alpha 0.1 and 0.2, and the smallest budget whose 10th percentile first reaches
0.880.

FALSIFICATION CONDITION. Let med(b) and p10(b) be the median and 10th percentile at budget b
at alpha = 0.1.
- OVERTURNED if p10(2000) < 0.850, OR med(2000) < 0.880, OR med(1000) >= 0.890, the last
  because that means the stated budget overstates the requirement by a factor of two.
- WEAKENED if 0.850 <= p10(2000) < 0.880, or if the smallest budget reaching p10 >= 0.880
  differs from 2,000 by more than a factor of two in either direction.
- SURVIVES if p10(2000) >= 0.880 and med(1000) < 0.890.

CONTROL, CLAIM FALSE, must return OVERTURNED. Synthetic crisis slice whose defaulter
nonconformity distribution is heavy-tailed, tuned so that the true budget required for a
stable 0.9 quantile is about 20,000 loans. A6 must return OVERTURNED against a 2,000 claim.

CONTROL, CLAIM TRUE, must return SURVIVES. Same generator with a tight defaulter
nonconformity distribution tuned so 2,000 loans genuinely suffice and 1,000 do not. A6 must
return SURVIVES.

---

### A7. The shared Freddie backbone: manifest against Methods

CLAIM UNDER ATTACK. Section 5.1: "a seeded, diagnostics-rich stratified sample of the
population (at most 50,000 loans per origination quarter, seed 0), roughly 4.2 million
loans". Registered because a defect here propagates to UK-M2, UK-M3 and UK-M4.

CONFOUND. The panel is the shared dependency of four papers and the manuscript's description
of it has never been checked against the files. Read off the manifest directly: 107 part
files, 5,350,000 rows, exactly 50,000 per quarter with no thin quarter, and zero rows whose
`regime` disagrees with the bin of its own `orig_year`.

COMPUTATION. Enumerate every part file programmatically; count rows and realised defaults
per origination quarter and per regime; compare against (a) the manuscript's stated sample
size, (b) the stated per-quarter cap, (c) the full-population totals in
`FOUNDATION-RESULTS.md`, (d) the regime date ranges implied by Section 4.8; and count rows
whose regime disagrees with the bin of their own origination year, and rows whose origination
date falls outside their part file's nominal quarter.

FALSIFICATION CONDITION.
- OVERTURNED if the realised sample size differs from the stated figure by more than 5.0 per
  cent, OR more than 0.01 per cent of rows carry a regime inconsistent with their own
  origination year, OR any regime's realised date range crosses a Section 4.8 boundary.
- WEAKENED if the size discrepancy lies in [1.0, 5.0] per cent, or if any per-quarter count
  exceeds the stated cap.
- SURVIVES if the size matches within 1.0 per cent and both integrity counts are zero.

CONTROL, CLAIM FALSE, must return OVERTURNED. Run the check against a copy of the manifest
with 20 quarter files removed, an 18.7 per cent shortfall, and against a copy in which 1 per
cent of rows have had their `regime` value rotated. The check must return OVERTURNED on both.

CONTROL, CLAIM TRUE, must return SURVIVES. Run the check against a stated size computed from
the files themselves and an untouched `regime` column. The check must return SURVIVES.

---

## Part 3. Claims recorded as UNTESTABLE on this data

Registered as untestable rather than given a decorative attack. Protocol v2 requires the
paper to report these as limitations, not as findings.

- U1. "COVID defaulters are prime-looking borrowers who defaulted for pandemic reasons the
  origination features never saw" (RESULTS.md Finding 4 states it as fact; the manuscript
  softens it). CARES-Act forbearance suppresses the realised label, the panel carries no
  forbearance flag and no performance-month covariates, and the COVID vintages are partly
  observed. No computation on this panel can separate suppressed labels from a changed
  defaulter profile. Untestable here.
- U2. "Post-crisis underwriting changed the defaulter feature distribution" (Sections 6.3
  and 7.2; already held as a hypothesis in the manuscript, stated as fact in RESULTS.md
  Finding 2). Origination features cannot separate an underwriting-standards change from a
  composition change or a change in the macro path after origination. Untestable here.
- U3. Any claim that the reported base rates or coverage figures are population
  representative. The equal-per-quarter cap is uniform at 50,000 across all 107 quarters, so
  the sample weights a 2025 quarter equally with a 2003 quarter against population volumes
  that differ by more than an order of magnitude. A population-weighted rerun would answer
  this, and until it is run the representativeness claim is untested rather than false. The
  manuscript already declines it in Sections 5.1 and 7.4, which is the correct handling.

---

## Part 4. Order of execution

A1 and A2 first: they attack the abstract's own sentences and either can change the
headline on its own. A3 next: it decides whether the 60-month arm, which carries five of the
six tables, stands. A4 decides the abstract's mechanism clause. A7 is cheap and decides
whether three other papers inherit a defect. A5 and A6 decide the two supporting
contributions.

Every attack is inadmissible until both of its controls have been run with the attack code
unchanged and have returned OVERTURNED and SURVIVES respectively. An attack that fails
either gate is deleted from this register by amendment, with its reason, and its claim is
recorded as UNTESTED.
