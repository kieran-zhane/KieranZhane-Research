# UK-M4 attack register, protocol v2

Paper: "What a Multistate Mortgage Model Can Learn from Public Loan-Level Data, and What It
Cannot: Instrument Change, Degenerate Support and Absent Discrimination". Target:
International Journal of Forecasting.

Role: ADVERSARY. Written blind to `code/*.py` and to `results/*.json`. Sources read:
`SPEC.md`, `STAGE0.md`, `NOVELTY-GATE.md`, `RESULTS.md`, `RED-TEAM-VERIFICATION.md`,
`manuscript/MANUSCRIPT.md`, `manuscript/UKM4.docx` (text extracted, to check the shipped
deliverable against the markdown), `manuscript/response-to-reviewers.md`, and the shared
workspace file listings. No analysis script, no results JSON and no run log was opened.

Registered 2026-08-06. APPEND ONLY after this date. Amendments go at the foot with reasons.

---

## Part 0. A blocker the ANALYST will hit immediately

The v3 panel (`ukm4_parts_v3/panel.parquet`) and the raw Freddie SFLLD monthly performance
files are NOT on this machine. Searched to depth four under the home directory and under
`Portfolio/`, and via Spotlight for `ukm4_parts_v3` and `gse-freddie`: nothing.
`_shared-credit-data/data/processed/` holds only the 107-file origination-level backbone
used by UK-M1, UK-M2 and UK-M3, which is a different sample (50,000 loans per quarter, no
monthly performance rows) from the one this paper builds (8,000 loans per quarter, monthly
transitions). `.gitignore` confirms the licensed download is deliberately excluded from the
repository.

Consequence for adjudication: an attack that cannot be run returns BLOCKED. BLOCKED is not
SURVIVES. A claim whose attack is BLOCKED is recorded as UNTESTED, exactly as a claim whose
attack fails a control gate is.

---

## Part 1. Audit of the attacks this paper already carries

There is no `attacks/` directory prior to this file and no falsification condition written
as a number anywhere in the workspace. `SPEC.md` mandates that "the abstract-carrying
statistic named and attacked first" at G2 but registers no threshold. What follows judges
each check the paper carries by the only question protocol v2 asks: was it CAPABLE of
returning a verdict contradicting the claim it is offered against.

### E1. The G2 composition attack, trigger decomposition of forbearance exit. GENUINE, and it bit twice.
`04_composition_attack.py` decomposes the FORB_MOD to CURRENT exit rate by the trigger that
placed the loan-month in the state. It could have returned "every sub-state collapses", which
would have confirmed the behavioural reading. It returned the opposite: no source collapses,
the pooled fall is composition. It also returned an exit rate of exactly 0.000 for the
deferral sub-state, and attacking that implausible number rather than explaining it exposed a
defect in the workspace's own state rule (payment-deferral 'P' treated as current). This is a
real attack, it changed the panel and it changed the paper. It is the strongest thing in the
workspace and I record it as such.

### E2. The spatial A/B test. CAPABLE OF FAILING, BUT INADMISSIBLE AS OFFERED.
`05_spatial_loss.py` adds a property-state one-hot to the boosted model under the identical
training rule and reports the change in out-of-regime ICI. Mechanically it could have
returned an improvement, so it is not pinned. It is inadmissible for two other reasons.

First, no claim-true control. There is no case in the workspace in which regional dependence
IS exploitable and the test recovers it. Without that, "regional dependence is measurable but
not exploitable" and "this procedure cannot exploit anything on a thin cell" are
indistinguishable, and the second is the more likely: 54 one-hot columns added to an untuned
gradient-boosted model on a cell carrying 73 to 7,894 events will degrade out-of-sample
almost regardless of the truth.

Second, and decisively, it reports a calibration change on the serious-to-credit-event cell,
where the same model's own AUC is 0.491 to 0.498. Section 5.3 of the manuscript states that
"calibration must never be reported on a rare transition without the discrimination beside
it", and Section 5.6 does exactly that. The paper breaks its own rule in the one section the
rule was written to police.

### E3. `06_verify_referee_claims.py`, the re-test of the five most damaging referee claims. GENUINE and fatal.
All five were confirmed against the panel and the headline was withdrawn. An attack that
retracts the paper's organising claim is by definition capable of failing.

