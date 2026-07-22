# UK27 / SUS-3 Stage-0 identification checks

Candidate: SUS-3 "Who Lives Downstream of the Spills".
Run: code/00_stage0.py against the real downloaded data, 2026-07-21.
Machine-readable results: results/stage0.json.

## Verdict: PASS (8 of 8 conditions met)

The design exists in the data. The unit the design needs (a geolocated
per-overflow record with spill count and duration) is observable as a
near-complete census for England in 2024 and 2025; every join the design requires
(deprivation at LSOA, bathing-water classification, a rainfall or catchment
conditioning handle) resolves at high match rates; the routine-spiller threshold
and the 2024 to 2025 window are both populated. One substantive caveat is recorded
below: the unconditioned social gradient is near zero, so this is a measurement plus
honest-null paper, not a paper with a pre-supposed effect.

## What was checked, and the real numbers

Reference data loaded: 32,844 English LSOAs (IMD 2019); 34,753 LSOA population
weighted centroids (England and Wales); 200 cleanly geocoded DEFRA bathing-water
sampling points; 973 active EA rainfall stations.

Per-overflow census and geolocation (the unit and the join key):

| year | overflows | NGR column | NGR parsed | spill count present | routine (>=20) | mean % operational | geolocated | IMD join (geo) |
|---|---|---|---|---|---|---|---|---|
| 2020 | 12,788 | no  | 0 (0%)      | 12,116 | 5,555 | 32.0 | 0      | n/a   |
| 2021 | 14,471 | yes | 14,432 (99.7%) | 12,393 | 5,751 | 28.8 | 14,432 | 100.0% |
| 2022 | 14,383 | yes | 14,314 (99.5%) | 13,079 | 5,062 | 33.2 | 14,314 | 100.0% |
| 2023 | 14,392 | yes | 14,369 (99.8%) | 13,902 | 6,822 | 86.9 | 14,369 | 100.0% |
| 2024 | 14,285 | yes | 14,251 (99.8%) | 14,182 | 6,944 | 95.7 | 14,251 | 100.0% |
| 2025 | 14,303 | yes | 14,246 (99.6%) | 14,239 | 5,200 | 97.1 | 14,246 | 100.0% |

Geolocation sanity: the median distance from a parsed overflow to the nearest LSOA
population-weighted centroid is 532 metres, confirming that National Grid Reference
parsing places overflows on land in populated areas rather than at grid-square
origins or offshore. The IMD join rate is effectively 100% because the EA EDM return
is England-only by regulatory scope: Dwr Cymru Welsh Water appears with only 122
rows in 2025 (its English cross-border assets), of which 119 geolocate to English
LSOAs. There is no Welsh-index contamination to manage.

Bathing-water linkage: the EDM file's own Bathing Water(s) column flags 1,165
overflows in 2025 (1,047 to 1,438 across years); separately, 7.0% of all overflows
sit within 5 km of a designated bathing-water sampling point. Both give a workable
coastal / bathing-water treatment for RQ1.

Rainfall or catchment conditioning: 973 active EA rainfall stations carry
easting/northing, and every overflow row carries a WFD waterbody catchment name, so
the hydrological conditioning that RQ1 requires is observable. HadUK-Grid 1 km
rainfall is the fuller option to add at build.

The 2024 to 2025 window (RQ2): 14,171 overflows match across both years by Unique ID
(the correct unique key; the EA permit reference is not unique, roughly 13,070
distinct permits for roughly 14,300 overflows, and must not be used as the join
key). Total counted spills fall from 449,167 to 290,207, a change of minus 35.4%.
This independently reproduces the Environment Agency's published "spills fell 35% in
2025" headline, which validates the parsing.

## The honest caveat (why PASS, not an over-claim)

The raw, unconditioned Pearson correlation between per-overflow spill count and IMD
decile in 2025 is 0.035 (decile 1 is most deprived), that is, essentially no
gradient before any conditioning. This does not block the design: the whole point of
the paper is that the naive social gradient is small and the signal, if any, appears
only after rainfall and catchment conditioning and in the distributional
decomposition of the reduction. But it does fix the altitude. The paper is a
measurement plus honest-null contribution and must carry a minimum-detectable-effect
calculation on RQ1 so that "no strong social gradient" is a bounded, powered finding
rather than a silent null. This is the low-moderate identification risk the candidate
section flagged, now quantified.

## Verdict conditions (all true)

- 2025 per-overflow census present (14,303 rows)
- 2025 NGR parse rate >= 0.98 (0.996)
- 2024 NGR parse rate >= 0.98 (0.998)
- 2025 IMD join for geolocated rows >= 0.85 (1.000)
- 2025 routine spillers observable, >= 100 (5,200)
- bathing-water linkage observable (1,165 flagged)
- rainfall conditioning handle present (973 active stations)
- 2024 to 2025 window matchable, >= 5,000 (14,171 by Unique ID)

## Carry-forward notes for G2

1. Replace nearest-centroid LSOA assignment with point-in-polygon against LSOA 2011
   boundaries; add a catchment or receiving-water aggregation as an alternative
   estimand so results are not an artefact of centroid distance.
2. Re-fetch the bathing-water register cleanly (JSON API or fixed CSV parse): the
   current CSV has embedded-comma misalignment that drops usable rows; the EDM file's
   own bathing-water column is the clean primary linkage in the meantime.
3. Add HadUK-Grid 1 km rainfall for the hydrological control alongside the point
   rainfall stations.
4. Pre-register the rainfall and catchment conditioning specification and the RQ1 MDE
   before estimation.
5. RQ3 needs the water-company financial join (regulatory accounts and Companies
   House), added at build; it is not part of the Stage-0 feasibility set.
