# UK27 / SUS-3 : Who Lives Downstream of the Spills

Working title: "The Social Geography of Sewage: Storm-Overflow Discharges,
Deprivation, and Coastal Communities in England".

Candidate code SUS-3 (workspace UK27-storm-overflows-imd).
Pillar: sustainability. Sub-sector: distributional / environmental justice.
Tier 2. Identification risk: low-moderate (associational, measurement-led).
Status: G1 data-real (Stage-0 run against real data; verdict PASS). Added 2026-07-21.

Target ladder: Global Environmental Change, then Ecological Economics, then
Environmental Research Letters, then Water Research (for a water-sector framing).
A fast first result can go to a letters outlet.

## The gap

As of the 2024 and 2025 annual returns, every EA-regulated storm overflow in
England carries an event-duration monitor: the first near-complete national census
of discharge frequency and duration (mean monitor uptime 95.7% in 2024, 97.1% in
2025 on disk). Reporting to date, from the Environment Agency and the water
companies, is almost entirely aggregate national and per-company trend ("spills
fell 35% in 2025"). The distributional question is unexamined: are the worst
spilling overflows disproportionately upstream of, or on the coast beside, more
deprived communities and lower-grade bathing waters? The English environmental
justice literature is dense on air quality and flood risk but has not been run on
the now-complete sewage-monitoring census. This is a measurement-and-distribution
paper on a dataset that only became a near-full census in the last two years.

## Research questions

RQ1. Conditional on catchment and rainfall, is storm-overflow spill frequency and
duration socially patterned: do overflows discharging routinely (20 or more spills
per year) sit disproportionately near more deprived populations (IMD) and near
designated bathing waters?

RQ2. Did the sharp 2024 to 2025 reduction in spills accrue evenly, or did
investment-driven improvement favour higher-amenity or less-deprived catchments (a
distributional reading of the reduction)?

RQ3. Is spill performance correlated with the operating water company's financial
resilience indicators (a bridge to the sector's distress story), and does poor
environmental performance cluster with weak balance sheets?

## Approach and identification

Join the EDM annual returns (per-overflow spill count and duration, geolocated by
Outlet Discharge NGR, per WaSC) to (i) IMD at LSOA around each overflow, (ii) the
DEFRA bathing-water classification and location register, and (iii) EA rainfall
stations or HadUK-Grid to condition on hydrological load. A routine spill in a wet
upland catchment is not the same signal as one in a dry lowland one: this is the
confound the EA's own aggregate reporting ignores. Methods: spatial-econometric
association models with rainfall and catchment controls; a distributional
decomposition of the 2024 to 2025 improvement by deprivation quantile.

Identification is associational and stated as such. The rainfall and catchment
conditioning is the methodological care that separates a social gradient from a
hydrology gradient, and it pre-empts the obvious referee objection. Overflow to
LSOA assignment is by population-weighted centroid nearest-neighbour at Stage-0;
build refines this to point-in-polygon with LSOA boundaries and to a catchment or
receiving-water aggregation so the estimand is not an artefact of centroid
distance.

Honest prior from Stage-0: the raw, unconditioned Pearson correlation between
per-overflow spill count and IMD decile in 2025 is 0.035, that is, essentially
zero. The paper therefore lands as a measurement plus honest-null contribution.
The headline may be that there is no strong unconditioned social gradient, with the
real signal (if any) emerging only after rainfall and catchment conditioning and in
the distributional decomposition of the reduction. The contribution is the census
measurement and the conditioning method, not a pre-supposed "sewage hits the poor"
effect.

## Lead datasets (verified open, retrieved 2026-07-21)

Primary. Event Duration Monitoring, Storm Overflows, Annual Returns, Environment
Agency, on data.gov.uk and environment.data.gov.uk. Annual files 2020 to 2025,
per-overflow spill count and duration for all ten English WaSCs. Near-complete
census (every overflow monitored) from 2023 to 2025; geolocation (NGR) from 2021.
Open Government Licence v3.0.

Ancillary, all open (OGL v3): English Indices of Deprivation 2019 File 5 (MHCLG,
32,844 English LSOAs); LSOA 2011 population-weighted centroids (ONS Open Geography,
England and Wales); DEFRA bathing-water register with compliance classification and
sampling points; EA rainfall station register (995 stations). For RQ3, water-company
financial indicators come from published regulatory accounts and Companies House
(open), added at build.

Full provenance, bytes, and sha256 in data/raw/MANIFEST.md (and DATA-MANIFEST.md).

## Nearest neighbours and the delta

1. Environment Agency EDM annual publications and "Bathing Season 2025 EDM data
   analysed": official aggregate-trend reporting, no deprivation or distributional
   dimension. Delta: SUS-3 adds the social geography at monitor-complete resolution.
2. House of Commons Library "Sewage discharges" briefing: descriptive national
   summary. Delta: SUS-3 is a spatial-distributional econometric study, not a summary.
3. English environmental-justice literature on flood risk (Sayers et al.) and air
   quality: establishes the method for other hazards. Delta: first application to
   the complete storm-overflow monitoring census, with explicit rainfall and
   catchment conditioning.

The delta is a conjunction: the complete census resolution, the deprivation and
bathing-water join, the hydrological conditioning that separates a social gradient
from a rainfall gradient, and the distributional decomposition of the 2024 to 2025
reduction. No neighbour combines these on the storm-overflow census.

## Guardrails (programme rules, inherited)

Measurement first, causal second: pitch at the altitude the data supports;
characterise the estimand honestly (which overflows appear, monitor uptime, the
England-only regulatory scope). The census is a census of EA-regulated English
overflows, not a sample.

Honest-null posture with MDE: because the unconditioned gradient is near zero, any
null result on RQ1 must be reported with a minimum-detectable-effect calculation so
"no gradient" is a bounded finding, not an absence of power.

Class-conditional metrics on the rare, salient tail: routine and high-frequency
spillers (20-plus and 40-plus spills per year) are the policy-relevant minority;
report distributional statistics conditioned on that tail, not just population means,
so the analysis is not dominated by the many near-zero overflows.

Hydrological conditioning is load-bearing and must be specified before estimation:
rainfall and catchment controls are fixed in the pre-analysis note so the social
coefficient is not tuned post hoc.

Public data only; every number from a deterministic, seeded Python pipeline; results
files are the single source of truth; British spelling, no em dashes, verified
references; a nearest-neighbour recheck at G3 before the manuscript claims novelty.

## Stage gates

G0 scaffold: SPEC, workspace tree. Done.

G1 data-real: lead datasets on disk, load-verified; Stage-0 identification checks
run against real data; STAGE0.md and results/stage0.json written with an honest
verdict. Done, verdict PASS (see STAGE0.md).

G2 results-real: full pipeline (harmonised per-overflow panel, boundary-accurate
LSOA assignment, rainfall and catchment conditioning, distributional decomposition,
RQ3 water-company financial join) plus an independent QA audit; the abstract-carrying
statistic named and attacked first (here, the conditioned social gradient and its
MDE).

G3 draft: references verified, nearest-neighbour delta re-checked against any new
EA or academic distributional analysis of the census.

G4 manuscript to .docx via the shared converter (native OMML, house style).

G5 three-referee red team plus revisions. Then the critical commentary and programme
report are updated.
