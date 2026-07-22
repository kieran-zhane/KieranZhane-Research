# UK27 / SUS-3 RESULTS - G2 results-real

Storm-overflow discharges, deprivation and the allocation of remedial action in
England.

Two designs have now been taken through the G2 rule on this open Environment
Agency Event Duration Monitoring data. Both named a statistic in advance,
computed it, and attacked it before any defence was written. Both headlines were
OVERTURNED. Part 1 below reports the redesign, which is the current work. Part 2
retains the first design in full, because its numbers are real, its overturn is
itself a result, and one finding inside it survived.

Every number is computed by the numbered pipeline in `code/` against the real EDM
annual returns and the open ancillary registers on disk. Machine-readable
outputs, which are the single source of truth:

  first design   `results/panel_build.json`, `results/panel_lsoa_build.json`,
                 `results/geodesy_check.json`, `results/headline.json`,
                 `results/attack.json`, `results/rq2_attack.json`,
                 `results/supporting.json`
  redesign       `results/regaction_build.json`, `results/headline_alloc.json`,
                 `results/attack_alloc.json`, `results/fragility_alloc.json`,
                 `results/verdict_alloc.json`, `results/supporting_alloc.json`

SEED=0 throughout, no wall-clock dependence, no network at analysis time.

Pipeline, redesign: `08_build_regaction.py` (regulatory-action panel),
`09_headline_alloc.py` (the named statistic), `10_attack_alloc.py` (the attack on
the two named confounds), `11_fragility_alloc.py` (the attack on the inference),
`12_verdict_alloc.py` (the whole table at the correct clustering level, and the
verdict), `13_supporting_alloc.py`. Helper: `fe.py`, carrying an analytic
self-test.

---

# Part 1. The redesign: who gets the fix

## Why the question changed

The first design asked where the spills fall and was overturned, because the
count of sewerage assets within a radius of a person is a settlement-density
variable and rural England is systematically less deprived on IMD. Every
confound there had to be removed by standardisation after the fact, and when it
was, nothing was left.

The redesign moves the outcome from where the spills are to who gets the fix, and
holds the confounds fixed by construction rather than adjusting for them. The EDM
annual return carries administrative fields that the first design discarded: the
regulator's own flag for which overflows breach the high spill frequency
threshold, and the operator's own statement of what investigation and improvement
activity it carried out. That pairing gives a risk set defined by the regulator
and an outcome that is an allocation decision by the operator. Because the
comparison is now between assets rather than between places, rurality, operator
geography, catchment and rainfall cannot enter except through how much the asset
spills, and spill severity is held fixed as an exact stratum.

The Storm Overflows Discharge Reduction Plan is a multi-billion-pound programme
whose stated basis is targeting intervention where it is most needed. Whether
that allocation is socially patterned, conditional on need, is an open question
and no crowding was found on it: the Environment Agency publishes aggregate trend
and a data portal, and the published prioritisation rules are about bathing
waters and priority nature sites, not deprivation.

## The G2 rule, executed

The statistic was written into the `09_headline_alloc.py` docstring before it was
computed:

> SII_2025, the within-stratum slope index of inequality in remedial action on
> high-spilling storm overflows in England in 2025. Unit: the individual
> EDM-monitored overflow. Risk set: the overflows the EA's own return marks as
> breaching the high spill frequency threshold on the long-term average. Outcome:
> 1 if the operator reports any improvement activity for the 2025 reporting
> period. Deprivation: R, the fractional rank across the risk set of the
> population-weighted mean IMD 2019 score of the LSOAs whose population-weighted
> centroid lies within 5 km of the outlet, R = 1 most deprived. Strata, held fixed
> by construction: water company x urban/rural x counted-spill band, the bands
> fixed a priori at 0-9, 10-19, 20-39, 40-59, 60+. Estimator: the within
> fixed-effects slope of the outcome on R, in percentage points.

Both confounds and the verdict rule were written into the `10_attack_alloc.py`
docstring before either script was run.

## Finding R1 (headline, as named)

SII_2025 = -5.654 percentage points on 8,498 assets, base rate 30.02 per cent.
An overflow at the most deprived extreme of the deprivation distribution is about
5.7 percentage points less likely to be under improvement than one at the least
deprived extreme, comparing assets of the same operator, the same settlement type
and the same spill severity. The 101 strata reduce to 80 with any outcome
variation, containing 8,068 of the 8,498 assets.

The interval depends entirely on the clustering level, and that turns out to be
the whole story:

