# UK35 data/raw manifest

## fr_dpe_dept17.parquet

- Source: ADEME data.ademe.fr, dataset dpe03existant (DPE Logements existants, depuis juillet 2021), lines API with select and qs=code_departement_ban:17.
- API base: https://data.ademe.fr/data-fair/api/v1/datasets/dpe03existant/lines
- Retrieval date: 2026-07-23
- Bytes: 3958670
- sha256: fe8d4e112cb25ce7e3337285dd28dd99c0ad9856d06132772d05aa71346d4861
- Licence: Licence Ouverte / Etalab 2.0 (redistribution and commercial use permitted, attribution required)
- Coverage: all 148,696 rows of departement 17 (Charente-Maritime) present in dpe03existant at retrieval, 14 selected columns. Departement chosen by the pre-registered rule: post-2021 DPE count closest to 150,000.
- Original-language field names and translation mapping:
  - numero_dpe: DPE certificate number (unique certificate id)
  - date_etablissement_dpe: date the DPE was established (issue date)
  - etiquette_dpe: energy label class A to G (the headline band)
  - etiquette_ges: greenhouse-gas label class A to G
  - numero_dpe_remplace: certificate number of the DPE this one replaces (replacement linkage)
  - identifiant_ban: Base Adresse Nationale address identifier (stable address key)
  - score_ban: BAN geocoding match confidence score
  - type_batiment: building type (maison = house, appartement = flat, immeuble = whole building)
  - code_postal_ban: postcode (BAN)
  - version_dpe: DPE method version (2.x series within the post-July-2021 instrument)
  - methode_application_dpe: method application variant (dwelling in individual or collective building etc.)
  - surface_habitable_logement: habitable floor area of the dwelling, square metres
  - complement_adresse_logement: dwelling-level address supplement (flat or floor identifier)
  - periode_construction: construction period band

## fr_dpe/ (G1 BAN-key build download, one parquet per departement)

- Source: ADEME data.ademe.fr, dataset dpe03existant (DPE Logements existants, depuis juillet 2021), lines API with select, one exhaustive query per code_departement_ban value, paginated by the API's next cursor at 10,000 rows per page.
- Coverage: the 34 pre-registered G2-subset departements (BAN departement code up to and including "33", including Corsica 2A and 2B), fixed before any pair statistic was computed on the subset; 3,857,497 rows, about 136 MB. The script (code/01_fr_download.py) is idempotent and resumable to the full census; only the pre-registered subset was fetched for this gate.
- API base: https://data.ademe.fr/data-fair/api/v1/datasets/dpe03existant/lines
- Retrieval date: 2026-07-24 (register is live; per-file byte counts and sha256 recorded in results/fr_download.json)
- Licence: Licence Ouverte / Etalab 2.0 (redistribution and commercial use permitted, attribution required)
- Files, per-file byte counts and sha256: results/fr_download.json (per_departement and sha256_per_departement)
- Original-language field names and translation mapping (17 selected columns):
  - numero_dpe: DPE certificate number (unique certificate id)
  - date_etablissement_dpe: date the DPE was established (issue date)
  - date_visite_diagnostiqueur: date of the assessor's site visit
  - etiquette_dpe: energy label class A to G (the headline band)
  - identifiant_ban: Base Adresse Nationale address identifier (stable address key)
  - score_ban: BAN geocoding match confidence score
  - type_batiment: building type (maison = house, appartement = flat, immeuble = whole building)
  - code_departement_ban: departement code (BAN)
  - version_dpe: DPE method version (2.x series within the post-July-2021 instrument)
  - surface_habitable_logement: habitable floor area of the dwelling, square metres
  - complement_adresse_logement: dwelling-level address supplement (flat or floor identifier)
  - numero_etage_appartement: floor number of the flat
  - complement_adresse_batiment: building-level address supplement
  - periode_construction: construction period band
  - annee_construction: construction year
  - type_energie_principale_chauffage: main heating energy carrier
  - type_generateur_chauffage_principal: main heating generator type (79 per cent missing in the open data)

## Registers used from disk (not duplicated here)

- England and Wales EPC register: 02-datasets/data/raw/epc, certificates-2012.csv to certificates-2026.csv (23,568,263 domestic certificate rows read at Stage-0). Held under the existing programme manifest in that location.
- Scotland EPC register: UK15-heat-pump-incidence/data/raw/scotland_epc, 40 quarterly CSVs (Q2 2016 to Q1 2026) plus the EPD publication note PDF.

## Probed, not downloaded

- Netherlands EP-Online: every v5 data endpoint requires a personal API key (Authorization header); only Ping is anonymous. No file retrieved. User-side unblock.
- RIVM energielabels_2025.zip (data.rivm.nl/data/alo/): 3,404,710,148 bytes, current-label snapshot; rejected (no superseded labels, exceeds candidate download cap).
