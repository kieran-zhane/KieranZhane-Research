# Data manifest — UK-8 scenario backtest

Downloaded by `code/01_download.py` on 2026-07-15 21:22 UTC (local date 2026-07-15).

| file | bytes | sha256 (first 16) | source URL | landing page |
|---|---|---|---|---|
| insolvency_record_level_may2026.zip | 4,093,938 | `c91055bb35bbd96b` | https://assets.publishing.service.gov.uk/media/6a315c2245124bc4cb61e1d9/Record-level_data_for_England_Wales_and_Scotland_-_Company_Insolvency_Statistics_May_2026.zip | https://www.gov.uk/government/statistics/company-insolvencies-may-2026 |
| insolvency_data_tables_may2026.xlsx | 486,898 | `351fe142a09eb6f2` | https://assets.publishing.service.gov.uk/media/6a33c90c0bea238415c9a20e/Data_Tables_in_Excel__xlsx__Format_-_Company_Insolvency_Statistics_May_2026.xlsx | https://www.gov.uk/government/statistics/company-insolvencies-may-2026 |
| insolvency_longrun_series_may2026.csv | 91,355 | `4c8519253a45ce47` | https://assets.publishing.service.gov.uk/media/6a31576a3d2655c2bf5fa427/Long-Run_Series_in_CSV_Format_-_Company_Insolvency_Statistics_May_2026.csv | https://www.gov.uk/government/statistics/company-insolvencies-may-2026 |
| insolvency_longrun_metadata_may2026.csv | 5,477 | `752fa8e25e68e01d` | https://assets.publishing.service.gov.uk/media/6a31598f3d2655c2bf5fa42b/Metadata_for_Long-Run_Series_in_CSV_Format_-_Company_Insolvency_Statistics_May_2026.csv | https://www.gov.uk/government/statistics/company-insolvencies-may-2026 |
| boe_cbes_2021_results_may2022.pdf | 1,702,276 | `f2742f7af07ef3a2` | https://www.bankofengland.co.uk/-/media/boe/files/stress-testing/2022/results-of-the-2021-climate-biennial-exploratory-scenario.pdf | https://www.bankofengland.co.uk/stress-testing/2022/results-of-the-2021-climate-biennial-exploratory-scenario |
| ons_energy_intensity_by_industry.xlsx | 3,417,089 | `308ed3e56a14679b` | https://www.ons.gov.uk/file?uri=/economy/environmentalaccounts/datasets/ukenvironmentalaccountsenergyreallocatedenergyconsumptionandenergyintensityunitedkingdom/current/12energyintensitybyindustry.xlsx | https://www.ons.gov.uk/economy/environmentalaccounts/datasets/ukenvironmentalaccountsenergyreallocatedenergyconsumptionandenergyintensityunitedkingdom |
| desnz_qep_341_nondomestic_fuel_prices.xlsx | 291,737 | `156b620308877769` | https://assets.publishing.service.gov.uk/media/6a4247b8db380b085e94aaeb/table_341__2_.xlsx | https://www.gov.uk/government/statistical-data-sets/gas-and-electricity-prices-in-the-non-domestic-sector |

## Notes

- **insolvency_record_level_may2026.zip**: Insolvency Service record-level company insolvency data, England & Wales and Scotland, 2016 onwards, incl. SIC industry.
- **insolvency_data_tables_may2026.xlsx**: Published data tables incl. Table 1c: E&W company insolvencies by industry (SIC 2007 section), monthly.
- **insolvency_longrun_series_may2026.csv**: Long-run monthly/quarterly aggregate insolvency series.
- **insolvency_longrun_metadata_may2026.csv**: Metadata for long-run CSV.
- **boe_cbes_2021_results_may2022.pdf**: BoE CBES results publication (24 May 2022). Sectoral loss/impairment projections are published only as charts in this PDF; no data annex exists. Key extraction: Chart 4.4, page 43 (percentage-point changes in cumulative 30-year bank impairment rates for 7 climate-vulnerable sectors, Early/Late/No Additional Action), digitised by colour-segmentation of the rendered page in code/02_clean.py (gridline-calibrated; Rev 2 calibration fix removes a spurious top-edge line; agrees with an independent audit re-digitisation to <=0.2pp, stated precision ±0.5pp). NOTE LICENCE: this PDF is (c) Bank of England, NOT OGL — do not commit/redistribute the file; manifest entry only. Scenario basis: p. 21 states CBES scenarios take the NGFS Net Zero 2050, Delayed Transition (= Late Action) and Current Policies scenarios as their starting point. Supporting aggregates: pp. 13, 41-42.
- **ons_energy_intensity_by_industry.xlsx**: ONS Environmental Accounts: energy use reallocated to final consumer and energy intensity by industry (SIC 2007 groups), 1990-2024.
- **desnz_qep_341_nondomestic_fuel_prices.xlsx**: DESNZ QEP tables 3.4.1/3.4.2: quarterly gas & electricity prices paid by non-domestic (industrial) consumers, incl./excl. CCL.