| bootstrap clustered on | units | SII (pp) | 95 per cent interval | excludes zero |
|---|---:|---:|---|---|
| WFD waterbody catchment | 2,338 | -5.654 | [-10.634, -0.879] | yes |
| catchment within company | 2,350 | -5.654 | [-11.253, -0.962] | yes |
| local authority district | 300 | -5.654 | [-11.558, +0.273] | no |

Row provenance, since the replicate counts differ: the catchment row is
`headline_alloc.json` at 2,000 replicates, the catchment-within-company row is
`fragility_alloc.json` F2 at 1,000, and the district row is `verdict_alloc.json`
at 2,000. The F2 district run at 1,000 replicates gives [-11.538, +0.607], which
also covers zero, so the conclusion does not turn on the replicate count.

For reference only, and not the headline, the same slope with no strata at all is
-9.801 [-14.658, -4.721]: about 42 per cent of the raw asset-level gradient is
operator, settlement type and severity.

Improvement rate by deprivation quintile of the 5 km surroundings, Q5 most
deprived, with the deviation from the asset's own stratum mean:

| | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---:|---:|---:|---:|---:|
| mean IMD of surroundings | 9.9 | 14.6 | 19.4 | 25.3 | 34.2 |
| improvement rate, per cent | 29.65 | 36.41 | 32.37 | 27.66 | 24.00 |
| deviation from stratum mean, pp | -0.16 | +2.48 | -0.25 | -0.03 | -2.04 |
| mean counted spills 2025 | 31.3 | 32.3 | 33.1 | 31.9 | 30.8 |
| assets | 1,700 | 1,700 | 1,699 | 1,699 | 1,700 |

The raw Q5 minus Q1 gap is -5.65 pp; within stratum it is -1.88 pp. Note already
that the pattern is not monotone: Q2, not Q1, has the highest rate.

## Finding R2 (the attack) - OVERTURNED

Confound 1, need. A company plans work against how bad the asset is, and five
coarse spill bands are a blunt instrument. Confound 2, statutory driver
geography. Improvement is not allocated freely: the Storm Overflows Discharge
Reduction Plan requires improvement at every overflow near a designated bathing
water and at 75 per cent of those at high priority nature sites first, and
designated bathing and shellfish waters are coastal amenity sites that are not
neutral with respect to deprivation.

Both were run in `10_attack_alloc.py` at the catchment clustering originally
specified, and by the pre-registered rule the headline SURVIVED: the joint
specification gave -6.258 [-12.562, -0.318], a ratio to the headline of 1.107,
same sign, interval excluding zero.

That verdict did not hold up, and it was the inference rather than the point
estimate that broke it. `11_fragility_alloc.py` ran three tests that the step-10
rule was not built to catch.

A permutation test. Permuting the deprivation rank freely within strata gives a
null standard deviation of 1.557 pp and p = 0.0002. But that null destroys the
spatial correlation of deprivation. Permuting whole catchments, which preserves
it, gives a null standard deviation of 3.477 pp, a null 95 per cent range of
[-6.347, +6.814], and p = 0.1020. The observed -5.654 sits inside the null range.

The clustering level. The first design clustered on local authority district
precisely because deprivation is strongly spatially autocorrelated and a finer
cluster understates the standard error. Deprivation does not vary independently
across the catchments inside a district. Clustering on catchment was the wrong
choice, and it was wrong against this programme's own precedent.

The shape. Within-stratum deviation by deprivation decile runs +0.19, -0.51,
+2.18, +2.79, +0.63, -1.12, +0.42, -0.47, +0.03, -4.11 pp, with seven sign
changes and a Spearman correlation with the decile index of only -0.430.
Linear-in-rank explains 0.098 per cent of the within-stratum variance against
0.230 per cent for unrestricted decile dummies. The slope index is a poor summary
of a pattern that is essentially flat with one low cell at the top.

`12_verdict_alloc.py` therefore re-ran the entire table at local authority
district clustering. The point estimates are unchanged by construction; only the
intervals move, and they move against the headline.

