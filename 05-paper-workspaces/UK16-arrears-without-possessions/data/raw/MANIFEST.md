# UK16 (CR-1) raw data manifest

Paper: Arrears Without Possessions, forbearance institutions and the UK
mortgage distress pipeline 1990-2026.

All files retrieved by direct open download on 2026-07-20. No registration,
no login, no wall or CAPTCHA bypassed. Payloads are gitignored; this manifest
is the committed record (the repository gitignore un-ignores
`05-paper-workspaces/*/data/raw/MANIFEST.md` for exactly this purpose).
Hashes and byte counts below were recomputed from disk on 2026-07-22 by the
O4.8 Stage-0 gate run and match the 2026-07-20 download. Total on disk 92 MB,
against a 2 GB cap.

## Downloaded payloads

| File | Bytes | sha256 |
|---|---|---|
| mortgage-landlord-possession-csvs-2026-q1.zip | 5,384,181 | 3393e90daa97ab4cac5457d8d9c62c44a4d029847a2fb17bd5632d84fdb8b07c |
| mlar-statistics-detailed-long-run.xlsx | 1,251,136 | b0afc4d91697632cb05ebf8458e303d828dc5214679cf7c5358270de036e7a6d |
| mlar-statistics-summary-long-run.xlsx | 296,811 | fbf80e5c216706469d48ed2ded3962086ca3916d9bb0ae4622d443d93a3a916b |
| moj_possession_tables_2026q1.ods | 294,101 | 2d8513a8d306e6036a956b0d468ee15d6640ae2f04048cf614e8de9b740c89d3 |
| mhclg_table_1300_claims_orders_historical.xls | 47,616 | 096ad42cf7ae7fea1218a8f7a9a4ad36fea6ab5c4f3911fa079813f5d6c612e0 |
| mhclg_table_1301.xls | 44,032 | aa5d1425dd3a595b4675762c68323cb076a7e3f7494d24f392bf92c9279807b5 |
| mhclg_table_1302.xls | 50,688 | 1cad04ce6b1838f35051cea99ced2973e2378bc0a790dde3763d6b7f3649f62d |
| mhclg_table_1303.xls | 141,312 | 43ae988e4d12a5090de311c78b423a488dda993e88a97b0f696b604f8db09d16 |
| census2021-ts054.zip | 4,074,446 | aa07311021776a93fdd7e8f6b3ad261b919305ef821ae68174fb1a66b85304c2 |

## Extracted files the Stage-0 pipeline actually reads

| File | Bytes | sha256 |
|---|---|---|
| CSVs/court CSV.csv | 24,709,937 | c5b9bba7fb2272f71eb0cae56cfa621cfe96f379f84fba1f2c950cab05ead5a8 |
| CSVs/LA CSV.csv | 45,351,792 | f682778297293cde8e67f69b4732893c446a590b0ecb508fc0a466dce92faced |
| CSVs/MAP_CSV.csv | 41,152 | ddf9367c430d81c39caaba7e285015b7be671121e7d8d761ed3ef1ab960c13b7 |
| census2021-ts054/census2021-ts054-ltla.csv | 31,748 | 81484b4c45b6a8cb3d3781942916adbf31ae8958286893a94e489949dc403355 |

## Source, licence and coverage

### MoJ Mortgage and Landlord Possession Statistics (zip and ods)

Source: Ministry of Justice, gov.uk collection, data-visualisation CSVs and
national tables, January to March 2026 edition. The ods national tables are
at
https://assets.publishing.service.gov.uk/media/6a0dbce2b1dfdb3c06e906a8/Mortgage_and_Landlord_Possession_Tables_Q1_Jan_to_Mar_2026.ods

Licence: Open Government Licence v3.

Coverage, measured not assumed: court CSV 333,095 rows, of which 91,485 are
mortgage actions, quarterly 1999 to 2026 Q1, 218 courts. LA CSV 528,532 rows,
144,698 mortgage, 2003 to 2026 Q1, 363 local authority codes. Both carry
possession_type (Mortgage separable from landlord) and all five funnel
actions: Claims, Outright_Orders, Suspended_Orders, Warrants, Repossessions.
England and Wales only. 2026 is a partial year, one quarter.

Note: pandas in the shared venv lacks odfpy, so the ods cannot be read
directly. This is not a blocker, because the national series is reproducible
by aggregating the court CSV; the ods is kept for provenance and for a later
vintage-revision check.

### FCA and Bank of England MLAR long-run tables (xlsx)

Source: https://www.fca.org.uk/publication/data/mlar-statistics-detailed-long-run.xlsx
and https://www.fca.org.uk/publication/data/mlar-statistics-summary-long-run.xlsx

