# UK25 (CR-5) -- raw data manifest

Manifest recorded: 2026-07-21 . Files retrieved: 2026-07-20 to 2026-07-21
Workspace: 05-paper-workspaces/UK25-la-s114-distress
Total raw size on disk: about 18 MB (well under the 2 GB cap)
All sources open. No account, login, or wall bypass was used.

Licences: gov.uk and Debt Management Office material is Crown copyright under the Open Government Licence v3.0. The section 114 compilation is from Wikipedia under CC BY-SA 4.0 and is a secondary source, flagged for replacement by a primary-source compilation at G1.

MANIFEST.md in this directory is a byte-identical copy of this file, kept because the root gitignore tracks only data/raw/MANIFEST.md.

## 1. MHCLG local-authority revenue outturn (RS/RO returns), by authority

Source: gov.uk collection "Local authority revenue expenditure and financing", MHCLG (formerly DLUHC/MHCLG), individual-local-authority data files per financial year.
Landing: https://www.gov.uk/government/collections/local-authority-revenue-expenditure-and-financing
Coverage on disk: 15 vintages, 2010-11 to 2024-25, every English authority (411 to 446 authority rows per year). E-code identifier throughout; ONS code from 2014-15.

| file | bytes | sha256 |
|---|---|---|
| mhclg_ro/Revenue_Outturn_Summary__RS__data_2010-11_by_LA_-_27-Nov-2012-v2.xls | 2068480 | c6d58a01545aa83f2ac13a52fe150c9eba8cc118eced09a26886457b41dd04ef |
| mhclg_ro/Revenue_Outturn_Summary__RS__data_2011-12_by_LA_-_Revised_28-Nov-2013.xls | 1911296 | 02da49acc333650576480e6ef670f65883e984fd4181e0a1d2a12e70d06e618b |
| mhclg_ro/Revenue_Outturn_Summary__RS__data_2012-13_by_LA__Revised__-_18-Feb-2014.xls | 1737216 | 7533daf31d63fc9b7399aa7456cac1f2b36494afc542c013bfbd8922f517abe4 |
| mhclg_ro/Revenue_Outturn_Summary__RS__data_2013-14_by_LA_-_Revised_28-Jan-2015.xls | 1804800 | 70a060b35dca81b03cd3dbc6d16a0ac5c9621c1857f969ad02358969536f9a9f |
| mhclg_ro/Revenue_Outturn_Summary__RS__data_2014-15_by_LA_-_02-Feb-2016.xls | 1778176 | be49515422447ef17d207bf2d12d35aa0362b738fc143125364de60be9ff02e9 |
| mhclg_ro/RS_2015-16_data_by_LA_-_Revision.xlsx | 485093 | 4a4b811a33fb96cd4fbd58be28e3fec2caa7b44385947ae497c99cb523082cae |
| mhclg_ro/RS_2016-17_data_by_LA.xlsx | 487381 | 391b46e4d51ba0bac58946288270235e4e01816d8b09acd15736e9e825ee1bc6 |
| mhclg_ro/RS_2017-18_data_by_LA_-_revised_.ods | 448422 | 2df8f88121c1b8b4a39a26c4f07c0254a5bc012219c8a0a73d99937f0fdf14ac |
| mhclg_ro/RS_2018-19_data_by_LA.ods | 456247 | 66625f79e6f6fdfbfa2acd31af405d03ac4b0de86fe61d7e93b3e7c486938847 |
| mhclg_ro/RS_2019-20_data_by_LA.ods | 434694 | 1c3c8ee88b6b680e7e1f2282e3d0fbdc3beb3414be49422886966d5f89651635 |
| mhclg_ro/RS_2020-21_data_by_LA_March_2025.ods | 465712 | f53828107bb9af9bdb6c1ac5de80f78835c81bce42374540c555e252c8e330bf |
| mhclg_ro/RS_2021-22_data_by_LA_July_2025.ods | 459062 | 4b0085336e136ca61179b8b65b9f7269f0d1b21fe51a08b7e9e7c65cd8da5758 |
| mhclg_ro/RS_2022-23_data_by_LA.ods | 439959 | 6bb869626bba0755dfff58a438b22eeaf6ff1f4c62d8a46ba34e5b53a949e2ac |
| mhclg_ro/RS_2023-24_data_by_LA.ods | 432081 | 5c822b2aaca8d86fef45300b9e67991deafb093fd956f8ee881397444c047704 |
| mhclg_ro/RS_LA_Data_2024-25_data_by_LA.ods | 394496 | cfbf78c41ced0c8a03165edcbf024199180b782113c6a7acb7b2e74d1d8c290c |

## 2. Council-tax and non-domestic-rates collection rates (Table 6)

Source: gov.uk collection "Collection rates and receipts of council tax and non-domestic rates", MHCLG.
Landing: https://www.gov.uk/government/collections/council-tax-statistics
Coverage on disk: 3 sampled years; ONS-keyed. Full annual series is a G1 pull.

