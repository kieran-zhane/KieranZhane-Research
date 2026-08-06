# UK-22 attack register, protocol v2

Written 2026-08-06 by the ADVERSARY under ADVERSARIAL-PROTOCOL-V2.md. Append only after this
date. Amendments are appended with a reason and a date; nothing above is overwritten.

## Blindness declaration

Read: SPEC.md, RESULTS.md, STAGE0.md, manuscript/MANUSCRIPT.md, manuscript/response-to-reviewers.md,
data/raw/DATA-MANIFEST.md, and the column headers and categorical value counts of the raw TEC CSVs
and of the shared Companies House parquets. Not opened: any file under code/, and every file under
results/. Nothing forbidden was opened.

Reconnaissance run for feasibility only, on raw inputs, never on a paper statistic: TEC column
inventory, Project Number population by snapshot, negative and zero capacity row counts,
accounts_category value counts on a crude normalised-name join, and row counts of the two on-disk
iXBRL accounts parquets. Those counts appear below only where they establish that a registered
attack is implementable.

House rules: shared venv, SEED=0, deterministic, public data only, no pip installs, real computed
numbers only.

---

# PART 1. Audit of the attacks this paper already carries

The finding of this audit is not the wave-3 finding. Two of UK-22's pre-specified attacks fired and
returned OVERTURNED on real data, which is direct evidence that they were capable of contradicting
the claim. That is a materially better position than the nine wave-3 papers. The defects below are
real but they are defects of completeness and of adjudication, not of unfailability.

## P1. The special-purpose-vehicle carve-out, three detectors, verdict rule at two thirds and one third

CAPABLE OF FAILING: YES, demonstrated. The maximal detector returned 4.17 per cent against an
overturn boundary of 5.173 per cent fixed ex ante, and the register records OVERTURNED. An attack
that has actually returned OVERTURNED on the real data is not of the wave-3 class.

DEFECT 1, hand-written candidate list. Methods 4.4 defines a detector with at least five varied
parameters: the address concentration cap K, the presence or absence of the name-stem signal, the
stem frequency window with its lower bound 2 and upper bound 500, the two stem token-length minima
(three characters for the first stem, eight for the joint stem), and the membership of the
capitalised-evidence set big(). Three points from that space are reported. The K sensitivity table
in Section 5.3 is run with the stem signal OFF for all six of its rows, so the grid of K by
stem-on-or-off is reported at three of at least fourteen cells and the stem window and token lengths
are never varied at all. This is the UK-35 signature, a factorial truncated on the dimension that
moves the number, mitigated only by the accident that the reported corner K equals infinity with the
stem on is likely to be near the minimum on two of the five dimensions. Registered as A2.

DEFECT 2, the verdict is taken on a detector chosen by the same process. Section 5.6 states plainly
that the basis for preferring the primary detector to the maximal one was the behavioural leg, and
that the behavioural leg is withdrawn. What remains is that the choice was pre-specified. Protocol v2
section 1 is explicit that pre-specification constrains when, not who, and that one process owning
both the result and the attack is the failure mode. Choosing in advance which of three answers counts
as the verdict is that failure mode in its purest form. The abstract now carries both 4.17 and 7.44
and the reader takes away the larger.

## P2. The age confound, three tests, same verdict rule

CAPABLE OF FAILING: YES, demonstrated. The five-year restriction returned 4.66 per cent, below the
5.173 per cent overturn boundary.

DEFECT 3, an OVERTURNED result adjudicated away in-process. Section 5.5 records the five-year test as
OVERTURNED and then explains, in the same voice that owns the result, that it "fails informatively"
because it removes 359 GW. That explanation may well be correct. It is nonetheless the step protocol
v2 removes: "No judgement about whether the finding is really fine is admissible at this step."

DEFECT 4, a threshold chosen rather than derived. Three years is justified from the 21-month first
filing deadline plus a filing lag. It is one point on a continuum that the pipeline could sweep and
does not. No age-threshold curve is reported.

DEFECT 5, truncated joint factorial on the abstract-carrying number. Three age treatments by three
detectors is nine cells. Five are reported: the three detectors at no age restriction, the raw column
at three and at five years, and the single joint cell primary-by-three-years at 5.70 per cent. The
natural least-favourable joint corner, maximal detector by five-year restriction, is never computed,
and neither is maximal-by-three-years. The abstract's claim to carry the least favourable cut is
therefore a claim about a grid that was not enumerated. Registered as A5.

## P3. The behavioural leg

