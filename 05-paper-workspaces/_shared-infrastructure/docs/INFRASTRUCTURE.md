# Shared infrastructure — artefact register

Built 2026-07-15 for UK-6 (TCFD→credit), UK-9 (storms→small-firm survival),
UK-10 (BritCredit SME default benchmark). Every number in this document was
computed by the referenced script on this machine; command lines are given
verbatim. Raw-data provenance lives in `data/raw/MANIFEST.md`; scale-up
costing in `docs/SCALE-PLAN.md`; scoped-down items in `BLOCKERS.md`.

## Environment

- `.venv/` — Python 3.13.11 virtualenv; pinned `requirements.txt`
  (pandas 3.0.3, pyarrow 25.0.0, lxml 6.1.1, beautifulsoup4 4.15.0,
  ixbrlparse 0.11.2, requests 2.34.2, tqdm 4.68.4).
- ixbrlparse was chosen over arelle-release: arelle is a full validating XBRL
  processor (slow, taxonomy-resolving); for bulk fact extraction ixbrlparse
  measured >100 filings/s/8-workers, which the scale plan depends on.

## Artefacts

| Path | What it is | Producer |
|---|---|---|
| `data/processed/companies_basic.parquet` | 5,734,779 companies (register snapshot 2026-07-01), 17 columns | `code/basic_data_parse.py` |
| `data/processed/accounts_may2026.parquet` | one row per iXBRL filing in the May-2026 accounts product | `code/ixbrl_parse.py` |
| `data/processed/gazette_events_sample.parquet` | corporate insolvency notices, bounded 2022–2024 sample | `code/gazette_pull.py` |
| `data/processed/gazette_events_linked.parquet` | events ⟕ register on company number | `code/link_gazette_companies.py` |
| `data/processed/gazette_smoke.parquet` | 600-notice daytime smoke test (kept for provenance of the CVL snippet finding) | `code/gazette_pull.py --smoke` |
| `docs/ixbrl_coverage_may2026.log` | full stdout of the coverage run | — |
| `docs/gazette_pull_run.log` | full stdout of the bulk pull | — |

## 1. Companies House Basic Company Data → `companies_basic.parquet`

Command: `.venv/bin/python code/basic_data_parse.py`  (streamed, ~48 s)

- 5,734,779 rows, one per company; company_number unique (verified).
- Columns: company_number, company_name, company_status, company_category,
  incorporation_date, dissolution_date, address_line1, post_town, county,
  country, postcode, sic_text_1..4, sic_code_1 (extracted 5-digit),
  accounts_category. Output 194 MB (zstd parquet).
- Real coverage: postcode 98.42%; sic_code_1 95.96%; incorporation_date 100%.
- Status mix: Active 5,213,454; Active–Proposal to Strike off 404,834;
  Liquidation 109,250; In Administration 3,744; others <3k each.
- Known quirk handled: CH CSV headers carry stray leading spaces
  (` CompanyNumber`); the parser strips them.

## 2. Accounts Data Product (iXBRL) → `accounts_may2026.parquet`

Command: `.venv/bin/python code/ixbrl_parse.py --workers 8`
Input: `Accounts_Monthly_Data-May2026.zip` — 258,176 iXBRL html filings
(+214 nested pure-XBRL zips, skipped and counted; see BLOCKERS.md §6).
Filings are parsed directly from the zip (no extraction).

Run completed 2026-07-15 20:06 BST; 258,176 filings in ~19 min wall-clock
(8 workers; throughput ramped 68→275 filings/s, mean ≈ 225/s). Output:
`accounts_may2026.parquet`, 258,176 rows, 13 MB.

**Parse success: 258,139 / 258,176 = 99.99%** (37 ValueError failures,
malformed documents; error text preserved in the `parse_error` column).

**REAL extraction coverage (share of all 258,176 filings with a value):**

