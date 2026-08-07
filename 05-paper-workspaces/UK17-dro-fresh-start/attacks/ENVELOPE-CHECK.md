# UK-17 envelope check: the full product space against the published bound

ANALYST run, 2026-08-07. Scripts: code/envelope/e0_primary_rebuild.py and
code/envelope/e1_product_space.py. Tool: _shared-tools/candidate_space.py v1.0,
the shared validated derivation tool; levels were read off the paper's own
analysis code by AST extractors and nothing was hand-listed. Outputs:
results/envelope/e0_primary_rebuild.json and results/envelope/product_space.json
(the latter carries the space, every dismissal judgement, per-cell values for
all 6,516 admissible cells, and the winning-cell diagnostics).

This stage measures. The manuscript was not edited.

## 0. The primary cell reproduces exactly, rebuilt independently

Before the envelope was touched, the abstract's arithmetic was rebuilt without
importing common.py, 02, 03, 9x or code/v2: the design matrix was reconstructed
from the paper's stated specification and the Poisson GLM was fitted by a
hand-written IRLS loop on numpy alone.

- excess orders: 9,090.9070 against the recorded 9,090.9070, absolute
  difference 4.5e-08
- per cent above counterfactual: 24.680687 against the recorded 24.680687,
  absolute difference 1.5e-10
- n_fit 96, 18 parameters, dispersion 12.56, all as the paper states

