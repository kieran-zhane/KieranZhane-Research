# UK-41 attack register, adversarial protocol v2

Written 2026-08-06 by the ADVERSARY role. Append-only from this point. Amendments are
appended with a dated reason and never overwrite a registered line.

Blind status: this register was written from SPEC.md, STAGE0.md, RESULTS.md,
data/raw/MANIFEST.md, references/VERIFICATION.md, manuscript/MANUSCRIPT.md and the
parquet column schemas of data/processed/panel/. No attack script, no results/*.json and
no headline-computing script was opened.

House rules binding on the ANALYST: public data only, shared venv, SEED=0, deterministic,
no pip installs, real computed numbers only, British spelling, zero em dashes and en
dashes, no git commands.

---

## Part 0. Diagnosis of the three attacks that could not fail

Recorded first because the same defect is otherwise rebuilt.

**U1. The address-artefact arm (Section 4.2 confound two, Section 5.4, Table 5).**
Registered as an attack on the headline, reported as the paper's first-class result. It has
no falsification condition anywhere in the record: no value of the wedge omega would have
contradicted anything. A large wedge is written up as the measurement finding; a small
wedge would have been written up as the join being innocuous. Worse, omega is nonzero with
probability one by construction: 12.40 per cent of exposed rows are reassigned and 5.23 per
cent cross the treatment boundary, so two different subpopulations are being averaged and
they cannot give the same rate. The materiality yardstick, wedge divided by MDE, was chosen
after the number was seen, and its denominator falls as the square root of the exposed
count, so any cohort of modest size yields a ratio near or above one. Defect class: an
attack with no pre-registered verdict mapping, whose statistic is nonzero by algebraic
necessity, and which is simultaneously the result it is supposed to attack. This is the
wave-3 defect in its purest form, one process owning both a result and the attack on it.

**U2. The least-favourable-cut claim, "no defensible cut turns the flood insolvency
response significantly positive" (Section 5.3, Table 4).**
Two independent reasons it cannot fail. First, the candidate space is a hand-written list of
seven rows drawn from a space the pipeline actually varies along at least six dimensions
(cohort, clean versus all, control definition, horizon, join, matching rung), which is of
the order of hundreds of cells. Protocol rule: candidate sets are derived, not listed.
Second, and decisive, the word "defensible" is a post-hoc hand-applied filter. Exactly one
cut in the grid came out significantly positive, and that cut was relabelled indefensible
after it was seen. The rule is therefore: any cut that fails the claim is by that fact not a
defensible cut. No possible grid could overturn the claim.

**U3. The never-ever-certified control cut (+3.017 per 1,000, CI excluding zero).**
Both branches confirm the paper. Had the cut come back null, it would have corroborated the
headline null. It came back strongly positive, and was written up as "a demonstration of
attack 1, not a survivor of it". An attack whose every outcome supports the claim is not an
attack. The verdict mapping was written after the number, in prose, with no pre-registered
threshold on the urban composition share that is used to disqualify it.

**U4, recorded as a fourth candidate.** The RQ4 administrative-lag audit, "the timing
artefact is second-order at this horizon, first-order only below roughly one year"
(Section 5.7). The verdict follows from an arithmetic inequality between a lag quantile
(median 33 days, p95 188 days) and the window length (730 days). No estimate is ever
recomputed with the certification date as the anchor instead of the event date, so nothing
about the headline could have moved. The "roughly one year" threshold is asserted, not
computed. Claim dropped below rather than re-attacked.

---

## Part 1. Pruning decision

The claim set of 78 is cut to six. The three grounds for cutting are: the claim is not
separable from a claim already kept; the claim's own numbers do not support it; or the
confound behind it is untestable on open data, which protocol section 2 treats as an honest
and publishable limitation rather than a claim.

### Kept, six claims

- **C1 Artefact.** The frozen open three-register panel uk41-panel-1.0.0 reproduces at the
  stated scale from the raw registers, and its universe filter does not itself create the
  exposed-versus-control contrast.
- **C2 Misassignment.** Among exposed flood-2023 establishments, 12.40 per cent have a legal
  seat in a different commune and 5.23 per cent have it inside the control set, and this is
  real geographic displacement rather than commune-code granularity.
- **C3 Wedge magnitude.** The identical S3-matched estimand computed on the seat join
  differs from the establishment join by at least 0.32 per 1,000 in every cohort, by more
  than reassigning the same share of rows at random would produce.
- **C4 Wedge sign.** The displacement is not single-signed: positive for both flood cohorts
  and negative for drought.
- **C5 The null.** The flood-2023 matched excess is -0.04 per 1,000 with a 95 per cent
  interval of -0.70 to +0.58, and the upper bound on any excess is +0.58 per 1,000.
- **C6 Closure margin.** The broader administrative-closure margin agrees with the
  insolvency null, at -2.46 per 1,000 (-7.17 to +1.87).

### Dropped before testing

- **Drought subsidence as a suggestive positive.** Its own difference-in-differences,
  +0.265 with an interval of -0.02 to +0.57, does not clear its own attack, and it is one of
  several perils examined with no multiplicity control. Report the number in a robustness
  table with no claim attached.
- **"No defensible cut turns the response significantly positive", and the +0.48
  least-favourable cut.** Unfailable as constructed (U2). If a grid is reported it must be
  enumerated programmatically over the dimensions the pipeline varies, printed in full, with
  no adjective attached to any row.
- **The MDE precision claim, "the design can exclude an excess of half a case per
  thousand".** It is inconsistent with the paper's own inference. The bootstrap interval has
  a half-width of about 0.64 per 1,000, so an 80 per cent power MDE consistent with it is
  near 0.9, not 0.43. The registered MDE formula clusters the control arm but takes the
  exposed arm as plain binomial, which understates it. The bound on the null must be quoted
  from the interval, +0.58, not from the MDE.
- **The whole RQ4 administrative-lag claim** (U4), unless the ANALYST actually recomputes
  the headline anchored on date_signature_arrete instead of date_debut. If that is run it
  becomes a new claim with its own registered attack; it is not registered here.
- **The sector composition table read as a finding** (twelve NAF rates with intervals). This
  is a descriptive appendix table. Demoting it removes roughly a quarter of the claim count
  at no cost.
- **"The sign flips for flood-2022", +0.182 on the physical join against -0.160 on the seat
  join.** Both estimates span zero and span each other. A flip between two point estimates
  that are individually indistinguishable from zero is not a finding. C4 keeps the part that
  is measurable, which is the sign of the wedge itself.
- **"A seat-only register would have reported certified flooding as protective."** The
  -0.36 has an interval of -1.15 to +0.40. The defensible form is that the point estimate
  would have carried a protective sign, and that belongs inside C3, not as its own claim.
- **The compensation reading, that universal legal compensation holds firms in place.** No
  payout, claim or settlement variable exists in any of the three open registers, so the
  confound cannot be tested at all. Dropped as a claim and stated as a limitation. This is
  the one this register names explicitly under protocol section 2: an untestable confound is
  an honest and publishable limitation, not a decorative attack.
- **External reach of the wedge to other registers, outcomes, perils and jurisdictions.**
  Untestable inside this data. Stated as a limitation.

---

## Part 2. Registered attacks

Common implementation notes, binding on all six.

1. All integer date columns in the frozen panel are day offsets. Pin the epoch once by
   checking that catnat_acts.deb_days minimum and maximum map to 1982-08-15 and 2026-05-09;
   record the pinned epoch in the run log before any attack number is computed.
2. The S3 cell definition (NAF section by age band by commune-size band) must be the one
   already implemented in the headline script, verified by reproducing 310 populated cells
   on the flood-2023 clean establishment cut. Record the definition verbatim in the log. Do
   not redefine it.
3. All intervals are the seeded commune-cluster bootstrap over 400 draws, SEED=0,
   resampling whole communes, as in the headline.
4. Every attack prints, beside its verdict, the exact statistic and the registered threshold
   it was compared against.
5. Both positive controls are mandatory and run before the attack's real result is
   admissible. If either control returns the wrong verdict, the attack is deleted from the
   register and the claim is dropped, per protocol section 2.

---

### A1, against C1 (artefact and universe filter)

**Confound.** The universe keeps 22,294,044 of 43,700,154 census rows, 51.0 per cent, and
7.84 per cent of rows are dropped for a missing creation date alone. If that missingness is
correlated with commune type or with the outcome, the exposed-versus-control contrast is a
filter artefact rather than a measurement.

**Computation.** Build a permissive universe that is identical to the frozen one except that
rows excluded only for a missing creation date are reinstated and placed in an explicit
"age unknown" band, giving the S3 cell cross one extra age level. Recompute the flood-2023
clean S3-matched establishment excess on the permissive universe, with its commune-cluster
interval. Call it Delta_perm; the frozen value is Delta_frozen = -0.040 per 1,000. Report
Delta_perm, Delta_perm minus Delta_frozen, the reinstated row count, and the reinstated
share separately for exposed and control communes.

**Falsification condition.** OVERTURNED if |Delta_perm minus Delta_frozen| > 0.43 per 1,000,
or if the 95 per cent interval on Delta_perm excludes -0.040. WEAKENED if
|Delta_perm minus Delta_frozen| is in (0.20, 0.43]. SURVIVES if it is 0.20 or less and the
interval covers -0.040.

**Positive control, claim false, must return OVERTURNED.** From the frozen universe, take
exposed-commune rows that carry an opening event in the post window and move a SEED=0 random
40 per cent of them into the missing-creation-date state, so the frozen filter excludes them
and the permissive filter reinstates them. This makes the filter outcome-dependent inside
the exposed arm only, and the two universes must then disagree by roughly 3 per 1,000.

**Positive control, claim true, must return SURVIVES.** From the frozen universe, impose
missing creation dates completely at random at the same overall 7.84 per cent rate,
independent of commune, cell and outcome. The two universes must agree within sampling
noise.

---

### A2, against C2 (misassignment share)

**Confound.** The seat-elsewhere share may be commune-code granularity rather than
geographic displacement: Paris, Lyon and Marseille arrondissement codes, communes nouvelles
merged between the SIRENE vintage of 2026-07-01 and the GASPAR vintage of 2026-07-08, and
Corsican 2A and 2B recoding all make two codes differ for the same place.

**Computation.** On exposed flood-2023 clean rows compute m, the share with
siege_commune not equal to commune, and x, the share with siege_commune in the 22,910
control communes. Then compute corrected m and x after two collapses applied together:
(i) map arrondissement codes 751xx to 75056, 6938x to 69123 and 132xx to 13055 on both the
establishment and the seat commune; (ii) drop rows where either commune or siege_commune is
absent from commune_size.parquet, which is the live INSEE code list of the same vintage, and
report that dropped count separately. Report m, x, m_corrected, x_corrected and the
arrondissement-only and stale-code-only contributions.

**Falsification condition.** OVERTURNED if x_corrected < 0.030 or m_corrected < 0.080.
WEAKENED if x_corrected is in [0.030, 0.040). SURVIVES if x_corrected is 0.040 or more and
m_corrected is 0.080 or more.

**Positive control, claim false, must return OVERTURNED.** Build a synthetic exposed set of
the same size in which 15 per cent of rows sit in a Paris parent commune with their seat in
a Paris arrondissement code and every other row has seat equal to establishment commune.
Raw m is about 0.15 and x is about 0.15, but m_corrected and x_corrected are both 0.

**Positive control, claim true, must return SURVIVES.** Build a synthetic exposed set in
which 13 per cent of rows have their seat set to a control commune drawn at random from
controls.json in a different department, and the rest have seat equal to establishment
commune. m_corrected and x_corrected must both be about 0.13.

---

### A3, against C3 (wedge magnitude). The decisive attack.

**Confound.** The wedge may be nothing to do with the seat concept. Reassigning any 12.4 per
cent of exposed rows out of the cohort moves a matched excess, and the paper never computed
a paired interval on the wedge itself, only two overlapping marginal intervals.

**Computation.** Two parts, both required.
(a) Paired commune-cluster bootstrap on omega. For 400 SEED=0 draws, resample whole communes
and recompute both Delta_etab and Delta_siege on the same resample, taking
omega_b = Delta_etab minus Delta_siege. Report the paired 95 per cent percentile interval on
omega for each of flood-2023, flood-2022 and drought-2022.
(b) Random-reassignment null. For 400 SEED=0 draws, construct a pseudo-seat commune by
permuting the destination seat communes across the misassigned exposed rows, so the marginal
distribution of destinations and the misassignment share are preserved but the link between
a row's own covariates and outcome and its destination is broken. Recompute the full
S3-matched excess on each pseudo-seat join to get omega_b_null, and report the two-sided
p-value, the share of draws with |omega_b_null| at least |omega_observed|.

**Falsification condition.** OVERTURNED if the paired interval on omega includes 0 in two or
more of the three cohorts, or if p > 0.10 for flood-2023. WEAKENED if the paired interval
includes 0 in exactly one cohort and p is 0.10 or less. SURVIVES if the paired interval
excludes 0 in all three cohorts and p is 0.10 or less for flood-2023.

**Positive control, claim false, must return OVERTURNED.** Set siege_commune equal to
commune for every row, then relabel a SEED=0 random 12.4 per cent of exposed rows so their
seat is a uniformly drawn control commune, independent of covariates and outcome. The true
wedge is 0 in expectation, so the paired interval must cover 0 and p must be large.

**Positive control, claim true, must return SURVIVES.** Set siege_commune equal to commune
for every row, then relabel as seat-elsewhere exactly the exposed rows carrying an opening
event, topped up at random to reach 12.4 per cent, sending them all to control communes.
This removes the high-outcome rows from the seat-join exposed arm by construction and
produces a true wedge of at least 1.0 per 1,000. The paired interval must exclude 0 and p
must be small.

---

### A4, against C4 (wedge sign not single-signed)

**Confound.** With three cohorts and overlapping intervals, a sign difference between the
flood and drought wedges is cheap. It may be sampling noise.

**Computation.** From the same 400 paired draws as A3(a), compute
D_b = omega_b(flood-2023) minus omega_b(drought-2022) on each draw, using the same resampled
commune set across both cohorts where communes are shared and independent resamples where
they are not, recorded either way in the log. Report the 95 per cent percentile interval on
D and the share of the 400 draws in which sign(omega_b flood-2023) is not equal to
sign(omega_b drought-2022).

**Falsification condition.** OVERTURNED if the 95 per cent interval on D includes 0, or if
the sign-disagreement share is below 0.90. WEAKENED if the interval excludes 0 and the
sign-disagreement share is in [0.90, 0.95). SURVIVES if the interval excludes 0 and the
sign-disagreement share is 0.95 or more.

**Positive control, claim false, must return OVERTURNED.** Apply the A3 claim-false
relabelling to both cohorts, so both true wedges are 0. D must cover 0 and the
sign-disagreement share must be near 0.50.

**Positive control, claim true, must return SURVIVES.** Apply the A3 claim-true relabelling
to flood-2023, sending the event-carrying rows out of the exposed arm so its wedge is about
+1.0, and the mirror-image relabelling to drought-2022, sending event-free rows out so its
wedge is about -1.0. D must exclude 0 and sign disagreement must be near 1.00.

---

### A5, against C5 (the precise null)

**Confound.** The manuscript itself names the two: intensity dilution, because all flood
acts are pooled into a binary indicator while the nearest neighbour finds effects only in
intense week-long events; and control contamination, because the control is defined only by
the absence of a 2021 to 2025 act and can contain recently certified or neighbouring
communes. Both bias the estimate toward zero, in the same direction, so they do not cancel.

**Computation.** Three cuts. Note that the frozen catnat_acts.parquet carries deb_days and
arr_days but not the event end date, so cut (a) requires re-reading date_fin from the raw
member file catnat_gaspar_2026-07-08.csv inside gaspar.zip and joining on code_commune,
lib_risque_jo and date_debut. No new download.
(a) Intensity split. duration = date_fin minus date_debut plus one, in days. Split the 845
clean flood-2023 communes into long, meaning maximum act duration of 7 days or more, and
short. Recompute the S3-matched establishment excess with its interval on each, and report
Delta_long, Delta_short, their commune counts and the paired difference.
(b) Recent-past contamination purge. Drop from the 22,910 control communes every commune
with any CatNat act of any peril in 2016 to 2020, computable directly from
catnat_acts.parquet, and recompute Delta with its interval. Report the surviving control
commune count.
(c) Departmental spillover purge. Drop from the control set every commune whose department
contains at least one flood-2023 certified commune, and recompute Delta. Pre-declared
escape: if fewer than 2,000 control communes survive, record the cut as NOT COMPUTABLE with
the surviving count and do not report a number. That escape is registered now, in advance,
precisely so it cannot be invoked selectively later.

**Falsification condition.** OVERTURNED if any computable cut yields Delta > +0.58 per 1,000
with a 95 per cent interval excluding zero. WEAKENED if any computable cut yields
Delta > +0.58 with an interval including zero. SURVIVES if every computable cut yields
Delta of +0.58 or less.

**Positive control, claim false, must return OVERTURNED.** In the frozen universe, for
exposed rows in long-duration communes only, convert a SEED=0 random 0.3 per cent of
event-free rows into rows carrying a post-window opening event, which plants a true excess
of about +3.0 per 1,000 in that stratum alone. Cut (a) must find it.

**Positive control, claim true, must return SURVIVES.** Plant nothing, and instead permute
the long-versus-short duration label at random across the 845 clean communes, SEED=0, so the
split carries no information. Neither stratum may cross the threshold. This control also
guards against the split manufacturing significance through multiplicity.

---

### A6, against C6 (closure margin)

**Confound.** closure_days derives from the current-vintage dateDebut, which for a closed row
is the start of the current administrative period rather than a verified cessation date, and
SIRENE administrative closure includes voluntary deregistration, establishment relocation
and bulk administrative tidying. If dating quality or closure composition differs between
exposed and control communes, the agreement of the closure margin with the insolvency null
is an artefact.

**Computation.** Three parts.
(i) Bulk-dating signature. Among post-window closures, compute the share whose closure date
falls on 1 January and the share falling on the first of any month, separately for the
exposed arm and the matched control arm. Report both differences in percentage points.
(ii) Restricted closure outcome. Recompute the matched closure excess counting a closure
only when the parent legal unit is also ceased in ul_slim.parquet
(etatAdministratifUniteLegale equal to C), which removes relocations and reorganisations of
establishments inside surviving firms. Report Delta_restricted with its commune-cluster
interval, against the frozen Delta_closure of -2.46 per 1,000.
(iii) Report both side by side with the counts.

**Falsification condition.** OVERTURNED if Delta_restricted falls outside the frozen interval
[-7.17, +1.87], or if the 1 January share differs between exposed and control arms by more
than 5.0 percentage points. WEAKENED if Delta_restricted is inside that interval but its own
95 per cent interval excludes -2.46. SURVIVES otherwise.

**Positive control, claim false, must return OVERTURNED.** Re-date a SEED=0 random 20 per
cent of exposed post-window closures to just before the post-window start, so exposed
closures are systematically under-counted in the post window while control closures are not.
Delta_restricted must move outside the frozen interval.

**Positive control, claim true, must return SURVIVES.** Re-date the same 20 per cent share
symmetrically in both the exposed and the matched control arms, so the perturbation is
common. Delta_restricted must stay inside the frozen interval.

---

## Part 3. Standing instructions to the ANALYST and the ADJUDICATOR

- The ANALYST may not alter any falsification condition. If an attack cannot be implemented
  as written, record why and return to the ADVERSARY, who appends an amendment with a
  reason. Silent substitution of a different cut is the defect this protocol exists to stop.
- Run both positive controls before the real result on every attack. Print all three
  verdicts together. An attack whose claim-false control returns SURVIVES, or whose
  claim-true control returns OVERTURNED, is non-discriminating: delete it from the register
  and drop the claim.
- The ADJUDICATOR reads a number and a threshold and records SURVIVES, WEAKENED or
  OVERTURNED. No judgement about whether the finding is really fine is admissible.
- If C3 is OVERTURNED, the paper has no first-class result and the honest outcome is a data
  descriptor plus a null, aimed at the measurement ladder (Data and Policy, then Journal of
  Business and Economic Statistics, then Economics Letters), not at the Journal of Financial
  Stability. On the record already in the workspace, with the substantive arm occupied by
  Banque de France working paper 1047 and the establishment-versus-headquarter contrast in
  France already asserted in working paper 1022, that is the more likely outcome, and it is
  an acceptable one.
- Withdrawal is a repository-wide operation. When a claim is dropped, grep the whole
  workspace, including the manuscript, RESULTS.md and any figure caption, for its
  distinctive numbers and phrases and report every surviving instance. The numbers to sweep
  for on the drops already made in Part 1 are: 0.43 as an MDE-based bound, +0.48 and the
  phrase "least-favourable" or "defensible cut", +0.265 and the drought "marginal" reading,
  the sign-flip sentence for flood-2022, the Companies House "protective" sentence, and the
  administrative-lag "one year" threshold.

---
---

# AMENDMENT, ROUND 2. Appended 2026-08-06 by a second ADVERSARY.

Nothing above is altered. This block is appended under the append-only rule in the header.

Why it exists. Round 1 of this register was written, run (attacks/V2-RUN.md) and adjudicated
(00-strategy/WAVE3-V2-OUTCOME.md). Outcome: C1 dropped, C2 survives, C3 dropped, C4
overturned, C5 survives, C6 survives. Two of six registered attacks were inadmissible on
their own two-sided controls. The paper as it stands is a data descriptor plus a null, and
three out-of-register errors are still live in RESULTS.md and the manuscript. Round 2
re-prunes against the adjudication and registers four attacks on the four claims that should
survive into the manuscript.

Blind status of this amendment: written from SPEC.md, STAGE0.md, RESULTS.md,
data/raw/MANIFEST.md, the parquet schemas of data/processed/ and data/processed/panel/, and
the two protocol documents. Also read, and declared: attacks/ATTACK-REGISTER-V2.md (round 1,
to avoid overwriting it) and attacks/V2-RUN.md (the adjudication record, which protocol
section 1 makes the ADJUDICATOR's output and which this role must see in order to prune
against it). No attack script under code/v2/, no results/*.json and no headline-computing
script was opened.

---

## Part 0R. Diagnosis, round 2, of the three v1 attacks that could not fail

Independent of Part 0 above and in agreement with it on U1 to U3. Recorded again because the
diagnosis is the transferable output and because round 1 produced empirical confirmation of
two of the three.

**D1. Attack 2, the address artefact, RESULTS.md sections "Attack 2" and "What the abstract
can carry".** Presented simultaneously as the attack on the headline and as the paper's
first-class result. It carries no falsification condition anywhere in the record. There is no
value of the wedge omega that would have contradicted anything: a large omega is written up
as the measurement finding, a small omega would have been written up as the join being
innocuous. Underneath the missing verdict mapping sits an algebraic identity. The two
estimands are computed over two different subpopulations, because 12.40 per cent of exposed
rows are reassigned and 5.23 per cent cross the exposed-control boundary, so omega is nonzero
with probability one and its expected size is set by the reassignment share, not by the seat
concept. The materiality yardstick, omega divided by MDE, was selected after the number was
seen, and its denominator falls as one over the square root of the exposed count, so almost
any cohort yields a ratio near one. Defect class: **algebraic identity, plus an absent
verdict mapping, plus the attack and the result being the same object.** Round 1 confirmed it
numerically: permuting destination communes across the same 45,530 misassigned rows
reproduces 89 per cent of the observed wedge.

**D2. The least-favourable-cut claim, RESULTS.md "No defensible cut turns the flood
insolvency response significantly positive", Table 4, seven rows.** Two independent reasons
it cannot fail. First, the candidate set is written by hand: seven rows drawn from a space the
pipeline demonstrably varies along at least six dimensions, being cohort and peril year, clean
versus all communes, control definition, horizon of one, two or three years, join concept, and
matching rung S0 to S3. That is of the order of hundreds of cells, and protocol section 3
forbids hand-written candidate lists. Second, and decisive, "defensible" is a predicate
applied by hand after the numbers are seen. Exactly one printed cut did turn significantly
positive, the never-ever-certified control at plus 3.017, and it was relabelled indefensible
after it was seen. The operative rule is therefore that any cut which falsifies the claim is
by that fact not a defensible cut. No grid, of any size, could overturn it. Defect class:
**hand-written candidate list, plus a verdict predicate applied after the number.**

**D3. Attack 1's never-ever-certified control cut, plus 3.017 per 1,000, RESULTS.md
"Attack 1".** Both branches confirm the claim. A null result would have corroborated the
headline null. A positive result arrived and was written up as "a demonstration of attack 1,
not a survivor of it". No threshold was pre-registered on the urban-composition share, the
56 per cent in the top twelve Paris arrondissements, that is used to disqualify the cut, and
the disqualification is prose written after the number. Defect class: **verdict written after
the fact in prose, with every possible outcome mapping to SURVIVES.**

**D4, recorded as a fourth.** The RQ4 administrative-lag audit, RESULTS.md Finding 4. The
verdict follows from an arithmetic inequality between lag quantiles and the 730-day window,
and no estimate is ever recomputed with date_signature_arrete as the anchor in place of
date_debut, so no headline could have moved whatever the lag distribution had been. The
"roughly one year" threshold is asserted, not computed. Round 1 additionally found the audit
computes its quantiles on 2022 flood acts, not 2023. Defect class: **arithmetic identity
presented as a robustness test, with the recomputation that would give it teeth never run.**

Common shape of all four: the statistic is guaranteed nonzero or the verdict is guaranteed
favourable, and in every case the same process owned the result and the attack on it.

---

## Part 1R. Pruning decision, round 2

The claim set of 78 is cut to four. Round 1 cut it to six; the adjudication removed three of
those and this amendment restates the survivors to what their own numbers support and adds
one claim that inverts the dead arm into a testable negative.

### Kept, four claims

- **K1 Misassignment, restated from C2.** Among exposed establishments in certified communes,
  the legal-seat commune differs from the physical establishment commune for at least 8 per
  cent of rows, and lies inside the control set for at least 3 per cent, under every
  combination of no-seat and stale-code handling and in all three certified cohorts. Quoted
  as a band, never as a point. Attack A7.
- **K2 The null, restated from C5.** Establishments in communes certified for flood in 2023
  show no detectable excess of BODACC insolvency openings in the following two years. The
  matched excess is minus 0.04 per 1,000 and the upper bound on any excess is the upper
  endpoint of the widest defensible interval, not the MDE. Attack A8.
- **K3 Closure margin, restated from C6 as a bounded null.** The broader administrative
  closure margin shows no excess either, bounded rather than signed. The phrase "if anything a
  shade less" is withdrawn: the restricted and unrestricted definitions bracket zero. Attack
  A9.
- **K4 New, replacing the dead wedge arm.** The apparent discrepancy between seat-join and
  establishment-join estimates is dominated by mechanical arm reassignment rather than by
  information in the seat address: randomly permuting destinations across the same misassigned
  rows reproduces the large majority of it, and the paired interval on the wedge covers zero.
  Attack A10.

### Dropped, round 2, in addition to every drop in Part 1 above

- **C1, the universe-filter artefact claim.** No admissible test exists: A1's claim-false
  control returned SURVIVES because reinstated rows land in an age-unknown cell present in one
  arm only and are silently dropped by the covered-cells rule. Round 1 also found the claim's
  premise false, since every missing-creation row is a long-closed establishment and only 64
  are alive at the window start. Nothing to claim. Stated as a build note, not a finding.
- **C3, the wedge as a magnitude result.** No admissible test: A3's claim-true control returned
  OVERTURNED because permuting destinations cannot change which rows leave the exposed arm
  under that construction. Protocol section 2 is explicit that this is deleted rather than
  redecorated. K4 keeps the part that is measurable and reverses the sign of the contribution.
- **C4, the wedge sign.** Adjudicated OVERTURNED. The paired interval on the flood-minus-
  drought difference covers zero and sign disagreement is 0.61 against a 0.90 floor.
- **The entire address-artefact arm as a first-class result**, in RESULTS.md, SPEC.md,
  STAGE0.md and MANUSCRIPT.md. Round 1's sweep counted 3, 3, 3 and 15 surviving lines. It
  comes out before any number leaves the workspace.
- **Every sentence resting on an MDE of 0.43 per 1,000**, 7 lines in RESULTS.md and 12 in the
  manuscript. The bootstrap standard error is 0.3356, so a two-sided 80 per cent power MDE is
  0.94. The bound is quoted from the interval.
- **The no-seat share of 0.00 per cent.** The true share is 0.183 per cent and those rows are
  currently counted as "seat differs".
- **The RQ4 lag audit in full**, which is computed on the wrong calendar year and is D4.

### Untestable, therefore stated as limitations and not as claims

Per protocol section 2 these are honest and publishable limitations, and no decorative attack
is registered for them. The compensation mechanism, since no payout, claim or settlement
variable exists in any of the three open registers, so "universal compensation holds firms in
place" cannot be tested at all. Certification endogeneity at its root, since the refusal
margin is not in the open register, re-pinned twice. External reach of any of this to other
registers, outcomes, perils or jurisdictions.

### Consequence for the ladder

Journal of Financial Stability is not reachable on four claims of this kind. The honest ladder
is Data and Policy, then Economics Letters, then the International Journal of Disaster Risk
Reduction, and the mandatory French-language sweep still stands in front of all three.

---

## Part 2R. Registered attacks, round 2

Common notes 1 to 5 in Part 2 above bind unchanged: pinned epoch, the S3 cell definition taken
verbatim and reproduced at 310 populated cells, 400 SEED=0 commune-cluster draws unless an
attack says otherwise, verdict printed beside statistic and threshold, and both positive
controls run before the real result. Two further notes bind on round 2.

6. Every grid in this amendment is enumerated programmatically from the dimensions named, and
   the script prints every cell, with the winning or extremal cell labelled, beside every
   reported number. No cell may be described with an adjective.
7. Where a claim is quoted as a band, the manuscript quotes the minimum and maximum of the
   printed grid, not a chosen cell.

---

### A7, against K1 (misassignment share)

**Confound.** The share may be an artefact of three arbitrary handling choices rather than a
property of the register: rows with no seat row at all counted inside the numerator, commune
codes absent from the live INSEE list dropped rather than merged, and a single cohort. Round 1
established that the whole A2 correction came from step (ii) dropping 5,094 rows whose
collapsed parent codes are themselves absent from commune_size.parquet, and that the surviving
x sat 0.0008 above its own WEAKENED boundary. One implementation choice is carrying the claim.

**Computation.** On exposed rows alive at the window start, for each of the three cohorts in
cohorts.parquet with clean equal to true (flood2023, flood2022, drought2022), compute m, the
share with siege_commune not equal to commune, and x, the share with siege_commune in the
22,910 communes of controls.json. Compute both under a programmatically enumerated factorial
over two binary dimensions:
  - no-seat handling: {A, rows whose SIREN has no seat row are counted as differing, which is
    the frozen behaviour; B, those rows are excluded from numerator and denominator};
  - code handling: {C, arrondissement codes 751xx map to 75056, 6938x to 69123 and 132xx to
    13055 on both concepts, then rows whose commune or siege_commune is absent from
    commune_size.parquet are dropped, which is the round-1 registered order; D, the same
    arrondissement collapse, but a collapsed pair whose parent code is absent from
    commune_size.parquet is treated as equal and the row is retained}.
That is 2 x 2 x 3 = 12 cells. Print all 12 with m, x, the row count and the dropped count.
Report m_min, m_max, x_min and x_max over the 12, and label the extremal cells.

**Falsification condition.** OVERTURNED if x_min < 0.030 or m_min < 0.080. WEAKENED if x_min
is in [0.030, 0.040). SURVIVES if x_min is 0.040 or more and m_min is 0.080 or more.

**Positive control, claim false, must return OVERTURNED.** Build a synthetic exposed set of
the same row count in which every row's siege_commune equals its own commune, except that a
SEED=0 random 20 per cent of rows sitting in a Paris, Lyon or Marseille arrondissement code
are given a seat in a different arrondissement of the same city, and a further 4 per cent are
given no seat row. All apparent misassignment is then code granularity plus missing rows, so
under handling B with D the corrected m and x are 0.000 and x_min is 0. Must OVERTURN.

**Positive control, claim true, must return SURVIVES.** Build a synthetic exposed set in which
a SEED=0 random 13 per cent of rows have siege_commune set to a control commune drawn
uniformly from controls.json in a different department, every code present in
commune_size.parquet, and no rows without a seat. m and x must be about 0.13 in all 12 cells,
so x_min is at least 0.040 and m_min at least 0.080. Must SURVIVE.

---

### A8, against K2 (the null and its bound). The decisive attack of round 2.

**Confound.** The outcome is a legal-unit event replicated onto every establishment of the
firm, but the interval is a commune-cluster bootstrap. A firm with establishments in several
communes has perfectly correlated outcome rows split across resampling units, which breaks the
independence the cluster bootstrap assumes and can make the interval too narrow. If it is too
narrow, the bound the paper quotes on the null is not a bound and the paper has no finding.
Round 1 attacked intensity dilution and control contamination but never attacked the standard
error itself.

**Computation.** All on the flood-2023 clean etablissement cut, S3-matched, point estimate
computed once on the full data and unchanged across schemes.
1. Report f, the share of exposed rows whose SIREN has establishments in more than one
   commune; g, the share of the exposed openings contributed by such SIRENs; and the mean and
   maximum number of exposed rows per SIREN.
2. Recompute the 95 per cent interval on the matched excess under three resampling schemes,
   400 SEED=0 draws each, everything else identical:
   (a) commune cluster, the frozen scheme, which must reproduce the frozen interval of
       minus 0.70346 to plus 0.57610 to three decimals or the run is void and no verdict is
       recorded;
   (b) SIREN cluster, resampling whole SIRENs with replacement within each arm and carrying
       all of a SIREN's rows;
   (c) two-way multiplier, giving each row weight w_c times w_s where w_c is an independent
       Poisson(1) draw for its commune and w_s an independent Poisson(1) draw for its SIREN,
       SEED=0.
3. Let U be the upper endpoint of each interval and U_max the maximum of the three.

**Falsification condition.** OVERTURNED if U_max > +1.50 per 1,000. WEAKENED if U_max is in
(+0.58, +1.50]. SURVIVES if U_max is +0.58 or less. Whatever the verdict, the manuscript
quotes U_max as the bound on the null and never the MDE.

**Positive control, claim false, must return OVERTURNED.** Build a synthetic exposed arm with
the same row count in which the outcome is entirely firm-driven and firms span communes:
assign every exposed row to one of 500 synthetic SIRENs, spread each synthetic SIREN's rows
uniformly at random across the 845 exposed communes, SEED=0, and give a SEED=0 random 3 per
cent of the 500 SIRENs a post-window opening, so all of that firm's rows carry it. The true
number of independent units is 500. Scheme (a) must report a narrow interval and schemes (b)
and (c) a far wider one, so U_max must exceed +1.50.

**Positive control, claim true, must return SURVIVES.** Build synthetic exposed and control
arms of the same row counts in which every row is its own SIREN, so no firm spans communes,
and draw post-window openings independently at the observed 8.61 per 1,000 in the exposed arm
and 8.65 per 1,000 in the control arm, SEED=0. All three schemes must agree within sampling
noise and U_max must be +0.58 or less.

---

### A9, against K3 (closure margin as a bounded null)

**Confound.** The closure null has never been put through either the control-contamination
purges that the insolvency null faced or the clustering correction of A8, and its two outcome
definitions disagree by 2.59 per 1,000 with the restricted interval more than twice as wide.
The claim can only be a bound, and the bound has not been established.

**Computation.** Enumerate programmatically a 2 x 3 grid of point estimates of the S3-matched
closure excess on the flood-2023 clean etablissement cut:
  - outcome: {any SIRENE closure in the post window, closure where the parent legal unit is
    also ceased in ul_slim.parquet with etatAdministratifUniteLegale equal to C};
  - control set: {primary 22,910 from controls.json; that set purged of every commune with any
    CatNat act of any peril in 2016 to 2020, from catnat_acts.parquet; that set purged of every
    commune whose department contains a flood-2023 certified commune, using the dept column of
    universe.parquet}.
For each of the 6 cells compute the 95 per cent interval under both the commune-cluster and
the SIREN-cluster bootstrap of A8, 400 SEED=0 draws, giving 12 intervals. Print all 12 cells
with their exposed and control counts. Report U_close, the maximum upper endpoint over the 12,
and label the extremal cell. Pre-declared escape, registered now so it cannot be invoked
selectively later: any cell leaving fewer than 2,000 control communes is recorded NOT
COMPUTABLE with its surviving count and takes no part in the verdict.

**Falsification condition.** The reference is 7.35 per 1,000, being 5 per cent of the exposed
base closure rate of 146.6 per 1,000, fixed now. OVERTURNED if any computable cell's point
estimate exceeds +7.35 with its 95 per cent interval excluding zero under both bootstrap
schemes. WEAKENED if any computable cell's point estimate exceeds +7.35 with an interval
covering zero. SURVIVES if every computable cell's point estimate is +7.35 or less. The
manuscript quotes U_close as the bound and attaches no direction to the point estimate.

**Positive control, claim false, must return OVERTURNED.** In the exposed arm only, convert a
SEED=0 random 1.5 per cent of establishments that survive the post window into post-window
closures, which plants a true excess of about +15 per 1,000, twice the reference. Every
computable cell must exceed +7.35 and exclude zero under both schemes.

**Positive control, claim true, must return SURVIVES.** Apply the identical 1.5 per cent
conversion symmetrically in both the exposed arm and the matched control arm, so the
perturbation is common and the true excess is zero. Every computable cell must stay at or
below +7.35.

---

### A10, against K4 (the wedge is arm reassignment, not seat information)

**Confound.** K4 asserts that the seat concept carries little information beyond the fact that
rows move arms. The confound is the opposite possibility, that the seat address does carry
outcome-relevant information and the reassignment null is simply a badly built reference
distribution. This attack must be able to detect that.

**Computation.** On the flood-2023 clean cut, with omega equal to Delta_etab minus
Delta_siege, both S3-matched.
(a) Paired commune-cluster bootstrap on omega, 400 SEED=0 draws, recomputing both estimands on
    the same resample, reported for flood-2023, flood-2022 and drought-2022. This is the one
    sub-part of round 1's A3 that passed both of its controls and it is re-registered here
    unchanged.
(b) Destination-permutation null. The misassigned set is every exposed row with siege_commune
    not equal to commune, whatever its destination. For 400 SEED=0 draws, permute the
    destination seat communes across that set, preserving the destination marginal and the
    misassignment share and breaking the link between a row's own covariates and outcome and
    its destination, recompute the full S3-matched seat-join excess, and take omega_null.
    Report the mean of omega_null, its 2.5th and 97.5th percentiles, and
    R = mean(omega_null) divided by omega_observed.

**Falsification condition.** OVERTURNED if R < 0.50, or if the paired interval on omega
excludes zero in all three cohorts. WEAKENED if R is in [0.50, 0.70). SURVIVES if R is 0.70 or
more and the paired interval covers zero in at least two of the three cohorts.

**Positive control, claim false, must return OVERTURNED.** Build a seat column in which the
destination, not the selection, drives the wedge. Set siege_commune equal to commune for every
row. Select a SEED=0 random 12.4 per cent of exposed rows independent of outcome. Within that
selection, send every row carrying a post-window opening to a control commune drawn uniformly
from controls.json, and send every event-free row to a different exposed commune drawn
uniformly from the 845. Selection is outcome-independent, so permuting destinations across the
selected set destroys the wedge entirely while the observed wedge is large. R must fall below
0.50 and the attack must OVERTURN. Note for the ANALYST: do not substitute round 1's A3
claim-true construction here. Under that construction selection is outcome-dependent and
permutation preserves the wedge, which is precisely why round 1's part (b) was inadmissible.

**Positive control, claim true, must return SURVIVES.** Set siege_commune equal to commune for
every row, select a SEED=0 random 12.4 per cent of exposed rows independent of outcome, and
send each to a destination drawn uniformly from the union of the 22,910 control communes and
the 845 exposed communes, independent of covariates and outcome. The wedge is then purely
mechanical, the permutation null reproduces it in expectation, R must be 0.70 or more and the
paired interval on omega must cover zero. Must SURVIVE.

---

## Part 3R. Standing instructions, round 2

- Part 3 above binds unchanged. In addition: an attack in this amendment whose claim-false
  control returns anything but OVERTURNED, or whose claim-true control returns anything but
  SURVIVES, is deleted and its claim is dropped. There is no third round for that claim.
- The three live errors found outside round 1's register are corrections, not claims, and must
  be applied before any number leaves the workspace: the MDE of 0.43 replaced by the interval
  bound, the no-seat share of 0.00 per cent replaced by 0.183 per cent, and the RQ4 lag audit
  removed rather than re-anchored.
- Withdrawal sweep, repository-wide, before the manuscript is rebuilt. Sweep for, in addition
  to round 1's list: "first-class result", "wedge", 0.32 and 0.34 as per-1,000 wedge values,
  minus 0.361 and the seat-join estimates, "eight times the magnitude", "as large as the
  effect it is meant to measure", 12.40 per cent quoted as a point rather than a band, and the
  0.00 per cent no-seat figure. Round 1 counted 15 surviving wedge lines in the manuscript
  alone; the sweep is finished when it returns clean, not when it is recorded.
- If A8 returns OVERTURNED, K2 is gone and the paper retains only a descriptor and a closure
  bound. In that case the honest outcome is a short data note about the register geometry,
  aimed at Data and Policy or Data in Brief, and the insolvency arm is retired with a dated
  note naming A8 as the attack that killed it.
