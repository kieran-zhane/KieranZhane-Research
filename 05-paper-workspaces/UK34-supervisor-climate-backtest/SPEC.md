# UK-34 — Five Supervisors, One Verdict? First Comparative Backtest of Supervisory Climate Exercises

**Programme ID:** UK-34 (wave 3 selection of GC-1, WAVE3-CLIMATE-GLOBAL.md)
**Axis:** climate finance / supervision. **Tier 1 flagship.** **Identification risk:** low-moderate (measurement/validation design, no causal claim).
**Countries:** UK, euro area, US, Canada, Australia.
**Prepared:** 2026-07-23.

## Working title

"Five Supervisors, One Verdict? Backtesting the First Generation of Supervisory Climate Exercises Against Realised Credit Outcomes"

## The gap

Between 2021 and 2023 five major supervisors ran their first climate exercises: the Bank of England (CBES), the ECB (2022 SSM climate risk stress test), the Federal Reserve (2023 pilot Climate Scenario Analysis), the Bank of Canada with OSFI (2021-22 pilot), and APRA (Climate Vulnerability Assessment). Several published near-term projections whose windows have now elapsed. No supervisor and no academic has confronted this first generation of exercises with realised outcomes, and nobody has done it comparatively. The paper delivers the first cross-jurisdiction validation verdict, with a three-way verdict protocol (informative / uninformative / not-activated) that future exercises can be scored against.

## Research questions

- RQ1: For each exercise that published near-term sectoral credit projections (loss rates, PD shifts, or sector risk rankings), do realised sectoral credit outcomes 2022-2026 (insolvency rates, NPL/stage-3 formation, rating-implied default rates) match the projected ordering or magnitudes, under pre-registered baseline conventions?
- RQ2: Where an exercise cannot be scored, because the published output is aggregate-only or qualitative, or because the realised shock does not resemble the scenario shock, what exactly blocks validation, and is the blockage a publication choice or a design property? The "not-activated" verdict distinguishes wrong from never tested.
- RQ3: Does information content, where measurable, covary with exercise design (bottom-up versus top-down; sector granularity; scenario vintage; disclosure of numeric outputs)? Structured comparison at n of at most 5, reported descriptively, never as inference.
- RQ4: What minimum publication standard would make the next generation of exercises backtestable, derived from what blocked RQ1/RQ2, addressed to the NGFS/FSB redesign window.

## Lead datasets

Exercise reports (all public PDFs, on disk under data/raw/ with MANIFEST.md):
- BoE CBES results (May 2022) — leg owned by UK-8; imported, not recomputed.
- ECB 2022 climate risk stress test report (July 2022), 104 banks, 41 in bottom-up Module 3, includes a 3-year short-term disorderly-transition scenario now fully elapsed.
- Federal Reserve pilot CSA summary (May 2024), 6 BHCs, aggregate and largely qualitative.
- Bank of Canada / OSFI pilot final report (January 2022) and companion technical report.
- APRA Climate Vulnerability Assessment results information paper (November 2022), 5 banks.

Realisation registers (all open):
- Eurostat quarterly bankruptcy declarations by NACE (sts_rb_q).
- EBA transparency exercise NPL / stage allocation by counterparty NACE sector 2022-2025 (UK-19/CR-4 machinery, used purely as outcomes).
- ESMA CEREP default and transition statistics.
- UK Insolvency Service record-level insolvencies by SIC (already built in UK-8).
- Canada OSB insolvency statistics by NAICS; US FFIEC call-report aggregates (FFIEC CDR bulk, open); ASIC insolvency statistics by industry; APRA quarterly ADI statistics.

## Nearest neighbours and delta