Appendix B records that it was NOT pre-specified: it was added after the measurement attack as a
defence of the carve-out. A defence constructed by the process that owned the result, presented as
evidence, is the wave-3 diagnosis running in the opposite direction. It has since been withdrawn in
full and the withdrawal is implemented at the point of each claim. Correctly handled after the fact;
the audit point is that it happened.

## P4. The Section 5.2 robustness cuts. NOT CAPABLE of contradicting the abstract

Three alternatives to the capacity definition (increment sum, live pipeline only, unweighted) are
reported, all on the RAW 15.52 per cent, and all move the number up. The paper states in the same
breath that 15.52 "should never be quoted alone" and that the abstract carries 4.17 and 7.44. None of
the three alternatives was ever run on 4.17 or on 7.44. As executed, this attack tests a statistic
the paper disowns and cannot return a result that contradicts the statistic the abstract carries.
This is the closest thing in UK-22 to an unfailable attack, and it fails the test not because the
computation is an identity but because it is pointed at the wrong quantity. Registered as A4.

## P5. The concentration-filter sensitivity curve. NOT AN ATTACK

Six values of K with six shares. No falsification condition is attached, no number is compared with a
threshold, and the surrounding text reads the curve as a disclosure ("the filter, not the data,
drives the answer"). Under v2 this is reporting, not a test. It is also, as noted at DEFECT 1, run on
one slice of a two-dimensional grid.

## P6. The unmatched-residual bounds. NOT AN ATTACK

[15.52, 18.53] is computed upward only and only on the raw measure. A bound that can only raise the
number cannot contradict a lower-bound claim. No bound of any kind is reported on 7.44 or on 4.17.

## P7. The developer-cluster bootstrap. GENUINE, BUT NO CONDITION ATTACHED, AND IT MISSED

The bootstrap is a proper uncertainty statement and it is applied widely. It carries no falsification
condition anywhere in the paper. More important, it did not catch this paper's actual failure. The
bootstrap of the exit rate ratio returned mean 3.10 with interval [0.18, 8.08], covering one, and
that was in the released output while the behavioural claim still stood. What caught the failure was
a developer-level jackknife, which the bootstrap does not substitute for: resampling clusters with
replacement retains the dominant holder in roughly 63 per cent of replications, whereas leaving it
out once is decisive.

## P8. The concentration sweep was not completed. This is the specific risk, and it is confirmed

Section 4.8 makes three concentration diagnostics compulsory, and scopes them to "every exit-rate
comparison in Section 5". The abstract-carrying capacity share is not an exit-rate comparison, so it
was never swept. It has a cluster bootstrap and no jackknife, and no distinct-developer count is
attached to any verdict on it. The paper's own m6 establishes that the restated residual is MORE
concentrated than the raw measure, top ten of 132 entities holding 42.7 per cent of the 51.43 GW and
top five holding 31.0 per cent. The diagnostic that overturned three claims elsewhere in this paper
has never been run on the number in the abstract. Registered as A1, first.

The progression gradient quoted in the conclusion (3.70 per cent against 26.90 per cent) is likewise
outside Section 4.8's scope and carries no distinct-developer count. Registered as A8.

## Audit summary

Not all genuine, and not the wave-3 pattern either. Two of the pre-specified attacks demonstrably
fired. Three items presented adversarially (P5, P6, P7) carry no falsification condition and are
disclosures. One (P4) is run on a statistic the paper disowns and cannot contradict the abstract. The
candidate spaces of P1 and P2 are hand-written points from grids with at least five and at least two
unswept dimensions. One OVERTURNED verdict was adjudicated away in-process. And the concentration
sweep that broke three claims in this paper stopped short of the claim in the abstract.

---

# PART 2. Registered attacks

Ordering: the abstract's claims first. Every candidate space below is specified as a set of
DIMENSIONS to be enumerated programmatically by the ANALYST from the objects the pipeline actually
varies. Where a set of parameter values is written out it is a floor, not the candidate list: the
ANALYST must read the detector and panel builder, enumerate every parameter they expose, and print
the winning tuple beside every reported minimum. Any dimension found in the code and absent here is
added to the grid, and the addition is appended to this register with the reason.

Verdicts are mechanical. The ADJUDICATOR reads a number and a threshold.

Shared constants from the pre-specification, used as thresholds below: raw headline 15.518 per cent;
SURVIVES boundary 10.345 per cent; OVERTURN boundary 5.173 per cent.

---

## A1. The abstract statistic has never had a developer-level jackknife

CLAIM ATTACKED. Abstract and Section 5.6: 7.44 per cent, 51.43 GW, is the share of the 691.37 GW
register held by standalone thin filers under the primary detector; and 4.17 per cent, 28.81 GW,
under the least favourable one.

CONFOUND. This paper's demonstrated failure mode is a single counterparty carrying a population
result. Three claims were withdrawn on it. The capacity share has a cluster bootstrap and no
jackknife, and by the paper's own m6 the restated residual is more concentrated than the raw measure
it replaces. A share that moves below its own pre-specified overturn boundary on the removal of one
or a few holders is not a population statistic about the queue, it is a statistic about those
holders.

COMPUTATION. Candidate space derived programmatically: the set of distinct matched developer
identities present in the current register, read off the panel, not listed. For each detector
g in the full set the pipeline exposes (at minimum strict, primary, maximal), and for each developer
j, recompute

  theta_res(g, drop j) = sum over p not held by j of c_p z_p (1 - g) / sum over p not held by j of c_p

removing j's projects from numerator and denominator together. Report:
  J1(g) = min over j of theta_res(g, drop j), with the winning j printed;
  Jk(g) for k = 1..10, dropping the k largest residual holders jointly, k derived by ranking, not
  by name;
  the share of the residual GW held by the single largest holder;
  the distinct-developer count behind the residual, for each detector.

FALSIFICATION CONDITION.
  OVERTURNED if J1(primary) < 5.173, or if J5(primary) < 5.173, or if the single largest holder
    accounts for more than 33.3 per cent of the residual GW under the primary detector, or if
    J1(maximal) < 2.78 (two thirds of 4.17).
  WEAKENED if J1(primary) is in [5.173, 6.70), or J5(primary) is in [5.173, 5.95).
  SURVIVES if J1(primary) >= 6.70 and J5(primary) >= 5.95 and J1(maximal) >= 2.78 and the largest
    holder is at or below 33.3 per cent of the residual.

The leave-five-out boundary is set at 5.173 deliberately. Arithmetic on the published top-five total
of 15.94 GW against the published residual of 51.43 GW places J5 within a few tenths of a point of
that boundary, so this condition is live in both directions and its outcome is not known to the
ADVERSARY.

CONTROL, CLAIM FALSE, must return OVERTURNED. Take the real panel. Hold the denominator and the total
residual GW fixed and reassign residual thin capacity between residual holders so that one holder
carries 60 per cent of it. J1 then falls to 0.4 x 7.44 = 2.98 per cent, below 5.173 by construction.

CONTROL, CLAIM TRUE, must return SURVIVES. Same panel, same total residual GW, spread equally over
all residual holders. J1 then equals 7.44 x (1 - 1/n_res) which for n_res = 132 is about 7.38 per
cent, and J5 about 7.16 per cent, both above every threshold above.

---

## A2. Is 4.17 per cent the least favourable cut, or the least favourable of three hand-picked points

CLAIM ATTACKED. Abstract: "4.17 per cent under the least favourable carve-out". Section 5.6: "the
range 4.17 to 12.87 per cent across the three detectors is the honest statement of what the carve-out
decision is worth."

CONFOUND. Three points from a parameter space with at least five varied dimensions. The programme
rule is that a least-favourable cut is derived, not listed.

COMPUTATION. The ANALYST reads the detector implementation and enumerates every parameter it exposes.
The dimensions known from Methods 4.4, as a floor:
  D1 address concentration cap K, over the values the pipeline already uses plus its endpoints:
     {10, 20, 50, 100, 250, 1000, 10^4, 10^5, infinity};
  D2 name-stem signal on or off;
  D3 stem frequency upper bound: {100, 500, 2000, 10^4, infinity};
  D4 stem frequency lower bound: {2, 3, 5};
  D5 first-stem minimum token length {3, 4, 5} crossed with joint-stem minimum length {6, 8, 10};
  D6 membership of the capitalised-evidence set big(): the base set, plus the set extended by
     TOTAL EXEMPTION FULL, plus the set extended by SMALL, plus both. D6 exists because the
     taxonomy calls TOTAL EXEMPTION FULL and SMALL substantive for the numerator while big()
     excludes them from supplying affiliation evidence, and that asymmetry is unswept. The
     accounts_category value set is read off companies_basic.parquet, not written out.
Compute theta_res at every grid point. Print the full grid and the winning tuple beside the minimum.

FALSIFICATION CONDITION. Let m = min over the grid of theta_res.
  OVERTURNED if m < 3.67 (the abstract's least-favourable figure is beaten by more than 0.50
    percentage points, so 4.17 is not the least favourable cut).
  WEAKENED if m is in [3.67, 4.12).
  SURVIVES if m >= 4.12, that is 4.17 is the grid minimum to within 0.05 points.

CONTROL, CLAIM FALSE, must return OVERTURNED. Synthetic company register in which every residual
standalone holder is given one sibling company at a three-company registered-office key filing FULL
accounts. Every grid point with K >= 3 then flags every residual holder and m falls to approximately
zero, far below 3.67.

CONTROL, CLAIM TRUE, must return SURVIVES. Synthetic register in which every residual standalone
holder is the sole company at its registered-office key and its name stems are held register-wide by
exactly one company. No grid point can flag any of them, m equals the unrestated residual share, and
the attack must return SURVIVES.

---

## A3. The thin and substantive line is one hand-drawn threshold on an ordered categorical field

CLAIM ATTACKED. Abstract and Section 4.1: the thin set is {NO ACCOUNTS FILED, DORMANT} plus
{MICRO ENTITY, TOTAL EXEMPTION SMALL}, and everything else is substantive. All three headline numbers
sit on that line.

CONFOUND. The line was drawn by the process that reports the number, and it is never moved. Two facts
make it live. First, reconnaissance on the crude normalised-name join shows the matched developer
population contains 110 MICRO ENTITY, 106 DORMANT, 46 NO ACCOUNTS FILED and ZERO TOTAL EXEMPTION
SMALL: one of the four named thin categories has no members, so the taxonomy is decorative at one
edge and load-bearing at another. Second, tier A alone is 8.73 per cent of the register against 15.52
for thin, so MICRO ENTITY carries roughly 44 per cent of the raw numerator, and the categories
immediately above the line, SMALL with 264 developers and TOTAL EXEMPTION FULL with 266, are larger
than every thin category.

COMPUTATION. Enumerate the accounts_category value set programmatically from companies_basic.parquet.
Order it by statutory disclosure burden. Sweep the thin and substantive line across every threshold
on that ordering and compute theta and theta_res(primary) and theta_res(maximal) at each. Report the
whole curve with the category set printed at each step.

FALSIFICATION CONDITION. Let s1 = theta_res(primary) with the line moved ONE step in the conservative
direction, that is thin restricted to tier A only.
  OVERTURNED if s1 < 5.173.
  WEAKENED if s1 is in [5.173, 6.20), a fall of more than one sixth.
  SURVIVES if s1 >= 6.20.

CONTROL, CLAIM FALSE, must return OVERTURNED. Synthetic register in which every residual standalone
holder files MICRO ENTITY and none files DORMANT or NO ACCOUNTS FILED. Moving the line one step then
empties the residual and s1 equals zero.

CONTROL, CLAIM TRUE, must return SURVIVES. Synthetic register in which every residual standalone
holder files DORMANT. Moving the line one step changes nothing and s1 equals 7.44.

---

## A4. The capacity-definition robustness set was run on the statistic the paper disowns

CLAIM ATTACKED. Abstract and Section 5.2 jointly: 7.44 per cent and 4.17 per cent are shares of
691.37 GW, and the capacity definition is not driving them.

CONFOUND. Project capacity is the MAXIMUM of the cumulative-total column over a project's rows, while
project status is taken from the LAST EFFECTIVE row. Peak capacity for the numerator and denominator,
current status for the cuts. The paper's own alternative, summing the increment column, gives a
register total of 609.63 GW against 691.37 GW, a gap of 81.74 GW or 11.8 per cent, and that gap has
never been propagated to 7.44 or to 4.17. Reconnaissance confirms the register carries 23 to 28 rows
per snapshot with a cumulative total of exactly zero, and two blank cells in the current snapshot
handled by a documented fallback, so the definition is doing real work.

COMPUTATION. Build the factorial programmatically from the register's own capacity fields rather than
from a written list. Cross:
  the capacity column, enumerated from the register schema: {Cumulative Total Capacity (MW),
    MW Connected, MW Increase / Decrease};
  the within-project aggregator: {max over rows, value on the row with the latest MW Effective From,
    value on the row with the latest MW Effective From not after the snapshot date, sum over rows};
  the population restriction: {all, live pipeline only meaning Project Status not Built};
  the blank-cell rule: {documented fallback, drop};
discarding undefined combinations and printing which were discarded and why. At every surviving cell
compute theta, theta_res(primary) and theta_res(maximal).

FALSIFICATION CONDITION. Let lo and hi be the minimum and maximum of theta_res(primary) over the
surviving grid, and R = hi - lo.
  OVERTURNED if lo < 5.173, or if R > 3.00 percentage points, the latter meaning the capacity
    definition is worth more than the carve-out decision the paper calls "the whole game".
  WEAKENED if lo >= 5.173 and R is in [1.50, 3.00].
  SURVIVES if lo >= 5.173 and R < 1.50.

CONTROL, CLAIM FALSE, must return OVERTURNED. Synthetic register in which every thin standalone
project carries a large positive increment followed by an equal negative one, so its peak is twice
its net, and every substantive project carries a single flat increment. Max-based and net-based
definitions then differ by far more than 3.00 points.

CONTROL, CLAIM TRUE, must return SURVIVES. Synthetic register in which every project has exactly one
capacity row, so max, last-effective and sum coincide for every project and R equals zero.

---

## A5. The age-by-detector grid is reported at five of nine cells, and the age threshold was chosen

CLAIM ATTACKED. Section 5.6: the joint attack leaves 5.70 per cent, "above the one-third overturn
boundary but not by much"; and the abstract's claim that 4.17 is the least favourable cut, which is a
claim about the joint grid, not only about the detector grid.

CONFOUND. Three age treatments by three detectors is nine cells. Five are reported. The corner most
likely to minimise, maximal detector combined with an age restriction, is absent. Separately, the
three-year threshold is a single chosen point on a continuum.

COMPUTATION. Two legs.
  Leg 1, the full joint grid: every detector in the A2 grid crossed with every age restriction in
  {none} union {minimum incorporation age a years, a swept from 0 to 10 in steps of 0.5, derived from
  the incorporation-date field rather than listed} crossed with {raw, direct standardisation to the
  February 2023 age-at-observation composition}. Compute theta_res at every cell. Print the minimum
  and its tuple.
  Leg 2, the age-threshold curve at fixed detector: theta_res(primary) and theta_res(maximal) as
  continuous functions of a, with the capacity retained at each a reported alongside so the
  "removes 359 GW" argument is quantified rather than asserted.

FALSIFICATION CONDITION. Let mJ = min over the joint grid, restricted to cells retaining at least 50
per cent of register capacity so that the five-year objection is answered by construction rather than
by argument.
  OVERTURNED if mJ < 3.67, matching A2's boundary, since the abstract's least-favourable claim spans
    this grid too.
  WEAKENED if mJ is in [3.67, 4.12).
  SURVIVES if mJ >= 4.12.
Additionally, and independently: OVERTURNED if theta_res(primary, a = 3) differs from the published
5.70 per cent by more than 0.10 points, which would mean the published joint cell is not reproducible.

CONTROL, CLAIM FALSE, must return OVERTURNED. Synthetic panel in which residual standalone holders
are all incorporated more than ten years before the snapshot but every one of them is given a
capitalised sibling at a two-company address. Every cell with K >= 2 empties the residual at every a,
so mJ falls to zero while capacity retention stays at 100 per cent.

CONTROL, CLAIM TRUE, must return SURVIVES. Synthetic panel in which residual standalone holders are
uniformly distributed across incorporation years, hold identical capacity, and have unique stems and
sole-occupancy addresses. theta_res is then flat in a and in K at its unrestated value, and mJ is
above 4.12 at every retained cell.

---

## A6. The exit hazard rests on an exit definition with two unmeasured errors, one of them checkable

CLAIM ATTACKED. Abstract: "Queue exit is slow, 2.33 per cent of positions a year." Conclusion and
Section 6.3: survival 0.921 over 3.42 years, "a queue that accumulates rather than one that clears",
which Section 6.3 calls the most quotable fact in the paper. Also the 129 exit events on which every
statistic in Sections 5.4 and 5.8 rests.

CONFOUND. An exit is a truncated Salesforce record id disappearing. Two errors run in opposite
directions and neither is measured. Upward on the exit count: administrative re-identification under
a new record id. Downward: a project that remains on the register with its contracted capacity taken
to zero, or whose Project Status moves to a terminal state, is a real departure that is never counted.
Section 4.7 and Section 6.4 state re-identification as an unresolved limit on the ground that the
2023 snapshots lack a project-number column. Reconnaissance shows the Project Number column is 100
per cent populated in all six snapshots from 2023-12-08 onward, so five of the six intervals are
checkable, including 2025-07-24 to 2026-07-17, the interval in which the twelve simultaneous
departures that carried the withdrawn result occur, and which Section 6.4 names as exactly the
pattern a bulk re-identification would produce. The check is available and was not run.

COMPUTATION. Three legs.
  Leg 1, re-identification. For each interval whose endpoints both carry a project number, count
  exits whose Project Number reappears in the later snapshot under a different truncated record id.
  For all six intervals, count exits whose normalised (Project Name, Connection Site, Customer Name)
  triple reappears under a different key. Let r be the share of the 129 exits that are
  re-identifications under either rule, reported separately by rule and by interval.
  Leg 2, uncounted departures. Count persisting projects whose latest-effective cumulative total is
  zero, or whose signed increments net to zero or less, or whose Project Status moves into a terminal
  state, the terminal set enumerated from the register's own Project Status value set rather than
  listed. Let d be that count.
  Leg 3, recompute the pooled annual hazard lambda and the discrete survival S(3.42y) under all four
  combinations of {re-identifications removed, not removed} by {zero-capacity departures counted, not
  counted}, and re-state the thin-standalone and tier B exit cells of Sections 5.4 and 5.8 under the
  combination that removes re-identifications.

FALSIFICATION CONDITION.
  OVERTURNED if lambda under any admissible combination exceeds 4.66 per cent per year, or if
    S(3.42y) falls below 0.85, or if r exceeds 0.25, the last meaning more than a quarter of the exit
    events the paper counts are administrative and the 129-event base of Sections 5.4 and 5.8 is not
    what it is described as.
  WEAKENED if lambda is in (2.80, 4.66], or r is in (0.10, 0.25], or S is in [0.85, 0.90).
  SURVIVES if lambda <= 2.80 and r <= 0.10 and S >= 0.90.

CONTROL, CLAIM FALSE, must return OVERTURNED. Take the real snapshot series and, in each interval,
re-key 30 per cent of persisting projects, assigning a fresh record id while preserving the Project
Number and the name triple, and take a further 5 per cent to zero cumulative total while keeping
their rows. r exceeds 0.25 and the uncorrected lambda rises above 4.66 per cent by construction.

CONTROL, CLAIM TRUE, must return SURVIVES. Build a synthetic series from the real register in which
every persisting project keeps a stable record id, no capacity is taken to zero, and exits are drawn
at a known 2.3 per cent per year. r and d equal zero, lambda recovers 2.33 within 0.30 points and S
stays above 0.90.

---

## A7. The Gate 1 thin-share gap may be a developer-age composition artefact

CLAIM ATTACKED. Sections 2.5, 5.9, 6.2 and the discussion: Gate 1 capacity is 21.7 per cent thin
against 11.4 per cent for capacity with no gate label, difference 10.4 points with a cluster bootstrap
of [4.3, 17.1], offered as the paper's own evidence that a readiness screen and a counterparty screen
are correlated and distinct.

CONFOUND. The paper reports in the same table that Gate 1 developers have a mean age of 8.37 years
against 11.41 for the no-label group, and reports in Section 5.5 that the thin share falls
monotonically and steeply with developer age, from 94.9 per cent under two years to 0.9 per cent at
ten or more. The gap is therefore exactly what an age-composition difference alone would produce. The
paper builds direct standardisation in Section 4.6 and applies it to the headline; it never applies
it here.

COMPUTATION. Direct standardisation of the Gate 1 and no-label thin shares to a common developer
age-at-observation composition, using the same five bands and the same estimator as Section 4.6, with
the common reference being the pooled current-register capacity composition. Report the standardised
difference Delta_std, its developer-cluster bootstrap over 2,000 replications at SEED=0, and the
within-band differences with their band capacities.

FALSIFICATION CONDITION.
  OVERTURNED if Delta_std < 3.0 percentage points, or if the 95 per cent developer-cluster bootstrap
    interval on Delta_std contains zero.
  WEAKENED if Delta_std is in [3.0, 6.0) with an interval excluding zero.
  SURVIVES if Delta_std >= 6.0 with an interval excluding zero.

CONTROL, CLAIM FALSE, must return OVERTURNED. Permute the Gate label across projects at random within
developer-age band, preserving each gate group's observed age composition and its marginal size. The
true standardised difference is zero by construction.

CONTROL, CLAIM TRUE, must return SURVIVES. Assign the Gate label at random across all projects
independently of age, then relabel thin status within gate groups so that a 12-point thin-share gap is
present inside every age band. Standardisation cannot remove a gap that is uniform across bands.

---

## A8. The progression gradient carries no tenure control and no counterparty diagnostic

CLAIM ATTACKED. Conclusion and Section 5.8: 3.70 per cent of tier A projects stand at a
consented-or-later stage against 26.90 per cent of tier C projects, "thin capacity is overwhelmingly
parked at the earliest stage".

CONFOUND. Two, and neither is addressed. First, queue tenure: a project held by a two-year-old
company cannot have been in the queue for ten years, and consent is a function of elapsed time.
Second, Section 4.8's compulsory concentration diagnostics are scoped to exit-rate comparisons, so
this cell, which the conclusion carries, has no distinct-developer count and no leave-one-out.

COMPUTATION. (i) Derive project queue tenure programmatically as the number of snapshots in which the
project appears and, independently, from the earliest MW Effective From date on the project's rows.
Recompute the tier A against tier C consented-or-later shares within tenure strata and report the
tenure-standardised difference to a common tenure composition. (ii) Repeat within first-observed
cohorts, a project's cohort being the first snapshot in which it appears, reporting every cohort with
at least 30 tier A projects. (iii) Distinct-developer counts and a developer-level leave-one-out on
both cells.

FALSIFICATION CONDITION. Raw difference is 23.2 percentage points.
  OVERTURNED if the tenure-standardised difference falls below 8.0 points, or if the leave-one-out
    minimum over developers falls below 8.0 points, or if the majority of qualifying first-observed
    cohorts show a difference below 8.0 points.
  WEAKENED if the tenure-standardised difference is in [8.0, 15.0).
  SURVIVES if it is at or above 15.0 points and the leave-one-out minimum is also at or above 15.0.

CONTROL, CLAIM FALSE, must return OVERTURNED. Permute tier labels within tenure stratum. The
standardised difference is zero by construction.

CONTROL, CLAIM TRUE, must return SURVIVES. Permute tenure within tier label, destroying the
tenure-to-tier association while leaving the raw 23.2-point gradient intact. The standardised
difference must recover approximately 23.2 points.

---

## A9. The affiliation rate is quoted on the most favourable detector while the capacity share is quoted on the least favourable

CLAIM ATTACKED. Abstract, Sections 1, 2.6 and 7: "a registry-only affiliation detector that finds a
capitalised affiliate for 69.6 per cent of matched projects", offered as this paper's like-for-like
counterpart to reference [5]'s 43.3 per cent.

CONFOUND. 69.6 per cent (1,392 of 2,001) is the PRIMARY detector's rate. The paper applies the
programme's least-favourable-cut rule to the capacity share, quoting the maximal detector's 4.17 per
cent, and simultaneously quotes the detector rate on a detector that is not the least favourable one.
The two numbers in the abstract are taken from opposite ends of the same sensitivity curve, in each
case the end that flatters. Section 5.3 records that the strict detector flags only 53 of 306 thin
projects, 17.3 per cent, so the spread on this quantity is large.

COMPUTATION. Compute the affiliation-detection rate over all matched projects and over thin projects
separately, at every point of the A2 detector grid. Report the rate at the same grid point at which
the abstract's capacity figure is taken, and the full range.

FALSIFICATION CONDITION. Let a_strict be the affiliation rate over matched projects under the strict
detector and a_quoted the rate at whichever grid point supplies the abstract's quoted capacity share.
  OVERTURNED if a_strict < 43.3 per cent, that is the paper's like-for-like comparator claim reverses
    against reference [5] under the least favourable detector; or if |69.6 - a_quoted| > 10.0
    percentage points, that is the abstract's two numbers are drawn from detector settings that
    differ by more than ten points on this quantity.
  WEAKENED if a_strict is in [43.3, 55.0), or |69.6 - a_quoted| is in (5.0, 10.0].
  SURVIVES if a_strict >= 55.0 and |69.6 - a_quoted| <= 5.0.

CONTROL, CLAIM FALSE, must return OVERTURNED. Synthetic register in which every matched developer is
the sole company at its address, so the strict detector flags nobody and a_strict equals zero.

CONTROL, CLAIM TRUE, must return SURVIVES. Synthetic register in which every matched developer sits
at a two-company address with a FULL-filing sibling, so every detector including strict flags every
developer, a_strict equals 100 and the spread across detectors is zero.

---

## A10. Construct validity of "negligible balance-sheet substance" against parsed accounts, with a power gate

CLAIM ATTACKED. The title of the measured quantity throughout, and Section 6.4's statement that "not
a pound of assets, turnover or equity appears anywhere" and that parsing iXBRL accounts is future
work.

CONFOUND. The shared infrastructure this paper already reads companies_basic.parquet from also holds
accounts_may2026.parquet (258,176 companies) and accounts_september2023.parquet (293,407), both
carrying total_assets, net_assets, equity, cash and employees. The construct the paper says it cannot
measure is partially on disk, and the September 2023 file also bears on the stated look-ahead limit,
because it dates substance near the start of the queue panel rather than at its end.

COMPUTATION. Join matched developers to both accounts files on company number. Report n by substance
tier. Among thin-labelled developers with a parsed net-assets figure, compute the share whose net
assets exceed GBP 316,000, the micro-entity balance-sheet threshold in force for most of the window,
and the share exceeding GBP 500,000, the post-April-2025 threshold. Report the same for tier C. Report
the MDE on each proportion.

ADMISSIBILITY GATE, applied before any verdict. Let n_thin be the number of thin-labelled developers
with a non-null net-assets figure. Reconnaissance on a crude name join finds 15 developers of any tier
in the May 2026 file and 74 in the September 2023 file, of which 44 carry a net-assets value, so
n_thin is expected to be small. If n_thin < 12, the falsification condition below is unreachable at
the stated Wilson bound and the attack is DECLARED INADMISSIBLE FOR POWER: it is struck from the
verdict set and the confound is recorded in the paper as not testable on the data on disk, per
protocol section 2. That outcome is itself reportable, and it upgrades Section 6.4 from "obvious
extension" to "attempted, coverage insufficient, n stated".

FALSIFICATION CONDITION, applied only if the gate is passed. Let q be the share of thin-labelled
developers with net assets above GBP 316,000.
  OVERTURNED if q > 0.50 with a Wilson 95 per cent lower bound above 0.25.
  WEAKENED if q is in (0.25, 0.50], or the Wilson lower bound is in (0.10, 0.25].
  SURVIVES if q <= 0.25 with a Wilson upper bound below 0.50.

CONTROL, CLAIM FALSE, must return OVERTURNED. Synthetic accounts table in which every thin-labelled
developer is assigned net assets of GBP 5,000,000. q equals 1 by construction.

CONTROL, CLAIM TRUE, must return SURVIVES. Synthetic accounts table in which every thin-labelled
developer is assigned net assets of GBP 1,000. q equals 0 by construction.

Both controls must be run at the observed n_thin, not at a convenient n, so that the controls also
demonstrate whether the real sample could have reached either verdict.

---

# PART 3. Claims recorded as NOT TESTABLE rather than given a decorative attack

U1. Whether the group-affiliation carve-out is substantively correct, that is whether a carved-out
entity genuinely has a capitalised parent. There is no ownership ground truth in the workspace: the
Companies House persons-with-significant-control bulk product is not on disk, and the shared
infrastructure holds only companies_basic, two parsed accounts files and the Gazette feed. Any attack
would compare the detector with itself. Recorded as not testable on the data on disk, and testable if
the PSC snapshot is added. A2, A9 and A1 test the detector's SENSITIVITY and CONCENTRATION, which is
a different and answerable question, and they are registered; its CORRECTNESS is not.

U2. Separation of balance-sheet substance from entrant cohort. The paper already states that the
five-year restriction removes 359 GW and the result with it, and that the thin capacity and the
post-2023 growth are largely the same capacity. Any test is a restatement of the collinearity and
cannot return a result that contradicts a claim the paper does not make. Not testable, correctly
stated in the paper, no attack registered.

U3. Any causal reading of the Gate 2 reform. One post-reform snapshot, no counterfactual. Not
testable; the paper makes no such claim and none is registered against it.

---

# PART 4. Notes for the ANALYST and the ADJUDICATOR

Every attack above is to be implemented exactly as written. Where an attack cannot be implemented as
written, the ANALYST records why and returns it to the ADVERSARY, who amends this register in the
open by appending. The falsification conditions are not editable by the ANALYST.

Both controls must be run for every attack before its result on the real data is admissible. An
attack that does not return OVERTURNED on its claim-false control and SURVIVES on its claim-true
control is struck, and its claim is recorded as UNTESTED, which is not the same as true.

Every reported minimum over a candidate space must print the winning tuple beside it, and the script
must print the size of the enumerated space so that a truncated grid is visible.

If any claim is withdrawn as a result of these attacks, the withdrawal is a repository-wide
operation: grep the workspace for the withdrawn number and its distinctive phrases, and report every
surviving instance in RESULTS.md, MANUSCRIPT.md, the .docx, cover-letter.md, response-to-reviewers.md
and the visual abstract.

---

## Amendment log

(none yet)