| Field | Filings with value | Coverage |
|---|---:|---:|
| company_number (tag) | 258,139 | 99.99% |
| balance_sheet_date (tag) | 258,139 | 99.99% |
| total_assets | 2,564 | 0.99% |
| fixed_assets | 114,988 | 44.54% |
| current_assets | 198,199 | 76.77% |
| net_current_assets | 213,279 | 82.61% |
| total_assets_less_current_liabilities | 200,020 | 77.47% |
| net_assets | 225,643 | 87.40% |
| equity | 222,293 | 86.10% |
| **net_assets OR equity** | **255,677** | **99.03%** |
| cash (CashBankOnHand/InHand) | 102,383 | 39.66% |
| creditors_within_1y | 130,147 | 50.41% |
| employees | 224,275 | 86.87% |

**Validation:** one filing (company 00014968, BS date 2025-12-31) was
hand-checked against its raw iXBRL: fixed_assets 1,550; creditors_within_1y
200; net_current_assets −200; total_assets_less_cl 1,350; net_assets 1,350;
equity 1,350 — all exact; untagged concepts correctly null.

**Data-quality finding (employees):** the same filing displays "4 employees"
but declares `scale="-2"`, so the XBRL-decoded value is 0.04 — a *filer*
tagging error that the parser faithfully preserves. Signature (0 < value < 1)
affects **15,035 / 224,275 = 6.70%** of employee facts; 30.21% of employee
facts are 0 (plausible: dormant/director-only companies). Downstream users
should treat sub-1 employee values as scale errors (multiply by 100) or drop
them — decision left to each paper, documented here so nobody "cleans"
silently.

Interpretation note for UK-10: low coverage of `total_assets` and `cash` is a
*finding*, not a parser defect — small/micro companies file abridged balance
sheets under FRS 102 §1A / FRS 105 where those concepts are simply not
tagged; `net_assets`/`equity` and `total_assets_less_current_liabilities` are
the reliably tagged size measures.

Field→concept mapping (FRC `core:`/`bus:` plus legacy UK-GAAP fallbacks) is
documented in the header of `code/ixbrl_parse.py`. Fact selection:
undimensioned facts, latest context date (current period beats prior-year
comparative); `creditors_within_1y` additionally accepts `core:Creditors`
carrying an explicit `…WithinOneYear` dimension member.

## 3. Gazette insolvency event stream → `gazette_events_sample.parquet`

### API status (all verified live on 2026-07-15)

- **Anonymous access works** for the search feeds — no registration, no key:
  `https://www.thegazette.co.uk/insolvency/notice/data.feed` (Atom) and
  `data.json` (same content). Per-notice linked-data formats
  (`/notice/*/data.xml|.rdf|.ttl|.jsonld|.pdf`) are disallowed by robots.txt;
  the auth-only `/notice-taxonomy/` endpoint 500s anonymously (BLOCKERS §4).
- **Verified working parameters:** `categorycode=<G-code>` (one per request),
  `start-publish-date`/`end-publish-date` (YYYY-MM-DD, inclusive),
  `results-page`, `results-page-size` (values >100 are clamped to 100).
  The legacy DevDocs parameter `noticetype=<4-digit>` is silently ignored by
  the current site (tested: totals unchanged) — the facet G-codes are what
  the live search actually honours.
- **Terms:** fair-use policy = max 5 requests/10 s, automated crawling
  21:00–07:00 UK, identifiable User-Agent with contact method, robots.txt
  `Crawl-delay: 10`. Licence OGL v3.0 (personal-data reuse excluded).
  Compliance in this build: UA
  `UK-papers-shared-infra/0.1 (research pipeline; contact: kieranzhane@gmail.com)`,
  2.5 s between requests (80% of limit), bulk pull executed after 21:00 BST;
  daytime traffic limited to capability probes + a 6-request smoke test.

### Category codes used (scraped from the live search facets, 2026-07-15)

