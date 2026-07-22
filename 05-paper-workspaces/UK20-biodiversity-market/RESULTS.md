# UK20 / SUS-1 RESULTS at G2: the realised off-site biodiversity net gain market

All numbers below are computed by the scripts named against them and are printed to
`results/*.json`. Sources: the Biodiversity Gain Sites Register (Natural England, extract
2026-07-17, 312 sites, 2419 allocations, pulled 2026-07-20 by `code/01_download.py`) joined
to ONS 2024 district boundaries, ONS LSOA 2011 population-weighted centroids, the ONS
rural-urban classification, the ONS district-to-planning-authority lookup, MHCLG English
Indices of Deprivation 2019 and the Defra Statutory Biodiversity Metric 1.0.4 workbook, all
pulled 2026-07-22 by `code/02_download_aux.py`. Pipeline: `code/03_build_panel.py` (2.6 s),
`code/04_headline.py` (1.0 s), `code/05_attack.py` (6.0 s), `code/06_supporting.py` (0.6 s).
SEED = 0 throughout; the bootstrap uses 4000 draws and no wall-clock input. Machine-readable:
`results/panel_build.json`, `results/headline.json`, `results/attack.json`,
`results/supporting.json`.

Geography is done without geopandas or pyproj. ONS layers are requested in EPSG:27700 and
the point-in-polygon work is an even-odd ray cast in pure Python, so no reprojection happens
anywhere in the pipeline. All 312 grid references parse, and all 312 sites fall inside an
English district polygon exactly (no nearest-district fallback was used for any gain site).

---

## The named headline statistic

Named in `code/04_headline.py` before any robustness work and before the attack:

    H = the biodiversity-unit-weighted mean change in district deprivation percentile
        between the local planning authority that permitted a development and the district
        in which its off-site compensation is registered.

Deprivation percentile is the population-weighted mean of a district's LSOAs' national IMD
2019 rank percentile, 0 = most deprived, 100 = least deprived. H greater than zero means
statutory biodiversity compensation is delivered in districts less deprived than the ones
that granted the permission, which is the displacement the pre-mandate modelling literature
warned about.

Analysis sample: 2350 of 2419 allocations (97.1 per cent), 185 gain sites, 63 responsible
bodies, 280 permitting districts, 98 receiving districts, 2665.30 allocated area units.

---

## Finding 1 (headline): the deprivation shift is real but small

| specification | H | 95% CI | clusters | boot p |
|---|---:|---|---:|---:|
| unit-weighted by allocated area units (headline) | 2.802 | [0.369, 5.355] | 185 sites | 0.022 |
| weighted by all allocated units | 2.764 | [0.325, 5.318] | 185 sites | 0.025 |
| one row per allocation, unweighted | 2.787 | [0.232, 5.174] | 185 sites | 0.032 |
| one row per gain site, equal site weight | 3.424 | [1.865, 5.013] | 185 sites | 0.000 |
| one row per gain site, clustered on responsible body | 3.424 | [1.624, 5.413] | 63 bodies | 0.002 |
| all 2419 allocations, wide origin definition | 2.702 | [0.187, 5.240] | 189 sites | 0.035 |

The unit-weighted mean permitting district sits at deprivation percentile 53.15 and the
unit-weighted mean receiving district at 55.95. H is 2.802 percentile points, which is 0.17
of the standard deviation of district deprivation across the 296 English districts (18.5 to
90.0, sd 16.1).

The mean is not the median. Only 37.0 per cent of allocated area units, and 45.5 per cent of
allocations, land in a district less deprived than the permitting one; the unit-weighted
median shift is 0.00 with quartiles at minus 0.58 and plus 10.09. The positive mean comes
from asymmetric tails: units that move to a less deprived district move an average of 16.39
percentile points, units that move to a more deprived district move minus 12.79. A referee
reading only the mean would over-read the regularity of this market.