### E4. The round-two adversarial verifier, 45 claims. GENUINE and fatal.
It refuted Section 5.3 from the paper's own stored output (the neural family's 0.627 to 0.757
on the cell where the boosted family sits at chance), corrected the instrument date from 2011
to 2014, and split the positive result's calibration bound by family. Four material failures,
all accepted.

### E5. The pooled-versus-transition contrast, original Finding 1. NOT AN ATTACK, and its statistic was not like-for-like.
The "factor of sixteen" divided a top-label pooled confidence error, dominated by the
current-to-current mass, by a conditional index on a rare cell. The manuscript now concedes
this in Appendix B. Recorded so that it is not later re-presented as a robustness check.

### E6. Wilson intervals. NOT AN ATTACK. A deterministic function of a count.

### E7. Two thresholds chosen rather than derived, both live in the shipped deliverable.
The twenty-event floor governing Table 4's `n.a.` cells, and the reservoir cap governing which
rows enter the calibration statistics. Neither is derived from a power calculation or from the
data; both are typed constants that decide which cells a reader sees. This is the wave-3
"control threshold chosen rather than derived" signature, surviving into the G5 draft.

### E8. The three-family evidence standard, Section 4.1. STATED, BUT NOT ENFORCED WHERE IT BINDS.
The rule "agreement across families licenses a claim about the data, disagreement does not"
did real work: it retired the Section 5.3 claim. It is not applied to the paper's own positive
result. Section 5.5 and the abstract assert the current-to-early-delinquency discrimination
range "for every family across every regime" on a table that reports two of the three families
for that transition and five of the six regimes.

### Audit verdict

Unlike the nine wave-3 papers, this workspace's attacks were genuine and repeatedly fatal.
Two headlines were retracted by them. One of the five checks (E2) is inadmissible under v2,
and two thresholds (E7) are chosen rather than derived, but there is no algebraic identity
here, no verdict written as literals, and no hand-written candidate list dressed as a search.

The defect is a different one, and it is the UK-35 pattern rather than the UK-37 pattern: the
surviving claims are the OUTPUT of the red team, not the input to one, and the single
structure that survived every round is a TRUNCATED EVALUATION GRID sitting directly under the
abstract. Table 4 and Table 5 of the shipped `.docx` report five regimes; the pipeline
computes six, and the body text quotes three numbers from the omitted sixth (0.626 for the
multinomial and 0.757 for the neural on the credit-event transition, 0.628 for the neural on
the transition into forbearance) without printing the column they come from. Table 4 omits the
neural family entirely on the transition that carries the paper's only positive result. The
abstract's own sentence mixes the two supports: it quotes the boosted range over five regimes
and the multinomial and neural ranges over six. The same defect class was re-committed one
level down, inside the fix for it. Attacks A3, A4 and A6 below settle it.

### Documentation defects found without computation

- D1. Table 4 and Table 5 truncate the sixth regime the pipeline computes and the text quotes.
  Wave-3 truncated-factorial signature. Attacks A3, A4, A6.
- D2. Table 4 carries no neural row for the current-to-early-delinquency transition, while the
  abstract and Section 5.5 assert that transition's range "for every family". Attack A3.
- D3. The abstract states the boosted calibration index "moves by at most 0.0008 in any
  regime". Table 5's four out-of-regime cells for that transition are +0.0001, +0.0003,
  +0.0003 and -0.0000, a maximum of 0.0003. The 0.0008 is not in any printed table. Attack A4.
- D4. Section 5.2 asserts "A current-period event flag cannot generate consecutive months by
  construction" and, in the same sentence, reports a measured consecutive-pair rate of 0.04
  per cent. A rate that is not zero refutes "cannot". Attack A2.
- D5. `STAGE0.md` records borrower-assistance codes present in the 2003Q1 vintage (F on 2,498
  loans, R on 1,546, T on 3,170) and in the 2006Q3 vintage (F 2,832, R 1,827, T 4,707), and
  states in its own auto-flagged surprises that "the field is retro-populated across the full
  history window, not COVID-only". The manuscript's leading constraint asserts the field
  "records exactly zero loan-months in every year from 1999 through 2013". The two may
  reconcile, because STAGE0 counts loans by ORIGINATION VINTAGE and the manuscript counts
  loan-months by CALENDAR YEAR, and a 2003 loan can receive an assistance code in 2014.
  Nothing in the workspace performs that reconciliation, and the manuscript never mentions
  STAGE0's finding. Attack A1.
