# UK-20 attack register, adversarial protocol v2

Registered 2026-08-06 by the ADVERSARY. Append only. Amendments are appended with reasons and
are never overwritten.

Role separation. The ADVERSARY who wrote this file has read `SPEC.md`, `STAGE0.md`,
`RESULTS.md`, `manuscript/MANUSCRIPT.md`, `manuscript/response-to-reviewers.md` and
`data/DATA-MANIFEST.md`, and has read the raw inputs `data/raw/bng_sites_full.json` and
`data/raw/statutory_biodiversity_metric_1_0_4.xlsx`. The ADVERSARY has NOT opened
`code/03_build_panel.py`, `code/04_headline.py`, `code/05_attack.py`, `code/06_supporting.py`,
`code/08_ladder.py`, `code/09_ladder_attack.py`, `code/10_ladder_supporting.py`,
`code/9x_redteam_fixes.py`, nor any file in `results/`, nor any file in `data/processed/`.
Structural facts about the code were obtained only by `grep -l` for `_shared` and `sys.path`,
which returned no files and revealed no logic.

Every derived number in this register was computed by the ADVERSARY from the raw register and
the raw statutory workbook using the shared venv at SEED = 0, and is reproducible from those two
files alone. Derived numbers are marked ADVERSARY-DERIVED and are inputs to falsification
thresholds, not results.

---

## Part 0. Manuscript numbers checked against the results record before attacking

Batch A's third lesson is that the abstract is where things go wrong, so this was checked first.
Every quantity in the abstract of `manuscript/MANUSCRIPT.md` was compared against the
corresponding statement in `RESULTS.md`, and the arithmetic relations between them were closed
by hand.

Agreeing: 1,687 of 2,419 allocations; 158 gain sites; 39.1 per cent of allocations and 32.7 per
cent of credited units discounted; 12.4 per cent on the bottom rung; H = 0.887 with interval
0.838 to 0.931; 0.834 within parcel; 0.906 imputed over 98.3 per cent of credited units; 14.2
per cent and 19.2 per cent over-delivery; about nine per cent assumption-free floor; p = 0.000;
53 candidate ladders; 99.2 per cent on 367 in-district allocations; the retired +2.80 shift.

Closing correctly: 892.45 + 268.55 + 164.80 = 1,325.80, and the credited-unit-weighted mean of
{1, 0.75, 0.5} on those weights is 0.88720. P = 1,580.12 / 1,325.80 = 1.19180. W = 254.32.
254.32 / 1,580.12 = 16.10 per cent. 290.61 / 1,325.80 = 0.21920 hectares per credited unit.
Unresolved units 2,724.72 minus 1,325.80 = 1,398.92, which is 51.34 per cent. Assumption-free
bounds: (1,176.25 + 1,398.92) / 2,724.72 = 0.9451 and (1,176.25 + 699.46) / 2,724.72 = 0.6884;
premium bounds (1,580.12 + 1,398.92) / 2,724.72 = 1.0933 and (1,580.12 + 2,797.84) / 2,724.72 =
1.6067. All reconcile.

One presentational divergence from the paper's own standing rule, recorded but not attacked.
The rule as restated in `RESULTS.md` is that the abstract carries the least favourable end.
The least favourable coverage cut is H = 0.906. The abstract's leading sentence carries 0.887
and relegates 0.906 to a subordinate clause. This is a rewrite item, not a claim to adjudicate.

Not checkable by the ADVERSARY: whether `RESULTS.md` itself is faithful to `results/*.json`.
That comparison is registered as a mechanical task for the ANALYST in A0 below.

**A0, non-adversarial precondition.** Before any attack is run, the ANALYST greps every number
appearing in the abstract, Tables 1 to 8 and the conclusion of `MANUSCRIPT.md` against the
corresponding key in `results/ladder.json`, `results/ladder_attack.json`,
`results/ladder_supporting.json` and `results/redteam_fixes.json`, and prints any value that
does not appear in a results object at the stated precision. This is a check, not an attack, and
carries no falsification condition. It exists because UK-16 failed exactly here.

---

## Part 1. Audit of the attacks this paper already passed

The paper reports its pre-specified attacks as Findings 2, 3 and 4 of `RESULTS.md` and Sections
5.2, 5.3 and 5.4 of the manuscript. Nine distinct tests are identifiable. The question asked of
each is the v2 question: was it CAPABLE of returning a result that contradicted the claim it was
said to test.

