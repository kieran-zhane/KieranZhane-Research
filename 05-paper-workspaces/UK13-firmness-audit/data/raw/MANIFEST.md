# UK-13 data manifest (raw)

All files retrieved 2026-07-20 by direct open download or open API call. No accounts,
no registration, no walls. Total raw footprint 265 MB (cap 2 GB).

## NESO Data Portal: Capacity Market Register dataset
Source dataset: https://www.neso.energy/data-portal (CKAN id 0b3ab475-5622-4465-8825-9d35d03bb28b,
"Capacity Market Register"). Licence: NESO Open Data Licence. Weekly update cadence;
files carry the 2026-07-15 vintage.

| File | Bytes | sha256 | Coverage |
|---|---|---|---|
| component_20260715.csv | 261958596 | f8c9a8cb56d7ae8802dbbc0ba3971ee932df0f8d596cee93bbd924e4d1296b39 | Component-level rows for all 25 auctions, delivery years 2016-2029; 1,850,937 rows. Capacity columns blank before delivery year 2023 (measured); Component ID is the BMU join key. |
| cmu_20260715.csv | 8635736 | 9129bf76a14bb04e6d92458c72f02f04d0dc916905fbe32005fd8474c6c16547 | CMU-level rows, all auctions; 18,051 rows; Auction Acquired Capacity Obligation populated for every delivery year (8,173 awarded CMU x delivery-year pairs). |
| capacity-market-de-rating-factors.csv | 66850 | 4f2ce5f35896216abc505012b0675501b54c8790106730717343084ef6808909 | De-rating factor per auction x technology class: 801 rows, 25 auctions, 367 storage-class rows. Contains NO interconnector rows; interconnector factors live in DESNZ/auction guidelines documents (public, to fetch at G1). |
| capacity-market-auction-capacity-and-cost.csv | 15223 | bd6fe9ea3f7ce85cd9598faa791465243e031f465b638487af83a349988dedf2 | Auction-level procured capacity and cost. |
| capacity-market-auction-static-data.csv | 3626 | 729c14ad4f2026580a4c9a39af8ee5bfae4a25da233595f165727b1a101df4dd | Auction static parameters. |

## Elexon Insights Solution API (BMRS)
Base https://data.elexon.co.uk/bmrs/api/v1. Licence: BMRS Open Data Licence
(attribution required). Free, keyless, open.

| File | Bytes | sha256 | Coverage |
|---|---|---|---|
| elexon_bmunits_all.json | 2102246 | 023e8a178e7ac5c8c6585e8a024a0402cc9ce84e378f2f937166b34bac637acb | Full BMU reference registry (/reference/bmunits/all): 3,035 BMUs, Elexon + National Grid ids, fuel type, capacities. |

### elexon_samples/ (Stage-0 verification pulls, kept as evidence)
| File | Bytes | sha256 |
|---|---|---|
| lolpdrm_2017-01-26.json | 401806 | b65615cf2ebdd32f5bc781a7202871eb98e238c73f2e6d3a014b959e30c42f93 |
| lolpdrm_2018-02-28.json | 402260 | c1422a1a233f7a7d28fe3ad3cdd0a254c3b295f145c55dae4da6a5ba57e28079 |
| lolpdrm_2019-01-24.json | 412518 | e3950a50c9b9223df1fc58e6b3689bc693c51cc19e1314f9b62199220de792a4 |
| lolpdrm_2020-11-04.json | 412039 | 34974880b624f528a06809b5fc115c2b14e0788be7c8c1cdd7cdfaebd4ebac5c |
| lolpdrm_2021-01-06.json | 412108 | 0e58bb4027b6c63b6c6e70a67acd8d30bbbff34fd33d7d5ed9d9fdd512d4b566 |
| lolpdrm_2022-12-12.json | 411858 | ee98ee19384d069d6e995a638e5c353a00e4313550e32258d10cfdcb385c8923 |
| lolpdrm_2025-01-08.json | 412584 | 571cd45abf1742af1e3fc00f2c292ca43b1f3cff2b6a5a80a32de850df373b6b |
| b1610_2025-01-08_sp35.json | 1232402 | 1cb0410068dc3392b7ac7473f75c5bfd4b88fd6e274493bd9c9fa7f27b16640c |
| mels_2025-01-08_1700.json | 1304382 | 74c72f90cd7abcddeeaa7df37bb8ae038533b3692c9c4e590ec1b477f62087d0 |

### Measured API archive floors (probed 2026-07-20, recorded in results/stage0.json)
- LOLPDRM (/datasets/LOLPDRM, publish-time windows max 12 h): empty 2016-03-15,
  populated 2016-09-15 onwards. Covers every CM delivery year (first delivery Oct 2017).
- B1610 (/datasets/B1610): empty through 2019-01-31, populated from 2019-02-01.
  Does NOT reach 2017.
- MELS (/datasets/MELS): empty 2016-06-15, populated 2016-10-15 onwards.
- SYSWARN (/system/warnings, windows max 367 days): CAPACITY MARKET NOTICE
  publications present only from 2024 (4 in 2024, 3 in 2025); ELECTRICITY MARGIN
  NOTICE 4 in 2025, 11 in 2026 to date; both zero before 2024 at this endpoint.

## User-side unblock (documented, not required for the design to proceed)
Pre-2019 metered volumes (settlement S0142/P114 files) exist behind the Elexon Portal
scripting-key registration wall (free account, but an account nonetheless, so out of
bounds for agents). If the user registers and supplies a scripting key, the metered
leg of the availability metric extends from 2019-02-01 back to the start of CM
delivery (Oct 2017). Steps: create an Elexon Portal account at
https://www.elexonportal.co.uk, note the scripting key from the profile page, place it
in the shared credentials store, and the G1 pipeline can fetch S0142 metered-volume
files. Without it, delivery years 2017 and 2018 are measured on declared MEL only.