The batch A record ("its arithmetic reproduces exactly, 9,090.9 excess orders
and 24.68 per cent") is confirmed by an implementation that shares no code
with the paper.

## 1. The claim under check

Register claim C2, carried by the abstract: "Across eleven one-at-a-time
perturbations of the primary specification, nine counterfactual fit windows
and three trend orders, the excess ranges from 2,605 to 11,896 orders."

The check asked what that range is over the FULL PRODUCT of the specification
dimensions the paper's own code varies, not over one-at-a-time perturbations.

## 2. The derived space

Sources parsed and fingerprinted: 03_attack.py (sha256 885990f4db151542, 559
lines), 9x_redteam_fixes.py (3ff8735f93d5f930, 634 lines), common.py
(3ebba59c73a842de, 155 lines). All audited; the tool's under-enumeration audit
was driven to zero unclaimed constructs, with 28 recorded dismissal judgements
(reporting loops, other claims' machinery, output containers) listed in the
JSON.

Nine dimensions, levels read off the code:

| dimension | levels | from |
|---|---|---|
| D_fit_start | 2015-01, 2016-01, 2017-01, 2018-01, 2019-01, 2021-06, 2022-01, 2022-07, 2023-01 | windows loops in 03, WINDOWS in 9x |
| D_trend_order | 1, 2, 3 | ORDERS in 9x, order= literals and default |
| D_month_dummies | on, off | fit_and_excess default and call literals |
| D_n_harm | none, 2 | fit_and_excess default and call literals |
| D_workdays | on, off | fit_and_excess default and call literals |
| D_announce | on, off | extra_cols default and the CHECK B call |
| D_covid | drop, keep | drop_covid default and the 2(a) call |
| D_series | DRO_NSA, DRO_SA | positional literals to fit_and_excess (runtime-derived, L3) |
| D_steps | all 8 subsets of the three dated steps | ALL_STEPS keys; the code realises sub-subsets itself via its window filter (runtime-derived, L3) |

Full product 13,824 cells. Exclusions, every one an impossibility and none a
preference: harmonics under month dummies duplicate the dummies cell (3,456);
a kept COVID block disjoint from the fit window duplicates the dropped one
(2,304); a step dated at or before the first fit month is constant and the
pipeline's own filter deletes it (1,152); and the registered A1 retention rule,
residual dof at least p, excludes 396 under-identified cells. Condition number
below 1e12 and a finite positive forward projection were enforced at fit time
and excluded nothing further: all 6,516 remaining cells were computable, 6,518
GLM fits, zero skips, zero static parameter-count mismatches.

ADMISSIBLE CELLS: 6,516. A one-at-a-time star through any base cell reaches 24
of them, 0.37 per cent.

Machinery pinned to the paper's own recorded numbers before evaluation:
primary 9,090.907; 2022-01 linear 11,896.096; primary quadratic 7,686.514;
primary cubic 6,421.317. All four match to better than 0.05 orders.

## 3. Result: the published range is not the range of the design, in either direction

Twelve-month point excess over all 6,516 admissible cells:

- TRUE MINIMUM: -1,605,906 orders (-97.2 per cent), at fit_start 2023-01,
  cubic trend, no seasonality terms, working days on, announcement on, COVID
  drop, DRO_NSA, steps (step_2023_10). The fit converged, residual dof 8
  against p 7, condition number 2.8e10, all inside the registered rule; the
  counterfactual projects 1,651,831 orders, 36 times the realised 45,925.
- TRUE MAXIMUM: +38,908 orders (+557.8 per cent), at fit_start 2022-07, cubic
  trend, two harmonics, working days off, announcement on, COVID drop, DRO_SA,
  steps (step_2023_02). Counterfactual 6,975, 0.15 times the realised total.
- Against the published [2,605, 11,896]: 1,844 cells sit below the published
  minimum, 1,971 above the published maximum; 58.5 per cent of the admissible
  space is outside the published range; 1,414 cells give a non-positive excess.
- The published minimum itself, 2,605 at 2023-01 linear with two harmonics,
  reproduces exactly but is INADMISSIBLE under the paper's own registered
  retention rule: n_F 15 against p 10 fails n_F >= 2p. The published lower
  endpoint is a number from a cell the register's own dof rule rejects.
- The star through the primary cell spans [6,421, 16,462] here (19 evaluated
  star cells); both true extremes lie far outside it. The star understates the
  downside by 1,612,327 orders and the upside by 22,445.

Distribution for scale: quantiles of the excess are 1 per cent -32,109,
5 per cent -16,777, 25 per cent +1,230, median +9,259, 75 per cent +12,753,
95 per cent +18,956, 99 per cent +27,864.

## 4. Sub-space cuts, labelled as sub-spaces

None of these is the whole-space envelope; they are conditionings a repair
would have to name explicitly if it uses them.

| cut | n | min | max | non-positive |
|---|---|---|---|---|
| linear trend only | 2,188 | -3,522 | +20,297 | 23 |
| long windows only (start <= 2019-01) | 5,760 | -57,047 | +20,297 | 1,264 |
| long windows AND linear | 1,920 | +3,854 | +20,297 | 0 |
| NSA series only | 3,258 | -1,605,906 | +38,710 | 710 |
| 9x divergence guard, cf < 20x actual | 6,515 | -371,179 | +38,908 | 1,413 |

The only cut examined with a strictly positive floor is the long-window linear
family: [3,854, 20,297] over 1,920 cells, minimum at 2019-01 linear with month
dummies, no working-day term, steps (2021_06, 2023_10); maximum at 2018-01
linear on the SA series with COVID kept and steps (2021_06). Note that even
this best-behaved family is not inside the published range: its maximum
exceeds 11,896 by 8,401, and its minimum 3,854 is above the published 2,605
only because the published minimum comes from the under-identified cell.
The 9x divergence guard removes a single cell and does not tame the range.

## 5. Reading, honestly in both directions

Against the paper: the published envelope [2,605, 11,896] is not a bound over
the design in either direction, and not by a margin: more than half the
admissible product space lies outside it, over a fifth of cells reverse the
sign, and the true extremes are -1.61 million and +38,908. The one-at-a-time
star that generated the published range touches 0.37 per cent of the space,
and the dangerous cells are exactly the interactions a star never visits:
short window x high trend order x sparse seasonality. This is the programme's
dominant defect, present here in unusually severe form because polynomial
extrapolation interacts multiplicatively with window length. The abstract
sentence carrying [2,605, 11,896] as the design's range cannot stand, and the
least-favourable-cell sentences attached to it inherit the problem.

For the paper: the primary cell's arithmetic is exact and independently
rebuilt, 9,090.9 and 24.68 per cent. The median of the whole admissible space
is 9,259, within 170 orders of the headline, so the centre of the design is
where the paper says it is; what fails is the claim that the published range
bounds the deviations. The long-window linear family, the family the paper's
primary specification belongs to, has a strictly positive floor of 3,854: on
that family, but only on that family, every admissible cell still shows a
positive effect. The manuscript's own Section 5.4 sentence that the design is
"well behaved when the fit window is long ... and is not identified at all
when the fit window is short" is confirmed quantitatively by this product
space; what the manuscript did not do is carry that sentence's consequence
into the abstract's envelope claim.

What this measures for the repair (next stage, not this one): the envelope
sentence must either be restated as the whole-space result with its extremes
and winning cells, or restated as an explicitly family-conditional envelope
(long-window linear, [3,854, 20,297], 1,920 cells, floor positive) with the
whole-space failure disclosed beside it. A bare range of the published form is
not available from this design at any admissibility rule the register allows.

## 6. Limitations of the count

- L4: levels are those the code names. Trend orders 4 and 5, which v2's A1
  reached by extending to the condition-number limit, are not in this product;
  on the star they produced 5,747 and 4,100, and including them here could
  only widen the range further. The space is a lower bound on the true space.
- L1: 02_headline.py was not added as a source; its specification surface for
  the DRO excess duplicates 03's (identical primary numbers), except the
  model-free counterfactual family in its sensitivity block. For completeness:
  both model-free counterfactuals (flat 12-month pre mean, seasonal naive
  prior year) give a DRO excess of 13,023, the raw year-on-year change, which
  is also above the published maximum of 11,896.
- The registered retention rule (dof, condition number, finite positive
  projection) is the paper's own A1 rule, applied unchanged. It was not
  weakened and not strengthened; the -1.61 million cell passes it, which is a
  fact about the rule worth carrying into the repair discussion.
- HAC lag length moves no point estimate (covariance only) and bootstrap draw
  count moves no point estimate; both were dismissed with reasons recorded.
