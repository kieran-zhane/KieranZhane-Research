# Raw data manifest — _shared-infrastructure

Per PAPER-PROTOCOL.md: raw bulk payloads are never committed to git; this
manifest records provenance (URL, retrieval date, size, checksum) so every
download is reproducible.

## 1. Companies House — Basic Company Data (free bulk product)

| Field | Value |
|---|---|
| File | `BasicCompanyDataAsOneFile-2026-07-01.zip` |
| Source URL | https://download.companieshouse.gov.uk/BasicCompanyDataAsOneFile-2026-07-01.zip |
| Index page | https://download.companieshouse.gov.uk/en_output.html |
| Downloaded | 2026-07-15 (19:39 BST) |
| Size | 496,518,240 bytes (474 MB) |
| SHA-256 | `05dff133757147a70ef245274d4e2413ade36b0d45ff782a7156a4d899a2c8a3` |
| Contents | 1 CSV, 2,822,199,641 bytes, 5,734,779 company rows (snapshot of live register as at 2026-07-01) |
| Licence | Free to use per Companies House bulk products; Crown copyright, use permitted under section 47/48 CA2006 publication scheme |
| Notes | Snapshot contains live companies (+ those in liquidation/administration); fully dissolved companies drop out of later snapshots — relevant to Gazette linkage attrition |

## 2. Companies House — Accounts Data Product (monthly iXBRL)

| Field | Value |
|---|---|
| File | `Accounts_Monthly_Data-May2026.zip` |
| Source URL | https://download.companieshouse.gov.uk/Accounts_Monthly_Data-May2026.zip |
| Index page | https://download.companieshouse.gov.uk/en_monthlyaccountsdata.html |
| Downloaded | 2026-07-15 (19:39 BST) |
| Size | 1,975,424,256 bytes (1.84 GiB) |
| SHA-256 | `a3cc2899ec94cabd1a8a1f7a2d5e8c3d1a30c5ff09a7be73687f275af03eabd3` |
| Contents | 258,390 members: 258,176 inline-XBRL `.html` filings + 214 nested `.zip` (large-company pure-XBRL packages); 14,925,827,329 bytes uncompressed |
| Filename convention | `Prod224_2605_{companyNumber}_{balanceSheetDate YYYYMMDD}.html` |
| Licence | Free bulk product, Crown copyright as above |
| Notes | Chosen as the single-month parser test bed (smallest recent month). Full corpus sizing in docs/SCALE-PLAN.md |

## 3. The Gazette — corporate insolvency notice feed (API, not a file download)

| Field | Value |
|---|---|
| Endpoint | `https://www.thegazette.co.uk/insolvency/notice/data.feed` (Atom; `.json` variant identical content) |
| Access | Anonymous — verified 2026-07-15; no registration or key needed for search feeds. (`/notice-taxonomy/` endpoint returns HTTP 500 anonymously — auth-only per DevDocs.) |
| Filters verified | `categorycode=<G-code>` (single per request), `start-publish-date`/`end-publish-date` (YYYY-MM-DD), `results-page`, `results-page-size` (max effective 100) |
| Rate limits | Fair-use policy (https://www.thegazette.co.uk/fair-use-policy, retrieved 2026-07-15): max 5 requests/10 s; bulk crawling 21:00–07:00 UK only; identifiable User-Agent with contact; robots.txt sets `Crawl-delay: 10` and disallows per-notice linked-data formats (`/notice/*/data.xml|.rdf|.ttl|.jsonld|.pdf`) — search `data.feed` is not disallowed |
| Licence | Open Government Licence v3.0; personal-data reuse excluded |
| Pull log | See docs/INFRASTRUCTURE.md §Gazette for the exact category codes, windows, dates and row counts of `gazette_events_sample.parquet` |

## Retrieval commands

```bash
curl -o data/raw/BasicCompanyDataAsOneFile-2026-07-01.zip \
  https://download.companieshouse.gov.uk/BasicCompanyDataAsOneFile-2026-07-01.zip
curl -o data/raw/Accounts_Monthly_Data-May2026.zip \
  https://download.companieshouse.gov.uk/Accounts_Monthly_Data-May2026.zip
.venv/bin/python code/gazette_pull.py          # respects fair-use window/rate
```
