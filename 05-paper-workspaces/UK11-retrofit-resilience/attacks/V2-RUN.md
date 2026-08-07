# UK-11 v2 attack run, ANALYST

Run 2026-08-06 against `attacks/ATTACK-REGISTER-V2.md` under
`00-strategy/ADVERSARIAL-PROTOCOL-V2.md`. Scripts in `code/v2/`, outputs in
`results/v2_results.json` (per attack `v2_a1.json` to `v2_a7.json`, plus
`v2_a2_cells.csv` and `v2_a6_cells.csv`). SEED = 0 except where the register
names another seed.

**Headline. Two of seven attacks are admissible. A4 OVERTURNED. A7 SURVIVES.
The other five failed a positive control and their claims are UNTESTED, which
is not the same as true.** Every number the abstract quotes reproduces exactly.

The whole run was re-executed end to end from a cleared `__pycache__` and
reproduces to the last printed digit, including the four estimator-check
coefficients, `B_star = 0.2996`, the 252-cell sweep, all 80 DGPs, the four
margins and the A7 calibration. Two checks were added after that re-run, in
sections 0c and A4. Neither alters a registered attack: both evaluate a
registered threshold against numbers the paper already publishes.

| Attack | Target claim | Controls | Verdict |
|---|---|---|---|
| A1 | abstract: interval excludes the whole 0.87 to 3.88 pp band | FALSE pass, TRUE **fail** | UNTESTED |
| A2 | abstract: precise null, CI [-0.30, +0.45] | FALSE pass, TRUE **fail** | UNTESTED |
| A3 | abstract: only a zero-effect process reproduces the collapse | FALSE **fail** | UNTESTED |
| A4 | 6.5 / Table A5: positives infeasible as treatment effects | both pass | **OVERTURNED** |
| A5 | abstract: 49 to 245 per cent required fall | FALSE pass, TRUE **fail** | UNTESTED |
| A6 | abstract: strongly targeted, r = 0.70 | FALSE pass, TRUE **fail** | UNTESTED |
| A7 | 6.5: the tenure hypothesis is refuted | both pass | **SURVIVES** |

---

## 0. Pre-adjudication estimator check (register Part 4)

`hdfe()` sits under A1, A2, A3, A4 and A7 and had one confirmed prior defect.
One cell of each re-estimated with full-dummy `numpy.linalg.lstsq` and exact
`matrix_rank`, LA-clustered:

| Cell | hdfe | lstsq | abs diff |
|---|---|---|---|
| clean controls (A1, A2) | +0.0754788399 | +0.0754788399 | 2.5e-14 |
| full battery (A3) | +0.1752881581 | +0.1752881581 | 7.6e-14 |
| s.21 full battery (A4) | +0.3436109224 | +0.3436109224 | 1.1e-16 |
| s.21 + PRS x year (A7) | +0.3449322991 | +0.3449322991 | 1.7e-16 |

Standard errors agree to four decimals and the absorbed count matches the exact
rank. Worst disagreement 7.6e-14, far below the 1e-4 suspension threshold.
**No estimator audit is triggered.** The vectorised `Cell` class used by the
sweeps also reproduces `hdfe()` to 1e-10 on coefficient and standard error.

## 0b. The manuscript against the results object

No UK-16-style mismatch. Reproduced independently here: `+0.0755`, `se 0.1913`,
`p 0.6935`, CI `[-0.300, +0.451]`; bootstrap se `0.1832` clean and `0.1750`
battery; percentile limits `-0.2533` and `-0.1433`; `0 of 999` draws at or
below `-0.87` on both specifications; `r = 0.6967`; band `0.87` to `3.88`;
ceilings `0.1696`, `0.0468`, `0.0372` and ratios 2.5x, 7.3x, 1.7x. The one
documented overstatement is the abstract's "true effect of conventional
magnitude": the simulation imposed `1.0` against a conventional estimate of
`1.759`, that is 57 per cent of the magnitude the word names.

A3's derived space also reproduces the paper's own hand-written Section R
processes as special cases: the homogeneous DGP at `1.0` under `bfp_x_year`
returns a full-battery mean of `-1.010` against the paper's `-0.98`, and the
baseline-fuel-poverty-loaded DGP at `1.0` returns `-1.314` against the paper's
`-1.31`. The v2 machinery is estimating the same object the paper estimated.

