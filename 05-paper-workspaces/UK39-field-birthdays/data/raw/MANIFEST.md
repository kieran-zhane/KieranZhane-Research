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


## EP-Online (Netherlands national energy-label register), retrieved 2026-07-30

Source: EP-Online Public REST API, base https://public.ep-online.nl/api/v5,
operated by RVO for the Ministry of the Interior. Authentication is the raw API
key in the Authorization header; the key is held in .secrets/ep_online_key
(gitignored) and read at runtime by _shared-infrastructure/code/ep_online_client.py.
Full endpoint, schema and limitation notes in
_shared-infrastructure/docs/EP-ONLINE-ACCESS.md.

Licence: data.overheid.nl records this webservice as "Geen open licentie" (no open
licence). Freely downloadable to any holder of a free key, but not released under
an open licence. Analyse and publish aggregates; never commit or redistribute rows.

| File | Source | Bytes | sha256 | Coverage |
|---|---|---:|---|---|
| ep-online/v20260701_v4_csv.zip | GET /Mutatiebestand/DownloadInfo?fileType=csv&xmlVersion=4 | 231152689 | 0b6bccd8f2bee37a | Complete file (totaalbestand) published 2026-07-01, last processed mutation sequence 19743253. 6,185,693 certificate rows, 42 columns, semicolon-delimited, 1,576,946,838 bytes uncompressed. Most recent certificate per building only; superseded certificates purged. Registration years 2016 to 2026 (earlier certificates have passed their ten-year validity). Stored once and hard-linked into the three consuming workspaces. |

### Dutch field names and the English reading used in this paper

Registratiedatum = certificate registration date; Opnamedatum = survey date;
GeldigTot = valid until (survey date plus ten years); Certificaathouder =
certificate holder, the registering assessor firm; SoortOpname = survey type
(Basisopname basic, Detailopname detailed); Status = registration trigger
(Vergunningsaanvraag permit application, Oplevering completion, Bestaand existing
stock); Berekeningstype = calculation method and release; OpBasisVanReferentiegebouw
= derived from a reference building; Gebouwklasse = building class (W dwelling,
U non-residential); Gebouwtype = building type; Gebouwsubtype = position within
the block; SBICode = industrial classification code, non-NTA 8800 surveys only;
Postcode = six-character postcode; Huisnummer = house number; Huisletter = house
letter; Huisnummertoevoeging = house-number suffix; Detailaanduiding = additional
identifying detail; BAGVerblijfsobjectID = BAG addressable-object identifier for a
dwelling unit; BAGLigplaatsID = BAG mooring identifier; BAGStandplaatsID = BAG
pitch identifier; BAGPandIDs = BAG building identifiers; Projectnaam = project
name; Projectobject = project object description; Bouwjaar = construction year;
GebruiksoppervlakteThermischeZone = usable floor area of the thermal zone, square
metres; Compactheid = compactness; Energieklasse = energy label class (A+++++ to
G); EnergieIndex = energy index, the pre-NTA 8800 performance index;
EnergieIndexEMGForfaitair = energy index using EMG default values; Energiebehoefte
= energy demand indicator EP1 and BENG1, kWh per square metre per year;
PrimaireFossieleEnergie = primary fossil energy use EP2 and BENG2;
PrimaireFossieleEnergieEMGForfaitair = the same on EMG default values;
AandeelHernieuwbareEnergie = share of renewable energy EP3 and BENG3;
AandeelHernieuwbareEnergieEMGForfaitair = the same on EMG default values;
Temperatuuroverschrijding = risk of summer overheating, the July
temperature-exceedance indicator; Warmtebehoefte = heat demand;
EisEnergiebehoefte, EisPrimaireFossieleEnergie, EisAandeelHernieuwbareEnergie and
EisTemperatuuroverschrijding = the BENG1, BENG2, BENG3 and overheating
requirements; BerekendeCO2Emissie = calculated carbon dioxide emissions;
BerekendeEnergieverbruik = calculated energy use. In the mutation XML,
Mutatiedatum = file date, Mutatievolgnummer = mutation sequence number, Stuurcode
= control code, Pandcertificaat = building certificate; Soort_opname and
Gebruiksoppervlakte_thermische_zone are the XML spellings of two CSV columns, and
the XML writes decimals with a point where the CSV uses a comma.

### What this serves in UK-39

The Netherlands arm, previously blocked. The complete file dates the NTA 8800
method switch of 1 January 2021 to the month. Ten fields go from zero population
in every earlier month to 77.73 per cent in 2021-01 (SoortOpname, Status,
BAGPandIDs, GebruiksoppervlakteThermischeZone, Compactheid, Energiebehoefte,
PrimaireFossieleEnergie, AandeelHernieuwbareEnergie, Temperatuuroverschrijding,
Warmtebehoefte); two die at the same event (EnergieIndex and
EnergieIndexEMGForfaitair, 49.13 per cent before against 0.04 per cent after).
Berekeningstype confirms it independently: older Dutch methods to 2020, NTA 8800
releases from 2021. Register-specific caveat carried into the paper: this is a
current-label snapshot, so monthly counts are survivors and pre-2021 months are
attenuated by supersession and by the ten-year validity; population shares within
a month are the measurement used, and the discontinuities are zero to full.
Built by code/11_nl_ep_online_field_matrix.py into
results/nl_ep_online_field_matrix_monthly.json and
data/processed/nl_ep_online_field_matrix_monthly.csv.
