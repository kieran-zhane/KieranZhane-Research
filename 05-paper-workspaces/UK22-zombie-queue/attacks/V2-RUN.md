# UK-22 protocol-v2 reverification run

ANALYST run, 2026-08-06, against attacks/ATTACK-REGISTER-V2.md as written.
Shared venv, SEED=0, deterministic, public data only, no pip installs.
Code under code/v2/. Machine-readable output at results/v2_results.json.

Every attack was implemented as a parametric rebuild of the paper's own detector
(code/v2/v2common.py) rather than a fresh pipeline. The rebuild reproduces the
three published detectors exactly before any attack is run:

| detector | published | v2 rebuild |
|---|---:|---:|
| strict | 12.87 | 12.8702 |
| primary | 7.44 | 7.4383 |
| maximal | 4.17 | 4.1676 |

and the joint cell, the exit count, the affiliation rates and the Gate 1 gap all
reproduce (5.7025 against 5.70; 129 exits; 69.565 against 69.6; 47.712 against
47.7; 17.32 against 17.3; 10.32 points against 10.4). The paper's arithmetic is
sound. What follows is about what the numbers support, not about whether they
were computed correctly.

## Roll-up

| attack | claim-false control | claim-true control | admissible | real-data verdict |
|---|---|---|---|---|
| A1 developer jackknife | OVERTURNED | SURVIVES | yes | **WEAKENED** |
| A2 full detector grid | OVERTURNED | SURVIVES | yes | **OVERTURNED** |
| A3 taxonomy line | OVERTURNED | SURVIVES | yes | **OVERTURNED** |
| A4 capacity factorial | OVERTURNED | SURVIVES | yes | **OVERTURNED** |
| A5 joint age-by-detector | OVERTURNED | SURVIVES | yes | **OVERTURNED** |
| A6 exit definition | OVERTURNED | SURVIVES | yes | **OVERTURNED** |
| A7 Gate 1 age standardisation | OVERTURNED | SURVIVES | yes | **OVERTURNED** |
| A8 progression gradient | OVERTURNED | **OVERTURNED** | no | withheld, claim UNTESTED |
| A9 affiliation rate | OVERTURNED | **OVERTURNED** | no | withheld, claim UNTESTED |
| A10 parsed accounts | OVERTURNED | SURVIVES | no, power gate | struck, n_thin = 11 < 12 |

Seven of ten admissible. Of those: one WEAKENED, six OVERTURNED, none SURVIVES.

---

## A1. Developer-level jackknife on the abstract statistic. WEAKENED

Controls. Claim-false (one residual holder given 60 per cent of residual GW):
J1 = 2.87, OVERTURNED. Claim-true (residual spread equally over 132 holders):
J1 = 7.35, J5 = 7.01, J1(maximal) = 4.09, largest holder 1.25 per cent, SURVIVES.

Real. theta_res(primary) = 7.4383 on 51.43 GW held by 132 developers.
J1 = 6.8495, dropping APATURA BATTERY LIMITED. J5 = 5.2538. Largest holder holds
8.50 per cent of the residual. J1(maximal) = 3.6099 on 77 residual developers.

Adjudication. J1 clears 6.70. J5 = 5.2538 falls in [5.173, 5.95), so WEAKENED.
The margin above the OVERTURN boundary is 0.08 percentage points: dropping the
six largest residual holders takes it to 5.043, below 5.173. The concentration
failure mode that broke three claims in this paper is present in the abstract
statistic too, though it does not break it.

## A2. Is 4.17 the least favourable cut. OVERTURNED

Controls. Claim-false (every residual holder given a FULL-filing sibling at a
three-company address): m = 0.0000, OVERTURNED. Claim-true (sole occupancy and
unique stems for every residual holder): m = 7.4383, SURVIVES.

Real. Grid enumerated programmatically over the six dimensions the detector
exposes: 9,720 points. m = **0.1128 per cent** at
K = 100000, stem on, lo = 2, hi = 2000, L1 = 3, L2 = 6, big() = base plus
TOTAL EXEMPTION FULL plus SMALL. Grid maximum 15.4041.

Adjudication. 0.1128 < 3.67, OVERTURNED. The abstract's "least favourable
carve-out" of 4.17 is the least favourable of three hand-picked points, not of
the space. The dimensions that move it are the ones never swept: the joint-stem
length minimum, the stem frequency upper bound, and big() membership. The honest
statement of what the carve-out decision is worth is 0.11 to 15.40, not
4.17 to 12.87.

## A3. The thin and substantive line. OVERTURNED

Controls. Claim-false (every residual holder files MICRO ENTITY): s1 = 0.0000,
OVERTURNED. Claim-true (every residual holder files DORMANT): s1 = 7.4383,
SURVIVES.

