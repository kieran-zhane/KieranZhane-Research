# UK-M2 envelope check (ANALYST, 2026-08-07)

Tool: `_shared-tools/candidate_space.py` v1.0 (levels read off the paper's own
source by AST; hand-written lists refused). Script: `code/v2/a8_envelope.py`.
Log: `code/v2/a8.log`. Machine output: `code/v2/_a8_envelope.json`. Statistic
values come only from the paper's shipped artefacts
`results/creditshift_gse.json` (SEED=0 reference run) and
`results/creditshift_multiseed.json` (seed companion). No manuscript file was
edited. The submission gate was NOT run at this stage.

Sources parsed and fingerprinted:
- `code/run_creditshift_gse.py` sha256 e32cb6de2f663603 (337 lines, audited)
- `code/run_multiseed_ci.py` sha256 b753178b78a76f7a (234 lines, audited)

Statistic under test: the abstract's carried quantity, default-class conformal
coverage decay `cov_default(control) - cov_default(regime)`, plus the
default-class coverage LEVEL for the abstract's "collapse (as low as 0.03)"
extreme. The abstract sentence carries NO alpha qualifier and NO seed
qualifier; the paper's own suite computes two alphas (ALPHAS = (0.1, 0.2),
line 60) and its own companion computes six seeds (--seeds default 6), so both
are dimensions of the space the paper's code varies.

Spaces derived (never hand-listed):
- SPACE A: D_model (5, make_model switch) x D_regime (4, TEST_REGIMES) x
  D_alpha (2, ALPHAS) = 40 cells, all admissible, all computable. A
  one-at-a-time star through the base cell reaches 9 of 40 (22.5%).
- SPACE B: A x D_seed (6, runtime-derived from the shipped multiseed JSON,
  anchored to the --seeds argument) = 240 cells. The tool REFUSED extremes
  over B: the statistic is computable on 60 of 240 cells (25%, floor 50%),
  because the multiseed companion refits ONLY the gbm at ONLY alpha 0.1. The
  refusal is itself a finding: the seed dimension was explored as a star arm,
  and the shipped artefacts cannot bound the seed-extended space for any model
  except the gbm.
- SPACE B' (gbm stratum): 48 cells, 28 computable (58%), extremes valid.
  Strata logistic, mlp, xgboost, lightgbm: 8 of 48 computable each,
  CoverageError, UNBOUNDABLE from shipped artefacts.

Twelve varying constructs were dismissed with recorded reasons (feature list,
IO columns, output dict, class pair 0/1, optional-import probe, adaptation
print order, argparse plumbing, per-estimator iteration caps, seed-policy
derivations, the alpha name collision); full list in the log and JSON.

## EXTREMES (machine-readable; the gate harvests this table)

| space | statistic | extreme | value | D_model | D_regime | D_alpha | D_seed | n_product | n_evaluated | published | published_cell | outside_published | direction |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | d_cov_default | min | 0.167303 | gbm | gfc | 0.1 | 0 | 40 | 40 | 0.17 | gbm-gfc-0.1 | NO | matches published floor cell and value |
| A | d_cov_default | max | 0.878749 | mlp | covid_forbearance | 0.1 | 0 | 40 | 40 | 0.88 | mlp-covid-0.1 | NO | matches published ceiling cell and value |
| A | cov_default_level | min | 0.011342 | mlp | covid_forbearance | 0.2 | 0 | 40 | 40 | 0.03 | mlp-covid-0.1 | YES | true floor 2.2x lower than printed "as low as 0.03"; deeper collapse than advertised |
| A | cov_default_level | max | 0.763210 | gbm | gfc | 0.1 | 0 | 40 | 40 | n/a | n/a | n/a | not a published bound |
| B | d_cov_default | min | REFUSED | - | - | - | - | 240 | 60 | 0.17 | gbm-gfc-0.1 | UNBOUNDABLE | 180 of 240 cells never computed by the paper |
| B | d_cov_default | max | REFUSED | - | - | - | - | 240 | 60 | 0.88 | mlp-covid-0.1 | UNBOUNDABLE | ceiling cell mlp has zero seed replication |
| B'(gbm) | d_cov_default | min | 0.164032 | gbm | gfc | 0.1 | 3 | 48 | 28 | 0.17 | gbm-gfc-0.1 | YES | 16.40pp < 16.73pp published floor; smallest boundary loss is smaller than advertised |
| B'(gbm) | d_cov_default | max | 0.782867 | gbm | covid_forbearance | 0.1 | 2 | 48 | 28 | n/a | n/a | n/a | gbm-only slice; no published gbm ceiling claim |

