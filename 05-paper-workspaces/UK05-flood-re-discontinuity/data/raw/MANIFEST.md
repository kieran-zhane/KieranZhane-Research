# UK-5 data manifest

No raw data lives in this workspace. Stage 0 terminated the pipeline (see
BLOCKERS.md); everything read is shared infrastructure, read in place.

## Inputs read (in place, never copied)

| Source | Path | Contents | Provenance |
|---|---|---|---|
| Domestic EPC register, England & Wales | `02-datasets/data/raw/epc/certificates-{2012..2026}.csv` | 23,568,263 certificate rows (columns used: `construction_age_band`, `transaction_type`, `uprn`) | get-energy-performance-data.communities.gov.uk bulk download (GOV.UK One Login), fetched 1 Jul 2026 per file timestamps; platform documents coverage "from 2012 onwards" |
| Land Registry Price Paid Data | `02-datasets/data/raw/house_prices/pp-2025.csv` | 216,863 transactions, 2025 only, standard 16-column headerless PPD layout | HM Land Registry PPD, open (OGL); fetched 1 Jul 2026 |
| UK House Price Index | `02-datasets/data/raw/house_prices/UK-HPI-full-file-2026-04.csv` | area-level index; inspected for build-date content only (none) | HM Land Registry UK HPI |

## Not downloaded (deliberate)

- Environment Agency flood data (RoFRS / Flood Map for Planning): Stage 1+
  input; Stage 0 failed, so it was not fetched.
- Full-history PPD (1995-2024): cannot supply a build-date running variable
  (BLOCKERS.md §4); not fetched.

## Outputs written (small, committed)

`data/processed/stage0_age_band_value_counts.csv`,
`stage0_age_band_by_lodgement_year.csv`,
`stage0_exact_year_by_transaction.csv`,
`stage0_uprn_dedup_counts.csv`,
`stage0_summary.txt` — all produced by `code/00_stage0_age_bands.py`.
