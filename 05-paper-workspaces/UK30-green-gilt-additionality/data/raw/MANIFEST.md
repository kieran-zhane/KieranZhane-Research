# UK30 (SUS-5) — raw data manifest

Retrieval date: 2026-07-21 · Retrieved by: Stage-0 gate agent · Method: direct open HTTPS download (curl), no account, no wall bypass.
Licence for all files below: Crown copyright, Open Government Licence v3.0 (HMT / DMO / NS&I publications on GOV.UK and dmo.gov.uk).

## Green Financing Allocation Reports (HMT / DMO) — the primary dataset

| File | Bytes | SHA-256 | Source URL | Coverage |
|---|---|---|---|---|
| allocation_report_2022_data.xlsx | 17607 | a7382da1942395826b4d0f95998ffa5ff4bb36d56f40d605caa446edb2ed460e | https://assets.publishing.service.gov.uk/media/632e092be90e0711d40cf100/Allocation_Report_Table_for_Publication.xlsx | Table of allocations, first report (FY2020-21 and FY2021-22); 27 named expenditures |
| allocation_report_2022.pdf | 1719860 | 8adb78df1afae40a25bf0ad16502cacb2fb87a98c1aed451d307182f51e93867 | https://assets.publishing.service.gov.uk/media/63315d5c8fa8f51d2491ae27/11138-HHG-HMT-UK_Green_Financing_Allocation_Report__Accessible_2.pdf | First allocation report narrative, published 26 Sept 2022 |
| allocation_impact_report_2023_data.xlsx | 4200797 | 0d7b08d3d62a03986c47afad40c5bfffbe74e531f7da203a293f7ef31f9dbb5a | https://assets.publishing.service.gov.uk/media/651446f788281e000db4e974/Allocation_and_Impact_Report_2023_Data.xlsx | Second report data (FY2022-23) plus reported-metrics matrix: 47 impact metrics x 27 expenditures |
| allocation_impact_report_2023.pdf | 7411721 | 22fdbb2b48902d90a826b42248661b542394a89aaad4a0f0b591af852bf47c70 | https://assets.publishing.service.gov.uk/media/651446cdb1bad4000d4fd916/HMT-UK_Green_Financing_Allocation_Impact_Report_2023_Accessible.pdf | Second (allocation and impact) report narrative, published 28 Sept 2023 |
| allocation_report_2024_data.xlsx | 735735 | 5236ad70cee23c12fa8231a72537f328b4a58884390dc4b15da1e88ba921adad | https://assets.publishing.service.gov.uk/media/670fd89f92bb81fcdbe7b9c3/Allocation_Report_2024_Data.xlsx | Third report data (FY2023-24); consolidated master table: 52 named expenditures x department x FY (2020-21 to 2023-24) |
| allocation_report_2024.pdf | 7151521 | 805f397c4b212a1dbb9208c713652b247332e080aab2833768df0be5c71690c2 | https://assets.publishing.service.gov.uk/media/6717ae60e319b91ef09e383a/HMT-UK_Green_Financing_Allocation_Report_2024_Accessible.pdf | Third allocation report narrative, published 17 Oct 2024 |
| green_financing_framework_2021.pdf | 11594985 | 41f07d4bcf1688a90d67a54366547b269eb8e0372fc9f75a334b10510f0daf6e | https://assets.publishing.service.gov.uk/media/60f008d78fa8f50c7f08ae6e/20210630_UK_Government_Green_Financing_Framework.pdf | Framework, published 30 June 2021; eligible-expenditure categories context |

## Country and Regional Analysis (HMT) — the public departmental-spending join target for RQ1

| File | Bytes | SHA-256 | Source URL | Coverage |
|---|---|---|---|---|
| cra_2024_database.xlsx | 2537230 | 69d382210d0461c91d34d1c1d957357de636ed22139d3c75684fbcfada0eec51 | https://assets.publishing.service.gov.uk/media/673c6cf29a48a5ab14acc374/CRA_2024_Database_for_Publication.xlsx | Segment-level outturn 2019-20 to 2023-24; dept x org x segment x COFOG x region x year |
| cra_2023_database.xlsx | 2577024 | 1bfd3d31e2aed44d0ee33e0ffcb98b7bdcac800d46c2bcc33cc8a81477abb5ba | https://assets.publishing.service.gov.uk/media/65807c9023b70a0013234b6b/CRA_2023_Database_for_Publication.xlsx | Segment-level outturn 2018-19 to 2022-23 (robustness, earlier pre-period) |
| cra_2023_interactive.xlsx | 580398 | 5890bb7e63a69959bf2f159e399d4e24b5ac1fa34bb0462ea1a1083f0e5e9489 | https://assets.publishing.service.gov.uk/media/65807ca823b70a000d234b71/CRA_2023_Interactive_Table.xlsx | Interactive tables, nominal and real terms |

Total raw footprint: about 37 MB (well under the 2 GB cap).

## Access notes

- Nothing here is registration-walled. All files are direct open downloads under OGL v3.0. No user-side unblock is required.
- The March 2026 DMO document (pr060326.pdf) was checked and is the Green Financing Framework 2025, not an allocation report, so it was not retained as a data file.
- The join constraint found at Stage-0 is granularity, not access: CRA and PESA resolve to accounting segment and COFOG function, not to the named programmes in the allocation reports. See STAGE0.md.

## Reproduction

Downloaded with: curl -sSL -A "Mozilla/5.0 (Macintosh; research-download)" -o <file> <url>. Re-verify integrity with: shasum -a 256 <file>.
