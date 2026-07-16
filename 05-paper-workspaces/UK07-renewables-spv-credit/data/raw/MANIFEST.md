# Data manifest — UK-7 (Cannibalisation and Credit)

Downloaded: 2026-07-16T16:27:28 by code/01_download.py

| dataset | source | rows | file | sha256 (first 16) | licence |
|---|---|---|---|---|---|
| actual_cfd_generation | LCCC Data Portal (CKAN datastore dump) | 110,720 | lccc_actual_cfd_generation.csv | `3558778a059b9104` | UK Open Government Licence v3 |
| cfd_contract_portfolio_status | LCCC Data Portal (CKAN datastore dump) | 612 | lccc_cfd_contract_portfolio_status.csv | `7ffd075336721f51` | UK Open Government Licence v3 |
| auction_outcomes | LCCC Data Portal (CKAN datastore dump) | 569 | lccc_auction_outcomes.csv | `64b8cb08162eca84` | UK Open Government Licence v3 |
| forecast_cfd_payments | LCCC Data Portal (CKAN datastore dump) | 1,380 | lccc_forecast_cfd_payments.csv | `1442d298623f6bac` | UK Open Government Licence v3 |
| imrp_actuals | LCCC Data Portal (CKAN datastore dump) | 88,008 | lccc_imrp_actuals.csv | `315b158546838bbd` | UK Open Government Licence v3 |
| cfd_to_bm_unit_mapping | LCCC Data Portal (CKAN datastore dump) | 161 | lccc_cfd_to_bm_unit_mapping.csv | `19e176ad0fdbedfa` | UK Open Government Licence v3 |
| repd_q1_2026 | DESNZ Renewable Energy Planning Database, Q1 2026 extract | 15,919 | repd_q1_2026.csv | `3aa6752bfdc6b527` | UK Open Government Licence v3 |
| elexon_mid | Elexon Insights API (BMRS), MID dataset stream endpoint | 328,590 | elexon_mid_2016_2026.csv | `373839e9150f3db1` | Elexon BSC open data (free re-use with attribution) |
| elexon_bmu_registry | Elexon Insights API, BM Unit reference registry | 3,035 | elexon_bmunits_all.json | `53b2cdcb33ba4701` | Elexon BSC open data (free re-use with attribution) |
| elexon_b1610_ar3 | Elexon Insights API, B1610 half-hourly metered generation (AR3 offshore BMUs) | 891,880 | elexon_b1610_ar3.csv | `4e43bb4c6e2b7d4f` | Elexon BSC open data (free re-use with attribution) |

## Full URLs

- **actual_cfd_generation**: https://dp.lowcarboncontracts.uk/datastore/dump/37d1bef4-55d7-4b8e-8a47-1d24b123a20e?format=csv
  - sha256: `3558778a059b9104a0a7fdea6f1c1e87f7cdf95c2eb4d7b39e4c1e108bb5805a`
- **cfd_contract_portfolio_status**: https://dp.lowcarboncontracts.uk/datastore/dump/fdaf09d2-8cff-4799-a5b0-1c59444e492b?format=csv
  - sha256: `7ffd075336721f51e83ae57fb71865a26a81eb7b44d406f97f13fb5ad290b5a3`
- **auction_outcomes**: https://dp.lowcarboncontracts.uk/datastore/dump/55bd2d1e-d25d-4980-8569-ea27f6ec7217?format=csv
  - sha256: `64b8cb08162eca84d6b4bed180aad0519b99ed76f76c154e73e196a35ef99328`
- **forecast_cfd_payments**: https://dp.lowcarboncontracts.uk/datastore/dump/b8820220-ee2e-451d-acf9-deafc374c989?format=csv
  - sha256: `1442d298623f6bacd0e95d57272b28a6db5e3413cca3779d9c21b479eec2afa3`
- **imrp_actuals**: https://dp.lowcarboncontracts.uk/datastore/dump/d0e58993-d8b2-4ab5-90e0-518b1e7b2f1e?format=csv
  - sha256: `315b158546838bbd552b6121a91c201468224218fcaaec90885a52abafa05aac`
- **cfd_to_bm_unit_mapping**: https://dp.lowcarboncontracts.uk/datastore/dump/c16f141d-2db9-4160-ade1-d0d19d224dc9?format=csv
  - sha256: `19e176ad0fdbedfa3a79b7b0455e7be2e14c8522e018d4b65217b941df6eb418`
- **repd_q1_2026**: https://assets.publishing.service.gov.uk/media/69fc56908cc72d2f863ea58d/REPD_publication_Q1_2026.csv
  - sha256: `3aa6752bfdc6b5275f8be0585ad8bd00a8646bd522d686cfb57d95cc9d8688a3`
- **elexon_mid**: https://data.elexon.co.uk/bmrs/api/v1/datasets/MID/stream?from=2016-01-01&to=2026-07-16 (31-day chunks)
  - sha256: `373839e9150f3db108e7a6e0374f8f5f165a24851c4959550a124ddab6508531`
- **elexon_bmu_registry**: https://data.elexon.co.uk/bmrs/api/v1/reference/bmunits/all
  - sha256: `53b2cdcb33ba4701cdcef55d7bd1b4bc1ed1b1b71b3ce557f644ed33f6d0ef8e`
- **elexon_b1610_ar3**: https://data.elexon.co.uk/bmrs/api/v1/datasets/B1610/stream?bmUnit=<20 AR3 BMUs>&from=2022-01-01&to=2026-07-16
  - sha256: `4e43bb4c6e2b7d4f76dc1685a134c6fde55fa3ce0c49e05544d1735cfb0f06d5`
