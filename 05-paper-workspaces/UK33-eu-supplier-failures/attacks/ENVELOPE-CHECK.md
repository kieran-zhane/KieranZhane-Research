# UK-33 envelope check (protocol v2, shared tool)

Run 2026-08-12 by the WRITER; re-run 2026-08-13 under the enumerator's new
inert-dimension guard, whose refusal on `D_denominator` is adjudicated in
Section 4a and which changed no reported number. Tool:
`_shared-tools/candidate_space.py` v1.0.
Code: `code/v2/envelope_check.py`. Machine output: `code/v2/_envelope.json`.
Log: `code/v2/envelope.log`. Deterministic throughout: every cell is a point
evaluation of the paper's own estimator (`common.kendall_tau_b` over
`common.failure_counts` / `common.denominator` / `common.exposure`); no seed
enters, and every exact p is exhaustive over the 720 label assignments.

## 1 The claim under measurement

The manuscript's Section 3.6 and Table 6 carry the certified K3 detectability
bound: over the derived grid of harmonised specifications the association
between rigidity exposure and per-supplier incidence reaches at most tau-b
0.5774 (exact p 0.166667), at most 0.4667 (exact p 0.136111) among the cells
in which every regime carries a non-zero count, and at least -0.4303, with the
sign splitting 50.54 against 49.46 per cent of admissible cells. Unlike the
portfolio's dominant defect, these figures were already produced by a product
search (`code/v2/a3_gridmax.py`, adjudicated in `attacks/V2-RUN.md`), not by a
one-dimensional star. This check is the independent verification: the space is
re-derived from the pipeline sources by AST inspection (hand lists refused),
the statistic is re-evaluated over every cell, and the recorded A3 extremes
must reproduce exactly before anything is reported. A one-at-a-time star
through the argmax cell would touch 14 of 448 cells, 3.1 per cent, which is
what the product search exists to avoid.

## 2 The space, derived from the paper's own code

Six grid dimensions. Levels are read off the pipeline sources
(`a3_gridmax.py` sha256 d8e98f41, `common.py` bbb8291b, both audited; anchor
source `a2_denominator.py` 3a88c473, audit off with recorded reason) or
computed from the processed data by the tool's declared runtime-derived
escape hatch; the audit pass demanded a claim or dismissal for every varying
construct, and the dismissals with reasons are in `envelope_check.py` and the
tool refused the build until all were recorded.

| dimension | levels | provenance |
|---|---|---|
| D_denominator | active, registered | runtime-derived from denominators.csv exactly as `a3_gridmax.build_grid` derives it (definitions non-null for all six regimes); anchored to `build_grid` |
| D_event_def | broad, narrow | runtime-derived from `common.event_definition_map` over registry_g1.csv (the printed narrow/broad rule); anchored to the `event_def` keyword literal in `a2_denominator.py` |
| D_conf_floor | owned_census, register, register_snapshot, gazette, official_list+press, regulator_news, press | static: `module_literal(common.py, "CONF_RANK_RULE")` |
| D_fuel | electricity, electricity+gas, gas, any | runtime-derived from registry_g1.csv distinct fuels plus the `any` level `common.failure_counts` special-cases; anchored to `failure_counts` |
| D_exposure | momentum_gap_lag, momentum_gap_12m | static: comprehension iterable in `a3_gridmax.build_grid`, read by `for_loop_levels` |
| D_date_basis | as_recorded, undated_in | static: `comparison_literals(common.py, "date_basis")` |

Product 2 x 2 x 7 x 4 x 2 x 2 = 448 cells. No exclusion rule fired; 80 cells
are skipped at evaluation because tau-b is undefined on them (incidence
constant across all six regimes, a data degeneracy, with every skip reason
counted in `_envelope.json`), leaving 368 evaluated cells, matching the
adjudicated A3 count exactly.

## 3 Validation gate, passed before reporting

All of the following reproduced exactly and the run aborts if any fails:
368 evaluated cells; max tau 0.5774; min tau -0.4303; 8 cells with all six
regimes non-zero; restricted max 0.4667; and the A3-recorded argmax cell
attains the tool's maximum (the maximum sits on a 64-cell tie set, every
member of which carries the failure vector CZ 0, DE 0, ES 0, FR 1, GB 0,
NL 0, so A3's lowest-p tie-break and this tool's iteration-order
representative are both members). The minimum sits on a 32-cell tie set, all
gas-restricted cuts.

The winning cells named in Section 4 are A3's grid-order representatives,
because the manuscript's Table 6 is written from the adjudicated attack.
`_envelope.json` names this tool's representatives instead, and they differ in
one coordinate: A3 orders the event definition narrow before broad, while the
tool derives that dimension from the data and sorts it, so broad comes first.
Both are members of the same tie sets, every member of each tie set carries
the identical failure vector, and the run asserts that before reporting. No
value differs.

## 4 RESULT: the extremes with their winning cells

MACHINE-READABLE EXTREMES (gate harvest). Values are tau-b; the manuscript
prints each with its winning cell in Table 6.

### (a) Full derived space, 448 cells, 368 evaluated

| quantity | value | exact p | winning cell | F vector (CZ, DE, ES, FR, GB, NL) |
|---|---:|---:|---|---|
| max tau-b, full space | 0.5774 | 0.166667 | denominator active, event_def narrow, confidence_floor gazette, fuel electricity, exposure momentum_gap_lag, date_basis as_recorded; A3-recorded representative of the 64-cell tie set | 0, 0, 0, 1, 0, 0 |
| min tau-b, full space | -0.4303 | 0.900000 | denominator active, event_def narrow, confidence_floor gazette, fuel gas, exposure momentum_gap_12m, date_basis as_recorded; first in grid order of the 32-cell tie set, all gas-restricted | 5, 0, 3, 0, 0, 0 |

