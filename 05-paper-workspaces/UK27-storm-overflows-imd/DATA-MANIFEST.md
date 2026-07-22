# UK27 / SUS-3 data manifest: raw downloads

Candidate: SUS-3 "Who Lives Downstream of the Spills" (workspace UK27-storm-overflows-imd).
Retrieval date for every artefact below: 2026-07-21. All sources open, public, no
registration wall encountered. Total raw payload 50 MB (well under the 2 GB cap).

House rule: files in data/raw/ are gitignored by the root pattern; only this
MANIFEST.md (and the workspace-root DATA-MANIFEST.md copy) are committed. Every
raw file is re-downloadable from the source URLs below.

## Lead dataset: EA Event Duration Monitoring, Storm Overflows, Annual Returns

Source landing page: https://www.data.gov.uk/dataset/19f6064d-0abb-4cc9-84a1-5cf9a2f9142a
GOV.UK collection: https://www.gov.uk/government/publications/storm-overflow-spill-event-frequency-and-event-duration-monitoring
Publisher: Environment Agency. Licence: Open Government Licence v3.0.
Coverage: every EA-regulated storm overflow in England, per water and sewerage
company (WaSC), per calendar year. Per-overflow fields: unique ID (2023 on),
water company, site name, EA permit reference, storm-discharge asset type, Outlet
Discharge NGR (British National Grid geolocation, 2021 on), WFD waterbody ID and
catchment name, receiving water, shellfish water, bathing water, treatment method,
total spill duration, counted spills (12-24h count), long-term average spill count,
data-start year, % of reporting period the monitor was operational.

Monitor coverage becomes a near-complete census in 2023-2025 (mean % operational
86.9 / 95.7 / 97.1); 2020-2022 are partial (mean % operational 32.0 / 28.8 / 33.2).
Geolocation (NGR) is absent in 2020 and present 2021-2025.

| File (zip) | bytes | sha256 |
|---|---|---|
| EDM_2020_Storm_Overflow_Annual_Return.zip | 1495712 | 6d776abaa76a49390e1f133d76e23960d15af90df7871afe2283ab186da09b67 |
| EDM_2021_Storm_Overflow_Annual_Return.zip | 2532062 | 8a66d32e4694931189dd283b86f026e258a5d284984173adec51b29451891fbe |
| EDM_2022_Storm_Overflow_Annual_Return.zip | 2706281 | fe6fe99de9c8b7488ba71e4303354691fa996e241a238b5eccd28ec8df240fbf |
| EDM_2023_Storm_Overflow_Annual_Return.zip | 2859496 | 148d056e4bbc34fd298a166ec890ec826372d573dff826929a15c37bac26e732 |
| EDM_2024_Storm_Overflow_Annual_Return.zip | 3330306 | dddb04287f731dc19098def318c12bfe2ced86a90eee98d1bc2e8d716a315cb6 |
| EDM_2025_Storm_Overflow_Annual_Return.zip | 6036712 | 6eeb5dca58d3931f80536a8727cd1de3955c369724c02097b3b1baf45d222fa3 |
| EDM_Long_Term_Trends.zip | 116346 | 2c4e4ec4a96f4e46ee300f3967fc00ff062d4be8f7b6803ceb590712bd875569 |

The 2020 and 2025 zips extract to per-company / All-WaSC xlsx workbooks; 2021-2024
extracted equivalents are also present on disk (same-named folders). The canonical
per-overflow table for 2025 is the "All WaSC" sheet (header row 7); 2021-2024 use
per-company sheets (header row 2); 2020 uses one file per company (no NGR column).

## Ancillary open datasets

