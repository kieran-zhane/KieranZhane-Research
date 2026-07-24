# UK-41 data/raw manifest (Stage-0)

Retrieval date for all entries: 2026-07-23. All sources open, no registration, no
walls. Bytes are accounted against the 2 GB per-candidate cap; parquet sources were
read by HTTP range requests (only selected columns fetched, never the full file),
and the fetched-byte counts are recorded here and in results/stage0.json.

## 1. gaspar.zip

- Source URL: https://files.georisques.fr/GASPAR/gaspar.zip
- Publisher: Ministere de la Transition ecologique, base GASPAR via Georisques
- Vintage: 2026-07-08 (member files carry the date suffix)
- Bytes: 9,621,641 (full download, kept on disk)
- sha256: 1a97380eae6842658c44a5ae07c569f3d06ea8086973501f210b788317ebfbe8
- Licence: Licence Ouverte (Etalab)
- Coverage: member catnat_gaspar_2026-07-08.csv, 247,701 certification acts
  (commune x peril x episode), event start dates 1982-08-15 to 2026-05-09,
  34,699 unique communes. Grants only; no refusal records (Stage-0 check 5).

Field translation mapping (catnat_gaspar, French to English):

| French field | Meaning |
|---|---|
| id_gaspar | GASPAR internal identifier of the certification record |
| code_commune | INSEE commune code (5 characters, includes Corsican 2A/2B) |
| libelle_commune | commune name |
| num_risque_jo | peril code as numbered in the Journal Officiel |
| lib_risque_jo | peril label (see below) |
| date_debut | event start date |
| date_fin | event end date |
| date_signature_arrete | date the certification decree (arrete) was signed |
| date_publication_jo | publication date in the Journal Officiel |
| date_modification | last modification date of the record |

Peril labels: Inondations et/ou Coulees de Boue = floods and/or mudflows;
Secheresse = drought (clay subsidence); Mouvement de Terrain = ground movement;
Tempete = storm; Chocs Mecaniques lies a l'action des Vagues = wave action;
Glissement de Terrain = landslide; Poids de la Neige = snow load; Inondations
Remontee Nappe = groundwater flooding; Grele = hail; Secousse Sismique =
earthquake; Avalanche = avalanche; Effondrement et/ou Affaisement = collapse
and/or subsidence.

## 2. SIRENE StockUniteLegale (parquet, range-read, not stored raw)

- Source URL: https://static.data.gouv.fr/resources/base-sirene-des-entreprises-et-de-leurs-etablissements-siren-siret/20260701-093003/stock-stockunitelegale-parquet.parquet
- Publisher: INSEE via data.gouv.fr
- Vintage: stock of 2026-07-01
- Remote size: 700,520,520 bytes; bytes actually fetched: 192,375,842
  (columns siren, etatAdministratifUniteLegale, dateCreationUniteLegale over
  all 241 row groups, 723 range requests)
- Licence: Etalab open licence (INSEE Sirene open data since 2017)
- Coverage: 29,803,585 legal units, of which 16,722,675 active (A) and
  13,080,910 ceased (C); ceased units retained with state
- Derived file: data/processed/ul_slim.parquet

Field translation mapping (subset used):

| French field | Meaning |
|---|---|
| siren | 9-digit legal unit identifier |
| etatAdministratifUniteLegale | administrative state: A = active, C = ceased |
| dateCreationUniteLegale | legal unit creation date |

## 3. SIRENE StockEtablissement (parquet, range-read, not stored raw)

- Source URL: https://static.data.gouv.fr/resources/base-sirene-des-entreprises-et-de-leurs-etablissements-siren-siret/20260701-093629/stock-stocketablissement-parquet.parquet
- Publisher: INSEE via data.gouv.fr
- Vintage: stock of 2026-07-01
- Remote size: 2,193,088,813 bytes; bytes actually fetched: 385,811,015 in the
  completed read (census columns siren, etablissementSiege,
  etatAdministratifEtablissement, codeCommuneEtablissement over all 353 row
  groups via 1,437 range requests, plus a three-row-group field-population
  sample with full address columns). A first read attempt was terminated by the
  operating system mid-stream; its partial fetches (bounded above by roughly
  0.3 GB) are not in the byte counter, which still leaves total usage near
  1 GB against the 2 GB cap.
- Licence: Etalab open licence
- Coverage: 43,700,154 establishment rows, of which 26,903,164 closed (F) and
  16,796,990 active (A); closed establishments retained with state
- Derived files: data/processed/etab_census.parquet,
  data/processed/etab_fieldsample.parquet

Field translation mapping (subset used):

| French field | Meaning |
|---|---|
| siren | parent legal unit identifier |
| siret | 14-digit establishment identifier (siren + nic) |
| etablissementSiege | true if this establishment is the current legal seat (siege) |
| etatAdministratifEtablissement | administrative state: A = active, F = closed |
| codeCommuneEtablissement | INSEE commune code of the establishment's physical address |
| numeroVoieEtablissement | street number |
| typeVoieEtablissement | street type |
| libelleVoieEtablissement | street name |
| codePostalEtablissement | postal code |
| libelleCommuneEtablissement | commune name |
| dateCreationEtablissement | establishment creation date |
| dateDebut | start date of the current period (for closed rows, the closure period) |
| activitePrincipaleEtablissement | main activity (NAF code) |

## 4. bodacc_collective_2024-01-01_2024-12-31.csv

