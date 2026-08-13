# UK-22 response to reviewers

The draft titled "Who Holds the Queue? Corporate-Registry Filing Status Behind 691 GW of
Contracted Transmission Connection Capacity in Great Britain" was read by two referees, one
an energy-networks researcher and one a corporate-registry empiricist, both returning major
revision, and was put to an adversarial verifier whose sole task was to try to refute the
paper's claims against its own released output. The verifier checked 62 claims and returned
CLAIM_FAILS on four material and five minor findings.

We did not act on any of it on the strength of the reports. Every material finding was
re-tested directly against the panel and the released JSONs by a purpose-written script,
`code/9x_redteam_fixes.py`, SEED = 0, no network, with the output frozen in
`results/redteam_fixes.json` and the console log kept at `code/run_9x_redteam_fixes.log`.
All four material findings held. So did all five minor ones. In the course of re-testing we
also found five places where the verifier's own statement of a finding was wrong or
incomplete; those are recorded below rather than quietly dropped, because a correction pass
that only reports the errors it agrees with is not an audit trail.

Seven claims are withdrawn as a result, not softened. The central one, that the group
carve-out is behaviourally validated, is removed from the paper entirely. We are grateful
for both reports and for the verification pass. They stopped the submission of a finding
that was one company.

## The central decision

The paper's measurement arm was never in dispute. The register held 691.37 GW across 2,070
projects on 17 July 2026, 97.0 per cent of that capacity matches to Companies House, and
15.52 per cent of it, 107.28 GW, sits behind an entity whose latest filing is dormant,
absent, micro-entity or small-exempt. That number is a property of the register and it is
unchanged.

What was in dispute was the defence of the carve-out that restates it. A dormant filing is
the ordinary legal form of a project vehicle owned by a capitalised parent, so the paper
carves out every entity with a traceable capitalised affiliate and reports 7.44 per cent
(51.43 GW) on the pre-specified primary detector and 4.17 per cent (28.81 GW) on the least
favourable one. An earlier draft argued that this carve-out was not merely definitional but
behaviourally validated: carved-out entities left the queue at a capitalised rate while the
standalone residual left at more than three times that rate.

That argument rested on 17 exits in one cell, and it is gone. The thin-standalone arm has 17
exits across 479 project-intervals from only four distinct developers of 103 at risk, and 14
of the 17 belong to a single micro-entity filer, 548 UK INVESTMENT HOLDINGS LIMITED, which
held twelve queue positions and lost twelve of them in one interval. Excluding it leaves 3
exits on 419 intervals, 0.72 per cent, against 1.10 per cent for substantive filers: a rate
ratio of 0.65 at a Fisher p of 0.63, below baseline rather than above it. A developer-level
leave-one-out over all 103 holders puts every other holder in the range 3.28 to 3.66 and
that one holder at 0.65, so one of 103 leave-one-out estimates carries the whole finding.

Because the behavioural leg was the only evidence in the paper that distinguished a
substance signal from an entrant-cohort signal, its removal changes what the paper claims,
not merely how confidently it claims it. The contribution is now a measurement, a
pre-specified attack that cuts it by between a half and three quarters, and an explicit
statement that the queue-exit panel is too concentrated in a few counterparties to test
whether the measurement predicts anything.

## Point-by-point

### M1. The behavioural validation of the carve-out is one company

Confirmed and withdrawn in full. 548 UK INVESTMENT HOLDINGS LIMITED is a MICRO ENTITY filer,
Active, registered at an address holding 450 companies and therefore not caught by the
group-affiliation detector's concentration filter. It supplies 14 of the arm's 17 exits over
60 at-risk intervals: one in each of the two earliest intervals in which it appears, those
beginning 8 December 2023 and 1 June 2024, and twelve in the interval from 24 July 2025 to
17 July 2026. It holds no position in the current register. The other three exits are one position each from CELTIC SEA OFFSHORE WIND
FARM LIMITED, CSE30 LIMITED and WRE Broomhill Limited.

