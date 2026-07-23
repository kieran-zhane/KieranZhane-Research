# UK-34 data/raw manifest

Retrieval date for all downloads: 2026-07-23. All sources are public PDFs on official supervisor websites; no account, wall or CAPTCHA was involved. Hashes computed by code/00_stage0.py and verified against this table.

| File | Source URL | Bytes | sha256 | Licence / terms | Coverage |
|---|---|---|---|---|---|
| boe_cbes_2021_results_may2022.pdf | copied from UK-8 workspace (original: bankofengland.co.uk, Results of the 2021 CBES, May 2022) | 1702276 | f2742f7af07ef3a2c080e390f9f206bf01db5d5ed2feb4cce815e95b4f8bcf82 | Bank of England copyright; public report | CBES results, 78 pp; sectoral Chart 4.4 (7 sectors x 3 scenarios) |
| ecb_2022_cst_report.pdf | https://www.bankingsupervision.europa.eu/ecb/pub/pdf/ssm.climate_stress_test_report.20220708~2e3cc0999f.en.pdf | 1131998 | 30fbb1789738ca0e73199361c3da5ab2fdb97c66d83aeb0e0320562669f43194 | ECB copyright; reproduction permitted with attribution | 2022 SSM climate risk stress test aggregate report, 57 pp; short-term disorderly scenario 2022-2024; Chart 14 (22 sectors) |
| fed_pilot_csa_summary_2024.pdf | https://www.federalreserve.gov/publications/files/csa-exercise-summary-20240509.pdf | 2191551 | b61f0b1de38d3f90da87f229600a76d6f719c4094470b98a39aeb6a88040b840 | US government work; public | Pilot CSA summary (9 May 2024), 46 pp; 6 BHCs; transition 2023-32, physical one-year 2023 |
| boc_osfi_pilot_final_2022.pdf | https://www.bankofcanada.ca/wp-content/uploads/2021/11/BoC-OSFI-Using-Scenario-Analysis-to-Assess-Climate-Transition-Risk.pdf | 2407957 | 2dd4756d4f3d0fa69bd684e34e6c9a5aa0d6f693dfc518d0267b9264b2c13269 | Bank of Canada terms; public report | BoC-OSFI pilot final report (Jan 2022), 62 pp; Charts 16-18 sector PD changes, nodes 2030/2040/2050 |
| apra_cva_results_2022.pdf | https://www.apra.gov.au/system/files/2022-11/Information%20Paper%20-%20Climate%20Vulnerability%20Assessment%20Results_0.pdf | 1099894 | bd893e9fe119fa472aaf39bd9291683150c69008996a9c5ec2ce78e6ed195f7f | APRA publication; public | CVA results information paper (Nov 2022), 43 pp; 5 banks; ANZSIC-division and SA4 loss rates; changes from 2030 to 2050 |
| acpr_pilot_results_2021.pdf | https://acpr.banque-france.fr/system/files/2025-02/20210602_as_exercice_pilote_english.pdf | 3717499 | d6bd6785547b299a3c54c382b745e8325b04608f5c9a82a85fd78588603d6832 | ACPR / Banque de France publication; public | ACPR 2020 climate pilot main results (June 2021, English), 61 pp; supplementary replacement-leg check only; intervals 2025/2035/2050 |

Note: the CBES file is a byte-identical copy of UK-8's data/raw/boe_cbes_2021_results_may2022.pdf; all hashes above match results/stage0.json.

Realisation registers touched at Stage-0 (no bulk downloads made in this workspace):

| Register | Route | Stage-0 evidence |
|---|---|---|
| Eurostat sts_rb_q (quarterly bankruptcy declarations by NACE grouping) | Eurostat dissemination API, live JSON call in 00_stage0.py | 9 activity groupings incl. total; BKRT indicator; EA20 quarters 2022-Q1 to 2026-Q2; 756 values in the checked slice |
| EBA transparency exercise credit templates | on disk in UK-19 workspace (TE2020_autumn to TE2025) | TE2024 tr_cre.csv: 19 distinct nonzero NACE sector codes; periods 202309-202406 |
| UK Insolvency Service record-level insolvencies by SIC | on disk in UK-8 workspace | section x quarter panel: 902 rows, 41 quarters (2016Q1-2026Q1), 22 sections |
| OSB insolvency statistics (CA); ASIC insolvency statistics (AU); APRA quarterly ADI statistics (AU); FFIEC CDR public (US) | official portals, reachability GET only | all HTTP 200 on 2026-07-23 |

Non-English source note: none of the Stage-0 inputs required translation; the ACPR report was used in its official English edition. The French edition remains the original; if the ACPR leg is ever activated, the original-language field names and translation mapping will be recorded here per programme rule.