| specification | n | SII (pp) | 95 per cent interval | MDE | excludes zero |
|---|---:|---:|---|---:|---|
| HEADLINE wasc x urban/rural x spill band | 8,498 | -5.654 | [-11.558, +0.273] | 8.52 | no |
| N1 spill deciles | 8,498 | -5.980 | [-11.808, +0.017] | 8.32 | no |
| N2 plus long-term-average deciles | 8,498 | -4.859 | [-11.008, +0.771] | 8.14 | no |
| N3 plus continuous need controls | 8,498 | -4.023 | [-9.331, +1.809] | 7.98 | no |
| N4 plus asset type | 8,498 | -4.896 | [-10.947, +1.240] | 8.36 | no |
| N5 narrow band, 20-59 spills only | 3,932 | -6.578 | [-13.748, +0.903] | 10.74 | no |
| N6 plus operator's own stated reason | 8,498 | -4.564 | [-10.249, +1.228] | 8.03 | no |
| S1 plus bathing x shellfish designation | 8,498 | -6.426 | [-11.673, -0.743] | 7.85 | yes |
| S2 undesignated overflows only | 7,566 | -6.274 | [-11.791, -0.173] | 8.48 | yes |
| S3 outcome = statutory improvement | 8,498 | -1.806 | [-6.218, +2.659] | 6.24 | no |
| S3 outcome = operational improvement | 8,498 | -4.463 | [-8.657, +0.012] | 6.43 | no |
| S4 plus WFD catchment strata | 5,185 | -12.710 | [-28.404, +11.444] | 29.56 | no |
| JOINT need plus designation | 8,498 | -6.258 | [-12.319, +0.183] | 9.03 | no |
| FULL joint plus catchment strata | 5,185 | +22.743 | [-7.851, +83.288] | 64.06 | no |

The pre-specified robustness grid, at the same clustering:

| cut | n | SII (pp) | 95 per cent interval | excludes zero |
|---|---:|---:|---|---|
| outcome = any investigation activity | 8,498 | -0.619 | [-5.941, +3.917] | no |
| deprivation = Income domain | 8,498 | -2.888 | [-8.488, +2.921] | no |
| deprivation = Health domain | 8,498 | -4.096 | [-10.903, +3.343] | no |
| deprivation = Living Environment domain | 8,498 | -7.735 | [-13.028, -2.505] | yes |
| deprivation = host LSOA IMD | 8,496 | -3.469 | [-7.821, +1.304] | no |
| radius 2 km | 8,498 | -6.202 | [-11.241, -1.138] | yes |
| radius 10 km | 8,498 | -8.149 | [-15.602, -1.573] | yes |
| risk set = single-year trigger | 3,470 | -6.295 | [-12.988, +1.486] | no |
| 2024 return | 3,734 | -5.365 | [-12.527, +1.355] | no |
| weighted by population within 5 km | 8,498 | -16.809 | [-25.132, -7.995] | yes |

Six of 21 specifications exclude zero. The headline itself does not, which is the
pre-registered OVERTURNED condition from step 09. By the standing rule, the least
favourable cut is the one that would go in the abstract, and that is the Income
domain measure at -2.888 [-8.488, +2.921], which is the cleanest measure of
material deprivation available and covers zero comfortably.

Leave-one-operator-out adds a fourth reason. Across the ten fits the estimate
ranges from -7.325 to -1.721 pp, and dropping Severn Trent Water alone, which is
1,335 assets with a 53.9 per cent improvement rate, takes it to -1.721 [-7.627,
+3.699] even at the generous catchment clustering.

The null is bounded, not merely unpowered. The minimum detectable SII at 80 per
cent power and a two-sided 5 per cent test is 8.52 percentage points against a
base rate of 30.02 per cent, and the stratification leaves 63.5 per cent of the
variance of the deprivation rank intact, so the design retains real identifying
variation. What can be said is that a within-operator, need-matched gradient
larger than about 8.5 percentage points across the full deprivation range is
ruled out, and that nothing smaller can be distinguished from zero in one year of
this data.

Recorded for completeness and carrying no inferential status: the step-11 shape
work showed whatever signal exists sits in the most deprived tenth, and that
contrast, selected after seeing the data, is -5.478 [-9.703, -1.106] pp. One of
ten contrasts was chosen, the nominal interval is anti-conservative, and no claim
is made from it. It is reported so the next design knows where to look.

## Finding R3 - the sewage census is not less complete where deprivation is higher

This is the one clean, well-powered result of the redesign, and it stands on its
own. If monitoring were worse in deprived areas then every spill statistic in
this literature, including the Environment Agency's own, would be biased downward
exactly where it matters. It is not.

On all 14,182 geolocated 2025 overflows with a monitor reading, within the same
water company x urban/rural x spill band strata:

| outcome | base | SII (pp) | 95 per cent interval | MDE |
|---|---:|---:|---|---:|
| monitor operational for under 90 per cent of the period | 7.13 per cent | +1.407 | [-0.903, +3.521] | 3.10 |
| per cent of the period operational | 97.28 per cent | -0.289 | [-1.087, +0.474] | 1.11 |