## 0c. The UK-15 analogue on the interval side

Batch A overturned UK-15 because its stated exclusion bound was tighter than
its achieved interval supported. Section 6.2 here states the interval "rules
out all but a sixth of the conventional magnitude". The achieved lower limit
is `-0.29956` pp, which is `0.17030` of `1.759`, one fifth-point-872, not one
sixth; a sixth would be `0.29317` pp. **The stated bound is tighter than the
achieved interval supports, by 2.2 per cent.** UK-15's defect class, far
smaller than UK-15's own 29 per cent, so a rounding correction rather than a
finding: write "all but 0.300 pp, a fifth of the conventional magnitude" and
the sentence is exact. The paper's larger exposure runs the other way, on the
band side. See A1.

## A1. Band exclusion. INADMISSIBLE, claim UNTESTED

**Control, claim FALSE (must return not-excluded in >= 80 per cent).** Passes,
1.000. Outcome built to register the floor at `-0.87` loaded on IMD returns a
mean coefficient of `-1.277`, a mean lower limit of `-1.694` and a mean of
930 of 999 bootstrap draws at or below the floor.

**Control, claim TRUE (must return excluded in >= 95 per cent). FAILS at
0.820.** Under a zero-effect outcome at the paper's own calibrated
`sigma = 1.0344`, the analytic limb is safe (mean lower limit `-0.410`) but the
bootstrap limb is not: a mean of 0.76 draws per replication reach the floor,
and 18.0 per cent of replications produce at least one. The `0 of 999` in
Section S is therefore not reliably reproducible in worlds where the claim is
true by construction, so the test cannot certify the exclusion.

Computed anyway, descriptive rather than adjudicated: `B_star = 0.2996` pp, the
largest magnitude among the four lower limits (clean analytic `-0.2996`, clean
bootstrap `-0.2533`, battery analytic `-0.1642`, battery bootstrap `-0.1433`).
Derived `s` from 8 T4.4 sub-tables runs 0.377 to 0.997;
`f_lo = 2,472,012 / 24,845,794 = 0.0995`, 86-point grid to 0.95. Over the
688-point space `min(floor) = 0.218` at `s = 0.377, f = 0.0995`; 0.58 per cent
of the space falls at or below `B_star`; **16.7 per cent falls below the quoted
floor of 0.87**. These would have overturned the attack. They are untested.

## A2. The precise null and its interval. INADMISSIBLE, claim UNTESTED

Space derived as registered. The raw column filter returns five treatment
columns; harmonised to the claim's unit (100 measures per 1,000 households)
`cum_eco_dec` coincides with `cum_eco_per1000` and `eco_flow` with
`eco_flow_per1000` to 1e-10, leaving **three** distinct treatments, which is
the cardinality the register states. 7 x 3 x 6 x 2 = **252 cells**.

**Control, claim FALSE (>= 5 per cent of cells at `b <= -0.87`, `p < 0.05`).**
Passes. A true homogeneous `-1.759` fires 65.8 per cent of cells, in 200 of
200 replications.

**Control, claim TRUE (`max|L| < 0.60` and under 5 per cent significant
negative). FAILS.** Under a true zero effect the sweep returns a mean deepest
lower limit of **2.309** (minimum over 200 replications 1.149) against a
registered threshold of 0.60. **0 of 200 replications meet the SURVIVES
condition.** The significant-negative limb passes at 2.4 per cent. The 252-cell
space contains cells whose intervals are wider than 0.60 by construction, so
a maximum over the space can never fall below it; the registered threshold is
unreachable and the attack cannot discriminate.

Descriptive, not adjudicated: the reported cell reproduces exactly; the deepest
lower limit over the real sweep is `-7.219` at
`{hh_census2021} / cum_eco_dec / 2021-2024 / hh-weighted` (`b = -4.999`,
`se = 1.133`); 32.5 per cent of cells return `b <= -0.87` with `p < 0.05`,
against 0.9 per cent under the true-zero control and 65.8 per cent under
true `-1.759`.

## A3. Only a zero-effect process. INADMISSIBLE, claim UNTESTED

80 DGPs as derived (5 loadings x 4 magnitudes x 4 confounders), 200
replications each, nuisance structure calibrated by least squares on the real
outcome per confounder (`sigma` 1.034, 0.676, 1.184, 0.572).