- Source URL: https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/annonces-commerciales/exports/csv with filter familleavis='collective' and dateparution in 2024, selected columns
- Publisher: DILA (Direction de l'information legale et administrative), BODACC
- Bytes: 104,656,581 (full download, kept on disk)
- sha256: aa536e6decebb345d6a1fa226027926b5c03da5c9627818c253ca8ffbf67f966
- Licence: Licence Ouverte 2.0
- Coverage: 175,892 collective-procedure notices published in 2024; portal
  depth 2008-2026 (annual counts in stage0.json); 93.82 per cent of window
  notices carry a parsable 9-digit SIREN in the registre field

Field translation mapping (subset used):

| French field | Meaning |
|---|---|
| id | notice identifier |
| dateparution | publication date in BODACC |
| typeavis | notice type (annonce, rectificatif, annulation) |
| familleavis = collective | collective procedures (insolvency) family |
| registre | RCS registration: SIREN with and without spaces |
| ville | debtor city as published |
| cp | debtor postal code |
| numerodepartement | department code |
| tribunal | court |
| jugement | JSON: famille (judgment family), nature (e.g. jugement d'ouverture de liquidation judiciaire = opening of judicial liquidation; redressement judiciaire = receivership; sauvegarde = safeguard; cloture pour insuffisance d'actif = closure for insufficiency of assets), date (judgment date), complementJugement (free text, includes administrator names and addresses) |

Judgment natures, translated (2024 window, top): closure for insufficiency of
assets; opening of judicial liquidation; deposit of the schedule of claims;
opening of receivership; conversion into judicial liquidation; list of
post-opening claims; adoption of a recovery plan.

## G1 additions (retrieved 2026-07-24)

The G1 build extends BODACC to the full 2021-2025 collective-procedure record and
range-reads five more SIRENE establishment columns. Byte accounting continues
against the 2 GB cap; the running total after G1 is 1,313,708,569 bytes (1.31 GB).

### 5. BODACC collective-procedure year files (2021, 2022, 2023, 2025)

Same source, publisher and licence as entry 4 (DILA BODACC, familleavis='collective',
OpenDataSoft export, Licence Ouverte 2.0, no account). 2024 is the cached Stage-0
file. Bytes and sha256 also in results/g1_bodacc.json.

| file | bytes | sha256 | notices |
|---|---|---|---|
| bodacc_collective_2021-01-01_2021-12-31.csv | 65,952,834 | 457aa320e78297876f6d7cdf3c8f26dd13671f7ace7e77a2b71bfa91ed1ec2f2 | 126,069 |
| bodacc_collective_2022-01-01_2022-12-31.csv | 70,892,200 | 2fc92a1476cd986895bccaba62c973a009232ba72276288c99f62e826bc77f9a | 122,673 |
| bodacc_collective_2023-01-01_2023-12-31.csv | 87,588,408 | 3d71039af5d65c7ec72d8f57dcdc18f7bc1f04c1dadcab8af487d24951d11a32 | 147,276 |
| bodacc_collective_2025-01-01_2025-12-31.csv | 117,321,810 | 15b06dc03253c3133e892c9e28e469510ce30db660494ee9f426695678d9fa2a | 197,602 |

Coverage: 769,512 notices across the five years (2021-2025); 99.54 per cent are
initial notices ("annonce"); parsable 9-digit SIREN on 91.1 to 94.3 per cent of
notices per year. Opening judgments classified (open_liq, open_rj, open_sauv,
open_other), judgment-dated, deduped to 242,120 opening events in
data/processed/bodacc_events.parquet. jugement.date used as the event date, with
the parution date as fallback (needed on 4.1e-6 of events) and a [2015, 2026]
sanity clamp (4.1e-5 of events).

### 6. SIRENE StockEtablissement extra columns (parquet, range-read, not stored raw)

- Same source URL and vintage as entry 3 (INSEE StockEtablissement stock of
  2026-07-01), read by HTTP range requests.
- Bytes actually fetched: 279,488,238 (columns dateCreationEtablissement,
  dateDebut, activitePrincipaleEtablissement,
  nomenclatureActivitePrincipaleEtablissement, trancheEffectifsEtablissement over
  all 353 row groups, 1,060 range requests). Row order verified aligned with the
  Stage-0 census read on row group 0 (creation and NAF exact match).
- Derived file: data/processed/etab_extra.parquet (43,700,154 rows, row-aligned
  with etab_census.parquet). 78.3 per cent carry a NAF rev-2 code (mapped to the
  21 official INSEE activity sections; the 21.7 per cent on older nomenclatures
  form an explicit residual section "X"). Creation date missing on 7.8 per cent.

Field translation mapping (subset used):

| French field | Meaning |
|---|---|
| dateCreationEtablissement | establishment creation date |
| dateDebut | start of the current administrative period (closure period for closed rows) |
| activitePrincipaleEtablissement | main activity code (NAF) |
| nomenclatureActivitePrincipaleEtablissement | which NAF nomenclature the code is in (NAFRev2 used) |
| trancheEffectifsEtablissement | headcount band code |

### Frozen panel (data/processed/panel/, uk41-panel-1.0.0)

catnat_acts.parquet (247,701 acts, typed), cohorts.parquet (flood2023 1,480 /
flood2022 749 / drought2022 6,903 communes, clean and post-contamination flags),
universe.parquet (22,294,044 establishment rows, alive-window 2021-2025, both
address concepts, sector/age/size, up to four SIREN opening dates),
commune_size.parquet, controls.json (22,910 control communes with no CatNat act
of any peril 2021-2025). Refused-certification observability re-pinned against the
frozen gaspar.zip vintage: grants only, no decision field in any member; RQ2's
refusal quasi-experiment stays cut (results/g1_panel.json).
