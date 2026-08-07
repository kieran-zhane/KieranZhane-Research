# UK-20 v2 attack run, ANALYST record

Run 2026-08-07 against the blind register `ATTACK-REGISTER-V2.md`, shared venv, SEED = 0,
single process throughout. Scripts in `code/v2/`, machine-readable output in
`results/v2_results.json`. The ANALYST implemented and ran; adjudication belongs elsewhere.

## 0. The paper reproduces before anything is attacked

`code/v2/00_reproduce.py` runs the v2 re-implementation of the paper's estimator at the
paper's own defaults and matches every one of the fourteen keys in `results/ladder.json`:
1,457 single-parcel allocations across 403 parcels, 524 parcels with a density, 121 added at
stage A2, exact reproduction 0.9224, 207 multi-buyer parcels, 1,687 resolved allocations,
1,325.80 credited units, 138 ambiguous, H 0.88721, P 1.191821, within-parcel H 0.834288, and
the same three unresolved reasons at the same counts.

`code/v2/02_geo_reproduce.py` rebuilds the geography and matches `results/ladder_attack.json`:
neighbour degree 5.399, two isolated districts, 188 of 189 sites inside a Character Area, 296
districts with a Character Area, 2.733 areas per district, 367 in-district allocations at
0.9918, concordance 0.7336 with kappa 0.5451, imputed H 0.9062 and P 1.1417 over 2,678.59
units. What follows tests the paper as it stands, not a paraphrase of it.

## A0, precondition. Clean, on both readings

The register asks that every number in the abstract, Tables 1 to 8 and the conclusion appear
in a results object. The implementation already in the tree
(`01_a0_manuscript_vs_results.py`) reads nine files and expands every stored value by x100,
/100 **and 1/x** at seven precisions, which matches nearly any token by construction. That is
the UK-16 failure mode inverted: a check that cannot fail. A strict version
(`01b_a0_strict.py`) reads only the four files the register names and allows only the value
and the value times 100.

142 distinct numeric tokens, **0 unreconciled** under the strict reading (141 and 0 under the
permissive one). This is a genuinely clean result and it is worth saying so: the paper's
abstract does not drift from its own results objects, which is the defect that needed no
attack to find in UK-16.

## A1. Admissible. OVERTURNED

Both controls fired as registered before the real data were touched.

| | requirement | observed | |
|---|---|---:|---|
| control OVERTURNED (true m x 0.965^k) | infeasible unit share >= 0.2500 | 0.9138 | PASS |
| control SURVIVES (tau = 1) | infeasible < 0.1250, dropped < 0.0500 | 0.0000, 0.0000 | PASS |

On the real register, over the 207 multi-buyer parcels holding 839.60 credited units:

| statistic | observed | overturn threshold |
|---|---:|---:|
| parcels with no feasible statutory density | 0.2415 (50 parcels) | |
| credited-unit share held by those parcels | **0.4961** | 0.2500 |
| credited-unit share the best single density must drop | **0.1243** | 0.1000 |

Both breach. **OVERTURNED.** The substantive result is the second row of the computation:
adding one free temporal factor 0.965^k, which is a column of the statutory workbook and not
a free parameter, drops infeasibility from 0.4961 to 0.1531 and the dropped share from 0.1243
to 0.0354. Half the credited units in multi-buyer parcels sit in parcels the spatial-only
model cannot fit at the register's own printed precision, and a buyer-varying temporal term
absorbs about seventy per cent of that. The 298 allocations the pipeline files as "off ladder"
are the assumption's falsifying evidence recorded as missing data, exactly as registered.

The ADVERSARY's calibration was 0.4961 and 0.1789. The first reproduces exactly. The second
differs because "the single best density" is implemented here as the density maximising
covered credited **units**, which is the reading most favourable to the paper; both readings
are above threshold.

## A2. INADMISSIBLE. Both claims UNTESTED

| | requirement | observed | |
|---|---|---|---|
| control OVERTURNED | spread >= 0.0924, highest >= 0.95 | 0.4919, 1.0000 (truth 0.7447) | PASS |
| control SURVIVES | all three tie-breaks within 0.010 of 0.850, spread < 0.0462 | 0.8506 / 0.8338 / 0.8502, spread 0.0168 | **FAIL** |

The false case is caught decisively. The true case is not passed: with a true H of 0.8496 the
lowest-feasible tie-break returns 0.8338, off by 0.0158. Diagnosis, computed rather than
assumed: 44 of 207 parcels take a different maximal-coverage density under that tie-break and
26.67 of 714.55 credited units land on the wrong rung, giving a signed error of -0.0158. Only
1.67 units are Stage B ambiguities, so this is a parcel-level density bias and not a rung
tie-break. The attack's tie-break dimension therefore mixes level indeterminacy with a
rounding-induced bias present whether or not the level is identified.

