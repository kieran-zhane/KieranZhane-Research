# UK27 / SUS-3 RESULTS - G2 results-real

Who lives downstream of the spills: storm-overflow discharges, deprivation and
coastal communities in England.

Every number below is computed by the numbered pipeline in `code/` against the
real Environment Agency Event Duration Monitoring annual returns and the open
ancillary registers on disk. Machine-readable outputs, which are the single
source of truth: `results/panel_build.json`, `results/panel_lsoa_build.json`,
`results/geodesy_check.json`, `results/headline.json`, `results/attack.json`,
`results/rq2_attack.json`, `results/supporting.json`. SEED=0 throughout, no
wall-clock dependence, no network at analysis time (network is confined to
`code/01_fetch_ancillary.py`, which writes to `data/raw/`).

Pipeline: `01_fetch_ancillary.py` (open ancillary pulls), `02_build_panel.py`
(harmonised per-overflow panel 2021-2025), `03_build_lsoa_panel.py`
(point-in-polygon assignment and the LSOA exposure panel), `04_headline.py`
(the named statistic), `05_attack.py` (the attack), `06_supporting.py`,
`07_rq2_attack.py` (the same attack applied to the surviving finding).
Helpers: `osgb.py`, `geom.py`, `ci.py`.

Panel: 71,834 overflow-years across 2021-2025, reconciling exactly with Stage-0
on every year for both row count and geolocated count. Analysis frame: 32,844
English LSOAs, 54,728,204 people, 317 local authority districts, 14,246
geolocated overflows in 2025 and 14,251 in 2024.

---

## The G2 rule, executed

The statistic named in advance to carry the abstract, written into the
`04_headline.py` docstring before it was computed:

> CI(2025), the population-weighted concentration index of storm-overflow spill
> exposure with respect to deprivation in England in 2025, where a person's
> exposure is the total counted spills discharged during 2025 by EDM-monitored
> overflows whose outlet lies within 5 km of their LSOA population-weighted
> centroid, deprivation rank is IMD 2019 oriented most-deprived-first, and
> weights are LSOA populations. CI below zero means the burden falls on the
> more deprived.

The two confounds and the verdict rule were written into the `05_attack.py`
docstring before that script was run. The attack overturned the statistic. That
outcome is reported here and the analysis stops at it rather than being repaired
toward the answer the design hoped for.

---

## Finding 1 (headline, as named) - the raw social gradient is large

CI(2025) = -0.1715, cluster-bootstrap standard error 0.0210 over 317 local
authority districts, 95 per cent interval [-0.2089, -0.1276], z = -8.18,
2,000 replicates. Spill exposure in England is concentrated on the more
deprived. The readable companion, the ratio of population-weighted mean exposure
in the most deprived tenth of the population to the least deprived tenth, is
D1/D10 = 2.790 with 95 per cent interval [2.177, 3.530].

Population-weighted means by IMD decile (1 = most deprived):

| measure, 2025 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| counted spills within 5 km | 690.4 | 474.6 | 397.4 | 336.4 | 309.6 | 285.2 | 295.4 | 288.1 | 271.7 | 247.4 |
| spill hours within 5 km | 2403.5 | 1691.9 | 1503.0 | 1354.0 | 1311.3 | 1294.7 | 1379.0 | 1374.5 | 1326.7 | 1243.5 |
| routine (20+/yr) overflows within 5 km | 12.57 | 8.73 | 7.31 | 6.17 | 5.73 | 5.29 | 5.43 | 5.32 | 5.04 | 4.61 |
| overflows within 5 km | 43.18 | 32.04 | 26.82 | 23.08 | 20.54 | 18.37 | 18.56 | 17.61 | 16.62 | 14.86 |
| metres to nearest overflow | 1111 | 1297 | 1448 | 1545 | 1616 | 1575 | 1595 | 1629 | 1675 | 1787 |
| metres to nearest routine spiller | 2041 | 2588 | 2976 | 3221 | 3434 | 3419 | 3428 | 3390 | 3526 | 3925 |

The index is not an artefact of a single radius or a single measure: at 2 km it
is -0.1670, at 10 km -0.1571, on spill hours -0.0927, on the count of routine
spillers -0.1681, on the raw count of overflows -0.1845, and in 2024 -0.1396.
With equal LSOA weights rather than population weights it is -0.1675, so the
population weighting is not doing the work either.

