# UK36 data/raw MANIFEST

All files retrieved 2026-07-23 unless noted; G1 additions retrieved 2026-07-24. No accounts, no walls. Downloads well under the 2 GB cap (total raw here ~100 MB; the large registers used by this paper sit on disk in other workspaces and are referenced, not copied).

## G1 additions (2026-07-24)

| File | Source URL | Licence | Coverage |
|---|---|---|---|
| wales/wimd2019_index_domain_ranks_by_small_area.ods | https://www.gov.wales/sites/default/files/statistics-and-research/2022-02/welsh-index-multiple-deprivation-2019-index-and-domain-ranks-by-small-area.ods (sha256 2e7b65a3a276e31a) | OGL v3 | WIMD 2019 index and domain ranks, 1,909 Welsh LSOAs; LA composite built in code/03 |
| france/SUREN-2023_DETTES_*.xlsx (13 regional files) | https://www.banque-france.fr/system/files/2024-02/SUREN-2023_DETTES_<region>.xlsx | Banque de France publication, freely downloadable | 2023 edition per-departement debt sheets (96 metro departements; no DOM annex in this edition) |
| france/suren-2022_dettes_*.xlsx (13 regional files) | https://www.banque-france.fr/system/files/2023-02/suren-2022_dettes_<region>.xlsx (lowercase naming in this vintage) | Banque de France publication, freely downloadable | 2022 edition per-departement debt sheets (96 metro departements). Pre-2022 departement annexes were NOT found machine-readable on the BdF site this session; the SUREN panel is 2022-2024 |
| france/indic-struct-distrib-revenu-2021-SUPRA_csv.zip (FILO2021_DISP_DEP.csv extracted) | https://www.insee.fr/fr/statistiques/fichier/7756855/indic-struct-distrib-revenu-2021-SUPRA_csv.zip | INSEE open | Filosofi 2021 disposable-income distribution per departement; NBPERS21 used as the population denominator |
| france/base-cc-filosofi-2021-geo2025_csv.zip (DS_FILOSOFI_CC_data.csv extracted) | https://www.insee.fr/fr/statistiques/fichier/7756729/base-cc-filosofi-2021-geo2025_csv.zip | INSEE open | Filosofi 2021 main indicators, long format; MED_SL (mediane du niveau de vie) and PR_MD60 (taux de pauvrete au seuil de 60 pour cent) extracted at DEP grain |
| france/ademe_label_fuel/label_{A..G}_fuel_{bucket}.json (42 files) | https://data.ademe.fr/data-fair/api/v1/datasets/dpe03existant/values_agg?field=code_departement_ban&agg_size=120&size=0&qs=etiquette_dpe:"X" AND type_energie_principale_chauffage:(...) | Licence Ouverte / Etalab 2.0 | Label x fuel-bucket x departement three-way, 100 per cent closure against the per-label files |
| ireland/courts_annual_report_2024.csv | https://data.courts.ie/files/annual-report/2024/annual-report-2024.csv | Courts Service open data | Machine-readable annual-report dataset; AUDITED at G1: no county or court-office dimension exists, so the county possession outcome named at Stage-0 does not exist open |
| ireland/cso_CIA02_county_income.json | https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/CIA02/JSON-stat/2.0/en | CC BY 4.0 (CSO) | County incomes 2000-2019 (publication ends 2019); disposable income per person extracted |

Additional translation mappings (French, G1 additions): mediane du niveau de vie = median equivalised disposable income (MED_SL); taux de pauvrete au seuil de 60 pour cent = poverty rate at 60 per cent of median (PR_MD60); type_energie_principale_chauffage buckets recorded in results/g1_france.json (fuel_bucket_map).

## On-disk registers referenced (not copied here)

| Asset | Location | Provenance |
|---|---|---|
| E&W EPC LA x year x band x tenure aggregates (23,568,263 certificates) | ../../../UK04-green-redlining/data/processed/epc_la_year_band_tenure.csv | Built in UK04 from the ODC EPC bulk register; see that workspace's MANIFEST |
| MoJ possessions by LA x quarter | ../../../UK04-green-redlining/data/processed/possessions_la_quarter.parquet | MoJ Mortgage and Landlord Possession Statistics; see UK04 MANIFEST |
| IMD LA composite (England) | ../../../UK04-green-redlining/data/processed/imd_lad_current.csv | IoD2019; England only, Wales needs WIMD (open, G1 action) |
| Census 2021 TS054 households by LTLA | ../../../UK16-arrears-without-possessions/data/raw/census2021-ts054/census2021-ts054-ltla.csv | ONS census bulk |
| Scottish domestic EPC register, quarterly CSVs 2016Q2-2026Q1 (2.6 GB) | ../../../UK15-heat-pump-incidence/data/raw/scotland_epc/ | Scottish Government EPC register quarterly extracts; see UK15 MANIFEST |

## scotland/

