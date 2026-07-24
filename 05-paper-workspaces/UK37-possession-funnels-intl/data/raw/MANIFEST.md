# UK-37 data manifest

All files retrieved 2026-07-23 by direct open download (no registration, no
login, no wall of any kind). Raw payloads live in data/raw/ (gitignored);
this manifest is the committed record. Total on disk: about 10.3 MB, far
under the 2 GB cap. Total download this gate: about 10 MB plus nothing from
the US leg (Freddie SFLLD already on disk in the shared workspace).

## Raw files

| File | Source URL | Bytes | sha256 (first 16) | Licence | Coverage |
|---|---|---|---|---|---|
| moa-open-data.csv | https://opendata.centralbank.ie/dataset/23075b1d-a112-4ae8-b1b2-f52eea3c2a6e/resource/8013ade5-b6fa-4be7-8bb9-39bce48116c8/download/moa-open-data.csv (catalogued on data.gov.ie as residential-mortgage-arrears-and-repossession-statistics) | 2,367,862 | 67b8ac6b677928f8 | CC BY 4.0 | Quarterly 2009Q3-2026Q1 (67 quarters, no gaps; 2026Q1 vintage partial: Banks PDH block absent). PDH and BTL, Banks and Non-Banks. Arrears duration buckets, legal status, repossessions, restructures, borrower co-operation, duration in legal proceedings |
| courts_ie_annual_report_2017.csv ... courts_ie_annual_report_2024.csv (8 files) | https://data.courts.ie/files/annual-report/YYYY/annual-report-YYYY.csv for YYYY in 2017-2024 | 11,089-11,904 each | 2df06dd0fbe79926, b9e3e131cc23d2b9, 0e115761b04a3f38, a2d6a08f3fc73237, 93b1fade38444ec9, 1bf12c7d9c4237e9, 83bc7f143eb56339, 1a32f8b94ad8deb6 | CC BY 4.0 (stated on data.courts.ie) | Annual incoming and resolved case counts by jurisdiction and category; civil Property (Possession) rows used; 2017-2024 |
| ine_eh_24468.csv | https://www.ine.es/jaxiT3/files/t/es/csv_bdsc/24468.csv?nocab=1 | 1,648 | c904afe347407824 | INE open data (Ley 12/1989; reuse with attribution) | Quarterly 2014T1-2026T1; ejecuciones hipotecarias iniciadas on viviendas habituales of personas fisicas, national |
| ine_eh_7709.csv | https://www.ine.es/jaxiT3/files/t/es/csv_bdsc/7709.csv?nocab=1 | 271,327 | e839f6acd14e5ad4 | as above | Quarterly 2014T1-2026T1; ejecuciones hipotecarias iniciadas e inscritas by naturaleza de la finca, national and by comunidad autonoma |
| ine_eh_7711.csv | https://www.ine.es/jaxiT3/files/t/es/csv_bdsc/7711.csv?nocab=1 | 143,623 | 7e5678bde9675b1e | as above | Quarterly 2014T1-2026T1; viviendas con ejecucion hipotecaria iniciada by estado (nueva/usada) |
| cgpj_series_crisis_tsj_2026T1.xlsx | https://www.poderjudicial.es/stfls/ESTADISTICA/FICHEROS/Crisis/Series%20-%20Efecto%20de%20la%20crisis%20en%20los%20organos%20judiciales%20por%20TSJ%201T-2026_revisado.xlsx | 971,666 | 6c72240817fc88e2 | CGPJ estadistica judicial, public reuse with attribution | Quarterly by TSJ region: ejecuciones hipotecarias presentadas 2007T1-2026T1 (77 quarters); lanzamientos practicados total and by originating procedure (ejecucion hipotecaria vs LAU vs otros) 2013T1-2026T1 (53 quarters) |
| cgpj_lanzamientos_pjs_2013_2025.xlsx | https://www.poderjudicial.es/stfls/ESTADISTICA/FICHEROS/Crisis/Lanzamientos%20por%20PJs_2013_%202025.xlsx | 123,733 | 6d6023a2b5c738ae | as above | Lanzamientos by partido judicial 2013-2025 (kept for the G1 geography arm; not parsed at Stage-0) |
| fhfa_fpr_1q2026.pdf | https://www.fhfa.gov/document/d/fprp/foreclosure-prevention-refi-fpm-report-1q2026 | 6,387,936 | 4bdd0fa9981d092a | US public domain (federal work) | FHFA Foreclosure Prevention, Refinance and FPM report, 2026Q1 edition, 46 pages; Enterprise foreclosure starts, third-party and foreclosure sales, home-retention actions. Extracted to machine-readable form at G1 by code/01_fhfa_tables.py (tables 1(i) and 4, 17 quarters 2022Q1-2026Q1, identities verified) |

## G1 additions, retrieved 2026-07-24 by direct open download (no registration, no login, no wall)

Courts Service of Ireland annual report PDFs, for the orders-granted transcription
(code/02_ie_orders_transcribe.py; open CSVs carry incoming and resolved only).
Licence: Courts Service publications, Irish PSI; statistics transcribed with
page-level provenance recorded in results/ie_orders.json.