Licence: joint FCA and Bank of England open publication, reuse with
attribution.

Coverage: quarterly 2007 Q1 to 2026 Q1, 77 quarters, UK, regulated plus
non-regulated lending. Table 1.7 carries arrears by severity band as a
percentage of balance (1.5 to 2.5, 2.5 to 5, 5 to 7.5, 7.5 to 10, 10 or
more, plus an in-possession line), forbearance shares (a temporary
concession, a formal arrangement, neither), new possessions in quarter,
possession sales in quarter, and stocks of possessions at end quarter.

Parsing caveat, measured: table 1.7 repeats every series three times as
section A regulated, section B non-regulated, and section C the published
total. A plus B equals C in all 77 quarters once footnote markers are
handled. One cell carries a footnote marker glued to the number, the
regulated arrears-stock cell at 2015 Q1, stored as the string
`(a)      131507`. A naive numeric read turns that into a blank and a naive
sum then reports it as zero, understating the 2015 Q1 arrears stock by 62%
(78,754 against the true 210,261). code/00_stage0.py strips the marker and
prefers the published total row. Any downstream code reading this workbook
must do the same.

### MHCLG live tables 1300 to 1303 (xls)

Sources:
- 1300: https://assets.publishing.service.gov.uk/media/5a74c6dded915d502d6cae96/201408a_Table_1300.xls
- 1301: https://assets.publishing.service.gov.uk/media/5a7d87fded915d497af70009/201408_Table_1301.xls
- 1302: https://assets.publishing.service.gov.uk/media/5a7e3c9c40f0b62305b81af5/201408a_Table_1302__chart_.xls
- 1303: https://assets.publishing.service.gov.uk/media/5a7e02ff40f0b62305b803a6/201408_Table_1303.xls

Licence: Open Government Licence v3.

Coverage: table 1300, annual UK 1969 to 2013, 45 years, CML-sourced:
mortgages outstanding, arrears 6 to 12 months, arrears 12 months or more,
properties taken into possession. Table 1301, annual England and Wales 1990
to 2013: possession claims issued and claims leading to an order, mortgage
separable from landlord. Table 1302 is the chart companion, table 1303 is
Mortgage Rescue Scheme monitoring 2009 to 2014, both kept for provenance and
forbearance-institution context. These tables carry episode 1 (1990 to 1992),
which the MoJ CSVs do not reach.

### Census 2021 TS054 tenure (zip)

Source: https://www.nomisweb.co.uk/output/census/2021/census2021-ts054.zip

Licence: Open Government Licence v3, ONS Census 2021.

Coverage: tenure of household at country, region, UTLA, LTLA, MSOA, LSOA and
OA. The LTLA file holds 331 England and Wales authorities on 2021 boundaries.
Mortgaged-tenure share (owns with a mortgage or loan over all households)
ranges 10.44% to 39.97% across LTLAs, which is the cross-sectional variation
RQ3 needs.

Boundary caveat, measured: MoJ local authority codes match TS054 codes at
91.4% over the full 2003 to 2026 window and 98.1% on codes active in 2024 and
later. The whole residual is closable. The 17 TS054 LTLAs absent from recent
MoJ data are exactly the predecessor districts of the four 2023
reorganisation unitaries (Cumberland, Westmorland and Furness, North
Yorkshire, Somerset), so aggregating them closes those four. The remaining
two unmatched MoJ codes are the 2025 re-codings of Barnsley (E08000038, from
E08000016) and Sheffield (E08000039, from E08000019). Both authorities appear
under old and new codes within 2025, so a naive join silently undercounts
Barnsley by 19.3% and Sheffield by 26.8% in that year, 0.26% of national 2024
and later mortgage claims. With both fixes the 2024 and later join reaches
100%.

## User-side blocker, documented not defeated

Commons Library briefing SN04769 (Mortgage arrears and repossessions) carries
the long quarterly national series back to 1987, which would upgrade episode
1 from annual to quarterly. Its file host,
researchbriefings.files.parliament.uk, sits behind a Cloudflare bot check
that returns HTTP 403 to automated clients (verified 2026-07-20). Per
programme rules no bypass was attempted. To unblock, download the briefing
and its data annex in a normal browser from
https://commonslibrary.parliament.uk/research-briefings/sn04769/ and drop the
files here. Stage-0 passed without it: tables 1300 and 1301 carry episode 1
at annual frequency, and the design does not depend on the upgrade.

## G1 covariate layer, pulled 2026-07-22

### Bank of England Interactive Database, rates (csv)

Retrieved 2026-07-22 by direct open download from the Interactive Database
CSV endpoint, no registration:
`https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp?csv.x=yes&Datefrom=01/Jan/1985&Dateto=01/Jul/2026&SeriesCodes=<CODE>&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N`

