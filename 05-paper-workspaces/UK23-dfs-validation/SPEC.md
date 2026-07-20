# UK-23 — Did Demand Actually Fall? An Independent Validation of the Demand Flexibility Service

**Candidate code E4 (next-wave energy scan) · Pillar: energy flexibility / demand response ·
Tier 2 · Identification risk: low-moderate (validation with honest-null machinery) ·
Status: SCAFFOLD (G0) · Added 2026-07-20**
**Working title: "Did Demand Actually Fall? Validating Great Britain's Demand Flexibility
Service Against System-Level Outturn, 2022-2026"**
**Target ladder: Energy Economics -> Applied Energy -> Energy Policy.**

## The gap
The Demand Flexibility Service (DFS) is Britain's first mass-market demand-response
product: four winters of procurement (2022/23 through 2025/26) and millions of enrolled
households. It settles against provider-constructed baselines (P376/elective half-hourly
machinery with in-day adjustment). Baseline inflation in demand response is a documented
pathology: the ENA's 2020 baselining assessment flags it and the US ERCOT/PJM literatures
document gaming. Academic work on the DFS itself is qualitative only (a 25-household diary
study in Energy Efficiency 2024; governance papers). No independent quantitative
validation of the credited volumes exists. NESO publishes per-event utilisation reports
(accepted/rejected bids per provider, GSP breakdown, delivered volumes updated after
settlement) and, separately, national demand outturn and day-ahead demand forecasts,
which makes an aggregate confrontation computable from open data: were the credited MW
visible in actual system demand?

## Research questions
- RQ1: Are credited DFS reductions detectable in system-level demand outturn during event
  windows, conditioning on weather, calendar and the demand forecast issued before event
  notice, and what is the detectable-effect floor (MDE) of this design?
- RQ2: Do provider-level credited volumes exhibit the statistical signatures of baseline
  inflation (pre-event consumption run-ups in GSP-level profiles, in-day-adjustment
  exploitation, systematic differences between test and live events)?
- RQ3: What do the answers imply for the settlement design of NESO's successor flexibility
  products and for the cost-effectiveness accounting of paying roughly 3,000 GBP/MWh in
  early events?

## Lead datasets (all open; verified live 2026-07-20)
- NESO DFS datasets on the NESO Data Portal (open CSV/API, CKAN):
  - Demand Flexibility Service 2022/23: Live Events (dataset 328b830b) — utilisation
    report, summary, service requirement, industry notifications.
  - Demand Flexibility Service 2022/23: Test Events (dataset 22bc9bdd) — same schema.
  - Demand Flexibility Service 2023/24 (dataset e5277fca) — utilisation report, summary,
    service requirements, industry notification.
  - Demand Flexibility Service (dataset 829e325f) — current-season resources plus
    Archive 2025/2026 resources (utilisation report, summary, requirement, notification).
- NESO Historic Demand Data (dataset 8f2fe0af) — half-hourly outturn incl. National
  Demand (ND), TSD and embedded generation estimates, per calendar year, 2001-2026.
- NESO Day Ahead Demand Forecast (dataset 8fbc8a09) — Historic Day Ahead Demand
  Forecasts archive plus current file (settlement-period national demand forecast).
- Weather adjustment at build stage: Met Office HadUK-Grid sits behind CEDA registration
  (user-side blocker if gridded fields are wanted); open alternatives (Met Office historic
  station monthlies, ERA5-derived open series) suffice for the event-window design and are
  the default. Not required for Stage 0.

## Nearest neighbours and the delta
1. Energy Efficiency (2024), "Domesticating energy flexibility: learning from GB's
   2022-23 DFS" — qualitative, 25 participants.
2. Crawley et al. (UCL), "Demand response beyond the numbers" — critical reappraisal of
   baseline-derived response in two earlier GB trials; the conceptual ancestor, pre-DFS.
3. ENA Open Networks baselining assessment (2020, grey) and NESO's own DFS evaluation
   documents — self-evaluation, not independent.
Delta: first independent, quantitative, national-scale validation of the DFS's credited
volumes against outturn; first baseline-inflation forensics on the published per-event
record. Same validation grammar as UK-8.

## Method sketch (measurement-first, honest-null-ready)
Event-window analysis of demand outturn against counterfactuals built only from
information available pre-notice (the day-ahead forecast itself, plus weather/calendar
matching of non-event days); report the credited-vs-detected wedge with CIs. Mandatory
MDE arithmetic per programme lesson 3(f): if credited volumes (hundreds of MW) sit below
the design's detection floor against demand noise (GW scale), the honest headline is the
quantified detection floor plus the forensic RQ2 evidence, which is itself publishable
(the UK-11 template: what open data can and cannot see). GSP-level profiles from the
utilisation reports give the within-provider forensics margin that does not depend on
system-noise detection. No causal claims beyond the event-window confrontation; all
multiple-event inference reported with honest multiple-testing control.

## Guardrails (programme rules, all inherited)
- Public data only; direct open downloads; no accounts, no walls. Registration-walled
  sources (CEDA/HadUK) are documented as user-side blockers and worked around with open
  substitutes.
- Measurement-first: the paper validates published numbers; it does not estimate
  behavioural elasticities.
- MDE reporting is mandatory for any null: RQ1 is framed around the detection floor from
  day one; a null without its MDE is not a result.
- Class-conditional and event-conditional reporting on rare events: per-event and
  per-winter breakdowns, test vs live events kept distinct throughout (the 2022/23 season
  published them as separate datasets).
- Every number from a deterministic, seeded Python pipeline (shared venv); RESULTS.md is
  the single source of truth; independent QA audit before manuscript numbers.
- House style: 0 em dashes, British spelling, no bold/italic emphasis in the manuscript,
  verified references, three-referee red team before submission.

## Stage gates
- G0 scaffold (this file).
- G1 data-real: DFS utilisation reports for all published winters + demand outturn +
  day-ahead forecast archive downloaded, loading in pandas, manifest written.
- Stage 0 (gate within G1): the three named identification checks run on the real files —
  (i) per-event delivered-volume fields populated for all four winters (the 2022/23
  schema differs); (ii) the demand-noise floor for a typical event window computed before
  committing to RQ1's framing; (iii) GSP-level granularity confirmed to survive in the
  archive files. Honest verdict PASS / MARGINAL / BLOCKED / FAIL in STAGE0.md.
- G2 results-real: full event panel, counterfactual machinery, MDE arithmetic, RQ2
  forensics; QA audit; the abstract-carrying statistic named and attacked first.
- G3 draft: references verified, nearest-neighbour delta stated in the introduction.
- G4 .docx via the shared converter.
- G5 red-teamed + revised; then commentary and programme report updated.
