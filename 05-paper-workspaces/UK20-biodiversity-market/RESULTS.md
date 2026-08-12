# UK20 / SUS-1 RESULTS at G2: the statutory spatial risk multiplier, recovered from England's biodiversity market

All numbers below are computed by the scripts named against them and are printed to
`results/*.json`. Nothing is estimated, assumed or carried forward.

Sources: the Biodiversity Gain Sites Register (Natural England, extract 2026-07-17, 312 sites,
2419 allocations, pulled 2026-07-20 by `code/01_download.py`); the Defra and Natural England
Statutory Biodiversity Metric 1.0.4 workbook, ONS 2024 district boundaries, ONS LSOA 2011
population-weighted centroids, the ONS rural-urban classification and the ONS
district-to-planning-authority lookup (pulled 2026-07-22 by `code/02_download_aux.py`); and
Natural England's 159 National Character Areas (pulled 2026-07-22 by `code/07_download_nca.py`).
Pipeline for this record: `code/03_build_panel.py` (2.6 s), `code/08_ladder.py` (4.8 s),
`code/09_ladder_attack.py` (22.5 s), `code/10_ladder_supporting.py` (4.1 s). SEED = 0
throughout; 4000-draw cluster bootstrap, 200-draw permutation placebo, no wall-clock input.
Machine-readable: `results/ladder.json`, `results/ladder_attack.json`,
`results/ladder_supporting.json`, with `results/panel_build.json` for the panel.

Geography is done without geopandas or pyproj. Every layer is requested in EPSG:27700 and the
point-in-polygon work is an even-odd ray cast in pure Python, so no reprojection happens
anywhere. Neighbour relations between districts and between National Character Areas are built
here by hashing boundary vertices to a grid, which gives a mean district neighbour degree of
5.40 (median 5, maximum 15) and a mean NCA neighbour degree of 5.02. The only two English
districts with no land neighbour are the Isle of Wight and the Isles of Scilly, which is the
correct answer and is the check that the neighbour build works.

---

## Why this is a redesign, and what is retired

The paper's first G2 headline was the biodiversity-unit-weighted shift in district deprivation
percentile between the permitting authority and the compensation district, H = +2.802 points.
Its own attack overturned it: deprivation in England is urban, land for habitat creation is
rural, and the eight-class rural-urban composition term alone was 4.077, that is 145.5 per cent
of the headline, with the within-class residual interval excluding the headline value. That
question is retired and is not retried here. The record of it is kept in
`results/headline.json` and `results/attack.json` and is not repaired.

This record asks a different question of the same open data, chosen because no comparable
mechanical confound exists for it: where does the realised market sit on the spatial hierarchy
that the statute itself imposes, and what does that position cost in biodiversity value?

## The mechanism, which is the paper's methodological contribution

The Statutory Biodiversity Metric applies a spatial risk multiplier to off-site units. Read
directly out of sheet G-3 of the workbook by `code/08_ladder.py`, not quoted from memory:

| rung | statutory category |
|---:|---|
| 1.00 | compensation inside the LPA boundary or NCA of the impact site |
| 0.75 | compensation outside the LPA or NCA of the impact site, but in a neighbouring LPA or NCA |
| 0.50 | compensation outside the LPA or NCA of the impact site and its neighbours |

The register does not publish this multiplier. It does publish, for every allocation, the
biodiversity units credited to the development and the hectares of each named gain-site habitat
parcel conveyed to it. A parcel is a fixed piece of land with a fixed habitat type, condition,
strategic significance, technical difficulty and time to target condition, so its undiscounted
unit density is a property of the land and is the same for every buyer. The only buyer-specific
term in the statutory off-site calculation is the spatial multiplier. Therefore, for two
developments buying from the same parcel, the ratio of credited units per conveyed hectare is
the ratio of their spatial multipliers, and the multiplier is recoverable parcel by parcel.

The register carries enough of this structure to make the recovery real: 4969 improvement area
> WITHDRAWN CLAIM, quoted here as the record of its withdrawal:
parcels, of which 994 have at least one buyer, and 1457 allocations that cite exactly one area
parcel across 403 parcels, 207 of those parcels having two or more buyers.

## The named headline statistic