**Control, claim FALSE. FAILS.** The DGP the register nominates,
`beta_i = -1.759 x IMD_i / mean(IMD)` with the `imd_x_year` confounder, does
not fire the overturn condition: the full battery returns a mean of
**`-2.571`** (sd 0.203) and lands inside `[-0.300, +0.451]` in **0.000** of
replications. The battery does not destroy an IMD-loaded true effect; it
recovers more than the imposed mean, because the variance-weighted estimand
over-weights the high-IMD authorities the loading concentrates the effect on.
The DGP machinery cannot express a world in which the battery destroys a true
effect, so A3 is UNTESTED by its own rule.

The TRUE control passes: all 20 zero-magnitude DGPs return full-battery means
inside the observed interval (`-0.012` to `-0.006`). Descriptive, not
adjudicated: 0 of 40 true-effect DGPs reach 25 per cent inside the interval and
all four IMD-loaded DGPs at 1.759 return `|b|` of 2.57. On the registered
conditions alone the attack would have returned SURVIVES; it is UNTESTED
because the control licensing that reading did not fire.

## A4. "Infeasible as treatment effects". ADMISSIBLE. OVERTURNED

Ceiling rebuilt from two derived quantities instead of one chosen one.
`TENURE_SHARE` computed from HEE 2025 ed T4.3 ECO block over **2,536,586**
households of known tenure: owner **0.6987**, private rented **0.1424**,
social rented **0.1588**, renter **0.3013**. `DENOM_SHARE` computed from
Census TS054, England only: renter **0.3755**, PRS **0.2046**, owned
**0.6131**. 51-point multiple grid, 1.0x to 6.0x.

**Corrections applied after adjudication (items 8 and 9).** As first run this
section printed a known-tenure denominator of 5,073,272, exactly twice the
published 2,536,586, because `a4_a5_ceiling.py` summed T4.3 from column 2 to
the end and so included each row's own total and its valid percentage. The
error cancelled in the ratio and every tenure share above is unchanged to eight
decimals, but the printed denominator was wrong and is corrected here and in
the code. The TS054 denominators were computed over England and Wales; the
outcome panel is England only, and the file's 22 Welsh authorities are now
dropped (England 23,436,053 households against 24,783,164 for England and
Wales). The shares above are the corrected England-only values; the `m*`
column below is the corrected re-run. Neither correction moves a verdict.

**Controls.** `|b| = 0.5 x ceiling(1x)` returns `m* = 0.50 < 1.0`, feasible at
the population baseline, for every margin. `|b| = 20 x ceiling(1x)` returns
`m* = 20 > 5.0` for every margin. Both pass. The paper's own version could
not return "feasible" for any coefficient above 0.17 because its denominator
was fixed at 1x.

`m*` is the smallest treated-baseline multiple at which the ceiling covers the
coefficient. It is reported on the derived ceiling, as registered, and on the
ceiling the paper itself publishes, which removes every derivation choice.

| Margin | \|b\| | paper ceiling | derived ceiling (1x) | m* derived | m* paper | Table A5 |
|---|---|---|---|---|---|---|
| Landlord, pooled | 0.4188 | 0.1696 | 0.1360 | 3.08 | **2.47** | infeasible |
| Landlord, arrears | 0.0758 | 0.1229 | 0.0986 | **0.77** | 0.62 | not flagged |
| Accelerated s.21 | 0.3436 | 0.0468 | 0.0326 | 10.55 | 7.35 | infeasible |
| Mortgage | 0.0644 | 0.0372 | 0.0424 | **1.52** | **1.73** | infeasible |

(Derived-ceiling column on the England-only denominator. Before the item 9
correction it read 3.06, 0.76, 10.45 and 1.53 on England and Wales; every
move is under 1 per cent and no verdict changes. The `m* paper` column does
not use TS054 and is unchanged.)

The registered condition is explicit: the verdict is overturned as written if
any of the three margins labelled infeasible returns `m* <= 3.0`. The mortgage
margin returns **1.52**, half the 3.0x multiple Section T itself adopts to
withdraw the 245 per cent headline. **OVERTURNED.** Only s.21 survives.

