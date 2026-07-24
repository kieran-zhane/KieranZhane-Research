# UK39 data/raw MANIFEST

Retrieval date for all Stage-0 acquisitions: 2026-07-23. No accounts were created; no walls bypassed.

## G1 additions (2026-07-24)

No new bulk data was downloaded at G1; the full-file matrices were computed on the on-disk Freddie and EPC files and via the ADEME aggregation API (no row-level storage). One documentation file was retrieved for the schema chronology:

### Freddie Mac SFLLD Release Notes (documentation, not data)
- Source URL: https://www.freddiemac.com/fmac-resources/research/pdf/release_notes.pdf
- Retrieved: 2026-07-24 (January 2026 edition, 480.5 KB)
- Used for: dating the schema events of the instrument fields (Release 21 October 2018, Release 24 April 2020, Release 25 September 2020, Release 28 July 2021); quotes recorded in results/schema_chronology.json
- Not stored under data/raw (documentation; URL and retrieval date are the provenance)

### ADEME data-fair API, G1 aggregation queries
- Per-field by-year populated counts for all 22 dpe-france fields and 219 of 230 dpe03existant fields (11 description_* fields rejected by the _exists_ endpoint, recorded in results/dpe_field_matrix.json), plus monthly series for the demonstration fields. Retrieved 2026-07-24. No bulk rows stored.

## Downloaded this stage

### hmda/hmda_2017_dc_all-records_labels.zip
- Source URL: https://files.consumerfinance.gov/hmda-historic-loan-data/hmda_2017_dc_all-records_labels.zip
- Retrieved: 2026-07-23
- Bytes: 1,074,302 (zip); extracted csv 26,427,720 bytes
- sha256 (zip): 487ae93446ce435d81654f87d3b3809fd7ddc1086482d6801935041638a4fee9
- sha256 (csv): c86df2b0414c3601c30ecda42dcb8bb275063016ad13f5dfda0bd52d04f8c462
- Licence: US public domain (CFPB HMDA historic public data)
- Coverage: HMDA LAR 2017, District of Columbia, all records, labels release; 30,927 records, 78 columns of which 46 are code fields (label duplicate columns excluded)

### hmda/hmda_2018_dc_lar.csv
- Source URL: https://ffiec.cpb.gov data browser API, https://ffiec.cfpb.gov/v2/data-browser-api/view/csv?years=2018&states=DC (served via redirect from files.ffiec.cfpb.gov, three-year dataset)
- Retrieved: 2026-07-23
- Bytes: 12,431,608
- sha256: ba3d297f5de844188305b426e1da62991b912f0aefeb7f0e0ce2f9b079a06787
- Licence: US public domain (FFIEC/CFPB HMDA public LAR)
- Coverage: HMDA LAR 2018, District of Columbia; 31,345 records, 99 fields

## Queried via open API (no bulk files stored; aggregates in results/stage0.json)

### France DPE, ADEME data-fair API
- Base URL: https://data.ademe.fr/data-fair/api/v1/datasets
- Datasets: dpe-france (DPE Logements avant juillet 2021, 10,728,950 records); dpe03existant (DPE Logements existants depuis juillet 2021, 15,280,141); dpe02neuf (1,404,131); dpe-tertiaire (515,562); dpe01tertiaire (551,595)
- Retrieved: 2026-07-23
- Licence: Licence Ouverte (Etalab) via ADEME open data
- What was pulled: dataset record counts, full field schemas (22 fields old register, 230 fields new), records-by-year and records-by-month-2021 aggregations on date_etablissement_dpe, and per-field populated counts via _exists_ queries. No row-level bulk download at Stage 0.
- Original-language field names are retained as-is throughout (no translation applied at Stage 0). Key terms: date_etablissement_dpe = date the certificate was established; etiquette_dpe = energy label class; consommation_energie = energy consumption; annee_construction = construction year. A full translation mapping ships with the G1 schema chronology.

## Blocked (user-side, documented; nothing downloaded)

### Netherlands EP-Online (RVO)
- Probed URLs: https://public.ep-online.nl/api/v5/Mutatiebestand/DownloadInfo and https://public.ep-online.nl/api/v5/PandEnergielabel/AdresseerbaarObject/... both return HTTP 401 without an API key ("Valid API key required to access this resource").
- The key is free, instant and self-service (epbdwebservices.rvo.nl) but creating it is an account action reserved to the user (programme rule; WAVE3-REPLICATION section 9 named unblock).
- No open mirror carries the field-level population history needed for the NTA 8800 check.

## On disk already (not duplicated here; provenance lives with the source directories)

### Freddie Mac SFLLD
- Location: 02-datasets/Freddie Data/ (historical_data_1999 to 2025, quarterly zips, 39 GB)
- Used: historical_data_2006Q3.zip performance file, streamed read-only via the shared adapter _shared-credit-data/code/gse_freddie.py
- Licence: Freddie Mac Single-Family Loan-Level Dataset terms (research use)

### UK EPC domestic certificates (England and Wales)
- Location: 02-datasets/data/raw/epc/certificates-2012.csv to certificates-2026.csv (approx 20 GB, uniform 93-column schema)
- Used: sampled chunks (head plus interior, up to 500,000 rows per year file), read-only
- Licence: open data under the EPC register terms (Domestic Energy Performance Certificates, DLUHC/MHCLG open data)