| File | bytes | sha256 | source / licence / coverage |
|---|---|---|---|
| IoD2019_Scores_Ranks_Deciles.csv | 9727566 | af86bf505d9174a65cc87eb9ad97b85b2b53bf481d0e75c7cf41aa5645622aa2 | English Indices of Deprivation 2019, File 5 (MHCLG), https://www.gov.uk/government/statistics/english-indices-of-deprivation-2019 · OGL v3 · 32,844 English LSOAs (2011), IMD score/rank/decile + all domains |
| LSOA11_PWC.csv | 2179044 | cd5e7698c682f4c464f92a684b3878688b7ec77578ed82ab315b0196ffd234eb | LSOA (Dec 2011) population-weighted centroids, England & Wales, ONS Open Geography Portal ArcGIS FeatureServer (fetched by code/fetch_lsoa_centroids.py, EPSG:27700) · OGL v3 · 34,753 LSOAs (32,844 E + 1,909 W) |
| bathing_waters.csv | 864154 | 7c4a2bab8bfdd55328b1e0009111ac284a97b635c35613d4ea5e4efa498d0211 | DEFRA / EA designated bathing waters register with latest compliance classification and sampling-point easting/northing, https://environment.data.gov.uk/bwq/ · OGL v3 · England & Wales bathing waters. NOTE: some rows carry embedded commas that misalign under naive CSV parse; a clean re-fetch (or JSON API pull) is a G2 data-quality task. 200 rows geocode cleanly for the Stage-0 spatial check. |
| rainfall_stations.csv | 955204 | 962ca32c49909387885ba560099fb2f80773618484bed42e68fb8e359158cbca | EA real-time flood-monitoring rainfall station register, https://environment.data.gov.uk/flood-monitoring/id/stations?type=RainfallStation · OGL v3 · 995 stations (973 active) with easting/northing/lat/long. Conditioning handle for hydrological load; HadUK-Grid 1km rainfall is the fuller option to add at build. |

## User-side unblocks

None. No registration wall, paywall, or CAPTCHA was encountered for any lead or
ancillary dataset. Everything above is a direct open download under OGL v3.

## G2 additions (retrieved 2026-07-22, code/01_fetch_ancillary.py)

All open, no account, no key, no wall. Total raw payload after these additions
is 93 MB.

| File | bytes | sha256 | source / licence / coverage |
|---|---|---|---|
| ruc2011_lsoa.csv | 1239492 | eaa20ac3f6e56f7e054b17fb95cd58db04570886537f7084cb27ccd2b83d218f | ONS Open Geography, Rural Urban Classification (2011) of LSOAs in England and Wales, ArcGIS FeatureServer · OGL v3 · 34,753 LSOAs, 8 classes. The first named confound in the G2 attack. |
| lsoa2011_bgc_27700.geojson | 40771880 | dcb4551da5881bbf0ab60992916567d6d777f252b4ba379178e97d76ec9ccfdb | ONS Open Geography, LSOA (Dec 2011) Boundaries EW BGC (V3), served in EPSG:27700, geometryPrecision=0 · OGL v3 · 34,753 polygons, 2,051,015 vertices. Closes Stage-0 carry-forward note 1 (point-in-polygon replaces nearest-centroid). |
| ea_rainfall_daily_2024_2025.csv.gz | 2894725 | 311444038c5af8dea63b350812a1402a53ce628e018749793dba429690fe0b6a | Environment Agency Hydrology API, https://environment.data.gov.uk/hydrology/data/readings.csv, QC'd daily rainfall totals 2024-01-01 to 2025-12-31 · OGL v3 · 698,955 readings from 995 gauges. Closes Stage-0 carry-forward note 3 without touching HadUK-Grid, which sits behind a CEDA registration wall. |
| ea_rainfall_station_year.csv | 161019 | 249d1180d1f1135b80af841d245868013605807e6f8c4e5b620b42ddb7c70fa8 | Station-year aggregate of the above · 1,934 station-years, 1,867 with >=330 days. 2024 mean annual total 1,088 mm (n=940); 2025 mean 867 mm (n=927). |
| bathing_waters_clean.csv | 79426 | 3496dee0e3200904475b7cd28e96035168ac242118e44e231b50b73e83d2ff01 | Environment Agency bathing-water register, linked-data API https://environment.data.gov.uk/doc/bathing-water.json · OGL v3 · 464 English bathing waters with sampling-point coordinates and latest rBWD classification (Excellent 297, Good 95, Sufficient 25, Poor 32, Closed 2). Closes Stage-0 carry-forward note 2: the old comma-misaligned CSV yielded only 200 usable rows. |

### Attempted and rejected

Open-Meteo ERA5 archive (https://archive-api.open-meteo.com/v1/archive) was
tried first for gridded rainfall. It is open and needs no account, but its free
rate limit is weighted by locations multiplied by days, so a two-year national
10 km lattice returns HTTP 429 after roughly three requests. It was abandoned in
favour of the EA gauge network, which is the better instrument here anyway
(real gauges, EA quality codes, same publisher as the spill data).

HadUK-Grid 1 km rainfall (the Stage-0 preference) requires a CEDA account. That
is a registration wall and therefore a user-side unblock, not something to
defeat. It is not used.

### User-side unblocks

Still none for anything used. HadUK-Grid remains available to the user if a
1 km rainfall surface is wanted at manuscript stage; the EA gauge network at
~4.6 km median distance to the nearest gauge is sufficient for the conditioning
the attack required.
