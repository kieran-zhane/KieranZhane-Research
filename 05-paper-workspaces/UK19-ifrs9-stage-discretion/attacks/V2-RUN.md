# UK-19 protocol v2 run record (ANALYST)

Run 2026-08-06 against attacks/ATTACK-REGISTER-V2.md. Shared venv python, SEED = 0,
deterministic, no installs, public data only. Scripts in code/v2/, machine-readable
output in results/v2_results.json. The ANALYST wrote none of the register and did not
amend any falsification condition.

Order was as instructed: for every attack both positive controls were built and run
before the attack touched real data, and no control was adjusted after it failed.

## Headline

| attack | claim-false control | claim-true control | admissible | verdict |
|---|---|---|---|---|
| A1 grid minimum | OVERTURNED, passes | OVERTURNED, FAILS | fallback invoked | SURVIVES, but the fallback is degenerate |
| A2 bank deletion | OVERTURNED, passes | SURVIVES, passes | YES | WEAKENED |
| A3 level-noise relation | OVERTURNED, passes | OVERTURNED, FAILS | NO | INADMISSIBLE, claim untested |
| A4a attenuation | SURVIVES, FAILS | SURVIVES, passes | NO | INADMISSIBLE, claim untested |
| A4b bootstrap of the AUC delta | WEAKENED, FAILS | SURVIVES, passes | NO | INADMISSIBLE, claim untested |
| A5 repricing | OVERTURNED, passes | OVERTURNED, FAILS | NO | INADMISSIBLE, claim untested |

One attack of five, A2, cleared both gates, and it returned WEAKENED. A1's claim-true
control failed, which the register anticipated with a pre-specified fallback; under that
fallback A1 has no power. The decisive evidence against the abstract's lower endpoint is
therefore not A1's registered statistic but the single pre-identified cells the
register's part-one audit named before any result was computed.

## Reproduction of the published pipeline

The v2 engine reproduces every published number it touches, so what is under test is
the paper as it stands.

| quantity | published | v2 |
|---|---|---|
| S3 style share | 0.5514 | 0.551391 |
| S4 style share | 0.475 | 0.474739 |
| T >= 16 cut | 0.3177 | 0.317738 |
| split-half r, per-half first stages | 0.612 | 0.6116 |
| cross-validated AUC delta from style | -0.0058 | -0.0058 |
| gross reallocation at 2025Q2 | EUR 357,549m, 23.2 per cent | EUR 357,549m, 23.16 per cent |

The first stage is refitted many thousands of times, so it runs on a precomputed
orthonormal basis for the published design's column space rather than rebuilding the
design each time. OLS residuals depend only on that column space, and median imputation
cannot change it while the control's missing indicator is in the design, which it always
is here. Checked on 40 random cells crossed with both specifications: max absolute
difference in the style share against the published routine is 1.2e-14.

## A1. Is 0.318 the least favourable cut

