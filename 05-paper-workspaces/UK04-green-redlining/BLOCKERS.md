# BLOCKERS and access-terms findings — UK-4 (as of 2026-07-15)

## 1. UK Finance postcode-sector lending: series DISCONTINUED + WAF-gated site

**What is gated.** `ukfinance.org.uk` (both the postcode-lending page and the
`/system/files/...xlsx` asset itself) returns **HTTP 403 to any non-browser
client** (curl/requests with any header combination; WebFetch). In a real
browser the page and the download link load without login, registration, or a
licence click-through — the gate is a bot-protection WAF, not an access-terms
wall. No licence statement is displayed on the page; UK Finance describes the
publication as meeting "a commitment to government to transparency about the
geographical spread of lending".

**What we used instead.** The London Datastore hosts a public mirror of the
identical file (`UK Mortgage Lending Q4 2021.xlsx`, 7,277,507 bytes, publisher
listed as Council of Mortgage Lenders/UK Finance):
`https://data.london.gov.uk/download/24ygn/f40dd366-9018-400b-9a51-e6a577ea3c5f/UK%20Mortgage%20Lending%20Q4%202021.xlsx`
Byte-identity with the canonical copy could not be checksum-verified
(WAF), but the independent audit (audit/AUDIT.md §2b) **content-verified the
mirror against the canonical publication page**: the workbook's sector-row
sums reproduce the published headline statistics to the £0.1bn (GB £1,135.9bn;
NI £22.4bn) and publishable-sector counts to 0.1%.

**Reuse terms — UNRESOLVED (audit-confirmed).** No licence statement exists
on the canonical page or the mirror page. **Before publication the authors
must obtain from UK Finance written permission to reuse/republish derived
aggregates, or written confirmation that the transparency-commitment
publication permits academic reuse with attribution. Until then the
manuscript may report derived LA-level aggregates and regression outputs
only — no redistribution of the sector-level file** — and must credit
"UK Finance / Council of Mortgage Lenders postcode-sector lending data".

**Coverage caveat (audit D-5).** The series covers participating lenders
only: the £1,158bn UK sector-level total is ~72–74% of total UK residential
mortgage balances (~£1.6trn, FCA/BoE MLAR 2021Q4). Suppressed/unallocated
residuals ('XX Other' rows plus redacted sectors) are <1% of lending per the
official notes PDF. Levels are partial; interpretation of lending-per-
certificate levels assumes participating-lender share does not vary
systematically across areas — flagged in the Data section.

**Series status — a substantive finding.** The postcode lending series was
discontinued: the Q4 2021 workbook (published 1 July 2022) is the final
release. The workbook itself contains the full quarterly back-series
2013Q2–2021Q4 for ~11,087 postcode sectors, so the MEES 2018/2020 windows are
covered, but **no lending-geography data exists after 2021Q4** — the
January-2026 announcement effects cannot be tested on lending, only on
transactions/prices. Wayback Machine CDX has no archived copies of the older
quarterly vintage workbooks and the predecessor BBA site is defunct; the
final workbook's internal back-series is the only open source.

## 2. EPC bulk register (property-level) — avoided by design

The property-level EPC register (epc.opendatacommunities.org) requires GOV.UK
One Login registration (protocol-listed blocker). This paper instead uses the
open MHCLG live tables (LA × quarter × band lodgement counts). Consequence:
"stock composition" is proxied by **cumulative lodgements** — a dwelling
re-certified after retrofit appears under both its old and new band (no
within-dwelling netting is possible without the register). Shares of
low-rated stock are therefore upper bounds in improving areas; this caveat is
carried in RESULTS.md and must appear in the manuscript.

## 3. January-2026 announcement: short, provisional post-window

PPD downloaded 2026-07-15 (HMLR file dated 26 June 2026) runs to 29 May 2026.
Post-announcement window = Feb–May 2026 (4 months), and the final ~2 months
are materially incomplete due to registration lag (visible in national monthly
counts in RESULTS.md). Month fixed effects absorb aggregate undercounting but
NOT any differential registration lag across LA types. Event-study estimates
for 2026-04/2026-05 are marked provisional in Figure 3; re-run
`01_download.py` → pipeline after future PPD updates to firm them up.

## 4. MEES April-2020 phase is COVID-confounded

The second MEES phase (1 Apr 2020, all existing tenancies) coincides exactly
with the first COVID-19 lockdown and the collapse of transactions in 2020Q2.
The 2020 DiD is reported for completeness and flagged non-interpretable as a
clean policy effect; identification rests on the April-2018 phase.

## 5. Welsh IMD

WIMD 2019 LSOA ranks were obtained (lookup shipped inside the ONSPD zip,
`Documents/IMD lookup WA as at 12_19.csv`, 1,909 LSOAs). WIMD ranks are not
comparable with English IMD scores (different methodology/scaling), so Wales
is excluded from Figure 1 and the England gradient; a Wales-only rank-based
gradient is reported separately in RESULTS.md.

## 6. No Node.js runtime for the dataviz palette validator

The palette validator script (dataviz skill) requires Node, which is not
installed. Figures instead use published colour-blind-safe palettes by
construction: viridis (perceptually uniform, CVD-safe) for the ordinal EPC
bands and Okabe–Ito colours for coefficient series.