Universality counts (the "degrades across every regime boundary" numeric
component): decay <= 0 in 0 of 40 SPACE A cells and 0 of the 60 computed
SPACE B cells. Cross-check: multiseed seed-0 gbm decays reproduce the
reference-run decays with worst absolute difference 0.00e+00.

## Reading, honestly in both directions

1. THE PUBLISHED DECAY BOUND IS CORRECT OVER THE FULL PRODUCT SPACE. The
   abstract's "from a 17 point loss at the GFC" floor and section 4.2's
   "between 17 and 88 percentage points" ceiling are exactly the true extremes
   of the full 40-cell lattice (16.73pp at gbm-gfc-0.1, 87.87pp at
   mlp-covid-0.1, printed rounded). The alpha = 0.2 half of the lattice, which
   Table 3 does not show, moves neither extreme: the alpha 0.2 slab spans
   25.4pp (lightgbm-gfc) to 80.7pp (mlp-covid), strictly inside the range. This is the first paper in the
   programme whose published envelope bound survives derivation of its own
   product space, and the reason is structural: Tables 2 to 3 report the full
   model x regime grid rather than a star, so 20 of 40 cells were already
   published and the winning cells lay inside them. Consistent with the A4
   run's independent lattice minimum (0.1673).

2. THE ABSTRACT'S COVERAGE FLOOR IS NOT THE FLOOR OF ITS OWN SPACE. "Collapse
   (as low as 0.03)" is the alpha 0.1 extreme (mlp-covid 0.0246). The suite's
   own space, which Appendix B explicitly points readers to ("the full alpha =
   0.2 figures for every model and regime are in results/creditshift_gse.json"),
   contains 0.0113 at mlp-covid-alpha 0.2. The miss is in the direction that
   UNDERSTATES the paper's own headline phenomenon (the collapse is deeper
   than printed), so it is not damaging, but as printed the "as low as" number
   is not the extreme of the computed space. Caveat for the repair stage: the
   two alphas have different nominal levels (0.90 vs 0.80), so a like-for-like
   floor should either be quantified within alpha ("as low as 0.03 at the 0.90
   level and 0.011 at the 0.80 level") or the abstract should carry the alpha
   qualifier it currently lacks.

3. THE FLOOR DOES NOT SURVIVE THE PAPER'S OWN SEED DIMENSION. Under the seed
   variation the paper itself ran and ships (multiseed companion), the
   smallest boundary decay is 16.40pp (gbm-gfc-0.1, seed 3), below the
   published 16.73pp floor. Magnitude small (0.33pp), direction unfavourable
   (the guaranteed minimum degradation is smaller than advertised), and the
   manuscript's own section 4.2 already instructs readers to read single-seed
   points to roughly plus or minus 10pp; but the abstract states "a 17 point
   loss" as an unqualified floor. Six seeds bound this only loosely; the seed
   minimum over a larger seed set would plausibly be lower still.

4. THE CEILING RESTS ON ONE SEED OF THE MOST SEED-FRAGILE MODEL. The 88pp
   ceiling cell (mlp-covid) has zero seed replication: the multiseed companion
   never refits the mlp (or logistic, xgboost, lightgbm). 180 of 240 cells of
   the seed-extended space were never computed, so the tool refuses to call
   the published range a bound over it. Given the mlp's own seed sensitivity
   is unknown and the gbm's covid decay ranges 0.41 to 0.78 across six seeds
   (a 37pp swing), the mlp ceiling could move materially in either direction
   under reseeding.

## What this check does NOT cover

- The WORD "boundary": the numeric universality (decay > 0 in every computed
  cell) is confirmed above, but A1's placebo (V2-RUN.md) showed a within-calm
  3-year displacement already produces as much decay as the smallest real
  boundary in 7 of 10 cells, so the envelope's correctness does not rescue the
  boundary ATTRIBUTION. The UK-M1 reframe (out-of-time vintage displacement
  that regime shifts deepen) is the template; for UK-M2 the placebo came back
  at FULL magnitude, so the reframe must go further than UK-M1's.
- The deliverable claims: A2 (split rule faithful, SURVIVES, protect it) and
  A3 (frame not regenerable from shipped artefacts, OVERTURNED, M = 3 unpinned
  parameters plus the unpinned sampling-stream quartet) are prior findings
  this check neither strengthens nor weakens.
- Dimensions outside the two parsed files (limitation L1), levels edited
  between runs (L2), continuous hyperparameters at unnamed values (L4): the
  40-cell space is a lower bound on the true specification space. In
  particular the model hyperparameters (max_depth 3, learning_rate 0.1,
  n_estimators 300, the MLP architecture) are single-level constants of the
  zoo definition here, and a hyperparameter-robustness envelope would need
  fresh fits the paper does not ship.
- The submission gate (not run this stage); `attacks/WITHDRAWN.txt` does not
  exist yet and must be written before any gate sweep is treated as
  evidential.

## Gate-harvestable extremes (REPAIRER addendum, 2026-08-08)

Added at the repair stage so the submission gate can harvest the extremes
mechanically; the values are transcribed unchanged from the table above and
from `code/v2/_a8_envelope.json`. Two bookkeeping notes from the repair rerun
of `a8_envelope.py` (rerun only to relabel the claim string after the
boundary-attribution withdrawal): every extreme, cell and dismissal is
numerically identical to the analyst run, and the source fingerprints moved
only because the pipeline docstrings gained withdrawal annotations at repair
(`run_creditshift_gse.py` sha256 95a9b1825e113147, 342 lines;
`run_multiseed_ci.py` 236 lines; numeric content unchanged).

| extreme | value | winning cell | published figure and direction |
|---|---|---|---|
| min decay, whole product space (full lattice, SEED=0) | 16.73 | model gbm, regime GFC, alpha 0.1 | printed as "17" with the same winning cell; the published floor is the true floor |
| max decay, whole product space (full lattice, SEED=0) | 87.87 | model mlp (multilayer perceptron), regime COVID episode, alpha 0.1 | printed as "88" with the same winning cell; the published ceiling is the true ceiling |
| min coverage level, whole product space (full lattice, SEED=0) | 0.011 | model mlp (multilayer perceptron), regime COVID, alpha 0.2, nominal 0.80 level | abstract's "as low as 0.03" was the alpha 0.1 floor; the space floor is deeper (favourable direction) and the abstract now prints both with their alpha levels |
| min decay, gbm seed stratum only (sub-space B', the paper's own seed companion, gbm refits alone) | 16.4 | model gbm, regime GFC, alpha 0.1, split seed 3 | sits below the 16.73 SEED=0 floor (unfavourable direction, 0.33 pp); the abstract prints it as the least favourable split seed |

The two seed-extended spaces the tool REFUSED (SPACE B, 60 of 240 cells
computable; the non-gbm strata of B', 8 of 48 each) remain refused: no bound
is claimed over them anywhere in the manuscript, and the refusal is recorded
in the table above and in the log.
