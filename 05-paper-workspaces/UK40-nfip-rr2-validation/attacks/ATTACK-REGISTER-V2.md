# UK-40 attack register, adversarial protocol v2, pass 2

ADVERSARY register under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`, section 2 in
particular. Registered 2026-08-06. Append-only from this line: amendments go at the
foot, dated, with a reason, and never overwrite what is above.

## 0a. Collision notice, read this first

A pass-1 register existed at this path when this pass began, written 2026-08-06 and
committed in `f523e2b` ("Wave 3 v2 triage: 7 of 9 adjudicated"), together with
`code/v2/att1.py` to `att6.py`, `results/v2_results.json` and `attacks/V2-RUN.md`.
That pass registered, implemented and adjudicated nine papers inside one batch
commit, which is the ownership pattern the protocol was written to break. This pass
is a second, independent adversary.

Nothing from pass 1 has been destroyed. It is preserved verbatim at
`attacks/ATTACK-REGISTER-V2-PASS1-ARCHIVED.md` and its run log at
`attacks/V2-RUN-PASS1-ARCHIVED.md`. The ANALYST must be told which register is
binding before implementing anything.

## 0b. Blindness declaration

Read to write this register: `ADVERSARIAL-PROTOCOL-V2.md`, `WAVE3-VERIFICATION-FINDING.md`,
`SPEC.md`, `STAGE0.md` (first 70 lines), `RESULTS.md` in full (explicitly permitted),
`data/raw/MANIFEST.md` header, `06-papers-by-status/Active Development/UK-40/README.md`,
and the UK-40 row of `00-strategy/PROGRAMME-REPORT.md`.

Not opened: `code/` in any part, `code/v2/` in any part, `results/` in any part
(including `attack.json`, `headline.json`, `support.json`, `v2_results.json`),
`data/processed/`, `manuscript/MANUSCRIPT.md`, `00-strategy/WAVE3-V2-OUTCOME.md`,
and `attacks/V2-RUN.md`. Nothing was computed.

CONTAMINATION DISCLOSED. Before establishing that a pass-1 register existed, this
adversary read the first 45 lines of `attacks/ATTACK-REGISTER-V2.md`, which included
the opening four sentences of its diagnosis section. Reading stopped there. Section 1
below was reasoned out from `RESULTS.md` and `SPEC.md`, but the reader should know
that the general shape of pass 1's diagnosis (attacks that only remove data or
variation, against a claim that is a null) was seen before section 1 was written. The
six specific mechanisms, the pruning and every registered attack below were not seen.

---

## 1. Diagnosis: why six UK-40 attacks were structurally incapable of failing

The root error is one sentence long. **UK-40's abstract-carrying claim is a null, and
every registered attack could only reduce power.** A null stated as "the bootstrap
interval includes zero" is confirmed by anything that widens the interval. Every cut
in the `RESULTS.md` attack table either removes claims, removes variation, or
reweights toward balance. Each therefore pushes the reported statistic toward the
verdict the paper wants, whatever the truth is. The attacks were pointed at the
presumption the paper refutes rather than at the claim the paper makes.

Below are the six specific tests and the distinct mechanism that made each one safe.

**U1. Attack 1, reweighting to a pooled state by zone by era composition. A
near-identity.** Finding 2 reports, from the same pipeline, that the two books differ
by at most 0.023 across states, 0.040 across flood zones and 0.072 on a 0.3 per cent
era cell, with exposure-weighted mean premium rates of 0.00308 and 0.00304. A
reweighting on covariates that are already balanced has weights numerically close to
one, so it returns the baseline statistic up to bootstrap noise. It duly did:
+0.0166 against a baseline +0.0161. Worse, it is aimed at the wrong variable.
`RESULTS.md` states in the same paragraph that "the selection that matters is on the
renewal margin and is not captured by these covariates". The attack therefore cannot
detect the confound its own text names, and its verdict was fixed by the panel
construction before it ran.

**U2. Attack 1, the within-tract restriction. A non-binding filter.** The restriction
takes claims from 50,462 and 1,852 to 50,413 and 1,832, removing 0.10 per cent of the
RR2.0 claim mass and 1.08 per cent of the legacy mass. A filter that discards one
claim in a thousand returns the unfiltered statistic by construction. It is presented
as holding geography fixed at the finest level, but at a 20-contract minimum almost
every retained tract already carries both regimes, so the operation is close to the
identity on the analysis panel. Its capacity to move the number was bounded near zero
before it was run.

**U3. Attack 2, leave Hurricane Ian out. A verdict written into the specification as
a disjunction.** `SPEC.md` requires that "the headline must survive the deletion of
the single largest event or be stated as event-conditional". There is no outcome that
contradicts that sentence. If the number survives, the claim stands; if it collapses,
the claim is relabelled event-conditional and stands. A specification with an
alternative branch that absorbs failure has no falsification condition, so no
computation performed under it can fail. This is the same defect class as a verdict
written as literals, moved up one level from the code into the register.

**U4. Attack 2, leave all named events out. Power destruction used to test an
absence.** The cut removes 96.7 per cent of RR2.0 claims (50,462 to 1,678) and 90.7
per cent of legacy claims (1,852 to 172). The interval half-width widens from about
0.023 to about 0.050. Since the claim under test is "the interval includes zero", the
cut mechanically increases the probability of the verdict SURVIVES, and it would do so
on a synthetic panel built so that RR2.0 discriminates far better. Both truth states
return the same verdict, which is the definition of a non-discriminating test. The
same mechanism makes U3's computation unfailable independently of U3's specification
defect.

**U5. The two combination cuts. Dimension inflation.** "Reweight and leave Ian out"
and "within-tract and leave Ian out" are presented as further attacks, taking the
count from two to four applied cuts. They are compositions of a near-identity (U1 or
U2) with an already-unfailable cut (U3 and U4). Composing an operation that cannot
move the number with one that cannot fail adds no capacity to fail; it only adds
rows. The combination row makes the mechanism visible: reweight-and-leave-Ian-out
carries the largest positive point estimate in the whole table, +0.0460, and is still
read as consistent with the null because its interval, [-0.0198, +0.1079], is the
second widest. The more data an attack destroys, the safer the null becomes.

**U6. The least-favourable-cut selection. A hand-written candidate list, and a
criterion that points the wrong way.** `RESULTS.md` selects the abstract's number
under "the standing least-favourable-cut rule" as the leave-all-named-out cut,
delta_AUC = -0.0134. Two defects. First, the candidate space is the nine rows written
out in the table, not a set derived from the dimensions the pipeline varies. Those
dimensions include at least cell minimum (10, 20, 50), geography (tract, block group),
reweighting (on, off), event exclusion (none, Ian, all named, and the Helene, Milton
and Debby leave-one-outs the pipeline computes for the calibration leg), state (six
plus pooled) and window. A programmatic factorial over what the code actually varies
is in the hundreds of cells; nine were reported and the winner was chosen among those
nine. This is the defect the protocol names as the single most frequent in the
programme. Second, "least favourable" was implemented as the minimum delta_AUC. For a
paper whose claim is that RR2.0 delivers no gain, the minimum is the most favourable
cut, not the least. The rule as applied selects the number that best supports the
paper's own direction. A selection criterion aligned with the claim cannot produce
evidence against it.

**Two further tests are decorative rather than unfailable, and are recorded here so
they are not rebuilt.** The block-group row (+0.0054) and the min-10 and min-50 rows
(+0.0158, +0.0174) are printed as "(point)" with no interval. A statistic with no
interval cannot be compared against any threshold, so no falsification condition can
be evaluated on it. Separately, the MDE of 0.033 is computed on the full panel and
then used to licence an absence claim carried by the leave-all-named-out cut, which
retains 3.3 per cent of the claims and cannot have anything like that power. Power
computed on one sample does not licence a null asserted on another.

**What this implies for pass 2.** Every attack registered below must be capable of
moving the number in the direction that hurts the claim. For every null claim the
registered attack is a power-increasing or bias-removing operation, not a
data-removing one, because only such an operation can overturn an absence. Section 3
enforces this with a claim-true control as well as a claim-false control, so that a
test returning the same verdict on both is deleted rather than reported.

---

## 2. Pruning: what UK-40 should stand on

The 96-claim inventory is a symptom. Below is the claim set this adversary judges
defensible, and what goes before any testing. The organising judgement is that
UK-40's robust result is a measurement-validity result about the phase-in, not a
validation verdict on Risk Rating 2.0, and that the paper should be rebuilt around
it. Finding 4 of `RESULTS.md` (regime status at loss is a renewal-timing selection
margin) is not merely the paper's strongest result. It is also the reason the
head-to-head meant to carry the abstract is confounded: a referee will ask, correctly,
how a comparison of two books with claim frequencies of 67.1 and 1.39 per 1,000 can be
read as a like-for-like discrimination contest. The paper cannot lead with both. It
should lead with the selection result and report the head-to-head as a bounded
negative.

### Kept, six claims

- **C1. Claims-side regime share exceeds in-force regime share in every month of the
  2022 phase-in.** The measurement-validity core. Reported gaps: exposure share 3 per
  cent in January rising to 82 per cent in December; claims share 79 per cent in
  January rising to 97 per cent in the Ian month; mean absolute gap 0.51, claim
  weighted 0.37.
- **C2. The 48-fold RR2.0 to legacy claim-frequency gap is composition, not risk.**
  Kept only in standardised form. The raw ratio is descriptive; the claim is that it
  largely disappears under stratification.
- **C3. Neither tariff ranks attritional loss.** Attritional claim-class AUC below
  0.65 in every loss year 2022 to 2025 (reported 0.639, 0.566, 0.622, 0.538). This is
  an RR2.0-book statement for 2023 to 2025 and needs no legacy comparator.
- **C4. Within each regime the premium is monotone on realised loss across
  exposure-weighted quintiles.** Reported RR2.0 0.518 to 13.845, legacy 0.007 to
  0.229.
- **C5. The pooled positive delta_AUC is an aggregation artefact.** Restated as a
  decomposition claim, not as a per-state sign claim.
- **C6. No pre-enumerated specification shows a significant RR2.0 discrimination
  advantage in the 2022 overlap.** The negative result, scoped to the six states and
  to the one deep loss year, with a per-cut MDE gate.

### Dropped before testing, with reasons

- **RQ3 in its entirety.** `RESULTS.md` carries no SVI, income or social-vulnerability
  result. The distributional arm was specified and not delivered. It is dropped from
  the paper rather than gestured at.
- **"Negative in every one of the six sampled states".** Three of the six rest on 30,
  56 and 84 legacy claims. Sign consistency on arms that thin is not evidence. C5
  replaces it.
- **delta_AUC = -0.0134 as the abstract's number.** Selected by a mis-pointed rule
  from a hand-written list, on 1,678 RR2.0 and 172 legacy claims, with an interval of
  [-0.060, +0.040]. It is a point in a table, not an abstract sentence.
- **The tilt statistic LR(Q5)/LR(Q1), 26.7 against 34.2.** `RESULTS.md` already calls
  it numerically unstable with a bootstrap interval running to the hundreds. Report
  the quintile vectors and delete the ratio.
- **"Five loss years" as a description of the head-to-head.** The legacy book is
  extinct from 2023 (0.1 per cent). The head-to-head is one loss year. The five-year
  leg is RR2.0-only and must be described as such wherever it appears.
- **The raw 48-fold gap, the loss ratios 7.26 against 0.12, and the 10.22 Ian-year
  loss ratio, as claims.** These are window and composition artefacts. Context only.
- **Any claim that the six states represent the national book.** The state frame was
  pinned by hand after the inlinecount query load-shed. Scope every statement to FL,
  NC, SC, TX, MS and PR.
- **The novelty claim that no claims-side validation exists.** `SPEC.md` records the
  actuarial-venue sweep (Variance, NAAJ) as outstanding. Downgrade to "we located none
  in a search covering X", or run the sweep.
- **Every remaining descriptive count, share and provenance line in the inventory.**
  These are Methods and provenance, not claims, and should not be counted or defended
  as claims. That reclassification is most of the reduction from 96.

### Target ladder consequence

On C1 to C6 the paper is a measurement-validity and negative-validation paper on one
loss year in six states. That is not a Journal of Financial Stability paper. The
honest first target is Climate Policy, with an actuarial venue (Variance, North
American Actuarial Journal) as a credible alternative given the object is a deployed
rating plan. This follows the UK-37 precedent: narrower, honest, one rung down.

---

## 3. Registered attacks

Binding on the ANALYST. The falsification condition is a number and may not be
altered. Every attack carries two positive controls. **An attack whose claim-false
control does not return OVERTURNED, or whose claim-true control does not return
SURVIVES, is deleted from this register and its confound is reported as untestable.**
Seed 0 throughout, `numpy.default_rng(0)`, tract-clustered bootstrap B=1000 unless
stated. Where a maximum or minimum over a candidate set is taken, the candidate set
must be enumerated programmatically from the dimensions the pipeline varies,
discovered by inspecting the pipeline, and the winning cell printed beside the number.

### A1, attacking C1 (monthly claims-share versus exposure-share gap)

CONFOUND. The gap could be manufactured three ways that have nothing to do with
renewal-timing selection: claims-side rateMethod misattribution (attribution is 95.7
per cent, so 4.3 per cent of claims carry no regime and may be non-randomly legacy);
the exposure denominator's day-count convention; and Florida's earlier renewal
schedule generating a national composition gap that does not exist within any state.

COMPUTATION. For each calendar month m of 2022 compute
`g(m) = share of that month's regime-attributed claims that are RR2.0` minus
`share of in-force exposure in that month that is RR2.0`. Report the claim-weighted
mean absolute gap `G = sum_m w(m)|g(m)| / sum_m w(m)`, with `w(m)` the month's claim
count. Compute G in four variants: (V0) as published; (V1) excluding all Hurricane Ian
claims and the September and October 2022 months; (V2) within state, computing g(m)
separately for each of the six states and taking the exposure-weighted mean of the
per-state G; (V3) exposure measured as contracts in force at month start rather than
exposure-days, and with the 4.3 per cent unattributed claims assigned entirely to
legacy (the assignment least favourable to the claim). Report
`G_min = min(V0, V1, V2, V3)` and the count of months with `g(m) < 0` in each variant.

