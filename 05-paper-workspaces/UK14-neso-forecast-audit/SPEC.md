# UK-14 — Auditing the System Operator: The Accuracy, Drift, and Economic Cost of NESO's Published Day-Ahead Forecasts, 2018-2026

**Candidate code E3 (next-wave energy scan, 2026-07-20) · Pillar P1 (energy) · domain: forecasting**
**Tier 1 · identification risk: low (forecast evaluation, measurement-first)**
**Status: SCAFFOLD (G0) · Opened 2026-07-20**
**Target ladder: International Journal of Forecasting -> Applied Energy -> Wind Energy (or Solar Energy for a solar-led variant).**

## The gap
NESO publishes its own historic day-ahead wind forecasts (2018 to present, national and
BMU level), historic day-ahead demand forecasts, and embedded wind/solar forecasts as
open datasets, an audit trail almost no system operator provides, yet no independent
academic evaluation of this operational record exists. The one GB academic treatment
(Utilities Policy 2020, "Accuracy of wind energy forecasts in Great Britain and prospects
for improvement") predates the offshore build-out, the storm cluster of 2021-24, the
solar surge, and the archive itself at scale. Forecast-evaluation papers with proper
scoring, formal comparison tests and an economic translation are IJF's bread and butter;
an audit of the actual operator's record on fully open data is a clean, reproducible
instance the literature lacks.

## Research questions
- RQ1: What are the error characteristics (bias, MAE/RMSE by horizon, tail behaviour
  during named storms and high-ramp events) of NESO's day-ahead wind, embedded solar,
  and demand forecasts, 2018-2026, and have they improved as the fleet grew (skill drift)?
- RQ2: Can simple open-data benchmarks (persistence-augmented statistical models,
  off-the-shelf gradient boosting on public weather data) match or beat the published
  operational forecasts out of sample, and where (Diebold-Mariano, conditional on regime)?
- RQ3: What did forecast error cost, translating errors into imbalance-price exposure
  and balancing actions (Elexon system prices, NIV), and how is that cost distributed
  across calm vs storm regimes?

## Lead datasets (verified open 2026-07-20)
- NESO Historic Day Ahead Wind Forecasts: all forecasts 2018 to present, national + BMU,
  open CSV/API on the NESO Data Portal. Open download.
- NESO Historic Day Ahead Demand Forecasts; Embedded Wind and Solar Forecasts: same
  portal, open.
- Outturns: Elexon B1610 per-BMU metered volumes, FUELINST/fuel-mix, system prices and
  NIV (open Insights Solution API); PV_Live (Sheffield Solar) for embedded solar outturn,
  open API.

## Nearest neighbours and the delta
1. Utilities Policy (2020), "Accuracy of wind energy forecasts in Great Britain and
   prospects for improvement": closest GB antecedent; pre-archive, national-only, no
   economic translation.
2. Published evaluations of ENTSO-E transparency-platform renewable forecasts (several,
   2019-2024, EU-focused): same genre, different operator, no BMU resolution.
3. Turing Institute / Smith Institute collaborations with ESO on forecast improvement
   (grey): internal, not independent audits.

Delta: first independent, full-archive, unit-level audit of a major SO's published
operational forecasts; adds skill-drift-through-time and storm-regime diagnostics; adds
the imbalance-cost translation; ships a fully open pipeline (the reproducibility moat).

## Method sketch (measurement-first)
Standard rigorous forecast evaluation: proper scores, Diebold-Mariano and
Giacomini-White tests with regime conditioning, Murphy-diagram decompositions, model
confidence set over benchmark families; storm-episode case panel (Arwen, Eunice, Babet,
Henk, Eowyn); curtailment-aware outturn handling for wind (BOALF-flagged curtailed
periods treated explicitly, reusing Elexon infrastructure); economic loss via ex-post
imbalance prices. All measurement; no causal claims. The "can the public beat the
operator" framing is a benchmark exercise, reported with honest multiple-testing control.

## Guardrails (programme rules, all inherited)
- Public data only; open direct downloads; no accounts, no walls. Registration-walled
  sources are documented as user-side blockers.
- Measurement-first: no causal claims; every headline is a measured quantity with an
  uncertainty statement.
- MDE arithmetic for any null result (programme lesson 3(f)): if a difference or effect
  is reported as absent, the design's detection floor is quantified and printed.
- Class-conditional metrics on rare events where relevant: storm-period and high-ramp
  errors are reported conditionally, never averaged away into all-period aggregates;
  tail behaviour is a first-class result, not a robustness footnote.
- Curtailment honesty: wind outturn during BOALF-flagged curtailed periods is treated
  explicitly; forecast error is never scored against a curtailed outturn as if the
  curtailment were forecast error.
- Multiple-testing control across the benchmark-family comparisons (MCS machinery).
- Every number from a deterministic, seeded Python pipeline (shared venv); RESULTS.md is
  the single source of truth; independent QA audit before manuscript numbers.
- House style: 0 em dashes, British spelling, no bold or italic emphasis in docs,
  verified references, three-referee red team before submission.

## Stage gates
- G0 scaffold: this file, workspace tree, DATA-MANIFEST.md started.
- G1 data-real: lead archives downloaded and load in pandas; Stage-0 identification
  checks run against the real data with printed numbers (STAGE0.md verdict).
  Named Stage-0 checks (from the candidate section):
  (i) confirm the wind-forecast archive's BMU coverage and vintage consistency
      (schema changes across 2018-2026);
  (ii) confirm demand-forecast archive granularity (settlement-period vs cardinal
      points);
  (iii) verify PV_Live back-history alignment with NESO embedded-solar definitions.
- G2 results-real: full evaluation pipeline + QA audit; the abstract-carrying statistic
  named and attacked first.
- G3 draft: manuscript with verified references and the nearest-neighbour delta stated.
- G4 .docx via the shared converter.
- G5 red-teamed + revised; then commentary and programme report updated.