Every restatement points the same way. At the developer-cluster level, which is the level at
which the observations are independent, 4 of 103 standalone developers lost any position
(3.88 per cent, Wilson 1.52 to 9.56) against 63 of 1,047 substantive developers (6.02 per
cent, Wilson 4.73 to 7.62) and 6 of 93 carved-out developers (6.45 per cent, Wilson 2.99 to
13.37), a rate ratio of 0.65 at a Fisher p of 0.51 against a minimum detectable rate ratio
of 2.33. A developer-cluster bootstrap of the project-interval rate ratio over 2,000
replications gives a mean of 3.10 with a 95 per cent interval of 0.18 to 8.08, covering one,
with 29.1 per cent of replications below one. The status-conditional cut goes the same way:
within Scoping, 17 on 429 (3.96 per cent) against 1.43 per cent becomes 3 on 369 (0.81 per
cent), a rate ratio of 0.57 at p = 0.49.

Changes made. The sentence is deleted from the abstract, Section 1, Section 5.4, Section
5.6, Section 6.1, Section 6.3 and Section 7. Section 5.4 is retitled to record the
withdrawal at the point the claim was made, and its table now carries a distinct-developer
column that should have been there from the start. Section 4.8 now requires three
concentration diagnostics on every rare-event cell in the paper: distinct exiting
developers, a developer-level leave-one-out, and a developer-cluster restatement.

### M2. The Tier B positive result inverts on the same company

Confirmed and withdrawn. Tier B showed 17 exits on 564 project-intervals, 3.01 per cent
against tier C's 1.10 per cent, a rate ratio of 2.75 at a Fisher p of 0.00046, and the draft
called it a clear positive result. Those 17 exits come from four developers, and 14 belong to
the same holder; the other three are one position each from GPC 1039 LIMITED, SECTION 31
SOLUTIONS LIMITED and WRE Broomhill Limited. Excluding that holder leaves 3 exits on 504
intervals, 0.60 per cent, a rate ratio of 0.54 at a Fisher p of 0.37 against a minimum
detectable rate ratio of 2.45. Tier B does not exit at 2.75 times the substantive rate; on
the data that remain it sits below it.

Changes made. Section 5.8 now reports both tiers as nulls with their minimum detectable
effects. Tier A was already a null and remains one: 6 exits on 326 intervals from 6 of 102
developers, 1.84 per cent, a rate ratio of 1.68 at p = 0.184 against a minimum detectable
rate ratio of 2.83. Neither tier is evidence that thin-filing developers behave like
capitalised ones, and the section says so.

### M3. Developer age was measured at the end of the panel, and correcting it reverses the finding

Confirmed. `02_build_panel.py` derives a single company age from the fixed as-at date of 17
July 2026 and attaches it to every snapshot row; `04_attack.py` then bands the pooled 2023 to
2026 risk set on that variable. On the exit panel it is therefore age at the end of the
panel, not age at risk. Recomputing age at the start of each at-risk interval reclassifies
3,155 of 9,731 risk-set rows.

| band | as published, age at end of panel | corrected, age at risk time |
|---|---|---|
| under 3, substantive | 4 on 177, 2.26 per cent | 13 on 1,448, 0.90 per cent |
| under 3, thin standalone | 1 on 48, 2.08 per cent | 15 on 298, 5.03 per cent |
| 3 to 5, substantive | 9 on 1,329, 0.68 per cent | 11 on 1,544, 0.71 per cent |
| 3 to 5, thin standalone | 15 on 279, 5.38 per cent | 1 on 93, 1.08 per cent |
| 5 plus, substantive | 72 on 6,245, 1.15 per cent | 61 on 4,759, 1.28 per cent |
| 5 plus, thin standalone | 1 on 152, 0.66 per cent | 1 on 88, 1.14 per cent |