Licence: Bank of England, free for publication with attribution.

| File | Bytes | sha256 | Coverage |
|---|---|---|---|
| boe/IUMABEDR.csv | 9,082 | f7185637f9138fdb857add046e8a24d450ba0d285fa927e759e8b4eaae69b7a1 | Official Bank Rate, end month, 498 obs 1985-01 to 2026-06 |
| boe/IUAABEDR.csv | 812 | bdfa5e56a94ac8b449f72f796dd78b49a12dcf0137c2ca99a72a9a48dcca31e2 | Official Bank Rate, annual average, 41 obs 1985 to 2025 |
| boe/CFMHSDE.csv | 5,901 | 67ed3db879a5fc9e341efe4ce5c0543019e5f42117e2705cb944edaad2432c18 | Effective rate on the outstanding stock of sterling secured lending to households, 329 obs 1999-01 to 2026-05 |
| boe/IUMBV34.csv | 6,760 | 6c22ff2813fd79fd860ec0a5edabdd32d6f3b8c162fe2d7b75d56d5f6568c4ac | Quoted rate, 2 year fixed 75% LTV, 378 obs 1995-01 to 2026-06 |
| boe/IUMTLMV.csv | 6,757 | 5957efe8caab54bae3e82d795030a8a37cd336365aded4449d7d1f928c48f007 | Quoted standard variable rate, 378 obs 1995-01 to 2026-06 |

The Interactive Database's HTML entry points return a rendered page rather
than CSV; only the `_iadb-fromshowcolumns.asp?csv.x=yes` endpoint returns
data, and series codes outside the household secured-lending family return
HTTP 302 to an error page. Both were verified rather than assumed.

### HM Land Registry Price Paid 2025 (csv)

Source: `http://prod.publicdata.landregistry.gov.uk.s3-website-eu-west-1.amazonaws.com/pp-2025.csv`
retrieved 2026-07-22. Licence: Open Government Licence v3, contains HM Land
Registry data (c) Crown copyright and database right.

| File | Bytes | sha256 |
|---|---|---|
| landregistry/pp-2025.csv | 158,008,419 | bbf49244977435783a16942def93284b110d1464549ab8f672dc7e0557514d80 |

907,694 transactions. UK16 downloaded its own copy because the shared copy at
`02-datasets/data/raw/house_prices/pp-2025.csv` is TRUNCATED: it stops at
exactly 37,748,736 bytes (36 MiB) in the middle of a quoted field and holds
216,861 complete records, 23.9% of the file. The file is ordered by
transaction identifier rather than randomly, so the truncation is not a random
sample and any statistic computed on the shared copy is biased. This is a
defect in the shared dataset, recorded here and flagged for the programme.

### Already on disk in 02-datasets, read but not re-downloaded

- `02-datasets/data/raw/deprivation/File_10_IoD2019_Local_Authority_District_Summaries_lower_tier.xlsx`,
  English Indices of Multiple Deprivation 2019, 317 districts, OGL v3.
- `02-datasets/data/raw/house_prices/UK-HPI-full-file-2026-04.csv`, HM Land
  Registry UK House Price Index, 405 area codes, 1969 to 2026, OGL v3. Read
  in full; no truncation detected.
- `02-datasets/data/raw/earnings/ashe_resident_median_annual_pay_la_2012_2025.csv`,
  ONS ASHE resident median annual gross pay by local authority, 2012 to 2025,
  OGL v3.

### HMCTS and MoJ court throughput

Read from the MoJ possession statistics ODS already on disk, sheet `Data_3`:
mean and median weeks from mortgage possession claim to order, warrant and
repossession, 85 quarters 2005 Q1 to 2026 Q1. No separate HMCTS civil justice
download was needed. Parsing caveat, measured: the published `Data_3` header
repeats `MeanTime_WarrantPoss` and `MedTime_WarrantPoss` twice, and keying on
the name without deduplication silently blanks the warrant-to-possession
column in 62 of 85 quarters. `code/odsread.py` takes the first occurrence
only.

## Still not pulled

- ONS LTLA code-history lookup. Not needed: `code/geo.py` encodes the
  crosswalk directly and `code/01_crosswalk.py` verifies it against the data,
  reaching a 100% code join over the whole 2003 to 2026 window.
- Commons Library SN04769 quarterly national series back to 1987, still
  behind the Cloudflare bot check described below. The MoJ ODS Table 1 turns
  out to carry quarterly claims, orders, warrants, court repossessions and UK
  lender possessions from 2009 Q1 and annual figures from 1987, which is more
  than Stage-0 assumed but still leaves episode 1 annual.