Clustering matters before anything else does. The naive interval that treats 2350
allocations as independent is [1.299, 4.450]; resampling whole gain sites widens the standard
error by a factor of 1.57 to [0.369, 5.355]. The 2350 allocations are 185 landholdings.

## Finding 2 (the named attack, part one): rural-urban composition over-explains the headline, which is therefore OVERTURNED

The first and most obvious confound in this data set: deprivation in England is an urban
phenomenon, land for habitat creation is a rural commodity, so any off-site market must move
units towards rural districts and rural districts score as less deprived whatever the market
is doing. Measured on the ONS rural-urban classification of 2024 districts, the national
population-weighted deprivation percentile is 44.70 for the 170 mainly urban districts (UUN)
against 65.66 and 59.05 for the two largest rural classes (RMN, RIN); the coarse split is
47.16 urban against 58.60 rural.

Decomposing each allocation's shift into a between-class part, using the national class means,
and a within-class residual:

| classification | between-class | 95% CI | within-class | 95% CI | boot p | MDE |
|---|---:|---|---:|---|---:|---:|
| ONS RUC21, 8 classes | 4.077 | [2.494, 5.738] | -1.275 | [-4.339, 1.684] | 0.450 | 4.273 |
| urban / rural flag, 2 classes | 1.763 | [0.790, 2.873] | 1.038 | [-0.856, 3.055] | 0.285 | 2.824 |

On the eight-class classification the composition term alone is 4.077, which is 145.5 per
cent of the headline; the residual is minus 1.275 and its 95 per cent interval, [-4.339,
1.684], excludes the headline value of 2.802. That is a falsification and not merely an
underpowered null: the data reject the hypothesis that the deprivation displacement survives
at its headline magnitude once the rural-urban composition of origins and destinations is
held fixed. On the coarse two-way split the residual is 1.038 with interval [-0.856, 3.055],
which does contain 2.802, so the two-way split on its own is not decisive; the eight-class
result is the one that carries the attack.

The restriction test agrees and is reported with its minimum detectable effect because it is
a null:

| subsample | H | 95% CI | n | clusters | boot p | MDE at 80 per cent power |
|---|---:|---|---:|---:|---:|---:|
| origin and destination in the same RUC21 class | 1.156 | [-0.854, 3.566] | 935 | 154 | 0.263 | 3.135 |
| origin and destination in the same urban/rural flag | 1.062 | [-0.998, 3.394] | 1533 | 166 | 0.317 | 3.087 |
| same RUC21 class and crossing a district boundary | 3.466 | [-2.309, 11.415] | 431 | 77 | 0.297 | 9.745 |

Neither restricted estimate is distinguishable from zero, and each MDE is larger than the
headline itself, so on their own these subsamples could not have detected an effect of the
headline's size. They corroborate the decomposition rather than carrying the attack.

The mechanism is visible directly. Splitting by the type of permitting district:

| origin district | H | 95% CI | n | clusters | boot p | MDE |
|---|---:|---|---:|---:|---:|---:|
| urban | 5.141 | [2.039, 8.644] | 1484 | 156 | 0.0005 | 4.686 |
| rural | -0.572 | [-3.531, 1.941] | 866 | 141 | 0.639 | 3.849 |

The entire deprivation gradient is produced by urban authorities sending units outward.
Rural authorities show nothing, with an MDE of 3.849. The unit flows say the same: 37.78 per
cent of area units run urban to urban, 35.09 per cent rural to rural, 21.27 per cent urban to
rural and only 5.86 per cent rural to urban.

Outcome of attack one: OVERTURNED. H survives as a description of where units end up, but
not as the environmental-justice claim it was named to support. Once the rural-urban class of
both ends is held fixed the deprivation shift is not merely insignificant, its interval
excludes the headline magnitude and its point estimate changes sign. The honest statement is
that off-site biodiversity net gain moves units from urban districts to rural ones, and that
urban districts are more deprived, so the deprivation gradient is a consequence of where
agricultural land is rather than a market that selects on deprivation. Anyone wishing to
argue that the urban-to-rural transfer is itself an environmental-justice result must make
that argument about urbanity, since the deprivation index adds nothing to it.

