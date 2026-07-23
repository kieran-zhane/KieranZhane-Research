# UK-42. The Attrition Atlas: Connection-Queue Survival Under Three Queue Designs

Candidate code INT-3 (wave 3 energy international scout, WAVE3-ENERGY-INTL.md),
selected as UK-42 in WAVE3-INDEX.md. Axis: energy markets / institutional
measurement. Tier 1-2. Identification risk: low (measurement paper). Status:
SCAFFOLD (G0) plus Stage-0 gate run. Added 2026-07-23.
Working title: "Waiting for the Grid: Connection-Queue Attrition Under Three Queue
Designs in Great Britain, the United States, and Ireland".
Countries: GB, US, IE. Target ladder: Joule ambition (the Rand et al. precedent is
the exact format), then Nature Energy (analysis), then Energy Policy.

## The gap

The US has a serious single-country queue literature (Rand et al. 2024 Joule;
Johnston, Liu and Yang NBER) built on LBNL's request-level compilation; GB has none
(this programme's E2, built as UK-22, fills it); Ireland has none. No study
compares queue attrition across queue designs, even though the three jurisdictions
span the design space every reform debate argues over: GB's historical
first-come-first-served TEC queue now reformed to Gate 1/Gate 2 (2025), the US
cluster-study transition (FERC Order 2023), and Ireland's batch-gated ECP process
(ECP-1, ECP-2.x annual batches, now GSS batches). The comparative question, whether
gating moves attrition earlier and completion higher, is the exact question GB's
Gate 2, FERC's Order 2023 and Ireland's next connection policy all wagered on, with
no cross-design evidence anywhere.

## Research questions

- RQ1: Harmonised attrition and duration measurement: survival curves from
  application to connection or withdrawal by technology, size and vintage, for GB
  (TEC register snapshot panel plus REPD status histories), the US (LBNL
  request-level data through 2025) and Ireland (ECP batch publications plus
  contracted and connected lists).
- RQ2: How does the timing profile of attrition differ by queue regime: hazard of
  withdrawal by queue age, aligned on application date, within matched vintages and
  technologies.
- RQ3: What do the observed hazard profiles imply for the reforms each jurisdiction
  has just made (GB Gate 2, FERC clusters, ECP evolution): a design-conditional
  projection with stated uncertainty, not a causal evaluation.

## Lead datasets (verified at Stage-0, 2026-07-23)

- US: LBNL complete interconnection-request dataset through end-2025
  (LBNL_Ix_Queue_Data_File_thru2025.xlsx, 14.85 MB, updated May 2026), sheet 03
  request-level with q_status in {active, withdrawn, suspended, operational},
  q_date, wd_date, on_date, ia_date, region, type, MW; codebook on sheet 04.
  Compiled from all seven ISOs/RTOs plus 50 non-ISO utilities, about 98 percent of
  installed US capacity. Open download, no registration.
- IE: EirGrid/ESB ECP batch results publications (Joint SO and TSO publications per
  batch, 2021 through 2025 verified at Stage-0) with per-project facility name,
  applicant, county, coordinates, generator type and MEC MW; EirGrid TSO Contracted
  Generators reports (wind and non-wind, per-project ref, name, processing batch,
  type, MEC, signed date); ESB Networks DSO statistics pages for the distribution
  leg (enumerated at G1). Open downloads, no registration.
- GB: UK-22 (E2) workspace outputs, owned and complete: TEC register snapshot panel
  (7 snapshots 2023-02-14 through 2026-07-17, request-level with capacity, plant
  type, status and post-reform gate fields) and REPD status-history panel (dated
  planning and build milestones per project). Consumed, not rebuilt.
- Institutional-design coding sources: CRU ECP decision papers (CRU/20/060 and
  successors), FERC Order No. 2023 (RM22-14-000) and Order No. 2023-A, Ofgem
  connections-reform (TMO4+) decision and NESO Gate 1/Gate 2 methodology, plus the
  LBNL codebook for US register semantics. All open documents.

## Nearest neighbours and the delta

1. Rand et al. (2024, Joule), US-only; proves the genre publishes at Joule level.
   Delta: three jurisdictions, three designs, one harmonised estimand.
2. Johnston, Liu and Yang (NBER), US-only, structural. Delta: measurement-first,
   cross-design, no structural model claimed.
3. UK-22 / E2 (this programme), GB-only, adds the developer-credit margin via
   Companies House. Boundary, explicit and binding: UK-22 owns GB attrition depth
   and the GB developer-balance-sheet margin; UK-42 consumes UK-22's GB outputs as
   one arm and contributes the harmonisation layer, the Irish arm and the
   cross-design comparison. Neither claims the other's headline.
4. Delta overall: first cross-design comparative attrition measurement anywhere;
   the institutional coding table plus harmonised atlas is the released artefact.

MANDATORY at G3 (binding per WAVE3-INDEX): the dedicated verification child for
this axis was stopped before completing its literature probe, so the G3
nearest-neighbour re-scan must be run exhaustively (search terms: interconnection
queue comparison, connection policy attrition, cluster versus serial study), by
topic and by data source, before drafting.

## The common estimand (the abstract-carrying statistic, fixed at Stage-0)

Horizon-limited cohort attrition. For jurisdiction j, entry vintage v and queue age
h (years), define A_j(v, h) as the share of capacity (and, as a companion, the
share of projects) that entered jurisdiction j's connection queue in vintage v and
had exited without connection by queue age h; define C_j(v, h) as the share
connected by age h; still-queued capacity is censored at last observation. Entry
and exit are register-specific and the crosswalk is published:

- US: entry = interconnection request date (q_date); exit-without-connection =
  q_status withdrawn; connection = q_status operational (on_date).
- GB: entry = first appearance in the TEC register snapshot panel (for the
  pre-2023 stock, the agreement-dated backfill from UK-22 where available); exit
  without connection = disappearance from a later snapshot without having reached
  Built status; connection = Built (mw_connected positive).
- IE: entry = membership of the published ECP batch list (batch year = vintage);
  exit without connection = removal from successive batch or contracted
  publications without appearing in a connected list; connection = appearance in
  the TSO or DSO connected lists (with the contracted list, signed date, as the
  observable intermediate milestone).

Headline comparisons are made only within matched vintages and at horizons
observable in all three registers (h at most 4 to 5 years for the GB snapshot
panel and the Irish ECP-2 batches); the deep US history is reported as context,
never compared at unmatched horizons. Dual definitions (strict withdrawal versus
any non-progress exit) are both computed wherever a register distinguishes them.

## Institutional coding table (draft at Stage-0; verified citations at G1/G3)

| Dimension | GB (pre-reform TEC) | GB (Gate 2, 2025) | US (pre Order 2023, typical) | US (Order 2023) | IE (ECP-2 batches) |
|---|---|---|---|---|---|
| Queue admission | First come first served, application to NGET/NESO | Gate 2 readiness: land rights plus planning progression | Serial first come first served (Order 2003 baseline; some ISOs clustered earlier) | First ready first served cluster windows | Annual capped batch; Category A ranked by renewable output then planning grant date |
| Study design | Serial bilateral offer | Aligned to strategic plans (CP2030/SSEP) | Serial impact studies (feasibility, SIS, facilities) | Cluster studies with shared upgrade cost allocation | Batch processed jointly by TSO and DSO |
| Entry deposits and readiness | Modest application fee, no readiness proof | Land and planning evidence at Gate 2 | Study deposits, varied | Larger study deposits plus commercial-readiness deposits | Application fee balance on making the list; planning permission generally required |
| Milestone regime | Weak until CUSC progression milestones (2023 on) | Queue management with milestone-based termination | Weak; withdrawal cheap | Withdrawal penalties, binding timelines | Batch cycle itself is the milestone clock |
| Sources | CUSC, NESO TEC register guidance | Ofgem TMO4+ decision (April 2025), CUSC CMP434/435, NESO Gate 2 criteria | FERC Order 2003; LBNL codebook | FERC Order No. 2023 (July 2023), Order 2023-A (March 2024) | CRU/20/060 (10 June 2020) and successor ECP decisions, cited in the SO publications |

## The pre-specified attack (from the scout file, binding at G2)

The abstract statistic is the completion/attrition difference by queue design.
Attack first with:

1. Cohort maturity and right-censoring. The US record is deep, GB and IE younger;
   headline claims are restricted to horizon-limited completion rates within
   matched application vintages, never lifetime rates across unmatched cohorts.
2. Definitional harmonisation. Withdrawn, expired, duplicate re-application and
   transferred differ per register; dual definitions with a published crosswalk.
3. Composition. Technology and size mixes differ; within-technology and
   standardised-composition results are reported, and the paper states plainly
   that design is endogenous to system stress: no causal claim, ordering and
   timing profiles, associational.

## Method sketch

Harmonised project-level panel, then Kaplan-Meier and discrete-time hazards by
jurisdiction, vintage and technology, then competing risks (connect versus
withdraw), then the timing-profile comparison (where in queue life attrition
concentrates), then the institutional coding table linking each register to its
rule set. Released artefact: the attrition atlas (harmonised panel plus crosswalk
plus coding table), versioned.

## Guardrails (programme rules, all inherited)

- Public data only; no accounts, no walls, no CAPTCHA bypass; any block documented,
  not worked around. Polite identifying headers on all requests.
- Downloads capped at about 2 GB; this candidate is light (tens of MB); bytes
  accounted in MANIFEST.md with source URL, retrieval date, sha256, licence,
  coverage.
- Every number from a deterministic, seeded Python pipeline in the shared venv;
  SEED=0; results/stage0.json then RESULTS.md as the single source of truth.
- Sequencing dependency honoured: UK-42 consumes UK-22's outputs; it does not
  rebuild or re-headline them.
- Altitude discipline: measurement claims only; design differences are reported as
  associations with the endogeneity of design stated in the abstract's vicinity.
- House style: 0 em dashes, British spelling, no emphasis, verified references,
  three-referee red team before submission, .docx via the shared converter.

## Stage gates

- G0 scaffold: this file, folder structure in place.
- Stage-0 gate (this session, before any build), the five named identification
  checks on real downloaded data:
  (1) US: the LBNL request-level compilation (through 2025) downloads open; counts
      by status and the withdrawal-rate computation reproduce the headline
      Rand-et-al-style rates.
  (2) IE: EirGrid/ESB ECP batch publications download; project counts per batch
      and status fields sufficient to measure attrition (batch list to contracted
      list linkage demonstrated on real rows).
  (3) GB: the UK-22 workspace outputs load (TEC register snapshot panel, complete)
      as the third leg; entry, exit and connection observable across snapshots.
  (4) The institutional coding table drafted from official documents with
      citations (above; verification completed at G1/G3).
  (5) A common attrition estimand definable across all three despite different
      queue semantics, stated precisely (above) and instantiated on real data for
      at least one matched vintage-horizon cell per jurisdiction.
  Honest verdict PASS / MARGINAL / BLOCKED / FAIL in STAGE0.md.
- G1 data-real: full harmonised panel (all LBNL vintages; all ECP batch
  publications enumerated including ECP-1 and GSS plus the ESB DSO leg; the UK-22
  panel consumed with its documented semantics), crosswalk table drafted, manifest
  complete.
- G2 results-real: the abstract-carrying statistic computed and attacked first via
  the three pre-specified confounds; QA audit; RESULTS.md populated.
- G3 draft: full manuscript; the mandatory exhaustive nearest-neighbour re-scan;
  reference verification pass.
- G4 formatted .docx via the shared converter plus visual abstract.
- G5 red-teamed by three referee personas for Joule/Energy Policy;
  response-to-reviewers documented; only then submission-ready.

## Honest risk (from the scout file)

Harmonisation effort is heavy and is the moat. The cohort-maturity confound caps
the headline at horizon-limited claims (stated). The GB arm depends on UK-22's
build (satisfied: UK-22 is complete). Irish per-project status depth is the least
verified element; Stage-0 enumerates ECP batch files and confirms project-level
status transitions are recoverable, and G1 must complete the enumeration (ECP-1,
ECP-2.1, ECP-2.3 through 2.5, GSS, DSO leg) before any Irish rate is printed in a
manuscript. The GB snapshot panel starts 2023-02, so GB attrition is observable
only at short horizons; the paper says so.
