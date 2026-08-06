# UK-M1 protocol-v2 ANALYST run

Run 2026-08-06 against `attacks/ATTACK-REGISTER-V2.md`. Shared venv, SEED = 0,
deterministic, no installs. Code under `code/v2/`, machine output in
`results/v2_results.json`. The register was not edited.

## Tally

| attack | claim-false control | claim-true control | admissible | adjudicated |
|---|---|---|---|---|
| A1 split-conformal marginal | OVERTURNED | WEAKENED | NO | untested |
| A2 the 14 to 45 point range | OVERTURNED | SURVIVES | YES | **OVERTURNED** |
| A3 60-month label spill | OVERTURNED | WEAKENED | NO | untested |
| A4 covariate-shift mechanism | SURVIVES | OVERTURNED | NO | untested |
| A5 equal-reliability spread | OVERTURNED | SURVIVES | YES | **SURVIVES** |
| A6 two-thousand-loan budget | OVERTURNED | OVERTURNED | NO | untested |
| A7 shared Freddie backbone | OVERTURNED (both) | WEAKENED | NO | untested |

Two of seven attacks are admissible. One overturns an abstract clause, one
survives cleanly. Five claims are UNTESTED, which is not the same as true.

## The systematic defect in the register

Wave 3 produced attacks that could not FAIL. This register produces the mirror
image: five of seven SURVIVES limbs cannot be satisfied by any case in which the
claim is true.

- A1 requires realised marginal coverage at or above nominal in every cell, with
  no Monte-Carlo allowance. A realised frequency cannot reliably exceed its own
  expectation: on the registered exchangeable pre-crisis split the four cells
  return 0.9011, 0.8007, 0.8989, 0.7971 against 0.90 / 0.80 / 0.90 / 0.80, so two
  land inside one standard error below nominal and SURVIVES is unreachable.
- A3's SURVIVES window for the spill-free crisis coverage is [0.759, 0.799], but
  the register's own claim-true control (30 per cent contamination from the high
  nonconformity tail) moves crisis coverage 0.045 down, tripping the register's
  WEAKENED limb. The control and the verdict function are mis-calibrated against
  each other at the magnitude the register fixes.
- A4 fails both gates and they invert (see below).
- A6's OVERTURNED trigger `med(1000) >= 0.890` fires on every exchangeable
  in-regime recalibration, because the finite-sample conformal quantile has
  expected coverage `ceil((n+1)(1-alpha))/(n+1) >= 1 - alpha` at any budget with a
  finite quantile. A scan over crisis base rates 0.05, 0.10, 0.20, 0.35, 0.50
  returns OVERTURNED at every point with med(1000) between 0.902 and 0.921.
- A7 requires both integrity counts to be exactly zero. The untouched panel
  carries four rows whose origination quarter disagrees with their own part file,
  which the ADVERSARY did not know about, and no WEAKENED trigger covers that
  case.

None of these was adjusted to make it pass. Each is reported as inadmissible.

## A2, admissible, OVERTURNED

Candidate set derived at run time: regimes from the panel's own categories minus
the calibration regime, cells with at least 200 realised defaults, alphas and
horizons read from the paper's own source, giving seven cells at alpha = 0.1.
Confounded cells parsed from the manuscript's own table captions and rows:
`covid_forbearance` only.

Controls: a synthetic panel with true default-class coverage exactly 0.70 in every
shifted regime, true range [20, 20], returns OVERTURNED at U = 20.00. A synthetic
panel with coverages exactly 0.76 and 0.45, true range [14, 45], returns SURVIVES
at L = 14.00, U = 45.00. Exact rates are constructed by choosing a defaulter count
divisible by the target's denominator, so neither control sits on a rounding
knife-edge.

Real cells, default-class coverage at alpha = 0.1, gap against nominal 0.90:

| horizon | regime | defaults | coverage | gap vs nominal | gap vs control |
|---|---|---:|---:|---:|---:|
| 36m | gfc | 2,010 | 0.769 | 13.1 | 14.9 |
| 36m | post_gfc_calm | 510 | 0.586 | 31.4 | 33.2 |
| 36m | covid_forbearance (screened out) | 495 | 0.461 | 43.9 | 45.8 |
| 36m | rate_shock | 800 | 0.646 | 25.4 | 27.2 |
| 60m | gfc | 4,178 | 0.770 | 13.0 | 14.5 |
| 60m | post_gfc_calm | 958 | 0.691 | 20.9 | 22.5 |
| 60m | covid_forbearance (screened out) | 812 | 0.578 | 32.2 | 33.8 |

- range (i), as printed, all cells: [12.95, 43.94], upper at COVID 36m.
- range (ii), confound-screened: **[12.95, 31.37]**, upper at post_gfc_calm 36m.
- range (iii), control-referenced, screened: [14.55, 33.22].

Registered condition: OVERTURNED if U < 40.0. U = 31.37. **OVERTURNED.**

Two things follow. The 45-point endpoint is supplied entirely by the COVID cell
the manuscript itself disclaims, and even with that cell retained the maximum is
43.9, not 45. On the evidence the paper is willing to stand behind, the collapse
range is roughly 13 to 31 points, not 14 to 45.

## A5, admissible, SURVIVES

Permutation null, B = 1000, band labels permuted across the fairness sample with
the four band sizes held fixed and the seed sequence printed. Band edges read from
`code/run_m1_repair_fairness.py`, not retyped.

Controls: a single random assignment of the four groups at the same four sizes
returns OVERTURNED (pooled-spread percentile 24.0, ratio percentile 15.2). Groups
binned on the loan's own LAC score relative to the pooled quantile with
constructed coverages 0.98 / 0.90 / 0.70 / 0.55 return SURVIVES (100.0, 99.9).

Real: pooled spread 0.617, Mondrian spread 0.064, reduction ratio 9.65. The
permutation null's 95th percentiles are 0.079 for the spread and 1.65 for the
ratio; the observed values sit at the 100.0th and 99.8th percentiles.
**SURVIVES.** Both figures reproduce the manuscript's Table 6 exactly.

## What the inadmissible attacks' controls nevertheless establish

These are control diagnostics, run before any real data was touched. They are not
adjudications of the paper's claims.

**A4 is the serious one.** `generate_regime_panel` switches the covariate and
concept components independently, so both registered controls are constructible.

- Claim-FALSE panel, pure concept shift, covariate component OFF, so P(x | Y = 1)
  is identical across regimes by construction and the abstract's mechanism clause
  is false: split default-class coverage 0.748, weighted defaulter arm 0.909,
  in-regime recalibration 0.900, placebo 0.758, ESS 0.697 of the defaulter
  calibration, abstention gap 0.015, plus-infinity fraction 0.000. A4 returns
  SURVIVES. The paper's whole identification argument, that a successful
  defaulter reweighting identifies the shift as covariate in P(x | Y = 1),
  returns the same verdict on a panel with no covariate shift at all.
- Claim-TRUE panel, pure covariate shift, concept component OFF: split
  default-class coverage is 0.996. There is no collapse to repair. On the shared
  library's own generator a pure covariate shift does not produce the phenomenon
  the abstract attributes to it.

The mechanism clause is untested, and the reason it is untested is that the
experiment the paper runs cannot separate the two hypotheses.

**A3, direct measurement, not adjudicated.** Spill-free calm calibration derived
as `date + 60 months < crisis_start`, refit end to end:

| crisis start | retained vintages | pre-crisis loans | control cov | crisis cov |
|---|---|---:|---:|---:|
| 200501, Section 4.8 vintage boundary | 199901 to 199910 | 200,000 | 0.858 | 0.536 |
| 200712, the paper's own spill sentence | 199901 to 200210 | 800,000 | 0.889 | 0.608 |

Printed counterpart: 0.908 control, 0.779 crisis. The direction the manuscript
asserts holds, the spill does damp the measured collapse, but by 17 to 24 points
rather than the couple of points the text implies. The 60-month arm carries
Tables 1, 2, 4b, 5 and 6.