### (b) Restricted sub-space: the 8 cells (of the 368 admissible) in which every regime carries a non-zero count

| quantity | value | exact p | winning cell | F vector (CZ, DE, ES, FR, GB, NL) |
|---|---:|---:|---|---|
| max tau-b, restricted 8-cell sub-space | 0.4667 | 0.136111 | denominator active, event_def narrow, confidence_floor press, fuel any, exposure momentum_gap_12m, date_basis undated_in | 14, 7, 3, 1, 27, 9 |

The restricted sub-space minimum, tau-b -0.0667 at exact p 0.640278 (same
cell as the restricted maximum except exposure momentum_gap_lag), is recorded
in `_envelope.json`; it is not separately printed in the manuscript, whose
Section 3.5 reports the same value as the certified K2 exposure-ordering
statistic on the identical headline cut.

## 4a The inert dimension, and the K2 tension it appears to raise

Re-run on 13 August 2026 against the current shared enumerator, this check
raised `InertDimensionError` on `D_denominator`: over the whole space,
swapping the denominator definition never moves tau-b. The tool refuses such
a dimension because it cannot tell a DEAD BRANCH, where the statistic never
reads the level and the space silently halves, from a GENUINE DEGENERACY,
where the level is read and the statistic simply does not depend on it. The
refusal was adjudicated by measurement, and the run aborts if any step fails,
so the acknowledgement cannot be reached by a space whose levels are dead.

Step 1, the level is consumed. The two definitions separate at exactly two
regimes, ES 397 against 496 and FR 25 against 65, and the incidence vector the
statistic is computed from differs in 48 of the 112 incidence configurations
the grid spans (event definition by confidence floor by fuel by date basis).
The numbers move; this is not UK-22's comparison against a level that never
occurs.

Step 2, why it cannot move tau-b. In all 112 configurations the swap preserves
every pairwise comparison and every tie among the six regimes. tau-b is a
function of that pairwise order alone, so it cannot move however much the
incidence values do. At the granularity the enumerator itself uses, cells
identical in every coordinate but the denominator, tau-b is defined at both
levels in 184 paired specifications and identical in 184 of them.

Step 3, the apparent contradiction with the certified K2 warning. The paper
certifies that THE DENOMINATOR DOMINATES THE ORDERING, quoting tau-b -0.6000
against -0.0667, and a referee will ask how that survives an inert denominator
dimension. It survives because the two are different estimands over different
pairs of variables:

| | statistic | what varies | value |
|---|---|---|---|
| this envelope (K3) | tau-b(E, F/N) | which denominator SERIES is used | identical at both levels, every cell |
| the K2 warning | tau-b(R, P) against tau-b(R, E), R = ln(F/N), P = ln(N) | nothing; both computed on the headline cut | -0.6000 against -0.0667 |

This grid never correlates incidence against the denominator. tau-b -0.6000 is
therefore not a missing extreme of the space; it is a statistic the space does
not contain, and no enumeration of these six dimensions could have produced
it. The exposure side is contained: tau-b -0.0667 is attained at 30 of the 368
admissible cells, and is the minimum over the 8 fully non-degenerate ones
(Section 4 table (b) above), on the identical headline cut that
Section 3.5 of the manuscript reports.

The dominance is moreover present at BOTH levels of the inert dimension, and
stronger at the level the grid's silence might be read as exonerating:

| denominator level | tau_RP | tau_RE | margin | s_P | registered verdict |
|---|---:|---:|---:|---:|---|
| active (headline) | -0.6000 | -0.0667 | 0.5333 | 0.6766 | WEAKENED, on the margin band |
| registered | -0.7333 | -0.0667 | 0.6667 | 0.6268 | WEAKENED, on the variance-share band |

The active row reproduces `results/v2_results.json` attack A2 to better than
5e-7 on all eight legs, computed with the attack's own `_legs` function, and
that reproduction is the validation gate for the comparison. The verdict is
WEAKENED under either denominator, so nothing in the certified claim set
moves.

ADJUDICATION: GENUINE DEGENERACY of a rank statistic. Not a dead branch, and
not a reason to withdraw the K2 warning. The honest statement of the tension
is that the grid is silent about an effect that is equally present at every
level of the only dimension it varies to look for it, which is precisely the
condition under which a robustness sweep carries no information about a
claim. Manuscript Section 3.5 now states this explicitly and Section 4.2 no
longer offers stability of the ranking under a change of definition as
reassurance, because on these data the ranking is stable and the denominator
still carries the ordering. The `inert_ok` reason passed to `extremes()` is
stored verbatim in `_envelope.json` under `inert_ok_reasons`, with the
supporting measurements under `inert_dimension_adjudication` and
`k2_reconciliation`.

## 5 What this check establishes and what it does not

It establishes that the manuscript's three printed extremes are the true
extremes of the full product of the paper's own analysis dimensions as
derivable from its code and data, each printed with a winning cell, and that
the near-degenerate character of both full-space extremes (five zeros at the
maximum's cells, four zeros at the minimum's) is a property of the space, not
of a chosen cut. It does not establish that the six dimensions are the only
ones a critic could imagine (tool limitations L1 to L6 are restated in the
log, including dimensions varied outside the inspected files and continuous
parameters, of which the crisis-window endpoints are the clearest instance
here: window variation is K6's registered treatment set, reported in
manuscript Section 3.3, and is deliberately not a K3 grid dimension, per the
recorded dismissal).