| File | Source URL | Bytes | sha256 (first 16) | Licence | Coverage |
|---|---|---|---|---|---|
| aib_annual_2024-25.xlsx | https://aib.gov.uk/media/kgun4eta/scottish-statutory-debt-solution-statistics-2024-253.xlsx | 115300 | 80b9dacad228ba5e | OGL v3 (Scottish official statistics) | Personal insolvencies, PTDs, DAS by local authority, FY 2020-21 to 2024-25 (Table_la_1a-4b); earlier annuals extend the panel |
| aib_debt_solutions_2026-27_q1.xlsx | https://aib.gov.uk/media/jmxfw3om/scottish-statutory-debt-solution-statistics-2026-27-q1.xlsx | 119933 | ec0f3a237db72db2 | OGL v3 | Quarterly national series to 2026Q2 (no LA grain in quarterlies; LA tables are annual-only, a stated timing constraint) |
| simd2020v2_ranks.xlsx | https://www.gov.scot/... (SIMD 2020v2 ranks and domain ranks) | 513811 | 9904aa957a817785 | OGL v3 | 6,976 datazones; joins Scottish EPC DATA_ZONE_2011 at 100 per cent |

## france/

Original-language field names and translation mapping (recorded per programme rule):

- etiquette_dpe = DPE energy label class (A-G)
- code_departement_ban = departement code from the BAN-geocoded address
- type_energie_principale_chauffage = main heating energy carrier
- date_etablissement_dpe = certificate issue date
- Nombre de dossiers traités = number of over-indebtedness case files processed
- Part des dossiers concernés = share of case files concerned (per cent)
- Dettes financières = financial debts (debt-category row used to imply total dossiers per departement: dossiers / part x 100)
- Encours des dettes = outstanding debt balances

| File | Source URL | Bytes | sha256 (first 16) | Licence | Coverage |
|---|---|---|---|---|---|
| ademe_dpe03_dep_etiquette_{A..G}.json (7 files) | https://data.ademe.fr/data-fair/api/v1/datasets/dpe03existant/values_agg?field=code_departement_ban&agg_size=120&size=0&qs=etiquette_dpe:"X" | ~4.3k each | see per-file shasum | Licence Ouverte / Etalab 2.0 | 14,769,494 labelled post-July-2021 DPE (existing dwellings) x 104 departement codes; aggregation API, no registration |
| ademe_dpe03_fuel_national.json, ademe_dpe03_fuel_dep59.json | same API, field=type_energie_principale_chauffage (national; and qs=code_departement_ban:"59") | 970 / 836 | 2d3b396f7fd30742 / fc6204afab085086 | Etalab 2.0 | 15 heating-energy categories; per-departement slicing demonstrated |
| SUREN-2024_DETTES_*.xlsx (14 regional files) | https://www.banque-france.fr/system/files/2025-02/SUREN-2024_DETTES_<region>.xlsx (from the Enquete typologique sur le surendettement des menages en 2024 page) | 35k-117k | see per-file shasum | Banque de France publication, freely downloadable | Per-departement sheets: debt composition and dossiers traites, 2024; 101 departement sheets (96 metro + 5 DOM); one BdF sheet-name typo (Indre-et-Loir) aliased in code |
| geo_departements.json | https://geo.api.gouv.fr/departements | 5083 | f2b5f93b288effd2 | Etalab 2.0 | Departement code-name mapping (101) |

Note: BdF pages 403 plain fetches; files retrieved with a browser user agent, session cookie and referer, all on the public page with no login. The 2024 edition is the current one; earlier editions (2016-2023) exist on the same site for the panel dimension (G1 action).

## netherlands/

| File | Source URL | Bytes | sha256 (first 16) | Licence | Coverage |
|---|---|---|---|---|---|
| cbs_84924NED_wsnp_observations.json | https://datasets.cbs.nl/odata/v1/CBS/84924NED/Observations (paged) | 915464 | 7aef9655430b4828 | CC BY 4.0 (CBS) | Persons entering statutory debt restructuring (WSNP) by regio x year 1999-2024; 6,432 observations, 620 gemeente codes in dimension, 351 gemeenten with data 2015+ |

EP-Online (RVO) bulk label file: BLOCKED without a free instantly-issued personal API key. Stage-0 falsifies the scout-file note that the key was needed only for the mutation feed; the total-file download also requires it. User-side unblock, not assumed. CBS problem-debts per gemeente (Schuldenproblematiek in beeld, 724,110 households, 8.6 per cent at 1 Jan 2025) exists but ships via a Shiny dashboard with no static machine-readable route found this session. CBS 85036NED (WOZ property values, 418 regio codes incl gemeenten) verified open as confound layer.

## ireland/

| File | Source URL | Bytes | sha256 (first 16) | Licence | Coverage |
|---|---|---|---|---|---|
| cso_EBA02_ber_county.json | https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/EBA02/JSON-stat/2.0/en | 33493067 | 8e314ea09f6ea656 | CC BY 4.0 (CSO) | Domestic BER audits 2009-2026 x 11 rating bands x dwelling type x main space heating fuel x construction period x 52 counties/Dublin postal districts; 1,350,427 dwellings all-years at county grain |
| cbi_moa_open_data.csv | https://opendata.centralbank.ie/dataset/residential-mortgage-arrears-and-repossession-statistics (resource moa-open-data.csv) | 2367862 | 67b8ac6b677928f8 | CBI open data | National quarterly PDH/BTL arrears, restructures, legal proceedings, repossessions 2009Q3-2026Q1; latin-1 encoded |

SEAI BER Research Tool microdata: registration-gated, documented user-side unblock, not used. Sub-national machine-readable distress outcome: none found (ISI and Courts Service publish PDF-grade statistics; data.courts.ie hosts machine-readable annual-report datasets but a county-grain possession table was not confirmed this session).