Named in `code/08_ladder.py` before any robustness work and before the attack was written:

    H = the credited-unit-weighted mean statutory spatial risk multiplier of the realised
        off-site biodiversity market, recovered from the register's own unit arithmetic.

Reported in its economic form as the spatial risk premium P, the gain-site biodiversity value
conveyed per unit of credit received, P = sum(u_i / m_i) / sum(u_i); and as the wedge
W = sum(u_i / m_i) - sum(u_i), the biodiversity value conveyed to developments and then
discarded by the statutory discount. H = 1 would describe a market compensating inside the
ecological area of the loss. H less than 1 means the statute is classifying part of what the
market delivers as spatially risky and writing it down.

Estimator, deterministic with no randomness in the recovery itself. For each parcel, the
register's printed precision (units to 2 dp, hectares to 4 dp) bounds the product of gross
density and multiplier inside a closed interval for every allocation; the candidate density is
swept over all interval endpoints and the one covering the most allocations with some rung of
the statutory ladder is taken, ties broken towards the highest mean multiplier, which is
conservative because it shrinks the estimated discount. Parcels never sold alone are then
identified from the residual units of allocations whose other parcels are already known,
iterated to a fixed point (5 passes, 121 further parcels, 524 densities in total). An
allocation is resolved only if the interval implied by the register's own precision, propagated
through the interval-identified densities, contains a rung.

Analysis sample: 1687 of 2419 allocations (69.7 per cent), carrying 1325.80 of the register's
2724.72 credited area units (48.7 per cent), across 158 gain sites. Of the resolved, 138 had
more than one feasible rung and were given the highest, again the conservative direction.
Unresolved: 298 allocations off the ladder, 221 whose parcel densities are not identified, and
213 that carry no area units at all.

---

## Finding 1 (headline): the recovered statutory ratio is 0.887, and it is not identified as a spatial risk multiplier

| quantity | value | 95 per cent CI |
|---|---:|---|
| H, credited-unit-weighted mean multiplier | 0.8872 | [0.8382, 0.9306] |
| P, spatial risk premium | 1.1918 | |
| W, wedge in biodiversity units | 254.32 | |
| credited area units in the sample | 1325.80 | |
| gain-site value conveyed | 1580.12 | |

The interval is a 4000-draw bootstrap resampling whole gain sites, 158 clusters, standard error
0.0243. It carries the sampling uncertainty in which sites are on the register; measurement
error in the recovered multiplier is the business of the attack below, not of this interval.

The market's position on its own statutory hierarchy:

| rung | allocations | share of allocations | credited units | share of units | conveyed ha | share of ha |
|---:|---:|---:|---:|---:|---:|---:|
| 1.00 | 1028 | 60.9% | 892.45 | 67.3% | 178.97 | 61.6% |
| 0.75 | 395 | 23.4% | 268.55 | 20.3% | 57.91 | 19.9% |
| 0.50 | 264 | 15.6% | 164.80 | 12.4% | 53.74 | 18.5% |

39.1 per cent of allocations and 32.7 per cent of credited units carry a discount; 12.4 per
cent of credited units sit on the bottom rung, which is the statute's own finding that the
compensation is neither in nor next to the ecological area of the loss. The wedge is 16.1 per
cent of everything conveyed: for every unit of credit a development receives from this market,
1.19 units of gain-site biodiversity value change hands. At the sample's 0.2192 conveyed
hectares per credited unit, the wedge is equivalent to 55.75 hectares of the 290.61 hectares
conveyed.

## Finding 2 (attack one): the ladder is not an artefact of a flexible fit. SURVIVED

Three rungs and a free density per parcel is a lot of freedom against numbers printed to two
decimal places. The attack is that any three-rung ladder would fit, so H measures the estimator
and not the market. Four tests, all in `code/09_ladder_attack.py`.

Permutation placebo. Moving whole trades between parcels at random, 200 draws, destroys the
fit: the exact-reproduction rate falls from 0.9224 to a mean of 0.6257, with a 95th percentile
of 0.6356 and a maximum over all 200 draws of 0.6424. p = 0.000.

Ladder profile. Refitting with {1, x, y} over 53 candidate pairs, the statutory pair is the
unique argmax and wins by a clear margin:

| rung 2 | rung 3 | reproduction rate |
|---:|---:|---:|
| 0.75 | 0.50 | 0.9224 |
| 0.75 | 0.45 | 0.8737 |
| 0.75 | 0.55 | 0.8648 |
| 0.60 | 0.45 | 0.8600 |
| 0.75 | 0.65 | 0.8593 |