- D6. `RED-TEAM-VERIFICATION.md` gives the calm-era forbearance cell as 368 person-months. The
  manuscript gives 87 in the control (Table 2) and 280 in training (Table 3), which sum to
  367. One row is unaccounted for in a cell whose whole significance is that it is tiny.
- D7. The same quantity, the boosted calibration-index change on the current-to-early-
  delinquency transition, appears three times with three values: +0.0006 to +0.0015 in
  `RED-TEAM-VERIFICATION.md`, +0.0001 to +0.0003 in the shipped Table 5, and "at most 0.0008"
  in the abstract. `response-to-reviewers.md` explains a move of at most 0.0012 from the
  reservoir fix, which covers the first pair but not the abstract's figure.
- D8. Section 5.6 reports a calibration change on a cell where the same model's AUC is 0.491
  to 0.498, which Section 5.3 forbids. See E2.
- D9. WITHDRAWAL SWEEP FAILURE, repository-wide. `RESULTS.md` is the workspace's declared
  single source of truth and still carries the retired headline verbatim and unmarked. Its
  Finding 1 still reads "The contrast is the paper" and reports the factor of sixteen; its
  Finding 2 still concludes the state "denotes a different economic object in 2021 than in
  2005", which Section 5.1 of the manuscript retracts; its Finding 4 still asserts "All three
  families show the same pattern, so the failure is a property of the regime, not of an
  estimator", which `RED-TEAM-VERIFICATION.md` item 6 records as false. Protocol v2 requires a
  repository-wide grep for a withdrawn claim's distinctive numbers and phrases. It was not
  run here. This is the wave-3 signature in its literal form.

---

## Part 2. Registered attacks

### Common rules for the ANALYST

- Shared venv only: `_shared-credit-data/.venv/bin/python`. SEED = 0 unless an attack fixes a
  seed sequence, in which case the sequence is generated programmatically and printed. No
  installs. Public data only.
- CANDIDATE SPACES ARE DERIVED, NEVER LISTED. Wherever an attack takes a minimum, a maximum
  or a range over cells, the cell set is enumerated at run time from the artefacts:
  regimes from the panel's own regime column plus the held-out control flag; families from
  the keys of the pipeline's fitted-model container discovered by reflection; transitions
  from `sorted(set(zip(panel.from_state, panel.to_state)))`; calendar years from the panel's
  own month column; trigger fields from the raw performance schema. Nothing in a candidate
  space may be typed out in the attack script. Every reported minimum or maximum is printed
  beside the cut that produced it, and the full cell table is written to the output.
- GRIDS MUST CONTAIN INTERIOR POINTS. Any threshold or floor swept must carry at least three
  points strictly between the decision boundaries the claim names.
- TWO CONTROLS PER ATTACK, RUN WITH THE ATTACK CODE UNCHANGED. The claim-false control must
  return OVERTURNED, the claim-true control must return SURVIVES. If either gate fails, the
  attack is inadmissible, its result is discarded, and the claim is recorded as UNTESTED,
  which is not the same as true.
- If an attack cannot be implemented as written, the ANALYST records why and returns to the
  ADVERSARY. No improvised substitution.

---

### A1. The abstract's first constraint: are the trigger fields empty, or merely unattributed?

CLAIM UNDER ATTACK. Abstract, clause one: "the borrower-assistance code records zero
loan-months from 1999 through 2013 and first appears in 2014, and the payment-deferral flag
first appears in 2016". Repeated in Section 5.1, Table 1, Section 6, Section 7 and
Appendix B, where it is the first of the four findings that retired the previous headline.

CONFOUND. Two, and they are separable only by computation.

First, unit mismatch. Table 1 counts LOAN-MONTHS IN THE FORBEARANCE STATE BY THE TRIGGER THAT
PLACED THEM THERE. The abstract restates it as a fact about whether the FIELD IS POPULATED.
These are different quantities whenever the state rule attributes a month with two live
triggers to one of them, and the manuscript concedes in `response-to-reviewers.md` R1.8 that
the triggers overlap and were deliberately not made mutually exclusive. A field that is
populated but never the attributed trigger produces a zero in Table 1 and a false statement in
the abstract.

Second, direct contradiction on the record. `STAGE0.md` counts borrower-assistance codes on
the 2003Q1 and 2006Q3 vintages (F on 2,498 and 2,832 loans respectively) and flags that "the
field is retro-populated across the full history window". This is a vintage count, not a
calendar-month count, so it may reconcile. Nothing has checked.