Derived grid, nothing typed by hand. D1, the first-stage registry read out of
code/04_attack.py and code/06_redteam_fixes.py, retains S3 and S4 as the two elements
whose control block is a superset of portfolio union quality. D2, the support of T_i on
the assembled panel, is {2, 4, 6, 8, 10, 11, 12, 13, 14, 15, 16, 18, 20, 22}, which
matches the register's independently derived set exactly. D3, tail fractions found by
regex over code/*.py, is {0, 0.001, 0.01}. D4 to D6 are deciles of bank-level medians of
the loan book, the core-lending weight and the amortised-cost scope ratio. The full
cross is 112,000 cells; admissibility (at least 50 banks with T_i at least 4 and at
least 500 observations) leaves 1,183 distinct sample cuts and 7,098 cells.

CLAIM-FALSE CONTROL: persistent component present only among banks reporting fewer than
16 quarters, calibrated to a full-panel S3 style share of 0.514. LAMBDA_MIN = 0.0000,
verdict OVERTURNED. PASSES.

CLAIM-TRUE CONTROL: iid persistent component across all banks, independent of T_i, book
size, core-lending share and scope purity, calibrated to a full-panel S3 style share of
0.514. LAMBDA_MIN = 0.0000, verdict OVERTURNED. FAILS.

The register anticipated this and pre-specified the fallback, so the primary threshold
of 0.230 is void and the reference becomes 200 claim-true draws.

OBSERVED: LAMBDA_MIN = 0.0066, winning cell S4, T_i >= 12, book above the median,
core-lending and scope purity above the first decile, tail 0.001, 51 banks, 1,086
observations, sigma_mu 0.20 pp, F = 1.14 on (50, 945).

FALLBACK REFERENCE: over 200 claim-true draws the LAMBDA_MIN distribution has
p5 = 0.0000, p25 = 0.0000, median 0.0121, max 0.1002.

VERDICT: SURVIVES, mechanically, because 0.0066 exceeds p25.

That verdict carries no information and must not be read as support. A quarter of the
draws in which the claim is TRUE by construction produce a grid minimum of exactly zero,
so nothing but a minimum of exactly zero could have returned OVERTURNED. The estimator
truncates sigma2_mu at zero and S4 charges 110 basis columns against roughly a thousand
observations, so some cell out of 7,098 always hits the floor. A minimum over a large
derived grid is not a usable test here, and the register's own fallback is what exposes
that.

### The part of A1 that does carry information

The register's part-one audit named four truncated directions before any result existed.
Each is a single pre-identified cell, so none carries the multiplicity that destroys the
grid minimum. Computed on the identical estimator (code/v2/05_named_cells.py):

| cut | spec | banks | obs | style share | sigma_mu | F |
|---|---|---:|---:|---:|---:|---:|
| T >= 16 (the paper's binding cut) | S3 | 93 | 1,984 | 0.3177 | 1.84 pp | 10.9 |
| T >= 18 | S3 | 89 | 1,920 | 0.2741 | 1.64 pp | 9.1 |
| T >= 20 | S3 | 80 | 1,758 | 0.2686 | 1.57 pp | 9.1 |
| T >= 22 | S3 | 79 | 1,738 | 0.2232 | 1.37 pp | 7.3 |
| T >= 16 | S4 | 93 | 1,984 | 0.1881 | 1.28 pp | 5.9 |
| T >= 22 | S4 | 79 | 1,738 | 0.1079 | 0.87 pp | 3.7 |
| book >= p50 (EUR 45.5bn) | S3 | 61 | 1,255 | 0.4326 | 2.43 pp | 16.7 |
| book >= p75 (EUR 129.7bn) | S3 | 30 | 634 | 0.0000 | 0.00 pp | 0.75 |
| scope purity >= p25 (0.9711) | S3 | 101 | 1,875 | 0.4045 | 2.11 pp | 13.6 |
| scope purity >= p25 | S4 | 101 | 1,875 | 0.2620 | 1.52 pp | 7.6 |
| T >= 16 and book >= p50 | S3 | 54 | 1,174 | 0.1411 | 1.07 pp | 4.6 |

Six single cells with 79 to 101 banks and 1,738 to 1,984 observations, samples as large
as or larger than the paper's own binding cut, fall below the abstract's 0.318. One of
them, S3 at T >= 22, gives 0.2232, below the register's primary OVERTURNED threshold of
0.230. The paper's own stated mechanism predicts this direction, and the paper reports
T >= 16 and stops there. The sentences "0.318 the lowest figure any reported cut
produces" and "the least favourable sample cut ... leaves 0.318" are true only of the
reported set.

## A2. Is the surviving component carried by a handful of institutions

CLAIM-FALSE CONTROL: four named banks carry the whole persistent effect, everyone else
zero. Six deletions drive the split-half correlation from 0.353 to -0.046 and the style
share to 0.0000. OVERTURNED. PASSES.

CLAIM-TRUE CONTROL: iid persistent component at the observed dispersion, truncated at
two standard deviations so no bank is extreme. Adversarial deletion of 10 per cent
leaves r at 0.591 and the style share at 0.160, both far above the thresholds.
SURVIVES. PASSES.

Both gates cleared, so A2 is admissible.

OBSERVED, greedy least-favourable deletion, thresholds are the paper's own published
nulls. Split-half correlation, n = 106, 5 per cent is 6 deletions and 10 per cent is 11:
0.6116 falls to 0.2265 after 6 and to 0.0814 after 11, crossing the 0.172 null at the
ninth deletion (0.1379). Style share, n = 126: 0.5514 falls to 0.3055 after 7 deletions
and 0.2220 after 13, never approaching the 0.012 null.

VERDICT: WEAKENED. The 0.172 threshold is crossed between 5 and 10 per cent of banks,
not within 5 per cent.

Reading. The style share is robust: no adversarial deletion of a tenth of the panel gets
it near chance. The out-of-time correlation is not, and the abstract leans on it: nine
adversarially chosen deletions of 106 banks take it below the paper's own null.

## A3. Is the discretion-free benchmark a scale artefact

Comparison set derived programmatically: 62 panel columns in [0, 1] on at least 99 per
cent of non-missing rows. Eight of them are exact linear combinations of the S3 controls
(the exposure weights, w_core, w_dilutive, ns_S_other), so their first-stage residuals
are numerically zero and log(sigma_eps/mean) does not exist. They are excluded; the gap
is not a judgement call, since their sd_eps/mean is below 1e-13 and the smallest
retained member is 0.0245. Fit on the remaining 54: b = -0.4621, residual standard
deviation 0.7150. The level-noise relation the attack posits is real.

CLAIM-FALSE CONTROL: the register's named example, the general-government exposure
weight, is one of the eight degenerate members and cannot serve. Rather than choose a
replacement, the control was run on every one of the 54 eligible members, each rescaled
to the stage-2 share's mean. Two of 54 return OVERTURNED, so the attack is capable of
returning OVERTURNED. PASSES, narrowly.

CLAIM-TRUE CONTROL: the stage-2 share with its within-bank noise divided by three, which
is genuinely far quieter than its level predicts. Studentised residual -0.362, well
inside the band, predicted lambda 0.663, so the attack returns OVERTURNED on a case
built to be claim-true. FAILS.

VERDICT: INADMISSIBLE. The claim is untested, which is not the same as true.

Why it fails is worth recording: the fit's residual standard deviation is 0.715 in logs,
so the plus or minus 1.96 band spans a factor of about four in relative noise. A measure
three times quieter than predicted still sits inside it. The test cannot resolve the
effect it was written to detect.

Descriptive, not adjudicated: the stage-2 share's observed sigma_eps/mean is 0.306
against 0.249 predicted at its own mean, a studentised residual of +0.287. It is, if
anything, marginally noisier than a ratio of its magnitude, not quieter. The relation
alone predicts a lambda of 0.654 at its mean and sigma_mu against an observed 0.554.
That is consistent with the paper's own Section 5.6 qualification and does not support a
stronger reading of the benchmark.

## A4. The predictive null and the discrimination cost

### Part a, attenuation

Reliability of the first-half style estimate: analytic rho = 0.9065 (T_bar 8.84,
sigma_mu 2.72 pp, sigma_eps 2.60 pp); empirical, first half split into quarters 1 to 5
and 7 to 11, r = 0.5127, Spearman-Brown rho = 0.6779. The register directs adjudication
on the larger rho, so 0.9065 and MDE_corrected = 0.26 / 0.9065 = 0.287 outcome standard
deviations.

CLAIM-FALSE CONTROL: a true effect of 0.30 outcome SD per SD of true style with the
regressor observed at the observed reliability. The test reaches 5 per cent significance
in 100 per cent of 200 draws, so the construction is not claim-false at all, and the
attack returns SURVIVES on it. FAILS.

CLAIM-TRUE CONTROL: zero true effect, regressor without error. Non-significant in 95.0
per cent of 200 draws, MDE_corrected 0.260. SURVIVES. PASSES.

VERDICT: INADMISSIBLE. The claim-false construction is parameterised by the very
reliability the attack estimates, so when reliability is high it cannot make the claim
false. Descriptively, on the empirical Spearman-Brown reliability the corrected MDE is
0.384, inside the register's WEAKENED band, so the abstract's "0.26 of the outcome's own
standard deviation" is sensitive to which reliability is used.

### Part b, uncertainty on the AUC delta

CLAIM-FALSE CONTROL: one pure noise feature added, true delta zero. Bootstrap interval
[-0.0078, +0.0068], width 0.0146. Contains zero, but the registered OVERTURNED condition
also demands width above 0.05, so the control returns WEAKENED. FAILS. Secondary reading
with two noise features, to rule out a feature-count artefact: width 0.0395, still below
0.05. FAILS on both readings.

CLAIM-TRUE CONTROL: a feature whose relation to the outcome is reversed out of fold,
calibrated to a delta near -0.10. Point -0.0774, interval [-0.1207, -0.0254], excludes
zero. SURVIVES. PASSES.

VERDICT: INADMISSIBLE.

Descriptive, not adjudicated: the observed delta of -0.0058 has a bank-clustered
bootstrap interval of [-0.0561, +0.0560], width 0.1121, with 56.8 per cent of draws
negative. The abstract's "costs 0.006 of area under the curve" is quoted with no
uncertainty and its sign is not resolved at nearly twenty times the effect. The attack
that would have established that formally is inadmissible because its width threshold
was set at 0.05 while a pure-noise feature produces 0.015.

## A5. The EUR 357.5bn repricing

Reproduction check: route (i) gives EUR 357,549m, 23.16 per cent of the fixed
EUR 1,544,083m stock, against the published 23.2. Within 0.5 points, so the attack
proceeds.

CLAIM-FALSE CONTROL: residual style zero for every bank in the winning cell. Route (ii)
gives 2.0 per cent. OVERTURNED. PASSES.

CLAIM-TRUE CONTROL: the same bank effect everywhere, so route (ii) should equal route
(i) up to Monte Carlo tolerance. Route (i) 20.6 per cent, route (ii) 4.6 per cent, a gap
of 15.96 points against the register's tolerance of 1.0. FAILS.

VERDICT: INADMISSIBLE. The winning A1 cell contains 51 banks, of which 49 are in the
2025Q2 pricing population of 105, so route (ii) drops more than half the banks from the
numerator while the denominator stays fixed. The registered comparison therefore
measures the population change, not the style input, and it does so even when the style
input is identical by construction.

Descriptive, not adjudicated: with the population held at all 105 banks, the full-panel
S4 style gives EUR 384,828m, 24.9 per cent, ABOVE the published 23.2. On the register's
own concern, that the pricing uses the middle of the interval, the more conservative
control set does not lower the figure. The observed route (ii) is 3.8 per cent against
the claim-true benchmark's 4.6 per cent on the same 49 banks.

## Deviations from the register

1. A3, first stage. The register directs "the identical S3 first stage" for every
   comparison ratio. Most of those ratios ARE S3 controls. The measure itself is dropped
   from its own control set, and eight ratios that remain exact linear combinations of
   the surviving controls are excluded because log(sigma_eps/mean) is undefined for them.
   Closest faithful version; the exclusion boundary is unambiguous (1e-13 against 0.0245).
2. A3, claim-false control. The register's named quantity, the general-government
   exposure weight, is one of those eight. Instead of choosing a substitute, the control
   was run on all 54 eligible members and the pass rule taken as "at least one returns
   OVERTURNED".
3. A3, studentisation. The stage-2 share is excluded from the fit, so its residual is a
   prediction error. Adjudicated on the prediction-studentised form; the plain form
   differs in the third decimal, so the choice cannot matter.
4. A1 and A5, size dimension. The register defines D4 as deciles of the BANK-LEVEL
   MEDIAN loan book, whereas the paper's own EUR 10bn cut is a row-level filter. The
   register's definition was used. On the paper's cut the two give 0.5153 (2,021
   observations) against the published 0.5146 (1,997 observations).
5. A1, fallback adjudication. The registered fallback says "OVERTURNED below p5,
   SURVIVES otherwise, WEAKENED between p5 and p25", which is internally inconsistent.
   Read as OVERTURNED below p5, WEAKENED in [p5, p25), SURVIVES at or above p25. The
   observed value is above p25 either way.
6. Engine. The published estimator functions are copied verbatim into
   code/v2/v2common.py and used for every verification check; the high-volume loops use
   the equivalent basis form described above, verified to 1.2e-14.
7. A4a, reliability. The analytic rho was computed with the ANOVA at both a 3-quarter
   and a 4-quarter minimum (0.9065 and 0.9058) and the larger taken, consistent with the
   register's instruction to adjudicate on the larger rho.

## Findings about the manuscript, independent of the attacks

M. The abstract and the conclusion both quote a split-half correlation of 0.257 for the
binding 93-bank cut. Section 5.7 states that the restricted-sample split-half figures
are the pooled-first-stage numbers that carry the documented look-ahead leak and were
never recomputed. Recomputed here under the corrected per-half estimator
(code/v2/08_repairs.py), the 93-bank cut gives 0.4637, not 0.257. The paper's guess that
the leaky figures are conservative is correct, and the abstract should carry 0.464 or
carry the caveat. Under S4 the same cut gives 0.3729, and S4 at T >= 22 gives 0.1496,
below the paper's own 0.172 null.

N. Table 2 prints a single split-half figure of 0.586 for the S4 row while Section 5.5
states that no single figure should be quoted for that row. The note under Table 2
partly cures this by naming both constructions, but the table cell still stands alone.

U1 and U2 are recorded as untestable by the register and nothing here changes that. The
seam test remains incapable of returning a break and should not be presented as
corroboration of the redefinition finding.

## What the ADJUDICATOR is being handed

One attack cleared both gates, A2, and it returned WEAKENED. A1 fell to its own
pre-specified fallback and has no power there. Three attacks are inadmissible and their
claims are untested. The strongest evidence in this run is descriptive rather than
adjudicated: on single cells named in the register before any result existed, the least
favourable style share is 0.223, not the 0.318 the abstract carries as the lower
endpoint of its interval.