**The overturn does not depend on the recomputation.** On the ceiling the
paper publishes, *two* of the three flagged margins fire rather than one: the
pooled landlord margin at **2.47** and mortgage at **1.73**. The paper prints
these ratios itself, as 2.5x and 1.7x in section 6.5, and Section T of the
same document adopts 3.0x as the plausible treated-baseline multiple. No
recomputation was ever needed: "infeasible as treatment effects" is
contradicted by two numbers already in the paper, read against a threshold the
paper itself sets. The derived correction moves the pooled landlord margin the
other way (2.47 to 3.06, across the threshold), because dividing by the
tenure-consistent denominator outweighs multiplying by the tenure share. A4 is
overturned on either ceiling, more decisively on the paper's own. The mortgage
figure is an upper bound: TS054 has no mortgaged-owner split, and a smaller
denominator would lower `m*` further.

**Repository sweep.** 27 surviving instances of the ceiling verdict and its
numbers across 6 prose and code files: `RESULTS.md`, `manuscript/MANUSCRIPT.md`,
`manuscript/response-to-reviewers.md`, `BLOCKERS.md`, `code/06_round2.py` and
`manuscript/red-team/round2-referee-2-econometrician.md`. A further 17 sit in
`attacks/`, this file and the register, which quote the withdrawn numbers in
order to document the withdrawal; they are counted separately rather than
inflating the total. Files and lines in `results/v2_results.json`.

## A5. The 49 to 245 per cent range. INADMISSIBLE, claim UNTESTED

**Control, claim FALSE.** Passes: landlord `se/10` returns a required fall of
30.3 per cent of the tenure-consistent baseline at 1x, detectable.

**Control, claim TRUE. FAILS.** Landlord `se x 10` must return required falls
above 1,000 per cent at every multiple; the minimum over the 1.0x to 6.0x grid
is **505.2 per cent** (609 per cent at 5x). The threshold is unreachable on the
grid the register itself defines, so the attack cannot discriminate.

Descriptive, not adjudicated. Recomputed on a single convention
(`required_fall = MDE / (0.0581 x TENURE_SHARE)` against
`population_rate / DENOM_SHARE x mult`):

| Margin | 1x | 3x | 5x | paper at 1x |
|---|---|---|---|---|
| Landlord, pooled | 303.1 | 101.0 | 60.6 | 244.6 |
| Landlord, arrears | 262.7 | 87.6 | 52.5 | 212.1 |
| Accelerated s.21 | 770.4 | 256.8 | 154.1 | 541.4 |
| Mortgage | 191.2 | 63.7 | 38.2 | 216.9 |

The consistent landlord range is **60.6 to 303.1**, against the abstract's 49
to 245; both endpoints fall outside the registered tolerances, and the arrears
margin is detectable below 100 per cent at 3x. These would have carried the
attack. They are untested.

## A6. Targeting, r = 0.70. INADMISSIBLE, claim UNTESTED

14 IMD or Scale summaries derived from File 10 (case-insensitive match, so the
two lowercase `scale` columns the register names are captured), 8 delivery
snapshots, rate and count, Pearson and Spearman: **448 cells**, 224 rate-based.
Orientation set mechanically by the sign of each measure's correlation with
average score; 7 of 14 flipped. Boundary harmonisation reuses the pipeline's
own `SUCCESSOR` map, read out of `code/02_clean.py`.

**Control, claim FALSE.** Passes: permuting the IMD table across authorities,
200 draws, every rate-based cell falls below 0.30 in 200 of 200 draws (mean
max `|r|` 0.097).

**Control, claim TRUE. FAILS.** Synthetic delivery built from the paper's own
quintile means (57.0, 76.5, 88.4, 119.0, 198.9) with noise at the observed
within-quintile residual scale returns `min |r| = 0.254` across rate-based
cells against a registered floor of 0.50. Robust to the measure-set reading:
0.254 on the seven named summaries, **0.399** with both scale measures dropped.
A world built to embody a strong gradient cannot clear the threshold.

Descriptive, not adjudicated: on real data `min |r| = 0.439` (Income scale,
Dec 2025, Spearman) and `max |r| = 0.788` (proportion of LSOAs in the most
deprived decile, Dec 2018, Pearson) across rate-based cells, with **no cell
below 0.30 and no sign reversal**. Count cells run 0.415 to 0.882. The paper's
own cell reproduces at 0.6967.

