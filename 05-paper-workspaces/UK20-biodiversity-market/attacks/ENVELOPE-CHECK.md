# UK-20 envelope check

Run 2026-08-08 by the ANALYST at the measurement stage, after the v2
adjudication. Tool: `_shared-tools/candidate_space.py` v1.0, driven by
`code/v2/11_envelope.py`; supporting measurements in `code/v2/12_composition.py`
and `code/v2/13_joint_refit.py`; machine outputs in `code/v2/_envelope.json`,
`code/v2/_composition.json`, `code/v2/_joint_refit.json`. SEED = 0, single
process. This stage measures; the manuscript was not edited and the submission
gate was not run.

Reproduction before anything else: the evaluation machinery returns the
paper's own numbers at the paper's own cell. H direct 0.8872, within-parcel
0.8343, geography-imputed 0.9062; over-delivery 19.18, 28.41 and 14.17 per
cent. All six match `results/ladder*.json` exactly.

## 1 Withdrawn strings, listed before the sweep

`attacks/WITHDRAWN.txt` was written before any sweep ran, from
`V2-ADJUDICATION.md` section 8 plus the one v1-era withdrawal (the "at least
14.2 per cent" hard floor). Sweep over the workspace (gate suffixes, gate
live/audit classification):

| pattern | live hits | audit hits | where the live hits sit |
|---|---:|---:|---|
| one buyer-invariant unit density | 1 | 1 | MANUSCRIPT.md abstract |
| It is the spatial multiplier | 1 | 2 | MANUSCRIPT.md 5.3 |
| nothing near 0.87 or 0.91 | 2 | 7 | MANUSCRIPT.md 5.2, RESULTS.md |
| of which 994 have at least one buyer | 2 | 2 | MANUSCRIPT.md 3.2, RESULTS.md |
| mean spatial risk multiplier | 4 | 1 | MANUSCRIPT.md, 08_ladder.py, 9v_visual_abstract.py |
| at a spatial risk multiplier | 3 | 1 | MANUSCRIPT.md, RESULTS.md |
| at least 14.2 | 13 | 2 | RESULTS.md, response-to-reviewers.md, 9v/9x code, redteam_fixes.json |

26 live hits in total. Most of the "at least 14.2" hits sit on lines that
document its withdrawal and will be marker-exempt at the gate; the label
strings and the four adjudicated sentences are live claims the repair must
clear.

## 2 The derived spaces

All levels were read off the pipeline source by extractors; the tool refuses
hand-written lists. Sources parsed, with sha256 prefixes:
`code/08_ladder.py` 37d097d52c8a28ca, `code/09_ladder_attack.py`
00c7edcc89367a5b, `code/v2/lib_ladder.py` d1a1a76db0764c53,
`code/v2/04_a2.py` 99d94a93822c5b60, and for S3 `code/v2/07_a5.py` with
`code/v2/lib_geo.py`. Every dismissed construct is recorded with its reason in
`_envelope.json`.

- S1, the abstract's H: tie-break (3) x weight (4) x coverage (3) x
  printed-precision (5) x unit currency (2) = 360 cells, all admissible, all
  evaluated. A one-at-a-time star through the paper's base cell reaches 13 of
  360 cells, 3.61 per cent.
- S2, over-delivery percentage 100(P - 1) with P = sum(u/m)/sum(u): the same
  space without the weight dimension, which enters no formula of P. 90 cells,
  all evaluated.