| file | bytes | sha256 |
|---|---|---|
| counciltax/Table_6_2015-16.xlsx | 93581 | d9ccf28abae555efa3a5a01254fe05727c24e6f0079bba04254ed4cb018dd46f |
| counciltax/Table_6_2020-21_revised.xlsx | 91965 | 19fce2b60703496c853bf88211bfca967328b02a8cd3d738eca531581fa1870b |
| counciltax/Table_6_2024-25.ods | 118820 | 43e2f8dda0aa70acf08804dcef9394096822c66d139e132af25ac5b35ea48998 |

## 3. PWLB lending (Debt Management Office)

Source: UK Debt Management Office, PWLB lending facility data.
Landing: https://www.dmo.gov.uk/ (PWLB loans in reporting period; PWLB fair-value / year-end extract).
Coverage on disk: 6 monthly transaction files (Jan to Jun 2026), each loan named by counterparty with amount, rate, term; plus the 2026 year-end loan-level stock extract (16,076 loans, 1,456 borrowers, advance dates 1946 to 2026, outstanding principal, rate, maturity).

| file | bytes | sha256 |
|---|---|---|
| pwlb/2026yearendvalues.xls | 3224064 | e3fa62dec9883956f8f8b0f2b6caef1f75263dab6badf77dc03819e2628c30ab |
| pwlb/pwl202601.xls | 33792 | fdec7a13dce36c09f516be44a9d3a95039d0a1d6501cf147fa3da5439591331f |
| pwlb/pwl202602.xls | 58368 | a6ecabec0c8e09b3be4bd89e34f43cc6c70fcde930beb4a1fccc8f5c39b50c65 |
| pwlb/pwl202603.xls | 71168 | 24497284fb32d0376ff3a53a2b8094c1c2a633aa3c0489aaacc95295a89408e8 |
| pwlb/pwl202604.xls | 32256 | 5e82433ebad0476a94e3ce954fcd733d013977bdd9eec4968a43c8b3d6b72816 |
| pwlb/pwl202605.xls | 17920 | 2a89f76f9cd3b2ef3b6375c7d2ecbb597126c32c48af8e004bc28bc0ccc52f2b |
| pwlb/pwl202606.xls | 33280 | dabb4e856a74390a83809538c58f1dab2e4746ec6412cf87ead01f6ee6c12ba9 |

## 4. Exceptional Financial Support (EFS)

Source: gov.uk collection "Exceptional financial support for local authorities", MHCLG, per-year named-authority pages.
Landing: https://www.gov.uk/government/collections/exceptional-financial-support-for-local-authorities
Coverage on disk: 2024-25, 2025-26, 2026-27 per-year pages plus the collection index (saved HTML). 87 authority-year entries, 50 distinct authorities. Prior years (2020-21 to 2023-24) to be added from the collection index and historical releases at G1.

| file | bytes | sha256 |
|---|---|---|
| efs/efs_2024-25_gov_uk.html | 113475 | d46f3954924d68c44e5931925301a32690d6be8d9609f8f1f16e7a8715dfff51 |
| efs/efs_2025-26_gov_uk.html | 104332 | 61bd135e3f22db2549301b422f3e2afbb74c99692c757e183076481ba320d925 |
| efs/efs_2026-27_gov_uk.html | 92171 | b7c3fd22841fbe72259e80b98e5302106ed97f87e2c1a2ea4a9a148de2d8f731 |
| efs/efs_collection_gov_uk.html | 77356 | 3b4b36d12e9115ed8298f986b60fa6dec58ef8ad8a7a185c21355661f79fcaf0 |

## 5. Section 114 notices (secondary compilation)

Source: Wikipedia, "Section 114 notice", saved HTML (CC BY-SA 4.0). Secondary source: 17 dated notices, 11 modern (2018 onward), 13 distinct authorities. To be replaced or corroborated at G1 by a primary-source list from council records and Local Government Chronicle reporting, and checked for currency (the compilation runs to late 2023).

| file | bytes | sha256 |
|---|---|---|
| s114/section_114_notice_wikipedia.html | 569957 | 608f97a1edaa09b485e7393f0d7cf3adf01175cce6ace2cb58ae9a624ee24330 |

## 6. Audit-delay record (not yet retrieved; G1 action)

Directory data/raw/audit/ is empty. Required for RQ3 (audit delay or disclaimer as a distress predictor). Open sources, to be downloaded at G1:
- Public Sector Audit Appointments (PSAA): outstanding-audit-opinions and completion statistics, https://www.psaa.co.uk/
- National Audit Office: local-audit and financial-sustainability reports, https://www.nao.org.uk/
- Financial Reporting Council and MHCLG local-audit backlog and reset publications, via https://www.gov.uk/government/collections
User-side steps required: none expected (all open); confirm authority-keyed granularity on download.

## Reader note

odfpy is not installed in the shared venv; ODS files are parsed by code/ods_reader.py (stdlib zip plus XML). Old .xls read via xlrd, .xlsx via openpyxl, HTML tables via pandas.read_html with lxml.