## Finding 2 (the attack) - OVERTURNED

Confound 1, rurality and settlement density: sewerage is built settlement by
settlement, so overflows within a fixed radius are mechanically more numerous
where population is dense, and rural England is systematically less deprived on
IMD. Confound 2, hydrology and operator geography: spill frequency tracks
rainfall and catchment, and England's wet uplands sit in particular water
company regions with their own deprivation profiles.

Conditioning is by indirect standardisation, refitted inside every bootstrap
replicate:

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

The jointly standardised index retains 9.7 per cent of the raw value and its 95
per cent interval covers zero, which is the pre-registered OVERTURNED condition
on two counts. Adding catchment fixed effects on top takes it to -0.0084, also
covering zero.

The overturn is not specific to how exposure is defined. Applying the same joint
standardisation to every alternative measure:

| exposure measure | raw CI | jointly standardised CI | 95 per cent interval | ratio |
|---|---:|---:|---|---:|
| spills within 2 km, 2025 | -0.1670 | -0.0268 | [-0.0628, +0.0079] | 0.16 |
| spills within 10 km, 2025 | -0.1571 | -0.0104 | [-0.0266, +0.0052] | 0.07 |
| spill hours within 5 km, 2025 | -0.0927 | +0.0107 | [-0.0146, +0.0379] | 0.12 |
| routine spillers within 5 km, 2025 | -0.1681 | -0.0140 | [-0.0345, +0.0057] | 0.08 |
| overflows within 5 km, 2025 | -0.1845 | -0.0341 | [-0.0515, -0.0137] | 0.19 |
| spills within 5 km, 2024 | -0.1396 | -0.0049 | [-0.0234, +0.0122] | 0.04 |

The null is bounded, not merely unpowered. The minimum detectable index at 80
per cent power and a two-sided 5 per cent test is 0.0282 for the joint
specification and 0.0135 for the full specification, against a raw index of
0.1715. The design could have detected a conditioned gradient one sixth the size
of the raw one and did not.

The mechanism is visible directly in Finding 8. At overflow level, mean counted
spills per overflow in 2025 is 17.8 in the most deprived decile and 17.8 in the
least deprived, peaking at 22.6 in decile 6. Individual overflows near deprived
populations do not spill more. The entire population-level gradient is the
number of overflow assets inside the radius: 43.2 within 5 km in decile 1
against 14.9 in decile 10. Once settlement type, density, rainfall and operator
are held fixed, that count difference is what remains, and it no longer carries a
spill-frequency gradient with it.

## Finding 3 - what survives the same attack: the 2024 to 2025 reduction was regressive

The national reduction reproduces the Environment Agency's published figure:
total counted spills fell from 450,398 in 2024 to 291,492 in 2025, a change of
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

The matched rows are the 14,170 overflows present in both years by Unique ID,
grouped by the deprivation decile of the LSOA containing the outlet. CI(2025) - CI(2024)
= -0.0320, 95 per cent interval [-0.0421, -0.0208]: exposure became more
concentrated on the deprived over the year of the reduction.

Because RQ2 is the finding left standing, it was put through the same attack in
`07_rq2_attack.py` rather than being allowed to inherit the abstract unexamined.
The obvious confound here is the operator, not rurality: the reduction ranges
from -61.8 per cent (Anglian) and -60.5 per cent (Thames) to -17.8 per cent
(South West) and -21.8 per cent (United Utilities), and company regions differ in
deprivation.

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
on WFD catchment). Company-demeaned changes by decile, over the company-by-decile
cells holding at least 20 overflows, run +7.9, +4.3, +2.0, +1.0, -0.8, -0.4,
-2.5, -2.1, -0.7, -1.8 percentage points, so the most deprived deciles improved
less than their own operator's average.

## Finding 4 - assets, not spills, is the one gradient that survives at RQ1

Of the six alternative exposure measures put through the joint standardisation,
exactly one keeps an interval that excludes zero: the count of overflows within
5 km, at -0.0341 [-0.0515, -0.0137]. Conditional on settlement type, density,
rainfall and operator, more deprived populations still live near more storm
overflow assets, but not near more spilling. That distinction is the honest
version of the paper's original claim, and it is a much narrower claim.

## Finding 5 - duration is far less socially patterned than count