> WITHDRAWN CLAIM, quoted here as the record of its withdrawal:
The data pick 0.75 and 0.50 out of the grid without being told them. Nothing near 0.87 or 0.91,
which is where a buyer-varying strategic significance multiplier would have shown up, comes
close.

Rung necessity. A one-rung model reproduces 0.6802 of allocations, {1, 0.75} reproduces 0.8346,
{1, 0.5} reproduces 0.7502, the statutory {1, 0.75, 0.5} reproduces 0.9224, and adding a
fictitious fourth rung at 0.25 buys 0.0007. The ladder has exactly the three rungs the statute
has and no more.

Rounding. Restricting to allocations whose printed precision leaves little relative
uncertainty, the fit holds and the placebo does not:

| relative precision better than | n | reproduction rate | placebo mean |
|---:|---:|---:|---:|
| 5 per cent | 843 | 0.8873 | 0.5339 |
| 2 per cent | 534 | 0.8764 | 0.5437 |
| 1 per cent | 342 | 0.8743 | 0.5643 |
| 0.5 per cent | 195 | 0.8667 | 0.6219 |

## Finding 3 (attack two, part one): the recovered quantity really is the spatial multiplier. SURVIVED

The attack is that within-parcel variation in units per hectare comes from something else
buyer-specific, most plausibly the metric's temporal discount for habitat created in advance,
in which case H is a number about timing dressed as a number about space.

The hard falsification. Where the gain site lies inside the buyer's own district the statute
forces the top rung, with no discretion and no dependence on NCA. There are 367 such
allocations carrying 357.94 credited units. The recovered multiplier is 1.00 for 99.18 per cent
of them and 99.94 per cent of their units. The three exceptions all sit at 0.75. A quantity
that were really a temporal artefact would have no reason to obey a district boundary.

Concordance with the full statutory rule. Building the required rung from the register's
geography, using the district of the gain site, its National Character Area, the set of NCAs
sampled inside the buyer's authority, and neighbour relations for both, gives 1644 allocations
with both a recovered and a required rung:

| required rung | recovered 0.50 | recovered 0.75 | recovered 1.00 | mean recovered |
|---:|---:|---:|---:|---:|
| 0.50 | 237 | 32 | 113 | 0.669 |
| 0.75 | 20 | 226 | 153 | 0.833 |
| 1.00 | 2 | 118 | 743 | 0.965 |

Exact concordance is 73.36 per cent of allocations and 80.56 per cent of credited units, with
Cohen's kappa 0.5451 and correlation 0.6385, and the mean recovered rung rises monotonically
across the required rungs. Only 2 of 863 allocations that the geography puts on the top rung
were credited at the bottom.

Distance gradient. A spatial multiplier must fall with distance; a temporal artefact need not:

| distance from permitting district centroid to gain site | n | credited units | H | share of allocations at rung 1.00 |
|---|---:|---:|---:|---:|
| under 10 km | 197 | 185.37 | 0.999 | 98.5% |
| 10 to 25 km | 441 | 396.02 | 0.964 | 74.2% |
| 25 to 50 km | 405 | 327.61 | 0.902 | 66.9% |
| 50 to 100 km | 285 | 199.65 | 0.860 | 47.0% |
| 100 to 200 km | 173 | 136.83 | 0.653 | 30.6% |
| over 200 km | 143 | 67.03 | 0.613 | 21.0% |

The final column is the share of allocations, not of credited units, on the top rung
(`share_m1` in `results/ladder_attack.json` is `(m==1).mean()`, an unweighted row
fraction). The credited-unit-weighted top-rung share is not monotone across these bands
(99.5, 85.8, 63.7, 56.8, 17.8, 22.4 per cent) and is not the quantity shown. H itself is
credited-unit-weighted throughout. Spearman correlation of the recovered multiplier with
distance is -0.5209.

## Finding 4 (attack two, part two): the resolved half is selected on size. WEAKENED

This is where the headline loses ground, and it loses it honestly.

