# How Hard the Statutory Spatial Risk Ladder Bites in England's Biodiversity Market: A Multiplier Recovered from the Register's Own Arithmetic

Target journal: Ecological Economics (ladder: Ecological Economics; Land Use Policy; Global Environmental Change; People and Nature)
Manuscript type: Research article (census-scale register audit)
Status: Draft at G3, revised after red-team round one (reframed to the realised bite of the spatial-risk ladder; premium restated with its assumption-free bounds; verifier mislabels corrected)

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Mandatory Biodiversity Net Gain has required qualifying developments in England to deliver a ten per cent net gain since February 2024, with off-site compensation recorded in a public register. The Statutory Biodiversity Metric writes down off-site units by a spatial risk multiplier of 1.00, 0.75 or 0.50, according to how far compensation sits from the ecological area of the loss, but the register does not publish the multiplier. We recover it parcel by parcel from the register's own arithmetic: because a fixed gain-site parcel has one buyer-invariant unit density, the ratio of credited units per conveyed hectare across two buyers of the same parcel is the ratio of their multipliers. The method needs no development point location and resolves 1,687 of 2,419 allocations across 158 gain sites. What we measure is how hard the spatial-risk ladder actually bites on the realised market: which rung each trade lands on, how often each rung binds, and the credited-unit-weighted mean multiplier it produces. The discount binds on 39.1 per cent of allocations and 32.7 per cent of credited units, with 12.4 per cent of units on the bottom rung, and the realised market runs at a credited-unit-weighted mean multiplier of H = 0.887 (95 per cent interval 0.838 to 0.931), falling to 0.834 on trades identified strictly within parcel and rising to 0.906 when imputed across 98.3 per cent of credited units. In economic form the multiplier is a spatial risk premium: because the discount binds, developments convey more gain-site biodiversity value than they are credited with, by 14.2 per cent on the least favourable of three coverage cuts and 19.2 per cent on the directly recovered sample. The direction is robust even to assumption-free bounds, under which the premium floor is about nine per cent; whether the wedge is the intended price of distance or unpriced over-delivery the register cannot say. A permutation placebo confirms that the register's actual grouping of trades into parcels, and not a random one, reproduces the statutory ladder (p = 0.000); a free refit over 53 candidate ladders recovers the statutory 0.75 and 0.50 unprompted; and a hard in-district falsification agrees with the statute on 99.2 per cent of the 367 allocations where it binds. We report in full an abandoned first design, a deprivation shift of +2.80 percentile points that a rural-urban decomposition dissolved, as a limit of what the register can support.

## 1 Introduction

Mandatory Biodiversity Net Gain (BNG) became law for major developments in England in February 2024 under the Environment Act 2021 [1]. Every qualifying development must now deliver a measurable ten per cent net gain in biodiversity, and where that gain cannot be delivered on site the development purchases off-site biodiversity units, whose supply is recorded in a public Biodiversity Gain Sites Register operated by Natural England [2]. The register is open, updated daily, and published under the Open Government Licence. It records, for every gain site, a grid reference, a size, one or more responsible bodies, the baseline and improvement habitats with their type and condition, and the allocations of units to named developments identified by their local planning authority and planning reference. It is, in short, a census of the off-site segment of a statutory nature market that did not exist two years ago.

Off-site units are not counted at face value. The Statutory Biodiversity Metric, the workbook that converts habitat area, condition and other attributes into biodiversity units, applies a spatial risk multiplier to any unit delivered away from the impact [3]. The multiplier takes one of three values. A unit compensated inside the local planning authority boundary or National Character Area of the impact site is credited in full, at 1.00. A unit compensated outside that authority or Character Area, but in a neighbouring one, is discounted to 0.75. A unit compensated outside the impact authority or Character Area and outside their neighbours is discounted to 0.50. The multiplier is the statute's instrument for discouraging the compensation of a habitat loss with a gain a long way from where the loss occurred, and it is the only term in the off-site unit calculation that depends on the identity of the buying development rather than on the land being sold.

The register does not publish this multiplier. It publishes the units credited to each development and the hectares of each named gain-site parcel conveyed to it, but not the discount that the metric applied in between. The realised position of the market on its own statutory hierarchy, and the biodiversity value that the hierarchy writes off, are therefore latent in the register rather than reported by it. This paper recovers them.

The gap this addresses is narrow and specific, and it is important to say at the outset what is and is not new. When mandatory BNG was designed, the entire published literature on its spatial and distributional consequences was ex-ante: normative arguments that offsets tied to a development's own location would underserve the most nature-deprived communities [4], and a broader case that a credible offset register must expose enough structure to be audited for no net loss [5]. Since then the first ex-post audits have begun to appear. Closest to this work, Duffus, zu Ermgassen, Grenyer and Lewis [6] audit the same register over an overlapping window and already publish a realised spatial-penalty distribution, reporting that a large share of developments incurs no penalty and a further large share incurs the full penalty. The bare descriptive observation that much of the realised off-site market sits on the discounted rungs is therefore no longer novel, and we do not claim it.

What survives as a contribution is not the descriptive distribution but the method that recovers it and a measure of how hard the statute's spatial-risk ladder actually bites on the realised market. Duffus et al. assign each development's rung from its observed geography, hand-digitising development red-line boundaries, which caps their first-year sample at 76 developments. We instead invert the register's own credited-units-per-conveyed-hectare arithmetic to recover the buyer-specific multiplier parcel by parcel, which needs no development point location and therefore scales to 1,687 allocations across 158 gain sites. The recovered quantity is then validated against a statutory rule the estimator never sees. From it we report the credited-unit-weighted mean multiplier of the realised market and, as two economic readings of the same object, the spatial risk premium and the wedge, the gain-site biodiversity value that developments convey and that the statutory discount then writes off. These are three forms of one quantity, not three separate findings. A wedge is the mechanical consequence of any binding discount, so its existence is guaranteed the moment any trade lands below the top rung and is not itself the result; what is measured is its magnitude, how often each rung binds, and its concentration in identifiable suppliers. The contribution lives in identification and in measuring the realised bite of the ladder, not in a first look at the register or in a claim that the market over-delivers.

