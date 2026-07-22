# UK-22 (E2) The Zombie Queue - data manifest

Raw open datasets under data/raw/. Files retrieved by the scaffold run on
2026-07-20; verified to load in pandas, hashed, and manifested on 2026-07-21 by
the shared venv. Public data only; no account, wall, or CAPTCHA was bypassed.
Bytes and sha256 are the real values on disk. A copy of this file lives at
data/raw/MANIFEST.md so the root gitignore keeps one manifest in version control.

## Renewable Energy Planning Database (REPD) - DESNZ

Source: DESNZ Renewable Energy Planning Database, gov.uk collection
"Renewable energy planning data" (https://www.gov.uk/government/collections/renewable-energy-planning-data),
quarterly extract CSVs. Licence: Open Government Licence v3.0 (Crown copyright).
Encoding: latin-1. Coverage: GB renewable and storage projects with development
status and per-status transition dates; roughly twenty years of planning history
per extract.

| file | bytes | sha256 | coverage |
|---|---|---|---|
| repd-september-2021.csv | 2,250,729 | 8453c2231a4ca2d3b5811214e4bb236dbe3ed450b2f975acad42f1d8ad957a47 | REPD extract, September 2021 (6,688 rows, 48 cols) |
| REPD_Publication_Q3_2025.csv | 4,765,956 | fd619fdfb7646dcb32bf3e7fe14862b9695c5a2d24291d3706d74086a1080e11 | REPD extract, Q3 2025 (13,524 rows, 53 cols) |
| REPD_publication_Q1_2026.csv | 4,951,077 | 3aa6752bfdc6b5275f8be0585ad8bd00a8646bd522d686cfb57d95cc9d8688a3 | REPD extract, Q1 2026, latest (14,316 rows, 53 cols) |

## Transmission Entry Capacity (TEC) Register - NESO

Source: NESO Data Portal, Transmission Entry Capacity (TEC) Register
(https://www.neso.energy/data-portal/transmission-entry-capacity-tec-register).
The current register is a direct open CSV download from the portal; the dated
historic snapshots are captures of the same portal CSV (portal history and
Internet Archive Wayback captures, per the SPEC Stage-0 plan). Licence: NESO Data
Portal open terms (Open Government Licence compatible). Encoding: utf-8. Coverage:
transmission-connected generation and storage projects with connection stage,
capacity, project status, plant type, and (current register only) the Gate 1/Gate
2 classification introduced November 2025.

| file | bytes | sha256 | coverage |
|---|---|---|---|
| tec_snapshot_2023-02-14.csv | 174,559 | 80482aa39dfa512b4c318718f1ac85bc0bef03b162331b97301024c01f17b07f | TEC snapshot 2023-02-14 (1,063 rows, 13 cols, 15-char IDs) |
| tec_snapshot_2023-12-08.csv | 285,162 | 595e842feee25923a693aa2221810979859a82bfa423485f29756af0bd4ff918 | TEC snapshot 2023-12-08 (1,560 rows, 14 cols) |
| tec_snapshot_2024-06-01.csv | 341,334 | 3fc4851ca611557a604094d537a8b51000393bdbd72492806b69d949a65ce83d | TEC snapshot 2024-06-01 (1,838 rows) |
| tec_snapshot_2024-10-02.csv | 353,128 | 6d67b93c46956218ba9acb334ee538037e0c7782519e703faf8ef2c74646bd8d | TEC snapshot 2024-10-02 (1,896 rows) |
| tec_snapshot_2024-12-25.csv | 368,215 | f56108a13e0b80d768ce1ba12889deb2eac4ac879aae7f5026eb28e7d86b03f4 | TEC snapshot 2024-12-25 (1,970 rows) |
| tec_snapshot_2025-07-24.csv | 429,514 | d875470279cc562b07fbe128ecc66f6215711614eee8bf5134012dbbec97bde3 | TEC snapshot 2025-07-24 (2,280 rows) |
| tec-register-17-july-2026.csv | 443,434 | 931c9474bf9cad5ebc1e128587968afacac8b4388eb9d87314163edd8cfcf964 | TEC current register 2026-07-17 (2,216 rows, 15 cols, Gate column populated) |

## Companies House and Gazette (shared infrastructure, not stored here)

Not stored under this workspace; read in place from
../_shared-infrastructure/data/processed/. Recorded here for provenance.

- companies_basic.parquet: 5,734,779 companies parsed from the Companies House
  free company data snapshot (http://download.companieshouse.gov.uk/en_output.html);
  columns include company_name, company_number, company_status, accounts_category,
  incorporation and dissolution dates, address and SIC. Licence: Open Government
  Licence v3.0 (Crown copyright).
- gazette_events_linked.parquet: 55,716 insolvency-notice events from The Gazette
  (https://www.thegazette.co.uk) linked to the register. This on-disk copy is a
  PARTIAL sample feed; the full Gazette pull (shared pipeline
  _shared-infrastructure/code/gazette_pull.py) is a G1 task. Licence: Crown
  copyright / Open Government Licence.

## Notes

- No rows from any licence-restricted source are redistributed; REPD, TEC,
  Companies House and Gazette are all open-licensed and attributed above.
- REPD requires latin-1 decoding (non-breaking spaces in the source); TEC and the
  parquet files are utf-8.
- Retrieval date is the honest on-disk date (2026-07-20, scaffold run); this
  manifest and the hashes were produced on 2026-07-21.
