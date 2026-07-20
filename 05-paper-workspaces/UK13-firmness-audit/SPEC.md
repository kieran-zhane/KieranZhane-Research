# UK-13 — Paying for Firmness: A Unit-Level Backtest of Capacity Market De-Rating Factors Against Realised Availability in Great Britain's Tightest Hours

**Candidate E1 (next-wave energy scan, 2026-07-20) · Pillar: energy markets / resource adequacy · Tier 1 · Identification risk: low (pure validation) · Status: SCAFFOLD (G0)**
**Target ladder: Energy Economics -> The Energy Journal -> Energy Policy. (Battery-class-only short result could go to a letters outlet first.)**

## The gap
Great Britain has spent roughly £1bn+/year procuring de-rated capacity since 2017, with
de-rating factors set ex ante by technology class (storage duration classes, interconnector
country factors, conventional classes). Whether contracted units were actually available at
their de-rated level during the system's tightest hours has never been tested in the
academic literature. The government's 2023 Technopolis evaluation concludes the CM "broadly
delivered" without a unit-level availability backtest; NESO is on record re-assessing
outdated storage de-rating factors, and DESNZ published a fresh interconnector de-rating
methodology in October 2025. The parameters are actively contested while nobody has
published the realised-availability record. Same validation grammar as UK-8 (backtest a
supervisory projection against realised outcomes), which survived review.

## Research questions
- RQ1: During the tightest de-rated-margin hours of 2017-2026 (defined ex ante from
  published LoLP/de-rated margin and Capacity Market Notices), what fraction of
  CM-contracted capacity was actually available (physical notifications, metered output,
  REMIT outages), by technology class?
- RQ2: How do realised technology-class availabilities compare with the de-rating factors
  used in the auctions that procured them; where is the CM over- or under-buying firmness
  (batteries after duration-class reform; interconnectors during continental scarcity
  coincidence; ageing CCGT and coal-era units)?
- RQ3: What does the realised record imply for the reliability standard's translation into
  procurement volumes, and for the current de-rating reviews?

## Lead datasets (verified open, 2026-07-20)
- Capacity Market Registers (EMR Delivery Body / NESO Data Portal): component and CMU
  registers plus change-history versions; full agreement-level record of every auction
  since T-4 2014. Open download.
- Elexon Insights Solution (BMRS open API, BMRS Open Data Licence): B1610 actual
  generation per BMU, physical notifications, MEL/MIL, bid-offer acceptances, LoLP and
  de-rated margin per settlement period (LOLPDRM), REMIT outage messages. Roughly 18
  months online plus published-time backfill endpoints for archive reconstruction.
- Capacity Market Notices (issued under the CM Rules, published via Elexon/NESO). Open;
  archive depth confirmed at Stage 0, with the pre-registered fallback of defining stress
  hours directly from the LoLP/de-rated-margin archive.

## Nearest neighbours and the delta
1. Grubb and Newbery (2018, The Energy Journal): EMR lessons including CM auction
   outcomes; no availability backtest.
2. Technopolis for DESNZ (2023, grey): official CM evaluation; process- and outcome-level,
   explicitly no unit-level realised-availability confrontation.
3. NESO de-rating consultations and Modo Energy technical-availability notes (grey,
   commercial): a Modo figure of about 91 per cent battery technical availability exists
   behind a paywall; no peer-reviewed, reproducible, all-technology measurement exists.

Delta: first academic, unit-level, all-technology backtest of the CM's central procurement
parameter against realised behaviour, on fully open data. The CM-register-to-BMU mapping
effort is the moat (CMU components list BMU identifiers; the join is documented but nobody
has assembled it at scale).

## Method sketch (measurement-first)
Assemble the CMU-to-BMU crosswalk from the component register; define the stress-hour set
ex ante by published de-rated-margin percentile and by CMN issuance (both open, both
pre-registered choices); compute per-unit availability = min(declared MEL, metered
capability) relative to de-rated obligation in those hours; aggregate by technology class
with bootstrap CIs; compare against the de-rating factor vector used in each delivery
year's auction. No causal claim anywhere; the paper measures a procurement parameter
against outturn.

## Guardrails (programme rules, all inherited)
- Measurement-first: every headline is a measured availability ratio confronted with a
  published parameter, never a causal effect.
- Honest-null machinery: if realised availability matches de-rating everywhere, that is a
  publishable validation of an actively contested parameter set (the UK-8 template);
  report minimum detectable deviations per technology class alongside any null.
- Class-conditional metrics on rare events: stress hours are rare by construction; all
  availability statistics are reported conditional on the stress-hour set, with event
  counts stated, and bootstrap CIs clustered by stress episode (contiguous tight periods,
  not settlement periods, are the effective sample unit).
- Public data only; direct open downloads; no accounts, no walls. Registration-walled
  sources are documented as user-side blockers and the work proceeds on the open subset.
- Every number from a deterministic, seeded Python pipeline (shared venv); RESULTS.md the
  single source of truth; independent QA audit before manuscript numbers.
- Licences respected: BMRS Open Data Licence attribution for Elexon-derived series; CM
  Register reproduced under its open licence with attribution.
- House style: 0 em dashes, British spelling, no bold or italic emphasis in docs,
  verified references, .docx via the shared converter.

## Stage gates
- G0 scaffold (this file) plus Stage-0 identification checks run against real downloaded
  data: (i) CMU component register BMU identifiers populate at usable coverage for
  pre-2020 delivery years; (ii) CMN archive depth confirmed or the LoLP-margin stress-hour
  definition committed to; (iii) B1610 backfill reaches 2017. Verdict written to
  STAGE0.md and results/stage0.json.
- G1 data-real: full register vintages, LOLPDRM archive, per-BMU B1610/MEL panels for the
  stress-hour set on disk with a complete DATA-MANIFEST.md.
- G2 results-real: crosswalk built with match-rate audit; availability ratios per class
  per delivery year with bootstrap CIs; QA audit of the pipeline; the abstract-carrying
  statistic named and attacked first.
- G3 draft: manuscript with verified references and the nearest-neighbour delta stated.
- G4 .docx via the shared converter, native OMML where needed.
- G5 three-referee red team plus revisions; then commentary and programme report updates.