Both are null and both are tightly bounded. Monitor availability differs across
the full deprivation range by less than 1.1 percentage points at the limit of
detection, and the point estimate on the sub-90-per-cent failure flag is if
anything positive, which would mean marginally worse monitoring in deprived
areas, at a magnitude far too small to matter and not distinguishable from zero.
This replicates and sharpens Finding 9 of the first design, which reached the
same conclusion from decile means without stratification or an MDE.

## Finding R4 - the improvement field measures reporting practice as much as effort

This is why the redesign had so little to work with, and it is a caveat every
future user of these columns needs.

| company | risk set 2025 | improvement 2025 | improvement 2024 | investigation 2025 | mean IMD 5 km | mean spills |
|---|---:|---:|---:|---:|---:|---:|
| Severn Trent Water | 1,335 | 53.93% | 66.02% | 99.93% | 19.5 | 24.5 |
| Wessex Water | 769 | 52.15% | 30.74% | 60.21% | 15.8 | 29.3 |
| United Utilities | 1,517 | 36.72% | 81.29% | 42.25% | 24.6 | 38.4 |
| South West Water | 870 | 31.26% | 47.56% | 68.74% | 19.9 | 50.5 |
| Northumbrian Water | 892 | 29.15% | 40.00% | 84.75% | 25.3 | 28.0 |
| Anglian Water | 757 | 20.61% | 11.01% | 96.70% | 16.9 | 19.0 |
| Southern Water | 500 | 14.20% | 10.56% | 98.60% | 16.7 | 28.5 |
| Yorkshire Water | 1,428 | 7.98% | 27.15% | 99.86% | 23.1 | 33.9 |
| Dwr Cymru Welsh Water | 86 | 0.00% | 0.00% | 1.16% | 17.6 | 31.3 |
| Thames Water | 344 | 0.00% | 34.67% | 61.34% | 14.1 | 25.3 |

Rates span 0.0 to 53.9 per cent, and two operators report zero improvement
activity across 430 high-spill assets. The year-on-year movements within a single
company are the decisive evidence: United Utilities 81.3 to 36.7 per cent,
Thames Water 34.7 to 0.0, Yorkshire Water 27.2 to 8.0, Wessex Water 30.7 to 52.2.
Remedial effort on a fixed asset base does not change by 45 percentage points in
a year. Reporting convention does. Only 13.9 per cent of the variance in the
outcome is between operators and 17.8 per cent between the headline strata, so
the field is not simply a company fixed effect either; it is noisy at the asset
level in a way that is not obviously informative.

The field is not pure noise, though. It tracks need in the expected direction:
improvement rate rises monotonically with the spill band, 23.70, 26.71, 30.17,
34.36 and 38.75 per cent across the five bands. So the outcome responds to
severity and does not respond detectably to deprivation. That contrast is the
substantive content of the null.

## Finding R5 - what the risk set is

The Environment Agency's long-term-average high spill trigger selects 8,514 of
the 14,246 geolocated 2025 overflows, 59.7 per cent, of which 8,498 carry
complete covariates. Mean counted spills are 31.9 against 20.5 for all overflows,
so the trigger is doing real work. Mean IMD of the 5 km surroundings is 20.68 in
the risk set against 21.30 across all overflows, so the risk set is very slightly
less deprived than the full census, not more. Deprivation of the surroundings
spans an IMD score of 10.18 at the tenth percentile to 33.24 at the ninetieth.

Composition, and note that the rural and urban improvement rates run the opposite
way to the deprivation story, which is what the urban/rural stratum exists to
absorb:

| | assets | improvement rate | mean IMD 5 km | mean spills |
|---|---:|---:|---:|---:|
| rural | 4,167 | 32.69% | 16.6 | 35.4 |
| urban | 4,330 | 27.46% | 24.6 | 28.5 |

---

# Part 2. The first design: spill exposure and deprivation

Retained in full. The panel is 71,834 overflow-years across 2021-2025,
reconciling exactly with Stage-0 on every year for both row count and geolocated
count. Analysis frame: 32,844 English LSOAs, 54,728,204 people, 317 local
authority districts, 14,246 geolocated overflows in 2025 and 14,251 in 2024.

The statistic named in advance, written into `04_headline.py` before it was
computed: CI(2025), the population-weighted concentration index of storm-overflow
spill exposure with respect to deprivation, where a person's exposure is the
total counted spills discharged during 2025 by EDM-monitored overflows whose
outlet lies within 5 km of their LSOA population-weighted centroid.