Resolution is strongly related to how large the allocation is, because large allocations draw
on several parcels at once and are harder to pin down. Across deciles of credited units the
resolution rate falls from 0.9685 in the smallest decile to 0.5068 in the largest, whose median
allocation is 5.00 units. The 51.3 per cent of the register's credited area units that do not
resolve are therefore not a random half.

Three things keep this from being fatal, and one thing keeps it from being harmless.

The recovered multiplier is close to flat in allocation size. Across deciles of credited units
within the resolved sample the unweighted mean multiplier moves only between 0.827 and 0.894,
and its Spearman correlation with log credited units is +0.0902. Whatever selects allocations
into the resolved sample does not obviously select on the thing being measured.

The unresolved half is not further away. Its median distance is 29.87 km against 34.61 km for
the resolved half, and its mean statutorily required rung is 0.855 against 0.823. If anything
the unresolved trades are slightly more local, which would pull H up rather than down.

H is not the property of one broker. Dropping each of the ten largest responsible bodies in
turn moves H only between 0.8725 and 0.9144.

What does bite is that the point estimate moves materially across defensible cuts:

| cut | credited units | H | premium P |
|---|---:|---:|---:|
| within-parcel identified only (parcels with at least two buyers) | 817.11 | 0.8343 | 1.2841 |
| headline, directly recovered | 1325.80 | 0.8872 | 1.1918 |
| geography-imputed over the whole register (98.3 per cent of units) | 2678.59 | 0.9062 | 1.1417 |

Assumption-free bounds over the unresolved units, putting all of them on the bottom rung and
then all of them on the top, give H in [0.6884, 0.9451]. Under missing at random it is 0.8872
by construction. In the premium currency the same bounds put over-delivery between 60.7 per
cent (all unresolved on the bottom rung, premium 1.6068) and 9.3 per cent (all unresolved on
the top rung, premium 1.0933); the premium exceeds one at both extremes.

Applying the standing rule that the least favourable defensible cut goes in the abstract, the
coverage cut to carry is H = 0.9062 with premium 1.1417, the geography-imputed estimate
covering 98.3 per cent of the register's credited area units. On that cut developments are
conveyed 14.2 per cent more gain-site biodiversity value than they are credited with, against
19.2 per cent on the directly recovered sample and 28.4 per cent where the multiplier is
identified strictly within parcel. The 14.2 per cent is the least favourable of the three
coverage cuts, not a hard floor: it rests on imputing the unresolved half within its statutory
tier, and the assumption-free bound puts over-delivery as low as 9.3 per cent when every
unresolved unit is placed on the top rung. What is robust is the direction. The premium exceeds
one on all three cuts and at both assumption-free bounds, so the sign is not in question; the
magnitude is 14.2 per cent under the geography imputation and at least about nine per cent with
no imputation at all.

Combined outcome recorded in `results/ladder_attack.json`: WEAKENED. Both falsification attacks
were survived cleanly; the selection attack moved the headline from 0.887 to 0.906 and widened
the honest range to 0.834 to 0.906.

## Finding 5: who pays the discount

Not evenly. By destination the discount is concentrated on urban receiving districts, H 0.8646
against 0.9088 for rural, which is the opposite sign to what a naive reading of the retired
deprivation headline would suggest and is worth stating for that reason. By origin the
difference is small, H 0.8819 for urban permitting districts against 0.8968 for rural.

By supplier the spread is large. Among the ten largest responsible bodies in the resolved
sample:

| responsible body | allocations | credited units | H | share of units on the bottom rung |
|---|---:|---:|---:|---:|
| RSK Biocensus | 784 | 542.22 | 0.9085 | 4.6% |
| Harry Ferguson Holdings | 236 | 234.96 | 0.7610 | 42.7% |
| Wigan LPA | 16 | 64.26 | 0.9819 | 0.0% |
| South Norfolk LPA | 92 | 54.51 | 0.8555 | 12.2% |
| North Yorkshire LPA | 51 | 45.42 | 0.8913 | 1.1% |
| County Durham LPA | 15 | 42.85 | 0.9977 | 0.1% |
| Elmbridge LPA | 44 | 30.98 | 0.6862 | 56.5% |
| Vale of White Horse LPA | 17 | 29.88 | 0.9827 | 3.2% |
| South Downs National Park LPA | 69 | 27.51 | 0.8878 | 1.9% |
| West Oxfordshire LPA | 4 | 25.45 | 1.0000 | 0.0% |