## Finding 3 (the named attack, part two): the headline's significance rests on one broker

The second obvious confound: the 2350 allocations come from 185 gain sites held by 63
responsible bodies, and one body holds a large share of the register. Within the analysis
sample RSK Biocensus holds 37.3 per cent of allocated area units and the top five bodies hold
67.1 per cent; the largest single gain site holds 6.9 per cent and the largest receiving
district, Northumberland, 9.2 per cent.

Leaving out each of the ten largest in turn:

| dimension | range of H across ten drops | drops giving a non-positive H | intervals containing zero |
|---|---|---:|---:|
| responsible body | 1.840 to 3.669 | 0 | 2 of 10 |
| gain site | 2.426 to 3.606 | 0 | 0 of 10 |
| receiving district | 2.193 to 3.606 | 0 | 2 of 10 |

The sign never flips, so H is not an artefact of one landholding. But its statistical
significance is: dropping RSK Biocensus alone takes H from 2.802 to 1.840 with interval
[-1.284, 5.250] and p 0.233. Dropping North Yorkshire authority, North Yorkshire district or
Cheshire East each also brings the interval across zero. The most influential single removal
in each dimension moves H by minus 0.962 (RSK Biocensus), minus 0.376 (site BGS-160425002)
and minus 0.609 (Cheshire East).

Outcome of attack two: WEAKENED rather than overturned. The point estimate is robust to any
single supplier, site or destination; the claim that it differs from zero is not robust to
removing the largest broker.

Combined verdict recorded in `results/attack.json`: OVERTURNED.

## Finding 4: what the register does show unambiguously, that compensation is not local

These are descriptive facts about the same census and are not exposed to the rural-urban
confound, because they do not use a deprivation index at all. They have not themselves been
through a named-and-attacked gate, and are reported here as measurement rather than as a
tested claim.

- 62.6 per cent of allocated area units, and 78.6 per cent of allocations, are delivered
  outside the local planning authority that permitted the development.
- Median displacement from the permitting district's population-weighted centroid to the
  gain site is 36.3 km. Deciles: p10 9.4 km, p25 18.2 km, p50 36.3 km, p75 84.3 km,
  p90 190.0 km, p99 408.2 km.
- 83.4 per cent of area units travel more than 10 km, 53.1 per cent more than 25 km, 22.1 per
  cent more than 50 km, 9.3 per cent more than 100 km and 3.0 per cent more than 200 km.
- Supply is spatially narrow relative to demand: 280 districts permit developments that buy
  off-site units, but only 98 of England's 296 districts host a gain site that receives any.
  The Herfindahl of units across receiving districts is 275.2.
- Largest net importers of units: Redcar and Cleveland +130.2, Barnsley +97.8, South Norfolk
  +82.3, North Yorkshire +58.7, Cheshire East +54.5. Largest net exporters: Cherwell -67.7,
  Westmorland and Furness -60.2, Sheffield -50.6, Manchester -44.4, Warrington -36.8.

The obvious confound for a cross-boundary share, that a short move crosses a boundary in a
small district and not in a large one, is answered by the distance distribution rather than
argued away: the median move is 36.3 km and a fifth of all units travel more than 50 km, which
is not a boundary artefact at any English district size.

## Finding 5, RQ2: supply is moderately concentrated, and price is not observable at all

| basis | Herfindahl | top 1 | top 3 | top 5 | bodies |
|---|---:|---:|---:|---:|---:|
| site count | 968.6 | 28.1% | 42.0% | 47.0% | 99 |
| site area in hectares | 1570.5 | 36.8% | 53.5% | 59.3% | 99 |
| allocated area units | 1700.3 | 36.8% | 58.8% | 66.7% | 66 |