The paper also carries, in full and without repair, an abandoned first design. Our first candidate headline was a biodiversity-unit-weighted shift in district deprivation between where development destroys habitat and where compensation is registered, in the spirit of the ex-ante warnings [4]. That statistic was real in the data but did not survive its own attack, because deprivation in England is urban while land for habitat creation is rural, so a rural-urban composition term accounted for the entire shift. We retired it and asked a different question of the same open data, one for which no comparable mechanical confound exists. Reporting the retired design is not incidental; it is a statement of what a register observed only at authority granularity can and cannot support.

The remainder of the paper is organised as follows. Section 2 positions the work against the nearest neighbours and reconciles our numbers with theirs. Section 3 describes the register and the auxiliary layers. Section 4 sets out the recovery estimator and the three economic quantities. Section 5 reports the headline and the pre-specified attack it was put through, prominently and including where it was weakened, and then the supporting findings and the abandoned design. Sections 6 and 7 discuss and conclude.

## 2 Related work and position

The literature this paper extends falls into three groups.

The first is the ex-ante, pre-mandate literature that framed BNG's spatial-equity risks before any register existed. Jones and colleagues [4] argued that offsets tied to a development's location, or minimised on cost, would tend to relocate compensating nature away from the disadvantaged communities that bear the development, and that seeking better outcomes for local people requires attention to where compensation lands. This is the intellectual ancestor of our own retired deprivation design, and we treat it as such. zu Ermgassen and colleagues [8], analysing early-adopter jurisdictions before the statutory market, found that early adopters delivered the great majority of their units on site, which is the demand-side context explaining why the off-site segment we audit is small and selected; Rampling and colleagues [9] document the governance gaps in that early-adopter period. Kujala and colleagues [5] set the standard for what an offset register must expose to be auditable for no net loss. Our recovery operationalises exactly the kind of audit that standard calls for, on the statutory register rather than on a simulation.

The second group is the emerging ex-post audit of the live register, and here the positioning must be explicit because the nearest neighbour is already public and its authors are the most likely referees. Duffus, zu Ermgassen, Grenyer and Lewis [6], in a preprint not yet peer reviewed, use the same Biodiversity Gain Sites Register over an overlapping window, with a headline about habitat diversity and the very low realised demand for off-site units. Their secondary spatial result already reports the realised penalty distribution, with a large share of developments at no penalty and a further large share at the full discount, recovered by hand-digitising each development's red-line boundary and reading the rung from observed geography. Two things separate our work from theirs, and neither is the descriptive distribution. First, method: they read the rung from geography, which ties them to the developments whose boundaries can be digitised and caps their first-year sample; we read the multiplier from the register's unit arithmetic, which ties us instead to the parcels that have more than one buyer and scales across the register. Second, quantities: they treat the penalty as one secondary paragraph and stop at a distribution over developments, whereas we compute a credited-unit-weighted mean multiplier, a premium and a value wedge, none of which appears in their work or in any prior offset-market paper.

The two distributions must also be reconciled numerically, because a referee who does not see the reconciliation will read one as contradicting the other. Duffus et al. report their penalty distribution unweighted, over developments, in the first year of the register. We report ours weighted by credited biodiversity units, over allocations, across a longer window. On our unit-weighted basis, 12.4 per cent of credited units and 15.6 per cent of allocations sit on the bottom rung, against their larger development-count share at the full penalty. The gap is not a disagreement about the market; it is the difference between counting developments in year one and weighting credited units over a longer run, in which the many small local trades that dominate development counts contribute little unit weight. Both descriptions are consistent with the same register.

The third group is a smaller and directly relevant set: our companion concern about which habitats the metric incentivises. Miles, Duffus, Bull and zu Ermgassen [7] simulate habitat transitions in the statutory metric and conclude that investment is directed towards common, easy-to-create habitats rather than towards habitats of national importance. That result overlaps only our non-headline validation of recovered densities against distinctiveness, and it is a simulation of the metric rather than an audit of the register, but it is the right comparator for the distinctiveness material in Section 5.

Internationally, the precedent for auditing a statutory offset register spatially is set in the United States and Australia. Empirical analyses of wetland mitigation banking characterise service areas, trading ratios and distance-based redistribution in a mature offset market [10], and a Western Australian offsets-register case study documents how a statutory scheme can relocate nature away from people [11]. These are the comparator literatures for the idea of spatially auditing a realised offset market, but none inverts a register's own unit arithmetic to recover a buyer-specific realised multiplier, which is the methodological point of difference.

The positioning that follows is deliberate. The distinctive edge of this work is econometric, identification from arithmetic and a measure of how hard the statutory ladder bites on the realised market, rather than a first descriptive look at the register, which has been taken. The natural home is therefore a venue where the method is the contribution and the descriptive spatial result is a cited input rather than a competitor, which is why the target ladder leads with Ecological Economics and Land Use Policy ahead of the conservation-science outlets where differentiation from the nearest neighbour would have to carry the abstract.

## 3 Data

### 3.1 The register

The lead dataset is the Biodiversity Gain Sites Register [2], taken as a single extract stamped 2026-07-17 and downloaded on 2026-07-20. The extract holds 312 gain sites and 2,419 development-to-site allocations. Every site carries a grid reference and a size, totalling 9,871.6 hectares and ranging from 0.01 to 537.4 hectares. Of the 312 sites, 189 are linked to at least one development and 123 are banked supply not yet allocated. The 2,419 allocations name 2,126 distinct developments and carry 2,724.72 area units, 39.41 hedgerow units and 13.59 watercourse units. All recovery in this paper is on area units, which are 98.1 per cent of the register's allocated total; hedgerow and watercourse units are separate currencies with far fewer multi-buyer parcels and are out of frame.

