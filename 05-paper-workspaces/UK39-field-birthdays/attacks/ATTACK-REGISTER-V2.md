# UK-39 attack register, protocol v2

ADVERSARY register under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`, section 2 in
particular. Registered 2026-08-06. **Append-only after this line.** Amendments go at
the foot with a date and a reason and never overwrite what is above.

---

## 0. Blindness declaration

Read to write this register:

- `00-strategy/ADVERSARIAL-PROTOCOL-V2.md` in full
- `00-strategy/WAVE3-VERIFICATION-FINDING.md` in full
- `SPEC.md`, `STAGE0.md`, `RESULTS.md` in full
- `data/raw/MANIFEST.md` in full, including the Dutch field dictionary
- `data/processed/table1_field_birthdays.csv` header and first two rows,
  `data/processed/nl_ep_online_field_matrix_monthly.csv` header and first row
- `manuscript/response-to-reviewers.md` in full, as the red-team report of rounds 1
  and 2
- `05-paper-workspaces/UK37-possession-funnels-intl/attacks/ATTACK-REGISTER-MEASUREMENT.md`,
  sections 0 to 3, as the format model

Not opened: `code/` in any part, `results/` in any part, `manuscript/MANUSCRIPT.md`,
`figures/` in any part.

Nothing was computed. Every number quoted below is quoted from `RESULTS.md`,
`STAGE0.md` or `response-to-reviewers.md` as a registered prior expectation, never as
a derived result. Where a number appears in a falsification condition it is a
threshold chosen by the ADVERSARY, not a value read off an output.

Disclosure: `manuscript/response-to-reviewers.md` sits under `manuscript/`, which the
commissioning instruction did not list as readable. It was read because it is the
paper's red-team report, which the instruction did list. It carries no attack code and
no results object.

---

## 1. Admissibility gate for every attack in this register

Protocol v2 section 2 requires one control in which the claim is FALSE, on which the
attack must return OVERTURNED. On UK-37's record that is necessary and insufficient:
two attacks were recorded admissible while the control built so the claim was TRUE
also returned OVERTURNED. An attack that returns OVERTURNED whatever it is fed is not
an attack, and one that returns SURVIVES whatever it is fed is not one either.

**Every attack in this register carries two controls and is inadmissible until both
return as registered.**

- **CONTROL-FALSE.** A construction in which the claim is false. The attack must
  return OVERTURNED.
- **CONTROL-TRUE.** A construction in which the claim is true. The attack must return
  SURVIVES.

Both run through the same code path as the real application with no parameter changed
and no branch taken on which input is which. Both verdicts are printed beside the real
verdict in the results object, in fields `control_false_verdict`,
`control_true_verdict` and a boolean `attack_admissible`, true only when the first is
OVERTURNED and the second SURVIVES.

An attack returning the same verdict on both controls is deleted from the register and
its claim is reported as untestable, which protocol section 2 calls an honest and
publishable limitation. Neither may be repaired by moving a falsification threshold;
the thresholds in this file are fixed. If a control cannot be built as written, the
ANALYST records why and returns here for an appended amendment in the open.

Every synthetic construction is generated at SEED = 0. Where a control involves random
draws, the control verdict is the modal verdict over seeds 0 to 20 inclusive and the
per-seed verdicts are printed.

**Derived candidate sets.** Wherever an attack ranges over fields, months, cuts or
specifications, the candidate set is enumerated programmatically from the dimensions
the pipeline varies and the winning cell is printed beside every reported number. No
attack in this register may consume a hand-written list of fields or cuts. Where a set
is named in prose below it is named as an expectation; the implementation must derive
it and print the derivation.

---

## 2. TASK ONE. The six attacks that could not fail

Reconstructed from `RESULTS.md`, `response-to-reviewers.md` and `SPEC.md`. Each is
named with the mechanism that made it unfailable, because the mechanism and not the
instance is what will otherwise be rebuilt.

### U1. The Dutch backward dating test: verdict written as literals

`code/12_nl_break_battery.py`, lines 264 to 276, set
`documented_events_in_this_register = 1` and
`documented_events_contradicted_by_population_history = 0`. No population history was
read and no comparison was performed. No configuration of the register could have
produced any other answer. This is the defect class in its purest form and the paper's
own round-2 response says so. Mechanism: **a verdict written as literals**.

### U2. The permutation p-value: an algebraic identity

The battery reports a seeded permutation p at a floor of 0.0001 for every monthly
demonstration. For a series that steps once from an exact structural zero to a high
plateau, the observed arrangement IS the sorted arrangement, and the sup-F of a
single-shift mean-break test is maximised over permutations by the sorted arrangement.
The observed statistic therefore attains the permutation supremum by construction and
p is forced to 1/(1+B). `RESULTS.md` confirms the identity holds exactly for the
certificate, French and Dutch registers. Mechanism: **an algebraic identity**, in which
the test statistic and the null's supremum are the same object.

### U3. The Bonferroni multiple-testing control: an identity built on U2

The SPEC's second pre-specified attack was multiple-testing control. It was discharged
as "only five pre-named tests feed the headline, so Bonferroni at 5 leaves all five at
the floor". With p forced to 0.0001 by U2 and the test count fixed at five by the
design, 5 x 0.0001 = 0.0005 is below any conventional level for every possible dataset.
Mechanism: **an arithmetic identity inheriting a forced input**. A multiple-testing
correction applied to p-values that cannot vary is not a control.

### U4. Attack 1, the reporting_only classification: a hand-coded candidate list

The headline is computed on events classified upgrade-born from register documentation
alone. `RESULTS.md` states the position plainly in its own closing paragraphs: the
four-register reporting_only classification "is a hand-coded list of documentary
judgements ... it cannot be contradicted by the data". The attack that was said to
protect the headline against reverse timing selects the headline's own inputs, and no
data configuration can move it. Mechanism: **a hand-written candidate list**, which
protocol v2 names as the single most frequent defect in this programme.

### U5. Attack 2, the structural-zero backfill screen, on the two registers where the
column does not exist

The screen passes a demonstration field if its pre-event population is zero. For the
French register `surface_habitable_logement` is "structurally absent from the frozen
old-register schema" and for the mortgage-application register "the HMDA 2017 schema
structurally lacks the 2018 fields". A column that does not exist cannot be populated.
On two of five registers the screen restates the schema's absence and measures nothing.
Mechanism: **a definitional identity**, a test whose statistic is fixed by the data
model rather than by the data.

### U6. The witness battery, where the manufactured jump is 71 to 99 pp

Registered as "overturned by a witness moving as much as the manufactured jump". The
witnesses are populated shares bounded in [0, 100] and sitting near their ceiling
before the event: the French floor-area witness runs 96 to 100 per cent, the Dutch
`Energieklasse` witness 100.0 per cent falling to 98.4. A statistic already above 96
cannot move 71.2, 97.9 or 99.3 points and return; the falsification threshold lies
outside the statistic's attainable range. R1 made the sharper version of the point
about the French witness, that a union of the two generations' area fields is about one
by construction. Mechanism: **a falsification threshold outside the statistic's
attainable range**, which is the bounded-range cousin of the truncated factorial.

### Seventh candidate, recorded because the mechanism is distinct

The Freddie cross-vintage identity, registered as "overturned by more than one distinct
first populated month across the 15 pre-horizon vintages". The candidate set is
restricted, by hand, to vintages originated before the backfill horizon, which are
exactly the vintages that can show the horizon month. Vintages originated after it are
arithmetically incapable of contradicting the identity and are excluded. Mechanism: **a
candidate set restricted to the cases that can only pass**. A3 and A2 below are written
so this cannot recur.

### The common structure

Five of the six do not read the data at all, or read it through a statistic whose value
is fixed before the read. The sixth reads the data against a threshold it cannot reach.
Every one was pre-specified. The gate that catches all six is the two-sided control of
section 1, because a construction in which the claim is false returns SURVIVES from
every one of them.

---

## 3. TASK TWO. The claim set, pruned

168 claims is not a defensible claim set; it is a paper claiming more than it
establishes. The kept set is twelve claims, C1 to C12. Everything else is dropped
before any testing.

### 3.1 Consequence for the target ladder, stated first

The forecasting-cost result is the paper's entire fit to the International Journal of
Forecasting. R1 and R3 made it a condition of any positive recommendation and the
round-2 response records the decision to stay at that journal on its strength. On the
paper's own re-run it is +10.5 per cent with a Diebold-Mariano statistic of 1.098 and a
one-sided p of about 0.14, with 93.3 per cent of the loss differential coming from three
of 64 months, five of 24 cuts reversing sign, and an unregistered estimation start. That
is not a forecasting result. C8 keeps it as a null, which is honest and publishable and
is not an IJF paper.

**Registered recommendation: retarget to the Journal of Official Statistics, with Data
and Policy as the alternative.** The paper that survives is a measurement and
data-quality paper about administrative registers, which is what it has always been.

### 3.2 The twelve claims kept

- **C1.** In each of three monthly registers with a documented schema event, a series
  built by pooling on exact field name and coalescing missing to absent shows a level
  shift at the documented event month of at least 50 pp, while a same-construct witness
  measured over the same window moves by less than 20 pp. Registered expectations:
  certificate register +71.21 pp at 2014-12, French register +97.86 pp at 2021-07, Dutch
  register +99.34 pp at 2021-01.
- **C2.** A population onset is not a schema date. In the mortgage-performance register
  the field's population onset is 2014-01 while the documented schema event is Release
  25 of September 2020, seventy-nine months later, and the schema event leaves no
  signature in the series. The onset is a calendar backfill horizon and not a cohort or
  seasoning artefact.
- **C3.** Population history alone misdates or fails to date the documented schema
  event in at least three of the four registers that carry monthly pre-event history.
  The audit instrument is therefore a join of population history to release
  documentation, not the population history alone.
- **C4.** Explicit re-versioning does not prevent silent mid-version births: at least
  five fields in the post-2021 French register first reach a 1 per cent populated share
  after the re-versioning, with no schema annotation, and the births persist within a
  fixed sub-population.
- **C5.** Schema events retire fields as well as creating them, and the retirement is
  complete within the instrument: the retired Dutch index is carried by at least 95 per
  cent of old-method certificates and at most 1 per cent of new-method ones, while a
  pooled series that ignores the method stamp reports the same event as a gradual
  decline.
- **C6.** An in-register instrument stamp resolves undocumented movements: at least 60
  per cent of the population movements of 5 pp or more that population history alone
  dates to a month with no documented schema event fall within one month of a change in
  the majority method release, and that hit rate is not attainable by chance.
- **C7.** The manufactured shift is a magnitude and not a test. For a series stepping
  from an exact structural zero the single-shift sup-F attains the permutation supremum,
  so the permutation p is degenerate and no break-test inference is offered anywhere in
  the paper.
- **C8 (null).** The forecasting cost of a schema-naive window reset is not
  distinguishable from zero under the paper's own trimming rule, and the design is
  powered to have detected a materially larger effect.
- **C9.** In the mortgage-application register the 2018 rule produces at least 80 field
  names absent from the 2017 schema under every pre-registered name-normalisation rule.
  No rename-adjusted birth count is claimed.
- **C10.** Every row of the five-register schema chronology carries a dated primary
  release document, a retrievable source and a verbatim quote, and no register's event
  date differs between the chronology, `RESULTS.md` and the manuscript.
- **C11.** The manufactured shift is produced by the pooling rule and removed by the
  correct join: a French series built on the union of the two generations' floor-area
  names moves by at most 5 pp at 2021-07 against the exact-name series' +97.86 pp, and
  the two names carry the same construct on the transition months where both registers
  are populated.
- **C12.** Lifecycle screening is necessary and can be mechanised: the set of
  mortgage-register fields whose apparent mid-window birth is loan seasoning rather than
  a schema event is recovered by an age-versus-calendar concentration rule to within one
  field of the paper's coding.

### 3.3 What is dropped, and why, before any testing

1. **Every forecasting-cost claim.** Finding 6 in all its forms: +17.4 per cent,
   +10.5 per cent, robustness to horizon and start, the two scope conditions, the 24-cut
   grid as evidence, the pre-flight checklist's forecasting framing. Replaced by the
   single null C8. Reason: DM 1.098, three months carry 93.3 per cent of the loss,
   five cuts reverse sign, and the estimation start was never registered.
2. **RQ2, the break-coincidence census rate.** Never computed; `RESULTS.md` says so.
   Drop the research question, not just the number.
3. **RQ3 as a comparative claim** about whether explicit re-versioning protects
   downstream literatures. Five registers, no counterfactual, no downstream-literature
   inventory. Keep only the computed fact C4.
4. **The event classification taxonomy as evidence.** reporting_only,
   phenomenon_linked and undocumented are documentary judgements that the paper's own
   record says cannot be contradicted by data. Report as a declared coding scheme with a
   stated inter-coder limitation. The lifecycle_mechanical branch alone is retained,
   mechanised, as C12.
5. **The Dutch within-month method identity as classification evidence.** It cannot
   discriminate reporting_only from phenomenon_linked for a field only the new method
   computes, and it binds materially in one of 120 months. Retain descriptively, claim
   nothing from it.
6. **All permutation p-values, the Bonferroni arithmetic, the HAC Wald statistics as
   evidence for the breaks, and all "statistically detected break" language.** Replaced
   by C7, which states the degeneracy as the finding.
7. **The mortgage-application manufactured jump of +15.25 pp as a demonstration row.**
   Two annual points, no 2017 counterpart field, and R2's unanswered confound that the
   2018 file carries reverse-mortgage and open-end flags on every record while reverse
   mortgages are age-restricted, which bears directly on the demonstration field. HMDA
   survives as a schema census only, C9.
8. **The mortgage-performance manufactured jump of +0.23 pp as a demonstration row.**
   It is smaller than its own witness's 1.03 pp movement. Its warrant is the structural
   zero, which is C2's material, and the jump adds nothing.
9. **All novelty and priority claims**: "first cross-register quantification",
   "generalises", any "first". Programme rule, and UK-12's lesson.
10. **Cross-country reach as a claim.** Four countries and five registers is a coverage
    statement in the data section, not a finding.
11. **Witness break dates as identified.** Already conceded in round 2; remove the
    dates rather than footnote them.
12. **Least-favourable-cut values presented as abstract-carrying statistics.** They are
    a sensitivity range and belong in a table, not in the abstract as if they were
    estimates.

### 3.4 Claims dropped as untestable, with no decorative attack registered

Protocol section 2: an untestable confound is an honest and publishable limitation.

- **The documentary classification of any single event as upgrade-born rather than
  policy-coincident.** No configuration of the register can contradict a reading of a
  release note. Reported as a limitation, in terms, in the methods section.
- **The rename-adjusted mortgage-application count of 58 births and 5 deaths.** No
  rename map exists in the pipeline; it is a documentary judgement. C9 claims only the
  name-level counts.
- **Same-construct equivalence of the two French generations' area definitions in
  general.** The registers do not overlap outside the transition months. A11 tests it
  exactly where it is testable and the rest is declared.

---

## 4. TASK THREE. The register. One attack per kept claim

Shared conventions, fixed here so each entry is short.

- Python only, shared venv
  `05-paper-workspaces/_shared-credit-data/.venv/bin/python`, SEED = 0, deterministic,
  no pip installs.
- **D1**, the paper's Section 4.1 estimator: the difference of post-event and pre-event
  segment means of the monthly within-month populated share, taken inside a local window
  of 36 months either side of the event month, in percentage points.
- **sup-F**: single-shift mean-break test, 15 per cent trimming, Andrews, applied
  identically everywhere in this register.
- **Populated** means non-null and not the empty string and not a whitespace-only
  string. Register-specific sentinels (`Exempt`, `NA`, `9999`) count as populated and
  are reported separately; no other coalescing.
- Sources: Freddie SFLLD at `02-datasets/Freddie Data/`, streamed through
  `_shared-credit-data/code/gse_freddie.py`; E&W EPC at
  `02-datasets/data/raw/epc/certificates-YYYY.csv`; HMDA at `data/raw/hmda/`; ADEME via
  the data-fair aggregation API; EP-Online at `data/raw/ep-online/v20260701_v4_csv.zip`.
- Documented event dates come from `results/schema_chronology.json` and from nowhere
  else. No attack may take an event date from a population series.

---

### A1. Against C1. Confound: the shift is the phenomenon, not the instrument

**Computation.** For each of the three monthly registers compute D1 for the
demonstration field and D1 for its same-construct witness over the identical 36-month
window. Witnesses, fixed here, no substitution permitted:

- certificate register: share of certificates whose `mainheat_description` matches the
  case-insensitive regular expression `mains\s*gas|main\s*gas`;
- French register: share of certificates carrying a non-null floor area under either
  generation's name, `surface_thermique_lot` or `surface_habitable_logement`;
- Dutch register: share of certificates carrying a non-null `Energieklasse`.

Statistic per register: `G = |D1_field| - |D1_witness|`, in pp. Print D1_field,
D1_witness and G for all three.

**Falsification condition.** A register is OVERTURNED if `|D1_witness| >= 20.0` pp or
if `G < 40.0` pp. WEAKENED if `40.0 <= G < 55.0` with `|D1_witness| < 20.0`. SURVIVES
if `G >= 55.0` and `|D1_witness| < 20.0`. **C1 as a whole is OVERTURNED if any one of
the three registers is OVERTURNED**, WEAKENED if any is WEAKENED and none OVERTURNED.

**CONTROL-FALSE.** Synthetic monthly panel, 120 months, 200,000 rows per month, event
at month 61. A genuine phenomenon moves from 0.10 to 0.85 at the event. The
demonstration field records it and so does the witness: field share equals the
phenomenon share, witness share equals the phenomenon share plus N(0, 0.005). Expected
D1_field about +75 pp, D1_witness about +75 pp, G about 0, `|D1_witness| >= 20`. Must
return OVERTURNED.

**CONTROL-TRUE.** The same panel, but the field is instrument-born: 0.000 before the
event and 0.850 after, while the witness tracks a constant phenomenon at 0.820 with
N(0, 0.005) noise and a genuine linear drift of -2 pp across the window. Expected
D1_field about +85 pp, D1_witness about -2 pp, G about 83. Must return SURVIVES.

*Note on U6.* The threshold `|D1_witness| >= 20.0` is attainable by every witness in
the set: each is a share that could fall 20 points if the phenomenon moved, and
CONTROL-FALSE realises it. The old condition, that the witness must move as much as the
jump, is not registered here.

---

### A2. Against C2. Confound: the 2014-01 onset is cohort seasoning, not a calendar backfill

**Computation.** Enumerate every vintage file present under `02-datasets/Freddie Data/`
programmatically from the directory listing; do not accept a list. For each vintage
compute the first calendar month in which `borrower_assistance_status_code` is
populated, and the loan age in months at that point (first populated calendar month
minus the vintage's origination month). Partition vintages by whether their origination
year is at or before 2013.

Report two statistics over the vintages originated at or before 2013:

- `n_distinct` = the number of distinct first-populated calendar months;
- `b` = the ordinary-least-squares slope of first-populated calendar month, expressed
  in months since 1999-01, on origination year, with a 95 per cent interval.

Also print the same two statistics over ALL vintages, and the loan-age distribution, so
the restriction is visible rather than assumed.

**Falsification condition.** OVERTURNED if `n_distinct >= 2` among the vintages
originated at or before 2013, or if `|b| >= 1.0` months per origination year with an
interval excluding zero. WEAKENED if `n_distinct = 1` and `0.25 <= |b| < 1.0`.
SURVIVES if `n_distinct = 1` and `|b| < 0.25`.

**CONTROL-FALSE.** Synthetic 27-vintage panel with the same origination years and
calendar spans. The field is populated once a loan reaches age 60 months. Expected
`n_distinct` about 15 and `b` about 12.0. Must return OVERTURNED.

**CONTROL-TRUE.** The same synthetic panel with the field populated by a calendar rule,
every loan-month from 2014-01 onwards whatever the vintage. Expected `n_distinct = 1`,
`b = 0.0`. Must return SURVIVES.

*Note on the seventh unfailable candidate.* The candidate set is the whole directory
listing, the restriction to pre-2013 vintages is printed with its effect on both
statistics, and `b` is a continuous statistic that a lifecycle mechanism makes non-zero.

---

### A3. Against C3. Confound: the misdating is an artefact of one dating rule

**Computation.** For each register, derive the candidate field set programmatically:
every column whose within-period populated share crosses 1 per cent at any point in the
panel. Do not accept a field list. Apply three dating rules to each candidate:

- **R-a**: the first period at or above a 1 per cent populated share;
- **R-b**: the period of the largest absolute period-on-period change in the share;
- **R-c**: the argmax of the single-shift sup-F on the share series.

A register **passes** only if all three rules date that register's documented event to
within one period for every candidate field the chronology attributes to that event.
Statistic: `m` = number of passing registers among the four with monthly pre-event
history. The mortgage-application register is scored `no_power`, printed as such, and
excluded from the denominator, because two annual points admit no contradiction.

**Falsification condition.** OVERTURNED if `m >= 3`. WEAKENED if `m = 2`. SURVIVES if
`m <= 1`.

**CONTROL-FALSE.** Four synthetic monthly registers in which every event-attributed
column is a clean 0 to 0.9 step at exactly the documented month and no column moves by
1 pp or more at any other month. All three rules date every column correctly, `m = 4`.
Must return OVERTURNED.

**CONTROL-TRUE.** The same four registers with every event-attributed column backfilled
to a horizon 24 months before the documented event, and one column carrying an
unrelated 40 pp movement 18 months after it. Expected `m = 0`. Must return SURVIVES.

---

### A4. Against C4. Confound: the silent births are composition or accretion, not schema

**Computation.** For every queryable field of the post-2021 French register, derived
from the API schema listing and not from a list, compute the populated share by
lodgement quarter of `date_etablissement_dpe` via the `_exists_` endpoint. Define a
silent-birth candidate as a field with share below 0.5 per cent in every quarter up to
and including 2021Q4, at or above 1 per cent in at least three consecutive quarters
thereafter, and no entry within three months in `results/schema_chronology.json`.

Composition control: recompute each candidate's quarterly share within a fixed
sub-population, the modal value of `type_batiment`, using an `_exists_` query with a
`qs` filter on that value. A candidate survives if the birth pattern still holds inside
the fixed sub-population. Statistic: `k` = number of surviving candidates. Print every
candidate, its raw quarters, its within-sub-population quarters and its verdict.

**Falsification condition.** OVERTURNED if `k <= 2`. WEAKENED if `k` is 3 or 4.
SURVIVES if `k >= 5`.

**CONTROL-FALSE.** A synthetic field-by-quarter share matrix of the same shape in which
every field is either at or above 1 per cent from 2021Q3 onwards or never reaches 1 per
cent. Expected `k = 0`. Must return OVERTURNED.

**CONTROL-TRUE.** The same matrix with six fields injected as silent births at 2022Q1
that persist inside the fixed sub-population. Expected `k = 6`. Must return SURVIVES.

If the API rejects the filtered `_exists_` query, the ANALYST does not substitute an
unfiltered one: they record the rejection and return here for an appended amendment.

---

### A5. Against C5. Confound: the completeness is the method stamp restated

**Computation.** One pass over the 6,185,693 Dutch certificate rows. Classify each
certificate's `Berekeningstype` into `old` or `new` by whether the value names NTA 8800;
print the distinct values and their mapping. Cross-tabulate populated status against
that family for three fields: `EnergieIndex` (the retired field), `Energieklasse` (a
field present under both families) and `Energiebehoefte` (a born field). Report
`p_old` and `p_new` for each.

**Falsification condition.** OVERTURNED if `EnergieIndex` gives `p_old < 0.95` or
`p_new > 0.01`; **also OVERTURNED if `Energieklasse` gives `p_new <= 0.01`**, because
that would show the cross-tabulation is reading the stamp rather than the field.
SURVIVES if `EnergieIndex` gives `p_old >= 0.95` and `p_new <= 0.01` and
`Energieklasse` gives `p_new >= 0.90`.

**CONTROL-FALSE.** Synthetic certificate file, one million rows, in which `EnergieIndex`
is populated on 60 per cent of old-method and 30 per cent of new-method certificates
and `Energieklasse` on 99 per cent of both. Must return OVERTURNED.

**CONTROL-TRUE.** The same file with `EnergieIndex` on 99 per cent of old and 0 per
cent of new, and `Energieklasse` on 99 per cent of both. Must return SURVIVES.

The pooled 49.13 to 0.04 contrast is not a claim and is not tested; it is reported as
the pooled artefact the claim is about.

---

### A6. Against C6. Confound: the coincidence is chance

**Computation.** Three derived sets, none of them listed.

1. Movement set: run sup-F on the within-month populated-share series of every one of
   the 42 Dutch columns; keep every event whose segment-mean jump is 5 pp or more; label
   each documented if it is within one month of a chronology entry for this register and
   undocumented otherwise.
2. Release-change set: from `Berekeningstype`, the months in which a release first takes
   more than 50 per cent of that month's certificates.
3. Hit rate `h` = the fraction of undocumented movements falling within one month of a
   release-change month.

Null: draw 9,999 sets of `|undocumented|` months uniformly without replacement from the
120 registration months at SEED = 0, compute the hit rate of each, and report
`p_chance` = the share of draws with hit rate at or above `h`.

**Falsification condition.** OVERTURNED if `h < 0.60` or `p_chance >= 0.10`. WEAKENED
if `h >= 0.60` and `0.05 <= p_chance < 0.10`. SURVIVES if `h >= 0.60` and
`p_chance < 0.05`.

**CONTROL-FALSE.** Replace the undocumented movement months with months drawn at random
at SEED = 0 from the months that are at least two months away from any release change.
Expected `h = 0`. Must return OVERTURNED.

**CONTROL-TRUE.** Replace them with the release-change months themselves. Expected
`h = 1.0` and a small `p_chance`. Must return SURVIVES.

---

### A7. Against C7. Confound: the permutation p is not degenerate after all

**Computation.** For each of the four monthly demonstration series compute the observed
single-shift sup-F, and the sup-F of the same values sorted ascending. Report
`r = F_observed / F_sorted` for each, and print the argmax month of both.

**Falsification condition.** C7 is OVERTURNED if `r < 0.99` for any of the three
step-from-zero registers (certificate, French, Dutch), because that would mean the
observed arrangement does not attain the permutation supremum and the p carries
information after all. SURVIVES if `r >= 0.999` for all three. The
mortgage-performance register is reported separately and is expected to give `r` well
below 1; it does not enter the verdict.

**CONTROL-FALSE.** A synthetic AR(1) series, phi 0.8, 120 months, with a genuine
mid-sample mean shift of two residual standard deviations. Expected `r` well below
0.99. Must return OVERTURNED.

**CONTROL-TRUE.** A noiseless 0 to 1 step at month 61. Expected `r = 1.0` exactly. Must
return SURVIVES.

*This is the attack that retires U2 and U3. The degeneracy is no longer an unexamined
property of the battery; it is the claim, and it can be contradicted.*

---

### A8. Against C8, a null claim. Confound: the null is uninformative because the design is underpowered

**Computation.** Rebuild the forecasting comparison exactly as the paper's own trimming
rule requires: 15 per cent trimming in the real-time monitor, reset acted on at the
first admissible origin, one-step horizon, post-crisis estimation start 2011-01,
evaluation over 2014-02 to 2019-12. Report the RMSFE increase, the MAFE increase and
the Diebold-Mariano statistic with Newey-West lag 4.

Then the power arithmetic. From the observed loss differential series compute the
minimum detectable effect at 80 per cent power and a one-sided 5 per cent level, by
stationary bootstrap at SEED = 0, block length 6, 10,000 draws: find the smallest
constant added to the naive pipeline's squared errors at which 80 per cent of draws
give DM at or above 1.645, and express it as a percentage RMSFE increase, `MDE_pc`.

**Falsification condition.** The null C8 is OVERTURNED if `DM >= 1.645` at the
registered headline cut, because the effect is then real and the null false; and
**equally OVERTURNED if `MDE_pc > 40.0`**, because a design that could not have detected
a 40 per cent RMSFE increase licenses no null and the claim must be reported as
untestable rather than as a null. WEAKENED if `25.0 < MDE_pc <= 40.0` and `DM < 1.645`.
SURVIVES if `MDE_pc <= 25.0` and `DM < 1.645`.

**CONTROL-FALSE.** Add a constant of 0.006 to the naive pipeline's absolute forecast
error in every evaluated month and rerun the identical code path. Expected DM far above
1.645. Must return OVERTURNED.

**CONTROL-TRUE.** Set the naive pipeline's reset to never fire, so the two pipelines are
identical. Expected DM about 0 with `MDE_pc` unchanged. Must return SURVIVES.

*Both branches of the falsification condition matter. A null claim whose attack can only
fire when the effect is real is half an attack.*

---

### A9. Against C9. Confound: the name counts are an artefact of column-naming conventions

**Computation.** Read the two raw HMDA CSV headers. Compute new-name and
disappearing-name counts under three pre-registered normalisations:

- **N-a** raw header strings;
- **N-b** lowercase, strip, non-alphanumeric to underscore, collapse repeats;
- **N-c** N-b with every `derived_`-prefixed column removed and every column whose name
  ends `_name` removed, in both years.

Statistic: `n_new_min` = the minimum new-name count over N-a, N-b and N-c, with the
winning rule printed beside it. Print all three counts and both schema sizes.

**Falsification condition.** OVERTURNED if `n_new_min < 50`. WEAKENED if
`50 <= n_new_min < 80`. SURVIVES if `n_new_min >= 80`.

**CONTROL-FALSE.** Feed the attack two synthetic headers identical except for ten
renamed columns. Expected `n_new_min = 10`. Must return OVERTURNED.

**CONTROL-TRUE.** Feed it the real 2017 header and a synthetic 2018 header containing
the 11 shared names plus 90 names present in neither normalisation of 2017. Expected
`n_new_min = 90`. Must return SURVIVES.

---

### A10. Against C10. Confound: chronology rows are inferred from population, not documented

**Computation.** For each row of `results/schema_chronology.json` check mechanically
that it carries a non-empty `source_url`, a non-empty verbatim `quote`, a
`document_date`, and that the quote occurs verbatim, after whitespace normalisation, in
the retrieved or stored document text for that source. Then run a repository-wide
consistency sweep: for each register, grep the workspace for every event date the
chronology carries and report any file asserting a different date for the same event.
Statistic: `q` = rows failing any of the four checks, plus `d` = registers with
contradictory dates anywhere in the workspace.

**Falsification condition.** OVERTURNED if `q >= 3` or `d >= 1`. WEAKENED if
`q` is 1 or 2 and `d = 0`. SURVIVES if `q = 0` and `d = 0`.

**CONTROL-FALSE.** A copy of the chronology object with the quote stripped from four
rows and one register's date altered in a copied workspace fixture. Must return
OVERTURNED.

**CONTROL-TRUE.** A copy in which every row carries a quote that is present verbatim in
its stored source text and all dates agree. Must return SURVIVES.

*The known live instance is the certificate register's property-reference addition,
recorded as November 2020 in the identification notes and November 2021 in the paper.
The attack must find it without being told.*

---

### A11. Against C11. Confound: the union is a false repair because the two names are different constructs

**Computation.** Two parts, both required.

1. Compute D1 at 2021-07 for the union series, a certificate counting as populated if
   either `surface_thermique_lot` or `surface_habitable_logement` is populated, over the
   36-month window. Report `D1_union`.
2. Same-construct test on the overlap the registers do have. For each month from
   2021-06 to 2021-10 inclusive, retrieve from the API the median and mean of
   `surface_thermique_lot` in the old register and of `surface_habitable_logement` in
   the new register, restricted to certificates whose `date_etablissement_dpe` falls in
   that month. Report `rel_med` = the maximum over those months of
   `|median_new - median_old| / median_old`.

**Falsification condition.** OVERTURNED if `|D1_union| > 5.0` pp or if
`rel_med > 0.15`. WEAKENED if `|D1_union| <= 5.0` and `0.10 < rel_med <= 0.15`.
SURVIVES if `|D1_union| <= 5.0` and `rel_med <= 0.10`.

**CONTROL-FALSE.** Repeat part 2 with `hauteur_sous_plafond` standing in for
`surface_habitable_logement`. A ceiling height against a floor area gives `rel_med` far
above 0.15. Must return OVERTURNED.

**CONTROL-TRUE.** Repeat part 2 comparing `surface_habitable_logement` against itself on
a random half-split of the new register's rows at SEED = 0, and compute `D1_union` on a
synthetic union in which the two names are the same field renamed at the seam. Expected
`rel_med` about 0 and `D1_union` about 0. Must return SURVIVES.

*This puts R1's "the witness cannot fail" objection into a form that can fail, and it
puts the paper's own recommended remedy at risk rather than only its diagnosis.*

---

### A12. Against C12. Confound: the lifecycle label is itself a hand-coded judgement

**Computation.** Derive the lifecycle set mechanically. For each mortgage-register field
and each vintage, compute the first populated loan AGE in months and the first populated
CALENDAR month. Classify a field `lifecycle_mechanical` if the interquartile range of
first-populated age across vintages is 6 months or less AND the interquartile range of
first-populated calendar month is 24 months or more; classify it `calendar_event` if the
reverse holds; classify it `ambiguous` otherwise. Compare the derived
`lifecycle_mechanical` set against the paper's coded set, read from
`results/schema_chronology.json`. Statistic: `j` = the size of the symmetric difference.
Print both sets and every field's two interquartile ranges.

**Falsification condition.** OVERTURNED if `j >= 5`. WEAKENED if `2 <= j <= 4`.
SURVIVES if `j <= 1`.

**CONTROL-FALSE.** A synthetic 27-vintage panel carrying 14 age-triggered fields and 18
calendar-triggered fields, with the coded set supplied as 14 of the calendar-triggered
fields. Expected `j = 28`. Must return OVERTURNED.

**CONTROL-TRUE.** The same synthetic panel with the coded set supplied as the 14
age-triggered fields. Expected `j = 0`. Must return SURVIVES. The coded set is supplied
as an input in both controls and is never read back from the derivation, so the control
is not circular.

---

## 5. Adjudication

The ADJUDICATOR compares each computed statistic against the condition in section 4 and
records SURVIVES, WEAKENED or OVERTURNED. The comparison is mechanical. No judgement
about whether a finding is really fine is admissible.

Any attack whose `attack_admissible` flag is false is struck from the record together
with its claim, and the claim is reported in the manuscript as an untestable confound.

Paper-level outcome, fixed here:

- **C1, C2 and C3 are the paper.** If any of the three is OVERTURNED the paper does not
  stand as a cross-register measurement result and must be rewritten around whatever is
  left.
- C7 and C10 are integrity claims. An OVERTURNED verdict on either is a withdrawal, not
  a revision.
- C4, C5, C6, C9, C11 and C12 are supporting. Two or more OVERTURNED among them means
  the supporting census is withdrawn and the paper is the three demonstrations plus the
  join.
- C8 is a null and carries no weight either way; OVERTURNED on the `MDE_pc` branch means
  the forecasting leg leaves the paper entirely.

---

## 6. Amendments

Append below this line with a date and a reason.

### Amendment 1, 2026-08-06. Two further unfailable mechanisms, named so they are not rebuilt

Reason: a second ADVERSARY pass over the same record, run blind to `code/` and
`results/`, reproduced U1 to U6 independently and found two further devices that are
presented as checks and cannot return an adverse answer. Section 2 is not rewritten;
these are recorded here as U8 and U9. Neither adds a claim and neither changes a
falsification condition above.

**U8. The serial-correlation-robust check: a threshold outside the attainable range,
on a candidate set truncated to the two cases that cannot fail it.** `RESULTS.md`
reports HAC Wald statistics of 10,086 and 51,090 against a chi-square(1) five per cent
threshold of 3.841, on jumps of 17 and 44 residual standard deviations. A shift of
that size cannot fail a Wald test at any HAC lag, and the paper says as much when it
calls the conclusion p-independent. The check is run on the certificate and French
registers only. The one register whose permutation p is conceded not to be
serial-correlation-robust, the mortgage-performance leg, is excluded from the check by
hand and routed to a different warrant. Mechanism: **a candidate set truncated to
exclude the only case that could lower the answer**, which is the UK-35 defect class,
combined with a threshold three to four orders of magnitude below the statistic.
Disposition: no repair. The HAC statistics are already dropped as evidence at drop
item 6 of section 3.3, and no attack in section 4 consumes them.

**U9. The least-favourable-cut re-run: a factorial truncated in the dimension that
would lower the number.** The rule is described as applied "mechanically over every
dimension the pipeline varies" and yields 22 magnitude cells. Five registers by two
estimators by three window half-widths is already 30, so the 22 cells are a
hand-assembled non-rectangular set. The demonstration-field dimension is varied inside
the Dutch register only, where all ten clean-set fields are swept; in the other four
registers the demonstration field is fixed at one hand-named column. The candidate
space is further restricted upstream by U4, because the phenomenon_linked and
lifecycle_mechanical branches remove fields from the pool by documentary judgement
before any minimum is taken. A minimum over a hand-restricted set is not a
least-favourable cut. Mechanism: **a factorial truncating the dimension that would
lower the number**, exactly the wave-3 finding's decisive instance, recommitted one
level down inside the fix for it.
Disposition: drop item 12 of section 3.3 already removes least-favourable values from
the abstract. Adding to that, as a binding constraint on the ANALYST: **no attack in
section 4 may report a minimum, maximum or least-favourable value over a set that was
not enumerated programmatically from a directory listing, an API schema listing or a
file header, and every such report prints the enumeration, its cardinality and the
winning cell.** A1's witnesses and A6's release-change months are the only fixed lists
in this register; both are single named columns rather than selected extrema, and both
are covered by their own two-sided controls.

**Consequence for admissibility.** No change. A1 to A12 stand as registered, with
their thresholds unaltered. U8 and U9 are recorded because the two-sided control gate
of section 1 would catch them and the register should say which mechanisms it is
catching.

**Housekeeping, not a protocol matter.** A byte-identical stale copy of this register
sits beside it as `ATTACK-REGISTER-V2 2.md`, dated 2026-08-06 11:52. It is not a second
register and must not be edited or cited. `ATTACK-REGISTER-V2.md` governs.