COMPUTATION. On the raw SFLLD monthly performance files, with no model and no state rule
involved. For every calendar month present in the data, count loan-months in which
(a) `borrower_assistance_status_code` is non-blank, (b) it takes each distinct non-blank value
separately, the value set enumerated from the data rather than typed, (c) `payment_deferral_
flag` is non-blank and (d) takes each distinct value separately. Report the earliest calendar
month with a non-zero count for each field and for each value. Repeat the whole count on the
sampled panel so that sample and population are reported side by side. Report separately the
count of pre-2014 loan-months in which the assistance code is populated AND the loan-month was
attributed to a different trigger by the state rule, which is the quantity that separates the
two readings.

FALSIFICATION CONDITION. Let `n_pre` be the number of loan-months before 2014-01 in the raw
files with a non-blank borrower-assistance code, and `n_all` the total non-blank count.
- OVERTURNED if `n_pre` > 0.001 x `n_all`, or if `n_pre` exceeds 10,000 loan-months in
  absolute terms. Either means the field existed and was populated during the crisis, and the
  abstract's "records zero loan-months from 1999 through 2013" is false as written.
- WEAKENED if 0 < `n_pre` <= 0.001 x `n_all`, that is, the field is populated but negligibly,
  so the constraint holds in substance and not in the words the abstract uses.
- SURVIVES if `n_pre` = 0 exactly AND the same holds for the payment-deferral flag before
  2016-01.
Apply the identical rule to the deferral flag with its own 2016 boundary.

CONTROL, CLAIM FALSE, MUST RETURN OVERTURNED. Take the real raw rows and copy the observed
2016 distribution of assistance codes onto a random 1-in-2,000 selection of loan-months
falling in 2008 to 2012, seed printed. The field is then populated before 2014 by
construction. Run A1 unchanged.

CONTROL, CLAIM TRUE, MUST RETURN SURVIVES. Take the real raw rows and blank the assistance
code in every loan-month before 2014-01 and the deferral flag before 2016-01. The claim is
then true by construction. Run A1 unchanged.

---

### A2. The abstract's second constraint: is the one-month sojourn a property of the data or of a sample of 367 rows?

CLAIM UNDER ATTACK. Abstract, clause two: "every calendar year before 2014 has a maximum
forbearance spell of exactly one month, so evaluating a calm-calibrated model on pandemic
spells of up to 25 months is extrapolation beyond covariate support"; and the strengthening in
Section 5.2 and the Table 2 caption, "The forbearance state has no duration variation whatever
before 2014", attributed to a mechanism that "cannot generate consecutive months by
construction".

CONFOUND. The calibration-era cell contains 87 person-months in the control and 280 in
training, 367 in total. The manuscript's own mechanism paragraph reports that consecutive-
month pairs are 0.04 per cent of flagged loan-months on the full raw 2005Q1 performance file.
At that rate the expected number of consecutive pairs among 367 sampled person-months is 0.15,
so the probability of observing exactly zero, and therefore of observing a maximum spell of
exactly one month, is about 0.86 even if the population is not degenerate at all. The
observation is entirely consistent with the population having multi-month spells throughout
the calm era, and the paper reports the population rate that makes this so, then states the
opposite as a design property. The 8,000-loans-per-quarter cap is what makes the cell this
small, and the manuscript's own Section 3 note concedes the cap "re-weights the within-regime
time composition".

COMPUTATION. On the raw SFLLD monthly performance files, per calendar year from the first year
present to 2013 inclusive, using the manuscript's own state rule (current-period modification
flag only, prior-period value excluded): reconstruct the per-loan sequence of flagged months
and compute the maximum consecutive run length, the full run-length distribution, the number
of loans with a run of at least two, and the share of flagged loan-months that are part of a
run of at least two. Report the same statistics on the sampled panel. Additionally report, for
each year, the sample size of flagged person-months in the panel and the exact binomial
probability of observing zero runs of length two or more in a sample of that size given the
population run rate measured in the same year.

FALSIFICATION CONDITION. Let `R_pop` be the maximum consecutive run length in the raw files
over 1999 to 2013, and `q` the exact probability of observing zero multi-month spells in the
panel's calm-era cell given the population run rate.
- OVERTURNED if `R_pop` >= 3, or if `R_pop` = 2 and `q` >= 0.20, the latter because a
  degeneracy that a sample of this size would have produced one time in five by chance is not
  evidence of a design property.
