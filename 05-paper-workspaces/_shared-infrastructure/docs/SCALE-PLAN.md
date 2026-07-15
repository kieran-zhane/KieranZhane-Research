# Scale-up plan: from bounded test slices to the full multi-year corpus

Written 2026-07-15. All throughput numbers below were **measured on this
machine** (MacBook Air, Apple Silicon, 10 logical cores, 8 parse workers)
during the test-bed runs documented in INFRASTRUCTURE.md; corpus sizes were
read off the live Companies House index pages on 2026-07-15. Estimates derived
from them are labelled as estimates.

## 1. Companies House Accounts Data Product (iXBRL) — the big one

**Corpus size (read from index pages, 2026-07-15):**

| Segment | Files | Zipped size |
|---|---|---|
| Historic archive 2008 – May 2025 (`historicmonthlyaccountsdata.html`) | 194 | 82,420 MB ≈ 80.5 GiB |
| Rolling current year June 2025 – June 2026 (`en_monthlyaccountsdata.html`) | 13 | 29.6 GiB |
| **Total** | **207** | **≈ 110 GiB zipped** |

The May 2026 file (1.84 GiB) contains 258,176 iXBRL filings, i.e. ~140k
filings/GiB zipped. **Estimated full corpus: ~15–16 M filings** (density will
be somewhat lower in early years when large-company XML was more common;
treat 14–16 M as the planning range).

**Measured cost per month-file (May 2026, this machine — full run, not
extrapolated):**
- Download: 1.84 GiB in <60 s on this connection (plan 5–15 min/file on
  typical broadband).
- Parse: **258,176 filings in 20 min 11 s with 8 workers = 213 filings/s**,
  reading directly from the zip (no extraction step, so no 15 GiB/month
  unzip cost).
- Output: 13 MB parquet per ~258k filings (15 columns, zstd).

**Full-corpus projection (single machine, this laptop):**
- Download: 110 GiB ≈ 2–4 h on this connection (observed ~35 MB/s); disk
  needed 110 GiB for zips + ~1 GiB parquet output. **Do not extract the
  zips** (that would need ~900 GiB); the parser streams members in place.
- Parse: 15.5 M filings ÷ 213/s ≈ **20 h wall-clock ≈ 2 overnight batches**
  (one shell loop over month-files; each month-file is an independent,
  restartable unit — natural checkpointing).
- On a 32–64 vCPU cloud VM (the workload is embarrassingly parallel across
  files): **3–6 h**, cost of order £5–20 of spot compute + negligible
  egress. 250 GB disk is ample.

**Recommendation:** laptop is genuinely sufficient if 110 GiB of disk is freed
(currently 66 GiB free — a blocker for *full* local scale-up, see
BLOCKERS.md); the pragmatic path is either (a) delete each month zip after
parsing (peak disk ~5 GiB, keeps only parquet + manifest checksums), or
(b) one cheap cloud VM for a day. Option (a) is fully protocol-compliant
because MANIFEST.md records URL+checksum for re-retrieval.

## 2. Companies House Basic Company Data

One 474 MB zip per month; measured parse 5.73 M rows in ~48 s → 194 MB
parquet. Trivial at any scale. **Caveat:** Companies House publishes only the
*current* snapshot — there is no official archive of past Basic snapshots, so
point-in-time register status must be accumulated by capturing each monthly
snapshot from now on (a 10-minute scheduled job, ~0.5 GiB/month) or
reconstructed from the Accounts/Gazette event streams. This matters for
survival analysis (UK-9) where dissolved companies vanish from later
snapshots.

## 3. Gazette insolvency event stream

Verified totals (2026-07-15): the full corporate-insolvency category
(`categorycode=24`) holds **2,194,099 notices** (1998→today). At 100
notices/page and the published fair-use limit (5 req/10 s, i.e. ≥2 s/request,
21:00–07:00 UK crawling window), the *entire* corporate history is ~21,950
requests ≈ **12–13 h ≈ 2 overnight windows**. The four event types the papers
need (winding-up orders, administrations, CVL resolutions + liquidator
appointments) are far smaller — the 2022–2024 pulls in this build took under
an hour — so multi-year event coverage back to ~2010 is ~3–6 overnight
windows using per-category, per-year windows (each is an independent
restartable unit).

**Known enrichment gap:** CVL *resolution* notices rarely expose the company
number in the feed's truncated snippet (measured 9%). Options, in preference
order: (1) use the paired liquidator-appointment notices (company number
coverage measured ~94–97% class-wide) and join on name+date; (2) per-notice
HTML fetches for the residual (allowed by robots.txt, but at fair-use rate
~2 s/notice → ~12 h per 20k notices, overnight); (3) name+postcode fuzzy match
to the register. All three are implementable with the existing code skeleton.

## 4. Putting it together for the three papers

| Need | Papers | Plan |
|---|---|---|
| Insolvency event panel 2010–2026 with company numbers | UK-9, UK-10, UK-6 | Gazette overnight pulls (§3) + linkage via `link_gazette_companies.py` |
| Balance-sheet covariates for SMEs | UK-10, UK-6 | Accounts corpus parse (§1), then per-company latest-filing panel |
| Register demographics (SIC, postcode, age, status) | all three | Basic snapshot (§2), refreshed monthly |

Total one-off compute: ~2 laptop-nights for the accounts corpus (or ~half a
cloud-day) plus 3–6 overnight Gazette crawl windows (network-bound, near-zero
CPU). Total storage kept: <10 GiB processed parquet. No component requires
registration, keys, or paid access; everything above was verified against the
live endpoints today.