FALSIFICATION CONDITION. C1 is OVERTURNED if `G_min < 0.10`, or if any variant has
`g(m) < 0` in three or more of the twelve months. C1 is WEAKENED if
`0.10 <= G_min < 0.20`. Otherwise SURVIVES.

CONTROL, CLAIM FALSE (must return OVERTURNED). Permute `rateMethod` labels across
contracts within tract by month, preserving the marginal regime share exactly and
destroying any link between regime and risk. The true gap is zero by construction.
The attack must return `G_min < 0.10`.

CONTROL, CLAIM TRUE (must return SURVIVES). Synthetic book on the real tract frame:
assign the highest-hazard 20 per cent of tracts a renewal date in the first quarter
and the rest uniformly across the year, with claim hazard 10 times higher in the
high-hazard tracts and a single September catastrophe. The gap is real and large by
construction. The attack must return `G_min >= 0.20` with no negative months.

### A2, attacking C2 (the 48-fold gap is composition)

CONFOUND. The gap may be genuine excess risk within comparable cells rather than
composition, in which case the paper's central interpretive move fails.

COMPUTATION. Directly standardise the RR2.0 to legacy claim-frequency ratio on the
joint distribution of tract by loss-month by flood-zone group (A, V, X, other),
restricted to strata containing at least 20 contracts of each regime. Weights are the
pooled exposure-day distribution over retained strata. Report `R_std`, its
tract-clustered bootstrap 95 per cent interval, and `S`, the share of total RR2.0
exposure-days falling in retained strata.