## Finding 1 - the raw social gradient is large

CI(2025) = -0.1715, cluster-bootstrap standard error 0.0210 over 317 local
authority districts, 95 per cent interval [-0.2089, -0.1276], z = -8.18, 2,000
replicates. The readable companion, the ratio of population-weighted mean
exposure in the most deprived tenth of the population to the least deprived
tenth, is D1/D10 = 2.790 with 95 per cent interval [2.177, 3.530].

Population-weighted means by IMD decile (1 = most deprived):

| measure, 2025 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| counted spills within 5 km | 690.4 | 474.6 | 397.4 | 336.4 | 309.6 | 285.2 | 295.4 | 288.1 | 271.7 | 247.4 |
| spill hours within 5 km | 2403.5 | 1691.9 | 1503.0 | 1354.0 | 1311.3 | 1294.7 | 1379.0 | 1374.5 | 1326.7 | 1243.5 |
| routine (20+/yr) overflows within 5 km | 12.57 | 8.73 | 7.31 | 6.17 | 5.73 | 5.29 | 5.43 | 5.32 | 5.04 | 4.61 |
| overflows within 5 km | 43.18 | 32.04 | 26.82 | 23.08 | 20.54 | 18.37 | 18.56 | 17.61 | 16.62 | 14.86 |
| metres to nearest overflow | 1111 | 1297 | 1448 | 1545 | 1616 | 1575 | 1595 | 1629 | 1675 | 1787 |
| metres to nearest routine spiller | 2041 | 2588 | 2976 | 3221 | 3434 | 3419 | 3428 | 3390 | 3526 | 3925 |

At 2 km the index is -0.1670, at 10 km -0.1571, on spill hours -0.0927, on the
count of routine spillers -0.1681, on the raw count of overflows -0.1845, and in
2024 -0.1396. With equal LSOA weights it is -0.1675.

## Finding 2 (the attack) - OVERTURNED

Confound 1, rurality and settlement density. Confound 2, hydrology and operator
geography. Conditioning is by indirect standardisation, refitted inside every
bootstrap replicate:

| specification | CI | 95 per cent interval | share of raw retained |
|---|---:|---|---:|
| raw headline | -0.1715 | [-0.2089, -0.1276] | 1.00 |
| A2 rural-urban class | -0.1177 | [-0.1542, -0.0803] | 0.69 |
| A3 rural-urban class and log population density | -0.1355 | [-0.1696, -0.0996] | 0.79 |
| A4 urban LSOAs only (n = 27,246, pop 45.4m) | -0.1544 | [-0.1906, -0.1106] | 0.90 |
| B1 rainfall and heavy-rain days | -0.1161 | [-0.1444, -0.0803] | 0.68 |
| B2 water company | -0.0824 | [-0.1059, -0.0475] | 0.48 |
| B3 rainfall and water company | -0.0862 | [-0.1081, -0.0518] | 0.50 |
| B4 within WFD waterbody catchment (1,182 catchments, 30,606 LSOAs) | -0.0224 | [-0.0280, -0.0106] | 0.13 |
| JOINT: rural-urban, density, rainfall, water company | -0.0166 | [-0.0367, +0.0024] | 0.10 |
| FULL: joint plus catchment fixed effects | -0.0084 | [-0.0167, +0.0016] | 0.05 |

The jointly standardised index retains 9.7 per cent of the raw value and its
interval covers zero, which is the pre-registered OVERTURNED condition on two
counts. The same standardisation applied to every alternative exposure measure:

| exposure measure | raw CI | jointly standardised CI | 95 per cent interval | ratio |
|---|---:|---:|---|---:|
| spills within 2 km, 2025 | -0.1670 | -0.0268 | [-0.0628, +0.0079] | 0.16 |
| spills within 10 km, 2025 | -0.1571 | -0.0104 | [-0.0266, +0.0052] | 0.07 |
| spill hours within 5 km, 2025 | -0.0927 | +0.0107 | [-0.0146, +0.0379] | 0.12 |
| routine spillers within 5 km, 2025 | -0.1681 | -0.0140 | [-0.0345, +0.0057] | 0.08 |
| overflows within 5 km, 2025 | -0.1845 | -0.0341 | [-0.0515, -0.0137] | 0.19 |
| spills within 5 km, 2024 | -0.1396 | -0.0049 | [-0.0234, +0.0122] | 0.04 |

