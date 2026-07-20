# UK20 / SUS-1 Stage-0 identification gate

Run 2026-07-20 against the real downloaded register (data/raw/bng_sites_full.json, 312 sites, extract 2026-07-17). Script: code/00_stage0.py. Machine-readable results: results/stage0.json.

## Verdict: PASS

The design exists in the data at census scale. All eight named feasibility checks pass. Every research question's core estimand is observable now in the real register; the caveats below are standard build items (auxiliary open lookups, a geo-stack install, light entity resolution) plus one honest estimand narrowing, none of which defeats the stated RQs.

## Named checks and real numbers

A. Existence and census coverage.
- 312 gain sites in the register; 312 of 312 have a grid reference; 312 of 312 have a site size (9871.6 ha total, 0.01 to 537.4 ha).
- Start date present for 132 of 312 (range 2020-06-30 to 2026-03-31; some baseline management dates predate the mandate). No sites removed yet.

B. Estimand observability (the register is a census of the off-site segment).
- 2419 development-to-site allocations; 189 of 312 sites are linked to at least one development; 123 of 312 are banked supply not yet allocated. 2126 distinct developer references. Allocated units: 2724.72 area, 39.41 hedgerow, 13.59 watercourse.

C. RQ1 spatial join feasibility.
- 312 of 312 sites parse to easting and northing in pure Python (100 percent geolocatable); E range 91400 to 643020 m, N range 11900 to 640680 m (the span of England).
- 2419 of 2419 allocations carry a development LPA (302 distinct LPAs). Development location is LPA-level, not a point, so RQ1 displacement is gain-site-point versus development-LPA, the honest estimand.

D. RQ2 supply concentration.
- Responsible body populated for all 312 sites; 104 raw, 102 after light normalisation. HHI by site count 801.2 (679.8 raw); HHI by site area 1445.1. Top-1 body holds 26.0 percent of sites, top-5 hold 42.9 percent.
- This is a feasibility PASS: a Herfindahl is computable with real spread. The level is a finding, not a gate. Early read: moderate concentration on the US-DoJ bands (under 1500 unconcentrated, 1500 to 2500 moderate, over 2500 high) with one broker near 26 percent of sites, a real result to test against price.

E. RQ3 habitat distinctiveness transition.
- Baseline (lost) habitat rows 6920 across 94 distinct types; improvement (created or enhanced) rows 6482 across 74 distinct types. Condition populated 6753 of 6920 baseline and 6482 of 6482 improvement. Intervention split 3688 Creation, 2793 Enhanced.
- Both sides of the trade carry type and condition, so a transition matrix builds now at habitat type and broad-group level. The distinctiveness-band version needs the open Statutory Biodiversity Metric habitat lookup joined on type.

F. Planning-register join key.
- 2419 of 2419 allocations carry a planning reference (127 need a whitespace trim); 2419 of 2419 carry an LPA. The join key to the open planning-application record exists and is fully populated; the planning bulk pull is a G2 task.

## Caveats carried forward (documented, non-blocking)
- Registration or start date is present for only 132 of 312 sites in this single snapshot; a within-register time series of registration dynamics needs the daily snapshots accrued forward. The three stated RQs are cross-sectional and are not blocked.
- The development side is LPA granularity, not a point (honest RQ1 estimand, anticipated by the proposal).
- The LSOA and IMD polygon join and the OSGB36 to WGS84 transform need geopandas and pyproj, absent from the shared venv; a G2 tooling item, not a data blocker.
- The distinctiveness-band transition needs the open Statutory Biodiversity Metric habitat lookup.
- Responsible-body names need light entity resolution (RSK Biocensus appears in three variants); the concentration result is robust to it.

## What would have made this fail
If the register had exposed only aggregate counts, or no per-site location, or no development linkage (LPA and planning reference), or only one side of the habitat trade, the spatial, concentration and distinctiveness designs would each collapse. None of those hold: the register is a full per-site census with both habitat sides, geolocation, and development links. Hence PASS rather than BLOCKED or FAIL.