## A7. The tenure refutation. ADMISSIBLE. SURVIVES

Synthetic outcome `y = alpha_i + delta_t + kappa_t x PRS_i + eps`, `kappa_t`
shape from least squares on the real `accel_claims_per1000`, scaled so the
induced full-battery coefficient on the treatment matches `+0.3436`. Achieved
`+0.3440`, inside the registered 0.02 tolerance. `sigma = 0.3274`, 200
replications, seed 0.

**Admissibility gate (movement >= 0.10). Passes at 0.3436:** adding
`PRS x year` drives the tenure-generated coefficient from `+0.3440` to
`+0.0004`, complete absorption. **Control, claim TRUE. Passes:** on a
treatment-generated outcome the same control moves the coefficient by
**0.0004**, under the 0.02 threshold.

On real data the coefficient moves `+0.3436` to `+0.3449`, **0.0013**, below
the registered 0.01. The registered configuration is met: a control shown to
absorb a pure-tenure coefficient completely leaves the real one untouched.
**The refutation is warranted.** What the paper did not have, and now does, is
the demonstration that the control has power; without it the 0.001 movement
carried no evidential weight, which is what the register objected to.

Derived TS054 grid, each category by year (synthetic absorption / real
movement): private rented 0.344 / 0.0013; owned 11.10 / 0.0129; social rented
1.463 / 0.0220; lives rent free 0.829 / 0.0064; total households 0.480 /
0.0026; shared ownership 0.109 / 0.0071. Every regressor with power over the
synthetic coefficient leaves the real one within 0.022.

Qualification to carry into the paper: the calibration scale is
`lambda = -157.5`, so absorption is shown in a world where the tenure channel
loads about 157 times more strongly, with the opposite year profile, than
least squares on the real data returns.

---

## Deviations from the register

1. **A2 treatment count.** The literal filter returns five columns, not three.
   Harmonising to the claim's unit collapses them to three distinct regressors
   (duplicates verified to 1e-10), giving the registered 252 cells.
   Unharmonised, the coefficients are not on the scale the 0.87 and 0.60
   thresholds are stated in.
2. **A2 `max_cells |L|`.** Read as the deepest *negative* lower limit, which
   the register's own rationale requires; a positive lower limit excludes the
   floor more strongly, not less. Both recorded; on the real sweep they
   coincide.
3. **A2 controls over replications.** Adjudicated on the mean over 200
   replications, share-of-replications recorded alongside. Both readings give
   the same answer (0 of 200).
4. **A1 `s` cardinality.** The register expects seven T4.4 scheme matrices;
   the workbook parses **eight** (T4.4a to T4.4h). All eight used.
5. **A6 measure filter.** The literal case-sensitive `"Scale"` test misses
   `Income scale` and `Employment scale `, which the register names in prose.
   Matched case-insensitively, which adds candidates and is the adversarial
   direction.
6. **A6 snapshots.** `panel.year.unique()` returns nine values; ECO delivery
   exists for eight (2018 to 2025). The eight with data used, the count the
   register states.
7. **A4 mortgage denominator.** TS054's nine-category classification carries
   no mortgaged-owner split, so the owned share is used. Conservative for
   `m*`, and A4b shows the verdict does not turn on it.
8. **A7 verdict labels collide.** The register assigns OVERTURNED and SURVIVES
   to the same configuration. Recorded as SURVIVES for the claim under test.
9. **No control was adjusted.** Five attacks failed a control and are reported
   inadmissible rather than repaired.

## What a repaired register would need

- **A1**: separate the limbs; the bootstrap `0 of 999` is not reproducible in
  true-by-construction worlds, the analytic limb is.
- **A2**: a quantile of the cell distribution, or a space restricted to cells
  of comparable precision. A maximum over 252 heterogeneous cells has no
  reachable bound.
- **A3**: the IMD-loaded DGP is the wrong nomination; the register's premise
  that Section H's `+0.106` implies it is not borne out.
- **A5**: 1,000 per cent is unreachable on the 1.0x to 6.0x grid the same
  attack defines.
- **A6**: 0.50 exceeds what a genuine quintile gradient produces across this
  measure space; 0.35 would have discriminated.
