# UK20 / SUS-1 data manifest

Retrieval date: 2026-07-20. All files under data/raw/ are gitignored by the root pattern.

## 1. Biodiversity Gain Sites Register (lead dataset, downloaded)

Source: Natural England, Biodiversity Gain Sites Register.
- Public search UI: https://environment.data.gov.uk/biodiversity-net-gain
- Open JSON service (used here): https://environment.data.gov.uk/bng
  - `POST /api/search`  body `{"term":"","page":1,"resultsPerPage":N}` returns the full register index (reference number, grid reference, removal date, responsible bodies).
  - `GET /api/search/{referenceNumber}` returns the full per-site record.
- Catalogue records: data.gov.uk dataset `0af94174-e795-4fa2-82c2-809bfe7007ab`; Defra environment data platform dataset `6c0d712b-4716-4da9-923c-8d7cb127bff5`.

Access: fully open. No account, no login, no key. The endpoints are the same ones the public register page calls; no wall was bypassed. The register is updated daily.

Licence: Open Government Licence v3.0. Attribution: (c) Natural England copyright and/or database right 2024. There are no public access constraints to this data.

Coverage of this pull: the complete register index as served on the retrieval date, 312 gain sites, extract timestamp 2026-07-17T13:20:03 (uniform across all records), with every site's full detail record (baseline and improvement habitats, allocations to developments, amendments). 2419 development-to-site allocations in total.

Retrieval script: `code/01_download.py` (pure-python urllib, polite 0.15 s spacing, retry with backoff).

Files:
| file | bytes | sha256 |
|---|---|---|
| data/raw/bng_sites_full.json | 6794870 | f21987a57480418475e3db9cee1f08f86d4de38f6132fd48d259c9cf45209769 |
| data/raw/bng_register_list.json | 48827 | 31b03ec009e8db03b56ab900f3222960763905f17b34236d399adb74346e08d7 |

`bng_sites_full.json` is a JSON array of 312 site records; each has referenceNumber, siteSize (ha), gridReference (OS National Grid), responsibleBodies (list), startDate, endDate, landBoundary (PDF url), habitats (Baseline: areas / hedgerows / watercourses, each with type, size, unit, condition), improvements (CreatedOrEnhanced, same shape plus interventionType Creation or Enhanced), allocations (list of developments: developerReference, localPlanningAuthority, planningReference, projectName, areaUnits, hedgerowUnits, watercoursesUnits, Allocated habitats), amendments, extractDate, removalDate. Both files load in pandas (json.load then json_normalize / explode).

Well within the 2 GB per-candidate cap (about 6.8 MB total).

## 2. Auxiliary datasets pulled at G2

Retrieval date 2026-07-22, script `code/02_download_aux.py` (pure-python urllib, no key, no login, no wall bypassed). Every ONS layer is requested with `outSR=27700` so the geometry arrives in British National Grid and no reprojection library is needed.

| file | bytes | sha256 | source | licence |
|---|---|---|---|---|
| data/raw/lad24_bgc_27700.json | 15292451 | 4efc3789ba145a730845ddd8f5d7cebec02df88a84e95d7cc9e8a2d09d9b5b22 | ONS Open Geography, Local Authority Districts (December 2024) Boundaries UK BGC, ArcGIS FeatureServer | OGL v3.0, (c) Crown copyright and database right 2024, (c) OS AC0000807064 |
| data/raw/lsoa11_pwc_27700.json | 7207213 | 5e40087c6d2e1e874af322f3386839083b842b77548671e17fa5b5f898e4b2bc | ONS Open Geography, LSOA (December 2011) Population Weighted Centroids, England and Wales | OGL v3.0 |
| data/raw/lad24_ruc21.json | 63098 | ac81edbcec124fc42159591ee6d2d176cf2eaeb30b22faecdbfd28b3bcc4a07e | ONS Open Geography, LAD (2024) to Rural Urban Classification (2021) lookup | OGL v3.0 |
| data/raw/lad24_lpa24.json | 76387 | 5736bca8e9b6ee8a5bae59ba6ead410e2a4d975dc46270c35981652ce432c5f7 | ONS Open Geography, LAD (2024) to Local Planning Authority (2024) lookup | OGL v3.0 |
| data/raw/lad24_cty24.json | 31228 | 862393fd7bab0a3589cd104db1856ba07308696a98a3970186af06662aa5ea03 | ONS Open Geography, LAD (2024) to County (2024) lookup, England | OGL v3.0 |
| data/raw/iod2019_file7.csv | 9727566 | af86bf505d9174a65cc87eb9ad97b85b2b53bf481d0e75c7cf41aa5645622aa2 | MHCLG, English Indices of Deprivation 2019, File 7 (all scores, ranks, deciles and population denominators at LSOA 2011), 32844 rows | OGL v3.0 |
| data/raw/statutory_biodiversity_metric_1_0_4.xlsx | 4245778 | ecf81786e8c6d540ae1469f8f159226ae9e437ca0cff04fdd13820b1a321d3e8 | Defra and Natural England, Statutory Biodiversity Metric calculation tool 1.0.4, macro-disabled workbook; sheets G-1, G-6 and G-7 carry the habitat-to-distinctiveness map | OGL v3.0 |

Coverage: 361 UK districts of which 296 are English; 34753 LSOA centroids of which 32844 join to IoD2019; 318 district rural-urban classifications; 433 district-to-planning-authority pairs.

## 2b. National Character Areas, pulled at the G2 redesign

Retrieval date 2026-07-22, script `code/07_download_nca.py` (pure-python urllib, no key, no login, no wall bypassed). Requested with `outSR=27700` and `maxAllowableOffset=100`, so the geometry arrives in British National Grid, generalised to 100 m, which is far finer than the areas themselves.

| file | bytes | sha256 | source | licence |
|---|---|---|---|---|
| data/raw/nca_england_27700.json | 535968 | fbdf2ab7739196d9b46dfd52900e81ed60ed4eb78c87302f2cb1396eebf533c6 | Natural England, National Character Areas (England), ArcGIS FeatureServer, 159 areas | OGL v3.0, (c) Natural England |

Why it is needed: the statutory spatial risk multiplier in the Biodiversity Metric is defined on the National Character Area as well as the local planning authority (workbook sheet G-3, cells S4:T6). Without NCA polygons the statutory rung a given trade requires cannot be reconstructed, and the multiplier recovered in `code/08_ladder.py` cannot be tested against the rule it is supposed to be.

## 3. Datasets still NOT pulled

- Planning-application record. Open via planning.data.gov.uk and individual LPA planning registers. Join key: planningReference and localPlanningAuthority, present and 100 percent populated on all 2419 allocations (127 need a whitespace trim). Not required by any result computed at G2; it would be needed to observe the development's point location and the habitat destroyed there.
- Development-side biodiversity metric submissions. These are the only source for what habitat a development actually destroyed. They are lodged with individual planning authorities as application documents and are not published in any national register, so the like-for-like half of RQ3 is not computable from open national data.

## Tooling note
The shared venv lacks geopandas, pyproj, shapely and requests, and no package was installed (agents share the venv). Grid references parse to easting and northing in pure Python (312 of 312), and the point-in-polygon work is done with an even-odd ray-casting routine in `code/03_build_panel.py` against ONS boundaries already served in EPSG:27700, so no reprojection is required at any point. The OSGB36 to WGS84 transform was never needed.