The minimum detectable index at 80 per cent power is 0.0282 for the joint
specification and 0.0135 for the full specification, against a raw index of
0.1715. The mechanism is visible directly: mean counted spills per overflow in
2025 is 17.8 in the most deprived decile and 17.8 in the least deprived, peaking
at 22.6 in decile 6. Individual overflows near deprived populations do not spill
more. The entire population-level gradient is the number of overflow assets
inside the radius, 43.2 within 5 km in decile 1 against 14.9 in decile 10.

## Finding 3 - the 2024 to 2025 reduction was regressive (WEAKENED, survives)

Total counted spills fell from 450,398 in 2024 to 291,492 in 2025, a change of
-35.3 per cent, with mean monitor uptime 95.7 and 97.1 per cent. Population
weighted mean exposure within 5 km fell 526.5 to 359.7, a change of -31.7 per
cent. It did not fall evenly.

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| exposure 2024 | 917.9 | 669.7 | 573.6 | 498.3 | 462.5 | 432.5 | 447.4 | 445.1 | 420.9 | 396.2 |
| exposure 2025 | 690.4 | 474.6 | 397.4 | 336.4 | 309.6 | 285.2 | 295.4 | 288.1 | 271.7 | 247.4 |
| per cent change | -24.8 | -29.1 | -30.7 | -32.5 | -33.0 | -34.1 | -34.0 | -35.3 | -35.5 | -37.5 |
| matched-overflow per cent change | -22.1 | -25.6 | -29.1 | -29.5 | -33.9 | -37.6 | -39.3 | -41.8 | -39.3 | -42.0 |
| matched overflows in cell | 1,244 | 1,103 | 1,125 | 1,477 | 1,696 | 1,852 | 1,832 | 1,603 | 1,336 | 902 |

CI(2025) - CI(2024) = -0.0320, 95 per cent interval [-0.0421, -0.0208]. Because
this was the finding left standing it was put through the same attack in
`07_rq2_attack.py`:

| test | statistic | 95 per cent interval | MDE |
|---|---:|---|---:|
| raw CI difference 2025 minus 2024 | -0.0320 | [-0.0421, -0.0208] | 0.0152 |
| R1 standardised on rurality, density, rainfall, company | -0.0095 | [-0.0165, -0.0028] | 0.0097 |
| R2 the same within WFD catchment | -0.0062 | [-0.0096, -0.0025] | 0.0053 |
| R4 matched-overflow slope on host decile, unconditional | -0.0208 | [-0.0247, -0.0168] | 0.0057 |
| R4 the same, plus company fixed effects | -0.0082 | [-0.0114, -0.0048] | 0.0048 |
| R4 the same, plus company and rural-urban fixed effects | -0.0058 | [-0.0091, -0.0025] | 0.0048 |

Verdict WEAKENED, not overturned: 29.7 per cent of the raw difference survives,
the sign is unchanged and the interval still excludes zero. In the matched
overflow specification with company and rural-urban fixed effects, the slope of
-0.00582 per decile implies about 5.2 percentage points less improvement across
the full deprivation range, down from 18.7 points unconditional (n = 10,222
overflows with at least five spills in 2024, weighted by 2024 spills, clustered
on WFD catchment).

## Findings 4 to 11 in brief

Finding 4. Of the six alternative exposure measures put through the joint
standardisation, exactly one keeps an interval excluding zero: the count of
overflows within 5 km, at -0.0341 [-0.0515, -0.0137]. More deprived populations
still live near more storm overflow assets, but not near more spilling.

Finding 5. The raw index on spill hours is -0.0927 [-0.1330, -0.0441] in 2025 and
-0.0390 [-0.0747, +0.0030] in 2024, the latter not distinguishable from zero even
before conditioning. Count and duration are not interchangeable exposure metrics.

Finding 6. 94.1 per cent of the most deprived decile's population lives within
5 km of an overflow that discharged 20 or more times in 2025, against 69.9 per
cent of the least deprived; the decile series is 0.941, 0.872, 0.818, 0.795,
0.770, 0.757, 0.760, 0.769, 0.753, 0.699. The routine-spiller index standardises
to -0.0140 [-0.0345, +0.0057], the same overturn.

Finding 7. On 464 English bathing waters, Poor sites sit under more spill
pressure than Excellent (274.6 against 214.6 spills within 5 km; 1854.4 against
1181.1 hours) but beside less deprived populations (mean local IMD 20.60 against
22.25). With 32 Poor sites the cell is thin and no inferential claim is made.