The register carries both sides of the habitat trade. Baseline (lost) habitat is recorded in 6,920 rows across 94 distinct types, and improvement (created or enhanced) habitat in 6,482 rows across 74 types, split 3,688 Creation and 2,793 Enhanced. Improvement habitat is organised into parcels: there are 4,969 improvement area parcels, of which 994 have at least one buyer. Registration or start date is present for only 132 of the 312 sites in this single snapshot, so the sequencing of trades is not observable and nothing here is a time series.

### 3.2 Auxiliary layers and geography

Four auxiliary open layers are joined, all pulled 2026-07-22: the Statutory Biodiversity Metric workbook [3], from which the spatial multiplier rungs are read directly out of the metric's own sheet rather than quoted from memory; Office for National Statistics 2024 district boundaries and the district-to-planning-authority lookup; ONS Lower Layer Super Output Area 2011 population-weighted centroids and the ONS rural-urban classification; and Natural England's 159 National Character Areas [2]. The English Indices of Deprivation 2019 at LSOA are joined for the retired deprivation design only [12].

Geography is done without geopandas or pyproj. Every layer is requested in the British National Grid (EPSG:27700) and the point-in-polygon work is an even-odd ray cast in pure Python, so no reprojection happens anywhere. Neighbour relations between districts and between Character Areas are built by hashing boundary vertices to a grid. This gives a mean district neighbour degree of 5.40 (median 5, maximum 15) and a mean Character Area neighbour degree of 5.02. The only two English districts with no land neighbour are the Isle of Wight and the Isles of Scilly, which is the correct answer and is the check that the neighbour build works. Of the 189 allocated sites, 188 fall inside a Character Area polygon and one falls outside every one of them.

The development side is observed only at the granularity of its local planning authority, not as a point. All 2,419 allocations carry an authority and a planning reference. Of these, 2,350 place to a single ONS district and enter the geolocated panel; 69 name a planning authority that spans several districts, such as a county council or a national park, and cannot be placed to one district, so they are held out of the geolocated analysis. The impact's Character Area is therefore unobservable and is replaced, where geography is needed, by the set of Character Areas sampled inside the authority using its LSOA population-weighted centroids, a mean of 2.73 Character Areas per district over 296 districts. This set is generous by construction, which makes the top rung an upper bound and any recovered discount on a nominally top-rung pair the conservative direction.

### 3.3 Market structure

The supply side is moderately concentrated. On the US Department of Justice bands, the Herfindahl index by site count is about 800, in the unconcentrated range, with the largest responsible body holding 26.0 per cent of sites and the top five holding 42.9 per cent. Weighted by allocated units the picture is more concentrated: the largest body accounts for 37.3 per cent of allocated units and the top five for 67.1 per cent, while the single largest gain site accounts for 6.9 per cent of allocated units. This concentration is not the object of the paper, but it matters for the supplier-level decomposition in Section 5, where two distinct business models turn out to sit inside the same register.

### 3.4 The analysis sample

The multiplier resolves for 1,687 of the 2,419 allocations, or 69.7 per cent by count. These carry 1,325.80 of the register's 2,724.72 credited area units, or 48.7 per cent by unit, across 158 gain sites. The register is a census of the off-site segment, not a sample, so this is coverage of a population rather than sampling from one, and the selection into the resolved set is measured in Section 5 rather than argued away. Of the 732 allocations that do not resolve, 298 sit off the ladder, 221 have parcel densities that are not identified, and 213 carry no area units at all. Of the resolved allocations, 138 admitted more than one feasible rung and were assigned the highest, which is the conservative direction because it shrinks the estimated discount.

## 4 Method

### 4.1 The identifying idea

A gain-site parcel is a fixed piece of land with a fixed habitat type, condition, strategic significance, technical difficulty and time to target condition. In the Statutory Biodiversity Metric these attributes fix the parcel's undiscounted unit density, the biodiversity units per hectare that the parcel yields before any buyer-specific adjustment. That density is a property of the land, so it is the same for every buyer of the parcel. The only term in the statutory off-site unit calculation that depends on which development is buying is the spatial risk multiplier.

Write $g_j$ for the undiscounted unit density of parcel $j$ and $m_i \in \{1, 0.75, 0.5\}$ for the spatial multiplier applied to allocation $i$. When allocation $i$ conveys $h_{ij}$ hectares of parcel $j$, the register credits it

$$u_{ij} = m_i \, g_j \, h_{ij}.$$

For a single-parcel allocation this gives credited units per conveyed hectare of $u_i / h_i = m_i g_j$. For two allocations $i$ and $i'$ buying from the same parcel $j$,

