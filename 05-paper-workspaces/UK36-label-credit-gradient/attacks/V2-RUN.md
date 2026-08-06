# UK-36 v2 attack run, ANALYST record

Run 2026-08-06 under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`. Register:
`attacks/ATTACK-REGISTER-V2.md`. Code: `code/v2/`. Interpreter: the shared
credit venv. SEED=0 throughout, `numpy.random.default_rng(0)`. Machine results:
`results/v2_results.json` and `attacks/v2_results.json`. Control datasets:
`attacks/controls/`.

## 0. Precondition (register section 3.4)

`share_efg` is stored on the 0 to 1 proportion scale in **all four** sample
files, so the units agree and `delta = 0.1`. The exposure enters every fit as
`share_efg * 10`, and the reported statistic is `exp(beta)` per +10 percentage
points.

| sample | min | mean | max | rows | areas |
|---|---:|---:|---:|---:|---:|
| E&W | 0.0467 | 0.1673 | 0.5949 | 3,424 | 312 |
| Scotland | 0.0561 | 0.1494 | 0.5051 | 320 | 32 |
| France | 0.0762 | 0.2810 | 0.5867 | 290 | 98 |
| Netherlands | 0.0007 | 0.1089 | 0.2423 | 1,388 | 286 |

Verdict: PASS. No units defect.

## 1. Headline of the run

Nine attacks were registered. **Both controls were built and run before the real
data on every one.** Two attacks passed the two-sided gate. Seven failed it.

| attack | claim | CONTROL-FALSE | CONTROL-TRUE | admissible | real verdict |
|---|---|---|---|---|---|
| A1 coverage selection | C1 | WEAKENED | OVERTURNED | NO | not reported |
| A2 fuel specificity | C2 | SURVIVES | SURVIVES | NO | not reported |
| A3 equal-precision resample | C3 | OVERTURNED | SURVIVES | YES | **OVERTURNED** |
| A4 influential clusters | C4 | not constructible | SURVIVES | NO | not reported |
| A5 court throughput | C5 | OVERTURNED | OVERTURNED | NO | not reported |
| A6 wild cluster bootstrap | C6 | SURVIVES | SURVIVES | NO | not reported |
| A7 Dutch construction | C7 | SURVIVES | SURVIVES | NO | not reported |
| A8 Irish absence audit | C8 | OVERTURNED | SURVIVES | YES | **OVERTURNED** |
| A9 mechanical minimum cut | C9 | OVERTURNED | OVERTURNED | NO | not reported |

Under register section 5 a claim whose attack fails a control is dropped, not
weakened. Applying that rule mechanically:

- **Overturned:** C3, C8.
- **Dropped for want of an admissible attack:** C1, C2, C4, C5, C6, C7, C9.
- **Surviving:** none.

## 2. The two admissible attacks

### A3 on C3, equal-precision resampling. OVERTURNED.

1,000 draws, SEED=0, of k local authorities without replacement from the 312 in
`sample_ew.csv`; the S3 rung refitted on each draw; `pi` is the share of draws
whose 95 per cent cluster-robust interval lies entirely above 1.

| clusters | pi (real) | pi (CONTROL-FALSE, no gradient) | pi (CONTROL-TRUE, RR 1.60) |
|---:|---:|---:|---:|
| 32 (Scottish count) | **0.192** | 0.134 | 0.942 |
| 98 (French count) | 0.400 | 0.234 | 1.000 |
| 286 (Dutch count) | 0.995 | 0.690 | 1.000 |

Registered threshold: OVERTURNED below 0.50. Observed 0.192. The full-sample
E&W S3 estimate is 1.1123 (1.0401 to 1.1895) on 312 clusters. At the Scottish
cluster count the same panel with the same gradient resolves an interval above
1 in fewer than one draw in five, and at the French count in two draws in five.
"Replicates in one of four countries" is therefore a statement about cluster
counts, not about effect sizes.

Controls behaved as registered: the no-gradient panel returned 0.134 at 32
clusters (OVERTURNED) and the RR 1.60 panel returned 0.942 (SURVIVES). Note in
passing that 0.134 is far above the 0.05 the ADVERSARY expected, which is
itself evidence of cluster-robust over-rejection at 32 clusters.

### A8 on C8, Irish absence audit. OVERTURNED.

Programmatic enumeration of 12,926 objects: 18 machine-readable files behind the
9 datasets listed at `data.courts.ie/en/datasets`, and all 12,908 cubes in the
CSO PxStat `ReadCollection` catalogue. Flagged where a dimension or label matched
`county|local authority|administrative area|court office|region` **and** a label
matched `arrear|possession|repossession|insolven|bankrupt|judgment|debt`.

Five hits. The decisive one:

- **HSQ13, "Local Authority Loan Arrears", dimension "Local Authority".** A
  sub-national machine-readable Irish arrears series in the audited open
  catalogue.
- HFC15, HFC29, HFC2015, HFC2029: Household Finance and Consumption Survey
  household debt cubes carrying a Region dimension.

Registered threshold: OVERTURNED on one or more hit. C8 falls. The audited
absence was a property of the search, not of the world.

Controls behaved as registered: the concept pattern replaced by
`BER|building energy rating|income` returned 216 hits including both EBA02 and
CIA02 (OVERTURNED, and the enumerator is therefore not broken); the same
enumeration restricted to the CBI mortgage arrears open-data resource returned
no hit (SURVIVES), confirming it carries no sub-national dimension.

## 3. The seven inadmissible attacks, with the control that failed

### A1, C1. CONTROL-FALSE returned WEAKENED, CONTROL-TRUE returned OVERTURNED.

The registered condition and the registered controls are mutually inconsistent.
CONTROL-FALSE is a world where the S0 estimate is a coverage artefact: built by
bisection to an uncontrolled S0 of 1.1997, the coverage-controlled estimate lands
at 1.0029 (interval 0.9966 to 1.0092). That is a downward move of 0.197, so the
registered OVERTURNED clauses, "above 1.000 by more than 0.02" and "upper bound
above 1.15", cannot fire; the registered WEAKENED clause, "moves by more than
0.02", does. CONTROL-TRUE is a world with a genuine gradient of 1.20 and no
coverage term: uncontrolled 1.2039, coverage-controlled 1.2032, which trips the
level clause and returns OVERTURNED although coverage moved nothing.

No reading that uses the registered bounds returns OVERTURNED on CONTROL-FALSE.
The one reading that passes both controls, "OVERTURNED if the move exceeds
0.02", deletes two of the three registered clauses and collapses OVERTURNED into
WEAKENED, so it was not adopted. Recorded, not acted on.

### A2, C2. CONTROL-FALSE returned SURVIVES.

The registered CONTROL-FALSE builds a world in which nothing is fuel-specific:
seven synthetic fuel shares, each a rescaled proxy of standardised deprivation
plus noise, and an outcome driven by deprivation. In that world **no** synthetic
fuel control reverses (all seven land between 0.962 and 0.991 against an S0 of
0.9474). The construction fails because deprivation proxies are positively
associated with distress, so conditioning on them moves the estimate down, not
up, and reversal is defined as an upward move to 1.150 or above. The control
cannot produce the verdict it is required to produce.

CONTROL-TRUE behaved as registered (SURVIVES: only the real off-gas share
reverses, to 1.1976, from an S0 of 0.5698).

### A4, C4. CONTROL-FALSE not constructible.

The register plants the Scottish negative in Aberdeen City and Aberdeenshire and
tunes `c` by bisection to a full-sample within-gas estimate of 0.70 plus or minus
0.01. The premise is contradicted by the data: on the within-gas E-or-worse
share those two councils rank 12th and 13th of the 30 in the gas subsample, and
the peak is Na h-Eileanan Siar at 0.266 against Aberdeen City's 0.058. Because
their exposure is below average, suppressing their counts manufactures a
*positive* gradient. Bisection saturated at `c = 6.0` with a full-sample estimate
of 1.3265, never approaching 0.70. The attack did return OVERTURNED on that
panel, but on a panel that does not embody the claim being false, so the control
is not the registered one and the attack is not certified.

CONTROL-TRUE behaved as registered (uniform RR 0.67; maximum pair-drop 0.7008,
SURVIVES).

### A5, C5. CONTROL-TRUE returned OVERTURNED.

CONTROL-TRUE is a world with RR 1.175 in every year and the 0.15 moratorium
multiplier on 2020 and 2021, so the window contrast is null by construction.
Neither post window exceeds the pre window there (pre 1.1868, post-early 1.1468,
post-late 1.1808), but the registered clause "a 95 per cent lower bound above
1.10" fires on the post-late window. A condition that fires whenever the gradient
is genuinely above about 1.13 cannot distinguish a steepening from a level.

CONTROL-FALSE behaved as registered (pre 1.0901, post 1.4467 and 1.4453,
OVERTURNED).

### A6, C6. CONTROL-FALSE returned SURVIVES.

Both control panels are generated "under the null" as pure Poisson draws about
year effects, which removes the cluster-level overdispersion that the minimum
detectable effect actually measures. The 12-departement panel that was supposed
to be badly imprecise returned a bootstrap standard error of 0.0082 and an MDE
of 1.023, against 0.0288 and 1.088 for the real 98-departement French leg. The
control is more precise than the thing it is meant to be a degraded version of,
so it cannot return OVERTURNED. CONTROL-TRUE returned SURVIVES for the same
reason, which is uninformative here.

The register does not specify the error structure of "generated under the null",
and no error structure was substituted after the fact.

### A7, C7. CONTROL-FALSE returned SURVIVES.

CONTROL-FALSE reassigns every defunct-prefix certificate to a live gemeente drawn
uniformly at random. Defunct prefixes carry 483,851 dwelling certificates, 8.4
per cent of the register, spread at random over 342 live municipalities, so each
municipality receives a small and nationally representative admixture and its
E-or-worse share barely moves: baseline 1.1562 against live-prefix-only 1.1309, a
maximum absolute log difference of 0.0332 against a threshold of log(1.10) =
0.0953. Uniform random reassignment is operationally the same construction as
CONTROL-TRUE, which sets defunct certificates to the national band distribution
and produced 0.0300. The two controls are not distinguishable, so the attack
cannot be shown capable of failing.

### A9, C9. CONTROL-TRUE returned OVERTURNED.

The enumerator itself is sound. It discovered the dimensions from the pipeline
modules and fitted 168 cells for England and Wales, 128 for Scotland, 120 for
France and 156 for the Netherlands, and on CONTROL-FALSE it found the cell
injected in the deprivation-measure dimension (argmin
`S3 x year_eq_2024 x gas_off x only_depriv_injected`, 0.7956), which is exactly
the UK-35 truncation defect the control was built to detect.

CONTROL-TRUE is where it fails. On a homogeneous synthetic pipeline, generated at
the printed least-favourable gradient with no window, rung or measure
heterogeneity, the enumerated minimum still lands far below the printed value:
Scotland 0.3029 against 0.6744, the Netherlands 0.7737 against 0.9413, England
and Wales 0.9491 against 1.0236. A minimum over 120 to 224 noisy cells has a
large downward bias and a random argmin, so the registered criterion, "match
within 0.02 on both value and identity", cannot be met even when the pipeline is
homogeneous by construction. The statistic C9 is built on is not an estimator of
anything.

## 4. Deviations from the register

1. **Estimator.** Register section 3.2 and 3.3 were followed rather than
   `code/g2_common.py`, as section 3 requires. Consequence: S0 is year dummies
   only, so the E&W S0 excludes `nation` (0.9672 here against the published
   0.9494), and E&W deprivation enters as the registered interaction
   (`depriv_pctile`, `nation`, `depriv_pctile x nation`), giving S3 1.1123
   against the published 1.1140. Scotland, France and the Netherlands reproduce
   the published rungs exactly.
2. **A1 bisection interval.** The registered interval `[0, 4]` on `log(cov)`
   cannot reach an S0 of 1.200: `corr(share_efg, log cov)` is negative in England
   and Wales (-0.1046), and the achievable maximum at `b = -4` is 1.1049. The
   interval was mirrored and widened to `[-20, 0]`; `b* = -14.06` gives S0 =
   1.1997. The registered target was met; only the search bound moved.
3. **A1 falsification condition.** Implemented literally (level clauses for
   OVERTURNED, move clause for WEAKENED). The alternative move-only reading is
   recorded in the results object under
   `detail.alternative_move_only_reading` and was not adopted.
4. **A2 fuel categories.** The E&W register carries eight fuel values; `unknown`
   was excluded to give the registered seven, and the six non-off-gas controls
   are those seven minus `mains_gas`.
5. **A4 sweep size.** The Scottish within-gas subsample has 30 councils, not 32
   (Orkney and Shetland fall below the 100 gas-certificate floor), so the sweep
   is 30 single drops and 435 pair drops, not 496. The comparator E&W sweep is
   48,205 pair drops over 311 areas. Sweeps use the same GLM without the cluster
   covariance, which leaves point estimates unchanged.
6. **A6 bootstrap form.** A wild resample of a count can be negative, so the
   null-imposed wild cluster bootstrap is implemented on the cluster score with a
   one-step Newton update: Rademacher weights on cluster score vectors at the
   restricted fit, 999 replications, SEED=0. `se_boot` is the standard deviation
   of the bootstrap exposure coefficient in per-10pp units, so
   `exp(2.802 * se_boot)` equals the registered `exp(2.802 * se_raw * delta)`
   with `delta = 0.1`.
7. **A7 control outcome magnitude.** The register does not state the gradient at
   which the control outcomes are generated. RR 1.20 per 10pp was used, the
   register's own default in the CONTROL-TRUE constructions of A1 and A2.
8. **A8 statistic labels.** `ReadCollection` does not carry per-cube statistic
   labels, and 12,908 `ReadMetadata` calls were not made. Matching used cube
   titles and dimension labels, which is a subset of the registered search. The
   verdict is unaffected (hits were found) and the CONTROL-FALSE requirement,
   finding EBA02 and CIA02, was met.
9. **A9 dimension discovery.** Dimensions were discovered by `ast` inspection of
   `code/07_g2_attack.py` and `code/11_nl_g2_leg.py` rather than by executing
   them, so that the published `results/*.json` were not overwritten. Window
   levels are the discovered predicates (`year >= 2022`, `year < 2022`,
   `year == 2024`), plus all years, plus each single year present, the last
   because the pipeline's own French cut is a single-year selection.

## 5. What this leaves

Nothing in the kept set survives. Two claims are overturned on admissible
attacks and seven are dropped because their attacks cannot be shown capable of
failing. The register anticipated this outcome and named it: a paper that does
not survive is a finding.

Two results are worth carrying forward as findings in their own right, because
both are measured rather than asserted. First, A3: the "one of four countries"
count is a cluster-count artefact, and the English panel itself resolves its own
gradient in only 19.2 per cent of 32-cluster subsamples. Second, A8: a
sub-national machine-readable Irish arrears series does exist, CSO HSQ13, so the
Irish leg is not absent and can be built.

Two of the register's own diagnoses are confirmed by the run. A9's CONTROL-FALSE
demonstrates that the published four-cell least-favourable list does not span the
deprivation-measure dimension, and A9's CONTROL-TRUE demonstrates that no
enumerated minimum, however complete, can be compared with a printed value at a
0.02 tolerance. Both point the same way: the least-favourable-cut device should
be removed rather than repaired.
