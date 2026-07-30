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

### Daily mutation files (mutatiebestanden), ep-online-mutaties/

GET /Mutatiebestand/DownloadInfo/{YYYY-MM-DD}, XML inside zip. The feed retains exactly one monthly cycle: probing day by day on 2026-07-30 returned HTTP 200 for 2026-06-30 to 2026-07-29 and HTTP 404 for every other date tested back to 2020-06-15. All 30 retained files were taken, 7,572,190 bytes in total; mutation sequence numbers 19,734,348 to 19,873,161 with zero gaps. Each record carries a Stuurcode: 1 adds a certificate with its full payload, 2 removes one and carries only the address identifiers.

| File | Bytes | sha256 (first 16) |
|---|---:|---|
| d20260630_v4.zip | 441668 | 9719bfd6c61ca20d |
| d20260701_v4.zip | 354380 | 32102294542757cd |
| d20260702_v4.zip | 308634 | bdc685b5fe941c9c |
| d20260703_v4.zip | 335990 | c7a4d5549262ee21 |
| d20260704_v4.zip | 25926 | 39426812dbcb39aa |
| d20260705_v4.zip | 39670 | d19d52f144557069 |
| d20260706_v4.zip | 352610 | 017b5dafea3c9ed9 |
| d20260707_v4.zip | 360047 | 89e663a283c338a5 |
| d20260708_v4.zip | 305662 | 7d3f980a6f2c9eee |
| d20260709_v4.zip | 407704 | a87d4e79c63cdfd0 |
| d20260710_v4.zip | 263240 | c15a1760c8493c75 |
| d20260711_v4.zip | 34917 | e3b1d9a536d1d2a9 |
| d20260712_v4.zip | 27824 | 69d333a060fc9221 |
| d20260713_v4.zip | 300656 | 8de679f699fd4905 |
| d20260714_v4.zip | 358322 | 7e6fce77504e0714 |
| d20260715_v4.zip | 311469 | 7ec8de78a8ff23ae |
| d20260716_v4.zip | 378603 | e19cd771eee2de69 |
| d20260717_v4.zip | 343404 | a826c677e5cdb3d3 |
| d20260718_v4.zip | 33255 | 26c3e315abb1bbd3 |
| d20260719_v4.zip | 40816 | d0e5b397dcf5ded2 |
| d20260720_v4.zip | 283759 | 5c7bcb0fb67a1819 |
| d20260721_v4.zip | 363442 | f192b5fe7244db59 |
| d20260722_v4.zip | 334751 | cbe01967f7a1178a |
| d20260723_v4.zip | 318262 | 5f967b2faf99de04 |
| d20260724_v4.zip | 298624 | 607e5bc6b852d43f |
| d20260725_v4.zip | 24681 | 1145dca8ef96d409 |
| d20260726_v4.zip | 28831 | f3e953b281364944 |
| d20260727_v4.zip | 260117 | 7912c3cb76837c2c |
| d20260728_v4.zip | 308939 | c0b0bfb017d3faec |
| d20260729_v4.zip | 325987 | 578ccb75240ce36e |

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

### What this serves in UK-35

The complete file was tested for superseded certificates and does not carry them:
of 5,668,514 distinct BAG addressable-object keys, 5,609,679 hold exactly one
certificate, and ordering every same-class same-address duplicate group by survey
date yields 98 candidate consecutive pairs in the whole register, 96 of them
same-day and one inside the 1 to 730 day window (code/08_nl_totaalbestand_duplicates.py,
results/nl_totaalbestand_duplicates.json). The Dutch leg therefore runs on the
mutation feed replayed against the complete file: every stuurcode-1 add landing
on a key that already carries a certificate is an observed supersession, and the
superseded label comes from the 1 July state. That yields 45,837 same-dwelling
repeat pairs for 1 to 29 July 2026 (code/09_nl_mutation_pairs.py,
results/nl_mutation_pairs.json, data/processed/nl_repeat_pairs_202607.csv).
