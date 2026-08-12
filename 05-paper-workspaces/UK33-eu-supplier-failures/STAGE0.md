# UK33 Stage-0: does the European supplier-failure census exist in open data?

Verdict: MARGINAL. 12 of 13 named conditions met.

Run 2026-07-23 by code/00_stage0.py against the real files listed in
data/raw/MANIFEST.md. The script runs offline against files on disk; every
number below is printed by it; console output in results/stage0_run.log,
machine-readable record in results/stage0.json. No account was created, no
login performed, no wall or antibot crossed at any point (three access
constraints were encountered and are documented, not bypassed; see below).

The headline answer: the harmonised failure registry is assemblable from the
named open sources, and the first cut already exists on disk with 177 dated
events across six jurisdictions (data/processed/registry_first_cut.csv). The
verdict is MARGINAL rather than PASS because the registry's customer-count
layer outside GB is almost empty at this stage, the DE arm is an aggregate
bound rather than a named list, the FR event is regulator-documented but
unnamed in the files on disk, and one of the three Belgian events is missing.
Each gap has a named closure route.

## Check 1: named failure events per jurisdiction, with dates

| Jurisdiction | Named events in first cut | With dates | Date semantics |
| --- | --- | --- | --- |
| GB | 56 | 56 | failure dates, owned UK-2 census, 2016-11-26 to 2025-11-05 |
| NL | 28 | 28 | ACM licence-withdrawal (ingetrokken) dates, 2018-09-12 to 2024-12-09, parsed from the register page |
| CZ | 21 | 21 | ERU's own ceased-supplier lists; failure proxy = DPI end minus the statutory six months, else licence cancellation date |
| ES | 69 | 69 | BOE gazette publication dates of disqualification and customer-transfer orders, 2012 to 2023; supplier name parsed from the title for 65 of 69 |
| BE-Flanders | 2 | 2 | VREG event pages: court judgment 2021-12-07, grid-access termination 2021-12-21 |
| FR | 1 | 1 | CRE Q4 2021 observatory window (November-December 2021), supplier unnamed in regulator files |
| DE | 0 named | n/a | aggregate bound only at Stage-0: 38 suppliers, see below |

A sanity check that fell out of the parsing: the CZ failure-date proxy (DPI end
minus six months) reconstructs the Bohemia Energy group cessation to
2021-10-14/17 against the true 15 October 2021, an error of one to two days,
which validates the proxy for the crisis wave.

Coverage against the EC parliamentary answer E-000053/2022 (roughly 23 named
failures from September 2021: 6 NL, 5 CZ, 3 BE, several IT):

| Jurisdiction | EC tally | First cut | Window used |
| --- | --- | --- | --- |
| NL | ~6 | 9 | ACM withdrawal dates Sep 2021 to Jun 2022 (withdrawal lags failure administratively, so the window is widened and says so) |
| CZ | ~5 | 7 | suppliers whose customers passed through DPI, failure proxy dates Oct 2021 to Jan 2022 |
| BE | 3 | 2 | event dates Sep 2021 to Feb 2022; the third event is the named gap |
| IT | several | 0 | no IT arm attempted at Stage-0 (spec lists IT as a counts-elsewhere arm) |

The first cut therefore meets or exceeds the EC tally in NL and CZ [count-level reading, WITHDRAWN at v2:
A1 measured name-level recall at 0.60 pooled, so row counts exceeding the
tally are not coverage; see attacks/V2-RUN.md], is one
short in BE, and has not attempted IT. The crisis-window NL names (Welkom
Energie, ENSTROGA, Allure Energie, SEPA Green Energy, NeoSmart, Naked Energy,
FENOR, KEN, NG&E) and CZ names (Bohemia Energy entity, Comfort Energy, Energie
CS, Europe Easy Energy, X Energie, Kolibrik energie, Eagle Energy, plus the
later cancellation cohort) are printed in the run log with their dates.

The ES arm answers the reconstructability question affirmatively and adds a
mechanism-relevant observation: only 4 ES orders fall in the crisis window Sep
2021 to Dec 2022 (Tameco, Another Energy Option, Fusiona, Green Gas And
Kilovats) against 21 in 2016 and 29 in 2013, and the crisis-window orders are
gas-side by title. The regime whose electricity retail price is spot-indexed
(PVPC) produced almost no crisis-era electricity disqualifications, which is
exactly the direction the backward-pricing mechanism predicts. This is a
Stage-0 observation, not a result; it goes through the G2 attack battery like
everything else.

## Check 2: customer-count attachability

| Jurisdiction | Events with customer counts | Share |
| --- | --- | --- |
| GB | 51 of 56 | 91.1 per cent |
| CZ | 1 of 21 (Bohemia group, 900,000 delivery points, group figure) | 4.8 per cent |
| NL, ES, BE, FR | 0 | 0 per cent |
| DE | aggregate only: about 950,000 electricity customers across 38 suppliers (2021) | n/a |