Two business models are visible in the same register. Most suppliers sell locally at the top
rung. Harry Ferguson Holdings and Elmbridge sell nearly half their units at the statute's
bottom rung, which is a national market in long-distance compensation operating legally inside
a regime designed to discourage it.

By destination, Redcar and Cleveland, the register's largest net importer, runs at H 0.6532 on
127.60 credited units, while County Durham (0.9956) and Sheffield (0.9977) receive almost
entirely local demand.

84 of the 158 resolved gain sites sell at more than one rung and 41 sell at all three. The same
hectare of habitat is worth twice as much to a neighbouring development as to a distant one,
and the register shows suppliers routinely serving both.

## Finding 6: the trades themselves

Bottom-rung trades run a median of 167.94 km with a maximum of 486.56 km. Top-rung trades run a
median of 24.04 km, a 90th percentile of 85.67 km and a maximum of 467.22 km. That the top rung
can extend to 467 km is not an error: an NCA is a large object and the statute credits it
without a distance limit, so a development can compensate the length of England away and still
be treated as compensating inside the ecological area of its loss.

## Finding 7: the register's ledger reconciles, and its supply is barely used

Two audits of the register as an accountability instrument, neither of which needs the ladder.

Ledger integrity. Summing every allocation of every habitat parcel against the parcel's
registered size, 994 of 6482 registered improvement parcels have at least one buyer. Seven
parcels on seven sites are sold beyond their registered size at zero tolerance, with a total
excess of 0.4089 hectares; at a 0.1 per cent tolerance only two parcels remain, holding 0.4081
of that excess, so five of the seven are rounding. The register's own arithmetic essentially
reconciles, which is a positive finding and one that had not been checked.

Utilisation. Parcels that have any buyer at all have sold 29.3 per cent of their registered
size, and 5488 of 6482 improvement parcels have no buyer whatsoever. This is a market with a
large unsold overhang, consistent with the 33.4 per cent of registered hectares recorded
earlier as banked supply with no allocation.

## Finding 8: independent validation of the recovered densities, and its limits

The estimator never sees habitat type or condition, so the recovered gross densities can be
checked against the statutory metric's own scores. Across 524 recovered parcels the Spearman
correlation of density with distinctiveness times condition is 0.1879, rising to 0.4411 once
the statutory technical-difficulty multiplier for creation or enhancement is included, which is
the fair comparison because the metric applies it. Median recovered density is 2.81 units per
hectare in the Low band (n = 3), 5.42 in Medium (368), 3.37 in High (68) and 6.67 in Very High
(85); the non-monotonicity at High is expected, because high-distinctiveness habitats carry the
harshest difficulty and temporal multipliers. Recovered densities span 1.47 at the 5th
percentile, 5.38 at the median and 9.71 at the 95th.

This is a partial validation and is reported as such. It is weaker evidence than Finding 3 and
is not load-bearing for anything.

---

## Provenance, caveats and known limits

Sample construction. The register is a census of the off-site segment, not a sample. All 312
sites and 2419 allocations enter the panel. The resolved sample is the 1687 allocations whose
multiplier the register's own arithmetic pins to a rung; it holds 48.7 per cent of credited
area units and 158 of the 189 sites that have any allocation. The selection into it is
size-related and is measured in Finding 4 rather than argued away.

The identifying assumption. The recovery rests on the gross unit density of a habitat parcel
being the same for every buyer, so that the only within-parcel variation in credited units per
conveyed hectare is the spatial multiplier. In the statutory metric the terms that could break
this are strategic significance and the temporal discount. Strategic significance is assessed
against the local strategy covering the gain site, which is buyer-invariant, and the ladder
profile in Finding 2 shows no support for rungs at 0.87 or 0.91 where a buyer-varying strategic
significance would appear. The temporal discount is the live risk; Finding 3 is the argument
against it, and it is an argument from three independent directions rather than an assumption.

Rounding. The register prints credited units to two decimal places and allocated hectares to
four. Every interval in the estimator is built from that precision explicitly rather than from
a chosen tolerance, and Finding 2 repeats the fit on progressively better-measured subsamples.
For very small allocations rounding is a large relative error; those allocations resolve most
easily and contribute least to a unit-weighted mean, which is the right way round.