| G-code | Facet label | event_type in parquet |
|---|---|---|
| G405010311 | Winding-up orders | winding_up_order |
| G405010102 | Appointment of administrators | administrator_appointment |
| G405010206 | Resolution for winding-up (CVL) | cvl_resolution |
| G405010202 | Appointment of liquidators (CVL) | cvl_liquidator_appointment |

Universe totals returned by the feed (for scale): categorycode=24 (all
corporate insolvency, all years) = 2,194,099 notices; insolvency service
(corporate+personal) = 3,310,664.

### Bounded sample pull

Command: `.venv/bin/python code/gazette_pull.py --delay 2.5`

Run executed 2026-07-15 22:23–22:58 BST (inside the sanctioned window; the
21:00-queued job was killed by a session interruption and re-run on
resumption — see BLOCKERS.md §1). 559 pages fetched at 2.5 s/request, zero
429s. Output: `gazette_events_sample.parquet`, **55,716 unique notices**,
4.8 MB. Full log: `docs/gazette_pull_run.log`.

| event_type | Window | Notices | With company number | Extraction |
|---|---|---:|---:|---:|
| winding_up_order | 2022-01-01–2024-12-31 | 8,388 | 8,124 | 96.9% |
| administrator_appointment | 2022-01-01–2024-12-31 | 4,646 | 4,326 | 93.1% |
| cvl_resolution | 2023-01-01–2023-12-31 | 21,165 | 2,768 | 13.1% |
| cvl_liquidator_appointment | 2023-01-01–2023-12-31 | 21,517 | 21,315 | 99.1% |
| **Total** | | **55,716** | **36,533** | **65.6%** |

The cvl_resolution number confirms the smoke-test finding: the feed truncates
that notice type's content before the company number. The paired
liquidator-appointment notices (99.1% extraction, same liquidation events)
are the linkage-grade CVL source; resolutions are retained for exact
commencement dating via name+date join.

Parsed fields per notice: notice_id, notice_code (e.g. 2452), notice_category,
event_type, company_name (Atom title), company_number (regex from content
snippet — coverage measured and reported, see below), published_date,
content_snippet (first 300 chars, for audit).

## 4. Linkage: Gazette events ↔ register

Command: `.venv/bin/python code/link_gazette_companies.py`

Run 2026-07-15 23:00 BST on the full 55,716-event sample vs the 5,734,779-row
register snapshot; output `gazette_events_linked.parquet`; full log
`docs/linkage_run.log`.

| event_type | Events | Match rate (all events) | Match rate (given extracted number) |
|---|---:|---:|---:|
| winding_up_order | 8,388 | 77.0% | 79.5% |
| administrator_appointment | 4,646 | 43.2% | 46.4% |
| cvl_liquidator_appointment | 21,517 | 31.2% | 31.5% |
| cvl_resolution | 21,165 | 3.7% | 28.1% |
| **Overall** | **55,716** | **28.7%** | **43.7%** |

Status of the 15,963 matched companies: Liquidation 14,589; In Administration
991; In Administration/Administrative Receiver 176; Active 141; others <40
each — i.e. matches are overwhelmingly companies whose insolvency is still
open on the register. The unmatched majority is dominated by **register
attrition**, not extraction failure: 2023 CVLs typically complete and
dissolve within 1–3 years, so by the 2026-07-01 snapshot most have left the
register (hence CVL ≈31% vs winding-up orders ≈80%, whose compulsory
liquidations take longer to close). For panel construction the papers should
match against a register snapshot contemporaneous with the event window, or
against the CH filing-history/streaming API — both costed in SCALE-PLAN.md.

Design note: the Basic snapshot (2026-07-01) contains live + not-yet-dissolved
companies only. Insolvencies from 2022–2024 whose liquidation completed
before mid-2026 have been struck off and cannot match — so the honest match
rate reported here confounds extraction quality with register attrition; the
per-status breakdown of matched companies quantifies the attrition side.