The published claim that the exit gradient survives within the three-to-five-year age band,
0.68 against 5.38 per cent, was an artefact of the misdated variable. Corrected, the
three-to-five-year band holds one exit on 93 intervals and the five-plus band one on 88,
neither of which carries information, and the whole gradient moves into the under-three
band, which is precisely the band in which the filing-lifecycle confound is not controlled.
Even there it is the same company: 15 on 298, 5.03 per cent, a rate ratio of 5.61 at p =
9.7e-06 from two distinct exiting developers of 73 at risk, becoming 1 on 238, 0.42 per cent,
a rate ratio of 0.47 at p = 0.71 once that holder is removed.

Changes made. The claim is withdrawn. Section 5.4 carries the corrected table and states
that the published version was misdated. Section 4.6 is extended to record where age is
measured at risk time and where it is measured at observation. The measurement arm of the
age attack is unaffected, because it already used age at each snapshot's own observation date
on both sides: the three-year restriction still leaves 64.35 GW of 564.70 GW thin, 11.39 per
cent, ratio 0.73 to the raw value, and direct standardisation to the February 2023 age
composition still gives 15.34 per cent, ratio 0.99.

### M4. A null was being read as confirmation without its minimum detectable effect

Confirmed. The carved-out cell holds 6 exits on 411 project-intervals from 6 distinct
developers, 1.46 per cent, Wilson 0.67 to 3.15 per cent, against a substantive baseline of 85
on 7,751, 1.10 per cent. The observed rate ratio is 1.33 at a Fisher p of 0.46. Bisecting the
power expression of Section 4.8 gives a minimum detectable rate ratio of 2.62 at alpha 0.05
and 80 per cent power. The cell can rule out only a difference of 2.62-fold or larger, so it
is consistent both with carved-out entities behaving exactly like capitalised filers and
with their exiting at two and a half times the capitalised rate.

Changes made. The abstract no longer reads non-distinguishability as confirmation, and
Section 5.4 states the minimum detectable effect wherever the cell appears. The programme
rule that a null is reported with the effect it could have detected is applied to every thin
cell in the paper, and the thin cells are now listed together in the limits with their
denominators and their developer counts.

### Minor findings, all confirmed

m5. The per-interval annualised hazard column now uses the compound transform the methods
define, 1 minus (1 minus h) to the power 1 over years, replacing the simple ratio the code
computed: 2.32, 2.03, 3.82, 4.62, 2.72 and 1.32 per cent against the published 2.32, 2.04,
3.87, 4.71, 2.74 and 1.32. The largest change is 0.09 percentage points, on the shortest
interval. The pooled figure of 2.33 per cent per year over 129 exits and 5,530 project-years
is a person-time rate and was always computed as the methods define it.

m6. Concentration is now reported on the restated residual as well as on the raw measure,
and it moves against us. On the raw 107.28 GW the top ten of 260 entities hold 28.34 GW, 26.4
per cent; on the restated 51.43 GW the top ten of 132 entities hold 21.94 GW, 42.7 per cent,
and the top five hold 15.94 GW, 31.0 per cent. The number the paper carries rests on fewer
counterparties than the number it discards, and Section 5.1 now says so.

m7. The Gate 1 comparison now carries uncertainty. Gate 1 is 21.7 per cent thin with a
developer-cluster bootstrap of 16.0 to 28.4, the unclassified remainder 11.4 per cent with
8.8 to 14.5, and the difference 10.4 percentage points with 4.3 to 17.1 and 99.9 per cent of
replications above zero. On project counts, 151 of 707 against 147 of 1,304, Fisher odds
ratio 2.14 at p = 2.6e-09. The cross-sectional caveat is unchanged: the Gate column exists in
one snapshot only and supports no before-and-after reading of the November 2025 reform.

m8. The 96.4 per cent name-resolution rate is not like-for-like with the 43.3 per cent
reported for the PJM queue and must not be quoted as if it were. Ours is name-to-registry
matching; theirs is vehicle-to-parent resolution. The comparable quantity here is the
group-affiliation detector, which finds a traceable capitalised affiliate for 1,392 of 2,001
matched projects (69.6 per cent) and 146 of 306 thin projects (47.7 per cent). The
distinction is now stated in the abstract, Section 1, Section 2.6 and the conclusion.