The raw index on spill hours within 5 km is -0.0927 [-0.1330, -0.0441] in 2025
and -0.0390 [-0.0747, +0.0030] in 2024, the latter not distinguishable from
zero even before any conditioning. Spill count and spill duration are not
interchangeable exposure metrics here: urban overflows are numerous and each
discharges briefly, and the deprivation gradient in hours is roughly half the
gradient in counts before conditioning and gone after it (+0.0107 [-0.0146,
+0.0379]).

## Finding 6 - the tail, conditioned on rather than averaged away

94.1 per cent of the most deprived decile's population lives within 5 km of at
least one overflow that discharged 20 or more times in 2025, against 69.9 per
cent of the least deprived decile. The decile series runs 0.941, 0.872, 0.818,
0.795, 0.770, 0.757, 0.760, 0.769, 0.753, 0.699. The raw concentration index on
the routine-spiller count is -0.1681 [-0.2046, -0.1245], and it standardises to
-0.0140 [-0.0345, +0.0057], the same overturn as the headline. Almost nobody in
England is unexposed: the share of each decile's population with no overflow at
all within 5 km never exceeds 4.0 per cent and is 0.06 per cent in decile 1.

## Finding 7 - bathing waters carry a spill signal but not a deprivation signal

On the cleanly re-fetched register, 464 English bathing waters with sampling
point coordinates and the latest revised Bathing Waters Directive
classification:

| classification | n | mean spills within 5 km, 2025 | median | mean spill hours | mean local IMD score | population within 5 km |
|---|---:|---:|---:|---:|---:|---:|
| Excellent | 297 | 214.6 | 152.0 | 1181.1 | 22.25 | 12,169,121 |
| Good | 95 | 228.0 | 171.0 | 1073.5 | 24.34 | 6,500,343 |
| Sufficient | 25 | 189.2 | 133.0 | 1028.3 | 26.48 | 1,109,069 |
| Poor | 32 | 274.6 | 200.0 | 1854.4 | 20.60 | 1,732,803 |
| Closed | 2 | 93.5 | 93.5 | 972.3 | 27.26 | 12,948 |

Poor bathing waters do sit under more spill pressure than Excellent ones, on
both count (274.6 against 214.6) and hours (1854.4 against 1181.1). They do not
sit beside more deprived populations: mean local IMD score is 20.60 at Poor
against 22.25 at Excellent, a difference of -1.65 in the direction of the Poor
sites being less deprived (higher IMD score means more deprived; n = 31 and 295
with a population within 5 km). The coastal environmental-justice story the RQ1
framing anticipated is not in these data. With 32 Poor sites the cell is thin and
no inferential claim is made from it.

## Finding 8 - the overflow-level estimand reproduces Stage-0

With point-in-polygon assignment replacing nearest-centroid, the raw Pearson
correlation between an overflow's 2025 counted spills and the IMD decile of its
containing LSOA is +0.0291 (Spearman +0.0541) on 14,180 overflows, against the
Stage-0 figure of +0.035 under the cruder assignment. Mean spills per overflow by
host decile: 17.8, 16.3, 19.0, 22.3, 22.0, 22.6, 21.0, 20.7, 21.4, 17.8. The
per-asset intensity has an inverted-U shape with no monotone social gradient at
all, which is why the population-level index and the overflow-level correlation
point in apparently different directions: they are different estimands, and only
the population-level one weights by people.

## Finding 9 - monitor uptime is not meaningfully socially patterned

If deprived areas were less monitored, every exposure number would be biased
downward exactly where it matters. Mean per cent of the reporting period
operational by host decile in 2025: 96.74, 96.30, 96.97, 97.11, 97.22, 97.54,
97.29, 97.45, 97.30, 97.07. In 2024: 94.59, 93.86, 95.77, 95.81, 96.16, 96.35,
96.27, 96.09, 95.69, 95.84. The most deprived two deciles are monitored 0.5 to
1.5 percentage points less of the year than the middle deciles, a difference far
too small to generate the gradients above, and its sign would understate rather
than overstate deprived exposure.

## Finding 10 - the Stage-0 assignment rule was wrong for 38 per cent of outlets