**T1, permutation placebo (Finding 2).** Capable of failing, and genuine. Off-target. It shuffles
whole trades between parcels and measures the exact-reproduction rate of the ladder. Reproduction
rate is not H. No value of the placebo statistic could have moved 0.887, changed its sign, or
touched the cut range. Referee two said this and the response accepted it, then left the test in
place as one of four supports for a headline it cannot reach. Genuine but cannot contradict the
abstract.

**T2, ladder profile over 53 candidate pairs (Finding 2).** NOT CAPABLE. Two defects, both on the
v2 signature list. First, a hand-written candidate list: the paper names 53 pairs and prints five,
every one of them a multiple of 0.05. Second, and decisively, a candidate grid with no point
between its own decision boundaries. The paper's own sentence is that "nothing near 0.87 or 0.91,
which is where a buyer-varying strategic significance multiplier would have shown up, comes
close". The statutory workbook's strategic-significance multipliers are 1.15, 1.10 and 1.00
(sheet G-3), so a buyer-varying strategic significance produces ratios 1/1.15 = 0.8696 and
1/1.10 = 0.9091. Neither is a multiple of 0.05. ADVERSARY-DERIVED from the workbook: the full set
of buyer-varying ratios the metric can generate that lie in [0.80, 1.00) is {0.8075, 0.8368,
0.8672, 0.8696, 0.8986, 0.9091, 0.9312, 0.9565, 0.9650}, and not one lies on a 0.05 lattice. The
test that was run could not have contained the alternative it says it rejected.

**T3, rung necessity, fourth rung at 0.25 (Finding 2).** NOT CAPABLE. A hand-written single
candidate, and the single candidate chosen is the one furthest from anything that could compete.
A fourth rung at 0.25 buying 0.0007 is uninformative about a fourth rung at 0.87 or 0.93. The
fourth-rung sweep over a derived grid was not run.

**T4, rounding subsamples (Finding 2).** Capable, and genuine: the placebo mean does rise from
0.5339 to 0.6219 as the sample tightens, which is real degradation honestly shown. Off-target for
the same reason as T1: it reports reproduction rates and never reports H on those subsamples, so
no outcome could have moved the headline number.

