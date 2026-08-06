# UK-42 attack register, adversarial protocol v2

Written 2026-08-06 by the ADVERSARY role. Append-only from this point. Amendments are
appended with a dated reason and never overwrite a registered line.

Blind status: written from SPEC.md, STAGE0.md, RESULTS.md, data/raw/MANIFEST.md,
manuscript/MANUSCRIPT.md, the four released CSV artefacts under data/processed/ (header
rows only) and the Arrow schemas of data/processed/us_events.parquet and the consumed
UK-22 data/processed/tec_panel.parquet. No attack script, no results/*.json and no
headline-computing script was opened. code/05_headline_attacks.py, code/01_us_panel.py,
code/02_ie_panel.py, code/03_gb_panel.py, code/g2_common.py and results/g2_run.log were
not opened.

House rules binding on the ANALYST: public data only, shared venv, SEED=0, deterministic,
no pip installs, real computed numbers only, British spelling, zero em dashes and en
dashes, no git commands.

Every arithmetic figure quoted in Part 0 is division of two rates already printed in
RESULTS.md or manuscript/MANUSCRIPT.md. Nothing here is illustrative.

---

## Part 0. Diagnosis of the four attacks that could not fail

Recorded first, because the same defect is otherwise rebuilt one level down.

**U1. Attack one, cohort-horizon matching, cannot return SURVIVES.**
The attack replaces a lifetime withdrawal share with the same Aalen-Johansen cumulative
incidence read at h about 3.1 years. A cumulative incidence function is monotone
non-decreasing in h, so A(3.1) is less than or equal to A(lifetime) with probability one,
and the US over IE ratio can only fall. The only way the attack could have returned
SURVIVES is if no US withdrawal occurred after 3.1 years, which the register contradicts
on inspection before the attack is run. WEAKENED was therefore guaranteed by the
monotonicity of the estimator, not established by the data. Compounding it, no numeric
threshold separating SURVIVES from WEAKENED from OVERTURNED appears in SPEC.md or in
RESULTS.md. The three verdict words are literals attached to the numbers after they were
seen. Defect class: an inequality that holds by construction, with a post hoc verdict
mapping.

**U2. Attack two, commitment-stage matching, cannot return SURVIVES either.**
The committed cohort is defined as the requests carrying a signed interconnection
agreement date. A request that withdrew before signing cannot be in that cohort, so the
attack removes from the numerator precisely the early withdrawals that make the naive rate
large. The attacked rate is bounded above by the naive rate by construction and the ratio
must fall a second time. OVERTURNED was guaranteed. This is the same defect as U1 in a
different instrument: conditioning on not having experienced the counted event, then
reporting the resulting drop as evidence. Again no registered threshold exists.

**U3. The composition decomposition, Sections 4.4 and 5.6, is an algebraic identity.**
The reported factorisation is
R_naive = (A_comm_US / A_IE) times (A_req_US / A_comm_US). The A_comm_US terms cancel and
the product is A_req_US / A_IE, which is the naive ratio itself. On the paper's own rates,
(0.211 / 0.214) times (0.709 / 0.211) equals 3.3131, and 0.709 / 0.214 equals 3.3131. The
identity holds for any four numbers whatever, so no data could have contradicted it. The
mixture check, 0.716 times 0.906 plus 0.284 times 0.211 equals 0.7086 against a stated
0.709, is the law of total probability over a two-way partition of one cohort and has zero
degrees of freedom: it reproduces the total by construction. Both are written up as making
the result exact and as the paper's claim in one line. Defect class: an algebraic identity
presented as a quantitative test.

**U4. The least-favourable cut, 1.66 times, is a hand-written candidate list that truncates
the dimension that would raise the number.**
Table 4 is seven rows. The pipeline varies at least six dimensions: basis, US region
footprint, commitment stage, technology, horizon, and the Irish exit definition. The Irish
exit dimension is the one omitted from the least-favourable search, and the paper computes
and prints its other level elsewhere in the same document: the strict Removed-only Irish
rate is 7.1 per cent against the loose Removed-plus-Lapsed 21.4 per cent. Pairing each
register's explicit exit flag, which is the symmetric and defensible cut, gives 0.503 over
0.071 equals 7.09 times on the horizon-matched cell and 0.356 over 0.071 equals 5.01 times
on the stage-matched cell, against a reported least-favourable 1.66. The stated
least-favourable cut is therefore not the least favourable cut in the paper's own number
set. This is the UK-35 truncated-factorial defect and it is material, because it decides
the overturn verdict. The accompanying inferential claim, that no matched cut is
statistically distinguishable from parity, fails on the paper's own Table 4 as well: with
the Irish Wilson interval of 0.102 to 0.395, the attack-one ISO-complete cut of 0.503 gives
a ratio lower bound of 0.503 over 0.395 equals 1.27, which excludes one. The word
defensible is doing the filtering, applied by hand after the numbers were seen, and any cut
that fails the claim is by that fact declared not defensible.

**Note on a fifth, recorded so it is not rebuilt.** The commitment-stage gradient of
Table 6 is presented as a monotone finding across four rows. Two of the three orderings are
forced: the US committed cohort is a subset of the US request cohort defined by not having
withdrawn early, so its rate must be lower. The ordinal ranking of stages is assigned by
hand rather than derived. Only two comparisons are free. It is dropped below rather than
re-attacked.

---

## Part 1. Pruning decision

The claim set of 34 is cut to five. The grounds for cutting are: the claim rests on an
attack that cannot fail; the claim is not separable from a claim already kept; the claim's
own intervals do not support it; or the confound behind it cannot be tested on open data,
which protocol section 2 treats as an honest and publishable limitation rather than a
claim.

What survives is a single-register measurement paper about stage migration in the United
States interconnection register, plus three released artefacts, plus an explicit
non-identification statement about the cross-jurisdiction comparison. That is an Energy
Policy paper. The claim set below does not support Nature Energy and the register says so
here rather than letting a draft discover it at referee stage.

### Kept, five claims

- **C1 Stage composition of the US register.** On the 2000 to 2020 Generation entry cohort
  of 22,279 requests, 71.6 per cent never carry a signed interconnection agreement, 90.6
  per cent of that stratum withdraws and 21.1 per cent of the committed stratum withdraws;
  and the commitment flag is a real distinction rather than an artefact of the register
  failing to record agreements.
  Registered restriction: the paper may claim the magnitude of the mixture weight and the
  stratum rates. It may not present the ordering A_never above A_comm as a discovery,
  because commitment is observed after the withdrawal opportunity and the ordering is close
  to mechanical.
- **C2 The date-complete footprint is not a selected subpopulation.** Restricting timed US
  figures to CAISO, PJM, ISO-NE and MISO does not itself select projects with different
  withdrawal propensity, judged on lifetime status shares, which are complete in every
  region.
- **C3 Non-identification of the cross-design ratio.** Over a grid of cuts enumerated
  programmatically from the dimensions the pipeline varies, every stage-matched US over IE
  ratio has a 95 per cent interval containing one.
- **C4 Crosswalk fidelity.** The decisive rows of the released crosswalk are true of the
  registers as delivered: the GB TEC panel carries no explicit exit or withdrawal status,
  the Irish restatement carries exactly the five statuses recorded, and the US register
  carries exactly the four documented status values.
- **C5 The GB cell is not a snapshot artefact.** The 8.6 per cent exit rate of the December
  2023 first-seen cohort is stable to the choice of entry snapshot and to removal of any
  single snapshot from the panel.

### Dropped before any testing

- **The cross-design attrition ratio and its compression sequence, 3.31 to 2.35 to 1.66 and
  1.18 to 0.56, as claims.** Both attacks on it are unfailable (U1, U2). The numbers may be
  printed in a descriptive table with no verdict word attached to any row.
- **The verdict labels WEAKENED and OVERTURNED on attacks one and two.** No registered
  threshold ever existed. Withdrawn as claims.
- **The composition identity and its two factors, 0.98 stage-matched and 3.36 composition,
  and the mixture reproduction 0.709.** Algebraic identities (U3). They may appear in
  Methods as definitions, with no exactness rhetoric and no claim attached.
- **The least-favourable cut of 1.66 times, and the claim that no matched cut is
  distinguishable from parity in its current universal form.** Unfailable as constructed
  (U4). C3 replaces both with a derived grid that prints its own winning cut.
- **The monotone commitment-stage gradient of Table 6.** Two of three orderings forced by
  nesting, ranking assigned by hand. Descriptive table only.
- **The Irish strict against loose definitional swing, 7.1 against 21.4 per cent, read as a
  finding.** Wilson intervals of 2.0 to 22.7 and 10.2 to 39.5 overlap across almost their
  whole length. Two point estimates that are individually indistinguishable are not a
  swing. Both numbers stay in the crosswalk as register facts, and the strict level now
  enters C3's grid as a dimension rather than a talking point.
- **The claim that technology mix flips the sign of the contrast.** The flipping technology
  was selected after inspecting which technology Ireland's batch is heavy in, from eight
  available. The technology table stays as description.
- **The US over GB ratio of 8.20 times.** Same defects as US over IE, on a disappearance
  measure.
- **The near-equality claim, US committed lifetime 21.1 per cent against Ireland 21.4 per
  cent, the same fifth.** Agreement between a precise rate and a rate whose interval runs
  from 10.2 to 39.5 per cent carries no information.
- **The capacity-basis versions of every ratio.** Reported descriptively alongside the count
  basis, claimed nowhere.
- **The novelty claim that the US custodian publishes no agreement-conditional rate.** Not
  an empirical result of this pipeline, and the manuscript already records that it rests on
  a catalogue record rather than on the decks read end to end. Demoted to a pre-submission
  reading obligation.
- **The methodological rule that design effects are identified within a register and not
  across registers.** Not testable in these data. Discussion proposition, not a claim.
- **The Irish full-batch progression lower bound of 25 per cent from 21 of 84 name
  matches.** Depends on a fuzzy matcher, supports nothing kept.
- **The pipeline validation reproducing 13, 75 and 10 per cent to 0.7 percentage points.**
  Already labelled a validation and not a finding. Stays out of the claim set.

### Dropped as untestable confounds, protocol section 2

- **Whether queue design affects attrition at all.** No within-register design variation
  with a control group exists in these data. This is the paper's headline question and it
  is not answerable here. Honest and publishable limitation.
- **Whether a signed US interconnection agreement, an Irish batch connection offer and a GB
  transmission-entry agreement are the same commitment stage.** No open data establishes
  cross-jurisdictional legal equivalence. The stage match is an alignment and must be
  labelled one wherever used.
- **Whether the pre-commitment stratum is a property of commitment or of the ia_date
  instrument.** The US panel carries four dates and one status and no second commitment
  instrument. Any duration-based proxy would condition on not having withdrawn, which is
  the U2 defect. A1 tests the recording half of this confound, which is the testable half;
  the instrument-equivalence half is a stated limitation.
- **Irish full-batch attrition including the distribution leg.** Not resolvable from the
  open publications at this gate.

---

## Part 2. Registered attacks

Common implementation notes, binding on all five.

1. Reuse the existing cohort filter for the US 2000 to 2020 Generation cohort. Print n
   before any attack number and confirm it equals 22,279. If it does not, stop and return
   to the ADVERSARY.
2. Every attack prints, on one line, its statistic, the registered threshold, the verdict,
   and for grid attacks the winning cut in full.
3. Verdicts are mechanical. The ANALYST computes and prints; the ADJUDICATOR reads the
   number against the threshold. No judgement about whether the result is really fine is
   admissible.
4. Both positive controls are run for every attack, unchanged in code, before the real
   result is admissible. Attack code takes its subsetting as a parameter so the controls
   are drop-in substitutions and not a second implementation.
5. SEED=0 everywhere a draw is taken. All intervals are Wilson score intervals at 95 per
   cent unless stated.

---

### A1. Attack on C1: is the never-committed stratum a recording artefact

Confound. The commitment flag is the presence of ia_date. If the register under-records
agreement dates, projects that did commit fall into the never-committed stratum, inflating
both the mixture weight of 71.6 per cent and the stratum rate of 90.6 per cent. Withdrawal
dates are known to be under-recorded by region in this file, from 12.1 to 98.8 per cent, so
the same failure mode in ia_date is a live hypothesis and not a hypothetical.

Computation.
1. Define commit_flag equals ia_date not null on the cohort.
2. Known-positive class: rows with q_status equal to operational. A project in commercial
   operation necessarily executed an interconnection agreement, so a null ia_date on such a
   row is a recording failure and nothing else. Compute fn equals the share of operational
   cohort rows with ia_date null, overall and per region.
3. Correct the flag: within each region r, draw at SEED=0 a fraction fn_r of the rows with
   commit_flag equal to 0 and set their flag to 1. Recompute pi_corr, the share never
   committed, A_never_corr, the withdrawal share of the corrected never-committed stratum,
   and A_comm_corr.
4. Print fn overall, fn by region, pi_corr, A_never_corr, A_comm_corr beside the uncorrected
   0.716, 0.906 and 0.211.

FALSIFICATION CONDITION. OVERTURNED if fn is greater than 0.20, or if A_never_corr is below
0.75, or if pi_corr is below 0.60. WEAKENED if fn is in the interval 0.10 to 0.20
inclusive, or A_never_corr is in 0.75 to 0.85. SURVIVES otherwise.

POSITIVE CONTROL, claim false, must return OVERTURNED. Take the real cohort and blank
ia_date on a SEED=0 random 40 per cent of all rows that carry it, operational rows
included. The register now under-records agreements at a known 40 per cent rate, so the
claim that the never-committed stratum is real is false by construction, fn must exceed
0.20 and the attack must return OVERTURNED.

POSITIVE CONTROL, claim true, must return SURVIVES. Take the real cohort and, for every
operational row with ia_date null, set ia_date to q_date plus one day. The commitment flag
is now perfectly recorded on the only class whose true commitment status is known, fn
equals 0 by construction, the correction step is null, and the attack must return SURVIVES.

---

### A2. Attack on C2: is the date-complete footprint a selected subpopulation

Confound. Every timed US figure is quoted primarily on CAISO, PJM, ISO-NE and MISO, chosen
because withdrawal dates are recorded there. If those four regions also withdraw at a
different rate from the rest of the country, the footprint restriction is a selection on the
outcome and the primary figures are biased by an unknown amount in an unknown direction.

Computation. Status is complete in every region even where the date is not, so the lifetime
status share is the instrument that tests this.
1. On the cohort, compute w_in, the project-basis lifetime withdrawn share for rows whose
   region is in the membership mask, and w_out, the same for rows outside it.
2. delta equals w_in minus w_out. Print w_in, w_out, delta, both n values, and the same
   three quantities on the capacity basis alongside.
3. The membership mask is a parameter of the function, so the controls substitute for it.

FALSIFICATION CONDITION. OVERTURNED if the absolute value of delta exceeds 0.05. WEAKENED
if it is above 0.02 and at most 0.05. SURVIVES if it is at most 0.02.

POSITIVE CONTROL, claim false, must return OVERTURNED. Build the mask programmatically as
the four regions with the highest lifetime withdrawn share, computed from the data and not
listed by hand. That mask is selected on the outcome by construction, so delta must exceed
0.05 and the attack must return OVERTURNED. If it does not, the threshold is too loose and
the ADVERSARY must be returned to.

POSITIVE CONTROL, claim true, must return SURVIVES. Build the mask as a SEED=0 uniform
random subset of cohort rows of the same size as the real footprint, drawn without regard
to region or status. Membership is independent of the outcome by construction and the
attack must return SURVIVES.

---

### A3. Attack on C3: the derived cut grid

Confound. A least-favourable cut chosen from a hand-written list of seven is not a
least-favourable cut, and a universal parity claim tested only against listed cuts cannot
fail. Candidate sets are derived, not listed.

Computation.
1. Enumerate the grid as the full cross product of the dimensions the pipeline varies,
   discovered by inspecting which arguments the panel builders accept, not by writing them
   out here as a fixed list. At minimum it must contain: basis in {project, capacity};
   US footprint in {ISO-complete, all regions, and each region present in the panel};
   US stage in {from request, from signed agreement}; US technology in {pooled, and each
   value of type_clean with at least 30 cohort rows}; horizon h in {2.0, 2.5, 3.0, 3.1,
   3.5, 4.0}; Irish exit definition in {strict Removed only, loose Removed or Lapsed}.
2. Retain cells with US n of at least 30 and Irish denominator of 28.
3. For each cell compute the ratio A_US over A_IE and a 95 per cent interval propagating
   both Wilson intervals as the ratio of two independent binomial proportions, taking the
   interval as the minimum and maximum of the four endpoint quotients.
4. Restrict the claim's test set to stage-matched cells, meaning US stage equal to from
   signed agreement. Print the full grid, the number of cells, and the cell with the
   highest interval lower bound.

FALSIFICATION CONDITION. OVERTURNED if any stage-matched cell has an interval lower bound
strictly above 1.00. WEAKENED if no cell does but at least one has a point ratio above 2.00.
SURVIVES if neither holds.

The ADVERSARY records the expectation, before the run, that this attack will overturn: the
strict Irish level of 7.1 per cent with an upper Wilson bound of 0.227 against a
stage-matched US rate of 0.356 gives a lower bound of 1.57. If it does, C3 is withdrawn and
the paper reports that the comparison is not identified in one direction only, or drops the
cross-design statement entirely. That outcome is a finding and is to be written up as one.

POSITIVE CONTROL, claim false, must return OVERTURNED. Substitute a synthetic Irish cohort
of 28 projects with 0 exits, whose Wilson interval upper bound is about 0.12. Every
stage-matched US cut then has an interval lower bound above 1 and the grid must return
OVERTURNED.

POSITIVE CONTROL, claim true, must return SURVIVES. Substitute a synthetic Irish cohort of
28 projects with 6 exits and, for each US cell, a synthetic US cohort of the same n drawn
at SEED=0 from a binomial with probability 6 over 28. US and Irish rates are equal in
expectation by construction, no interval can exclude one other than by the nominal 5 per
cent, and the grid must return SURVIVES.

---

### A4. Attack on C4: crosswalk fidelity against the registers as delivered

Confound. The crosswalk is the paper's principal artefact and its decisive row is the claim
that Great Britain has no explicit exit status. If any GB column encodes withdrawal,
termination or relinquishment, the disappearance measure was unnecessary and the crosswalk
misdescribes the register it releases.

Computation.
1. For each of the three registers, enumerate the distinct values of every string column
   programmatically, with counts. For GB use the consumed tec_panel columns status,
   agreement, plant_type, host_to and any other string column present.
2. Apply a fixed lexicon, case-insensitive, to those values: withdraw, terminat, cancel,
   laps, remov, expire, relinquish, surrender, revoke.
3. Compute g equals the share of GB project-snapshot rows whose value in any string column
   matches the lexicon.
4. Assert the Irish restatement's status set has exactly 5 distinct values and the US
   q_status set exactly the 4 documented values, and print both sets in full.

FALSIFICATION CONDITION. OVERTURNED if g exceeds 0.005, or if the Irish status set does not
have exactly 5 members, or if the US q_status set is not exactly the 4 documented values
after dropping the unknown residual. SURVIVES otherwise. There is no WEAKENED band: this is
a statement of fact about delivered files.

POSITIVE CONTROL, claim false, must return OVERTURNED. Run the identical scan with the US
panel substituted for the GB panel. q_status carries the value withdrawn on a majority of
cohort rows, so g must exceed 0.005 and the attack must return OVERTURNED.

POSITIVE CONTROL, claim true, must return SURVIVES. Run the identical scan on a copy of the
GB panel in which every string cell has been replaced by one of three neutral tokens,
alpha, beta or gamma, assigned at SEED=0. No lexicon match is possible, and with the Irish
and US assertions left on the real files the attack must return SURVIVES.

---

### A5. Attack on C5: is the GB exit rate a snapshot artefact

Confound. The GB cohort is the 486 projects first seen in the snapshot of 8 December 2023,
and GB exit is disappearance from a later snapshot. Both the cohort and the outcome are
defined by publication events. If a project can appear late or vanish for reasons of
register publication rather than of queue behaviour, the 8.6 per cent is an artefact of
which snapshot was chosen as the entry gate.

Computation.
1. For each of the 7 snapshots except the last, form the cohort of projects first seen in
   that snapshot and compute the exit-without-Built share at a common queue age of 2.0
   years, measured in elapsed time from the entry snapshot date, with cohorts having fewer
   than 50 projects excluded and reported as excluded.
2. Compute the range across the retained cohorts, maximum minus minimum, call it rho.
3. Leave-one-snapshot-out: for each intermediate snapshot, drop it from the panel, rebuild
   the first-seen assignment and the exit rule, and recompute the December 2023 cohort's
   exit share to the final snapshot. Call the largest absolute change from the full-panel
   value tau.
4. Print rho, tau, every cohort rate, and the number of projects that disappear and later
   reappear, with the share they represent.

FALSIFICATION CONDITION. OVERTURNED if rho exceeds 0.05 or tau exceeds 0.02. WEAKENED if
rho is above 0.03 and at most 0.05, or tau is above 0.01 and at most 0.02. SURVIVES
otherwise.

POSITIVE CONTROL, claim false, must return OVERTURNED. Build a copy of the panel in which
one intermediate snapshot has a SEED=0 random 25 per cent of its rows deleted, simulating a
publication that omitted part of the register. Those projects are then spuriously exited
and spuriously re-entered, so both rho and tau must breach their thresholds and the attack
must return OVERTURNED.

POSITIVE CONTROL, claim true, must return SURVIVES. Build a synthetic 7-snapshot panel of
1,000 projects in which entry snapshot is assigned at SEED=0 uniformly, no project ever
disappears and reappears, and each project exits after entry with a fixed probability of
0.086 independent of its entry snapshot. Exit is independent of publication timing by
construction, so rho and tau must both sit inside their thresholds and the attack must
return SURVIVES.

---

## Part 3. What the ANALYST must not do

- Must not alter any falsification condition. If an attack cannot be implemented as
  written, record why and return to the ADVERSARY, who amends this file by appending.
- Must not report an attack result whose two positive controls have not both been run and
  both returned the required verdict. An attack that fails its claim-false control is
  deleted from this register and the confound is reported as untested.
- Must not add a cut to any grid by hand. Grids are enumerated from what the pipeline
  accepts.
- Must not attach a verdict word to any dropped claim's numbers if they are retained
  descriptively.

## Part 4. Withdrawal sweep obligation

When a claim is withdrawn, a script greps the whole workspace, including RESULTS.md, the
manuscript, the figures directory and the released CSV artefacts, for its distinctive
numbers and phrases, and prints every surviving instance. The numbers to sweep for if C3
falls are 3.31, 3.51, 8.20, 2.35, 1.66, 1.18, 0.56, 0.98, 3.36, and the phrases least
favourable, not identified, overturn and design gap.

---

## Amendment 1. Second ADVERSARY pass, 2026-08-06

Appended, not overwritten. Nothing registered above is altered, relaxed or deleted. Every
item below either adds a mandatory control or tightens a falsification condition. Where a
control is added, the attack result is inadmissible until that control has been run and has
returned the required verdict.

Blind status of this pass: SPEC.md, STAGE0.md, RESULTS.md, the register above, the four
released CSV headers, the Arrow schemas of data/processed/us_events.parquet and
UK22-zombie-queue/data/processed/tec_panel.parquet. Not opened: code/v2/*.py, results/v2/*.json,
attacks/V2-RUN.md, results/*.json, code/05_headline_attacks.py, code/01_us_panel.py,
code/02_ie_panel.py, code/03_gb_panel.py, code/g2_common.py, results/g2_run.log.

### A. Part 0 diagnosis, independently confirmed

U1, U2, U3 and U4 are confirmed on re-derivation. U1 and U2 are the same defect in two
instruments: each conditions the attacked population on not having experienced the counted
event, so the attacked rate is bounded above by the naive rate with probability one and the
ratio can only fall. U3 cancels a common factor and reports the residue as a test. U4 omits
the one dimension, the Irish exit definition, whose other level the same document prints,
and which raises rather than lowers the least favourable number. The fifth item, the
commitment stage gradient, is confirmed as forced in two of its three orderings by nesting.
No further unfailable attack was found in the v1 record.

### B. Defects found in the attacks registered above, with mandatory fixes

**B1. A5's claim-false control is not guaranteed to fire.** The GB exit rule tolerates a
one-snapshot gap: a project whose last-seen snapshot is not the final snapshot is an exit,
and a project that vanishes and reappears is not. Deleting a random 25 per cent of one
intermediate snapshot's rows therefore manufactures gaps that the rule absorbs, and it can
leave rho and tau inside their thresholds while the claim is false by construction. That is
precisely a control that returns SURVIVES on a claim-false case, the failure mode this
protocol exists to catch.

REGISTERED, mandatory and additional to the control above. **A5-PC-FALSE-B, claim false,
must return OVERTURNED.** Build a synthetic 7-snapshot panel with the columns of
tec_panel (pid, status, snapshot are the only ones used): 1,000 projects, entry snapshot
assigned at SEED=0 uniformly over snapshots 1 to 6, and exit probability made a function of
entry snapshot by construction, 0.02, 0.05, 0.08, 0.12, 0.16 and 0.20 for entry snapshots 1
to 6 respectively, exits realised at a SEED=0 draw at a uniform random later snapshot with
no reappearance, no project reaching Built. The claim that the exit rate does not depend on
the entry snapshot is false by construction with a spread of 0.18. Run A5 unchanged. It
must return OVERTURNED on rho, which must be at least 0.10. If rho comes back below 0.05,
A5 does not measure what it names, A5 is deleted from this register and C5 is reported as an
untested confound under protocol section 2. The deletion control registered above is
retained as a supplementary realism check and its verdict is reported, but it is no longer
the control that licenses A5.

**B2. A3's falsification condition is one-sided.** C3 asserts that every stage-matched
interval contains one. A cell whose interval lies wholly below one contradicts that
assertion just as a cell wholly above it does, and the registered condition tests only the
upper direction, so half the ways the claim can be false cannot be reached.

REGISTERED, tightening. **A3 is OVERTURNED if any retained stage-matched cell has an
interval lower bound strictly above 1.00, or if any retained stage-matched cell has an
interval upper bound strictly below 1.00.** The WEAKENED and SURVIVES bands are otherwise
unchanged. The printed winning cut must now name which direction it breached. A3's
claim-false control above continues to satisfy the upper direction; no second control is
required, because a condition that fires on strictly more cases than the control exercises
cannot thereby become unfailable.

**B3. Two of A1's three OVERTURNED triggers are inert as written.** The correction step
promotes a within-region random draw of never-committed rows to committed. A random draw
carries the stratum's own withdrawal rate, so A_never_corr is unchanged in expectation and
the trigger A_never_corr below 0.75 cannot fire under the registered correction. pi_corr is
approximately 0.716 times one minus fn, so pi_corr below 0.60 is reached only at fn above
about 0.16, inside the band the fn trigger already covers. The operative trigger is fn
alone. This is recorded so that a SURVIVES verdict on A1 is not read as three independent
tests passing when it is one.

REGISTERED, mandatory and additional. **A1-PC-FALSE-B, claim false, must return OVERTURNED.**
Blank ia_date on a SEED=0 random 25 per cent of cohort rows that carry it, restricted to
rows with q_status not equal to withdrawn. Recording failure is now concentrated among
non-withdrawers, which is the differential form of the confound and the form that actually
biases A_never upward. Run A1 unchanged. fn must exceed 0.20 and the attack must return
OVERTURNED. If it returns SURVIVES, A1 detects only uniform recording failure, A1 is
deleted and C1's recording-artefact confound is reported as untested, with C1 cut back to
the mixture weight alone.

**B4. A2 needs a pre-committed consequence, not a return to the ADVERSARY.** The register
says that if the derived top-four mask does not breach 0.05 the ADVERSARY must be returned
to. Deciding a threshold after seeing that number is the discretion this protocol removes.

REGISTERED, pre-committed. If A2's claim-false control returns a delta of at most 0.05, the
attack is deleted from this register and C2 is dropped from the claim set and reported as an
untested confound. The threshold of 0.05 is not to be moved.

**B5. A4's controls prove sensitivity at 50 per cent and not at the 0.5 per cent threshold.**
Substituting the US panel puts the lexicon token on a majority of rows, a hundred times the
registered threshold. An exit flag present on a rare subset of GB rows, which is the failure
mode that would actually falsify the crosswalk's decisive row, is untested.

REGISTERED, mandatory and additional. **A4-PC-FALSE-B, claim false, must return OVERTURNED.**
Take the real GB panel, add one string column whose value is the token Terminated on a
SEED=0 random 1.0 per cent of project-snapshot rows and a neutral token elsewhere, leaving
the Irish and US assertions on the real files. g must exceed 0.005 and the attack must
return OVERTURNED. If it does not, the scanner does not read every string column as
specified and A4 is deleted.

### C. Pruning, confirmed with no additions to the kept set

The five kept claims stand. C3 is expected to fall on its own registered evidence and that
outcome is the paper's result, not its failure. C2, C4 and C5 are conditional on the
controls added above; each carries a pre-committed drop consequence and none may be rescued
by amending a threshold after a number is seen. If C1, C2 and C3 all fall, what remains is
three released artefacts and a non-identification statement, which is a data note and not a
paper, and that verdict is to be recorded rather than repaired.

### D. Binding on the ANALYST

An attack whose amended controls have not both been run is not reportable. The controls
added here are drop-in substitutions on the same code path as the real run, per common
implementation note 4 above. No falsification condition in this file may be moved in either
direction by anyone other than the ADVERSARY, by a further appended amendment carrying a
reason written before the number that prompted it was seen.