The statutory requirement is only partly observable. The register locates a development to its
planning authority, not to a point, so the impact's NCA is unobservable and is replaced by the
set of NCAs sampled inside the authority using its LSOA population-weighted centroids, a mean
of 2.73 NCAs per district over 296 districts. That set is generous, which makes the top rung an
upper bound and any recovered discount on a nominally top-rung pair the conservative direction.
It is also population-weighted, so a sparsely populated corner of a district may contribute no
sample point and its NCA may be missed, which would make a required rung too harsh. The 113
allocations credited at 1.00 where the geography requires 0.50 are therefore reported as a
discrepancy to be explained, not as a finding of non-compliance. Establishing which they are
needs the development's point location from the planning record, which is a later gate.

Geography. Gain sites are placed by point-in-polygon: 188 of the 189 allocated sites fall
inside an NCA polygon and one falls outside every one of them. District and NCA neighbour
relations are built by vertex proximity at 250 m and 500 m against generalised boundaries, so
relations along very short shared edges may be missed. LSOA 2011 centroids are assigned to 2024
districts as in the original panel, where 6 of 34753 took a nearest-district fallback.

Uncertainty. The headline interval is a 4000-draw cluster bootstrap resampling whole gain
sites, because allocations within a site share a location, an owner and a habitat stock. The
permutation placebo uses 200 draws. Both use SEED = 0 and no wall-clock input.

What this design cannot support.

- No causal claim. The register is a census of realised allocations with no counterfactual
  market, so nothing here identifies the effect of the mandate or of the multiplier itself.
- No compliance verdict. The recovered rung can be compared with the rung the observable
  geography requires, but the geography is observable only at authority level, so a mismatch is
  a discrepancy and not a finding of misapplication.
- No claim about the habitat destroyed. The development-side loss is not in the register and is
  not published nationally.
- No pricing claim. The register publishes no price anywhere, at site or allocation level.
- No time series. Every record carries the same extract timestamp and start dates are present
  for only 132 of 312 sites, so nothing about the sequencing of trades is observable, including
  the allocation dates that the temporal-discount confound would need.
- No claim about hedgerow or watercourse units. The recovery here is on area units, which are
  98.1 per cent of the register's allocated total; hedgerow and watercourse allocations are
  separate currencies with far fewer multi-buyer parcels.
- No claim about on-site delivery or statutory credits, both outside the register's frame.

## Where the attack leaves the paper

The abstract can be carried by this statistic, at the least favourable coverage cut and with
the range stated. England's statutory biodiversity market is running at a spatial risk
multiplier of 0.906 on the least favourable of three coverage cuts, so developments are
conveyed 14.2 per cent more gain-site biodiversity value than they are credited with; on the
directly recovered sample the figure is 0.887 with a 95 per cent interval of [0.838, 0.931] and
a premium of 1.19, and on within-parcel identified trades alone it is 0.834 with a premium of
1.28. The 14.2 per cent is the least favourable of the coverage cuts, not a hard floor; the
direction holds to a floor of about nine per cent under assumption-free bounds. 39.1 per cent
of allocations and 32.7 per cent of credited units carry a statutory discount, and 12.4 per
cent of credited units sit on the bottom rung, where the statute's own finding is that the
compensation is neither inside nor next to the ecological area of the loss.

Three things make this a different paper from the one that was overturned. The quantity is
recovered rather than assembled from an external index, so there is no third variable to
decompose it into. The recovery is validated against a rule the estimator never saw, agreeing
with the statutory in-district requirement on 99.2 per cent of the 367 allocations where that
requirement binds. And the statutory ladder is identified from the data rather than imposed on
them: over 53 candidate ladders the data pick 0.75 and 0.50, and a fourth rung adds nothing.

The remaining exposure is coverage, not identification. Half the register's credited units do
not resolve, the unresolved half is systematically the larger allocations, and the honest range
across defensible cuts is 0.834 to 0.906. Narrowing it needs either the development's point
location from the planning record, which would let the statutory rung be assigned directly to
every allocation, or a longer run of daily register snapshots, which would let the temporal
confound be tested rather than argued against. Both are G3 items. Neither is needed for the
claim as stated.

---

## Red-team corrections (review round one)

