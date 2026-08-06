# UK-38 attack register, protocol v2

ADVERSARY register under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`, section 2 in
particular. Registered 2026-08-06. Append-only after this line: amendments go at
the foot with a date and a reason, and never overwrite what is above.

Paper: UK-38, backtesting the ESRB residential real estate acts against the
2021Q4 to 2025Q2 distress record. Target ladder: Journal of Financial Stability,
then Journal of Banking and Finance.

---

## 0. Blindness declaration

Read to write this register: `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`,
`00-strategy/WAVE3-VERIFICATION-FINDING.md`, `SPEC.md`, `STAGE0.md`,
`RESULTS.md`, `data/raw/MANIFEST.md`, `references/VERIFICATION.md`,
`manuscript/MANUSCRIPT.md`, and the file listing of the workspace. The UK-37
register `attacks/ATTACK-REGISTER-MEASUREMENT.md` was read for the two-control
admissibility form only.

Not opened: `code/` in any part, including `04_attack.py`, `03_headline.py`,
`05_support.py`, `02_panel.py`, `01_g1_data.py`, `00_stage0.py` and
`g2_common.py`; `results/` in any part, including every `.json` and both run
logs; `data/processed/` in any part.

Disclosure. `manuscript/MANUSCRIPT.md` was in neither the permitted nor the
forbidden list in the commissioning instruction. It was read, because the claim
set to be pruned is enumerated from it and from nowhere else, and because it
carries no information beyond `RESULTS.md`, which was permitted. Nothing was
computed. No number in this register is derived from data; every number quoted
from the existing record is quoted as a target or a threshold anchor, never as
a result.

---

## 1. Task one: the four attacks that could not fail

The wave-3 verifier recorded 131 claims, 5 material failures and 4 attacks
structurally incapable of failing. Reconstructed from `SPEC.md`, `RESULTS.md`
and `manuscript/MANUSCRIPT.md`, they are these, and the mechanism differs in
each case.

### U1. Claim substitution. The attacks were run against a claim the paper then
abandoned, and the claim it kept has no attack at all.

Attack 1 (selection on the boom) and attack 2 (mean reversion from starting
levels) were registered in `SPEC.md` against the positive claim that warned
countries deteriorated more. Both returned OVERTURNED. The paper then adopted
the opposite proposition, that the conditioned contrast is zero, as its
headline, and reported those same two attacks as support for it. Against the
null the two attacks cannot fail, because their entire action is to add
conditioners that absorb the contrast, and absorbing the contrast moves the
estimate towards zero, which is the null's own direction. Every row of Table 2
below S0 is therefore a row the surviving claim wins by construction. No
computation anywhere in the record has an output configuration that would have
returned OVERTURNED against the null. This is the deepest of the four defects,
because it is invisible: the attacks really did fail a claim, just not the one
the paper makes.

### U2. Algebraic identity. The informativeness of the null is an identity in
the fitted standard error, not a test.

The claim that the null is informative is adjudicated by MDE = 2.802 x
se(beta_hat) against a dispersion benchmark. Both sides come from the same 24
observations and the same regression, and the numerator is a POST-conditioning
standard error while the denominator, 1.117 pp, is the UNCONDITIONAL
cross-country dispersion. Section 5.1 of the manuscript states the mechanism
against itself: conditioning "improves precision at the same time as it
destroys the point estimate: the confounders were absorbing a great deal of
outcome variance". Any conditioner set with meaningful explanatory power
shrinks the numerator while the denominator is held fixed, so the comparison
returns "informative" for arithmetic reasons. There is no data configuration in
which a well-conditioned specification is declared uninformative. The
comparison is an identity dressed as a power check.

### U3. Hand-written candidate list, plus a verdict written as narrative.

The least-favourable-cut rule is run over a candidate space written out in
prose: six named specifications S0, S1, S2, S2b, S3 and S4, crossed with three
named samples (full, drop-thin, euro area) and two scales. Protocol v2 forbids
this exactly: candidate sets are derived from the dimensions the pipeline
varies, not listed. The second half of the defect is worse. "Least favourable"
was defined as the highest permutation p, which is least favourable to the
ABANDONED positive claim and most favourable to the retained null, so the rule
as run can only ever confirm the claim on the table. When the record does turn
the rule around, at rank-scale p 0.003 to 0.008, the verdict is delivered in
words, "unstable", "flagged, not claimed", rather than against a registered
number. A judgement step sits precisely where the protocol requires a
mechanical comparison.

### U4. A substitution test with no demonstrated sensitivity, whose null result
is read as agreement.

`SPEC.md` attack (ii) required the differential to survive substituting EU-SILC
arrears for the banking outcome, "two independent measurement systems agreeing
is the robustness claim". The arrears system shows no contrast at any
specification, unconditionally included (p 0.305 to 0.596 across the whole
table). It therefore returns the same output whatever the banking leg does.
While the headline was positive, that output would have overturned it; once the
headline became a null, the identical output was recorded as corroboration,
"both measurement systems agree the conditioned contrast is indistinguishable
from zero". One computed result, two opposite claims supported. No positive
control anywhere establishes that the arrears leg can detect a contrast that is
present, and its conditioned MDE of 0.826 pp is never compared with any
arrears-side dispersion.

Honourable mention, not counted in the four. The S3 jackknife is presented as a
stability check and adjudicated by comparing its range against the MDE. Since
MDE is 2.802 times the same fitted standard error, and leave-one-out deviations
in an n of 24 ordinary least squares fit are of a smaller order, the check
passes for arithmetic reasons on any dataset without a catastrophic outlier.

### The generative defect

All four share one root, and it is the one the wave-3 finding names. One
process owned the result and the attack, and when the attack succeeded, the
same process rewrote the claim to be the thing the attack had produced, then
re-presented the attack as evidence for the new claim. Pre-specification cannot
catch this, because the attack really was written first. The two-sided control
catches it: a control built so that the SURVIVING claim is false would have
returned SURVIVES on all four, which is the signature of an attack that cannot
fail.

---

## 2. Task two: the pruned claim set

131 claims down to 8. A claim is kept only if it is load-bearing for the
paper's argument AND can be given an attack with a numeric falsification
condition and two controls. Everything else is dropped now, when dropping is
free.

### Kept, C1 to C8

- **C1 Register.** The ESRB residential real estate register comprises 26
  country-specific acts across three cohorts, defining a warned set of 18
  countries and an unwarned EEA and UK control set of 13, with every act
  adopted before the 2022 tightening.
- **C2 Composition.** The warned set separates from controls on household
  leverage (debt to GDP change and level, 2015 to 2021) and does not separate
  on house price growth over the same window.
- **C3 Milder realised shock.** The warned group received a weaker subsequent
  house price path and a smaller experienced increase in the outstanding
  mortgage rate than controls, so the raw contrast cannot be attributed to a
  harsher shock.
- **C4 Unconditional contrast, and its absence in the second system.** On a
  constant-composition bank panel the warned countries' defaulted share moved
  about 1 pp worse than controls over 2021Q4 to 2025Q2, and no contrast of that
  size appears in the independent arrears system.
- **C5 Conditioned null, magnitude scale.** Conditional on the pre-warning boom
  and on the 2021Q4 starting defaulted share, the warned coefficient is
  indistinguishable from zero on the magnitude scale, and this does not depend
  on the choice of conditioner subset.
- **C6 Detectability.** The conditioned design recovers an injected
  warned-country effect at the size the paper claims to exclude, so the null is
  a bound and not an absence of power.
- **C7 Horse race, restricted.** Among the ESRB scoreboard indicator families
  present in the panel, household debt to GDP change 2015 to 2021 is the only
  one whose association with realised deterioration survives conditioning on
  the starting level and a multiplicity correction; house price growth over the
  same window has none.
- **C8 Vintage.** The conditioning result is not an artefact of using
  current-vintage indicator series in place of the as-of-adoption values.

### Dropped before testing, with the reason

- **The informativeness claim in its MDE form.** Dropped as constructed (see
  U2). It returns as C6 in a form that can fail, and the abstract must quote
  the simulated power point, not 2.802 x se.
- **The rank-scale ordering residual as a claim.** Currently "flagged, not
  claimed", which is a claim wearing a hedge. Dropped as a finding and promoted
  to a falsification route inside A5, where it carries a threshold.
- **Finding 7, the self-defeating-prophecy bound, in full.** Adoption of a
  borrower-based measure is endogenous to national risk by the paper's own
  argument, the comparison runs on 11 against 7 countries, and no computation
  exists whose output would refute the bound. Untestable confound. Per protocol
  section 2 this is reported as an honest limitation, one paragraph, with the
  descriptive medians shown and no claim attached.
- **Finding 6, the binary contingency designs, in full.** The paper already
  states that no claim rests on them and that their MDEs of 0.46 and 0.34 make
  them uninformative. Remove from the claim set entirely; one sentence recording
  the arm as uninformative is sufficient and is not a claim.
- **Finding 4, the warning-intensity dose-response design.** Its own minimum
  detectable Spearman correlation, 0.61, exceeds the observed 0.544, so it is
  underpowered by the paper's own stated criterion before any attack is run.
  One sentence, no claim.
- **All four "defensible as first" novelty claims** and the narrower "first
  confrontation of a macroprudential authority's issued legal acts". A
  literature scan has no falsification condition expressible as a number on
  this data. State the position without the word first, or state it and accept
  that it is unattacked and label it so.
- **The Berger, Davies and Flannery transfer as a general proposition** that
  official assessments add no incremental content. Out of scope of what 24
  countries and one episode can establish. Retain only as a positioning
  reference; the substantive statement is C5, scoped to this window, this
  outcome and this magnitude scale.
- **The comparison against Rose and Spiegel and Frankel and Saravelos** framed
  as "their null is unrejected, ours is bounded". That is a claim about other
  papers' power, not about this data. Drop.
- **The three implications for macroprudential practice** in section 6.7.
  Opinion. Keep the prose, remove it from the claim set, and mark it as not
  evidenced by anything in section 5.
- **The BIS debt service ratio row (n 11 to 12) and the outstanding mortgage
  rate row (n 15 to 18) as horse-race findings.** Below the panel's own
  coverage floor. Appendix table, no claim.
- **The starting-level strata in Appendix B as an estimation result.** The high
  stratum contains one warned country. Keep as a visualisation, drop any
  numerical claim resting on it.

---

## 3. Admissibility gate applying to every attack below

Protocol v2 section 2 requires one control on which the claim is false and the
attack returns OVERTURNED. On this workspace's own record that is insufficient:
all four unfailable attacks in section 1 would have passed a one-sided control,
and three of them would have passed it while being incapable of returning
OVERTURNED against the claim actually made.

**Every attack here carries two controls and is inadmissible until both return
as registered.**

- **CONTROL-FALSE.** A construction in which the claim is false. The attack
  must return OVERTURNED.
- **CONTROL-TRUE.** A construction in which the claim is true. The attack must
  return SURVIVES.

Both run through the same code path as the real application, with no parameter
changed. Both verdicts are printed beside the real verdict in the results
object, as `control_false_verdict` and `control_true_verdict`, with a boolean
`attack_admissible` true only when the first is OVERTURNED and the second is
SURVIVES. An attack returning the same verdict on both controls is deleted and
its claim is reported as untestable. Neither control may be repaired by moving
a falsification threshold; the thresholds in this file are fixed.

Seeds. SEED = 0 for every construction. Where a control involves random draws
the control verdict is the modal verdict over seeds 0 to 20 inclusive, and the
per-seed verdicts are printed.

Candidate sets. Wherever an attack below says DERIVED, the ANALYST enumerates
the space programmatically from the columns or parameters the pipeline actually
carries, prints the enumerated list, its length and the winning cell beside
every reported number, and does not write the list out by hand. If the
implementation carries a dimension this register does not name, that dimension
enters the space too and the register is amended in the open.

Ladder. SURVIVES, WEAKENED or OVERTURNED, read mechanically off the registered
number by the ADJUDICATOR. No judgement about whether the finding is really
fine is admissible at that step.

---

## 4. The attacks

### A1, attacking C1 (register)

**Confound.** The register may have been parsed with a hand-written country
list or a hand-set date filter, so 26 acts and 18 warned countries could be a
property of the parser rather than of the ESRB's publication record. Hand-listed
candidate sets are this programme's most frequent defect.

**Computation.** Independently of `code/`, from the archived snapshots
`data/raw/esrb/warnings_index.html` and `recommendations_index.html` (sha256 in
`data/raw/MANIFEST.md`, verified before parsing): enumerate every act identifier
matching the pattern `ESRB/[0-9]{4}/[0-9]{1,2}` in both files with its linked
title text and its `isoDate` attribute. Classify an act as residential real
estate by a case-insensitive text rule on the title text alone (match on
"residential real estate"), never by a country list. Extract the country by
matching the title against a 31-name EEA and UK country-name list generated
from a standard ISO 3166 code table, not typed out. Report the act count, the
unique warned-country set, the control set as the complement of the same 31-name
universe, each act's adoption year from `isoDate`, and the symmetric set
difference against the register the pipeline uses.

**Falsification condition.** OVERTURNED if the independently derived act count
is not exactly 26, or if the derived warned set differs from the pipeline's by
one or more countries, or if any act's adoption year differs. WEAKENED if counts
and countries agree but one or more publication dates differ. Zero discrepancies
tolerated.

**CONTROL-FALSE.** Run the extractor on a corrupted copy of
`warnings_index.html` in which two 2016 warning entries are deleted and one
non-residential warning already present in the file has its title string
rewritten to contain "residential real estate". Must return OVERTURNED.

**CONTROL-TRUE.** Run the extractor on the untouched snapshots and compare its
output against itself, an identity round trip through the same comparison code.
Must return SURVIVES. Failure here means the comparison code is broken.

### A2, attacking C2 (composition)

**Confound.** The contrast between the price row (p 0.521) and the leverage row
(p 0.009) may be manufactured by three things: the two rows run on different
samples (17 and 12 against 16 and 13); household debt for GB and NO is filled
from a BIS series on a different construction from the Eurostat scoreboard
series; and eight indicators were tested with no multiplicity control.

**Computation.** (i) Recompute both exact Mann-Whitney tests on the common
sample of countries carrying both a 2015 to 2021 HPI growth value and a 2015 to
2021 household debt to GDP change value, reporting n. (ii) Recompute the
leverage test dropping GB and NO entirely. (iii) Apply Holm-Bonferroni across
the DERIVED indicator set: every numeric column of the analysis panel that is
not the outcome, not the warned indicator, and whose measurement date is on or
before the last adoption date 2021-12-02. Print the enumerated list and its
length beside every number.

**Falsification condition.** OVERTURNED if, on the common sample, the
Holm-adjusted p for household debt to GDP change 2015 to 2021 exceeds 0.05, or
if the raw p for HPI growth 2015 to 2021 falls below 0.05, or if dropping GB and
NO moves the leverage raw p above 0.05. WEAKENED if the Holm-adjusted leverage p
lies in [0.05, 0.10], or if the drop-GB-NO p lies in [0.05, 0.10].

**CONTROL-FALSE.** Synthetic panel, same 31 countries and same warned labels.
Household debt to GDP change drawn i.i.d. from one normal with the pooled
realised mean and standard deviation, so warned and control distributions are
identical and the leverage half of the claim is false; HPI growth given a +20 pp
warned shift, so the price half is false in the opposite direction. Must return
OVERTURNED. Modal verdict over seeds 0 to 20.

**CONTROL-TRUE.** Same synthetic panel with household debt to GDP change given a
+5.5 pp warned shift, the realised median gap, and HPI growth drawn identically
in both groups. Must return SURVIVES. Modal verdict over seeds 0 to 20.

### A3, attacking C3 (milder realised shock)

**Confound.** Currency-regime composition. Most warned countries share the euro
or a euro peg, so a pooled "milder shock" may be a monetary-regime artefact
rather than a property of the warned set; and the outstanding mortgage rate row
runs on 8 warned against 10 controls, with countries starting from a higher
outstanding rate having less room to rise.

**Computation.** (i) Recompute the 2021 to 2024 HPI path contrast separately
within euro area members and within non-euro members, each with an exact
Mann-Whitney p and a Hodges-Lehmann shift with its distribution-free 95 per cent
interval. (ii) Recompute the outstanding-mortgage-rate contrast conditioning on
the December 2021 LEVEL of the outstanding rate, rank-scale Freedman-Lane,
100,000 draws, SEED 0. (iii) Recompute the HPI path in logs to remove base
effects.

**Falsification condition.** OVERTURNED if the warned-minus-control
Hodges-Lehmann shift in the 2021 to 2024 HPI path changes sign in either the
euro-only or the non-euro-only subsample, or if the level-conditioned
mortgage-rate contrast has permutation p above 0.10 AND its point estimate falls
below 0.98 pp, half the unconditional 1.96 pp gap. WEAKENED if the sign holds in
both subsamples but either subsample p exceeds 0.10.

**CONTROL-FALSE.** Synthetic panel in which the HPI path and the outstanding
rate change are drawn identically for warned and control countries within each
currency regime, and a +15 pp path advantage is assigned to euro area members
regardless of warned status, so the pooled contrast is purely compositional and
the claim is false. Must return OVERTURNED. Modal over seeds 0 to 20.

**CONTROL-TRUE.** Synthetic panel in which warned countries carry a -14.1 pp HPI
path shift and a -1.96 pp outstanding-rate shift within BOTH currency regimes,
so the claim is true and not compositional. Must return SURVIVES. Modal over
seeds 0 to 20.

### A4, attacking C4 (unconditional contrast, and its absence in arrears)

**Confound.** Bank sample recomposition, named in `SPEC.md` and never tested.
The 2021Q4 and 2025Q2 country cells aggregate DIFFERENT sets of reporting banks
across transparency-exercise vintages; a country's defaulted share can move
purely because the bank composition of its counterparty-country cell changed,
and CRR3 exposure-class relabelling in TE2025 can move exposures into or out of
class 406. This is the single largest untested threat to the primary outcome.

**Computation.** Rebuild the country outcome on a BALANCED bank panel: per
counterparty country, retain only banks reporting a non-missing class 406
original exposure at BOTH 2021Q4 and 2025Q2, and recompute the defaulted-share
change on that constant-composition aggregate. Report per country the retained
bank count and the retained fraction of 2021Q4 exposure mass. Recompute the
unconditional warned-minus-control mean difference, its label-permutation p at
100,000 draws SEED 0, and the Hodges-Lehmann shift, on all balanced countries
and separately on those retaining at least 80 per cent of 2021Q4 mass. In the
same run, recompute the arrears-side unconditional contrast restricted to the
same country set as the banking leg, with the same permutation machinery.

**Falsification condition.** OVERTURNED if the balanced-panel unconditional mean
difference falls below +0.50 pp, or its label-permutation p rises above 0.10, or
fewer than 15 countries survive the balanced panel at 80 per cent mass
retention, or the arrears-side unconditional contrast on the matched country set
attains permutation p below 0.05 (which would falsify the second half of the
claim). WEAKENED if the balanced difference lies in [0.50, 0.75] pp, or its p
lies in [0.05, 0.10].

**CONTROL-FALSE, banking half.** Synthetic two-vintage bank-level panel, 24
countries, in which every bank's true defaulted share is unchanged between dates
and identical across warned and control countries, but in warned countries a set
of low-default banks exits between vintages, calibrated so the UNBALANCED
aggregate shows a spurious warned-only rise of about +1 pp while the balanced
aggregate shows zero. Must return OVERTURNED. Modal over seeds 0 to 20.

**CONTROL-FALSE, arrears half.** The same synthetic panel with the arrears
series given a +1.0 pp warned shift, so "absent in the second system" is false.
Must return OVERTURNED.

**CONTROL-TRUE.** The banking synthetic panel with the same bank exits, plus a
true +1.0 pp rise in warned banks' defaulted share that is present in the
balanced subset as well, and arrears drawn identically in both groups. Must
return SURVIVES. Modal over seeds 0 to 20.

### A5, attacking C5 (conditioned null on the magnitude scale)

**Confound, two of them.** First, over-conditioning: the 2021Q4 starting
defaulted share post-dates the 2016 and 2019 acts, so for those two cohorts it
is partly a post-treatment variable, and conditioning on it can absorb the very
signal the design is testing. Second, specification dependence: the six reported
specifications are hand-written, so a null may be a property of the list rather
than of the data.

**Computation.** (i) DERIVED specification curve. Enumerate the conditioner
candidate set programmatically from the analysis panel: every numeric column
that is not the outcome, not the warned indicator, and whose measurement date is
on or before 2021-12-31. Print the list and its length K. Fit the estimating
equation for every subset of size 0 to 3 of that set, dropping any specification
whose estimation sample falls below 20 countries, and report the number of
specifications fitted. For each, record beta_warned, its standard error, and the
Freedman-Lane permutation p at 20,000 draws SEED 0, re-run at 100,000 draws for
the ten most extreme. Report the share of fitted specifications with
beta_warned above +0.58 pp and p below 0.05, on levels and separately on ranks.
(ii) POST-TREATMENT restriction. Refit S3 twice: once replacing the 2021Q4
starting share with the earliest starting share the panel carries, 2020Q1; and
once on a 2021-cohort-only warned definition, warned equal to one for BG, HR,
HU, LI, SK, AT and DE, with the 2016 and 2019 recipients DROPPED from the
sample rather than recoded as controls, so the conditioner genuinely pre-dates
the act.

**Falsification condition.** OVERTURNED if more than 10 per cent of the derived
level-scale curve returns beta_warned above +0.58 pp with p below 0.05, or if
either post-treatment refit returns beta_warned above +0.58 pp with p below
0.05. WEAKENED if 5 to 10 per cent of the level-scale curve clears that bar, or
if either refit returns beta_warned above +0.58 pp with p in [0.05, 0.10], or if
more than 10 per cent of the RANK-scale curve returns p below 0.05, in which
case the rank residual is a headline qualifier and is stated in the abstract,
not in a discussion subsection.

**CONTROL-FALSE.** Add +1.00 pp to the observed outcome of every warned country
in the real panel, conditioners untouched. The claim is then false by
construction at a magnitude above the MDE. Must return OVERTURNED.

**CONTROL-TRUE.** Replace the observed outcome with the fitted values of the S3
conditioner regression plus residuals permuted across countries at SEED 0, so
the conditioners keep their real association with the outcome and the warned
effect is exactly zero. Must return SURVIVES. Modal over seeds 0 to 20.

### A6, attacking C6 (detectability)

**Confound.** The reported MDE is an algebraic function of the fitted standard
error and is not evidence that anything can be detected. The design may fail to
recover a real effect because of near-collinearity between the warned indicator
and the conditioner set, because of the Freedman-Lane scheme at n of 24, or
because the permutation test is not size-correct at this sample size. This
attack exists because the identity in U2 must be replaced by something that can
fail.

**Computation.** Injection-recovery simulation. For each effect size d in
{0.00, 0.25, 0.50, 0.58, 0.75, 1.00, 1.50} pp, and for each of 1,000
replications at SEED 0: take the real panel, form a synthetic outcome as the S3
fitted values plus residuals permuted across countries, add d to the outcome of
every warned country, fit S3, and test with Freedman-Lane at 2,000 draws. Record
the empirical rejection rate at each d, on levels and on ranks. Define d80 as
the smallest grid value at which the level-scale rejection rate reaches 0.80.
The reported number that replaces the algebraic MDE in the abstract is d80,
together with the level-scale rejection rate at d equal to 0.58.

**Falsification condition.** OVERTURNED if the level-scale rejection rate at
d equal to 0.58 pp falls below 0.70, or if the rejection rate at d equal to 0.00
exceeds 0.075, since a test that is not size-correct makes the null
uninterpretable. WEAKENED if the rate at 0.58 lies in [0.70, 0.80).

**CONTROL-FALSE.** Run the identical simulation with the warned indicator
replaced by an indicator constructed to be near-collinear with the conditioner
set, equal to one when the country's 2021Q4 starting defaulted share is below
its sample median. Power against that indicator is genuinely absent, so the
claim is false. Must return OVERTURNED.

**CONTROL-TRUE.** Run the identical simulation on a synthetic panel of 240
countries built by replicating each real country ten times with independent
residual draws, where power at 0.58 pp is far above 0.80 by construction. Must
return SURVIVES.

### A7, attacking C7 (horse race, restricted)

**Confound.** Multiplicity across nine indicator rows and two outcome systems,
and mean reversion: the starting-level correlate dominates every column at rho
-0.85, so the leverage indicator may be carrying the starting level rather than
independent content.

**Computation.** (i) DERIVE the indicator set exactly as in A2 and print it.
(ii) For every derived indicator compute the Spearman correlation with the
banking outcome change and the rank-scale Freedman-Lane permutation p
CONDITIONED on the 2021Q4 starting share, 100,000 draws SEED 0. (iii) Apply
Holm-Bonferroni across the derived set. (iv) Repeat on the arrears outcome and
report both.

**Falsification condition.** OVERTURNED if the Holm-adjusted conditioned p for
household debt to GDP change 2015 to 2021 exceeds 0.05, or if any other
indicator belonging to an ESRB scoreboard family (price growth, price valuation,
lending-standard or rate-fixation proxies present in the panel) attains a
Holm-adjusted conditioned p below 0.05 with the same sign, since the claim is
that leverage is the only one. WEAKENED if the Holm-adjusted leverage p lies in
[0.05, 0.10], or if the unadjusted conditioned p is below 0.05 while the
adjusted one is not.

**CONTROL-FALSE.** Synthetic outcome generated as a function of HPI growth 2015
to 2021 alone, scaled to produce Spearman rho +0.53 against that indicator, and
independent of household debt to GDP change. Must return OVERTURNED. Modal over
seeds 0 to 20.

**CONTROL-TRUE.** Synthetic outcome generated as a function of household debt to
GDP change alone at the same rho +0.53, independent of every other derived
indicator. Must return SURVIVES. Modal over seeds 0 to 20.

### A8, attacking C8 (vintage)

**Confound.** Hindsight leakage. The conditioners are current-vintage Eurostat
and BIS series, revised after the acts were issued. If revisions are material,
the conditioning set is not the information set the acts were built on, and the
claim that the acts added nothing beyond their inputs is measured against a
scoreboard that did not exist at adoption.

**Computation.** Extract from the archived `data/raw/esrb/rd_20211209_annex2.pdf`
and `rd_20211209_dashboard.pdf` (sha256 verified against the manifest first) the
country-level household debt to GDP and residential property price growth values
as published at that vintage. For every estimation country recovered, report the
absolute difference against the current-vintage panel value, the recovered
count, the median and maximum absolute revision, and the Spearman rank
correlation between vintage and current values per conditioner. Refit S3 with
vintage values substituted wherever recovered, current values retained
elsewhere, and report beta_warned with a 100,000-draw Freedman-Lane p.

**Falsification condition.** OVERTURNED if the vintage-substituted S3
beta_warned exceeds +0.58 pp with permutation p below 0.05, or if the
vintage-to-current rank correlation falls below 0.90 for either conditioner.
WEAKENED if that rank correlation lies in [0.90, 0.95], or if the
vintage-substituted beta lies in [0.30, 0.58] pp.

**Not-implementable escape, registered in advance.** If fewer than 18 of the 24
estimation countries can be recovered for BOTH conditioners from the archived
PDFs, the attack is recorded as not implementable, claim C8 is DROPPED, and the
manuscript reports vintage leakage as an untestable limitation with the
recovered count stated. No partial-coverage version is admissible: a
hand-selected subset of recovered countries is exactly the defect this protocol
bans.

**CONTROL-FALSE.** Substitute for the vintage values a constructed set formed by
perturbing each current value so that the rank correlation with current values
is 0.70 and warned countries are shifted by -8 pp on household debt to GDP. Must
return OVERTURNED.

**CONTROL-TRUE.** Substitute the current values themselves as the vintage
values, an identity substitution. Must return SURVIVES.

---

## 5. Standing instructions to the ANALYST and the ADJUDICATOR

- The ANALYST implements and runs A1 to A8 exactly as written, and may not alter
  any falsification condition. If an attack cannot be implemented as written,
  the ANALYST records why and returns here for an appended amendment in the open.
- No attack result is admissible until `attack_admissible` is true for it. An
  attack failing its controls is deleted and its claim reported as untestable.
- Every DERIVED set prints its enumeration, its length and the winning cell
  beside every reported number.
- Withdrawal is repository-wide. When a claim is dropped, a script greps the
  whole workspace for its distinctive numbers and phrases and reports every
  surviving instance, including in `manuscript/`, `RESULTS.md` and the abstract.
  The dropped items in section 2 are the first target: the MDE-as-informativeness
  sentence, the four first-ness claims, Finding 6 and Finding 7 language, and the
  "flagged, not claimed" rank-residual formulation all survive verbatim in the
  current manuscript and must be swept.
- Every statistic named in Methods carries the script and the line that computes
  it, and a mechanical check confirms description and computation agree on scale,
  estimator and window.
- If C5 or C6 falls, the paper does not exist in its present form. That is an
  admissible outcome. C1 to C4 and C7 would still constitute a shorter
  measurement paper about what the warned set was selected on, aimed one rung
  down the ladder, and that is the fallback the DESIGNER should hold ready.

---

## 6. Amendments

None at registration. Append below this line with date and reason.

---

## Amendment 1, 2026-08-06. Second ADVERSARY, independent audit of this register.

**Why this exists.** A second ADVERSARY was commissioned on this paper without
being told that a register already existed. The commission was to diagnose the
four unfailable attacks, prune the 131 claims, and register attacks with
two-sided controls. On finding sections 1 to 5 above already in place, dated
today, the file was NOT overwritten, because protocol v2 makes the register
append-only and because destroying an audit artefact is a worse failure than
duplicating one. What follows is an independent audit of the register itself,
appended. Sections 1 to 5 stand as registered.

**Blindness of this amendment.** Read: `ADVERSARIAL-PROTOCOL-V2.md`,
`WAVE3-VERIFICATION-FINDING.md`, `SPEC.md`, `STAGE0.md`, `RESULTS.md`,
`data/raw/MANIFEST.md`, `references/VERIFICATION.md`, and sections 0 to 6 of
this register. NOT read: `attacks/V2-RUN.md`, `results/` in any part including
`v2_parts/`, `code/` in any part including `code/v2/`, `manuscript/`,
`data/processed/`. No verdict from any run of A1 to A8 has been seen by the
author of this amendment. Nothing below is a response to a result.

### 1a. The four unfailable attacks, verified independently

U1 to U4 were re-derived from `SPEC.md` and `RESULTS.md` alone and all four are
confirmed. Two corrections of emphasis, and one sharpening:

- **U2 is exact, not approximate, and the arithmetic is worth putting in the
  paper.** The reported conditioned MDE of 0.58 pp equals
  (z_0.975 + z_0.80) x se(beta_hat) = 2.8016 x 0.207 = 0.5799, where 0.207 is
  the fitted S2 and S3 standard error printed in the same table. The drop-thin
  MDE of 0.63 pp is the same identity at se 0.2249, and the arrears-side 0.83 pp
  at se 0.2963. The benchmark it is compared against, 1.12 pp, is the
  UNCONDITIONAL cross-country outcome dispersion and is not recomputed when
  conditioners are added. So the left-hand side is a strictly decreasing
  function of conditioner explanatory power and the right-hand side is held
  fixed: "the null is informative" is produced by adding conditioners, not by
  the data. `STAGE0.md` check 4 makes the point against the paper without
  meaning to, since at Stage 0 the same formula on the unconditioned design
  gave an MDE of 1.32 pp, larger than the same 1.12 pp benchmark, and therefore
  a null that was NOT informative. The verdict flipped because the standard
  error fell. This is the single cleanest documented instance of an attack that
  cannot fail in the wave, and it should be reported as such.
- **U1 is correctly identified and is the load-bearing one.** Both SPEC-level
  attacks add conditioners that absorb the contrast. Absorption is monotone
  towards zero, and zero is the retained claim. No output configuration of
  either attack contradicts the claim the paper now makes. Note the tell in
  `RESULTS.md`: "the contrast dying under conditioning IS the finding". An
  attack whose success is the finding has stopped being an attack.
- **U3 confirmed.** The candidate space is written in prose (six named
  specifications, three named samples, two scales) and the one cut that runs
  against the retained claim, rank-scale p 0.005 to 0.008, is disposed of in
  adjectives ("unstable", "flagged, not claimed") with no registered number.
- **U4 confirmed.** The arrears leg returns no contrast under any
  specification, so its output is invariant to the banking leg. The same
  computed result was read as refutation while the headline was positive and as
  corroboration once it was null.
- **The honourable mention should be counted as a fifth, and section 4 does not
  yet make it failable.** The S3 jackknife range is adjudicated against the same
  MDE, which is 2.8016 times the same fitted standard error. Leave-one-out
  deviations in an n of 24 least squares fit are of order 1/n of the estimate
  and cannot approach it. Amendment 1c fixes this.

### 1b. The pruned claim set: concurred, no change

C1 to C8 and every drop in section 2 are independently endorsed. In particular
the drops of Finding 7 (endogenous adoption, 11 against 7 countries, no
refuting computation exists), Finding 6, Finding 4 (its own minimum detectable
rho of 0.61 exceeds the observed 0.544), and the four first-ness claims are
correct and are exactly what protocol section 2 means by an honest limitation.
No claim is added. No claim is restored.

### 1c. Three admissibility defects in this register, and their repairs

The register's own gate says an attack is inadmissible unless CONTROL-FALSE
returns OVERTURNED and CONTROL-TRUE returns SURVIVES. Two of the eight
CONTROL-TRUEs cannot return anything but SURVIVES, because they are algebraic
identities. That is defect class U2 re-committed one level down, inside the fix
for it, which is precisely the failure mode `WAVE3-VERIFICATION-FINDING.md`
records for UK-35. They are repaired here, blind, before any verdict is read.

**A1 CONTROL-TRUE is an identity round trip and does not satisfy the gate.**
Comparing the extractor's output against itself returns SURVIVES on every
possible input. REPLACED BY: run the extractor on a semantically equivalent but
non-identical copy of `warnings_index.html` and `recommendations_index.html` in
which (a) every occurrence of the phrase "residential real estate" inside act
title text is re-cased to "Residential Real Estate", (b) the order of the act
entries in document order is reversed, and (c) each country name appearing in an
act title is replaced by an alternative valid form carried in the same ISO 3166
table where one exists (for example the Czechia and Czech Republic pair, and the
short and long forms of the Netherlands). The register's substance is unchanged,
so the claim is true and the attack must return SURVIVES. It CAN return
OVERTURNED: any case-sensitive, order-dependent or single-name-form matcher
breaks under (a), (b) or (c), and an extractor that breaks is one that would
have reported a spurious discrepancy against the pipeline. If this control
returns OVERTURNED the extractor is repaired and A1 is re-run; the identity
round trip is retained as a plumbing check only and no longer counts towards
admissibility.

**A8 CONTROL-TRUE is an identity substitution and does not satisfy the gate.**
Substituting the current values as the vintage values forces the rank
correlation to exactly 1.00 and beta_warned to exactly its S3 value, so SURVIVES
is arithmetic. REPLACED BY: construct pseudo-vintage values by perturbing each
current conditioner value with a country-level shock scaled so that the
vintage-to-current Spearman rank correlation is 0.97, comfortably above the
registered 0.90 threshold, with the mean perturbation equal in warned and
control countries and no warned-specific shift. The claim, that the conditioning
result is not a vintage artefact, is true by construction, so the attack must
return SURVIVES. It CAN fail: if the S3 fit is fragile to revisions of this
size, beta_warned crosses +0.58 pp with p below 0.05 under a neutral
perturbation, and that outcome means C8 is unsupported and is reported as such.
Modal verdict over seeds 0 to 20, per-seed verdicts printed. The registered
not-implementable escape for A8 is unchanged and still binds first.

**A5 gains a third computation, so that the jackknife becomes failable.**
ADDED to A5 (iii): DERIVED leave-one-country-out. For every country in the S3
estimation sample, refit S3 without it, record beta_warned and the
Freedman-Lane permutation p at 20,000 draws SEED 0, and print the omitted
country that maximises beta_warned beside the reported range. The winning cell
is printed, never described. ADDED falsification condition, conjunctive with
the conditions already registered for A5: OVERTURNED if any leave-one-out refit
returns beta_warned above +0.58 pp with permutation p below 0.05. WEAKENED if
any returns beta_warned above +0.58 pp with p in [0.05, 0.10]. The two controls
already registered for A5 serve unchanged: under the +1.00 pp warned shift every
leave-one-out refit clears the bar, so CONTROL-FALSE returns OVERTURNED; under
the fitted-plus-permuted-residual panel none should, so CONTROL-TRUE returns
SURVIVES. The absolute threshold replaces the comparison against the MDE, which
was the identity described above.

### 1d. Two noted weaknesses, deliberately NOT repaired

Recorded rather than changed, because changing a registered threshold after the
ANALYST has begun invites the appearance of moving the goalposts even when the
amender is blind, and because neither is load-bearing.

- **A3's second falsification limb is conjunctive.** It requires permutation p
  above 0.10 AND a point estimate below 0.98 pp, so a large but imprecise
  estimate cannot overturn C3. The threshold stands. C3 is hereby recorded as a
  supporting descriptive claim that no other claim depends on, and the
  manuscript may not use it to carry weight it has not been tested for.
- **A4's "fewer than 15 countries survive at 80 per cent mass retention" limb
  is an implementability trigger, not a falsification.** It is retained because
  it errs against the paper: if the balanced panel cannot be built, C4 cannot be
  sustained. The ADJUDICATOR records which limb fired.

### 1e. Instruction to the ANALYST

A1, A5 and A8 must be re-run under this amendment. Their previous admissibility
determinations, whatever they were, do not carry: an attack whose CONTROL-TRUE
was an identity has not been shown capable of failing, and section 3 makes
inadmissibility fatal, not advisory. A2, A3, A4, A6 and A7 are unchanged. If any
of the three repaired controls cannot be implemented as written, record why and
return here for a further appended amendment; do not substitute a construction
of your own choosing.