m9. The claim that the raw and restated bootstrap intervals are statistically
distinguishable because they do not overlap, 12.46 to 18.99 against 5.15 to 10.13, is
deleted. They are nested statistics on the same census with a denominator shared exactly and
numerators differing by a deterministic carve-out. No test is available and none is run. What
can be said without a test is arithmetic: the carve-out removes 55.86 GW, more than half the
thin total.

### The referees' structural objections

Both reports pressed the same two structural points, and both are accepted rather than
argued with. The first is that a rare-event cell counted over project-intervals is not an
independent sample when one developer can hold many positions and lose them together. That
is exactly what happened here, and it is now the paper's binding limit rather than a
footnote: across 3.42 years the register yields 129 exits in total, of which 17 fall in the
arm that carried the withdrawn claim and four developers supply them. Section 4.8 makes the
three concentration diagnostics compulsory, and Section 6.4 states that any exit statistic
on this queue is a statistic about a handful of counterparties whatever its project-interval
denominator suggests.

The second is that a cross-section cannot separate balance-sheet substance from entrant
cohort. Accepted, and now stated without hedging. The five-year age restriction removes 359
GW and the result with it, the February 2023 register's own thin share measured identically
was 2.42 per cent, and the queue's new capacity and its thin capacity are largely the same
capacity. The behavioural gradient was previously offered as the evidence separating them; it
is withdrawn, so the paper now states plainly that nothing in it separates them. The related
concern that the substance classifier is built from the current company-register snapshot
and applied to 2023 and 2024 snapshots is retained as a look-ahead of unknown direction, and
the concern that a queue exit pools withdrawal, termination and administrative
re-identification is now given more weight than before, because twelve simultaneous
departures by one holder are exactly the pattern a bulk re-identification would produce.

## Claims withdrawn

Withdrawal is the honest outcome for these seven and we would rather it were visible than
buried in a revision.

1. That the group carve-out is behaviourally validated. Removed entirely, not softened. It
   was not part of the pre-specification; it was added after the measurement attack as a
   defence of the carve-out, and it does not survive.
2. That standalone thin entities exit the queue at more than three times the capitalised
   rate. The 3.55 per cent, rate ratio 3.24, Fisher p 7.3e-05 result is one company;
   corrected, 0.72 per cent, rate ratio 0.65, Fisher p 0.63.
3. That Tier B is a clear positive result in queue exit. The 3.01 per cent, rate ratio 2.75,
   Fisher p 0.00046 result is the same company; corrected, 0.60 per cent, rate ratio 0.54,
   Fisher p 0.37, against a minimum detectable rate ratio of 2.45.
4. That the exit gradient survives within the three-to-five-year developer age band. An
   artefact of measuring age at the end of the panel; corrected, that band holds one exit on
   93 intervals.
5. That the Scoping-stage cut corroborates the gradient. The 3.96 per cent against 1.43 per
   cent, rate ratio 2.77, Fisher p 4.6e-04 result becomes 0.81 per cent, rate ratio 0.57,
   Fisher p 0.49 on removal of the same holder.
6. That the carved-out cell's similarity to capitalised filers confirms the carve-out. It is
   a null with a minimum detectable rate ratio of 2.62 and an observed ratio of 1.33 at p =
   0.46, and it confirms nothing.
7. That the raw and restated shares are statistically distinguishable because their bootstrap
   intervals do not overlap. They are nested statistics on one census and no test exists.