Real. accounts_category enumerated from companies_basic.parquet, 16 values,
ordered by statutory disclosure burden. Moving the line one step in the
conservative direction, so that thin is tier A only, gives
s1 = **3.3688 per cent**.

Adjudication. 3.3688 < 5.173, OVERTURNED. MICRO ENTITY carries 55 per cent of
the restated residual, and the headline is a statement about that one category
rather than about thin filing. Two further facts from the swept curve:
TOTAL EXEMPTION SMALL has zero members, so one of the four named thin categories
is decorative and the line is identical with or without it; and moving the line
one step the other way, to include TOTAL EXEMPTION FULL, doubles the answer to
15.04.

## A4. Capacity definition applied to 7.44, not only to 15.52. OVERTURNED

Controls. Claim-false (peak twice net for thin standalone projects): range
31.69 points, OVERTURNED. Claim-true (one capacity row per project, all three
capacity fields equal): lo = 7.4383, range 0.9662, SURVIVES.

Real. 48 cells, none undefined, none discarded. lo = **0.0000**, hi = 8.9529,
range 8.9529.

Adjudication. lo < 5.173 and range > 3.00, OVERTURNED twice over. Decomposition
reported alongside, because the reader is entitled to know where it comes from:
the MW Connected column, a registered dimension, measures energised rather than
contracted capacity and collapses the register to between 0.07 and 81.8 GW.
Restricting to the two contracted-capacity columns gives lo = 6.4983, range
2.4546; restricting further, away from the latest-effective-before-snapshot
cells that keep only 101 of 2,070 projects, gives lo = 7.0227, range 1.9302.
Under every restriction the range exceeds the 1.50-point WEAKENED boundary, so
the attack does not reach SURVIVES on any sub-grid. The live-pipeline
restriction alone moves the abstract number from 7.44 to 8.40.

## A5. The joint age-by-detector grid. OVERTURNED

Controls. Claim-false (old residual holders with capitalised siblings at
two-company addresses): mJ = 0.0000, OVERTURNED. Claim-true (flat in age and in
K by construction): mJ = 6.8922, SURVIVES.

Real. 9,720 detectors x 22 age treatments x 2 standardisation legs; 22 of 44
age-by-leg cells retain at least 50 per cent of register capacity.
mJ = **0.0277 per cent** at the standardised leg, minimum age 3.5 years, same
detector tuple as A2.

Reproduction leg. theta_res(primary, a = 3) = 5.7025 against the published 5.70,
a difference of 0.0025 points. The published joint cell reproduces.

Adjudication. 0.0277 < 3.67, OVERTURNED on the grid leg; the reproduction leg
passes. The age-threshold curve at the primary detector, reported for the first
time rather than asserted, is 7.67 at a = 0 (97 per cent of capacity retained),
5.70 at a = 3 (82 per cent), 4.87 at a = 4 (62 per cent) and 3.54 at a = 5
(48 per cent). The choice of three years is doing visible work.

## A6. Exit-definition integrity. OVERTURNED

Controls. Claim-false (30 per cent re-keying plus 5 per cent zeroed each
interval): r = 0.9298, lambda = 72.19, S = 0.042, OVERTURNED. Claim-true
(stable keys, exits drawn at a known 2.3 per cent a year): r = 0, d = 0,
lambda = 2.3071, S = 0.9202, SURVIVES.

Real. 129 exits on 5,530 project-years reproduce exactly, lambda = 2.3327,
S(3.42y) = 0.9213.

Leg 1, re-identification, the check the paper calls unavailable. Project Number
is populated in all six snapshots from 2023-12-08, so five of six intervals are
checkable. **Zero** exits re-appear under a different record id with the same
Project Number. Under the name-triple rule across all six intervals, 3 of 129,
r = 0.0233. This clears the paper's own limitation: the bulk re-identification
that Section 6.4 names as the alternative explanation for the 2025-to-2026
departures did not happen.

Leg 2, uncounted departures. d = 361 persisting projects. Counting them,
lambda = 8.8607 and S(3.42y) = 0.7277.

Adjudication. lambda > 4.66 and S < 0.85 under an admissible combination,
OVERTURNED. Decomposition: 336 of the 361 come from the "signed increments net
to zero or less" leg alone, which flags 346 of 2,070 current projects and is a
reconciliation failure between the increments column and the cumulative-total
column rather than an observed departure. The narrower leg, last-effective
cumulative total at or below zero, flags 25 projects and gives lambda = 2.7848
and S = 0.9066, which would have been WEAKENED rather than OVERTURNED. The
derived terminal-status set is empty: every Project Status value, including
Built, has out-transitions in the panel.

## A7. The Gate 1 thin-share gap. OVERTURNED