**T5, in-district hard falsification (Finding 3, the abstract's identification claim).** NOT
CAPABLE, and this is the most serious finding of the audit. It is close to an algebraic identity
on the subpopulation it examines, and it is a control world that does not embody the truth of the
claim it is meant to confirm. The estimator identifies only RATIOS of multipliers within a parcel:
if every buyer of a parcel sits on the same rung, then for any candidate rung m the pair
(g/m, m) fits the register's printed values exactly as well as (g, 1.00), and the estimator's own
stated tie-break, "ties broken towards the highest mean multiplier", resolves that indeterminacy
to 1.00. An in-district allocation is precisely the case most likely to sit in a parcel whose
buyers are all local and therefore all on one rung. The test therefore returns 1.00 on those
allocations whatever the truth is. No positive control was run in which in-district allocations
truly sit below the top rung. Until one is, 99.18 per cent agreement is not evidence.

**T6, concordance with the statutory rule at kappa 0.545 (Finding 3).** Capable, and it did bite:
exact concordance is only 73.36 per cent and 113 allocations recovered at 1.00 are required at
0.50. But no threshold was registered before the number was seen. The chance-agreement rate
implied by the paper's own Table 5 margins is 0.4143, which is what makes kappa 0.545, and it is
never used as a decision rule. This is the "control threshold chosen rather than derived from its
own null" signature in its weakest form: the threshold is absent rather than chosen.

**T7, distance gradient (Finding 3).** Capable, and genuine. One presentational caveat: the
monotone series displayed is the unweighted allocation share at rung 1.00, while the
credited-unit-weighted series, which is the currency H is computed in, is 99.5, 85.8, 63.7, 56.8,
17.8, 22.4 per cent and is NOT monotone. The red team found the mislabel, corrected the label,
and kept the monotone quantity in the table. The H column itself is monotone and is the load
bearing one, so the finding survives the caveat.

**T8, selection on size (Finding 4).** Capable, on-target, and it fired. This is the only attack
in the set that did real work and it correctly moved the paper to WEAKENED. Two v2 defects
remain inside it. Its resolution is a three-point cut list written by hand, not a grid derived
from the dimensions the pipeline varies. And the cut it elects as least favourable, the
geography-imputed 0.906 that carries the abstract, is produced by an instrument the paper itself
describes as "generous by construction", whose known bias runs in exactly the direction that
makes the number look conservative.

**T9, the identifying assumption itself.** NOT TESTED ANYWHERE. The assumption that a parcel's
undiscounted density is buyer-invariant is falsifiable within multi-buyer parcels, and no attack
tests it. ADVERSARY-DERIVED from the raw register: of the 207 parcels cited singly by two or more
allocations, 50 admit NO density and no assignment of statutory rungs consistent with the
register's own printed precision. Those 50 parcels hold 416.54 of the 839.60 credited units in
multi-buyer parcels, or 49.6 per cent. The estimator's resolution criterion is agreement with a
rung, so those allocations leave the sample as "unresolved" rather than entering it as evidence
against the assumption.

**Were they genuine?** Partly, and not where it matters. Four of the nine (T1, T4, T7, T8) are
honest tests that could have failed, and T8 did. Two (T6, T7) are on-target but under-registered.
Two (T2, T5), which are the two the abstract cites as its identification evidence, could not have
returned the answer they are said to have returned. One (T3) is decorative. The one test that
would decide the paper (T9) was never written. The pattern is the wave-3 pattern: the tests that
carry the headline are the ones incapable of contradicting it, and the tests that were capable
are pointed at quantities the headline does not depend on.

---

## Part 2. What this paper inherits

**Cross-paper shared code: none.** `grep -l "_shared"` and `grep -l "sys.path"` over all thirteen
scripts in `code/` return no files. UK-20 imports nothing from
`05-paper-workspaces/_shared-credit-data/` or `05-paper-workspaces/_shared-infrastructure/`. The
batch A propagation channel, in which `assign_regime(orig_year)` in `gse_freddie.py` made every
macroeconomic regime boundary also a vintage displacement in UK-M1 to UK-M4, has no analogue
here. Two shared dependencies remain and neither touches a number: the venv at
`_shared-credit-data/.venv`, and `_shared-tools/md_to_docx.py` for the G4 conversion. A defect in
either produces a crash or a formatting fault, not a wrong estimate.

**Internal shared build: one, and it is load bearing three times over.** `code/03_build_panel.py`
builds the geography in pure Python, and `data/processed/geo_tiers.parquet` carries it forward.
That single build produces: the district polygons and the even-odd ray cast that places gain
sites; the district and NCA neighbour relations, hashed from boundary vertices at 250 m and 500 m
against generalised boundaries; and the per-district NCA set, sampled by LSOA population-weighted
centroids at a mean of 2.73 NCAs per district. Three separate results consume it.

1. The "required rung" in Finding 3, which is the paper's independent validation of the recovered
   multiplier and the source of kappa 0.545 and the 99.2 per cent in-district figure.
2. The geography-imputed cut in Finding 4, which IS the abstract's 0.906 and its 14.2 per cent.
3. The rural-urban classification behind Finding 5 and behind the decomposition that retired the
   predecessor headline in Section 5.9.

The exposure is that a defect there moves the validation and the headline in the SAME direction.
A too-generous NCA set raises the required rung, which raises measured concordance with the top
rung and simultaneously raises the imputed multiplier of the unresolved half, which raises H
towards 1. The paper reads the first as confirmation and the second as conservatism. They are one
instrument, biased once. The paper states the generosity in its provenance notes and does not
propagate the consequence.

A second, cheaper channel. `data/processed/ladder_all.parquet` is consumed by both
`09_ladder_attack.py` and `9x_redteam_fixes.py`. The red-team recomputation therefore reads the
object it is checking rather than rebuilding it, so "reproduces byte-identically" is a statement
about determinism, not about correctness. Batch A's section 4 finding applies: a red-team folder
is not evidence of verification.

A third. The retired deprivation design and the surviving ladder design share the same panel.
The rural-urban structure that accounted for 145.5 per cent of the retired headline is still in
the data. It cannot dissolve H, because H is a mean and not a difference, but it can drive which
allocations resolve. That is registered as A6.

---

## Part 3. Registered attacks

Six attacks. A1 and A2 attack the abstract's headline directly. A3, A4 and A5 attack the three
supports the abstract cites for it. A6 attacks the paper's claim that it is immune to the
mechanism that killed its predecessor. Each carries a confound, an exact computation, a
falsification condition as a number, and the two positive controls required by protocol v2
section 2.

All candidate spaces below are enumerated programmatically from the dimensions the pipeline
actually varies, discovered by the ANALYST by inspecting `code/03_build_panel.py`,
`code/08_ladder.py`, `code/09_ladder_attack.py` and `code/10_ladder_supporting.py`, and are
printed in full alongside the winning cell. No hand-written candidate list is admissible. Where
this register states a starting grid it is a floor on the space, not a substitute for it.

Synthetic control registers are built by `attacks/build_synth.py` from the real parcel, hectare
and buyer structure of `data/raw/bng_sites_full.json`, with credited units recomputed from
assigned true multipliers and rounded to two decimal places and hectares to four, so that the
printed precision of the synthetic register matches the real one exactly. SEED = 0.

---

### A1. The identifying assumption is falsifiable within parcel, and the estimator drops the falsifying cases

Claims attacked: the abstract's "because a fixed gain-site parcel has one buyer-invariant unit
density, the ratio of credited units per conveyed hectare across two buyers of the same parcel is
the ratio of their multipliers"; Section 5.3's conclusion that the recovered quantity is the
spatial multiplier; the whole of H.

**Confound.** A second buyer-varying term exists in the statutory metric. The temporal multiplier
falls at 3.5 per cent a year from the delay between the impact and the habitat reaching target
condition, and that delay depends on when the buying development lands, not on the land. Two
buyers of one parcel one year apart differ by 0.9650, four years apart by 0.8672. If any such
term is present, u_i / h_ij varies within parcel for a reason that is not space, and H is a
mixture. The paper's answer is Section 5.3, which argues from three directions but never tests the
assumption on the set where it is testable. Worse, the estimator's resolution criterion is
consistency with a rung, so an allocation that violates the assumption is recorded as
"unresolved" and leaves the sample. The 298 allocations reported as "off the ladder" are the
assumption's own falsifying evidence, filed as missing data.

**Exact computation.** Restrict to allocations citing exactly one improvement area parcel with
areaUnits greater than zero and conveyed hectares greater than zero, keyed by (site
referenceNumber, habitatReference); the ADVERSARY reproduces the paper's own stated counts on
this definition, 1,457 allocations across 403 parcels of which 207 have two or more buyers, which
fixes the definition. For each of the 207 multi-buyer parcels, sweep the candidate density over
every endpoint of every interval (u_i minus 0.005) / (m (h_i plus 0.00005)) and (u_i plus 0.005)
/ (m (h_i minus 0.00005)) for m in {1, 0.75, 0.5}, and record whether any single density places
every buyer of the parcel on some rung. Report (a) the share of the 207 parcels with no feasible
solution, (b) the share of the 839.60 multi-buyer credited units held by those parcels, and (c)
across all 207 parcels, the credited-unit share that the single best density must leave off the
ladder. Then repeat (a) to (c) after adding one free buyer-varying temporal factor drawn from the
workbook's G-4 column, 0.965 to the power k for integer k, and report how much of the
infeasibility it absorbs.

**FALSIFICATION CONDITION.** The claim that within-parcel variation in units per hectare is the
spatial multiplier is OVERTURNED if either the credited-unit share of multi-buyer parcels with no
feasible statutory solution is at or above 0.2500, or the credited-unit share that the best single
density must drop is at or above 0.1000. It is WEAKENED if either statistic lies between half the
threshold and the threshold. It SURVIVES only if both fall below 0.1250 and 0.0500 respectively.

ADVERSARY-DERIVED baseline on the raw register, for calibration and not as the verdict: the two
statistics are 0.4961 and 0.1789. Both are above threshold. The ANALYST must recompute them with
the pipeline's own parcel key and precision convention, since a different key or a different
rounding convention will move them, and the verdict is taken from the ANALYST's numbers.

**Positive control, OVERTURNED.** Synthetic register on the real parcel and hectare structure with
true credited units u_i = m_i tau_i g_j h_ij, where m_i is the rung the observable geography
requires, g_j is drawn once per parcel from a lognormal fitted to the observed spread of u/h, and
tau_i = 0.965 to the power k with k drawn uniformly from {0, 1, 2, 3, 4} per allocation. The
claim is FALSE by construction, since the recovered quantity is m tau and not m. The attack must
return infeasible unit share at or above 0.2500. If it does not, A1 is inadmissible and its claim
is untested.

**Positive control, SURVIVES.** The same synthetic register with tau_i = 1 for every allocation,
so that the spatial multiplier is the only buyer-varying term and the claim is TRUE by
construction. The attack must return infeasible unit share below 0.1250 and drop share below
0.0500. If it does not, the attack is measuring rounding rather than the confound and is
inadmissible.

---

### A2. The headline is a point in a derived estimand grid, and the paper reports three points from it

Claims attacked: H = 0.887; the stated honest range 0.834 to 0.906; "the remaining exposure is
coverage, not identification".

**Confound.** Three free choices sit between the register and the number, and the paper varies only
one of them. First, the tie-break: 138 resolved allocations admitted more than one feasible rung
and were assigned the highest, and every parcel with no within-parcel rung variation is level
unidentified and is resolved to 1.00 by the same rule. ADVERSARY-DERIVED: 43 of the 157 feasible
multi-buyer parcels, holding 87.92 credited units, admit a uniform rescaling of their whole rung
vector and are therefore level unidentified even inside the within-parcel set that the paper calls
its most direct cut. The 524 recovered densities include roughly 315 parcels that are single buyer
or residual derived, where no within-parcel level information exists at all. Second, the weight:
H weights by credited units u_i = m_i g_j h_ij, so the weight is itself proportional to the
quantity being averaged and discounted trades are down-weighted exactly in proportion to their
discount. Weighting instead by the gain-site value conveyed, u_i / m_i, which is the ecological
quantity the paper says is at stake, gives sum(u) / sum(u/m) = 1 / P = 0.8391 on the identical
resolved sample, 0.048 below the headline. Third, coverage, which the paper does vary.

**Exact computation.** Build the cut grid programmatically as the Cartesian product of the
dimensions the pipeline already varies, read from the scripts: tie-break in {highest feasible,
lowest feasible, mid feasible} times weight in {credited units u, conveyed value u/m, conveyed
hectares h, unweighted allocation count} times coverage in {within-parcel identified only,
directly recovered, geography imputed} times printed-precision restriction in {all, 5 per cent,
2 per cent, 1 per cent, 0.5 per cent, the five the pipeline already computes} times unit currency
in {area only, area plus hedgerow plus watercourse}. Compute H and P in every cell, print the full
grid sorted, and print the winning cell beside every number the manuscript reports.

**FALSIFICATION CONDITION.** The manuscript's stated range "0.834 to 0.906 across defensible cuts"
is OVERTURNED if the derived grid contains any cell with H above 0.9110 or below 0.8290, that is
outside the stated range by more than 0.005. Separately, H = 0.887 is OVERTURNED as a property of
the market rather than of the estimator if the spread of H across the tie-break dimension alone,
holding weight and coverage at the paper's own choices, is at or above 0.0924, the width of the
reported 95 per cent interval. It is WEAKENED if that spread lies between 0.0462 and 0.0924. It
SURVIVES only if the spread is below 0.0462 and every cell of the grid lies inside 0.829 to 0.911.

**Positive control, OVERTURNED.** Synthetic register in which every parcel has exactly one true
rung among its buyers, so no within-parcel level information exists anywhere, with true rungs
assigned to give a true credited-unit-weighted H of 0.700. The claim that H is recovered from the
data is FALSE by construction, because the tie-break alone sets the level. The tie-break spread
must be at or above 0.0924, and the highest-feasible tie-break must return H at or above 0.95
against a truth of 0.70.

**Positive control, SURVIVES.** Synthetic register in which every parcel has at least two distinct
true rungs among its buyers, with true H = 0.850. The claim is TRUE by construction: the level is
identified in every parcel. All three tie-breaks must return H within 0.010 of 0.850, and the
tie-break spread must be below 0.0462.

---

### A3. The in-district falsification cannot fail

Claim attacked: the abstract's "a hard in-district falsification agrees with the statute on 99.2
per cent of the 367 allocations where it binds", and Section 5.3's use of it as the primary
evidence that the recovered quantity is spatial rather than temporal.

**Confound.** As set out in T5. An in-district allocation is the case most likely to sit in a
parcel all of whose buyers are local and therefore on one rung, and such a parcel is level
unidentified, and the estimator's tie-break resolves it to 1.00. Agreement is then produced by the
tie-break, not by the market.

**Exact computation.** Partition the 367 in-district allocations by whether their parcel is level
identified, defined as in A2 by the existence of two feasible densities whose maximal rung vectors
are not uniform rescalings of one another. Report the agreement rate with rung 1.00 separately on
each partition, with counts and credited units. Then run the entire in-district test, unchanged
and with the pipeline's own code path, on the two synthetic registers below.

**FALSIFICATION CONDITION.** The 99.2 per cent agreement is OVERTURNED as an independent validation
if any one of the following holds: the agreement rate on level-identified in-district allocations
falls below 0.9000; or fewer than 150 of the 367 in-district allocations are level identified; or
the OVERTURNED control below returns agreement with rung 1.00 at or above 0.9500. It is WEAKENED
if the level-identified agreement rate falls between 0.9000 and 0.9500 with at least 150 such
allocations. It SURVIVES only if at least 150 in-district allocations are level identified, their
agreement rate is at or above 0.9500, and the OVERTURNED control returns below 0.9500.

**Positive control, OVERTURNED.** Synthetic register with the real parcel and buyer structure in
which every in-district allocation is given a true multiplier of 0.50 and every other allocation
its geography-required rung. The claim that the test detects the true in-district rung is FALSE by
construction. The test must return agreement with 1.00 at or above 0.9500, demonstrating a false
pass. If instead the test correctly returns near zero, A3 is inadmissible and T5 is exonerated,
which is a real and reportable outcome.

**Positive control, SURVIVES.** Synthetic register in which in-district allocations truly sit at
1.00 and every parcel is constructed to have at least two distinct rungs among its buyers, so the
level is identified everywhere. The test must return agreement at or above 0.9500 on the full set
AND at or above 0.9500 on the level-identified subset.

---

### A4. The ladder grid does not contain the alternative it is said to reject

Claims attacked: the abstract's "a free refit over 53 candidate ladders recovers the statutory
0.75 and 0.50 unprompted"; Section 5.2's "nothing near 0.87 or 0.91, where a buyer-varying
strategic-significance multiplier would have shown up, comes close"; the rung-necessity result.

**Confound.** The alternatives that matter are the ratios the statutory metric itself can generate
between two buyers of one parcel, and none of them lies on a 0.05 lattice. Every reported member
of the paper's grid is a multiple of 0.05.

**Exact computation.** Derive the candidate ladder space programmatically from
`data/raw/statutory_biodiversity_metric_1_0_4.xlsx` alone: read the strategic significance
multipliers and the connectivity multipliers from sheet G-3, the difficulty multipliers from sheet
G-3, the spatial multipliers from the G-3 spatial risk block, and the 33 temporal multipliers from
sheet G-4 column C. Form every pairwise ratio in the open interval (0.05, 1). ADVERSARY-DERIVED,
this yields 38 distinct non-unit ratios, of which nine lie in [0.80, 1.00): 0.8075, 0.8368,
0.8672, 0.8696, 0.8986, 0.9091, 0.9312, 0.9565, 0.9650. Take the union of that derived set with
whatever lattice `09_ladder_attack.py` already enumerates, print the union and its size, and refit
the recovery on every ordered pair {1, x, y} with 1 > x > y drawn from it. Print the full sorted
reproduction-rate table and the argmax. Separately, refit with a fourth rung swept over the same
derived set rather than fixed at 0.25, and report the best fourth rung and what it buys.

**FALSIFICATION CONDITION.** "The statutory pair is the unique argmax" is OVERTURNED if the
statutory pair {1, 0.75, 0.50} is not the argmax over the enlarged space, or if any other pair
reaches a reproduction rate within 0.0200 of it. "Nothing near 0.87 or 0.91 comes close" is
OVERTURNED outright if 0.8696 and 0.9091 were absent from the original 53-pair grid, which is a
fact about the grid the ANALYST prints and not a matter of degree. The rung-necessity claim is
OVERTURNED if the best swept fourth rung buys at or above 0.0200 in reproduction rate against the
0.0007 reported for a fourth rung at 0.25. The set SURVIVES only if the statutory pair remains
the argmax with a margin above 0.0200, the two named ratios were in the original grid, and the
best swept fourth rung buys below 0.0050.

**Positive control, OVERTURNED.** Synthetic register generated with a true three-rung ladder of
{1, 0.8696, 0.75}, that is a strategic-significance ladder rather than a spatial one, on the real
parcel and hectare structure. The claim that the data pick the statutory rungs is FALSE by
construction. The refit over the enlarged space must return {1, 0.8696, 0.75} as argmax, not
{1, 0.75, 0.50}.

**Positive control, SURVIVES.** Synthetic register generated with the true statutory ladder
{1, 0.75, 0.50}. The refit over the enlarged space must return {1, 0.75, 0.50} as argmax with a
margin above 0.0200 over the runner-up.

---

### A5. The least favourable cut is manufactured by the instrument the paper calls generous

Claims attacked: the abstract's "14.2 per cent on the least favourable of three coverage cuts";
"rising to 0.906 when imputed across 98.3 per cent of credited units"; the standing-rule
statement that 0.906 is the least favourable end.

**Confound.** The 0.906 cut imputes a multiplier to 1,352.79 unresolved credited units, half the
register, from the statutory tier that the observable geography assigns. That geography is built
by sampling each district's NCA set from LSOA population-weighted centroids, and the paper states
that the set "is generous by construction, which makes the top rung an upper bound". A generous
NCA set raises required rungs, raises imputed multipliers, and raises H towards 1. The standing
rule then elects the highest H as least favourable and puts it in the abstract. The number the
paper presents as its conservative magnitude is the one the instrument's acknowledged bias
produces. Arithmetically, for the imputed cut to reach 0.9062 on 2,678.59 units given the resolved
1,176.25 unit-multiplier product on 1,325.80 units, the unresolved 1,352.79 units must be imputed
at a mean multiplier of about 0.925, above the resolved sample's own 0.887 and above two of the
three tier means in Table 5.

**Exact computation.** Enumerate the admissible geography constructions programmatically from the
layers the panel already holds, discovered by reading `03_build_panel.py`, and at minimum: NCA
membership rule in {at least one LSOA population-weighted centroid, the rule in use; at least k
centroids, for k at the 25th, 50th and 75th percentiles of the observed per-district centroid
count; any NCA whose polygon intersects the district polygon; the modal NCA only} times neighbour
vertex tolerance in {250 m, 500 m, the two the build already uses} times tier imputation statistic
in {mean, median, mode}. Recompute the geography-imputed H and P in every cell. Print the grid and
the winning cell.

**FALSIFICATION CONDITION.** The abstract's range and magnitude are OVERTURNED if any cell of the
derived grid returns imputed H above 0.9110, that is outside the manuscript's stated range by more
than 0.005, or equivalently returns over-delivery below 14.2 per cent on a construction at least as
defensible as the one in use. They are WEAKENED if the grid's spread in H is at or above 0.0243,
one bootstrap standard error, without breaching 0.9110. They SURVIVE only if every cell returns H
in 0.8960 to 0.9110 and over-delivery at or above 14.2 per cent.

**Positive control, OVERTURNED.** Synthetic register with a true credited-unit-weighted H of 0.750
over the whole register, paired with a deliberately over-generous geography in which every district
is assigned every NCA within 50 km of its centroid. The claim that the imputed cut is conservative
is FALSE by construction, since the imputation will place unresolved units on the top rung. At
least one cell of the derived grid must return H above 0.9110.

**Positive control, SURVIVES.** Synthetic register with a true H of 0.887 in which every
development's point location, and therefore its exact NCA, is known and used, so the imputation is
exact. Every cell of the derived grid must return H within 0.010 of 0.887 and the grid spread must
be below 0.0243.

---

### A6. The predecessor's composition mechanism, applied to the survivor

Claims attacked: Section 5.9's "the spatial-multiplier design avoids that failure by construction
... there is no third variable to decompose it into"; H as a statement about the realised market
rather than about one segment of it; Section 5.5's two-business-models reading.

**Confound.** The retired headline died because the eight-class rural-urban between component was
4.077, or 145.5 per cent of it. H cannot die the same way, because a mean is not a difference. But
the same composition can decide WHICH allocations resolve. Multi-buyer parcels are large broker
banks: one responsible body holds 542.22 of the 1,325.80 resolved credited units, 40.9 per cent,
and land for habitat creation is rural. If resolution is a function of the rural-urban class of the
gain site, then H is the multiplier of the rural broker-bank segment reported as the multiplier of
the market, and the paper's own Finding 5 already shows the multiplier differs by destination
class, 0.865 urban against 0.909 rural.

**Exact computation.** Run the retired design's own decomposition, unchanged in form, on two new
dependent variables. First, the resolution indicator: decompose the resolved minus unresolved gap
in the credited-unit-weighted resolution rate into an eight-class rural-urban between component and
a within-class residual, for the gain-site district and for the permitting district separately, and
report the between component as a percentage of the gap with its cluster-bootstrap interval at
4,000 draws over gain sites and a minimum detectable effect. Second, H itself: post-stratify the
resolved sample to the whole register's composition on the cells the panel already carries,
rural-urban class of gain-site district times rural-urban class of permitting district times
responsible-body decile, and recompute H and P. Report the reweighted H beside the unweighted one
and print the cell counts.

**FALSIFICATION CONDITION.** The claim that the ladder design is free of the composition mechanism
is OVERTURNED if the eight-class rural-urban between component accounts for 100 per cent or more of
the resolved-versus-unresolved resolution-rate gap, the threshold at which the predecessor failed
being 145.5 per cent, or if the composition-reweighted H falls outside the manuscript's stated cut
range 0.834 to 0.906. It is WEAKENED if the between component lies between 50 and 100 per cent, or
if the reweighted H differs from 0.887 by at least one bootstrap standard error, 0.0243, without
leaving the range. It SURVIVES only if the between component is below 50 per cent and the
reweighted H is within 0.0243 of 0.887.

**Positive control, OVERTURNED.** Synthetic register in which the resolution indicator is a
deterministic function of the gain site's eight-class rural-urban code and of nothing else, and in
which the true H differs by 0.150 between the urban and rural halves. The claim is FALSE by
construction. The decomposition must attribute at or above 100 per cent of the gap to the between
component and the reweighted H must move by at least 0.0243.

**Positive control, SURVIVES.** Synthetic register in which the resolution indicator is a seeded
Bernoulli draw at the observed overall resolution rate, independent of every geography, of the
responsible body and of m. The between component must fall below 20 per cent and the reweighted H
must lie within 0.010 of the unweighted H.

---

## Part 4. Adjudication and standing instructions

The ANALYST implements and runs A0 and A1 to A6 exactly as written and may not alter any
falsification condition. Where an attack cannot be implemented as registered, the ANALYST records
why and returns to the ADVERSARY, who amends this file by appending. Both positive controls must
be run for every attack, and the control results must be printed before the real result. An attack
that fails either control is inadmissible, is struck from the register with its reason appended,
and its claim is recorded as UNTESTED, which is not the same as true.

The ADJUDICATOR, who has written none of the above, reads each computed statistic against its
registered threshold and records SURVIVES, WEAKENED or OVERTURNED mechanically. No judgement about
whether a finding is really fine is admissible at that step.

If any claim is withdrawn, the withdrawal is a repository-wide operation: a script greps
`SPEC.md`, `STAGE0.md`, `RESULTS.md`, `manuscript/MANUSCRIPT.md`, `manuscript/UK20.docx`,
`manuscript/response-to-reviewers.md`, `figures/` and `results/` for the withdrawn number and every
distinctive phrase carrying it, and reports every surviving instance. The distinctive strings for
this paper are: 0.887, 0.8872, 0.906, 0.9062, 0.834, 0.8343, 14.2 per cent, 19.2 per cent, 9.3 per
cent, 1.19, 1.1918, 254.32, 99.2 per cent, 99.18, 53 candidate, kappa 0.55, 0.5451, 1,687, 158
gain sites, 0.838 to 0.931.

Nothing in this register is a finding. Every number marked ADVERSARY-DERIVED is a calibration of a
threshold, computed from raw inputs before any attack was run, and the verdicts are taken from the
ANALYST's numbers under the ADJUDICATOR's reading.