- WEAKENED if `R_pop` = 2 and `q` < 0.20.
- SURVIVES if `R_pop` = 1 in every calendar year from the first year present through 2013 in
  the RAW files, which is the only result that supports the sentence as written.

CONTROL, CLAIM FALSE, MUST RETURN OVERTURNED. Take the real raw rows and extend the current-
period modification flag forward by two additional months for a random 0.5 per cent of flagged
calm-era loans, seed printed. The maximum run is then 3 by construction. Run A2 unchanged.

CONTROL, CLAIM TRUE, MUST RETURN SURVIVES. Take the real raw rows and, for every loan, retain
only the FIRST flagged month in each maximal run of flagged months before 2014, blanking the
rest. The maximum run is then 1 by construction. Run A2 unchanged.

---

### A3. The paper's only positive result is asserted over eighteen cells and evidenced on ten

CLAIM UNDER ATTACK. Abstract, final constraint and the paper's sole positive finding: "the
high-volume transition from current to early delinquency discriminates at 0.745 to 0.843 for
every family across every regime". Repeated verbatim in Section 5.5 ("in every regime and for
every family, which is the one place where all three agree") and in the Conclusion.

CONFOUND. The claim quantifies over families and over regimes. Table 4 of the shipped `.docx`
reports two of the three families on this transition, the neural row being absent entirely,
and five of the six regimes, the post regime column being absent from the table while the
adjacent text quotes three numbers that can only come from it (0.626, 0.757 and 0.628). The
printed range 0.745 to 0.843 is therefore the minimum and maximum over ten of the eighteen
cells the sentence asserts. The eight unreported cells include the family the paper itself
identifies as behaving differently from the other two on every rare transition. This is the
truncated-dimension signature, and it is load-bearing: this is the only claim in the paper
that says the data support anything.

COMPUTATION. Derive the grid programmatically. Families are enumerated from the pipeline's own
fitted-model container by reflection. Regimes are enumerated from the panel's regime column
plus the held-out in-distribution control. The transition is identified by its (from_state,
to_state) pair looked up from the state coding in the panel schema, not typed as a literal.
For every cell in the full family x regime product compute the AUC of the predicted transition
probability against the realised indicator, on the rows the pipeline itself scores for that
cell, together with n, event count and a bootstrap 95 per cent interval with the bootstrap
seed sequence printed. Print the minimum and the maximum with their winning cuts and the
complete grid. Report which cells the shipped Table 4 omits.
Sweep the event floor over a grid generated from the observed event counts containing at least
three points strictly between 5 and 50, and report whether the claimed range depends on it.

FALSIFICATION CONDITION. Let `m` and `M` be the minimum and maximum AUC over the full derived
grid for this transition.
- OVERTURNED if `m` < 0.720, or if any cell the claim quantifies over cannot be computed from
  the released output, or if `M` > 0.850.
- WEAKENED if 0.720 <= `m` < 0.745, or if `M` lies in (0.843, 0.850].
- SURVIVES if `m` >= 0.745 and `M` <= 0.850 over every cell of the full grid.

CONTROL, CLAIM FALSE, MUST RETURN OVERTURNED. In one and only one cell of the grid, replace
the predicted score by a convex blend of the real score and a uniform random score, the blend
weight found by bisection so that the cell's AUC lands in [0.675, 0.685], which is below the
claimed floor by construction. Run A3 unchanged. It must report `m` from that cell and return
OVERTURNED.

CONTROL, CLAIM TRUE, MUST RETURN SURVIVES. In every cell of the grid, replace the predicted
score by a convex blend of the real score and a uniform random score, the per-cell blend weight
found by bisection so that every cell's AUC lands in [0.760, 0.830], inside the claimed range
by construction. Run A3 unchanged. It must return SURVIVES.

---

### A4. The calibration half of the positive result, on the same truncated grid

CLAIM UNDER ATTACK. Abstract: "with a calibration index that moves by at most 0.0008 for the
boosted family, although by 0.0094 for the linear one". Section 5.5 states all three bounds:
0.0008 boosted, 0.0020 neural, 0.0094 multinomial, and the Conclusion repeats the first and
third. Section 5.4 states "moves by at most 0.0008 in any regime".