- S3, the geography-imputed cut (the abstract's 0.906 and 14.2 per cent): NCA
  membership rule (9) x neighbour vertex tolerance (3) x tier imputation
  statistic (3) = 81 cells at the paper's own estimator defaults, all
  evaluated. The mink levels are runtime-derived from the geo build (L3).

## 3 Extremes, machine readable

### S1: H over the full derived product, 360 cells

| extreme | H | winning cell |
|---|---:|---|
| minimum | 0.576 | tie-break lowest; weight conveyed value u/m; coverage directly recovered; precision 0.005; currency area only (n = 1,163; 914.27 units) |
| maximum | 0.940 | tie-break highest; weight credited units u; coverage directly recovered; precision 0.005; currency pooled area+hedgerow+watercourse (n = 1,417; 1,138.21 units) |

True range [0.576, 0.940]. Published cut range 0.834 to 0.906, which is not
certified as any family's bound by this check. Star through the base cell
runs 0.715 to 0.934 over 13 cells. The true minimum lies 0.139 below the star
and 0.258 below the published floor; the true maximum lies 0.034 above the
published ceiling.

### S1 restricted to the paper's own tie-break (highest), 120 cells

| extreme | H | winning cell |
|---|---:|---|
| minimum | 0.779 | tie-break highest; weight conveyed value u/m; coverage within-parcel identified only; precision all; currency area only |
| maximum | 0.940 | tie-break highest; weight credited units u; coverage directly recovered; precision 0.005; currency pooled area+hedgerow+watercourse |

### S1 restricted to the paper's own estimand (highest tie-break, credited-unit weight), 30 cells

| extreme | H | winning cell |
|---|---:|---|
| minimum | 0.834 | coverage within-parcel identified only; precision all; currency area only (the paper's own published floor: this cell IS the family minimum) |
| maximum | 0.940 | coverage directly recovered; precision 0.005; currency pooled area+hedgerow+watercourse |

### S2: over-delivery percentage, 90 cells

| extreme | over-delivery per cent | winning cell |
|---|---:|---|
| minimum | 8.60 | tie-break highest; coverage geography imputed; precision 0.005; currency pooled area+hedgerow+watercourse (2,727.08 units) |
| maximum | 73.70 | tie-break lowest; coverage directly recovered; precision 0.005; currency area only |

The direction is envelope-certified: over-delivery is strictly positive at
every one of the 90 cells, so the premium exceeds one throughout the derived
space. The magnitude is not: the published assumption-free floor of 9.33 per
cent is arithmetic within its own fill family and stands there, but it does
not bound the derived estimand family, where 8.60 exists.

### S3: geography-imputed H over the derived constructions, 81 cells

| extreme | H | winning cell |
|---|---:|---|
| minimum | 0.889 | membership modal; tolerance 250/500; statistic median |
| maximum | 0.910 | membership intersect; tolerance 250/500; statistic median |

### S3p: geography-imputed over-delivery, 81 cells

| extreme | over-delivery per cent | winning cell |
|---|---:|---|
| minimum | 13.96 | membership mink6; tolerance 250/250; statistic mean |
| maximum | 18.65 | membership modal; tolerance 250/500; statistic median |

The certified family bounds are [0.889, 0.910] in H and [13.96, 18.65] in
over-delivery per cent. The star through the paper's geography runs only
0.906 to 0.909 in H and 13.97 to 15.49 in over-delivery; the paper's 0.9062
and 14.17 are one cell of this family, not its extremes.

## 4 Against the published bounds, in both directions

1. The published cut range 0.834 to 0.906 is a star arm (the coverage
   dimension alone), and it is not a bound. Over the full derived product the
   true range is [0.576, 0.940]; even holding the estimator at the paper's own
   tie-break it is [0.779, 0.940].
2. One published bound IS a true extreme, and it should be said plainly: on
   the paper's own estimand family (highest tie-break, credited-unit weight,
   30 cells) the published floor 0.834 is exactly the family minimum. The
   programme has seen this twice before (UK-M2, UK-M3 maximum); here it holds
   on one side of one restricted family. The ceiling is not an extreme on any
   family: 0.906 is beaten by 0.940 within the paper's own estimand family and
   by 0.910 within the geography family that produces it.
3. The "least favourable of three coverage cuts" (0.906, 14.17 per cent) is
   not least favourable once the instrument that builds it is allowed to vary
   over its own admissible constructions: over-delivery reaches 13.96 per cent
   at mink6/250/mean, and H reaches 0.910 at intersect/250-500/median.
4. The abstract's about-nine-per-cent floor survives as a direction and fails
   as a floor: every cell of S2 is positive (certified), and the smallest cell
   is 8.60, below 9.33.

## 5 Sensitivity profile by dimension (S1, informational, no winning cells)

| dimension | level | low | high |
|---|---|---:|---:|
| tie-break | highest | 0.7787 | 0.9404 |
| tie-break | lowest | 0.5757 | 0.7465 |
| tie-break | mid | 0.7793 | 0.9390 |
| weight | credited units u | 0.6197 | 0.9404 |
| weight | conveyed value u/m | 0.5757 | 0.9208 |
| weight | conveyed hectares h | 0.5971 | 0.9264 |
| weight | unweighted count | 0.6220 | 0.9024 |
| coverage | within-parcel only | 0.5924 | 0.9161 |
| coverage | directly recovered | 0.5757 | 0.9404 |
| coverage | geography imputed | 0.6199 | 0.9361 |
| precision | all | 0.6463 | 0.9129 |
| precision | 0.005 | 0.5757 | 0.9404 |
| currency | area only | 0.5757 | 0.9345 |
| currency | pooled | 0.5769 | 0.9404 |

## 6 Interpretive caution on the tie-break dimension

The highest-cells and lowest-cells ranges are disjoint ([0.779, 0.940] against
[0.576, 0.747]): the tie-break sets the level of H wherever parcels carry no
within-parcel rung variation, which is the A2 and adjudication finding
restated by measurement. The A2 control diagnostic also showed the lowest
tie-break carries a rounding-induced density bias of about -0.016 even on a
register whose truth is known, so a part of the S1 spread measures estimator
pathology rather than market uncertainty. The envelope reports the extremes
with their cells; it does not claim the minimum cell estimates the market
well. That is precisely why the abstract's number cannot carry a
market-property label without the relabel the adjudication requires.

## 7 The predecessor's composition mechanism, applied to the replacement

The deprivation headline died of rural-urban composition (between component
145.5 per cent). The adjudication certified the replacement's decomposition
limb with live controls: composition explains 2.65 per cent [1.08, 15.06] of
the resolution gap on the gain-site district and 5.01 per cent [3.16, 16.27]
on the permitting district, against a 50 per cent weakening threshold. The
post-stratification limb was UNTESTED because the registered control is an
identity on the registered fine cells.

That limb is re-tested here with a live control pair on the fine cells
(`code/v2/12_composition.py`): resolution Bernoulli at 0.95/0.05 by
rural-urban class with true H differing 0.150 moves the fine-cell reweighted H
by +0.0358 (fires past 0.0243); independent Bernoulli at the observed rate
moves it -0.0049 (quiet inside 0.010). With the instrument live, the real
register reads:

| reweighting cells | H unweighted | H reweighted | move | units covered |
|---|---:|---:|---:|---:|
| fine (registered): dest RUC8 x orig RUC8 x body decile | 0.8872 | 0.9070 | +0.0198 | 96.5% |
| coarse: dest RUC2 x orig RUC2 x body decile | 0.8872 | 0.9006 | +0.0133 | 99.4% |
| gain-site RUC8 alone | 0.8872 | 0.8925 | +0.0052 | 100.0% |
| permitting RUC8 alone | 0.8872 | 0.8952 | +0.0080 | 100.0% |
| gain-site RUC8 x permitting RUC8 | 0.8872 | 0.9100 | +0.0228 | 99.3% |
| responsible-body decile alone | 0.8872 | 0.8871 | -0.0002 | 100.0% |

Reading: the replacement is NOT exposed to the mechanism that killed its
predecessor. Either rural-urban margin alone moves H by at most +0.0080 and
the broker axis by nothing; the fine-cell move of +0.0198 stays below the
0.0243 one-bootstrap-se threshold; and every move is upward, the direction
favourable to the register-wide claim (the resolved sample slightly
over-represents discounted flows, so 0.887 understates the register-wide
multiplier, consistent with the imputed 0.906). The one axis worth one se is
the joint origin-destination class composition (+0.0228), which is a
long-distance-flow selection effect, not the predecessor's single-margin
composition. The reweighted point 0.9070 sits 0.001 above the old published
range top and well inside the envelope's true range.

## 8 The joint spatial-temporal refit the adjudication asks for

`code/v2/13_joint_refit.py` fits u = m tau g h on the A1 identifying sample
(207 multi-buyer parcels, 839.60 credited units), with m in the statutory
spatial ladder and tau in the workbook's G-4 column (33 values, verified equal
to 0.965^k to 5e-11). Sweep and precision conventions are the paper's own;
the chosen density maximises covered credited units, then minimises total
temporal steps, then maximises the mean spatial rung.

