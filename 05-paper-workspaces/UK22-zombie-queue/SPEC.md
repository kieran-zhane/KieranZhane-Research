# UK-22 — The Zombie Queue: Measuring Attrition, Duration, and Developer Balance Sheets in Great Britain's Grid Connections Pipeline

**Candidate E2 (next-wave energy scan, 2026-07-20) · Pillar: energy networks / connections policy · Tier 2 (reuses the Companies House/Gazette moat) · Identification risk: low (measurement plus descriptive survival) · Status: G1 (Stage-0 PASS, 2026-07-21; see STAGE0.md)**
**Target ladder: Energy Policy -> Energy Economics -> Utilities Policy. (A Nature Energy analysis-format long shot exists if the headline attrition number is striking.)**

## The gap
The US interconnection queue has a serious empirical literature (Johnston, Liu and Yang;
Rand et al., LBNL Queued Up lineage); Great Britain, whose queue grew past 700 GW,
prompted the 2025 Gate 2 connections reform, and is repeatedly blamed for delaying
decarbonisation, has no academic quantification of queue attrition, duration, or the
characteristics of projects that die. The scan found no academic study using REPD or the
TEC Register for survival or attrition analysis. Uniquely to GB, the developer population
can be joined to open filed accounts (Companies House iXBRL) and insolvency events
(Gazette), so the queue can be characterised on a margin no US study can touch: the
financial substance behind queue positions (zombie speculative entries versus capitalised
projects).

## Research questions
- RQ1: What are the attrition and progression rates of GB generation and storage projects,
  by technology, size, region and vintage, through planning (REPD, twenty-plus years of
  status histories) and through the transmission queue (TEC Register snapshots, including
  the post-November-2025 Gate 1/Gate 2 classification)?
- RQ2: How much queue capacity sits with entities that have negligible balance-sheet
  substance (micro-entity accounts, no employees, recent incorporation, common directors
  across many entries), and did the 2025 Gate 2 reform's milestone requirements shift the
  composition?
- RQ3: Does financial substance at queue entry predict progression (a predictive
  measurement, not a causal claim), and what does the answer imply for milestone-based
  queue management?

## Lead datasets (verified open, 2026-07-20)
- REPD quarterly extract (DESNZ, gov.uk): open CSV, latest January 2026 (Q4 2025);
  historic quarterly extracts downloadable, giving status-transition histories
  (application -> consent -> construction -> operational/abandoned/refused) with dates.
  Open download.
- TEC Register (NESO Data Portal): updated twice weekly; dated snapshots exist on the
  portal and a Gate column exists since 21 November 2025. Open (portal account at most).
  Historic depth beyond portal snapshots recoverable via Wayback captures; confirmed at
  Stage 0.
- Companies House accounts plus Gazette insolvency notices: programme infrastructure
  already on disk (iXBRL parsing, Gazette pipelines, monthly CH snapshots since July
  2026, basic company register parquet).

## Nearest neighbours and the delta
1. Johnston, Liu and Yang (NBER WP 31946): US interconnection queue empirics plus a
   dynamic structural model; withdrawal driven by costs and delay.
2. Rand et al. (2024, Joule, "Grid connection barriers to renewable energy deployment in
   the United States"): documents rising US withdrawal rates, timelines and costs.
3. UK grey literature (NESO connections-reform papers, Regen and Cornwall Insight
   commentary): descriptive, not peer-reviewed, no developer-financials margin.

Delta: first GB measurement; an institutional contrast with the US cluster-study regime
(GB's bilateral milestone queue is the policy-relevant alternative); and the
developer-credit margin (queue position by filed accounts by insolvency events), which
exists nowhere in the world literature because only the UK publishes the accounts.

## Method sketch (measurement-first)
REPD status-history panel from stacked quarterly extracts (attrition and duration by
Kaplan-Meier and discrete-time hazard, descriptive); TEC snapshot diffing for queue exits
and capacity re-ratings; name, address and company-number matching of developers to
Companies House, reusing UK-1a's matching discipline and its registered-office
concentration filter (the SPV-heavy population is exactly where the UK-1a artefact bites;
citing it is both protection and a programme-coherence link); a balance-sheet substance
taxonomy; the predictive gradient reported with calibration, not causal language. The
2025 Gate 2 reform is treated as a descriptive regime marker, not a DiD treatment
(programme lesson 3a: no pre-trend graveyard).

## Guardrails (programme rules, all inherited)
- Measurement-first: every headline is a measured attrition, duration or composition
  statistic; no causal effect claims anywhere; the RQ3 gradient is predictive and
  reported with calibration diagnostics.
- Honest-null machinery: if financial substance does not predict progression, that is a
  publishable null about milestone-based queue screening; report the minimum detectable
  gradient (MDE) alongside any null.
- Class-conditional metrics on rare events: insolvency events among queue developers are
  rare; any classifier-style statement is reported class-conditionally with event counts
  stated, never as headline accuracy.
- Register-survival trap: developer death is measured from Gazette event records, not
  from register presence or dissolution alone (programme rule inherited from UK-1b).
- UK-1a artefact filter: the registered-office concentration filter is applied to the SPV
  population before any address-based matching statistic is reported.
- Public data only; direct open downloads; no accounts, no walls, no CAPTCHA bypass.
  Registration-walled sources are documented as user-side blockers and the work proceeds
  on the open subset.
- Every number from a deterministic, seeded Python pipeline (shared venv); RESULTS.md the
  single source of truth; independent QA audit before manuscript numbers.
- Licences respected: REPD and TEC Register under their open licences with attribution;
  Companies House and Gazette data under the Open Government Licence.
- House style: 0 em dashes, British spelling, no bold or italic emphasis in docs,
  verified references, .docx via the shared converter.

## Stage gates
- G0 scaffold (this file) plus Stage-0 identification checks run against real downloaded
  data: (i) count usable historic REPD extracts and confirm status-date fields are
  consistent across vintages; (ii) enumerate recoverable TEC snapshots (portal plus
  Wayback) and confirm project-name join keys to REPD are workable; (iii) sample-match
  100 queue entries to Companies House to estimate match rates before committing.
  Verdict written to STAGE0.md and results/stage0.json.
  RESULT (2026-07-21, code/00_stage0.py, SEED=0): PASS on all three legs. REPD
  three vintages, all with Development Status (short) and six transition-date
  columns; 2,665 attrition-state and 9,134 progression-state rows in the latest
  vintage; application-to-operational duration median 2.04 years. TEC seven
  snapshots 2023-2026 diff cleanly on a 15-char Salesforce-ID key (892 persisted,
  61 exits, 1,178 entries; Gate column populated 725/60). Developer-to-Companies
  House exact-normalised match 96.4 per cent on unique names, 97.0 per cent on
  the seeded 100-entry sample; substance taxonomy well spread (19.6 per cent of
  matched developers file thin accounts); insolvency margin observable via CH
  company_status (full Gazette pull deferred to G1).
- G1 data-real: the full REPD vintage stack and every recoverable TEC snapshot on disk
  with a complete DATA-MANIFEST.md; the CH/Gazette join panel assembled.
- G2 results-real: attrition and duration estimates with the substance taxonomy and the
  match-rate audit; QA audit of the pipeline; the abstract-carrying statistic named and
  attacked first.
- G3 draft: manuscript with verified references and the nearest-neighbour delta stated.
- G4 .docx via the shared converter, native OMML where needed.
- G5 three-referee red team plus revisions; then commentary and programme report updates.
