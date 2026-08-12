# UK-15 envelope check (protocol v2, shared tool)

Run 2026-08-08 by the ANALYST. Tool:
`_shared-tools/candidate_space.py` v1.0. Code: `code/v2/envelope_check.py`.
Machine output: `code/v2/_envelope.json` (primary) and
`code/v2/_envelope_ruleB.json` (composition-rule sensitivity). Log:
`code/v2/envelope.log`. Deterministic throughout: every cell is a point
estimate of the paper's own estimator `common.concentration_index`; no seed
enters.

## 1 The claim under measurement

The abstract states the deprivation index "ranges from -0.024 to +0.115
across defensible specifications of the same quantity" (repeated in section
4.5 and the conclusion). Both endpoints are one-at-a-time star values:
-0.0236 is the five-covariate standardisation with every other knob at base,
+0.1145 is the lodgement denominator with every other knob at base. The v2
attack A2 registered a factorial test of this range but was ruled
INADMISSIBLE at its control gate (attacks/V2-RUN.md section 2), so until this
run the range had never been evaluated over any product space: it was
UNTESTED. This check measures it.

## 2 The space, derived from the paper's own code

Four grid dimensions, levels read off the paper's own pipeline sources by AST
extraction (hand-written lists refused by the tool). Sources inspected and
fingerprinted: `04_headline.py` (cf2f815f), `05_attack.py` (df8ece3c),
`06_supporting.py` (011e9f98), `9x_redteam_fixes.py` (8541d2b3), all audited;
14 non-dimension constructs dismissed with recorded reasons (see
`_envelope.json`).

| dimension | levels | provenance |
|---|---|---|
| D_denominator | households_dwelling_stock, epc_covered_uprn_stock, bus_window_lodgements | 05_attack.py:150 `A["denominator_swap"]` (keys via artefact, runtime-derived L3) |
| D_numerator | all_detected, observed_switchers_only, excluding_prior_heat_pump, no_prior_certificate_only | 05_attack.py:138 baseline + :219 `A["numerator_variants"]` (keys via artefact, L3) |
| D_standardisation | none, imd_gas_rural, imd_gas_rural_flex, imd_gas_rural_stock, imd_gasflag_rural | 05_attack.py:138 baseline + :284-:300 `std[...]` assignments; covariate lists read from the artefact record |
| D_reweight | off, lsoa_majority_reweight, property_level_reweight | 05_attack.py:138 baseline + 06_supporting.py:188 + 9x_redteam_fixes.py block_r5 |

Product 3 x 4 x 5 x 3 = 180 cells. No exclusion rule fired: every combination
is computable, so all 180 are admissible and all 180 evaluated (coverage
100 per cent). A one-at-a-time star through the base cell reaches 12 of 180
cells, 6.7 per cent. The value_* standardisations, the tenure component
indices, the era benchmarks and the stratified within/between rows are NOT
dimensions of this quantity: they change the estimand (different rank
variable, subpopulation index, different window, decomposition component),
and each dismissal is recorded in the space report.

Composition rules where the paper's scripts never combined two knobs
(recorded; the paper states no rule): reweighting recomputes the observed
rural share on the numerator subset so the reweighted subset hits the DESNZ
48.83 per cent target, and reweighting is applied to the numerator before
standardisation. Both follow the adjudicated A2 implementation. Sensitivity
under the alternative rule (fixed full-population weights 0.8428/1.2166 and
0.8594/1.1850) in section 5.

## 3 Validation gate, passed before enumeration

All 12 published star values reproduce from this implementation to 4 dp
(worst absolute difference 4.6e-05, i.e. the published rounding). The 12 rows
are in `_envelope.json` under `validation_gate`. The base numerator recount
equals the paper's `installs` column exactly.

## 4 RESULT: the true envelope against the published range

MACHINE-READABLE EXTREMES (gate harvest):