| quantity | value |
|---|---|
| parcels with every buyer fit, joint model | 202 of 207 (0.9758) |
| credited units not coverable, joint model | 0.0354 (spatial-only: 0.1243 dropped, 0.4961 in infeasible parcels) |
| covered units | 809.84 of 839.60 |
| spatial rung m point-identified | 30.5% of allocations, 72.3% of covered units |
| feasible-m-set sizes by units | one m: 585.76; two m: 179.69; three m: 44.39 |
| bounds on unit-weighted mean m, covered sample | [0.798, 0.881] (width 0.084) |
| composite m tau under the k-minimal convention | 0.7526 (its m component: 0.7980) |

Verdict on the adjudication's question. The joint model FITS: it absorbs
seventy per cent of the spatial-only infeasibility, exactly as A1 projected,
and it does so with a statutory column rather than a free parameter. But the
data do not SEPARATE the spatial from the temporal share: at the register's
printed precision 27.7 per cent of covered credited units admit two or three
spatial rungs, the unit-weighted spatial mean is interval-identified at
[0.798, 0.881] on this sample, and the composite model carries the same
within-parcel scale indeterminacy the spatial-only model had (the k
normalisation is a convention, as the tie-break was). A full-pipeline joint
refit with Stage A2 and Stage B is a rebuild beyond this stage. What the data
support today is the adjudication's relabel: a recovered composite
buyer-varying multiplier, with the temporal absorption result reported and
the spatial share bounded, not pointed. The Ecological Economics re-entry
condition (spatial share separated and reported) is not met by this register
at its printed precision.