104 raw responsible-body strings resolve to 99 entities. On the US Department of Justice
bands the market is unconcentrated by site count (968.6) and moderately concentrated by the
two economically meaningful bases, land (1570.5) and units actually sold (1700.3). The
largest supplier, RSK Biocensus, accounts for 1003.28 of the register's 2724.72 allocated
area units.

The pricing half of RQ2 is not computable. There is no price, cost or value field anywhere in
the register, at site or at allocation level, so concentration cannot be regressed on unit
price from this source. This is recorded as a hard limit of the open data, not as a null.

## Finding 6, RQ3: the register measures the gain site's uplift, not what the development destroyed

An estimand correction that matters more than the numbers. The register's "baseline" habitat
rows describe the condition of the gain site itself before intervention, not the habitat lost
at the development. The lost-versus-created comparison RQ3 asks for therefore cannot be built
from the register, and no national open source publishes the development-side metric
submission. What the register does measure is the uplift being manufactured and sold.

Distinctiveness bands come from the Statutory Biodiversity Metric 1.0.4 workbook (sheets G-1,
G-6, G-7), 283 habitat labels, matched on the register's habitat type string with case and
apostrophe normalisation. Bands resolve for 99.9 per cent of hectares on both sides.

| distinctiveness band | share of gain-site baseline hectares | share of created or enhanced hectares |
|---|---:|---:|
| Very low | 0.7% | 0.0% |
| Low | 68.7% | 0.3% |
| Medium | 19.7% | 71.4% |
| High | 7.5% | 14.3% |
| Very high | 3.3% | 14.0% |

Area-weighted distinctiveness rises from 2.882 to 4.841, an uplift of 1.959 metric points
across 9047.4 baseline hectares and 8683.3 improvement hectares. The register's off-site
supply is being built overwhelmingly on low-distinctiveness land, 68.7 per cent of baseline
hectares, and converted overwhelmingly to the medium band, 71.4 per cent of improvement
hectares. The high-value end of the market is made by enhancement rather than creation: of
1217.2 hectares of very-high-distinctiveness improvement, 1065.8 hectares are enhancement of
habitat that already existed on the site and only 151.4 hectares are creation. The same
pattern holds in the high band, 901.1 hectares enhanced against 339.0 created. Overall the
improvement side splits 4792.5 hectares of creation (55.2 per cent) against 3890.6 hectares of
enhancement (44.8 per cent).

## Finding 7: rare and high-salience cells, shown rather than averaged

- No site has been removed from the register. The 30-year statutory maintenance obligation
  has not yet been tested by a single removal, so nothing can be said about attrition.
- 123 of 312 sites, holding 3294.4 of the register's 9871.6 hectares (33.4 per cent), are
  banked supply with no development allocated to them yet. Any statistic about the market's
  spatial pattern describes the 66.6 per cent of hectares that have found a buyer.
- 213 of 2419 allocations carry zero area units (they are hedgerow or watercourse only) and
  21 carry zero units of any kind.
- 4 sites have more than one responsible body.
- 34 habitat rows carry the literal type string "undefined - undefined" and cannot be banded.
- 302.3 hectares of very-high-distinctiveness habitat already sit on the gain sites as
  baseline, against 1217.2 hectares recorded as very-high-distinctiveness improvement.

---

## Provenance, caveats and known limits

Sample construction. The register is a census of the off-site segment, not a sample. All 312
sites and 2419 allocations enter the panel. The headline sample is the 2350 allocations
(97.1 per cent) whose permitting authority resolves one-to-one to a 2024 district. The 69
excluded allocations belong to authorities that cover several districts: six national park
authorities and the Broads Authority (31 allocations), ten county minerals-and-waste
authorities (37), and the Old Oak and Park Royal Development Corporation (1). Putting them
back with a population-weighted origin over their constituent districts gives H = 2.702 with
interval [0.187, 5.240], so the exclusion does not drive the result.