CONFOUND. Same truncation as A3, plus an unexplained discrepancy. Table 5 reports this
quantity for the boosted family over four out-of-regime cells: +0.0001, +0.0003, +0.0003 and
-0.0000, a maximum absolute change of 0.0003. The abstract's 0.0008 appears in no table. The
post regime is absent from Table 5 as it is from Table 4, so the most likely reading is that
0.0008 is the omitted column, which would mean the paper reports the four smaller values and
quotes the fifth. `RED-TEAM-VERIFICATION.md` reports a third set of values for the same
quantity, +0.0006 to +0.0015, of which the upper end exceeds the abstract's bound.
Separately, a "maximum change" over a truncated set is bounded below by construction, so this
claim can only move in the direction that hurts the paper when the omitted cells are restored.

COMPUTATION. On the grid derived exactly as in A3, compute for every family x regime cell the
calibration index and its signed difference from the same family's held-out in-distribution
control. Print the full grid, and for each family the maximum absolute difference with its
winning cut. Report the realised per-cell sampling rate of the adaptive Bernoulli scheme
alongside each figure, since the manuscript states it is recorded per cell, and report the
index recomputed on the full cell without subsampling wherever the cell is small enough to
permit it.

FALSIFICATION CONDITION. Let `d_b`, `d_n`, `d_m` be the maximum absolute calibration-index
change for the boosted, neural and multinomial families over the full derived grid.
- OVERTURNED if `d_b` > 0.0016, that is, twice the stated bound, or if `d_m` > 0.0188, or if
  the ordering `d_b` < `d_n` < `d_m` that the family-by-family claim asserts does not hold.
- WEAKENED if `d_b` lies in (0.0008, 0.0016], or `d_m` lies in (0.0094, 0.0188], or if any
  stated bound differs from its recomputed value by more than 0.0002 in either direction.
- SURVIVES if `d_b` <= 0.0008, `d_n` <= 0.0020, `d_m` <= 0.0094 over the full grid and the
  ordering holds.

CONTROL, CLAIM FALSE, MUST RETURN OVERTURNED. In one out-of-regime cell of the boosted
family's grid, multiply the predicted transition probabilities by 1.5 before computing the
index. On a base rate near 0.005 this shifts the index by an amount computable in advance and
far above 0.0016. Run A4 unchanged.

CONTROL, CLAIM TRUE, MUST RETURN SURVIVES. In every out-of-regime cell, replace the predicted
probabilities by the in-control isotonic mapping applied to themselves plus a perturbation
scaled by bisection so that each cell's index change is below 0.0004, inside every stated
bound by construction. Run A4 unchanged.

---

### A5. "Calibration improves out of regime" against a base rate that falls sevenfold

CLAIM UNDER ATTACK. Abstract, fourth constraint: "on the foreclosure transition it improves
out of regime, so the deterioration such designs report is smaller than it appears and
sometimes has the opposite sign". Section 5.4: "on the credit-event transition the change is
negative in every regime, by 0.011 to 0.027: calibration on the transition that matters most
for loss is better out of regime than in it." Repeated in the Conclusion and in Section 6 as
one of the four recommendations.

CONFOUND. The integrated calibration index is an ABSOLUTE-SCALE statistic, a mean of
|isotonic(p) - p|. Its attainable magnitude is bounded by the level of the probabilities in the
cell. On this transition the realised frequency falls from 0.0399 in the calm control to
0.0057 in the pandemic, a factor of seven, and the predicted mean is of the same order. A
smaller absolute index out of regime is therefore close to mechanical and does not establish
that the model's proportional error shrank. On the same cells the ratio of mean predicted to
realised moves from about 0.30 in the calm era to about 3.2 in the pandemic, that is, from
under-prediction by a factor of three to over-prediction by a factor of three, which is a
deterioration on any scale-free reading. The paper's sign reversal may be an artefact of the
metric's units. Two secondary confounds compound it: the modern cells are thin (122, 214 and
73 events by the workspace's own count), and the boosted family's AUC on this cell is 0.491 to
0.498, so under the paper's own Section 5.3 rule this index describes the drift of a
near-constant.

COMPUTATION. For the serious-to-credit-event transition, for every family x regime cell in the
derived grid: report the index as printed; and beside it four scale-free companions computed on
identical rows, namely the index divided by the cell's realised frequency, the calibration
slope and intercept from a logistic recalibration of the realised indicator on the logit of the
predicted probability, the mean absolute log ratio of predicted to realised within predicted-
probability quantile bins, and the ratio of mean predicted to realised. Report bootstrap
intervals with the seed sequence printed. Report the same five statistics for at least two
other transitions whose base rate also falls out of regime and at least two whose base rate
rises, the transitions selected programmatically by the sign of their realised-frequency change
rather than chosen.