Finding 8. The Pearson correlation between an overflow's 2025 counted spills and
the IMD decile of its containing LSOA is +0.0291 (Spearman +0.0541) on 14,180
overflows, against the Stage-0 figure of +0.035. Mean spills per overflow by host
decile: 17.8, 16.3, 19.0, 22.3, 22.0, 22.6, 21.0, 20.7, 21.4, 17.8.

Finding 9. Mean per cent of the reporting period operational by host decile in
2025: 96.74, 96.30, 96.97, 97.11, 97.22, 97.54, 97.29, 97.45, 97.30, 97.07. In
2024: 94.59, 93.86, 95.77, 95.81, 96.16, 96.35, 96.27, 96.09, 95.69, 95.84. See
Finding R3 for the properly stratified and bounded version.

Finding 10. Point-in-polygon places 14,212 of 15,273 distinct outlet locations
inside an English or Welsh LSOA (93.05 per cent); 85.5 per cent of the rest lie
within 250 m of a boundary vertex. For those inside a polygon, the Stage-0
nearest-centroid rule picks the same LSOA only 62.0 per cent of the time. Median
outlet-to-centroid distance is 553 m.

Finding 11. Water-company performance 2025, spills and change on 2024: South West
46,164 (-17.8%), United Utilities 60,843 (-21.8%), Yorkshire 51,393 (-24.6%),
Dwr Cymru 2,843 (-44.3%), Wessex 24,147 (-45.0%), Northumbrian 26,895 (-34.1%),
Southern 15,554 (-47.0%), Thames 9,118 (-60.5%), Severn Trent 36,471 (-41.3%),
Anglian 16,779 (-61.8%).

---

# Provenance and caveats

Data. Environment Agency Event Duration Monitoring, Storm Overflows, Annual
Returns, 2020 to 2025, Open Government Licence v3.0, with full source URL,
retrieval date, bytes, sha256 and licence in `data/raw/MANIFEST.md` and
`DATA-MANIFEST.md`. Ancillary, all OGL v3: English Indices of Deprivation 2019
File 5 (32,844 English LSOAs); ONS LSOA 2011 population-weighted centroids and
BGC boundaries; ONS Rural-Urban Classification 2011; DEFRA bathing-water
register; EA rainfall via the Hydrology API. Public data only; nothing behind a
registration wall was used.

Redesign sample construction. The 2025 return has 14,303 rows, of which 14,246
carry a parseable Outlet Discharge NGR and 14,245 match a host LSOA. The risk set
is the 8,514 whose long-term-average high spill frequency reason is anything
other than "High spill threshold not met"; 8,498 carry complete covariates and
enter the analysis. The 2024 return has 14,285 rows, 14,251 geolocated, risk set
3,740 of which 3,734 are analysed. The improvement and investigation fields are
populated on every row of both returns, so there is no outcome missingness to
manage; 119 outlets in 2025 and 117 in 2024 have no LSOA population-weighted
centroid within 5 km and fall back to the nearest LSOA, which is 0.8 per cent.

What the redesign's estimand is and is not. The outcome is what the operator
reports, not what the operator did. Finding R4 establishes that these are not the
same thing, and that is the single largest measurement caveat in Part 1. The
design also cannot see work planned outside the reporting period, capital schemes
recorded against a treatment works rather than an overflow, or improvement
delivered before 2024. It is associational: nothing is identified off a
discontinuity or a shock. Deprivation of the 5 km surroundings is a proxy for the
affected population and inherits the straight-line caveat below.

What the exposure measure is and is not (Part 2). Straight-line distance from an
LSOA population-weighted centroid to an outlet is a proxy for hydrological
connectivity, not a measurement of it. A person 4 km downstream and a person 4 km
upstream receive the same score. River-network routing would be the right
instrument and is not open at the resolution needed. It cuts both ways: it adds
noise, which biases the index toward zero, and it lets a dense ring of irrelevant
outlets inflate an urban score, which is the direction the attack found.

Rainfall. HadUK-Grid 1 km is behind a CEDA registration wall and was not used; a
registration wall is a user-side blocker, not something to defeat. The substitute
is the EA gauge network via the Hydrology API: 698,955 daily QC'd totals from 995
gauges, 1,867 station-years with at least 330 days, interpolated to LSOA centroids
by inverse-distance weighting on the five nearest gauges, median LSOA-to-gauge
distance 4.6 km. The redesign does not use rainfall at all, because spill severity
is stratified on directly.

