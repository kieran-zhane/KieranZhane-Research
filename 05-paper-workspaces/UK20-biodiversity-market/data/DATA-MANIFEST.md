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

## 2. Datasets NOT yet pulled (join targets for G2)

These are confirmed open and are downloaded at G2, not at the Stage-0 gate. The register already carries the join keys to all of them.

- Planning-application record. Open via planning.data.gov.uk and individual LPA planning registers. Join key: planningReference and localPlanningAuthority, present and 100 percent populated on all 2419 allocations (127 need a whitespace trim).
- Statutory Biodiversity Metric habitat list, Natural England. Open. Maps habitat type to distinctiveness band; needed for the RQ3 distinctiveness transition matrix. Join key: habitat type string.
- English Indices of Deprivation 2019 at LSOA (MHCLG). Open. For the nature-deprivation join around each gain-site grid reference. Needs the LSOA boundary set and a point-in-polygon join (geopandas / pyproj, absent from the shared venv; a G2 tooling item).

## Tooling note
The shared venv lacks geopandas, pyproj, shapely and requests. Grid references are parsed to easting and northing in pure Python (`code/00_stage0.py`, 312 of 312 parse), which supports distance work. The OSGB36 to WGS84 transform and the LSOA polygon join are deferred to G2 with a geo stack; this is a tooling gap, not a data gap. No packages were installed (16 agents share the venv).