Name harmonisation. Planning-authority strings are matched to ONS district codes through the
ONS 2024 district-to-planning-authority lookup after normalising case, whitespace, apostrophes
and the "Council" and "LPA" suffixes, plus an explicit table for district names abolished in
the 2021 and 2023 reorganisations. Zero allocations remain unmatched. The register itself
carries a mis-decoded UTF-8 apostrophe: "King's Lynn and West Norfolk LPA" appears both
correctly and as a mojibake variant on 14 allocations, and both forms are collapsed. Responsible
bodies need light entity resolution, 104 raw strings to 99 entities, chiefly RSK Biocensus in
three variants.

Geography. LSOA 2011 population-weighted centroids are assigned to 2024 districts by
point-in-polygon; 6 of 34753 centroids fell outside every generalised polygon and took the
nearest district centroid. The boundary product is the ONS 20 m generalised clipped set, so
placements within a few tens of metres of a district boundary are approximate. All 312 gain
sites placed exactly, none by fallback.

Uncertainty. Every interval is a 4000-draw cluster bootstrap that resamples whole gain sites,
because allocations within a site share a location, an owner and a habitat stock. Where the
responsible body is the more conservative cluster, that is reported too. Naive intervals that
treat allocations as independent are understated by a factor of 1.57 and are reported only for
contrast. Bootstrap p values are two-sided percentile p values. Minimum detectable effects are
2.802 times the clustered standard error, that is 80 per cent power at a 5 per cent two-sided
level.

Thin cells. 154 clusters carry the same-RUC21-class test and 77 the same-class cross-district
test; the latter has an MDE of 9.745 and should not be read as evidence of anything. Rural
origins carry 141 clusters and an MDE of 3.849. The eight-class national means are unequally
supported: UUN covers 170 districts but UUF only 3, UIF 7 and RIF 10, so the class means for
those three rest on very few districts.

Deprivation measurement. IMD 2019 predates the mandate by five years and is measured on 2011
LSOA geography carried onto 2024 districts. The deprivation of a district is a
population-weighted average of neighbourhoods, so it describes where a district's residents
live rather than where its development sites are. A finer test would place both the
development and the gain site in their own LSOA; the development side is only observed at
authority level in the register, so that test is not available here.

What this design cannot support.

- No causal claim. The register is a census of realised allocations with no counterfactual
  market, so nothing here identifies the effect of the mandate, of the spatial risk multiplier
  or of any policy parameter.
- No claim about the habitat destroyed. The development-side loss is not in the register and
  is not published nationally, so the like-for-like question at the heart of RQ3 stays open on
  open data.
- No pricing claim. The register publishes no price.
- No time series. Start dates are present for only 132 of 312 sites in this single snapshot,
  and every record carries the same extract timestamp, so registration dynamics need daily
  snapshots accrued forward.
- No claim about on-site delivery or statutory credits. Both are out of the register's frame,
  and the off-site segment audited here is by construction the part of the regime that moves
  nature away from the development.
- No claim that biodiversity units are equivalent across the three currencies. Area, hedgerow
  and watercourse units are reported separately and the headline is weighted on area units,
  which are 98.1 per cent of the total.

## Where the attack leaves the paper

The abstract cannot be carried by the deprivation statistic. Its own data kills it: the
rural-urban composition term is 145.5 per cent of the headline and the within-class residual
interval excludes the headline value. What is left standing, and is larger and simpler than
what was named, is that England's statutory biodiversity market delivers 62.6 per cent of
off-site units outside the authority that permitted the loss, at a median of 36.3 km, into 98
of 296 districts, out of a supply base where one broker holds 37 per cent of the units and a
third of the registered hectares have no buyer yet. That is a measurement paper about the
locality of compensation and the narrowness of supply, not about deprivation. Promoting it to
the headline requires its own named attack at the next gate, which this record does not claim
to have run.