Point-in-polygon against the ONS LSOA 2011 boundaries places 14,212 of 15,273
distinct outlet locations inside an English or Welsh LSOA (93.05 per cent). The
1,061 that fall outside are overwhelmingly boundary-adjacent rather than
misplaced: 85.5 per cent lie within 250 m of an LSOA boundary vertex and 95.0 per
cent within 1 km, which is what coastline clipping plus BGC generalisation
produces for outlets discharging to estuaries, the foreshore and the sea. A small
residual is genuinely far offshore (maximum 83 km), consistent with long sea
outfalls or grid-reference error. All of them fall back to the nearest
population-weighted centroid, which is 7.81 per cent of overflow rows. For the
93.05 per
cent that do sit inside a polygon, the Stage-0 nearest-population-weighted
centroid rule picks the same LSOA only 62.0 per cent of the time. Median distance
from an outlet to the nearest centroid is 553 m. Any per-overflow deprivation
statistic computed on the centroid rule is therefore assigning the wrong LSOA to
roughly two outlets in five, which is why the design's estimand was moved to
radius-based population exposure rather than host-LSOA attribution.

## Finding 11 - water-company performance, 2025

| company | overflows | spills 2025 | mean per overflow | share routine (20+) | change on 2024 |
|---|---:|---:|---:|---:|---:|
| South West Water | 1,365 | 46,164 | 33.8 | 0.519 | -17.8% |
| United Utilities | 2,270 | 60,843 | 26.8 | 0.453 | -21.8% |
| Yorkshire Water | 2,185 | 51,393 | 23.5 | 0.448 | -24.6% |
| Dwr Cymru Welsh Water | 122 | 2,843 | 23.3 | 0.467 | -44.3% |
| Wessex Water | 1,330 | 24,147 | 18.2 | 0.353 | -45.0% |
| Northumbrian Water | 1,527 | 26,895 | 17.6 | 0.348 | -34.1% |
| Southern Water | 977 | 15,554 | 15.9 | 0.290 | -47.0% |
| Thames Water | 576 | 9,118 | 15.8 | 0.292 | -60.5% |
| Severn Trent Water | 2,452 | 36,471 | 14.9 | 0.276 | -41.3% |
| Anglian Water | 1,442 | 16,779 | 11.6 | 0.194 | -61.8% |

Dwr Cymru appears only through its 122 English cross-border assets. The spread
in the annual change, -17.8 to -61.8 per cent, is the operator variation that
Finding 3's attack had to difference out.

---

## Provenance and caveats

Sample construction. The unit of the headline is the English LSOA (2011
geography), all 32,844 of them, population-weighted by the IMD 2019 mid-2015
estimates, total 54,728,204. Exposure is built from the EDM annual returns as
downloaded, restricted to rows with a parseable Outlet Discharge NGR: 14,246 of
14,303 in 2025 (99.6 per cent) and 14,251 of 14,285 in 2024 (99.8 per cent).
2020 is excluded from the panel because it has no NGR column and 32 per cent mean
monitor uptime; 2021 and 2022 are in the panel but not in the analysis for the
same uptime reason (28.8 and 33.2 per cent). The census claim holds only for 2023
onwards.

What the exposure measure is and is not. Straight-line distance from an LSOA
population-weighted centroid to an outlet is a proxy for hydrological
connectivity, not a measurement of it. A person 4 km downstream of an outlet and
a person 4 km upstream of it receive the same score. A river-network routing
would be the right instrument and is not open at the resolution needed. This is
the single largest measurement caveat in the paper and it cuts both ways: it adds
noise, which biases the index toward zero, and it also lets a dense ring of
irrelevant outlets inflate an urban score, which is exactly the direction the
attack found.

Rainfall. HadUK-Grid 1 km, the Stage-0 preference, is behind a CEDA registration
wall and was not used; a registration wall is a user-side blocker, not something
to defeat. The substitute is the Environment Agency's own gauge network via the
Hydrology API: 698,955 daily QC'd totals from 995 gauges, 1,867 station-years
with at least 330 days, interpolated to LSOA centroids by inverse-distance
weighting on the five nearest gauges. Median distance from an LSOA to its nearest
gauge is 4.6 km. LSOA-mean annual rainfall is 918 mm in 2024 and 683 mm in 2025.
A 1 km gridded surface would condition more finely; the attack's conclusion does
not depend on it, since catchment fixed effects alone already remove 87 per cent
of the raw index.

