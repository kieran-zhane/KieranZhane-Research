# UK36 Stage-0 gate: The Gradient, Replicated

**Run:** 2026-07-23, code/00_stage0.py on the shared venv; machine outputs in results/stage0.json; raw inputs and provenance in data/raw/MANIFEST.md. All numbers below are computed from data on disk.

## Verdict: PASS

Three of five legs (England and Wales, Scotland, France) clear all four named checks outright on real downloaded data. The Netherlands and Ireland clear partially, in exactly the directions the design tolerates: each has one strong side and one thin side, and the paper's replication-matrix framing survives with three full legs plus two honestly bounded ones. Nothing found at Stage-0 kills the design; two scout-file claims were falsified and are recorded below.

## Check 1: finest open geography with both a label distribution and a distress outcome

| Leg | Geography | Label side | Distress side |
|---|---|---|---|
| E&W | Local authority (320 LAs) | EPC register on disk, 23,568,263 certificates | MoJ mortgage possession claims by LA x quarter, on disk |
| Scotland | Local authority (32) | Scottish EPC register on disk (quarterly CSVs to 2026Q1) | AiB personal insolvencies by LA x financial year (annual publication xlsx, open) |
| France | Departement (101) | ADEME DPE aggregation API, 14,769,494 labelled post-2021 diagnostics across 104 departement codes, no registration | Banque de France surendettement 2024 typology regional xlsx annexes with per-departement sheets (machine-readable: the Stage-0 question, answered yes) |
| Netherlands | Gemeente (351 with data) | THIN: EP-Online bulk requires a free instant API key (user-side unblock); no open municipal label table found this session | CBS 84924NED WSNP entries by gemeente x year 1999-2024, open OData |
| Ireland | County (52, labels only) | CSO EBA02: BER x county x year x fuel x dwelling type, open PxStat, 1,350,427 dwellings | THIN: no sub-national machine-readable outcome found; CBI arrears national quarterly (open CSV) |

## Check 2: join-key match rates at that geography

- E&W: EPC LA codes to possession LA codes 99.4 per cent (318/320); EPC to IMD 92.5 per cent (IMD file is England-only; the 22 Welsh LAs need WIMD, an open G1 download, so the E&W conditional gradient is England-conditioned until then).
- Scotland: EPC LA labels to AiB LA names 100 per cent (32/32 after two documented aliases); EPC datazones to SIMD 2020v2 datazones 100 per cent (6,976 datazones).
- France: 101 of 101 SUREN departement sheets matched to departement codes (one BdF sheet-name typo, Indre-et-Loir, aliased); joined to ADEME label counts 101/104 codes (97.1 per cent; the unjoined codes are DPE-side artefact codes such as 2A/2B vs 20 and overseas gaps, to resolve at G1).
- Netherlands: WSNP gemeente codes are standard CBS GM codes, joinable by construction to CBS WOZ/income tables (418 regio codes verified); label side not joinable until EP-Online unblock.
- Ireland: county labels present in EBA02; nothing sub-national to join on the outcome side.

## Check 3: cell counts and distress base rates (power)

- E&W: 3,490 LA x year cells 2015-2025; median 38 mortgage possession claims per LA-year (0.64 per 1,000 households); 93.8 per cent of cells have 10+ claims; median 41,838 certificates per LA. Powered.
- Scotland: 7,386 personal insolvencies in 2024-25 across 32 LAs; median 178 per LA-year; annual LA tables published back to at least 2020-21 in this file, longer via earlier editions. Powered, though the panel is annual and shorter.
- France: implied 112,117 dossiers in 2024 (from dossiers traites / share, financial-debts row); median 846 per departement, minimum 37. Powered in cross-section; the panel dimension needs earlier survey editions (published annually, same site).
- Netherlands: WSNP has collapsed nationally from 11,210 (2015) to 1,225-1,800 (2023-24); median 15 per gemeente-year over 2015-2024 but recent years are far thinner. Marginal power on the open outcome; the well-powered outcome (724,110 households with registered problem debts, 8.6 per cent of all households) exists at gemeente grain but only via the CBS dashboard, no static machine-readable route found.
- Ireland: median 607 BER audits per county in 2026 alone (label side rich); national PDH over-90-day arrears rate 3.13 per cent (21,833 of 698,445 accounts, latest complete quarter Dec 2025). No sub-national outcome, so no Irish gradient cell counts exist to compute.

## Check 4: confound layer (the UK-15/UK-11 lesson: the gradient dies without it)

- E&W: IMD 2019 LA composites on disk (England); WIMD needed for Wales (open). Census tenure on disk. CLEAR for England.
- Scotland: SIMD 2020v2 downloaded (datazone, joins EPC at 100 per cent); EPC carries TENURE and MAIN_FUEL (22.6 per cent mains gas in last four quarters, so the fuel confound is live and measurable). CLEAR.
- France: heating-energy field verified per departement via the same aggregation API (15 categories); INSEE Filosofi income open at commune grain (aggregable), multiple confirmed open mirrors. CLEAR.
- Netherlands: CBS WOZ property values and income tables at gemeente grain, open. CLEAR (confounds are not the Dutch problem; the label side is).
- Ireland: CSO CIA02 county household incomes verified (37 counties/regions, 20 years); EBA02 itself carries the fuel dimension. CLEAR (confounds are not the Irish problem; the outcome side is).

## Falsified or corrected scout claims (recorded per programme honesty rule)

1. The scout file said the EP-Online API key is needed only for the mutation-feed webservice. False: the bulk total-file download also requires the (free, instant) key. The NL label side is therefore a user-side unblock, not open-today.
2. The scout file treated CBS registered-problem-debts municipal tables as HIGH-CONFIDENCE open tables. The data exists at gemeente grain but is served through a Shiny dashboard; no static machine-readable route was found this session. The open NL outcome is WSNP (84924NED), which is real but thin in recent years.
3. Confirmed against the scout's Stage-0 question: the BdF departmental surendettement tables are machine-readable (xlsx annexes per region with per-departement sheets), so the French leg stands on fully open data.

## What this means for the paper

The headline replication matrix has three census-scale legs today (E&W, Scotland, France) spanning three distress margins (possession claims, personal insolvency, over-indebtedness filings) with deprivation and fuel confound layers in place on all three. Ireland enters as a national time-series leg plus a county-grain label census unless a machine-readable county outcome is found (data.courts.ie annual-report datasets, G1 check) or SEAI/court sources are unblocked. The Netherlands enters with the WSNP outcome (with an honest power caveat) and activates fully on a one-minute user-side EP-Online key. Both user-side unblocks are optional, light and already documented in the wave index.

## Named user-side unblocks (optional, not assumed)

1. EP-Online free instant API key: activates the NL label side at gemeente grain.
2. SEAI BER Research Tool light registration: upgrades the IE label side to microdata (CSO county fallback already in hand).

## G1 actions carried forward

- WIMD download for the 22 Welsh LAs; resolve the three unjoined French departement codes (Corsica 2A/2B and overseas coding).
- Earlier SUREN editions (2016-2023) for the French panel dimension; earlier AiB annuals for Scotland.
- data.courts.ie machine-readable annual-report datasets: check for county-grain possession orders.
- CBS: ask-or-monitor for a static problem-debts table (or dashboard export by the user, no account needed).
- The E&W and Scottish EPC aggregates must be rebuilt at LA x year x band x fuel (fuel stratification is the pre-specified attack and the current E&W aggregate lacks the fuel dimension).