FALSIFICATION CONDITION. Let `s_ctrl` and `s_reg` be the scale-free statistic, taken as the
absolute deviation of the predicted-to-realised ratio from 1 on the log scale, in the
in-distribution control and in each out-of-regime cell.
- OVERTURNED if `s_reg` > `s_ctrl` in at least three of the out-of-regime cells for the
  boosted family, that is, if the scale-free reading deteriorates where the printed index
  improves.
- WEAKENED if `s_reg` > `s_ctrl` in one or two out-of-regime cells, or if the rank correlation
  across all transitions between the change in the printed index and the change in the cell's
  realised frequency exceeds 0.7 in absolute value, which would show the printed statistic is
  tracking the base rate rather than calibration.
- SURVIVES if `s_reg` <= `s_ctrl` in every out-of-regime cell and that rank correlation is
  below 0.7 in absolute value.

CONTROL, CLAIM FALSE, MUST RETURN OVERTURNED. Synthetic cell pair built from the real
covariates: a control cell with base rate 0.04 and predictions miscalibrated by a factor of
1.3, and an out-of-regime cell with base rate 0.006 and predictions miscalibrated by a factor
of 4.0. Absolute index falls while proportional calibration worsens, so "calibration improves"
is false by construction. Run A5 unchanged.

CONTROL, CLAIM TRUE, MUST RETURN SURVIVES. Same generator, same two base rates, but the
out-of-regime cell miscalibrated by a factor of 1.1 against the control's 1.3, so calibration
genuinely improves on both scales. Run A5 unchanged.

---

### A6. "On identical rows with an identical design matrix": is the three-family spread a fact or a bookkeeping difference?

CLAIM UNDER ATTACK. Abstract, third constraint: "on identical rows with an identical design
matrix, the transition into a credit event yields an area under the curve of 0.491 to 0.498
for a gradient-boosted hazard, 0.573 to 0.626 for a multinomial hazard and 0.627 to 0.757 for
a neural hazard, so a single-model study can conclude that the data carry no signal where they
carry a usable amount." The Table 4 caption asserts the row identity, Section 5.3 draws the
0.26 spread from it, and this constraint is the one the paper says it "would most emphasise to
practitioners". It is also the claim that overturned the previous draft, so it has already
changed the paper once.

CONFOUND. Three.

First, the row-identity assertion is not evidenced anywhere. The calibration statistics are
computed on an adaptive Bernoulli subsample of each cell whose realised rate the manuscript
says is recorded per cell. If each family's AUC is computed on its own draw, the families are
not evaluated on identical rows and the spread is partly a sampling difference. Nothing in the
workspace demonstrates a shared index set.

Second, the three ranges do not share a support. The boosted range is quoted over five
regimes, the multinomial and neural ranges over six, in a single sentence of the abstract. The
headline spread of 0.26 is the neural post-regime maximum minus a boosted minimum drawn from
the five-regime table.

Third, the neural family is disclosed in `RESULTS.md` as capped at 40 iterations and not
converged, and as prior-corrected at prediction time. A prior correction is monotone and
cannot change an AUC, so if the neural AUC differs depending on whether the correction is
applied, the score being ranked is not the score being described.

COMPUTATION. For the serious-to-credit-event and serious-to-forbearance transitions, for every
family x regime cell in the derived grid:
(a) emit the sorted evaluation row index used for each family and report, for each regime, the
    size of the pairwise intersection as a fraction of the smaller set, and the realised
    subsampling rate;
(b) recompute all three families' AUCs on the explicit intersection of the three index sets;
(c) recompute the neural AUC before and after the prior correction and report the difference;
(d) LABEL-PERMUTATION NULL: permute the realised indicator within each cell B times, B at
    least 200 with the seed sequence printed, and report each family's AUC null distribution
    and the observed value's percentile;
(e) recompute the full grid at event floors swept over a derived grid with at least three
    points strictly between 5 and 50, and report which cells enter or leave.

