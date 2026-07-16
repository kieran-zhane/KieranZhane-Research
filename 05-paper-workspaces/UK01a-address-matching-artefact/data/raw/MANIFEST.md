# Raw data manifest — UK-1 (EPC × Companies House firm distress)

Per PAPER-PROTOCOL.md rule 4: raw bulk payloads are never committed to git and
are never copied into this workspace. Every source below is **read in place**
from the paths recorded here. This manifest records provenance (path, retrieval
date, size, row counts, licence) so the build is reproducible.

Written 2026-07-16. All row counts were produced by the pipeline in `code/`,
not transcribed from the publisher.

---

## 1. Non-domestic EPC register (England & Wales) — the lead dataset

| Field | Value |
|---|---|
| Local path (read in place) | `02-datasets/data/raw/epc-non-domestic-csv/` |
| Files | `certificates-{2012..2026}.csv` (15 files) + `recommendations-{2012..2026}.csv` (15 files) |
| Retrieved | 2026-07-02 (file mtime); delivered to this machine ahead of the UK-1 build |
| Size | 2,054,840,320 bytes total (1.9 GiB) across 30 CSVs |
| Certificates rows | **1,302,387** (sum of the 15 annual files; per-file counts in `data/processed/01_epc_stats.json` → `files`) |
| Recommendations rows | 10,791,871 (not used by the current pipeline; see note 4 below) |
| Columns | 39, incl. `certificate_number`, `address1/2/3`, `posttown`, `postcode`, `local_authority`, `constituency`, `asset_rating`, `asset_rating_band`, `property_type`, `inspection_date`, `lodgement_date`, `lodgement_datetime`, `transaction_type`, `building_level`, `main_heating_fuel`, `floor_area`, `building_emissions`, `primary_energy_value`, `uprn`, `uprn_source` |
| Source | Non-domestic EPC bulk register, `https://get-energy-performance-data.communities.gov.uk/` (MHCLG/DESNZ) |
| Licence | The register content is Crown copyright and **OGL-compatible**, but the bulk extract is obtained under the download terms of `get-energy-performance-data.communities.gov.uk`, which require accepting those terms via GOV.UK One Login before retrieval. **Recorded here as a condition of use: the payload is not copied, redistributed, or committed to this repository.** Derived aggregates and model outputs reported in `RESULTS.md` are not the payload. |
| Integrity check | Sample SHA-256 (first 16 hex): `certificates-2012.csv` 42,681,625 B `681dc3992b98cfec`; `certificates-2023.csv` 58,427,161 B `cd66485e17dbbc79`; `certificates-2026.csv` 18,805,459 B `f896006d012d79eb` |

**Coverage measured by `code/01_parse_epc.py` over all 1,302,387 raw rows:**

| Field | Rows with a value | Coverage |
|---|---:|---:|
| `asset_rating_band` (A+…G) | 1,302,387 | 100.0000% |
| `asset_rating` | 1,302,387 | 100.0000% |
| `floor_area` (all > 0 m²) | 1,302,387 | 100.0000% |
| `building_emissions` | 1,302,387 | 100.0000% |
| `inspection_date` | 1,302,386 | 99.9999% |
| usable postcode (BS7666-valid) | 1,302,375 | 99.9991% |
| `uprn` | 1,176,148 | 90.3071% |
| `primary_energy_value` | 907,890 | 69.7097% |
| premises key derivable | 1,302,362 | 99.9981% |

`uprn_source`: Address Matched 880,805 · Energy Assessor 297,647 · absent 123,935.

**Notes**

1. Annual files are named by **lodgement** year, not inspection year: 4,483
   certificates carry inspection dates in 2008–2011 while sitting in the
   `certificates-2012.csv`+ files. Inspection-year counts are in
   `01_epc_stats.json` → `inspection_year_certificates`.
2. One certificate (`5665-3963-8914-3215-1482`) has `inspection_date`
   `0224-02-17` against `lodgement_date` `2024-02-26`, i.e. a typo for 2024.
   The parser **flags and nulls** it (`implausible_inspection_date`) rather
   than silently repairing it to the date we suppose was meant.
3. `asset_rating_band` includes **A+** (net energy exporter), which is a
   distinct band from A and is preserved as such through stage 01.
4. `recommendations-*.csv` (10.8 M rows) is present locally but **not used**:
   the current design needs the rating and premises attributes, not the
   improvement-measure list. Documented here so its absence from the pipeline
   is a recorded decision rather than an oversight.

---

## 2. Companies House — Basic Company Data (registered addresses, SIC, status)