1. UK-8 (this programme) — the only existing backtest of any supervisory climate exercise, single jurisdiction. Delta: generalisation to five jurisdictions plus the comparative layer and the three-way verdict protocol; UK-8 is a component, not a competitor.
2. NGFS "Not too late" (September 2022) — scenario paths versus the 2022 energy crisis; no credit-loss confrontation, no exercise scoring. Same reference against which UK-8's novelty was narrowed (A11); narrowing inherited verbatim.
3. Acharya, Berner, Engle et al., "Climate Stress Testing" (Annu. Rev. Fin. Econ. 2023) — conceptual critique, no ex-post validation. Delta: this paper computes the validation the critique calls for.
4. Programme proposal #6 (bench) — researcher-constructed NGFS mapping to 2022-23 outcomes. Delta: UK-34 scores the supervisors' own published institutional projections.

A dedicated G3 topic-and-data-source sweep ("ex-post evaluation climate stress test", "climate scenario realised outcomes", per-exercise citation chasing) is mandatory before any first claim ships; the wave-3 in-session scan found no incumbent but was interrupted.

## The pre-specified attack (from the scout file, binding at G2)

The abstract-carrying statistic is the cross-exercise verdict. The two obvious confounds are attacked before any construction defence:

(i) Baseline-convention sensitivity. UK-8's own headline flipped under its fourth baseline convention (sector pre-trend and rate counterfactuals). The full lattice of defensible baselines (raw levels, pre-trend counterfactuals per sector, cross-sector demeaning, counts versus rates) is enumerated and pre-registered per jurisdiction before any correlation is computed, and the verdict must be stated at the level of the convention lattice, not a preferred cell.

(ii) The activation confound. Realisations 2022-24 were driven by an energy-price and rate shock, which resembles a disorderly transition in some channels (fossil input costs) and not others (no carbon-price jump). A pre-specified scenario-resemblance test (realised paths of the exercise's own scenario variables versus the scenario's assumed paths) gates every leg: a leg whose scenario was not activated receives "not-activated", never "wrong". The gate is the paper's central epistemic contribution and its main defence.

## Guardrails

- Public data only; no accounts, no walls bypassed; registration walls documented as user-side blockers.
- MDE reported beside every null (small sector counts make this binding: minimum detectable rank correlation at n = number of comparable sectors).
- Class-conditional evaluation where outcomes are rare.
- Chart digitisation only with perturbation-safety certificates (UK-8 machinery, including the Monte Carlo perturbation check).
- Administrative field-history checks before any register state is read across time.
- Measurement/validation altitude throughout; no causal claims; RQ3 is descriptive at n of at most 5.
- Least-favourable-cut abstract; the verdict is stated on the convention lattice.
- House style: 0 em dashes, British spelling, no emphasis in docs.

## Stage gates

- G0 (this gate): named identification checks on real downloaded data. (1) Per exercise, record the finest published granularity and scenario horizon end-dates from the public reports on disk. (2) Count scoreable legs: a leg is scoreable if its published projections can be confronted with an open realised-outcome register at matching granularity and the projection horizon has elapsed; the paper needs at least 3. (3) A projections-versus-realisations feasibility table per leg with exact join keys. Verdict PASS only if at least 3 legs are scoreable.
- G1: enumerate exact realisation tables and vintages; sector concordances (NACE/NAICS/ANZSIC/SIC to exercise sectors) pre-registered; digitisation of chart-only objects with certificates.
- G2: headline computed then attacked with the two pre-specified confounds; results-real discipline (every number from a command on downloaded data).
- G3: mandatory novelty re-sweep (ex-post exercise evaluations; per-exercise citation chase) before any first-mover claim is drafted.
- G4: manuscript to programme standard; verified references; MDE and lattice reporting wired in.
- G5: red team; least-favourable abstract check; docx build.

## Target ladder

Nature Climate Change (only if at least 3 legs quantitatively scoreable and the verdict clean and general) → Journal of Financial Stability → Climate Policy.

## Honest risk (from the scout file)

Only two legs may be quantitatively scoreable (CBES via UK-8, ECB), making "five supervisors" a framing risk; the comparative layer is descriptive at n of at most 5; the activation gate could classify every leg as not-activated, in which case the finding is "the first generation has not been tested by events and cannot be tested from what was published", publishable in Climate Policy but not Nature Climate Change; the G3 sweep is outstanding.