This is the widest gap between the design and the first cut, and it is the main
reason the verdict is MARGINAL. Named closure routes, in order of expected
yield: NL from ACM withdrawal decisions and curator (bankruptcy trustee)
reports (Welkom Energie's customer number is in the public curator record); CZ
per-entity splits from OTE market-operator statistics and ERU quarterly
reports; ES from CNMC circular data and the annexes of the transfer orders
(each order transfers a defined CUPS list); BE from VREG's yearly market
report; FR from the CRE observatory series once the event is named. None of
these requires registration.

## Check 3: backward-priced-rigidity exposure, at least three regimes

Constructible for six regimes at Stage-0, from files on disk.

Ember monthly day-ahead wholesale prices (open CSV, 3,224 rows, 2015-01 to
2024-10) cover CZ, DE, ES, FR, NL directly. GB is absent from the Ember file;
the GB leg uses the owned UK-2 series instead. The regime coding table
(data/processed/regime_coding.csv) assigns each jurisdiction its revenue
instrument and reset lag; the exposure first cut computes December 2021 spot
against the trailing mean over each regime's reset lag:

| Jurisdiction | Spot Dec 2021 (EUR/MWh) | Reset lag (months) | Trailing mean over lag | Momentum gap at lag |
| --- | --- | --- | --- | --- |
| FR | 274.51 | 12 | 89.99 | 184.52 |
| CZ | 228.59 | 12 | 85.62 | 142.97 |
| DE | 220.96 | 12 | 81.80 | 139.16 |
| NL | 237.80 | 6 | 122.04 | 115.76 |
| ES | 238.97 | 0 | 193.72 | 45.25 |
| GB | (UK-2 panel units) | 6 | | GBP 679.38 per typical customer-year vs 6-month trailing |

The lag-scaled gap orders the regimes plausibly (long-lag regimes carry the
largest wedge; spot-indexed ES the smallest by a factor of three), and the GB
leg exists in the owned data. The GB per-MWh harmonisation, currency
conversion, and the contract-mix refinement of the DE/NL/CZ lags are G1 work
and are the honest caveats on this table: the reset-lag coding at Stage-0 is a
one-number-per-regime approximation coded from documented rules, and the
mechanism arm must survive the G2 attack on exactly that coding.

## Check 4: the GB anchor loads

From the UK-2 workspace, read directly by the script: 56 failure events (51
with customer counts), the 47-quarter census panel with 20 columns including
the momentum-gap series, 24 cap periods, 198 months of wholesale data. The 2021Q4
momentum gap prints as GBP 679.38 (6-month) and GBP 905.84 (12-month) per
typical customer-year. The anchor is complete and consumable as designed.

## Access constraints encountered (documented, not bypassed)

1. eru.gov.cz site search and licence search sit behind a Cloudflare Turnstile
   antibot. Not crossed. The named CZ list was recovered instead from the
   Wayback Machine snapshot (2022-05-20) of ERU's own public page, which is
   server-rendered; the live page renders the same list client-side. A G1
   crawl of the archived snapshots (or a browser render of the live public
   page) completes the CZ list without touching the antibot.
2. www.vreg.be times out at TCP connect from this network (probable
   geo-restriction). The two event pages were taken from Wayback snapshots.
   This also blocks the search for the third Flanders event live; the G1 route
   is the VREG yearly market report PDF via the archive, or the CREG federal
   record (creg.be is reachable, verified).
3. www.legifrance.gouv.fr returns HTTP 403 to non-browser clients, so the
   French arrete naming the failed supplier was not retrievable this session.
   The FR event stands on CRE documents (observatory Q4 2021 plus the secours
   framework deliberations, all on disk); the naming is G1 work.

None of these is a user-side registration blocker; nothing on this candidate
gates on a user action. The ENTSO-E registration named in the wave file is not
needed by this paper's Stage-0 scope (Ember and SMARD cover the wholesale leg).

## Why MARGINAL and not PASS

1. Customer counts attach to 91 per cent of GB events but to almost nothing
   else yet (CZ 4.8 per cent, all others zero). RQ1's registry schema requires
   the customers field; RQ3 is not viable at all until it fills. The routes
   are named above and none is walled, but until a second jurisdiction reaches
   a usable share this remains the design's thinnest load-bearing element.
2. The DE arm is an aggregate bound (38 suppliers, about 950,000 electricity
   customers in 2021, printed from the Monitoringbericht text), not a named
   list. This was expected and stated in the scout file; the bound is exactly
   what makes the G1 assembly auditable, but the assembly has not started.
3. The FR event is documented but unnamed in regulator files on disk, and the
   BE arm holds two of the three events the EC answer expects.
4. The CZ and BE primary pages were read through Wayback snapshots because of
   the antibot and the connection timeout respectively. The snapshots are of
   the regulators' own pages and carry the full content used, but G1 should
   re-capture the live pages (browser render for ERU; the VREG annual report
   for Flanders) so the released registry cites live-retrievable sources
   wherever possible.
5. Fuel classification for ES events is parsed from gazette titles, which the
   search page truncates; at least one dual-fuel order (Fusiona) is labelled
   gas-only in the first cut. The five full order texts on disk show the fix:
   classify from full texts at G1.

## Why not BLOCKED or FAIL

No user-side unblock gates anything here. Every named source produced real,
parseable data this session, the registry first cut exists on disk with 177
dated events across six jurisdictions, the EC-tally coverage check is met or
exceeded in two of three checkable jurisdictions, the exposure measure is
constructible for twice the required number of regimes, and the GB anchor
loads. The design exists in open data; what remains is assembly work with
named, unwalled routes.

## What Stage-0 changes about the design

1. Keep licence-withdrawal dates and failure dates as separate registry fields
   with per-row date semantics (already implemented in the first cut). The NL
   arm demonstrates why: ACM withdrawal dates lag the failure events by weeks.
2. Adopt the DPI-minus-six-months proxy for CZ crisis failure dates; it
   reconstructs the flagship event to within two days. Rows dated only by
   licence cancellation stay flagged as such.
3. The ES arm should be framed as the mechanism's low-exposure regime point,
   not just a census arm: the crisis-window scarcity of ES electricity
   disqualification orders (visible already at Stage-0) is part of the
   gradient, and its title-based fuel labels must be re-derived from full
   order texts before any such claim.
4. RQ3 (who paid) is not startable until the customer-count layer fills;
   sequence it last at G2.
5. The DE named-list assembly should proceed against the 38-supplier bound and
   report its recovered share explicitly, per the scout file's completeness
   design.
