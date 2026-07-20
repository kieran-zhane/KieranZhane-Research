# UK16 (CR-1) data manifest

All files retrieved 2026-07-20 by direct open download (no registration, no
login). Raw payloads live in data/raw/ (gitignored); this manifest is the
committed record. Total on disk: about 11.6 MB, far under the 2 GB cap.

## Raw files

| File | Source URL | Bytes | sha256 (first 16) | Licence | Coverage |
|---|---|---|---|---|---|
| mortgage-landlord-possession-csvs-2026-q1.zip | MoJ Mortgage and Landlord Possession Statistics, gov.uk collection (data-visualisation CSVs, Jan-Mar 2026 edition); copy of the file already in 02-datasets/data/raw/possessions/ (identical bytes) | 5,384,181 | 3393e90daa97ab4c | OGL v3 | court CSV: quarterly, England and Wales, 218 courts, 1999-2026Q1; LA CSV: 363 LA codes, 2003-2026Q1; both with possession_type (Mortgage separable) and the full action funnel (Claims, Outright_Orders, Suspended_Orders, Warrants, Repossessions) |
| mlar-statistics-detailed-long-run.xlsx | https://www.fca.org.uk/publication/data/mlar-statistics-detailed-long-run.xlsx | 1,251,136 | b0afc4d91697632c | FCA/BoE open publication (copyright BoE and FCA, reuse with attribution) | MLAR detailed tables, quarterly 2007Q1-2026Q1 (77 quarters); table 1.7 carries arrears by severity band (five bands plus in possession), forbearance shares (temporary concession, formal arrangement, none), new possessions, possession sales, possession stocks, capitalisations |
| mlar-statistics-summary-long-run.xlsx | https://www.fca.org.uk/publication/data/mlar-statistics-summary-long-run.xlsx | 296,811 | fbf80e5c21670646 | as above | MLAR summary tables, same window |
| moj_possession_tables_2026q1.ods | https://assets.publishing.service.gov.uk/media/6a0dbce2b1dfdb3c06e906a8/Mortgage_and_Landlord_Possession_Tables_Q1_Jan_to_Mar_2026.ods | 294,101 | 2d8513a8d306e603 | OGL v3 | MoJ national tables, Jan-Mar 2026 edition. Note: pandas lacks odfpy in the shared venv; read via stdlib zip/XML if needed (national series reproducible from the court CSV anyway) |
| mhclg_table_1300_claims_orders_historical.xls | https://assets.publishing.service.gov.uk/media/5a74c6dded915d502d6cae96/201408a_Table_1300.xls (gov.uk live tables on repossession activity) | 47,616 | 096ad42cf7ae7fea | OGL v3 | Annual UK series 1969-2013, CML-sourced: mortgages outstanding, arrears 6-12 months, arrears 12 months plus, properties taken into possession |
| mhclg_table_1301.xls | https://assets.publishing.service.gov.uk/media/5a7d87fded915d497af70009/201408_Table_1301.xls | 44,032 | aa5d1425dd3a595b | OGL v3 | Annual England and Wales 1990-2013: possession claims issued and claims leading to an order, split mortgage vs landlord |
| mhclg_table_1302.xls | https://assets.publishing.service.gov.uk/media/5a7e3c9c40f0b62305b81af5/201408a_Table_1302__chart_.xls | 50,688 | 1cad04ce6b1838f3 | OGL v3 | Chart companion to 1300/1301 (kept for provenance) |
| mhclg_table_1303.xls | https://assets.publishing.service.gov.uk/media/5a7e02ff40f0b62305b803a6/201408_Table_1303.xls | 141,312 | 43ae988e4d12a509 | OGL v3 | Mortgage Rescue Scheme monitoring (forbearance-institution context, 2009-2014) |
| census2021-ts054.zip | https://www.nomisweb.co.uk/output/census/2021/census2021-ts054.zip | 4,074,446 | aa07311021776a93 | OGL v3 (ONS Census 2021) | TS054 Tenure at ctry/rgn/utla/ltla/msoa/lsoa/oa; ltla file: 331 England and Wales authorities; owns-with-mortgage separable at every geography |

Extracted directories: CSVs/ (from the MoJ zip), census2021-ts054/ (from the
Nomis zip).

## Known join caveat (measured, not hypothetical)

MoJ LA codes across the full 2003-2026 window match Census 2021 LTLA codes at
91.4% (331 of 362); codes active in 2024+ match at 98.1%. The gap is the 2023
local government reorganisation (Cumberland, Westmorland and Furness, North
Yorkshire, Somerset successors) plus pre-2019 predecessor codes. A standard
ONS LTLA lookup (2021 to 2023 boundaries) closes it; scheduled as a G1 task.

## User-side enhancement (not a blocker)

Commons Library briefing SN04769 (Mortgage arrears and repossessions) carries
the long quarterly national series to 1987 and CML quarterly detail for
episode 1. Its file host, researchbriefings.files.parliament.uk, sits behind a
Cloudflare bot check that blocks automated download (HTTP 403 to curl,
verified 2026-07-20); per programme rules no bypass was attempted. If wanted:
download SN04769.pdf and its data annex in a normal browser from
https://commonslibrary.parliament.uk/research-briefings/sn04769/ and drop them
into data/raw/. Stage-0 passed without it: Tables 1300/1301 carry the
episode-1 comparison at annual frequency.

## Not yet pulled (G1 covariate layer, all known-open)

- Land Registry Price Paid (price-to-income leverage covariate; bulk copy
  already in 02-datasets/data/raw/house_prices).
- BoE Bankstats effective rates on outstanding vs new mortgages.
- HMCTS court backlog statistics (civil justice quarterly) for the court
  capacity arm of RQ3.
- English IMD 2019 (copy already in 02-datasets/data/raw/deprivation).