| Field | Value |
|---|---|
| Local path (read in place) | `05-paper-workspaces/_shared-infrastructure/data/raw/BasicCompanyDataAsOneFile-2026-07-01.zip` |
| Source URL | https://download.companieshouse.gov.uk/BasicCompanyDataAsOneFile-2026-07-01.zip |
| Downloaded | 2026-07-15 by the shared-infrastructure build |
| Size | 496,518,240 bytes (474 MB); 1 CSV inside, 2,822,199,641 bytes |
| Rows | **5,734,779** companies — reconciled exactly by `code/02_match.py` against the figure in `_shared-infrastructure/docs/INFRASTRUCTURE.md` |
| Licence | Free Companies House bulk product; Crown copyright, reuse permitted |
| Full provenance | `_shared-infrastructure/data/raw/MANIFEST.md` §1 (SHA-256 recorded there) |

**Why this workspace re-reads the zip instead of using the shared parquet.**
`_shared-infrastructure/data/processed/companies_basic.parquet` keeps only
`RegAddress.AddressLine1`. Address matching needs `AddressLine2`, and
`RegAddress.CareOf` / `RegAddress.POBox` are agent signals worth measuring, so
`code/02_match.py` streams the raw CSV with those extra columns into
`data/processed/ch_addresses.parquet`. The shared artefact is **not** rebuilt or
modified. Row count is asserted against 5,734,779 as a cross-check.

**Coverage measured by `code/02_match.py` over all 5,734,779 rows:**

| Field | Coverage |
|---|---:|
| usable postcode | 98.2343% |
| normalised address non-empty | 98.9161% |
| registered-address key derivable | 98.2342% |
| `sic_code_1` | 95.9645% |
| floor named in registered address | 5.3465% |
| `C/O` written into the address text | 2.7811% |
| `RegAddress.CareOf` structured field populated | 0.4498% |
| `RegAddress.POBox` populated | 0.5772% |

---

## 3. The Gazette — corporate insolvency notices

| Field | Value |
|---|---|
| Local path (read in place) | `05-paper-workspaces/_shared-infrastructure/data/processed/gazette_events_sample.parquet` |
| Rows | 55,716 notices |
| Window | **2022–2024, and NOT uniform**: winding-up orders 2022-01-04…2024-12-31; administrator appointments 2022-01-05…2024-12-30; CVL resolutions and CVL liquidator appointments **2023 only** |
| Licence | Open Government Licence v3.0 (personal-data reuse excluded) |
| Full provenance | `_shared-infrastructure/data/raw/MANIFEST.md` §3 and `docs/INFRASTRUCTURE.md` §3 (endpoint, category G-codes, fair-use compliance, pull log) |

This workspace performs **no** Gazette network traffic; it consumes the parquet
the shared build produced under the published fair-use window.

---

## 4. ONS energy intensity by SIC section (cross-paper artefact)

| Field | Value |
|---|---|
| Local path (read in place) | `05-paper-workspaces/UK08-scenario-backtest/data/processed/energy_intensity_section.csv` |
| Rows | 20 SIC sections |
| Field used | `intensity_2019_tj_per_gbp_m` (TJ per £m gross value added, 2019) |
| Built by | UK-8 `code/02_clean.py` from `UK08-scenario-backtest/data/raw/ons_energy_intensity_by_industry.xlsx` |
| Licence | ONS, Open Government Licence v3.0 |

Reused, not rebuilt. UK-8's `RESULTS.md` documents its construction.

---

## What is NOT here (and why)

| Wanted | Status |
|---|---|
| Balance-sheet covariates (turnover, employees, net assets) for the matched sample | The accounts corpus available locally is **two single months** (May 2026: 258,176 filings; September 2023: 293,407). Overlap with the 150,018-firm primary sample is only **6,709 firms (4.47%)**. Size is therefore proxied by EPC `floor_area` (100% coverage). Closing this needs the full ~110 GiB iXBRL corpus (`_shared-infrastructure/docs/SCALE-PLAN.md` §1). |
| UPRN → company crosswalk | Does not exist openly. Companies House publishes no UPRN; AddressBase (the UPRN authority) is licensed. UPRN is therefore used for **premises identity only**, never for the firm match. See `BLOCKERS.md` §2. |
| Point-in-time register snapshots (2022–2024) | Companies House publishes only the current month. No historic Basic snapshot exists to buy or download. See `BLOCKERS.md` §1 — this is the binding constraint on the survival design. |
| VOA non-domestic rating list (trading-address corroboration) | Not retrieved in this build. Would give a second, occupancy-based address source to test the registered-office assumption. See `BLOCKERS.md` §3. |

## Retrieval commands

```bash
# EPC non-domestic bulk register: interactive, requires GOV.UK One Login and
# acceptance of the site's terms; not scriptable without credentials.
#   https://get-energy-performance-data.communities.gov.uk/

# Companies House Basic Company Data (shared infrastructure, already present):
curl -o ../_shared-infrastructure/data/raw/BasicCompanyDataAsOneFile-2026-07-01.zip \
  https://download.companieshouse.gov.uk/BasicCompanyDataAsOneFile-2026-07-01.zip

# Gazette: produced by the shared build under its fair-use window
#   .venv/bin/python ../_shared-infrastructure/code/gazette_pull.py --delay 2.5
```