FALSIFICATION CONDITION.
- OVERTURNED if the pairwise index-set intersection is below 0.99 of the smaller set in any
  cell, since the abstract's "identical rows" is then false; OR if, on the explicit
  intersection, the neural AUC falls below 0.560 in every regime, since the estimator-
  dependence claim then rests on a row-set difference; OR if the neural observed AUC sits
  below the 95th percentile of its own permutation null in any regime; OR if the prior
  correction changes the neural AUC by more than 0.001.
- WEAKENED if the intersection lies in [0.99, 1.00) in any cell, or if the neural AUC on the
  intersection falls by more than 0.030 from its printed value, or if any of the three printed
  ranges changes by more than 0.010 once all six regimes are used for all three families.
- SURVIVES if every intersection is exactly 1.00, the neural AUC on the intersection is within
  0.010 of its printed value and above the 95th percentile of its permutation null in every
  regime, the prior correction moves it by at most 0.001, and the three ranges recomputed on a
  common six-regime support are each within 0.010 of the abstract's figures.

CONTROL, CLAIM FALSE, MUST RETURN OVERTURNED. Evaluate the neural family on the highest-loan-
age fifth of each cell and the boosted family on the lowest-loan-age fifth, so the row sets
differ by construction. The index-identity leg must fire. Separately, permute the realised
indicator in one cell for all three families, so no family has signal by construction; the
permutation leg must fire.

CONTROL, CLAIM TRUE, MUST RETURN SURVIVES. Evaluate all three families on one explicit shared
index array, and replace each family's score by a synthetic score constructed from the realised
indicator plus Gaussian noise, the noise scale found by bisection so that the three families'
AUCs land at 0.495, 0.600 and 0.700 by construction on identical rows. A6 must return SURVIVES
and must recover the three target AUCs to within 0.010.

---

## Part 3. Claims recorded as UNTESTABLE on this data

Registered as untestable rather than given a decorative attack. Protocol v2 requires these to
be reported as limitations, not as findings.

- U1. "The pre-2014 degeneracy is a property of the field design rather than of borrower
  behaviour" (Section 5.2 and the abstract's "rather than of borrower behaviour"). The
  mechanical half is testable and is A2. The behavioural half is not: a dataset that does not
  record servicer forbearance durations before 2014 cannot be used to establish what those
  durations were, in either direction. The paper should assert the mechanism and decline the
  counterfactual rather than asserting the negative.
- U2. "Servicers operated forbearance and repayment plans throughout the financial crisis"
  (Section 5.1). This is the load-bearing premise that converts a zero count into an
  instrument artefact rather than an absence of the phenomenon, and nothing in this workspace
  establishes it. It needs an external source, not a computation, and the manuscript gives
  none. Without it the whole of constraint 1 rests on an uncited assertion.
- U3. "These properties apply to any multistate model estimated on this panel across this
  window", and the four specific bites on the named neighbouring designs in Section 2. Not
  testable without those authors' code, samples and windows. It is an argument, and the paper
  presents it as one, but it is not evidence.
- U4. Any population-level reading of the level statistics. The panel equalises origination
  quarters at 8,000 loans against acquisition volumes differing by an order of magnitude, and
  the manuscript declines population claims in Sections 3 and 5.7, which is the correct
  handling. Note that A1 and A2 are unaffected by this because zero is zero under any
  reweighting and A2 works on the raw files.

---

## Part 4. Order of execution

A1 and A2 first: they attack the two constraints the abstract leads with, they need no model,
and either can change the paper on its own. A3 next, because it decides whether the paper's
only positive result is supported over the range it is asserted on, and it is the claim the
protocol brief flags as deserving the hardest look. A4 follows immediately, on the same
derived grid. A6 decides the constraint the paper says it would most emphasise, and A5 decides
the constraint whose sign reversal is the most surprising thing in the abstract.

Every attack is inadmissible until both of its controls have been run with the attack code
unchanged and have returned OVERTURNED and SURVIVES respectively. An attack that fails either
gate is deleted from this register by amendment, with its reason, and its claim is recorded as
UNTESTED. An attack that cannot be run because the licensed download is absent returns
BLOCKED, and its claim is likewise recorded as UNTESTED.

Independently of all six, and before any of them, the ADJUDICATOR should note that D9 is
already established without computation: the workspace's declared single source of truth still
carries the retired headline verbatim, including a sentence that `RED-TEAM-VERIFICATION.md`
records as false. Protocol v2's repository-wide withdrawal sweep has not been run on this
paper.
