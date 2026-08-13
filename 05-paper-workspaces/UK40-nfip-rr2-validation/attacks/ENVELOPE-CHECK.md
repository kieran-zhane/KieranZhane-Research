# UK-40 envelope check: the headline over the product space, not over a star

Produced by `code/v2/envelope_check.py`, which derives the space with
`_shared-tools/candidate_space.py` and evaluates the paper's own statistic with
the paper's own estimator (`code/g2lib.py`). Console output at
`code/v2/envelope.log`; machine-readable output at `code/v2/_envelope.json`.
Deterministic, seed 0, no network.

## What was wrong

`code/05_g2_attack.py` assembles a `CFG` dict of ten named cuts and prints them
as a table. Each cut moves one thing away from a base cell: remove Hurricane
Ian, remove all named events, move to block groups, reweight to a pooled
composition, restrict to both-regime tracts, change the contract minimum,
lengthen the window. RESULTS.md then reads a range off that table and calls the
smallest number in it "the least favourable defensible cut".

Two defects follow, and pass 2 of the attack register named both before this
check was written.

1. **The candidate set was hand-written.** Ten rows in a table are not a space.
   The dimensions those rows move over form a product of 432 cells, of which
   156 are admissible, and a one-at-a-time star through the base cell reaches
   10 of them, that is 6.41 per cent.
2. **The selection rule pointed the wrong way.** The paper's claim is that Risk
   Rating 2.0 delivers no discrimination gain. For that claim the hostile
   direction is the MAXIMUM of delta AUC, not the minimum. Taking the minimum
   selects the number that best supports the paper's own direction.

## The derived space

Sources parsed and audited, with the sha256 the run recorded:

| source | sha256 (first 16) | lines |
|---|---|---:|
| code/03_g1_panel.py | 78e3b835e754b480 | 397 |
| code/04_g2_headline.py | 5d80f11fb34a2641 | 97 |
| code/05_g2_attack.py | afeb90093ca3fab3 | 239 |
| code/g2lib.py | 762e0a4d0ecbbfd6 | 140 |

Dimensions, all read off those sources by the enumerator and none supplied:

| dimension | levels | how the levels were obtained |
|---|---|---|
| D_geography | tract; block group; tract by flood-zone group by construction era | the cell key of every W1 panel the writing loop in 03_g1_panel.py names, read off the panel columns on disk |
| D_window | w1 (calendar 2022); w1x (losses to 31 March 2023) | the window tag 03_g1_panel.py stamps into each panel's own window column |
| D_minpol | 10; 20; 50 | MIN_POL in 05_g2_attack.py, its min_pol keyword sites, and its own sweep loop |
| D_events | all claims; Hurricane Ian removed; all named events removed | the claim-count columns of COLS in 05_g2_attack.py and 04_g2_headline.py |
| D_reweight | regime own composition; pooled composition | regime_eval's w=None default in g2lib.py, and KEYCOLS in 05_g2_attack.py |
| D_tract_depth | 1; 2 | the distinct counts of regimes a tract carries, anchored on 05_g2_attack.py's both-regime test |
| D_bins | 5; 10 | the q keyword at both call sites in 04_g2_headline.py |

Admissibility. 432 cells in the full product; 276 excluded, all under kind
`undefined`, none under a preference:

| rule | cells excluded | why the combination is impossible |
|---|---:|---|
| reweight_needs_composition_strata | 144 | the composition weights live on state by flood-zone by era strata, and only the subcell panel carries those keys |
| window_not_written_at_this_geography | 108 | 03_g1_panel.py wrote the w1x window at tract granularity only |
| event_split_not_carried_by_this_panel | 24 | the w1x panel carries no event-excluded claim columns |

156 admissible cells remain. Every one of them was computable on the data; none
was skipped.

## Base-cell reproduction, before anything was published

The envelope reproduces the pipeline's published base cell exactly, on both
statistics, from `results/headline.json`:

| statistic | envelope | pipeline | difference |
|---|---:|---:|---:|
| delta AUC at the base cell | +0.0161245253 | +0.0161245253 | 0.00e+00 |
| RR2.0 top-bin loss ratio at the base cell | 13.8445473166 | 13.8445473166 | 0.00e+00 |

Base cell: tract cells, w1 window, 20-contract minimum, all claims, regime own
composition, every tract, five bins.

## delta AUC over the full derived space

| extreme | delta AUC | winning cell |
|---|---:|---|
| minimum over the full derived space | -0.0235 | tract cells, 10-contract minimum, all named events removed, both-regime tracts, quintiles |
| maximum over the full derived space | +0.0758 | subcell panel of tract by flood-zone group by construction era, 50-contract minimum, Hurricane Ian removed, pooled-composition reweighting, both-regime tracts |
| star minimum | -0.0134 | tract cells, 20-contract minimum, all named events removed, quintiles |
| star maximum | +0.0194 | tract cells, 20-contract minimum, w1x window to 31 March 2023 |