| File | Source URL | Bytes | sha256 (first 16) |
|---|---|---|---|
| courts_ie_annual_report_2017.pdf | https://www.courts.ie/docs/default-source/sept-15-files/courts-annual-reports/courts-service-annual-report-2017.pdf | 4,935,884 | b9634f1d08bf3166 |
| courts_ie_annual_report_2018.pdf | https://www.courts.ie/docs/default-source/sept-15-files/courts-annual-reports/courts-service-annual-report-2018.pdf | 5,001,386 | 3dc88ad00dafc8d2 |
| courts_ie_annual_report_2019.pdf | https://www.courts.ie/docs/default-source/sept-15-files/courts-annual-reports/courts-service-annual-report-2019.pdf | 4,328,197 | 4b9a0f144e34ec53 |
| courts_ie_annual_report_2020.pdf | https://www.courts.ie/docs/default-source/sept-15-files/courts-annual-reports/courts_service_annual_report_2020.pdf | 8,348,259 | 75201d3b4b99500a |
| courts_ie_annual_report_2021.pdf | https://www.courts.ie/docs/default-source/sept-15-files/courts-annual-reports/courts_service_annual_report_2021.pdf | 10,397,778 | c3849101233ee65a |
| courts_ie_annual_report_2022.pdf | https://www.courts.ie/docs/default-source/sept-15-files/the-courts-service-annual-report-2022-final.pdf | 7,690,084 | e64c4e30270df54d |
| courts_ie_annual_report_2023.pdf | https://www.courts.ie/docs/default-source/sept-15-files/courts-service-annual-report-2023.pdf | 7,005,524 | 9c88ec8c40a42192 |
| courts_ie_annual_report_2024.pdf | https://www.courts.ie/docs/default-source/courts-annual-reports/courts-service-annual-report-2024.pdf | 11,042,685 | ee7da0161a77293b |

G1 downloads total about 58.7 MB; running workspace total about 69 MB, far
under the 2 GB cap. The Spanish (INE, CGPJ), Irish CBI and courts CSVs and
the FHFA PDF pulled 2026-07-23 are already their final current vintages
(2026Q1/1T-2026 editions); no re-pull was needed at G1.

## On-disk inputs reused (not downloaded by this gate)

- Freddie Mac SFLLD: raw quarterly zips 1999-2025 in 02-datasets/Freddie
  Data (39 GB) and the shared processed sample
  _shared-credit-data/data/processed/freddie_sample_parts (107 origination
  quarters x 50,000 loans = 5,350,000 loans; fields include property_state,
  ever_d180, terminal_zb, default_period, last_reporting). Licence: Freddie
  Mac SFLLD Terms of Use (research use permitted, no redistribution; the
  released artefact ships as build scripts, never rows).
- UK-16 workspace: MoJ possession CSVs (2026Q1 edition, OGL v3), MLAR
  long-run detailed tables (FCA/BoE, reuse with attribution), UK-16
  results/headline.json and the mlar.py parser. See UK-16 DATA-MANIFEST.md.

## Non-English sources: original field names and translation mapping

Central Bank of Ireland (English, Irish-specific terms):
- PDH = principal dwelling house (owner-occupier primary residence)
- BTL = buy-to-let
- "repossessed on foot of an order" = repossession executed under a court
  order; "voluntarily surrendered/abandoned" = handed back or abandoned
  without court enforcement

INE (Spanish -> English):
- Ejecuciones hipotecarias iniciadas e inscritas = mortgage foreclosure
  proceedings initiated and registered (certificaciones from property
  registrars)
- Fincas rusticas / urbanas = rural / urban properties
- Viviendas = dwellings; vivienda habitual = habitual (primary) residence;
  vivienda principal = main dwelling
- Personas fisicas / juridicas = natural / legal persons
- Periodo 2014T1 = 2014 quarter 1; Total nacional = national total
- Number format: dot as thousands separator (3.328 = 3,328)

CGPJ (Spanish -> English):
- Ejecuciones hipotecarias presentadas = mortgage foreclosure cases filed
  (ingresadas at first-instance courts)
- Lanzamientos practicados = evictions carried out (by court service)
- Lanzamientos derivados de ejecucion hipotecaria = evictions arising from
  mortgage foreclosure; L.A.U. = Ley de Arrendamientos Urbanos (rental
  evictions); otros = other procedures
- TSJ = Tribunal Superior de Justicia (17 regional high courts); partido
  judicial = judicial district
- Workbook layout fact (measured): the TOTAL row stores uncached formula
  strings for 2012T4-2024T2; national series must be computed as the sum of
  the 17 TSJ rows (cross-checked equal to every numeric TOTAL cell, max
  abs diff 0)

## Known vintage and continuity caveats (measured at Stage-0)

1. CBI open CSV 2026Q1 is a partial vintage (3 of 4 entity-format cells on
   headline rows; Banks PDH absent). Latest complete quarter: 2025Q4.
2. CBI arrears-severity buckets changed twice: over-180-days bucket
   2009Q3-2012Q2; over-720-days bucket 2012Q3-2019Q2; finer buckets (1-2,
   2-5, 5-10, over 10 years) from 2019Q3. Splice over-720 = sum of 2-5,
   5-10, over-10; boundary step 2019Q2 40,989 to 2019Q3 38,753 (-5.5%,
   within the prevailing quarterly decline trend).
3. CBI arrears-total rows carry fewer than 4 entity-format cells in
   2009Q3-2012Q1 (non-bank reporting population phased in) and some
   repossession rows omit cells in single quarters (zero-omission vs
   suppression to be reconciled against the published release tables at G1).
4. Courts Service open CSVs cover 2017-2024 only; orders-granted detail and
   pre-2017 years are annual-report PDF grade (documented granularity limit,
   not a wall).
5. INE EH series starts 2014T1; CGPJ lanzamientos-by-procedure starts
   2013T1; both starts are the Spanish definitional breaks, alongside RDL
   6/2012, RDL 27/2012, CJEU Aziz C-415/11 and Ley 1/2013.
6. FHFA report is PDF-grade; no registration, but table extraction is a G1
   task.
