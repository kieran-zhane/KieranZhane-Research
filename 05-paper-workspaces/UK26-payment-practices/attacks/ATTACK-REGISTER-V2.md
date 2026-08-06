# UK-26 attack register, protocol v2

Registered 2026-08-06 by the ADVERSARY under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`,
section 2 especially. Append-only from this point. Later amendments are appended with
reasons and never overwrite what is above.

ADVERSARY blindness declaration. Read: `SPEC.md`, `RESULTS.md`, `STAGE0.md`,
`manuscript/MANUSCRIPT.md`, `manuscript/response-to-reviewers.md`,
`data/raw/DATA-MANIFEST.md`, `_shared-infrastructure/docs/INFRASTRUCTURE.md`, the header
row of `data/raw/ppr_export_2026-07-20.csv`, and the parquet schemas plus the
`event_type`, `company_name`, `content_snippet` and `company_number` null counts of
`_shared-infrastructure/data/processed/gazette_events_sample.parquet`. NOT read: any file
under `UK26-payment-practices/code/`, any file under `UK26-payment-practices/results/`,
`data/processed/ppr_panel.parquet`, `data/processed/firms.parquet`. Nothing forbidden was
opened. Arithmetic computed here is design arithmetic (Wilson bounds, exact binomial
power, tail probabilities) recomputed from k/n pairs printed in the manuscript, plus
schema and coverage facts about raw and shared inputs. No claim outcome was computed.

House rules for the ANALYST: public data only, Python only, shared venv
`_shared-credit-data/.venv/bin/python`, SEED=0, no pip installs, British spelling, zero em
and en dashes, no git commands. Intermediates above 50 MB go outside `results/`.

---

## Part 0. What the manuscript's own numbers say before anything is attacked

Batch A finding 3 requires the manuscript be checked against the results object before
attacking. Every k/n pair printed in the manuscript was re-derived here.

Twenty-five Wilson 95 per cent intervals and nine exact binomial p-values in Tables 1 and
2, Sections 5.1 to 5.6 and the abstract reproduce EXACTLY from the stated k and n. So do
the four risk ratios (group pooled 1.865, group mean 1.989, entity pooled 1.957, entity
mean 2.093), both Newcombe point differences (+0.236, +0.266), the expected silent count
(68 x 0.260 = 17.68), the base rate (69/10,149 = 0.680 per cent), the implied PPV
(1.41 per cent), the construction share (11/47 = 0.234, 4.03x the panel 5.8 per cent) and
the normal-approximation MDE fixed point (0.6849 at n = 55, 0.6954 at n = 49). This paper
does not have UK-16's disease. Its arithmetic surface is clean.

Four defects were found at this stage without attacking anything, and they are folded into
attack A1 rather than asserted:

- D1. The abstract's power sentence is computed with a different estimator from the test it
  describes. Section 4.3 states a normal-approximation fixed point; every p-value the paper
  quotes is exact binomial. Under the exact two-sided test at n = 55 the rejection region is
  k >= 36 or k <= 19, actual size 0.0300, and power at 0.685 is 0.7395, not 0.80. The
  exact-test 80 per cent power MDE is 0.697. At n = 49 the quoted 0.695 is nearly right
  (exact 0.698).
- D2. Section 6.2 quotes "entity-level 1.96 to 2.18" one clause after naming the pooled
  denominator. 1.96 is pooled, 2.18 is mean-rate (RESULTS.md red-team item 1). The
  abstract's own entity range, 1.92 to 2.50, is pooled throughout and is correct. Red-team
  item 8 claimed both denominators are "now reported together everywhere"; Section 6.2 is
  the surviving counterexample.
- D3. `manuscript/response-to-reviewers.md` section 6 states the null is "absent on the
  primary metric under twelve cuts spanning 0.510 to 0.564". The primary-metric cuts number
  eight and span 0.510 to 0.545; 0.564 is a late-share cut. This is the UK-16 signature,
  a secondary-metric figure presented as a primary-metric range endpoint, in the document
  that goes to the editor.
- D4. The abstract says the control pool is "purged of every identifiable within-window
  failure". The purge is the bounded Gazette record plus an insolvency-adjacent register
  status at 2026-07. `INFRASTRUCTURE.md` states the 2026-07 snapshot carries live and
  not-yet-dissolved companies only, and that 2022 to 2024 insolvencies which completed
  before mid-2026 have been struck off. A within-window failure that completed and
  dissolved is therefore neither in the bounded record nor in an insolvency-adjacent
  status, and 509 dissolved reporters remain in the pool by the paper's own count.

One presentational hazard, recorded because it is where a copy-paste defect would hide.
The abstract carries three different denominators of 55, over three different firm sets:
55 drift-eligible reporters, 55 corporate groups in the silence leg, 55 drift-eligible
reporters again in the nil-taper leg. Separately, "28/55 = 0.509, Wilson 0.381 to 0.636"
appears twice in RESULTS.md for two unrelated statistics (Finding 1 late-share drift and
Finding 2a group-level silence), with identical k, n and interval. The coincidence is
arithmetically possible and is not evidence of an error, but it is unremarked anywhere and
A1 obliges the ANALYST to prove the two are different objects.

---

## Part 1. Audit of the attacks this paper already passed (TASK ONE)

Judged on one question only: could the attack, as designed, have returned a result
contradicting the claim it was registered against?

### Attack 1, filing cessation. Registered against: the deterioration null.

- Leg 1a, naive event-date cutoff. GENUINE but near-powerless. It reshuffles the same 55
  binary outcomes. At n = 55 the smallest k whose Wilson lower bound exceeds one half is
  k = 35 (0.636). The observed headline is k = 30. Any cut of this family must flip five
  events to register as anything but a null on the paper's own interval criterion. This leg
  flipped one, in the direction of more null. Capable in principle, five flips from the
  boundary in practice.
- Leg 1b, staleness terciles. INCAPABLE AT THE REALISED n. Cells of 19, 18 and 18 need
  k >= 14 of 19 and k >= 13 of 18 to clear one half. The paper states the per-tercile MDE
  as a share of about 0.80 and excludes the terciles from its least-favourable accounting,
  so this is disclosed rather than hidden, but it cannot return a verdict.
- Leg 1c, silence as a predictor. INADMISSIBLE AS AN ATTACK ON THIS CLAIM. It estimates a
  different quantity on a different sample and cannot, at any value, contradict "the drift
  share is a null". This is the paper's most consequential structural fact: the finding
  that carries the abstract, the title and the conclusion entered the paper as leg 3 of an
  attack on a different claim, and was therefore never itself subject to any
  pre-specified attack. Everything that has since been run against the silence result
  (group de-duplication, second-stage exclusion, the established-filer screen, the 30-day
  shift, both denominators, the dissolved-pool sensitivity) was specified by referees and
  by an adversarial verifier AFTER the number existed. Under protocol v2 section 1 that is
  the separation-of-duties failure in its pure form.

### Attack 2, composition and mandate. Registered against: the deterioration null.

- Leg 2a, calendar demeaning. GENUINE, powerless in the same sense as 1a. Moved zero events
  on the primary metric.
- Leg 2b, sector. GENUINE on the sector-matched cut (n = 43, needs k >= 28, observed 22).
  INCAPABLE on the construction cell: n = 10 requires k >= 9 for a Wilson lower bound above
  one half.
- Leg 2c, mandate changes. NOT AN ATTACK. "All 55 final pre-event disclosures were filed
  under Regime-1" is forced by the window bounds: events run to 2024-11, final pre-event
  disclosures precede events by a median of 11.1 months, and Regimes 2 and 3 enter the
  export only from 2024. There is no realisation of the data inside the stated windows in
  which this test returns anything else. This is the algebraic-identity signature.
- Leg 2d, population churn. NOT AN ATTACK. "Controls are matched within 12 months of first
  valid period end by construction" restates the design. A test whose statement contains
  the phrase "by construction" is not a test.
- Leg 2e, quiet controls. GENUINE, and it is the only leg of either attack that changed a
  reported number upward (late share 0.509 to 0.564).

### The cut space

The nine pre-specified cuts and five red-team cuts are a HAND-WRITTEN LIST. Nothing in
SPEC.md, RESULTS.md or the manuscript indicates the space was enumerated from the
pipeline's parameter surface. The surface named in Methods alone crosses metric (2), cutoff
(2), demeaning (2), control pool (3), validity (2), de-duplication (2), control matching
(3) and control activity (2). No reported cut crosses two dimensions at once. The obvious
least-favourable candidate, the baseline-matched late share de-duplicated to one event per
group, is the interaction of the two corrections the review judged most material and it is
absent. The reported least-favourable cut, 35/55 = 0.636, sits at exactly the smallest k
whose Wilson lower bound can exceed one half at n = 55. This is the hand-written candidate
list and the grid-with-no-interior-point, together.

For the silence leg the omission is sharper. Sector matching is a declared dimension of the
matched-control design and is reported as a cut for drift (22/43). No sector-matched
silence cut exists anywhere in the paper, although 22 of 69 failed reporters are
cohort-only matched and those 22 are, by the paper's own Section 3.3, precisely the
dissolved ones. The abstract's phrase "the least favourable defensible cut" is therefore
asserted over an incomplete space.

### Positive controls

None. No case built so a claim is false, on which an attack was run unchanged and returned
OVERTURNED, appears in SPEC.md, RESULTS.md, the manuscript or the response to reviewers.
The nearest object is the control-pool repair, which is a design correction, not an attack
control. Under protocol v2 section 2 every attack result in this paper is inadmissible and
every claim resting on one is UNTESTED, which is not the same as false.

### Plain verdict

Two of the two registered attacks were aimed at the same claim, and that claim is a null
whose interval criterion no reshuffling cut of the reported kind could plausibly cross.
Five of the eight legs were genuine but low-powered, two were incapable by construction,
and one was not a test of its claim at all. The claim that actually carries the paper was
never attacked before it was believed. The referee round found real defects, and the
response document is unusually candid, but batch A section 4 applies here without
qualification: a red-team folder is not evidence of verification.

---

## Part 2. What this paper inherits (TASK TWO)

UK-26 draws no code from `_shared-credit-data/code` (that tree is the Freddie and conformal
stack: `gse_freddie.py`, `conformal.py`, `splits.py`, `survival.py`); it uses that tree only
for the venv. Its exposure is entirely to `_shared-infrastructure`, and it is larger than
the exposure batch A found in UK-M1 to UK-M4, because here the shared artefact supplies the
OUTCOME VARIABLE, not a covariate.

### I1. `code/gazette_pull.py`: the outcome label is a regex over a truncated snippet

Company numbers are extracted by regex from `content_snippet`, the first characters of the
notice. Measured on the artefact: 55,716 notices, snippet length median 201 and maximum
278, and 19,183 notices (34.4 per cent) carry no extracted company number. By event type
the extraction runs 96.9 per cent for winding-up orders, 93.1 per cent for administrator
appointments, 99.1 per cent for CVL liquidator appointments and 13.1 per cent for CVL
resolutions, where the feed truncates before the number appears.

Consequence for UK-26. Whether a failure is in the 69-event set is a function of where a
company number falls in a notice's text. A defect or a bias here does not perturb a
covariate; it decides who is a case and who is a control. It has already produced one
documented failure of exactly this kind, the five ISG entities that sat in the control pool
with register status In Administration. The paper repaired the instance and not the
mechanism, and repaired it with a proxy (register status) rather than with the notice text.

Untested consequence, and it is the one that bears on the headline. Notices naming several
companies push the first company number later in the text, so multi-company notices are
differentially likely to lose their number entirely, not merely to lose the second and
subsequent ones. The paper's headline is a GROUP-LEVEL statistic over 56 groups. If group
failures are systematically less likely to be detected, the 56 groups are a biased sample
of group failures, biased toward simple single-entity notices. Nothing in the paper tests
this. Attack A8 does.

Measured here and worth stating: the 46 multi-company notices are identifiable from the
Atom title alone (the phrase appears in `company_name` for 46 notices and in
`content_snippet` for 1). The response to reviewers says the full notice-level repair "is
not possible from the on-disk feed". The extra company NUMBERS are not recoverable; the
existence and the lead NAME of every multi-company notice are. That is enough to flag
candidate contaminants by name token, which is a repair the paper did not attempt and
explicitly declined.

### I2. `companies_basic.parquet` and `link_gazette_companies.py`: an attrition process, used three ways

`INFRASTRUCTURE.md` states plainly that the 2026-07-01 snapshot carries live and
not-yet-dissolved companies only, and that its Gazette match rate confounds extraction
quality with register attrition (CVL 31.2 per cent against winding-up orders 77.0 per
cent), because fast-completing insolvencies are struck off before the snapshot.

UK-26 uses this snapshot for three load-bearing purposes: SIC sector matching, the
insolvency-adjacent status screen that purges 186 controls, and the dissolved-reporter
sensitivity. All three inherit the same attrition, which is a function of how QUICKLY an
insolvency completes.

- The status screen can only catch failures still open at 2026-07. Completed within-window
  failures are invisible to it. This is the mechanism behind D4.
- A control that failed and completed is silent by construction from the moment it stopped
  trading. Residual contamination is therefore concentrated in the silent controls,
  inflating the control silence rate. The direction favours the paper, and the paper says
  so, but the magnitude is asserted, not bounded: the only sensitivity run drops the 509
  dissolved reporters and moves one ratio from 2.10 to 2.18.
- Sector is missing for 20 dissolved failed reporters out of 69. The events with no sector
  are the dissolved ones, and the paper never runs a sector-matched silence cut. A4 does.

### I3. `basic_data_parse.py`: `sic_code_1` is the first SIC code only

Coverage 95.96 per cent, and the field is the first of up to four. Group holding and
service entities commonly carry 70100 or 82990 rather than their operating sector, so
multi-entity groups are systematically mis-sectored. Sector matching, the construction
over-representation figure (11/47 against 5.8 per cent) and the sector-matched cut all rest
on it. Because the paper's independence correction is group de-duplication, and groups are
exactly the entities most likely to be mis-sectored, I2 and I3 interact.

### I4. Bounded event windows are not a covariate choice

Winding-up orders and administrations 2022-01 to 2024-12, CVL liquidator appointments 2023
only, and a CVL census 2022 to 2024 used for the control purge. The event window is
narrower than the purge window, which is why the purge finds 6 reporters the event record
did not. Any claim of the form "the control pool contains no within-window failure" is a
claim about the intersection of three different windows and one register snapshot.

### What a defect in the inherited layer would do

To the drift null: little. The null is a null; contamination and under-detection attenuate
toward it, which is the direction the paper already concedes. A defect there cannot
manufacture 0.545 out of a real signal of any plausible size, and the MDE bounds already
say the design cannot exclude shares up to about 0.70.

To the silence headline: everything. Case status, control status, the group partition, the
sector match and the comparator rate are all functions of the same two shared artefacts.
The abstract's number, 28 of 55 groups against a pooled 0.273, is the statistic most
exposed to I1 and I2 of anything in the paper, and it is the statistic that was never
attacked before it was believed.

---

## Part 3. Registered attacks (TASK THREE)

Claims are attacked in abstract-first order. Every attack states the confound, the exact
computation, a FALSIFICATION CONDITION as a number, and two positive controls: an
OVERTURNED control built so the claim is FALSE, and a SURVIVES control built so the claim is
TRUE. An attack that fails either control is inadmissible and its claim is recorded
UNTESTED, not certified.

Candidate spaces are derived, not listed. Where an attack sweeps cuts, the ANALYST must
enumerate the sweep from the pipeline's own parameter surface by inspecting
`code/common.py`, `code/02_headline.py`, `code/03_attack_cessation.py`,
`code/04_attack_composition.py`, `code/05_support.py` and `code/9x_redteam_fixes.py`, must
print the discovered dimension list and its cardinality in the output, and must print the
winning cell beside every reported number. The dimension lists given below are MINIMA read
off Methods by an adversary who cannot see the code. Any switch found in the code and not
listed here must be added to the sweep, and its addition recorded as an amendment to this
register.

---

### A1. The abstract and the response document against the results object

CLAIM ATTACKED. The abstract's twenty-two numeric assertions and the two scope phrases
"purged of every identifiable within-window failure" and "the design detects a true share
of 0.685 at 80 per cent power".

CONFOUND. Batch A finding 3. Numbers migrate between scopes as a paper is edited: a pooled
figure becomes a cut maximum, a mean-rate ratio joins a pooled-rate range, a
secondary-metric endpoint is attributed to the primary metric.

COMPUTATION. A script that (i) parses every numeric token from the abstract, the
conclusion, Section 6.2 and `response-to-reviewers.md` and matches each against
`results/redteam_fixes.json` and `results/*.json` by value and by the key that produced it,
reporting scope as well as value; (ii) recomputes every Wilson interval and exact binomial
p-value from its k and n; (iii) reconciles the register arithmetic, that is 237
insolvency-adjacent reporters equals 186 purged plus the event-firm remainder, and 532
absent equals 509 pool members plus the failed and CVL-census remainder, printing each
term; (iv) prints the member lists of the drift-eligible 55 and the silence group 55 and
their intersection size, and prints the two objects behind the twin "28/55, 0.509, 0.381 to
0.636" rows, to prove they are distinct statistics on distinct sets and not a variable
collision; (v) tests D4 by counting pool members absent from the 2026-07 register and pool
members whose company number appears in ANY Gazette notice in the bounded sample under any
event type.

FALSIFICATION CONDITION. The abstract is OVERTURNED as written if any of: at least one
abstract number does not reproduce from the results object at the scope claimed; the two
55-sets have identical membership; the register reconciliation leaves an unexplained
residual of more than 3 reporters on either identity; or the count of pool members absent
from the register is greater than 0, which falsifies "every identifiable within-window
failure" on its face. D1, D2 and D3 are already registered as expected hits and their
non-appearance would itself be a finding.

POSITIVE CONTROL, OVERTURNED. Run the checker on a copy of the abstract with three seeded
corruptions: 0.545 changed to 0.554, "pooled" changed to "mean", and the group-level 1.87
replaced by the entity-level 2.10. All three must be caught and located.

POSITIVE CONTROL, SURVIVES. Run the checker on a mechanically regenerated abstract whose
numbers are written directly from the results object. It must return zero findings.

---

### A2. The minimum detectable effect quoted in the abstract

CLAIM ATTACKED. "The design detects a true share of 0.685 at 80 per cent power" (abstract),
"true shares between roughly 0.5 and 0.68 remain unexcluded at 55 events" (Section 5.1),
"at the group-level n = 49 it gives 0.695" (Section 4.3). This is the exposure the brief
inherits from UK-11.

CONFOUND. The MDE is computed with a normal-approximation fixed point while every quoted
p-value is exact binomial, and the 55 events are not independent: RESULTS.md states three
McColl entities in the eligible 55 carry literally identical within-firm changes. Both
errors run the same way, making the design look more informative than it is.

COMPUTATION. (i) Exact two-sided binomial power at n = 55 and n = 49 across a share grid,
reporting the critical region, the actual test size and the share at which exact power
first reaches 0.80. (ii) The effective sample size under the group partition: recompute the
MDE on the number of independent groups the pipeline's own clustering returns, and on the
number of DISTINCT change vectors among the eligible events, which is the sharper bound
given the identical McColl values. (iii) A seeded group-block permutation MDE: permute
failed and control labels within matched sets in group blocks, 10,000 draws, and read off
the share at which 80 per cent of draws reject.

FALSIFICATION CONDITION. The abstract's power sentence is OVERTURNED if exact two-sided
power at p = 0.685 with n = 55 is below 0.80. The adversary's own recomputation from the
published k and n gives 0.7395, critical region k >= 36 or k <= 19, actual size 0.0300, and
an exact-test 80 per cent power MDE of 0.697; the ANALYST must reproduce these
independently. The claim is additionally WEAKENED if the group-block permutation MDE
exceeds 0.71, since the abstract would then be understating the undetectable range by more
than 0.025 of a share.

POSITIVE CONTROL, OVERTURNED. Apply the same power computation to a design where the claim
is false by construction: n = 55 with the test size set to 0.01. The attack must return
power at 0.685 far below 0.80 and flag the quoted MDE as unachieved.

POSITIVE CONTROL, SURVIVES. Apply it to a design where the claim is true by construction:
n = 55 with the quoted MDE set to 0.70. Exact power there is 0.8125, so the attack must
return SURVIVES.

---

### A3. The derived cut space for the deterioration null

CLAIM ATTACKED. "The nine pre-specified robustness cuts span 0.509 to 0.564 with every
interval containing one half", "its eight variants span 0.510 to 0.545", and "the least
favourable cut in the paper is ... 0.636" (abstract); "survives every cut on the primary
metric" (conclusion).

CONFOUND. The reported fourteen cuts are a hand-written list over a parameter surface that
is a factorial, and no reported cut crosses two dimensions. The programme's most frequent
defect, and the one that killed UK-19 and UK-22 in batch A.

COMPUTATION. Enumerate the full factorial from the pipeline's parameter surface. Minimum
dimensions, to be extended by whatever the code reveals: metric in {average days, late
share}; cutoff in {last filing, event date}; demeaning in {none, half-year panel median};
control pool in {repaired 9,888, pre-repair 10,080, dissolved-excluded 9,379}; validity in
{field presence, strict non-nil}; de-duplication in {entity, group first event, second-stage
excluded}; control matching in {cohort and sector, cohort only, sector-matched events only,
baseline tercile}; control activity in {all, filed within 365 days of the event date}. That
is at least 2 x 2 x 2 x 3 x 2 x 3 x 4 x 2 = 1,152 cells against 14 reported. For every cell
print k, n, the share, the Wilson 95 per cent interval, the exact binomial p and the cell
label; print the minimum and maximum share by metric; print every cell whose interval
excludes one half; and print the cell that attains the maximum beside the abstract's 0.636.
Cells whose n falls below 20 are reported but excluded from the range claims, and the
exclusion rule is fixed here, before the sweep runs.

FALSIFICATION CONDITION. Three conditions, any one of which fires.
- (a) OVERTURNED if any primary-metric cell with n >= 20 has a Wilson lower bound above 0.5
  or an upper bound below 0.5. The abstract's "null on the primary metric on every cut"
  is then false. The boundary is arithmetically explicit: at n = 55 this requires k >= 35,
  five flips from the reported 30; at n = 49, k >= 32; at n = 51, k >= 33; at n = 43,
  k >= 28.
- (b) OVERTURNED if any cell with n >= 20 on either metric has a share above 0.636. The
  abstract's least-favourable-cut sentence is then false and the standing rule obliges the
  higher figure.
- (c) WEAKENED to UNTESTED if the derived cell count is at least four times the 14 reported
  and the reported cuts do not contain the cell attaining the maximum share. The robustness
  statement is then an artefact of which cells were chosen.
The single cell the adversary most expects to fire (b) is baseline-tercile matching crossed
with group de-duplication on the late share, which is the interaction of the two corrections
the review judged most material and which the paper never computed.

POSITIVE CONTROL, OVERTURNED. Add a synthetic deterioration to the panel before the sweep:
for a seeded random 12 of the 55 eligible failed reporters, add +12.0 days to the final
pre-cutoff average-days value and +12.0 points to the final late-share value, leaving
controls untouched. The claim is now false by construction (the true share is about 0.76).
The sweep must return OVERTURNED under condition (a) on the base cell and on a clear
majority of primary-metric cells.

POSITIVE CONTROL, SURVIVES. Permute the failed and control labels within each matched set
under SEED=0, so exchangeability holds by construction and the claim is true. The sweep
must return SURVIVES: no more than the nominal family-wise expectation of cells clears one
half, and the base cell does not.

---

### A4. The derived cut space for the silence headline, and its missing sector dimension

CLAIM ATTACKED. "Under the least favourable defensible cut, one event per corporate group,
28 of 55 failed groups (0.509) filed nothing in the year before their first event against a
pooled matched-control silence rate of 0.273: a risk ratio of 1.87, difference +0.236
(+0.108 to +0.363)" (abstract).

CONFOUND. The silence cut space omits a dimension the design varies and the drift leg
reports. There is no sector-matched silence cut anywhere in the paper, although 22 of 69
failed reporters are cohort-only matched and Section 3.3 establishes that those are the
dissolved ones. If silence rates differ by sector, and construction is over-represented
among failures at 4.03x, then the cohort-only events are compared against a control rate
drawn from the wrong sector mix. The silence window itself, 365 days, is also a single
chosen value against a half-yearly statutory cadence.

COMPUTATION. Enumerate the silence factorial from the pipeline's parameter surface.
Minimum dimensions: de-duplication in {entity, group first event, second-stage excluded};
control pool in {repaired 9,888, pre-repair 10,080, dissolved-excluded 9,379}; control
matching in {cohort and sector, cohort only, sector-matched events only}; tenure screen in
{none, at least four lifetime reports}; event-date shift in {0, minus 30 days}; silence
window in {183, 365, 548 days}, the multiples of the half-yearly cadence rather than a
chosen value; duty-established threshold in {550 days, 730 days}. That is at least
3 x 3 x 3 x 2 x 2 x 3 x 2 = 648 cells against the six the paper reports. For every cell
print the failed count and denominator, the mean and pooled control rates, both risk
ratios, the Newcombe 95 per cent difference interval against the pooled rate, and the
seeded per-event simulation p over 10,000 draws. Print the minimum pooled risk ratio over
the space beside the abstract's 1.87 and name the cell.

FALSIFICATION CONDITION. OVERTURNED if the minimum pooled-rate risk ratio over cells with
at least 30 events is below 1.30, or if any such cell's Newcombe difference interval
includes 0, or if any such cell's per-event simulation p exceeds 0.05. WEAKENED if the
minimum pooled ratio over those cells falls between 1.30 and 1.60, since the abstract then
quotes a figure that is not the least favourable and the gap exceeds the difference between
its two denominators. The claim is certified only if every cell with at least 30 events has
a pooled ratio of at least 1.60 and a simulation p below 0.01.

POSITIVE CONTROL, OVERTURNED. Within each matched set, randomly relabel one control as the
failed unit and the failed unit as a control under SEED=0, preserving all filing histories,
so failure and silence are unrelated by construction. The sweep must return OVERTURNED:
the pooled ratio must fall below 1.30 and the difference intervals must include 0.

POSITIVE CONTROL, SURVIVES. Truncate every failed reporter's filing history at exactly 400
days before its event date and leave controls untouched, so every failed unit is silent by
construction and the claim is true at maximum strength. The sweep must return SURVIVES:
every cell with at least 30 events must show a pooled ratio above 1.30 with simulation p
below 0.01.

---

### A5. Is silence a signal before failure, or a chronic filing trait?

CLAIM ATTACKED. The title, "Silence Before Failure"; the abstract's "What discriminates is
whether firms disclose at all"; Section 6.2's lead-time reading; Section 6.3's "treat
cessation of reporting by a large buyer as an event to investigate"; and Section 7's
"nearly twice as likely to have stopped filing by their event date".

CONFOUND. The paper applied exactly this decomposition to the disclosed numbers and it
overturned the natural reading: Finding 4 shows the level gap is as wide at baseline as at
the end, so levels mark who fails rather than deterioration while observed. The identical
decomposition has never been run on the paper's own headline. If failed reporters were
already twice as likely as their matched controls to be silent three years before failure,
then silence is a chronic filing-propensity trait of firms that later fail, and the
temporal framing, the lead-time statistic and the monitoring recommendation all have to be
restated in the terms Finding 4 uses for levels.

COMPUTATION. Recompute the group-level silence statistic at reference dates
t = e_i minus h, for a horizon set derived programmatically rather than listed: h runs in
183-day steps, matching the statutory half-yearly cadence, from 0 to the largest step at
which at least 30 of the 55 group events still satisfy the duty-established screen at
t (first filing at least 550 days before t) and t is at least the panel's first period end.
The ANALYST prints the derived horizon set and the surviving event count at each h. At each
h, controls are the same cohort-and-sector matched sets scored at the same t, so calendar
is matched at every horizon. Report at each h: the failed silent share, the mean and pooled
control rates, the pooled risk ratio, the Newcombe difference and the seeded per-event
simulation p.

FALSIFICATION CONDITION. The temporal framing is OVERTURNED if, at h = 1,098 days (three
years), the group-level difference against the pooled control rate is at least 0.50 times
the difference at h = 0 AND its per-event simulation p is below 0.01. It is WEAKENED if
that ratio of differences lies between 0.25 and 0.50 with simulation p below 0.05. It is
certified as a pre-failure signal only if the difference at three years is below 0.25 times
the difference at h = 0, or its interval includes 0. If the derived horizon set does not
reach 1,098 days at 30 surviving events, the largest attained h is used and the register is
amended in the open with that h recorded.

POSITIVE CONTROL, OVERTURNED. Build a trait world. For each failed reporter, replace its
last filing date with a date drawn under SEED=0 from the empirical distribution of last
filing dates among all reporters, independent of its event date, keeping the number of
reports fixed. Silence is then a fixed firm trait uncorrelated with failure timing, and the
horizon profile is flat by construction. The attack must return OVERTURNED.

POSITIVE CONTROL, SURVIVES. Build a signal world. Give every failed reporter a compliant
half-yearly filing history up to exactly 400 days before its event and nothing after.
Silence then begins at a fixed pre-event horizon and is absent earlier. The attack must
return SURVIVES, with the difference at three years below 0.25 times the difference at
h = 0.

---

### A6. The nil-taper claim carries no contrast

CLAIM ATTACKED. "Failing reporters never taper through nil returns (0 of 55): they stop
outright" (abstract); "they never taper through nil returns (0 of 55)" (conclusion).

CONFOUND. Zero out of 55 is compared against a matched-control rate of 0.011. Under that
control rate the probability of observing zero in 55 draws is 0.9890 raised to the 55th
power, which the adversary computes as 0.544. Zero is the modal outcome under the null of
no difference. The control nil-last rate would have to exceed 0.053 for zero of 55 to be
surprising at the 5 per cent level. Section 5.5 states this correctly ("statistically
indistinguishable ... both are near zero"); the abstract and the conclusion present it as a
distinguishing behaviour of failing firms.

COMPUTATION. Compute the matched-control nil-last rate at the same cutoffs on the repaired
pool, the exact one-sided probability of observing zero of 55 under that rate, and the
Newcombe 95 per cent difference interval between 0/55 and the control rate. Repeat on the
strict-valid definition and on the group-de-duplicated event set, since the nil flag is
demonstrably unreliable as filed (8,103 nil-flagged reports carry values).

FALSIFICATION CONDITION. The abstract sentence is OVERTURNED as a claim about failing
reporters if the probability of observing zero of 55 under the matched-control rate exceeds
0.05. The adversary's arithmetic from the published rate gives 0.544. The finding survives
only as a panel-wide descriptive statement ("nil returns are almost never a last report,
for anyone"), which is what the honest restatement must say.

POSITIVE CONTROL, OVERTURNED. Set the control nil-last rate to 0.011 as observed and the
failed nil-last count to 11 of 55. The claim "failing reporters never taper" is then false
by construction and the attack must return OVERTURNED.

POSITIVE CONTROL, SURVIVES. Set the control nil-last rate to 0.15 and the failed count to
0 of 55. The probability of zero is then 0.00013, the contrast is informative, the claim is
true by construction, and the attack must return SURVIVES.

---

### A7. Is the control rate the right comparator? Size and age are unmatched

CLAIM ATTACKED. The comparator underlying every silence number: "a pooled matched-control
silence rate of 0.273" (abstract), and Section 6.2's operating characteristics, which take
0.260 as the false-positive rate of a deployable screen.

CONFOUND. The duty applies only above statutory size thresholds, so silence is mechanically
produced by shrinking below them. Matching is on entry cohort and SIC section only, never
on size or age. Firms near the threshold are both more likely to leave scope and more
likely to fail, so an unmatched comparator attributes to distress what size alone would
produce. The paper concedes the interpretive point (silence is an exit-or-evasion
composite) and never tests whether the comparator is biased by it. Its nearest cut, at
least four lifetime reports, is a tenure screen, not a size or age screen, and it moves the
ratio the other way.

COMPUTATION. Take `accounts_category` and `incorporation_date` from
`companies_basic.parquet`, available for the 94.8 per cent of reporters on the 2026-07
register. Restrict to the failed groups whose lead entity matches the register, and compute
two numbers on that SAME restricted event set: the group-level pooled risk ratio under the
paper's cohort-and-sector matching, and the same statistic with control sets further
restricted to the failed firm's `accounts_category` band and its incorporation decade. The
comparison is a difference in ratios on identical events, so the attack isolates the
matching and not the subsample. Report the restricted-set counts, both ratios, both
Newcombe intervals and both simulation p-values, and report separately how many failed
groups drop out for want of a register match, since those are the dissolved ones.

FALSIFICATION CONDITION. The comparator is OVERTURNED if the size-and-age-matched pooled
risk ratio on the restricted event set falls below 1.30, or if its Newcombe difference
interval includes 0, or if its per-event simulation p exceeds 0.05, while the unmatched
ratio on the same restricted set stays above 1.60. It is WEAKENED if the matched ratio
falls below 0.75 times the unmatched ratio on the same events. It is certified if the
matched ratio is at least 0.90 times the unmatched ratio with simulation p below 0.01.

POSITIVE CONTROL, OVERTURNED. Build a size world. Discard the observed silence indicators
and re-assign silence to every firm, failed and control alike, as a Bernoulli draw whose
probability depends only on `accounts_category`, calibrated so the marginal silence rate
matches the observed one and so failed firms inherit an elevated raw rate purely through
their size mix. Failure then explains nothing once size is matched, and the attack must
return OVERTURNED.

POSITIVE CONTROL, SURVIVES. Build a failure world. Re-assign silence as a Bernoulli draw
whose probability depends only on failure status, at 0.51 for failed and 0.27 for controls,
independent of `accounts_category` and incorporation date. Size matching then cannot remove
the gap and the attack must return SURVIVES.

---

### A8. Is the event set selectively detected by notice text?

CLAIM ATTACKED. Every claim conditioned on the 69 events and the 56 groups, and in
particular the abstract's group-level silence statistic and Section 3.2's "deterministic
clustering ... collapses them into 56 corporate groups".

CONFOUND. Inherited exposure I1. Case status is decided by whether a regex finds a company
number inside a truncated snippet. 19,183 of 55,716 notices carry no extracted number, and
6.9 per cent of administrations, the event type that supplies 55 of the 69 events, are
lost. Notices naming several companies push the first number later in the text, so group
failures are differentially likely to be lost entirely. The paper's headline is a
group-level statistic, so under-detection of group failures is under-detection of exactly
the population the headline describes.

COMPUTATION. For the 4,646 administration notices and 8,388 winding-up notices in the
bounded window, take the `company_name` from the Atom title, normalise deterministically
(upper case, strip punctuation, strip legal-form suffixes from a fixed list, collapse
whitespace) and attempt an EXACT normalised match, no fuzzy matching, against the
normalised names of the 10,149 PPR reporters. Report: how many notices with no extracted
company number match a PPR reporter exactly; how many of those reporters are currently in
the control pool; and the recovered events' silence indicators. Then re-run the group-level
silence statistic on the union of the 69 detected events and the exactly recovered ones,
with the control pool purged of every recovered reporter. Separately, test the detection
mechanism directly: compare the share of notices carrying a multi-company phrase in the
title among notices WITH an extracted number against the share among notices WITHOUT one,
with a Newcombe interval.

FALSIFICATION CONDITION. The event set is OVERTURNED as unselective if the multi-company
phrase share differs between the extracted and unextracted notices by more than 0.02 with a
Newcombe interval excluding 0, since detection is then a function of notice complexity. The
group-level silence claim is separately OVERTURNED if adding the exactly recovered events
moves the pooled risk ratio below 1.30 or moves its Newcombe difference interval to include
0, and WEAKENED if the recovered events' silence share differs from the detected events'
share by more than 0.15 with an interval excluding 0, since the 56 groups are then a biased
sample on the very margin being measured.

POSITIVE CONTROL, OVERTURNED. Build a selective world. Blank the extracted company number
for a seeded random 25 per cent of administration notices, choosing them with probability
rising in the silence of the associated reporter where known, so detection is confounded
with the outcome by construction. The attack must recover those events by name and return
OVERTURNED.

POSITIVE CONTROL, SURVIVES. Build an unselective world. Blank the extracted company number
for a seeded random 25 per cent of administration notices chosen uniformly at random,
independent of everything. The attack must recover them by name and return SURVIVES, with
the recovered events' silence share statistically indistinguishable from the detected
events' share.

---

## Part 4. Adjudication instructions

The ADJUDICATOR compares each computed statistic against the registered number and records
SURVIVES, WEAKENED or OVERTURNED. No judgement about whether the finding is really fine is
admissible. An attack that fails either of its two positive controls is inadmissible and
its claim is recorded UNTESTED, which is not the same as true.

Expected hits, recorded in advance so that their appearance is not read as confirmation of
anything else: D1 through D4 under A1, the exact-power failure under A2, and condition (c)
under A3.

Where a claim is withdrawn, the withdrawal is a repository-wide operation: a script greps
the whole workspace, including `manuscript/UK26.docx`, `RESULTS.md`,
`response-to-reviewers.md`, `figures/` and `SPEC.md`, for the withdrawn number and its
distinctive phrases, and reports every surviving instance.

---

## Amendments

None yet. Append below with date, reason and the text changed.