| quantity | statistic | published bound | true extreme | winning cell | escape | cells | star cells | coverage |
|---|---|---|---|---|---|---|---|---|
| C_IMD spec range min | C_IMD point estimate | -0.024 | -0.068317 | D_denominator=households_dwelling_stock, D_numerator=observed_switchers_only, D_standardisation=imd_gas_rural_stock, D_reweight=property_level_reweight | 0.044317 | 180 | 12 | 1.000 |
| C_IMD spec range max | C_IMD point estimate | +0.115 | +0.153125 | D_denominator=bus_window_lodgements, D_numerator=no_prior_certificate_only, D_standardisation=none, D_reweight=off | 0.038125 | 180 | 12 | 1.000 |

Supplementary rows (same enumeration, no new statistic):

| quantity | value | note |
|---|---|---|
| n_cells_outside_published_range | 42 of 180 | 39 below -0.024, 3 above +0.115 |
| true_range_width_over_published | 1.593 | 0.2214 against 0.1390 |
| min_at_reweight_off | -0.058817 | households, observed_switchers_only, imd_gas_rural_stock; escapes without any composition rule |
| sign_split_of_space | 72 negative, 108 positive | the SIGN of the abstract statistic is a specification choice in this space |
| median_cell | +0.0041 | |

The published range is falsified as a bound in BOTH directions. This is the
portfolio's dominant defect in its exact form: a star's endpoints published
as bounds over the product space, with the true extremes outside. UK-15 is
not a third exception.

Both winning cells are interaction cells the star cannot reach. The minimum
stacks the three pro-deprived-moving knobs (switcher-only numerator,
five-covariate standardisation, rural reweighting), roughly additively
(star deltas -0.028, -0.041, -0.024 from +0.0173 predict -0.076; realised
-0.068). The maximum stacks the two pro-affluent-moving knobs (lodgement
denominator, no-prior-certificate numerator; star deltas +0.097 and +0.040
predict +0.154; realised +0.153). No suppression saves the published bound.

## 5 Robustness of the verdict

- The upper escape uses no reweighting and no standardisation: it is free of
  both composition rules.
- The lower escape survives deleting the reweight dimension entirely: the
  reweight-off minimum is -0.0588, still 0.0348 below the published -0.024.
- Under composition rule B (fixed full-population weights) the envelope is
  [-0.0717, +0.1531] with the same two winning cells and 44 cells outside
  the published range (`_envelope_ruleB.json`). The verdict is identical
  under either rule.
- Tool limitations L1-L6 apply as printed in `_envelope.json`; in particular
  the space is a LOWER BOUND on the true specification space (L4), so the
  true range cannot be narrower than reported here.

## 6 Reading, honest in both directions

The paper's substantive thesis is that this index is not identified as a
subsidy-incidence statistic because it moves too far under defensible
re-specification. The true envelope is 1.59 times wider than the paper
claims, and 40 per cent of the space is negative while 60 per cent is
positive, so the thesis is STRENGTHENED by this measurement: the instability
the paper argues from is understated, not overstated. What is falsified is
the specific published range, which was a star read as a slab. The repair is
to replace [-0.024, +0.115] with the enumerated envelope and its winning
cells, not to weaken the conclusion.

Two connected register notes for the ADJUDICATOR:
- This check is not A2 as registered. A2 carried a synthetic-world control
  gate and the A4 covariate lattice in its third dimension, and failed its
  claim-true control. The envelope check evaluates only the paper's own
  explored dimensions on the real data, so it measures the abstract's own
  sentence, which names "defensible specifications of the same quantity",
  every level here being one the paper itself published as defensible.
- The abstract's "least favourable cut" language (A4, untested for the value
  arm) has an IMD-arm analogue that this enumeration refutes directly: the
  five-covariate cell at the base of the star (-0.0236) is not the least
  favourable cell of the space (-0.0683, and 39 cells lie below the
  published minimum).