Geodesy. The shared venv has no pyproj or geopandas, so the OSGB36 inverse
transverse Mercator and the OSGB36-to-WGS84 Helmert transform are implemented in
`code/osgb.py` and validated against the ONS population-weighted-centroid service
on 2,000 real points: median error 2.049 m, 95th percentile 2.149 m, maximum
2.217 m. Point-in-polygon and polygon area are in `code/geom.py` by even-odd ray
casting over the ONS BGC boundaries.

Self-tests. `python code/ci.py` checks the concentration index analytically:
constant exposure returns 0.000000, exposure linear in fractional rank +0.333333,
its mirror -0.333333, and random population weights leave the rank-linear case at
+0.333333. `python code/fe.py` checks the fixed-effects slope: it recovers a
planted within-stratum slope of -0.20 exactly, recovers it again when stratum
means are deliberately confounded with the regressor while the naive slope is
driven to +0.028, and the fractional rank is uniform on (0,1) with ties averaged
to 0.5 on a constant vector.

Uncertainty. Part 2 intervals are percentile cluster bootstraps over the 317
English local authority districts. Part 1 reports both catchment and district
clustering explicitly, and the verdict is taken at district level, which is the
conservative and precedent-consistent choice; the choice is load-bearing and is
reported as such rather than buried. 2,000 replicates for headline quantities,
1,000 for the specification grids, 5,000 permutations for the exact tests.

Determinism. The full redesign pipeline, steps 08 to 13, was re-run end to end
after the write-up and produced byte-identical JSON on all six output files, so
every interval and verdict quoted here reproduces exactly from SEED=0.

Thin cells and dropped strata. In the redesign, 101 strata reduce to 80 with any
outcome variation, holding 8,068 of 8,498 assets; the remainder contribute
nothing by construction, which is the correct behaviour of a within estimator and
not a filtering rule. One asset has no rural-urban class and forms a singleton.
The S4 and FULL specifications restrict to catchments with at least five assets,
5,185 of 8,498, and at that fineness the design has almost no identifying
variation left: the FULL minimum detectable effect is 64 percentage points, so
that row is uninformative in both directions and is reported rather than quietly
dropped.

An honest note on the process. The step-10 attack returned SURVIVES under the
rule as written, and the rule as written was too generous, because it tested the
point estimate against confounding at a clustering level that was itself wrong.
The correction in steps 11 and 12 moved the result against the hypothesis, not
toward it, and nothing was re-specified except the clustering. The record of both
verdicts is kept in `results/attack_alloc.json` and `results/verdict_alloc.json`
rather than the first one being overwritten.

What the paper can and cannot support now. It cannot support a claim that
remedial action on high-spilling storm overflows is allocated against deprived
communities: that gradient is bounded at a minimum detectable 8.5 percentage
points and is not distinguishable from zero, and the least favourable measure of
deprivation puts it at -2.9 [-8.5, +2.9]. It cannot support the original claim
that spill exposure is concentrated on the deprived once settlement geography and
catchment are held fixed. It cannot support a causal claim, a health claim, or a
claim about who is upstream of what. It cannot support RQ3 as specified: with ten
water and sewerage companies the cross-section is n = 10 whatever is pulled.

## Where this leaves the paper

Three real results survive across the two designs. The 2024 to 2025 reduction in
spills was regressive by a modest margin that survives conditioning on operator,
rurality, density and rainfall (Finding 3). The near-complete sewage monitoring
census is not less complete where deprivation is higher, bounded to under 1.1
percentage points of monitor availability across the full deprivation range
(Finding R3). And the EDM return's improvement and investigation fields, which
are the only open, asset-level record of what the multi-billion-pound storm
overflow programme is actually doing, are not reported on a common standard
across operators and swing by up to 45 percentage points within a single company
between consecutive years (Finding R4).

Alongside those sit two bounded nulls, each with a minimum detectable effect: no
conditioned deprivation gradient in spill exposure, and no within-operator,
need-matched deprivation gradient in remedial action. The measurement
contribution is unchanged and is the strongest part of the paper: a complete,
harmonised, geolocated 2021-2025 census panel, a corrected spatial assignment,
the first population-weighted distributional statistics on it, and now the first
use of the regulatory-response fields.

The honest positioning is a measurement-and-null paper with one positive
distributional result, aimed at the letters outlet on the ladder rather than at
Global Environmental Change. Finding R4 in particular should probably be promoted
from caveat to contribution: it is a direct, evidenced statement that the public
cannot currently audit the storm overflow investment programme from the open
data, which is a policy finding in its own right and does not depend on any of
the nulls above.