## 9 Limitations

The tool's six blind spots (L1 to L6) apply as printed in `_envelope.json`;
this space is a lower bound on the true specification space. Specific to this
run: the S1 dimensions come from the paper's v1 pipeline plus the v2 grid
that the prior ANALYST derived from it by AST inspection; a dimension varied
nowhere in those files is invisible. The S3 mink levels are runtime-derived
(L3). The joint-refit bounds are conditional on the fitted density convention
stated in section 8 and on the A1 sample definition; they are not bounds over
density conventions.

## 10 What this changes for the manuscript (pointers for the repair, no edits made)

1. The relabel of H (adjudication item 1) is confirmed by measurement: the
   published range is an estimator-family star arm and the abstract's
   market-property reading does not survive the derived space.
2. The repair may keep 0.834 as the floor OF THE STATED FAMILY, saying whose
   minimum it is; it must not present 0.906 as any family's ceiling. If a
   range is quoted over the estimand family it is [0.834, 0.940]; over the
   full derived space [0.576, 0.940] with the tie-break caution of section 6.
3. The direction claim (premium exceeds one) may be stated as
   envelope-certified over all 90 cells; the about-nine-per-cent floor must be
   scoped to its fill family or restated at 8.6.
4. Section 5.9's composition-immunity claim stands, now with both limbs
   tested; the one-se origin-destination pair effect belongs in its text.
5. The joint refit supports the composite reframe with the temporal
   absorption result and the [0.798, 0.881] spatial bounds; it does not
   support a separated spatial multiplier at any precision the register
   prints.