FALSIFICATION CONDITION. C2 is OVERTURNED if `R_std > 10`, or if `S < 0.30` (in which
case the test is unrepresentative and the claim is not supported by it). C2 is
WEAKENED if `3 < R_std <= 10` with `S >= 0.30`. C2 SURVIVES only if `R_std <= 3` and
`S >= 0.30`.

CONTROL, CLAIM FALSE (must return OVERTURNED). Synthetic panel on the real strata in
which RR2.0 contracts carry 48 times the legacy hazard inside every stratum. `R_std`
must return above 10.

CONTROL, CLAIM TRUE (must return SURVIVES). Synthetic panel in which hazard depends
only on stratum, identical across regimes, but RR2.0 exposure is concentrated in the
high-hazard strata so that the crude ratio is about 48. `R_std` must return at or
below 3.

### A3, attacking C3 (neither tariff ranks attritional loss)

CONFOUND. The low attritional AUC may be an artefact of the analysis geometry rather
than of the price: cell aggregation destroying within-cell premium variation, the
coverage denominator being the wrong normalisation, or attritional claims being too
sparse per cell. `SPEC.md` names this risk explicitly ("redaction may make the
effective analysis cell coarser than the pricing signal, biasing toward a null").

COMPUTATION. Enumerate programmatically the full factorial the pipeline varies:
geography in {tract, block group}; cell minimum in {5, 10, 20, 50}; score in {premium
rate on combined coverage, raw total premium, premium per 1,000 dollars of building
coverage only, premium residualised on log combined coverage}; loss year in {2022,
2023, 2024, 2025}. The enumeration must be built by inspecting the dimensions the
pipeline actually varies, not by writing this list out, and the script must print the
winning cell. Attritional claims are all claims with a null or blank `floodEvent`.
Report `AUC_max`, the maximum attritional AUC over the factorial, the cell attaining
it, and the number of loss years in which the factorial maximum reaches 0.70.

FALSIFICATION CONDITION. C3 is OVERTURNED if `AUC_max >= 0.70` in two or more loss
years. C3 is WEAKENED if `AUC_max >= 0.70` in exactly one loss year, or if
`AUC_max >= 0.65` in three or more. Otherwise SURVIVES.

CONTROL, CLAIM FALSE (must return OVERTURNED). Replace the score in the same pipeline
with the cell's realised attritional claim rate plus Gaussian noise at signal-to-noise
1. A score that is a noisy copy of the outcome must clear 0.70 in every year.

CONTROL, CLAIM TRUE (must return SURVIVES). Replace the score with independent uniform
draws of the same shape. The factorial maximum must stay below 0.65. This control also
tests the multiplicity discipline: a maximum over 128 cells drifts upward by chance,
and if the noise control clears 0.65 the threshold is mis-set and must be raised
before the attack is admissible.

### A4, attacking C4 (within-regime monotonicity)

CONFOUND. Monotonicity across five quintiles may be a coastal flood-zone artefact
driven by Hurricane Ian rather than a property of either tariff, since Ian is 97.89
per cent of RR2.0 paid loss.

COMPUTATION. For each regime, bootstrap the exposure-weighted quintile loss-ratio
vector (B=1000, tract clusters, rng(0)) and report `M`, the fraction of replicates in
which the five-element vector is monotone non-decreasing. Compute `M` in four cuts:
all claims; excluding all named events; within flood-zone group A; within flood-zone
group X. Report `M_min`, the minimum over the eight regime-by-cut combinations, and
the combination attaining it.

FALSIFICATION CONDITION. C4 is OVERTURNED if `M_min < 0.50`. C4 is WEAKENED if
`0.50 <= M_min < 0.80`. Otherwise SURVIVES. If any cut retains fewer than 50 claims in
a regime it is reported as underpowered and excluded from `M_min`, and that exclusion
is printed.

CONTROL, CLAIM FALSE (must return OVERTURNED). Permute quintile labels within regime,
destroying any premium to loss ordering. `M` must fall below 0.50.

CONTROL, CLAIM TRUE (must return SURVIVES). Synthetic loss ratios generated strictly
increasing across quintiles with multiplicative lognormal noise matched to the observed
bootstrap dispersion. `M` must exceed 0.80.

### A5, attacking C5 (the pooled positive is an aggregation artefact)

CONFOUND. The Simpson reading may itself be an artefact of the thin legacy arms in NC,
SC and the pooled extras, or of unequal weighting, rather than a real between-state
aggregation effect.

COMPUTATION. Define the aggregation gap `D = delta_AUC(pooled) - sum_s v(s) *
delta_AUC(s)`, with `v(s)` the state's share of pooled exposure-days and
`delta_AUC(s)` computed entirely within state s. Bootstrap `D` by resampling tract
clusters within state (B=1000, rng(0)). Report `D`, its 95 per cent interval, and `D`
recomputed with states weighted instead by legacy claim count, and with any state
carrying fewer than 100 legacy claims dropped.

FALSIFICATION CONDITION. C5 is OVERTURNED if the 95 per cent interval for `D` includes
zero in the exposure-weighted specification, or if `D < 0.010` in any of the three
weighting specifications. Otherwise SURVIVES.

CONTROL, CLAIM FALSE (must return OVERTURNED). Synthetic panel in which every state
shares one score distribution and one base rate, so pooling can create no aggregation
effect. `D` must return below 0.010 with an interval spanning zero.

CONTROL, CLAIM TRUE (must return SURVIVES). Synthetic panel in which base rates and
score scales differ sharply by state while the within-state regime contrast is fixed at
zero. `D` must return at or above 0.010 with an interval excluding zero.

### A6, attacking C6 (no specification shows a significant RR2.0 advantage)

CONFOUND. This is a null, so the confound that matters is masking, not inflation: the
absence may be manufactured by low power or by a geometry that discards the signal.
This attack is deliberately built to be power-increasing and bias-removing, because a
data-removing cut cannot overturn an absence. This is the direct repair of U1 to U6.

COMPUTATION. Enumerate programmatically the specification space the pipeline varies:
geography in {tract, block group}; cell minimum in {5, 10, 20, 50}; weighting in
{exposure-weighted, unweighted}; discriminand in {full AUC, partial AUC over the top
score decile, lift at the top score decile}; window in {full W1, W1 restricted to
January to June 2022 where both books are large}. The enumeration must be derived by
inspecting the pipeline, and the winning cell printed. For every cell compute
delta_AUC (or the cell's discriminand analogue, standardised to the AUC scale) with a
tract-clustered bootstrap (B=1000, rng(0)) and its own per-cell MDE at 80 per cent
power. Report `T_max`, the maximum point estimate over the space, `L(T_max)`, its
bootstrap 95 per cent lower bound, and `MDE(cell)` for the reported cell.

FALSIFICATION CONDITION. C6 is OVERTURNED if `L(T_max) > 0` for any cell whose own MDE
is at or below 0.033, or if `T_max >= 0.033` with `L(T_max) > -0.005`. C6 is WEAKENED
if `T_max >= 0.033` with `L(T_max) <= -0.005`. Otherwise SURVIVES. Separate and
binding: no cut whose own MDE exceeds 0.033 may carry an absence claim anywhere in the
paper, and the ANALYST prints the per-cut MDE beside every reported delta_AUC so this
is checkable.

CONTROL, CLAIM FALSE (must return OVERTURNED). Replace the RR2.0 score with the cell's
realised claim rate plus Gaussian noise at signal-to-noise 1, leaving the legacy score
untouched, so RR2.0 genuinely discriminates far better. The attack must return
`L(T_max) > 0` in at least one cell with MDE at or below 0.033.

CONTROL, CLAIM TRUE (must return SURVIVES). Draw both regimes' scores independently
from one common distribution fitted to the pooled premium rate, so no true difference
exists. The attack must return SURVIVES. If it returns OVERTURNED, the maximum over the
specification space is being inflated by multiplicity and the threshold must be raised
until the noise control passes, before any real result is read.

---

## 4. Confounds recorded as untestable, and therefore as limitations

Per protocol section 2, these are reported in the paper as honest limitations rather
than attacked decoratively.

1. **The renewal and lapse margin itself.** The redacted register has no stable
   property key, so no policy can be followed from legacy to RR2.0 and no lapse can be
   distinguished from a non-renewal. The selection that drives C1 and C2 can be
   measured in aggregate but cannot be modelled at the unit level on public data. No
   attack in this register claims otherwise.
2. **Property-level pricing signal below the block group.** `censusGeoid` rounds to 12
   characters. If RR2.0's discrimination lives inside the block group, no public design
   can see it. A3 and A6 bound how much of this is geometry by varying granularity and
   cell minimum, but they cannot rule it out, and the paper must say the null is a null
   at cell resolution.
3. **One deep loss year.** The head-to-head is Ian-conditional by construction because
   the legacy book is extinct from 2023. No attack can manufacture a second overlap
   year. This is a scope limit, not a robustness question.
4. **National representativeness.** The six-state frame was pinned by hand after a
   failed count query. Nothing in this register licences a national statement.

---

## 5. Amendment log

(Append only. Date, reason, and what changed.)

- 2026-08-06. Register opened, pass 2. Pass 1 preserved unmodified at
  `ATTACK-REGISTER-V2-PASS1-ARCHIVED.md` and `V2-RUN-PASS1-ARCHIVED.md`.
