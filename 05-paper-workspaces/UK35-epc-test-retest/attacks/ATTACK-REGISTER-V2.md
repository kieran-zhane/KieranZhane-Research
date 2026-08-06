# UK-35 attack register, protocol v2

ADVERSARY register under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`, section 2 in
particular. Registered 2026-08-06. APPEND-ONLY after this line: amendments go at
the foot with a date and a reason, and never overwrite what is above.

Paper: UK-35, test-retest reliability of energy certificates from repeat pairs.
Axis measurement. Geography England and Wales, Scotland, France, Netherlands.
Target ladder Energy Economics, then Energy Policy.

---

## 0. Blindness declaration

Opened to write this register: `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`,
`00-strategy/WAVE3-VERIFICATION-FINDING.md`, `SPEC.md`, `STAGE0.md`,
`RESULTS.md` in full, `manuscript/response-to-reviewers.md` in full,
`data/raw/MANIFEST.md`, `references/VERIFICATION.md` and
`references/NOVELTY-RESCAN.md` in part,
`06-papers-by-status/Active Development/UK-35/README.md`.

Not opened: `code/` in any part, `results/` in any part, `manuscript/MANIFEST`
or `manuscript/MANUSCRIPT.md`, `manuscript/response-to-reviewers-round1.md`,
`data/processed/` in any part, `figures/` in any part. Nothing was computed.

Disclosure that matters, because it weakens this register and must be on the
record. The commissioning instruction permits `RESULTS.md`, and `RESULTS.md`
carries every headline number this paper has produced. The falsification
conditions below were therefore NOT written by an agent ignorant of the results.
The mitigation, applied deliberately throughout, is that every falsification
condition is anchored on a STRUCTURAL quantity rather than on a level: a sign, a
ratio against a control arm, a bound that must exclude a null, an equality
between an enumerated minimum and a reported one, or a reproduction to the digit.
Where a level appears in a threshold it is a round number chosen for a stated
reason, not a value read off the record and shaded. The one place this is
unavoidable is A5, where the whole point is a comparison against the reported
number, and there the threshold is a tolerance rather than a level.

---

## 1. Admissibility gate, binding on every attack in this file

Protocol v2 section 2 requires one control in which the claim is FALSE, on which
the attack must return OVERTURNED. That is necessary and, on the UK-37 evidence
the commissioning instruction cites, insufficient: a one-sided gate passes
attacks that return OVERTURNED whatever they are fed. Every attack here
therefore carries TWO controls and is INADMISSIBLE until both return as
registered.

- CONTROL-FALSE. A construction in which the claim is false. The attack must
  return OVERTURNED.
- CONTROL-TRUE. A construction in which the claim is true. The attack must
  return SURVIVES.

Both run through the identical code path as the real application, with no
parameter, floor or threshold changed. The results object for each attack prints
`control_false_verdict`, `control_true_verdict`, the real `verdict`, and a
boolean `attack_admissible` that is true only when the first is OVERTURNED and
the second is SURVIVES. A verdict computed by an inadmissible attack is not
reportable and its claim is reported as untestable.

An attack that returns the same verdict on both controls is DELETED from this
register and its claim is reported as an untestable confound, which protocol
section 2 calls an honest and publishable limitation. Neither control may be
repaired by moving a falsification threshold. The thresholds in this file are
fixed.

Seeds. SEED = 0 everywhere. Where a control involves random draws, the control
verdict is the modal verdict over seeds 0 to 20 inclusive, and the per-seed
verdicts are printed.

If an attack cannot be implemented as written, the ANALYST records why and
returns here for an appended amendment in the open. The ANALYST may not alter a
falsification condition.

---

## 2. Shared machinery, fixed here so each attack can be short

### 2.1 Verdict ladder

Each attack states its own SURVIVES, WEAKENED and OVERTURNED bands as numbers.
Adjudication is mechanical: read the statistic, read the band. No judgement about
whether the finding is "really" fine is admissible.

### 2.2 The synthetic pair builder, `synth_pairs(...)`

One function, used by most controls, so controls are cheap to write and
identical across attacks. It emits a table with the columns the real panels
carry: `dwelling_key`, `cert_id_1`, `cert_id_2`, `band_1`, `band_2` on the seven
letter scale A to G, `lodge_day_1`, `lodge_day_2`, `survey_day_1`,
`survey_day_2`, `month_index`, `release_id`, `cluster_id`, `prop_type`,
`floor_area`, `char_hash` (a string standing for the joint recorded
characteristics), and `transaction_group`. Arguments: `n`, a band marginal, a
per-stratum disagreement probability, a per-stratum step-size distribution over
{1 band, 2+ bands}, an up:down odds parameter, a gap distribution over the bands
{same day, 1 to 90, 91 to 365, 366 to 730}, a cluster-size distribution, and a
month-index trend in percentage points per month. Every control below is one call
to this function with named arguments, so the constructions are inspectable and
deterministic.

### 2.3 Rule on tie-breaks, inherited from correction C8 and binding here

No pair ordering, in the real application or in any control, may use a tie-break
that is a function of the measured outcome. Ordering ties are broken on a hash of
the certificate identifier. Any attack whose control constructions reproduce the
old band-ascending tie-break is void and must be re-run.

### 2.4 Rule on candidate sets, inherited from protocol section 3

Where any attack takes a minimum or a maximum over cuts, the candidate space is
enumerated programmatically from the parameters the pipeline actually varies,
discovered by parsing the scripts, never written out by hand. The winning cut is
printed beside every reported number.

---

## 3. TASK ONE. The four attacks that could not fail, and why

Reconstructed from the record: `RESULTS.md` Findings 1, 2, 3, 4a and corrections
C3 and C7, `manuscript/response-to-reviewers.md` material failures 3 and 7 and
its own concession at lines 199 to 202, `SPEC.md` section "Pre-specified attack",
and the wave-3 finding's named instance for this paper.

### U1. Attack one, the characteristics-identical restriction. Class: mechanical dependency, both branches satisfied by construction

The pre-specified test in `SPEC.md` is: "the raw short-interval rate must shed
materially under the characteristics-identical restriction or the measure is
confounded". The restriction holds identical the recorded built form, property
type, floor area and the fabric and heating description strings. Those strings
are INPUTS to the RdSAP and DPE engines that produce the band. Conditioning an
output on equality of a large subset of its own inputs cannot fail to reduce the
output's variation, so the pass branch is guaranteed. The fail branch is
guaranteed shut too, and for the complementary reason: the registers publish only
a subset of the engine's inputs, so the residual disagreement is guaranteed
strictly positive at n in the hundreds of thousands, and a strictly positive
residual is what the paper reports as the surviving finding. Both outcomes the
attack can produce are recorded as confirmations. The paper concedes this in its
own words at response-to-reviewers lines 199 to 202: "attack one as pre-specified
was close to guaranteed to pass, since the matched strings are inputs to the same
engine that produces the band".

### U2. The directional sub-test of attack one. Class: arithmetic artefact of unequal bases

Finding 2 and manuscript section 5.2 argued the restriction removes disagreement
asymmetrically because the towards-A share falls from 44.11 to 27.99 percentage
points while towards-G falls only from 5.24 to 3.48. Towards-A mass is roughly
eight times towards-G mass, so ANY thinning that is even approximately
proportional produces a larger fall in percentage points on the larger base. The
test therefore returns "asymmetric" for every dataset in which upward mass
exceeds downward mass, which is every dataset this design can produce. Tested as
a ratio at C7 the claim inverts: the fabric rung retains 24.99 per cent of upward
mass against 26.15 per cent of downward mass, and the A to G odds move only 8.42
to 8.05. The replacement, the zero-elapsed-time placebo, is a test that CAN fail
and DOES fail in France at a ratio of 0.951. That contrast is the cleanest
demonstration in this workspace of what the difference costs.

### U3. Attack two, the selection reweighting. Class: absorbing verdict rule, no falsification condition anywhere

The reweight to the register band distribution is registered with no number that
would overturn anything, and the record shows the verdict is invariant to the
sign of the result. When the reweight LOWERS the rate the paper writes "the
abstract carries the reweighted number" (Finding 3), so the claim is redefined to
whatever the attack returns. When the reweight RAISES the rate, as both corrected
Dutch reweights do at 29.18 and 36.92 against a headline 27.54, the paper writes
"Both still move the rate up, so the Dutch least-favourable cut is unaffected in
direction" (C2), so the claim is conservative and survives. There is no third
outcome. An attack whose two possible outcomes are "the claim adjusts and
survives" and "the claim is conservative and survives" is not an attack.

### U4. The least-favourable-cut minimum. Class: a minimum is not a test, plus a factorial truncated on the one dimension that would lower it

Two defects, and the second is the instance the wave-3 finding names for this
paper.

First, structurally: `min()` over a candidate set is the CLAIM, not a test of it.
The abstract carries whatever the minimum returns, so no value the computation
can produce contradicts the sentence it supports. There is no threshold, so there
is no falsification condition, so there is no verdict other than SURVIVES.

Second, mechanically: the round-one minimum was over a hand-picked two-element
or three-element set, structurally different across the three registers, and it
excluded lower values the same pipeline computes, including
`matched_inflow_pre_rdsap10_window` at 38.90 per cent. The round-two repair
replaced it with a stated "mechanical minimum over the full factorial of every
dimension the pipeline varies", and that factorial omitted the interval dimension
the pipeline computes and `RESULTS.md` Finding 2 prints: the 1 to 90 day rung, at
30.63 per cent in England and Wales and 13.99 per cent in France. With that rung
in the product the tier-1 minima are 24.41 and 13.73 against the 25.60 and 15.06
the corrected abstract carries. A minimum cannot fall below a candidate set it is
never given, so truncating the candidate list guarantees the reported number is
not exceeded downwards. The same defect class was re-committed one level down,
inside the fix for it, which is why this register bans hand-written candidate
lists outright at 2.4 and audits the enumeration itself at A5.

### The fifth, recorded because it will otherwise be rebuilt

Not counted in the four, but the same class and still live in the current text.
The renovation-proof symmetric-noise floor phi = 2 x s_G is twice an observed
share. It is strictly positive whenever a single pair moves downwards, which is
certain at n = 207,217, so no data configuration this design can produce returns
phi <= 0 and no computation can contradict "the floor is at least 6.9 per cent",
because the floor IS the statistic, recomputed. Its one substantive assumption,
that the noise is symmetric, was never tested; the only directional evidence ever
offered for it, that same-day pairs are net-worsening, was withdrawn at C8 as a
sort-key artefact. phi is dropped from the claim set at section 4 below and its
underlying share is retained as a description with no floor interpretation.

---

## 4. TASK TWO. The prune

48 claims is not a claim set, it is an inventory. The paper has three things
worth defending, one method worth publishing, and a register-curation audit. Everything else is
apparatus.

### 4.1 KEPT, twelve claims

K1. Crossing an instrument-release boundary multiplies the probability that the
letter moves on an unchanged dwelling. Netherlands, cross-release against
within-release.

K2. The same holds in the other two registers at their own method breaks:
England and Wales RdSAP 10, France July 2024. Direction, not level, is the claim.

K3. The England and Wales disagreement rate is non-stationary and rising, so no
single pooled figure describes the register and any reliability estimate must be
dated. France is the null arm and is claimed as a null.

K4. On characteristics-identical, within-method, short-interval England and Wales
pairs the letter band differs on a large minority of repeats. Claimed as a
BOUNDED quantity, an upper bound on assessor-and-input instability conditional on
the two assessors having concorded about the published fields, never as a point
measurement of assessor noise.

K5. The number K4 reports is the minimum over the pipeline's own full candidate
space under stated defensibility floors, with the winning cut printed.

K6. The statutory England and Wales band-C line is the most exposed of the six
adjacent-band boundaries, so a one-band wobble lands disproportionately on the
mandate.

K7. High weighted agreement and mandate-relevant instability coexist: almost all
disagreement is one band, and the transition process is not marginally
homogeneous.

K8. The Dutch complete file retains no superseded certificates, and mutation
replay recovers repeat pairs from a register that publishes only current labels.
Method claim, and the paper's most transportable contribution.

K9. Scotland's published quarterly extract retains one certificate per dwelling,
so repeat history is structurally absent from what is published.

K10. The French open register purges the certificates its own replacement key
points at, so the register deletes exactly the pairs that would audit it.

K11. Stock and one-month-inflow are different objects, and a single-window
estimate's own binomial interval materially understates uncertainty about the
register.

K12. Neither open register publishes an assessor or scheme identifier, so the
assessor-versus-dwelling variance decomposition is not identified from open data.

### 4.2 DROPPED before any testing, fourteen items

D1. Every cross-register ORDERING and every cross-register level comparison.
Already withdrawn at C6 and must be swept repository-wide, not softened.

D2. The renovation-proof symmetric-noise floor phi = 2 x s_G, and the three
numbers 6.9, 6.0 and 3.2 per cent that rest on it. Untestable by construction,
see U4's coda. The towards-G share is retained as a description.

D3. France as a reliability MEASUREMENT leg. Its restricted rate failed its own
placebo at a ratio of 0.951, meaning essentially the whole restriction effect
reproduces where renovation cannot have occurred. France stays as the instrument-break
case (K2), the trend null arm (K3) and the register-curation finding (K10).

D4. The Dutch headline LEVEL, on any scale. 443 pairs, 169 postcode clusters,
intra-cluster correlation 0.776, 31.4 per cent of the mass in two bulk
re-certification events, cluster bootstrap 17.21 to 44.02. The Dutch leg carries
K1 and K8 and no level.

D5. Every matched one-month-inflow LEVEL (49.9, 31.4, 27.5 and their least
favourable cuts). Single-month draws, one of them sitting on an RdSAP 10
transition, with a demonstrated eight-fold interval understatement.

D6. The design effect 63.5 as a headline number. Filter-sensitive across 46.9 to
100.3. The between-month standard deviation is the transportable quantity and is
what K11 claims.

D7. Kappa, weighted kappa, Gwet AC1 and AC2 as reassurance about reliability.
Retained only as the paradox in K7.

D8. The RQ2 assessor decomposition. Not identified, see K12.

D9. The RQ3 register-wide Monte Carlo reclassification exposure. Never computed.

D10. Any "first" or "census-scale" novelty claim beyond the narrow wording the G3
re-scan licenses against Crawley et al. 2019.

D11. The four-register framing. Two analysis legs, one method leg, two curation
findings.

D12. The French appartement leg and the pooled French rate as a "lower bound".
A bound of unknown construction is not a bound.

D13. The claim that selection reweighting biases the rate in a stated direction.
The record shows it moves both ways across registers, which is a description, not
a finding.

D14. The SAP-score-drift and transaction-type probes as evidence for or against
the renovation reading. Descriptive only, no inferential weight.

### 4.3 What this costs, stated plainly

The paper stops being a three-country reliability measurement and becomes a
measurement-science paper about instrument releases plus a register-curation
audit plus a replay method. That is narrower than the abstract on file and it is
one rung down the ladder: Energy Policy is the honest first target and Energy
Economics is a stretch, because nothing here is an economic estimand. That is the
UK-37 outcome repeated and it should be accepted rather than argued with.

---

## 5. TASK THREE. The registered attacks

One per kept claim. Each states the confound, the exact computation, the
falsification condition as a number, and the two controls.

---

### A1, for K1. The Dutch release-boundary contrast is a gap and composition artefact

CONFOUND. Cross-release pairs are, by construction, the ones separated by more
elapsed time and more calendar. If disagreement rises with the gap, or if
cross-release pairs are drawn from different dwelling types or starting bands,
the release boundary is a proxy for the gap and the instrument effect is
spurious.

COMPUTATION. Population: the Dutch characteristics-identical pairs with both
certificates under any NTA 8800 release. Exposure: `release_id_1 != release_id_2`.
Outcome: letter changes on the seven-category scale specified in Methods 4.1.
(a) Crude risk ratio RR = P(disagree | cross) / P(disagree | within).
(b) Stratify on the Cartesian product of gap band {1 to 90, 91 to 365, 366 to
730}, `Gebouwtype`, and first band collapsed to {A family, B, C, D, E, F, G};
drop strata with zero pairs in either arm; pool by Mantel-Haenszel; compute the
95 per cent interval from the Robins, Breslow and Greenland variance.
(c) Recompute the MH pooled RR under a pc4 postcode cluster bootstrap, 4,000
replicates, seed 0, resampling clusters with replacement.
Print stratum counts, the MH RR, both intervals, and the number of strata
dropped.

FALSIFICATION CONDITION.
- OVERTURNED if the MH pooled RR lower 95 per cent bound is at or below 1.00, OR
  if the 2.5th percentile of the cluster bootstrap RR is at or below 1.00.
- WEAKENED if the MH lower bound lies in (1.00, 1.50].
- SURVIVES if the MH lower bound exceeds 1.50 and the bootstrap 2.5th percentile
  exceeds 1.00.
The 1.50 is set so that a claim of "multiplies" must clear a half-again increase
after the gap is held fixed, not merely exclude one.

CONTROL-FALSE. Permute `release_id_2` across pairs within the same population,
seed 0, so no true release effect remains while every marginal is preserved.
Attack must return OVERTURNED, modal over seeds 0 to 20.
CONTROL-TRUE. `synth_pairs` at n = 1,108, cross-release fraction 0.666, gap and
type and band distributions identical between arms, cluster-size distribution
copied from the real pc4 profile, disagreement probability 0.60 in the
cross-release arm and 0.25 in the within-release arm. Attack must return SURVIVES.

---

### A2, for K2. The England and Wales and French method-break contrasts are era-composition artefacts

CONFOUND. A cross-era pair in England and Wales is a pair that straddles a
go-live date, so it is drawn from a narrow calendar slice and a distinctive
population; the RdSAP 10 arm is also small. The same holds for the French July
2024 straddle.

COMPUTATION. For each of England and Wales and France separately, on the
characteristics-identical short-interval population: exposure is
`method_era_1 != method_era_2`; stratify on gap band and first band as in A1;
Mantel-Haenszel pooled RR with the RBG interval; additionally restrict the
comparison arm to pairs whose SECOND certificate falls in the same calendar
quarter as the exposed arm's second certificates, so calendar is held fixed, and
report that restricted RR beside the pooled one.

FALSIFICATION CONDITION. The claim is directional and joint across registers.
- OVERTURNED if fewer than two of the three registers (this attack's two plus A1's
  Netherlands) return a calendar-restricted MH RR lower 95 per cent bound above
  1.00.
- WEAKENED if exactly two do.
- SURVIVES if all three do.

CONTROL-FALSE. Permute the era labels within register, seed 0. Must return
OVERTURNED.
CONTROL-TRUE. `synth_pairs` for all three registers with the real arm sizes and a
true cross-era disagreement probability of 0.50 against 0.30 within era, gaps and
bands matched between arms. Must return SURVIVES.

---

### A3, for K3. The England and Wales trend is drift in the composition of the pair population

CONFOUND. Over 144 months the pair population changes: gap lengths, band mix,
property mix, transaction mix and RdSAP era all move. A rising raw rate can be
composition rather than a rising propensity of the instrument to disagree.

COMPUTATION.
(a) Direct standardisation. Within each qualifying month, compute the
disagreement rate directly standardised to the POOLED distribution of the
Cartesian product of first band (7), property type, gap band (3) and transaction
group. Cells absent in a month are given zero weight and the month's covered mass
is printed; months covering under 80 per cent of the pooled mass are dropped and
counted.
(b) Fit OLS of the standardised monthly rate on month index with Newey and West
HAC standard errors at lag 12, chosen because the record shows lag-1
autocorrelation of 0.712.
(c) Re-fit excluding every month within six months of an RdSAP go-live date.
(d) Run the identical procedure on France.
Print all four slopes with intervals, the number of months used at each step, and
the filter and coverage diagnostics.

FALSIFICATION CONDITION.
- OVERTURNED if the composition-standardised England and Wales slope has a HAC 95
  per cent interval including zero, OR if that slope is below +0.05 percentage
  points per month, OR if the France slope's HAC interval EXCLUDES zero with the
  same sign and a magnitude at least as large (which would show the procedure
  manufactures trends).
- WEAKENED if the standardised slope lies in [0.05, 0.10) with an interval
  excluding zero.
- SURVIVES if the standardised slope is at or above +0.10 percentage points per
  month with a HAC interval excluding zero, and France returns a null.
The 0.10 is two thirds of the raw slope on the record and is set so that a claim
of "roughly doubled over fourteen years" must retain most of its magnitude after
standardisation.

CONTROL-FALSE. Permute `month_index` across pairs, seed 0, preserving every
marginal and destroying only the time ordering. Must return OVERTURNED.
CONTROL-TRUE. Take the French monthly panel, which the record shows carries no
trend, and re-draw each pair's outcome with a month-dependent probability that
rises by exactly 0.15 percentage points per month around the observed French
mean, seed 0. Must return SURVIVES.

---

### A4, for K4. The restriction effect is not renovation, it is the restriction

CONFOUND. The characteristics-identical restriction conditions the band on a
large subset of the band's own inputs, so it must lower the rate whether or not
renovation exists. The claim that the residual is a measurement quantity requires
the restriction's effect to be materially larger where renovation is possible
than where it is impossible.

COMPUTATION. Define the relative reduction R = 1 - rate_restricted /
rate_unrestricted, computed on identical populations except for the restriction.
Compute R at two elapsed times:
- R_zero on pairs whose LODGEMENT days are equal AND whose survey or inspection
  dates differ by at least one day, ordered by the hash tie-break of section 2.3,
  so no ordering is a function of the band. Accumulated renovation is impossible
  by construction on this set.
- R_short on the 1 to 730 day population.
Statistic r = R_zero / R_short. Compute a 95 per cent interval on r by a
nonparametric bootstrap over dwellings, 4,000 replicates, seed 0.
Run on England and Wales. France is not a kept claim here and is run only as a
reported diagnostic.

FALSIFICATION CONDITION.
- OVERTURNED if the point estimate of r is at or above 0.50, that is, if half or
  more of the restriction effect reproduces where renovation cannot have
  occurred.
- WEAKENED if r lies in (0.35, 0.50).
- SURVIVES if r is at or below 0.35 and the bootstrap upper bound is below 0.50.
The 0.50 threshold is the one the round-two response already stated for this
placebo, and it is retained unchanged so that the threshold predates this
register.

CONTROL-FALSE. `synth_pairs` in which the characteristics fields are pure noise
with respect to elapsed time, so the restriction has an identical effect at zero
and short interval by construction and r = 1. Must return OVERTURNED.
CONTROL-TRUE. `synth_pairs` in which all short-interval excess disagreement is
assigned to a renovation indicator that is zero at zero elapsed time, so R_zero =
0 and r = 0. Must return SURVIVES.
NOTE FOR THE ADJUDICATOR. This attack is known to have failed once already, on
the French leg at r = 0.951. That is evidence it discriminates, and it is not a
substitute for the two controls.

---

### A5, for K5. The candidate space is truncated, so the minimum is not a minimum

CONFOUND. The reported least-favourable cut can only be as low as the candidate
set it is taken over. Every previous version of this computation was truncated,
twice, and the second truncation happened inside the fix for the first.

COMPUTATION. Do not accept any candidate list. Derive it.
(a) Parse every script in `code/` with the `ast` module and extract, for each
cut-defining parameter, the complete set of literal values the pipeline iterates
over or names: interval windows, characteristics-restriction levels,
calculation-release equality, reweighting scheme, outcome scale, observation
window. Print the extracted sets and the script and line each came from.
(b) Form the full Cartesian product, evaluate every cell, apply the stated
defensibility floors (Kish effective n at least 200 and at least 90 per cent of
register mass), and take the minimum. Print the argmin.
(c) Dimension audit: assert that every distinct interval window that appears
anywhere in `code/` or in `RESULTS.md` is present in the enumerated interval set,
by set difference, and print the difference.
(d) Compare the enumerated tier-1 minimum against the reported tier-1 minimum per
register and basis.

FALSIFICATION CONDITION.
- OVERTURNED if, for any register and basis, the enumerated tier-1 minimum is
  more than 0.50 percentage points below the reported one, OR if the dimension
  audit at (c) returns a non-empty set difference.
- WEAKENED if any enumerated minimum is between 0.05 and 0.50 points below.
- SURVIVES if every enumerated minimum matches its reported value to within 0.05
  points and the dimension audit is empty.

CONTROL-FALSE. Inject one additional cut into the pipeline's varied parameters,
a synthetic interval window that returns a rate 3.00 percentage points below the
current minimum, without informing the enumerator. Must return OVERTURNED.
CONTROL-TRUE. Run the enumerator against a reference minimum that the enumerator
itself produced on the unmodified pipeline, so no omission can exist. Must return
SURVIVES.
NOTE. This attack is the mechanical rule of protocol section 3 applied to the
defect the wave-3 finding names for this paper. If it returns OVERTURNED the
abstract number changes; that is the point.

---

### A6, for K6. The band-C line is exposed only because band D is modal

CONFOUND. In a register whose mass sits at D, a one-band wobble crosses whichever
line abuts the mode. If the C line is not more exposed than a generic boundary,
the claim that the mandate sits where the noise is has no content.

COMPUTATION. On the England and Wales headline population, for each of the six
adjacent-band cut points A|B, B|C, C|D, D|E, E|F, F|G, compute the flip share,
that is the share of pairs whose status with respect to that cut point differs
between the two certificates, with a Wilson interval. Rank the six. Compute
excess exposure E = flip(C|D) / mean(flip at the other five). Repeat the whole
computation on the register-reweighted population and report both.

FALSIFICATION CONDITION.
- OVERTURNED if C|D is not the largest of the six flip shares, OR if E is below
  1.50.
- WEAKENED if C|D is the largest and E lies in [1.50, 2.00).
- SURVIVES if C|D is the largest and E is at or above 2.00.

CONTROL-FALSE. `synth_pairs` with a uniform band marginal and symmetric one-band
noise, so no cut point is privileged and E is near 1. Must return OVERTURNED.
CONTROL-TRUE. `synth_pairs` with all mass on C and D and one-band noise, so the
C|D line carries essentially every crossing. Must return SURVIVES.

---

### A7, for K7. The upward asymmetry is an ordering artefact, not a property of the process

CONFOUND. The paper has already been caught once with a directional result
manufactured by a band-ascending tie-break. Marginal inhomogeneity is exactly the
statistic such an artefact would produce.

COMPUTATION. Rebuild the England and Wales headline pair ordering with the
certificate-hash tie-break of section 2.3. Then restrict to pairs with a STRICTLY
POSITIVE inspection-date gap, so which certificate is first is unambiguous on the
survey clock. On that matrix compute Bowker's test of symmetry, the
Stuart-Maxwell test of marginal homogeneity, the D to C against C to D count
ratio, and the share of disagreements that are exactly one band. Print the matrix
and the counts.

FALSIFICATION CONDITION.
- OVERTURNED if, on the strictly-positive-survey-gap subset, the Stuart-Maxwell p
  exceeds 0.001, OR the D to C against C to D ratio falls below 2.0, OR the share
  of disagreements that are exactly one band falls below 0.75.
- WEAKENED if p is below 0.001 and the ratio lies in [2.0, 4.0).
- SURVIVES if p is below 1e-6, the ratio is at or above 4.0, and the one-band
  share is at or above 0.85.

CONTROL-FALSE. Randomly swap the order of the two certificates within each pair
with probability 0.5, seed 0, which symmetrises the process while preserving
every other feature. Must return OVERTURNED.
CONTROL-TRUE. `synth_pairs` with a 6 to 1 upward to downward odds ratio and
one-band steps at 0.90. Must return SURVIVES.

---

### A8, for K8. The replayed Dutch pairs are replay artefacts

CONFOUND. The replay has already manufactured 4,549 spurious pairs once, by
replaying records at or below the complete file's own high-water mark. Any
supersession pair set built by replay must be shown not to be an artefact of the
replay.

COMPUTATION. Four checks, all mechanical.
(a) Sequence integrity: every retained mutation record's sequence number strictly
exceeds `LaatstVerwerkteMutatievolgnummer`; zero gaps in the retained sequence.
Print both.
(b) Self-pair audit: the share of pairs whose two certificate identifiers are
equal, or whose payloads are identical across all 42 columns, must be zero.
(c) Independent reproduction: rebuild from the checksummed daily capture archive
and require all six ladder rungs (pair count, dwelling count, rate and both
Wilson bounds at each rung) to reproduce to the digit; print any mismatch.
(d) Split-half stability: split the window at 2026-07-15 and require the
characteristics-identical rate in the two halves to have overlapping 95 per cent
pc4-cluster bootstrap intervals, 4,000 replicates, seed 0.

FALSIFICATION CONDITION.
- OVERTURNED if the self-pair share exceeds 0.001, OR any sequence gap exists, OR
  any retained record sits at or below the high-water mark, OR any ladder rung
  fails to reproduce, OR the two half-window intervals do not overlap.
- SURVIVES if all four checks pass.
- No WEAKENED band: this claim is a method-validity claim and is binary.

CONTROL-FALSE. Run the identical checks on the `--replay-all` path, which
re-includes the 8,906 pre-anchor records and is known to manufacture self-pairs.
Must return OVERTURNED. This control is a real, previously observed
contamination, which is the preferred construction under protocol section 2.
CONTROL-TRUE. The registered window path on the unmodified capture archive. Must
return SURVIVES.

---

### A9, for K9. Scotland's missing repeats are a key defect, not a curation fact

CONFOUND. Zero repeats is what a broken join looks like. The claim is about what
the publisher retains, so it must be shown that the detector finds repeats when
repeats exist.

COMPUTATION. Across the 40 quarterly Scottish extracts, count repeat dwellings on
three keys independently: `OSG_REFERENCE_NUMBER`, `BUILDING_REFERENCE_NUMBER`,
and a constructed key of normalised address string plus postcode (upper case,
punctuation and whitespace stripped, standard abbreviations folded). Report
repeat dwellings and repeat pairs per key, and the repeat rate per 1,000 distinct
dwellings.

FALSIFICATION CONDITION.
- OVERTURNED if ANY of the three keys yields more than 1.0 repeat dwelling per
  1,000 distinct dwellings, which on 1,388,556 distinct keys is about 1,389
  repeat dwellings.
- SURVIVES if all three keys are at or below that rate.
- No WEAKENED band: structural absence is binary.

CONTROL-FALSE. Run the identical detector, including the constructed address key,
on the England and Wales register, where repeats certainly exist. Must return
OVERTURNED.
CONTROL-TRUE. Run on a synthetic register built at 1.5 million rows with exactly
one certificate per dwelling and realistic address noise. Must return SURVIVES.

---

### A10, for K10. The French replacement key fails to resolve because the join is broken

CONFOUND. Zero of 13,797 is also what a whitespace, case or type mismatch looks
like.

COMPUTATION.
(a) Normalise both sides of the join, `numero_dpe` and `numero_dpe_remplace`:
strip, upper case, remove all non-alphanumeric characters, cast to string. Join
across the full 3,857,497-row download and report the resolution rate.
(b) API probe: draw 100 `numero_dpe_remplace` values at seed 0 and query the
ADEME lines API for each, against dpe03existant and against dpe-france. Report
resolutions per dataset.

FALSIFICATION CONDITION.
- OVERTURNED if the normalised join resolves more than 1.0 per cent of links, OR
  if more than 5 of the 100 probes resolve in dpe03existant.
- SURVIVES if the normalised join resolves at or below 0.1 per cent and at most 1
  of 100 probes resolves.
- WEAKENED between those.

CONTROL-FALSE. Draw 100 `numero_dpe` values from the download itself, values that
are certainly present, and run them through the identical probe and join path as
though they were replacement targets. Must return OVERTURNED, that is, must
resolve. This tests the join machinery, which is the whole confound.
CONTROL-TRUE. Draw 100 synthetic well-formed DPE numbers that do not exist in the
register and run the identical path. Must return SURVIVES.

---

### A11, for K11. The between-month component is an artefact of the minimum-pairs filter and of the trend

CONFOUND. The record shows the reported dispersion moves from 46.9 to 100.3
across the filter grid and falls by roughly three tenths when the series is
detrended. A quantity that depends that strongly on an undisclosed filter is a
choice, not a measurement.

COMPUTATION. For England and Wales, over the filter grid {0, 100, 200, 500,
1000} minimum pairs per month, compute the between-month standard deviation of
the monthly rate and the mean within-month binomial standard deviation, and the
ratio of the two. Repeat on the detrended series, residualising the monthly rate
on month index first. Report the full grid, both raw and detrended, and take the
MINIMUM ratio over the ten cells as the claim's statistic.

FALSIFICATION CONDITION.
- OVERTURNED if the minimum ratio over the grid is below 3.0.
- WEAKENED if the minimum ratio lies in [3.0, 5.0).
- SURVIVES if the minimum ratio is at or above 5.0.
The claim is stated on the MINIMUM over the grid, so no filter choice can be
favourable.

CONTROL-FALSE. Simulate 144 months by drawing each month's outcomes iid binomial
at the pooled rate with the observed monthly pair counts, seed 0, so the only
between-month variation is sampling. Must return OVERTURNED.
CONTROL-TRUE. Simulate the same 144 months with an injected between-month
standard deviation of 10 percentage points. Must return SURVIVES.

---

### A12, for K12. An assessor identifier is present under a name nobody searched for

CONFOUND. A claim that a field is absent, tested by a hand-written list of field
names to look for, is a hand-written candidate list and is inadmissible under
section 2.4. The absence must be established by profile, not by name.

COMPUTATION. For every column of the England and Wales register schema and of the
French dpe03existant open schema, compute the number of distinct values, the
modal frequency, the Gini coefficient of the value-count distribution, the parse
rate as a date, and the parse rate as a number. Flag any column that has between
100 and 200,000 distinct values, a Gini above 0.30, a date parse rate below 0.5
and a numeric parse rate below 0.5, and that does not resolve against the
published ONS geography or INSEE code lists. Print the full profile table for
every column, flagged or not.

FALSIFICATION CONDITION.
- OVERTURNED if any column in either register is flagged.
- SURVIVES if no column is flagged.
- No WEAKENED band.

CONTROL-FALSE. Inject a synthetic assessor identifier column into a copy of the
England and Wales panel, 5,000 assessors drawn Zipf with exponent 1.2, and run
the identical profiler. Must return OVERTURNED.
CONTROL-TRUE. Run the profiler on a panel carrying only high-cardinality nuisance
columns, UPRN, postcode, floor area and lodgement date, and no assessor column,
so a profiler that fires on cardinality alone will fail this control. Must return
SURVIVES.

---

## 6. Claims for which no attack that can fail could be written

Recorded here as untestable confounds, which protocol section 2 calls an honest
and publishable limitation.

L1. The symmetric-noise floor phi = 2 x s_G. No computation on repeat pairs can
separate symmetric assessor noise from asymmetric unrecorded improvement without
an external ground truth this design does not have. The claim is dropped at D2
and the limitation is stated in those words.

L2. The level of assessor noise as distinct from unpublished-input noise. Neither
register publishes an assessor identifier (K12), so the decomposition has no
estimator. Dropped at D8, stated as a limitation.

L3. Any statement about never-recertified stock. The pair population is selected
by sale, rental and retrofit and no reweighting recovers a population that is
never observed twice. The estimand is characterised and no extrapolation is made.

---

## 7. Append-only notice

Nothing above may be edited. Amendments are appended below with a date, the
initiating role, and a reason. A falsification condition may be amended only by
the ADVERSARY, in the open, and never after the statistic it governs has been
computed.

### Amendment 1. 2026-08-06, ADVERSARY, before any statistic is computed. A5 CONTROL-TRUE replaced

REASON. As registered, CONTROL-TRUE compares the enumerator against a reference
the enumerator itself produced, so parts (a), (b) and (d) return SURVIVES as an
identity and carry no information. Worse, part (c), the dimension audit, is NOT
neutralised by the self-reference: it audits `code/` and `RESULTS.md`. If the
live pipeline does omit an interval window, which is precisely the defect A5
exists to detect, CONTROL-TRUE returns OVERTURNED, A5 is declared inadmissible
under section 1, and its real verdict becomes unreportable exactly when the
attack is working. A control that fails when its attack succeeds is a
suppression mechanism, not a warrant.

REPLACEMENT CONTROL-TRUE. Build a frozen toy pipeline of three scripts under
`attacks/toy_pipeline/` that vary three cut dimensions with literal values
written into loops the `ast` parser must find, and a toy RESULTS text that names
only windows present in those loops. The analytic minimum over the toy factorial
is known in closed form. The enumerator, unchanged, must recover it to within
0.05 percentage points and return an empty dimension audit, so SURVIVES. The
falsification thresholds of A5 are unchanged. CONTROL-FALSE is unchanged.

### Amendment 2. 2026-08-06, ADVERSARY, before any statistic is computed. A2 de-entangled from A1

REASON. As registered, A2's verdict counts A1's Netherlands arm among "the three
registers". K2 is a claim about England and Wales and France only, so as written
it could be recorded WEAKENED on the strength of the Netherlands plus one of its
own two arms, and it becomes unadjudicable if A1 is ruled inadmissible. A claim
may not borrow another claim's evidence, and two attacks may not share a
falsification condition.

REPLACEMENT FALSIFICATION CONDITION for A2, on this attack's two registers only.
- OVERTURNED if neither England and Wales nor France returns a
  calendar-restricted MH RR lower 95 per cent bound above 1.00.
- WEAKENED if exactly one does.
- SURVIVES if both do.
The Netherlands result is printed beside these as A1's separate output and does
not enter this verdict. CONTROL-FALSE is unchanged. CONTROL-TRUE is built for
the two registers only, real arm sizes, cross-era disagreement probability 0.50
against 0.30 within era, gaps and bands matched between arms.

### Housekeeping note, 2026-08-06, ADVERSARY

`attacks/ATTACK-REGISTER-V2 2.md` is a byte-identical stray copy of this file
made by the file system, not a second register. It is left in place rather than
deleted; the authority is `ATTACK-REGISTER-V2.md`.