$$\frac{u_i / h_i}{u_{i'} / h_{i'}} = \frac{m_i}{m_{i'}},$$

so the ratio of credited units per conveyed hectare is exactly the ratio of the two spatial multipliers, and the multiplier is recoverable parcel by parcel with no reference to where either development is. This is the point of difference from a geography-based rung assignment: the recovery uses only quantities the register already prints, and needs neither the development's point location nor its Character Area.

### 4.2 The estimator

The recovery is deterministic; there is no randomness in it. The register prints credited units to two decimal places and conveyed hectares to four, so each printed value $\tilde{u}_i$ implies a true value in $[\tilde{u}_i - 0.005, \tilde{u}_i + 0.005)$ and each printed $\tilde{h}_{ij}$ a true value in $[\tilde{h}_{ij} - 0.00005, \tilde{h}_{ij} + 0.00005)$. For a candidate density $g_j$ and a rung $m$, allocation $i$ is consistent with that pair if the interval for $m g_j h_{ij}$ implied by this printed precision contains the interval for $u_i$. For each parcel the candidate density is swept over all interval endpoints, and the density that makes the most of the parcel's allocations consistent with some rung of the statutory ladder is taken; ties are broken towards the density that yields the highest mean multiplier, which is conservative because it shrinks the estimated discount.

Parcels never sold alone cannot be pinned this way directly, so they are recovered from the residual units of allocations whose other parcels are already known, iterated to a fixed point. This converges in five passes and identifies 121 further parcels, giving 524 recovered densities in total. An allocation is resolved only if the interval implied by the register's own precision, propagated through the interval-identified densities, contains a rung. The base sample for identification is the 1,457 allocations that cite exactly one area parcel, spread across 403 parcels of which 207 have two or more buyers.

### 4.3 The reported quantities

Let the resolved allocations be indexed by $i$ with credited units $u_i$ and recovered multiplier $m_i$. The headline is the credited-unit-weighted mean multiplier of the realised market,

$$H = \frac{\sum_i u_i \, m_i}{\sum_i u_i}.$$

$H = 1$ would describe a market compensating entirely inside the ecological area of its losses; $H < 1$ means the statute is classifying part of what the market delivers as spatially risky and writing it down. The same recovery is reported in economic form as the spatial risk premium, the gain-site biodiversity value conveyed per unit of credit received,

$$P = \frac{\sum_i u_i / m_i}{\sum_i u_i},$$

and as the wedge, the gain-site biodiversity value conveyed to developments and then discarded by the statutory discount,

$$W = \sum_i \frac{u_i}{m_i} - \sum_i u_i.$$

Here $u_i / m_i = g_j h_{ij}$ is the undiscounted value conveyed, so $\sum_i u_i / m_i$ is the total gain-site value that changed hands and $W$ is the part of it the discount wrote off.

Sampling uncertainty on $H$ is quantified by a cluster bootstrap that resamples whole gain sites, because allocations within a site share a location, an owner and a habitat stock. The interval is a 4,000-draw bootstrap over 158 clusters. It carries the uncertainty in which sites are on the register; measurement error in the recovered multiplier is the business of the attack in Section 5.2 and 5.3, and coverage and imputation uncertainty of the attack in Section 5.4, not of this interval. Unit weight is concentrated, with the single largest importing site carrying 9.6 per cent of resolved units and the top ten 34.3 per cent, so the effective number of clusters behind the interval is about 43 by Kish's measure rather than the nominal 158; dropping any one of the ten largest sites in turn keeps $H$ within 0.882 to 0.912. All randomness uses SEED = 0 and no wall-clock input.

## 5 Results

### 5.1 The headline: the market runs at a spatial risk multiplier of 0.887

The realised off-site market runs at a credited-unit-weighted mean spatial risk multiplier of $H = 0.887$ (Table 1). The 4,000-draw cluster bootstrap over 158 gain sites gives a 95 per cent interval of 0.838 to 0.931, with a standard error of 0.024. In economic form the spatial risk premium is $P = 1.19$, so for every unit of credit a development receives from this market, 1.19 units of gain-site biodiversity value change hands. The premium is larger than the reciprocal of the mean multiplier, which is $1/H = 1.13$, because $P$ is the credited-unit-weighted mean of $1/m$ rather than the reciprocal of the mean of $m$; the gap between the two is Jensen's inequality and widens with the spread of the discount across trades. The wedge is $W = 254.32$ units, which is 16.1 per cent of the 1,580.12 gain-site units conveyed. At the sample's 0.2192 conveyed hectares per credited unit, the wedge is equivalent to 55.75 of the 290.61 hectares conveyed. The wedge is not a finding separate from the multiplier but the same quantity read in value terms: any multiplier below one produces a positive wedge, so what these numbers fix is its size and incidence, not its existence.

Table 1. The headline quantities on the directly recovered sample.

| quantity | value | 95 per cent interval |
|---|---:|---|
| H, credited-unit-weighted mean multiplier | 0.887 | 0.838 to 0.931 |
| P, spatial risk premium | 1.19 | |
| W, wedge in biodiversity units | 254.32 | |
| credited units in the sample | 1,325.80 | |
| gain-site value conveyed | 1,580.12 | |

The market's realised position on its own statutory hierarchy is set out in Table 2. The top rung carries 67.3 per cent of credited units, the middle rung 20.3 per cent, and the bottom rung 12.4 per cent. Put the other way, 39.1 per cent of allocations and 32.7 per cent of credited units carry a statutory discount, and 12.4 per cent of credited units sit on the bottom rung, which is the statute's own finding that the compensation is neither inside nor next to the ecological area of the loss.

Table 2. The realised market on the statutory spatial hierarchy.

| rung | allocations | share of allocations | credited units | share of units | conveyed ha | share of ha |
|---:|---:|---:|---:|---:|---:|---:|
| 1.00 | 1,028 | 60.9% | 892.45 | 67.3% | 178.97 | 61.6% |
| 0.75 | 395 | 23.4% | 268.55 | 20.3% | 57.91 | 19.9% |
| 0.50 | 264 | 15.6% | 164.80 | 12.4% | 53.74 | 18.5% |

### 5.2 Attack one: the ladder is not an artefact of a flexible fit. Survived

Three rungs and one free density per parcel is a great deal of freedom against numbers printed to two decimal places, and the first attack is that any three-rung ladder would fit, so that $H$ measures the estimator rather than the market. Four tests, all pre-specified before the attack was written, are put to it.

The first is a permutation placebo. Moving whole trades between parcels at random, over 200 draws, destroys the fit: the exact-reproduction rate falls from 0.9224 on the real assignment to a mean of 0.6257 under the placebo, with a 95th percentile of 0.6356 and a maximum over all 200 draws of 0.6424. The real rate lies far outside the placebo distribution, at p = 0.000. The register's actual grouping of trades into parcels carries the signal; a random grouping does not.

The second is the ladder profile. Refitting the recovery with a free ladder $\{1, x, y\}$ over 53 candidate pairs, the statutory pair is the unique argmax and wins by a clear margin (Table 3). The data pick 0.75 and 0.50 out of the grid without being told them. Nothing near 0.87 or 0.91, where a buyer-varying strategic-significance multiplier would have shown up, comes close.

Table 3. The five best candidate ladders out of 53 refits.

| rung 2 | rung 3 | reproduction rate |
|---:|---:|---:|
| 0.75 | 0.50 | 0.9224 |
| 0.75 | 0.45 | 0.8737 |
| 0.75 | 0.55 | 0.8648 |
| 0.60 | 0.45 | 0.8600 |
| 0.75 | 0.65 | 0.8593 |

The third is rung necessity. A one-rung model reproduces 0.6802 of allocations, $\{1, 0.75\}$ reproduces 0.8346, $\{1, 0.5\}$ reproduces 0.7502, and the statutory $\{1, 0.75, 0.5\}$ reproduces 0.9224. Adding a fictitious fourth rung at 0.25 buys 0.0007. The ladder has exactly the three rungs the statute has, and no more.

The fourth is rounding. Restricting to allocations whose printed precision leaves little relative uncertainty, the fit holds and the placebo does not (Table 4). The real reproduction rate stays near 0.87 even on the best-measured 195 allocations, while the placebo mean rises towards it only as the sample shrinks, which is what a real signal degrading gracefully under a smaller sample looks like, not an artefact of rounding.

Table 4. The fit on progressively better-measured subsamples.

| relative precision better than | n | reproduction rate | placebo mean |
|---:|---:|---:|---:|
| 5 per cent | 843 | 0.8873 | 0.5339 |
| 2 per cent | 534 | 0.8764 | 0.5437 |
| 1 per cent | 342 | 0.8743 | 0.5643 |
| 0.5 per cent | 195 | 0.8667 | 0.6219 |

Attack one is survived cleanly on all four tests.

### 5.3 Attack two, part one: the recovered quantity really is the spatial multiplier. Survived

The second attack is that the within-parcel variation in units per hectare comes from something else that is buyer-specific, most plausibly the metric's temporal discount for habitat created in advance, in which case $H$ is a number about timing dressed as a number about space. It is answered from three independent directions.

The first is a hard falsification. Where a gain site lies inside the buyer's own district, the statute forces the top rung, with no discretion and no dependence on Character Area. There are 367 such allocations, carrying 357.94 credited units. The recovered multiplier is 1.00 for 99.18 per cent of them and 99.94 per cent of their units; the three exceptions all sit at 0.75. A quantity that were really a temporal artefact would have no reason to obey a district boundary.

The second is concordance with the full statutory rule. Building the required rung from the register's geography, using the district of the gain site, its Character Area, the set of Character Areas sampled inside the buyer's authority, and neighbour relations for both, gives 1,644 allocations with both a recovered and a required rung (Table 5). Exact concordance is 73.36 per cent of allocations and 80.56 per cent of credited units, with Cohen's kappa of 0.55 and a correlation of 0.64, and the mean recovered rung rises monotonically across the required rungs, from 0.669 to 0.833 to 0.965. Only 2 of the 863 allocations that the geography puts on the top rung were credited at the bottom.

Table 5. Recovered rung against the rung the observable geography requires.

| required rung | recovered 0.50 | recovered 0.75 | recovered 1.00 | mean recovered |
|---:|---:|---:|---:|---:|
| 0.50 | 237 | 32 | 113 | 0.669 |
| 0.75 | 20 | 226 | 153 | 0.833 |
| 1.00 | 2 | 118 | 743 | 0.965 |

The third is a distance gradient. A spatial multiplier must fall with distance from the loss; a temporal artefact need not (Table 6). The credited-unit-weighted multiplier falls from 0.999 within 10 km of the permitting district centroid to 0.613 beyond 200 km, and the share of allocations on the top rung falls from 98.5 per cent to 21.0 per cent over the same range. The Spearman correlation of the recovered multiplier with distance is -0.52.

Table 6. The recovered multiplier by distance from the permitting district centroid to the gain site. The final column is the share of allocations, not of credited units, on the top rung; the credited-unit-weighted top-rung share is not monotone across these bands and is not the quantity shown.

| distance | n | credited units | H | share of allocations at rung 1.00 |
|---|---:|---:|---:|---:|
| under 10 km | 197 | 185.37 | 0.999 | 98.5% |
| 10 to 25 km | 441 | 396.02 | 0.964 | 74.2% |
| 25 to 50 km | 405 | 327.61 | 0.902 | 66.9% |
| 50 to 100 km | 285 | 199.65 | 0.860 | 47.0% |
| 100 to 200 km | 173 | 136.83 | 0.653 | 30.6% |
| over 200 km | 143 | 67.03 | 0.613 | 21.0% |

The recovered quantity obeys a district boundary, tracks the statutory rule at kappa 0.55, and falls with distance. It is the spatial multiplier. Attack two, part one, is survived.

### 5.4 Attack two, part two: the resolved half is selected on size. Weakened

This is where the headline loses ground, and it loses it honestly. Resolution is strongly related to how large an allocation is, because large allocations draw on several parcels at once and are harder to pin to a rung. Across deciles of credited units the resolution rate falls from 0.9685 in the smallest decile to 0.5068 in the largest, whose median allocation is 5.00 units. The 51.3 per cent of the register's credited area units that do not resolve, some 1,398.92 units, are therefore not a random half.

Three things keep this from being fatal, and one thing keeps it from being harmless. First, the recovered multiplier is close to flat in allocation size: across deciles within the resolved sample the mean multiplier moves only between 0.827 and 0.894, and its Spearman correlation with log credited units is +0.09, so whatever selects allocations into the resolved set does not obviously select on the thing being measured. Second, the unresolved half is not further away: its median distance is 29.87 km against 34.61 km for the resolved half, and its mean statutorily required rung is 0.855 against 0.823, so if anything the unresolved trades are slightly more local, which would pull $H$ up rather than down. Third, $H$ is not the property of one broker: dropping each of the ten largest responsible bodies in turn moves it only between 0.8725 and 0.9144.

What does bite is that the point estimate moves materially across defensible cuts (Table 7). On the trades whose multiplier is identified strictly within parcel, from parcels with at least two buyers, $H$ is 0.834 with a premium of 1.28. On the directly recovered sample it is 0.887 with a premium of 1.19. Imputing the recovery across the whole register from geography, giving each unresolved allocation the mean recovered multiplier of its own statutory tier, which is missing at random within tier, and covering 98.3 per cent of credited units, gives 0.906 with a premium of 1.14. Assumption-free bounds that put all unresolved units first on the bottom rung and then on the top give $H$ in 0.688 to 0.945; under missing at random it is 0.887 by construction. Translated into the premium currency, the same bounds put over-delivery between 60.7 per cent, if every unresolved unit sits on the bottom rung, and 9.3 per cent, if every one sits on the top; the premium exceeds one at both extremes, so the direction survives with no imputation at all.

Table 7. The headline across defensible cuts.

| cut | credited units | H | premium P |
|---|---:|---:|---:|
| within-parcel identified only | 817.11 | 0.834 | 1.28 |
| headline, directly recovered | 1,325.80 | 0.887 | 1.19 |
| geography-imputed over the whole register | 2,678.59 | 0.906 | 1.14 |

Applying the standing rule that the least favourable defensible cut carries the abstract, the coverage cut to carry is $H = 0.906$ with a premium of 1.14, the geography-imputed estimate covering 98.3 per cent of the register's credited area units. On that cut developments are conveyed 14.2 per cent more gain-site biodiversity value than they are credited with, against 19.2 per cent on the directly recovered sample and 28.4 per cent on within-parcel identified trades alone. This 14.2 per cent is the least favourable of the three coverage cuts, not a hard floor. It rests on imputing the unresolved half within its statutory tier, and the assumption-free bounds put the premium as low as 9.3 per cent when every unresolved unit is placed on the top rung. What is robust is the direction: the premium exceeds one on all three cuts and at both assumption-free bounds, so that the ladder bites and developments convey more value than they are credited with is not in question, and the magnitude is 14.2 per cent under the geography imputation and at least about nine per cent without any imputation at all. The combined verdict on the headline is Weakened: both falsification attacks were survived cleanly, and the selection attack moved the point estimate from 0.887 to 0.906 and widened the honest range to 0.834 to 0.906. The remaining exposure is coverage, not identification.

### 5.5 Who pays the discount

The discount is not spread evenly. By destination it is concentrated on urban receiving districts, at $H = 0.865$ against 0.909 for rural, which is the opposite sign to what a naive reading of the retired deprivation design would suggest and is worth stating for that reason. By origin the difference is small, 0.882 for urban permitting districts against 0.897 for rural.

By supplier the spread is large (Table 8). Most large responsible bodies sell locally, at the top rung, with almost no units on the bottom rung. Two suppliers do the opposite: Harry Ferguson Holdings and Elmbridge sell 42.7 per cent and 56.5 per cent of their units at the statute's bottom rung. Two business models are therefore visible in the same register, a local one and a national one in long-distance compensation operating legally inside a regime designed to discourage it. By destination, Redcar and Cleveland, the register's largest net importer, runs at $H = 0.653$ on 127.60 credited units, while County Durham and Sheffield receive almost entirely local demand at 0.996 and 0.998. Of the 158 resolved gain sites, 84 sell at more than one rung and 41 sell at all three; the same hectare of habitat is worth twice as much to a neighbouring development as to a distant one, and the register shows suppliers routinely serving both.

Table 8. The credited-unit-weighted multiplier by responsible body, ten largest in the resolved sample.

| responsible body | allocations | credited units | H | share of units on bottom rung |
|---|---:|---:|---:|---:|
| RSK Biocensus | 784 | 542.22 | 0.909 | 4.6% |
| Harry Ferguson Holdings | 236 | 234.96 | 0.761 | 42.7% |
| Wigan LPA | 16 | 64.26 | 0.982 | 0.0% |
| South Norfolk LPA | 92 | 54.51 | 0.856 | 12.2% |
| North Yorkshire LPA | 51 | 45.42 | 0.891 | 1.1% |
| County Durham LPA | 15 | 42.85 | 0.998 | 0.1% |
| Elmbridge LPA | 44 | 30.98 | 0.686 | 56.5% |
| Vale of White Horse LPA | 17 | 29.88 | 0.983 | 3.2% |
| South Downs National Park LPA | 69 | 27.51 | 0.888 | 1.9% |
| West Oxfordshire LPA | 4 | 25.45 | 1.000 | 0.0% |

### 5.6 The trades themselves

The two business models show up directly in trade distances. Bottom-rung trades run a median of 167.94 km with a maximum of 486.56 km. Top-rung trades run a median of 24.04 km, a 90th percentile of 85.67 km, and a maximum of 467.22 km. That the top rung can extend to 467 km is not an error. A Character Area is a large object and the statute credits it without a distance limit, so a development can compensate the length of England away and still be treated as compensating inside the ecological area of its loss, provided the two locations fall in the same Character Area.

### 5.7 The register as an accountability instrument

Two audits of the register that do not need the ladder round out the picture. The first is ledger integrity. Summing every allocation of every improvement parcel against the parcel's registered size, 994 of the 6,482 registered improvement parcels have at least one buyer, and seven parcels on seven sites are sold beyond their registered size at zero tolerance, with a total excess of 0.4089 hectares. At a 0.1 per cent tolerance only two of the seven remain, holding 0.4081 of that excess, so five of the seven are rounding. The register's own arithmetic essentially reconciles, which is a positive finding that had not previously been checked. The second is utilisation. Parcels that have any buyer at all have sold only 29.3 per cent of their registered size, and 5,488 of the 6,482 improvement parcels have no buyer whatsoever. This is a market with a large unsold overhang, consistent with the roughly one-third of registered hectares recorded as banked supply with no allocation.

### 5.8 Validation of the recovered densities, and its limits

Because the estimator never sees habitat type or condition, the recovered gross densities can be checked against the metric's own scores. Across the 524 recovered parcels the Spearman correlation of density with distinctiveness times condition is 0.19, rising to 0.44 once the statutory technical-difficulty multiplier for creation or enhancement is included, which is the fair comparison because the metric applies it. Median recovered density is 2.81 units per hectare in the Low band (n = 3), 5.42 in Medium (368), 3.37 in High (68) and 6.67 in Very High (85); the dip at High is expected, because high-distinctiveness habitats carry the harshest difficulty and temporal multipliers. Recovered densities span 1.47 units per hectare at the 5th percentile, 5.38 at the median and 9.71 at the 95th. This is a partial validation and is reported as such. It is weaker evidence than Section 5.3 and is not load-bearing for anything; it also touches the concern of Miles and colleagues [7] that the market rewards common, easy-to-create habitat, without resolving it.

### 5.9 The abandoned first design, and what the register cannot support

This paper's first candidate headline was a different statistic on the same register, and it is reported here in full because retiring it is itself a result about what the register can support.

The first design measured the biodiversity-unit-weighted shift in district deprivation percentile between the permitting authority, where development destroys habitat, and the compensation district, where units are registered, in the spirit of the ex-ante warning that offsets tied to development location underserve deprived communities [4]. On the 2,350 geolocated allocations across 185 gain-site clusters, the shift was $+2.80$ percentile points, with a 4,000-draw cluster-bootstrap interval of 0.37 to 5.36 and a two-sided p of 0.022, so compensation on average landed in slightly less deprived districts than the developments it offset.

Its own attack overturned it. Deprivation in England is urban and land for habitat creation is rural: in these data the mean deprivation percentile is 47.2 in urban districts against 58.6 in rural ones, and 21.3 per cent of units flow from urban origins to rural destinations against 5.9 per cent the other way. Decomposing the shift into a between rural-urban-class component and a within-class residual, the eight-class between component alone was 4.08, or 145.5 per cent of the headline, while the within-class residual was $-1.28$ with an interval of $-4.34$ to 1.68 that comfortably includes zero and a minimum detectable effect of 4.27. Restricting to trades that stay within the same rural-urban class, the shift was 1.16 and not statistically distinguishable from zero (interval $-0.85$ to 3.57). The deprivation shift was, to the resolution the register allows, a rural-urban composition effect and not a redistribution of nature away from deprived people. We retired the question rather than repair it.

The retirement is instructive for the surviving headline. The deprivation design failed because its dependent variable, district deprivation, was an external index correlated with a rural-urban confound that the register cannot break at authority granularity. The spatial-multiplier design avoids that failure by construction: the quantity is recovered from the register's own arithmetic rather than assembled from an external index, so there is no third variable to decompose it into; it is validated against a statutory rule the estimator never sees; and the ladder is identified from the data rather than imposed. That is why the same register supports one design and not the other.

Two things about the register nonetheless limit even the surviving headline. First, coverage: half the credited units do not resolve, the unresolved half is systematically the larger allocations, and the honest range across cuts is 0.834 to 0.906. Second, the statutory requirement is only partly observable, because the register locates a development to its authority and not to a point, so a mismatch between the recovered rung and the rung the observable geography requires, such as the 113 allocations credited at 1.00 where the authority-level geography requires 0.50, is reported as a discrepancy to be explained and not as a finding of non-compliance. Both limits are matters of coverage and observability, not of identification, and both have named routes to narrowing in Section 6.

## 6 Discussion

The realised off-site segment of England's statutory biodiversity market runs at a spatial risk multiplier below one. On the least favourable of three coverage cuts it is 0.906, on the directly recovered sample 0.887 with a 95 per cent interval of 0.838 to 0.931, and on trades identified strictly within parcel 0.834. The three cuts are not in tension; they trace the same quantity as coverage is traded against directness, and the honest reading is a market running somewhere in 0.834 to 0.906 among the defensible cuts, most tightly estimated at 0.887 on the directly recovered half, with assumption-free bounds that make no imputation at all still confined to 0.688 to 0.945. The economic content is the same throughout: because the discount binds, developments convey more gain-site biodiversity value than they are credited with, by 14.2 per cent on the least favourable coverage cut and 19.2 per cent on the directly recovered sample, and the direction holds to a floor of about nine per cent even under the assumption-free bounds. The statute writes the difference off as spatially risky.

There are two ways to read a multiplier below one, and the paper is deliberately agnostic between them. On one reading it is the statute working as designed: the discount is the price of distance, and a market that pays it is a market being steered, at some cost in delivered value, towards compensating nearer the loss. On the other reading it is systematic over-delivery, developers routinely conveying more biodiversity value than they receive credit for, with a national long-distance segment that pays the full discount and still trades. The register cannot adjudicate between these readings because it holds no counterfactual and no price. What it can do, and what this paper does, is make the wedge visible and put a number on it: 254.32 units, 16.1 per cent of everything conveyed on the directly recovered sample, is gain-site biodiversity value that changed hands and was then written off. Whether that is the intended cost of a spatial steer or an unpriced over-delivery is a question for the policy owner, but it can no longer be answered without the number.

The supplier decomposition sharpens the policy stakes. The discount is not a smooth property of the market; it is concentrated in two identifiable business models operating side by side in the same register. Most suppliers sell locally at the top rung, but a national long-distance segment, exemplified by two suppliers selling roughly half their units at the bottom rung, runs legally inside a regime built to discourage exactly that. The distance distributions make the tension concrete: bottom-rung trades run a median of 168 km, and a Character Area is large enough that even a top-rung trade can run the length of England. A regulator reading this register for spatial performance would want the supplier-level and destination-level views in Section 5.5, not the market average, because the average conceals the two models it is composed of.

This work extends rather than contests the nearest neighbour. Duffus and colleagues [6] established, first and from observed geography, that much of the realised market sits on the discounted rungs, and our unit-weighted rung distribution is consistent with theirs once the difference between counting developments in year one and weighting credited units over a longer run is accounted for. What we add is the recovery method, which scales without development boundaries, the validation against a rule the estimator never sees, and the three economic quantities, the multiplier, the premium and the wedge, that turn a spatial description into a valuation. Against the ex-ante literature [4,5], the paper is a reminder that the register can answer some of the questions that literature posed and not others: it can price the spatial discount, but it cannot, at authority granularity, sustain the deprivation-redistribution claim that motivated the field, as Section 5.9 shows in detail.

The design cannot support several things, and they are stated plainly. It makes no causal claim, because the register is a census of realised allocations with no counterfactual market, so nothing here identifies the effect of the mandate or of the multiplier itself. It makes no compliance verdict, because the recovered rung can be compared only with the rung the authority-level geography requires, so a mismatch is a discrepancy and not a finding of misapplication. It makes no claim about the habitat destroyed, which is not in the register, nor any pricing claim, because the register publishes no price anywhere. It makes no time-series claim, because every record carries the same extract timestamp and start dates are present for only 132 of 312 sites, which also means the temporal-discount confound cannot be tested directly and is instead argued against from the three independent directions in Section 5.3. And it makes no claim about hedgerow or watercourse units, on-site delivery, or statutory credits, all outside the register's frame.

The remaining exposure is coverage, and it has two named routes to narrowing, both later-gate items and neither needed for the claim as stated. The first is the development's point location from the open planning record at planning.data.gov.uk, which would let the statutory rung be assigned directly to every allocation, resolve the authority-granularity discrepancies, and collapse the 0.834 to 0.906 range towards a single number. The second is a longer run of daily register snapshots, which would let the temporal-discount confound be tested rather than argued against, and would open the registration dynamics that a single snapshot cannot show. Both would tighten the estimate; neither changes the direction or the sign of the wedge.

## 7 Conclusion

England's statutory biodiversity market publishes the units it credits and the hectares it conveys, but not the spatial discount it applies in between. We recover that discount from the register's own arithmetic, parcel by parcel, without needing to know where any development is, and find that the realised off-site market runs at a credited-unit-weighted mean spatial risk multiplier of 0.887, with a 95 per cent interval of 0.838 to 0.931 and a least favourable coverage-cut value of 0.906. Because the discount binds, developments convey more gain-site biodiversity value than they are credited with, by 14.2 per cent on the least favourable coverage cut and at least about nine per cent under assumption-free bounds, and the discount is concentrated in an identifiable national long-distance segment operating inside a regime designed to discourage it. The finding survives a permutation placebo, refits over 53 candidate ladders that recover the statutory rungs unprompted, better-measured subsamples, and a hard in-district falsification that agrees with the statute on 99.2 per cent of the allocations where it binds; it is weakened only by coverage, since half the credited units do not resolve and the unresolved half is the larger trades. We report in full an abandoned first design, a deprivation shift of +2.80 percentile points that a rural-urban decomposition dissolved, because knowing which questions a register observed at authority granularity can and cannot answer is part of the answer. The contribution is a method that turns a register's unit arithmetic into a recovered price of distance, and the first measure of how hard that price bites on England's realised biodiversity market.

## References

[1] Environment Act 2021, c. 30. United Kingdom Public General Acts. His Majesty's Stationery Office, London.

[2] Natural England (2026). Biodiversity Gain Sites Register. Open data service, environment.data.gov.uk/biodiversity-net-gain, extract 2026-07-17, Open Government Licence v3.0.

[3] Department for Environment, Food and Rural Affairs and Natural England (2024). Statutory Biodiversity Metric: calculation tool and user guide, version 1.0.4. London.

[4] Jones, J.P.G., Bull, J.W., Roe, D., Baker, J., Griffiths, V.F., Starkey, M., Sonter, L.J. and Milner-Gulland, E.J. (2019). Net Gain: seeking better outcomes for local people when mitigating biodiversity loss from development. One Earth 1(2), 195 to 201.

[5] Kujala, H., Maron, M., Kennedy, C.M., Evans, M.C., Bull, J.W., Wintle, B.A., Iftekhar, S.M., Selwood, K.E., Beissner, K., Osborn, D. and Gordon, A. (2022). Credible biodiversity offsetting needs public national registers to confirm no net loss. One Earth 5(6), 650 to 662.

[6] Duffus, N.E., zu Ermgassen, S.O.S.E., Grenyer, R. and Lewis, O.T. (2025). Early outcomes of England's new biodiversity offset market. bioRxiv 2025.06.22.660961, posted 27 June 2025.

[7] Miles, N., Duffus, N.E., Bull, J.W. and zu Ermgassen, S.O.S.E. (2025). An influential biodiversity market may not direct investment toward habitats of national importance. Conservation Science and Practice 7(12), e70199.

[8] zu Ermgassen, S.O.S.E., Marsh, S., Ryland, K., Church, E., Marsh, R. and Bull, J.W. (2021). Exploring the ecological outcomes of mandatory biodiversity net gain using evidence from early-adopter jurisdictions in England. Conservation Letters 14(6), e12820.

[9] Rampling, E.E., zu Ermgassen, S.O.S.E., Hawkins, I. and Bull, J.W. (2023). Achieving biodiversity net gain by addressing governance gaps underpinning ecological compensation policies. Conservation Biology 38(2), e14198.

[10] Vaissiere, A.-C. and Levrel, H. (2015). Biodiversity offset markets: what are they really? An empirical approach to wetland mitigation banking. Ecological Economics 110, 81 to 88.

[11] Kalliolevo, H., Gordon, A., Sharma, R., Bull, J.W. and Bekessy, S.A. (2021). Biodiversity offsetting can relocate nature away from people: an empirical case study in Western Australia. Conservation Science and Practice 3(10), e512.

[12] Ministry of Housing, Communities and Local Government (2019). English Indices of Deprivation 2019, at Lower Layer Super Output Area. London.