What remains supporting the carve-out is the definitional argument that it removes entities
for which the register itself evidences a capitalised affiliate. That is a reasonable
pre-specified rule and it is not evidence. Under the programme rule that the least favourable
cut is quoted, the abstract now carries 4.17 per cent, 7.44 per cent is reported as the
pre-specified verdict figure rather than as a validated headline, and the range 4.17 to 12.87
per cent across the three detectors is the honest statement of what the carve-out decision is
worth. The joint attack, developers at least three years old with no traceable capitalised
affiliate, leaves 32.20 GW of 564.70 GW, 5.70 per cent, ratio 0.37, above the pre-specified
overturn threshold of one third but not by much.

## Where the verification pass was itself wrong

Five points, recorded because the fix pass had to establish them before it could act.

1. Wrong file and line. The finding attributed the misdated age variable to `common.py` line
   125, which only defines the as-at constant. The variable is set at `02_build_panel.py`
   line 125 and banded at `04_attack.py` line 199. The substance of the finding is correct.
2. Wrong methods section. The finding asserted that Methods Section 4.6 states the opposite
   of what the code does. Section 4.6 describes the direct standardisation, and for that
   calculation the code is correct: the 2023 reference weights use age at 14 February 2023
   and the 2026 rates use age at 17 July 2026, both age at observation. The misdated variable
   is in the behavioural leg of Section 5.4, which Section 4.6 did not describe at all.
   Section 4.6 has therefore been extended, not corrected for an error it did not contain.
3. Over-stated scope. Following from the point above, the misdating does not reach the
   measurement arm of the age attack. The three-year restriction (11.39 per cent of 564.70
   GW, ratio 0.73) and the standardisation (15.34 per cent, ratio 0.99) both stand as
   published. Only the behavioural cut was affected, and only that cut is withdrawn.
4. Two distinct sets of exits treated as one. The thin-standalone arm and Tier B each contain
   17 exits and each contains 14 from the same holder, and the finding ran them together.
   They are different cells. The denominators differ, 479 against 564, the residuals after
   exclusion differ, 3 on 419 against 3 on 504, and so do the rates (0.72 against 0.60 per
   cent), the rate ratios (0.65 against 0.54), the Fisher p values (0.63 against 0.37) and
   the minimum detectable rate ratios (2.60 against 2.45). Of the non-concentrated exits only
   WRE Broomhill Limited is common to both: the standalone arm also has CELTIC SEA OFFSHORE
   WIND FARM LIMITED and CSE30 LIMITED, and Tier B also has GPC 1039 LIMITED and SECTION 31
   SOLUTIONS LIMITED. These are two findings, not one, and both hold.
5. The proposed replacement would have installed the same error. The age finding stopped at
   the reversal and read the corrected under-three band as a surviving result, 15 on 298 at a
   rate ratio of 5.61 and p = 9.7e-06. That cell has two distinct exiting developers of 73 at
   risk, and removing the same holder leaves 1 on 238, 0.42 per cent, a rate ratio of 0.47 at
   p = 0.71. Implemented as filed it would have replaced one single-company positive result
   with another.

Everything else the verification pass reported reconciles exactly against the released
output, including the 3 on 504 Tier B restatement, the rate ratio of 0.54, the Fisher p of
0.37, the 42.7 per cent top-ten share of the restated residual, and the count of 14 exits
from one developer with twelve of them in a single interval.

## Standing

The measurement arm of this paper is unchanged and, we think, unaffected by any of the above:
691.37 GW across 2,070 projects, 97.0 per cent of capacity resolved to the company register,
15.52 per cent held by entities whose latest filing shows negligible balance-sheet substance,
and 4.17 to 12.87 per cent surviving a pre-specified carve-out reported across its full
detector range. The defence of that carve-out is what failed, and it failed on a single
counterparty holding twelve queue positions.

We have removed the claim rather than qualified it, because a finding that reverses on the
removal of one of 103 developers is not a finding that a qualification can rescue. The paper
now says what it can support, that filing status is a signal about developer capitalisation
measured on a register at a date, and says plainly what it cannot: that this cross-section
cannot separate substance from entrant cohort, and that the exit panel is too concentrated to
establish that the signal predicts attrition. We would welcome a further round on that
narrower paper.