Computed by `code/9x_redteam_fixes.py`, written to `results/redteam_fixes.json`. One
verifier pass and two referee reports were run against the frozen artefacts. The verdict
was minor issues only; the headline holds and reproduces byte-identically. Every number
below was recomputed from `data/processed/geo_tiers.parquet` and `ladder_all.parquet`;
nothing in the headline pipeline was re-estimated.

Framing (referee one, central objection). The paper originally sold the wedge as a
discovery of over-delivery. A positive wedge is the mechanical consequence of any binding
discount, so its existence is guaranteed and is not the finding. The contribution is
reframed throughout as measuring how hard the statutory spatial-risk ladder bites on the
realised market: which rung each trade lands on, how often each rung binds, the realised
multiplier distribution, and its incidence across suppliers. Title, abstract and discussion
are rewritten; every number is unchanged.

F1, distance-gradient top-rung share (verifier). Table 6's final column is
`(m==1).mean()`, the share of ALLOCATIONS at rung 1.00, not of credited units, though the
manuscript body called it a unit share. Relabelled to "share of allocations at rung 1.00"
in both documents; the displayed values are unchanged and correct as allocation shares. The
credited-unit-weighted top-rung share, recomputed, is 99.5, 85.8, 63.7, 56.8, 17.8, 22.4
per cent across the six bands, which is not monotone and is therefore not the cleaner
quantity to display; H itself is credited-unit-weighted throughout.

F2, bottom-rung allocation share (verifier). 264/1687 = 15.649 per cent, which is 15.6 per
cent to one decimal. The manuscript's 15.7 was a double-rounding of the 4dp value 0.1565.
Corrected to 15.6 in Table 2 and Section 2 of the manuscript and the rung table here.

F3, Table 8 completeness (verifier). The caption reads "ten largest responsible bodies" but
seven were shown. The three omitted (Vale of White Horse 29.88 units H 0.983, South Downs
National Park 27.51 units H 0.888, West Oxfordshire 25.45 units H 1.000) are now listed in
both documents. Every value already shown was correct.

> WITHDRAWN CLAIM, quoted here as the record of its withdrawal:
F4, the "at least 14.2 per cent" floor (verifier and both referees). The 14.2 per cent is
the premium of the geography-imputed cut and is the least favourable of the three coverage
cuts, so it satisfies the standing rule as applied to cuts. It is not a hard floor across the
paper's own assumption-free bounds. In the premium currency the paper actually uses,
over-delivery = P - 1, the bounds run from 60.7 per cent (all unresolved on the bottom rung,
P = 1.6068) to 9.3 per cent (all unresolved on the top rung, P = 1.0933). The hard-floor
"at least 14.2 per cent" language is dropped in the abstract, results, discussion and
conclusion and replaced with: 14.2 per cent on the least favourable coverage cut, at least
about nine per cent under assumption-free bounds, and a direction (P greater than one) that
survives every cut and both bounds. Note: the verifier stated the assumption-free floor as
5.8 per cent, which is 1/H_hi - 1 rather than P - 1; the paper's currency is P - 1, so the
correct floor is 9.3 per cent. The sign point the verifier made is unaffected.

F5, the interval's effective clusters (referee two). The 95 per cent interval carries
site-membership sampling only, not measurement or coverage error. Unit weight is
concentrated, the largest importing site holding 9.6 per cent of resolved units and the top
ten 34.3 per cent, so the effective number of clusters is about 43 by Kish's measure, not
the nominal 158. Dropping any one of the ten largest sites keeps H in [0.882, 0.912]. Stated
in Section 4.3 of the manuscript.

Jensen note (referee two). P = 1.19 is the credited-unit-weighted mean of 1/m and exceeds
1/H = 1.13 by Jensen's inequality. A one-line note is added in Section 5.1 so the 0.887
multiplier and the 1.19 premium are not read as inconsistent.

Standing-rule re-verification. Every range in the paper, with the abstract carrying the
least favourable end: H across the three coverage cuts [0.834, 0.906], abstract carries
0.906 (least favourable); premium across the three cuts [1.14, 1.28], abstract carries 1.14
(smallest over-delivery); H assumption-free bounds [0.688, 0.945], direction below one at
both ends; premium assumption-free bounds [1.093, 1.607], floor 9.3 per cent stated; headline
95 per cent interval [0.838, 0.931]. The abstract no longer states a hard floor it cannot
support and quotes the least favourable coverage cut throughout.