Controls. Claim-false (Gate label permuted within developer age band):
Delta_std = -1.451, interval [-6.225, 2.866], OVERTURNED. Claim-true (uniform
12-point gap inside every band): Delta_std = 12.976, interval [4.534, 20.084],
SURVIVES.

Real. Raw gap 10.32 points (21.7 against 11.4, reproducing the published 10.4).
Age-standardised to the pooled current-register capacity composition,
Delta_std = **3.017 points**, developer-cluster bootstrap
[-2.66, 9.55], which covers zero.

Adjudication. The interval covers zero, OVERTURNED. The band detail shows why:
Gate 1 is 17.6 per cent thin against 44.5 per cent in the 2-to-3 year band and
0.98 against 0.86 in the 10-plus band, so the direction of the gap is not stable
within age. Section 6.2's reading of the gap as evidence that a readiness screen
and a counterparty screen are correlated and distinct is not supported once the
paper's own standardisation machinery is applied to it.

## A8. The progression gradient. INADMISSIBLE, claim UNTESTED

Claim-false control (tier permuted within tenure stratum) returns OVERTURNED as
required. Claim-true control (tenure permuted within tier) returns OVERTURNED,
which it must not. It fails on one leg only: the falsification condition
overturns if a majority of first-observed cohorts with at least 30 tier A
projects show a difference below 8 points, and permuting tenure within tier
leaves cohort, tier and progression untouched, so the cohort leg is bit-identical
in the control and in the real data (40.007, 6.283, 0.901 in both; two of three
below 8). The control is structurally incapable of returning SURVIVES. Under
protocol v2 the attack is struck and the claim is recorded as untested.

Closest faithful version, reported as a deviation and not adjudicated. On the
two legs the controls do cover, both controls pass. Real data: raw gap 23.199
points; tenure-standardised 19.649 on the snapshot-count tenure measure and
6.634 on the earliest-effective-date measure; developer leave-one-out minimum
21.959 over 1,183 developers (150 tier A, 1,076 tier C). The register names both
tenure measures and does not say which carries the verdict, and they disagree
across the 8.0-point boundary, so no verdict is taken.

## A9. The affiliation rate. INADMISSIBLE, claim UNTESTED

Claim-false control (sole occupancy for every matched developer) returns
OVERTURNED. Claim-true control (every matched developer at a two-company address
with a FULL-filing sibling) returns OVERTURNED, which it must not: every
detector then flags every developer, so a_strict = 100 and a_quoted = 100, and
the registered condition compares a_quoted with the literal constant 69.6,
giving a gap of 30.4 points. The constant is what is registered and the ANALYST
may not alter it. Struck; claim untested.

Closest faithful version, reported as a deviation and not adjudicated. Reading
the second leg as the gloss states it, the gap between the two detector settings
the abstract draws its two numbers from, both controls pass. Real data:
a_strict = 34.483 per cent over matched projects, which is below the 43.3 per
cent comparator of reference [5]; a_primary = 69.565; a_maximal = 85.307, so the
gap between the setting supplying the affiliation rate and the setting supplying
the abstract's capacity share is 15.7 points. Across the 9,720-point grid the
rate spans 5.85 to 99.15 per cent.

## A10. Parsed accounts. STRUCK FOR POWER, confound not testable on disk

Both accounts parquets joined to matched developers on company number, which is
a stronger join than the reconnaissance name join. 58 of 1,336 matched
developers carry a parsed net-assets figure: 11 thin, 47 substantive.
n_thin = 11 < 12, so the registered power gate fires before any verdict and the
attack is struck. Controls run at the observed n confirm the machinery would
have worked (claim-false OVERTURNED, claim-true SURVIVES); the sample cannot
reach either verdict.

This is a reportable outcome in its own right. Section 6.4's "not a pound of
assets, turnover or equity appears anywhere" is wrong as stated, and framing
iXBRL parsing as future work is overstated: the files are on disk and the join
runs. What is true is that coverage is 4.3 per cent of matched developers and
0.8 per cent of thin ones, which is why the construct cannot be validated here.

---

## What this run does not touch

U1, U2 and U3 of the register are recorded as not testable and no attack was
run against them. Nothing in this run bears on whether a carved-out entity
genuinely has a capitalised parent.

## Numbers this run moves, and where they live

results/v2_results.json carries a repository-wide sweep for the fifteen
distinctive numbers. Load-bearing occurrences outside code/ and results/ are in
RESULTS.md, manuscript/MANUSCRIPT.md, manuscript/cover-letter.md and
manuscript/response-to-reviewers.md. Two deliverables cannot be swept by grep
and must be checked by hand: manuscript/UK22.docx and figures/visual_abstract.png.