Geodesy. The shared venv has no pyproj or geopandas, so the OSGB36 inverse
transverse Mercator and the OSGB36-to-WGS84 Helmert transform are implemented in
`code/osgb.py` and validated against the ONS population-weighted-centroid service
serving the same 2,000 real points in EPSG:4326: median error 2.049 m, 95th
percentile 2.149 m, maximum 2.217 m, which is the expected residual of the
Helmert approximation against OSTN15 and is immaterial at a 2 to 10 km radius.
Point-in-polygon and polygon area are implemented in `code/geom.py` by even-odd
ray casting over the ONS BGC boundaries. The concentration-index code carries an
analytic self-test (`python code/ci.py`): constant exposure returns 0.000000,
exposure linear in fractional rank returns +0.333333, its mirror -0.333333, and
random population weights leave the rank-linear case at +0.333333.

Determinism. `04_headline.py`, `05_attack.py` and `07_rq2_attack.py` were each
re-run after the write-up and produced byte-identical JSON, so every interval and
verdict quoted here reproduces exactly from SEED=0.

Uncertainty. All intervals are percentile cluster bootstraps over the 317 English
local authority districts, because spills and deprivation are both strongly
spatially autocorrelated and an i.i.d. LSOA bootstrap would be far too narrow.
2,000 replicates for the headline, 1,000 for the joint attack specifications, 400
to 500 for the wider grids. In every standardised specification the
standardisation is refitted inside each replicate.

Thin cells. Bathing-water classifications Poor (n = 32) and Closed (n = 2) are
thin and carry no inference. Rural-urban classes C2 (population 90,566), D2
(192,588) and E2 (299,298) are too small for a class-specific index and are
excluded from the within-class table in `results/attack.json` by the n >= 200
LSOA rule; they remain in every pooled and standardised specification. The
within-catchment specification keeps the 1,182 WFD catchments with at least five
LSOAs, covering 30,606 of 32,844 LSOAs.

What the design cannot support. It cannot support a causal claim: nothing here is
identified off a policy discontinuity or a shock, and the paper's own framing has
always been associational. It cannot support a claim about health or about
bathing-water use, since no exposure-response or behaviour data enter. It cannot
support a claim about who is upstream or downstream of what, for the reason given
above. It cannot support RQ3 as specified: operator-level financial-resilience
indicators were not pulled at G2, and with ten water and sewerage companies the
cross-section is n = 10 whatever is pulled, so that arm can only ever be
descriptive and should be repositioned or dropped. And after the attack it cannot
support the claim the candidate section anticipated, that routine spilling is
disproportionately sited near deprived populations once hydrology and catchment
are held fixed. The raw association is real and large; the conditioned one is
bounded at |CI| <= 0.037 with a minimum detectable effect of 0.028.

Stage-0 carry-forward notes, status. (1) Point-in-polygon replaces
nearest-centroid: done, and it changes the host LSOA for 38 per cent of outlets.
(2) Clean bathing-water register: done, 464 rows against the 200 the misaligned
CSV yielded. (3) Real rainfall for the hydrological control: done via the EA
gauge network, with HadUK-Grid documented as a registration-wall blocker. (4)
Pre-register the conditioning specification and the RQ1 MDE before estimation:
done, in the `04_headline.py` and `05_attack.py` docstrings, which were written
before either was run. (5) RQ3 financial join: not done, and recorded as
outstanding in `results/supporting.json` with the reason.

## Where this leaves the paper

The measurement contribution stands and is larger than expected: a complete,
harmonised, geolocated 2021-2025 census panel; a corrected spatial assignment;
the first population-weighted distributional statistics on it; and a
demonstration that the naive environmental-justice reading of the sewage census
does not survive the conditioning the EA's own aggregate reporting omits. The
paper's centre of gravity moves from "sewage falls on the poor" to two narrower
and better-supported claims: the raw social gradient in spill exposure is almost
entirely a settlement-geography and catchment gradient rather than a deprivation
gradient, and the 2024 to 2025 reduction was regressive by a real if modest
margin that survives conditioning on operator, rurality, density and rainfall.
An honest-null RQ1 with a bounded minimum detectable effect plus a positive RQ2
is a publishable combination for the letters outlet on the ladder; the Global
Environmental Change framing would need the RQ2 result to be the headline, with
RQ1 reported as the null it is.