The star touched 10 of the 156 evaluated cells. The true minimum sits 0.0101
below the star's minimum and the true maximum sits 0.0564 above the star's
maximum, so the published range was too narrow at both ends, and much too
narrow at the end that matters for a null.

## Inference at the winning cells, and over the whole space

A point estimate ranged over a space says nothing about significance, so every
admissible cell was given the pipeline's own tract-cluster bootstrap
(B = 1000, rng(0)) and its own minimum detectable difference at 2.8 standard
errors. The pipeline's base-panel MDE is 0.0328, and pass 2's register makes
that value a binding power gate: no cut whose own MDE exceeds it may carry an
absence claim.

| cell | delta AUC | 95 per cent interval | own MDE |
|---|---:|---|---:|
| base cell | +0.0161 | [-0.0077, +0.0405] | 0.0336 |
| envelope minimum cell | -0.0235 | [-0.0708, +0.0265] | 0.0686 |
| envelope maximum cell | +0.0758 | [+0.0023, +0.1414] | 0.1022 |
| best-powered cell, largest delta AUC | +0.0181 | [-0.0056, +0.0397] | 0.0326 |

Over the 156 cells: 36 clear the 0.0328 power gate; 8 carry an interval
excluding zero on the positive side and none of those 8 is powered; none is
significantly negative. The 8 are the same underpowered corner of the space,
the subcell panel at a 50-contract minimum with Hurricane Ian removed, whose
own MDE runs from 0.0988 to 0.1022, three times the gate. Among the 36 powered
cells the largest delta AUC is +0.0181 and its interval spans zero.

That is the disciplined reading of the envelope. The maximum of a statistic
selected over 156 cells is not an estimate of anything: pass 2's own
claim-true control for A6 drew both regimes' scores from one common
distribution and still reached a maximum of +0.3178 over 96 cells, which is
four times the +0.0758 reported here. The honest sentence is that the derived
space contains no powered specification in which Risk Rating 2.0 discriminates
significantly better than the legacy tariff, and that the point estimate over
the space runs from -0.0235 to +0.0758.

## The RR2.0 top-bin loss ratio over the full derived space

| extreme | loss ratio | winning cell |
|---|---:|---|
| minimum over the full derived space | 0.0410 | tract cells, 50-contract minimum, all named events removed, quintiles |
| maximum over the full derived space | 18.6213 | block-group cells, 50-contract minimum, all claims, both-regime tracts, deciles |

The star's range for the same quantity was 0.0440 to 16.1425, so here too the
star was too narrow at both ends. The legacy book's top-bin loss ratio ranges
from 0.000660 to 0.312297 over the same space; the lower end was previously
written 0.0007, which is one significant figure and a six per cent rounding of
the computed value, too coarse for anyone to check the record against a re-run.
The width of these ranges is the
point: the top-bin loss ratio is a window statistic driven by whether a
catastrophe is inside the outcome definition, and it is reported in the paper
as context rather than as a calibration verdict.

## What the pipeline fixes as a constant

The brief asks which of the obvious unswept choices the pipeline fixes. The
answer, established by the enumerator refusing to find levels for them, is that
it fixes more than it varies:

- **The score.** `03_g1_panel.py` fixes it at the exposure-weighted mean of
  premium over combined building and contents coverage. There is exactly one
  score in the pipeline, so no dimension for it can be derived, and the space
  bounds nothing about alternative normalisations. Pass 2's A3 varied the score
  over four definitions on the attritional leg and is the evidence there.
- **The score cut points.** Bins are exposure-weighted quantiles in
  `g2lib.qlr`; the pipeline never cuts the score at a fixed rate. Only the
  NUMBER of bins varies, and that is D_bins.
- **The AUC's classes and weights.** `g2lib.wauc` always weights positives by
  claim count and negatives by exposure-years. Nothing varies either.
- **The state frame, the regime marker and the tract key length**, all pinned
  at the identification gate.

Because of those constants this space is a lower bound on the true
specification space, which is limitation L4 as the enumerator restates it. The
three runtime-derived dimensions (D_geography, D_window, D_tract_depth) carry
limitation L3.

## Dismissals

Twenty-three varying constructs in the audited sources were claimed by no
dimension and were dismissed with a written reason each; the full list is
printed in `code/v2/envelope.log` under DISMISSED CONSTRUCTS. The one worth
naming here is `name:attack_cuts`, the six-cut list from which the paper's own
least-favourable rule selected: its arms are cells of this product space, not a
dimension of it, which is precisely why the star could not bound it.

## Consequence for the paper

1. The abstract may no longer carry -0.0134 as "the least favourable defensible
   cut". It is neither the least favourable cut nor a cut chosen from a space.
2. The paper reports the true range with both winning cells, and reports that
   the hostile direction for a null is the maximum.
3. The absence claim is scoped to the 36 powered cells, where the largest
   delta AUC is +0.0181 with an interval of [-0.0056, +0.0397].