**A6, direct measurement, not adjudicated.** R = 60 redraws, geometric grid with
six points strictly between 0 and 2,000. Median default-class coverage at alpha =
0.1: 0.947 at 250 loans, 0.927 at 500, 0.923 at 1,000, 0.913 at 2,000, 0.913
thereafter. The 10th percentile is 0.855 at 250, 0.867 at 1,000, 0.868 at 2,000
and first reaches 0.880 at 4,000. There is no threshold at 2,000: by median the
repair is already complete at 250 loans, and by 10th percentile it is not
complete until 4,000. Table 5's grid jumps from 0 to 2,000 and cannot see either.

**A7, direct measurement, not adjudicated.** 107 part files, 5,350,000 rows,
184,373 realised defaults, exactly 50,000 rows in every quarter, zero rows whose
regime disagrees with the bin of its own origination year, no regime crossing a
Section 4.8 boundary, and four rows filed in the wrong part-file quarter. Section
5.1 states "roughly 4.2 million loans". The panel is 27.38 per cent larger than
the stated figure. This panel is the backbone of UK-M2, UK-M3 and UK-M4.

## Documentation defects confirmed without computation

D1 (Section 5.1 says single-seed and multi-seed is future work while 6.3 and 7.4
report eight seeds), D2 (`response-to-reviewers.md` declines two items the
manuscript reports as done, and counts four results files where there are five),
D3 (the 4.2 million figure, above), D4 (`random_state = 1` for the crisis draw in
the repair, fairness and survival arms against the house SEED = 0), D5 (the
abstract attributes the label-conditional predictor's 0.90 to 0.99 marginal to
split conformal, while Table 4b reports split-conformal marginal at 0.858 against
0.90) all stand as the ADVERSARY recorded them.

## Deviations

1. **A1 over-cover clause on the claim-true control.** The registered SURVIVES
   limb requires the maximum over out-of-time cells to be at least 0.98, and the
   registered claim-true control is a pre-crisis-only split with no out-of-time
   cell. Implemented as vacuously satisfied when the out-of-time set is empty.
   This makes the gate easier, not harder, and it still failed.
2. **A3 crisis start.** The register says "the crisis start month implied by the
   Section 4.8 taxonomy". Section 4.8 defines `gfc` as 2005 to 2008 origination
   vintages, giving 200501, while the manuscript's own spill sentence uses 200712.
   Both were run and both are reported.
3. **A3 split sizes.** At K = 60 with crisis start 200501 only 200,000 pre-crisis
   loans survive the spill-free filter, against the paper's 300,000 / 60,000 /
   50,000 design. Splits were scaled to 60 / 20 / 20 per cent and the retained
   vintage span is printed.
4. **A2, A3, A5 synthetic controls.** The register names `generate_regime_panel`
   for A4 only; for the others the construction is described functionally. A2 and
   A3 use a purpose-built generator whose prime-defaulter mixture share sets
   default-class coverage to a target while holding the base rate fixed, because
   `generate_regime_panel`'s covariate tilt drives the base rate to one before it
   moves coverage far. A2's control coverages are constructed exactly rather than
   by bisection, so the endpoints do not sit on a rounding knife-edge.
5. **A3 tail definition.** The register says "the HIGH-nonconformity tail" and
   "the low-nonconformity tail" without a cut. The top and bottom quartiles were
   fixed symmetrically before running and not revisited.
6. **A4 plus-infinity fraction.** The paper's own arm uses a pooled weighted
   quantile, so there is no per-test-point plus-infinity event. The Tibshirani
   per-test-point condition was evaluated in closed form, a test point's residual
   mass sits on its own atom iff `w_test > alpha / (1 - alpha) * sum(w_cal)`,
   which is exact and avoids a 60,000-point loop.
7. **A3 and A6 real legs computed but not adjudicated.** Both attacks are
   inadmissible, so their real numbers are recorded above as direct measurements
   under the register's COMPUTATION section, and carry no verdict.

## Files

- `code/v2/_common.py` derived candidate spaces, panel loading, conformal helpers
- `code/v2/synth.py` synthetic constructions for the controls
- `code/v2/a1_split_marginal.py` .. `a7_backbone.py` one file per attack
- `code/v2/collate.py` writes `results/v2_results.json`