The control was not adjusted. The grid was not run on real data. Both A2 claims, the stated
range 0.834 to 0.906 and H = 0.887 as a property of the market, are **UNTESTED**.

## A3. INADMISSIBLE. Claim UNTESTED, and T5 exonerated as registered

| | requirement | observed | |
|---|---|---|---|
| control OVERTURNED (in-district truly 0.50) | agreement with 1.00 >= 0.9500, a false pass | 0.3557 | **FAIL** |
| control SURVIVES (in-district truly 1.00) | >= 0.9500 overall and on level-identified | 1.0000, 1.0000 | PASS |

The register pre-registered this branch: "if instead the test correctly returns near zero, A3
is inadmissible and T5 is exonerated, which is a real and reportable outcome." That is what
happened. Planting a true 0.50 on every in-district allocation, the test detects it on 85.0
per cent of the 267 level-identified in-district allocations. The alleged false pass appears
only where the ADVERSARY said it would, on the 121 level-unidentified ones, at 0.8099.

So the in-district falsification is not the algebraic identity T5 alleged. It is a real test on
the two thirds of its sample where the parcel level is identified, and uninformative on the
other third. The registered claim is **UNTESTED**; the audit finding that produced the attack
is, on this evidence, wrong as stated.

## A4. INADMISSIBLE on two claims. The third is a control-free grid fact, OVERTURNED

Candidate space derived programmatically: the statutory workbook yields 44 within-family
ratios (38 excluding difficulty, reproducing the register's stated count), of which nine lie
in [0.80, 1.00) and none on a 0.05 lattice. The paper's own lattice was parsed by AST out of
`code/09_ladder_attack.py` rather than retyped. Union 55 values, 1,485 ordered pairs. Run
serially; the process pool in the first implementation was removed under the house rule.

| | requirement | observed | |
|---|---|---|---|
| control OVERTURNED (true ladder {1, 0.8696, 0.75}) | argmax = (0.8696, 0.75) | (0.8696, 0.75) at 1.0000; statutory pair ranks 228th | PASS |
| control SURVIVES (true statutory ladder) | argmax = (0.75, 0.50), margin > 0.0200 | argmax correct at 1.0000, margin **0.0091** to (0.752, 0.50) | **FAIL** |

The margin condition is unsatisfiable by a true ladder: the register's own enlargement put
0.752 into the candidate set, within rounding distance of 0.75, so a register generated from
the statutory ladder cannot separate them by 0.0200. The attack was made inadmissible by its
own construction. Argmax uniqueness and rung necessity are **UNTESTED**.

The third claim needs no estimator and therefore no control, in the same class as A0, and the
register says so explicitly: "a fact about the grid the ANALYST prints and not a matter of
degree". The printed fact is that the pipeline's grid holds exactly 53 ordered pairs, matching
the manuscript, over 13 distinct values {0.35, 0.40, ... , 0.95}, **all 13 on a 0.05 lattice**,
and neither 0.8696 nor 0.9091 is among them. The manuscript sentence "nothing near 0.87 or
0.91, which is where a buyer-varying strategic significance multiplier would have shown up,
comes close" describes a grid that never contained 0.87 or 0.91. **OVERTURNED.**

## A5. INADMISSIBLE. Claim UNTESTED

Nine membership rules derived from the build's own dimensions (min1, modal, intersect, and
mink at the 25th, 50th and 75th percentiles of both the per-district and the per district-area
centroid counts: k = 6, 23, 55, 63, 86, 144) times three neighbour tolerances times three
imputation statistics.

| | requirement | observed | |
|---|---|---|---|
| control OVERTURNED (true H 0.750, 50 km assignment in the grid) | some cell H > 0.9110 | max 0.9342 | PASS |
| control SURVIVES (exact NCA known, true H 0.8811) | every cell within 0.010 of truth, spread < 0.0243 | cells 0.9167 to 0.9259, deviation **0.0448**, spread 0.0092 | **FAIL** |

With every development's exact Character Area supplied, so that the imputation is exact by
construction, the grid still returns H about 0.04 above the truth. That displacement comes
from the recovery on the synthetic, not from the geography, so the attack cannot attribute a
high imputed H to a generous Character Area set, which is the whole confound it was written to
test. The grid was not run on real data. The 0.906 cut and the 14.2 per cent are **UNTESTED**.

## A6. Admissible. OVERTURNED, on one limb and by a hair

| | requirement | observed | |
|---|---|---|---|
| control OVERTURNED (resolution deterministic in the 8-class code, true H differing by 0.150) | between >= 100 per cent and H move >= 0.0243 | 100.00 per cent, 0.0492 | PASS |
| control SURVIVES (seeded Bernoulli, independent) | between < 20 per cent and H move < 0.010 | 6.73 per cent, 0.0052 | PASS |

Real register, both limbs:

| statistic | observed | thresholds |
|---|---:|---|
| eight-class between component, gain-site district | 2.65 per cent [1.08, 15.06] | overturn 100, weaken 50 |
| eight-class between component, permitting district | 5.01 per cent [3.16, 16.27] | as above |
| composition-reweighted H, registered cells | **0.9070** (from 0.8872) | must lie in 0.834 to 0.906 |
| composition-reweighted H, coarse cells | 0.9006 | inside |

**OVERTURNED**, and the reason matters. The decomposition limb does not fire at all: rural-urban
composition accounts for 2.65 and 5.01 per cent of the resolution gap against a 50 per cent
weakening threshold, so Section 5.9's claim that the ladder design escapes the mechanism that
killed the predecessor is well supported. What fires is the post-stratification: reweighting
the resolved sample to the register's own composition on gain-site RUC21 x permitting RUC21 x
responsible-body decile, over 151 of 177 cells covering 96.5 per cent of register units, moves
H to 0.9070, which sits 0.0008 above the top of the manuscript's stated range at full
precision. The coarse-cell variant stays inside at 0.9006. This is a mechanical breach of a
range that is 0.0008 too narrow, not a demonstration that composition drives H.

One fragility to record. The SURVIVES control passes on the allocation-level reading of "the
observed overall resolution rate" (0.7647) and fails on the credited-unit reading (0.4866),
where H moves 0.0119 against a 0.010 limit. Both were computed and printed. The allocation
reading is primary because a Bernoulli indicator is drawn per allocation. Under the other
reading A6 is inadmissible and its claim untested; the ADJUDICATOR should see that the only
adjudicated verdict resting on a 0.0008 margin also rests on a control that passes by 0.0048
on one reading and fails by 0.0019 on another.

## Withdrawal sweep

Run now so the cost of any withdrawal is visible, not because the ANALYST decides withdrawals.
Over 17 files (`SPEC.md`, `STAGE0.md`, `RESULTS.md`, the manuscript, the docx, the response to
reviewers, `figures/`, `results/`), the register's twenty distinctive strings survive in **272
places**. The heaviest are 0.887 (43), 0.906 (38), 0.834 (30), "14.2 per cent" (30), 1.19 (22),
"9.3 per cent" (18), "0.838 to 0.931" (11), "19.2 per cent" (10), "53 candidate" (9), "158 gain
sites" (9). Full counts and first locations in `code/v2/_sweep.json`.

## Tally

Six attacks registered. Two admissible, both OVERTURNED. Four inadmissible, five claims
untested. One control-free grid fact adjudicated OVERTURNED. Nothing survived, and nothing
was weakened: no registered statistic landed in a weakened band.

| attack | admissible | verdict |
|---|---|---|
| A1 identifying assumption within parcel | yes | OVERTURNED, 0.4961 and 0.1243 against 0.2500 and 0.1000 |
| A2 estimand grid, stated range | no | UNTESTED |
| A2 estimand grid, tie-break spread | no | UNTESTED |
| A3 in-district falsification | no | UNTESTED, and T5 exonerated as the register provided |
| A4 argmax uniqueness | no | UNTESTED |
| A4 fourth-rung necessity | no | UNTESTED |
| A4 named ratios 0.87 and 0.91 in the grid | control-free fact | OVERTURNED |
| A5 geography-imputed least favourable cut | no | UNTESTED |
| A6 composition mechanism | yes | OVERTURNED, reweighted H 0.9070 outside 0.834 to 0.906 |

## Deviations from the register

1. **A0 run twice.** The register names four results files and "the stated precision"; the
   implementation in the tree used nine files and 1/x expansions. Both were run. Neither found
   an unreconciled token, so the deviation changes nothing, but only the strict run is evidence.
2. **A4 run serially.** The process pool in `06_a4.py` violates the house one-job rule;
   `06b_a4_serial.py` is the same computation without it. Runtime 484 s. Results identical.
3. **A4's difficulty family kept.** The register states 38 derived ratios, which is the count
   excluding difficulty; keeping it as the register's own instruction to read sheet G-3 requires
   gives 44. The larger set is a superset and contains all nine named ratios.
4. **A1 "single best density" implemented as maximising covered credited units**, not covered
   allocation count. This is the reading most favourable to the paper. It moves statistic (c)
   from the ADVERSARY's 0.1789 to 0.1243; the verdict is unchanged.
5. **A6's OVERTURNED control run in two parts.** The register specifies one construction; the
   implementation adds a second. The registered single construction satisfies both registered
   conditions on its own (between 100.00 per cent, H move 0.0492), so admissibility does not
   depend on the addition.
6. **A6's "observed overall resolution rate" is ambiguous** between the allocation-level and
   credited-unit-weighted readings. Both were computed. Recorded above, not resolved here.
7. **A2, A3, A4 and A5 were not run on real data.** Protocol v2 section 2: an inadmissible
   attack's result is not reported. No control was adjusted to make an attack admissible.
