# UK-38. Did the Warnings Warn? Backtesting the ESRB's Residential Real Estate Warnings Against the 2022-2026 Distress Record

Candidate code W3A-6 (WAVE3-CREDIT-INTL.md, candidate 6; selected as UK-38 in WAVE3-INDEX.md) · Axis: climate/credit (wave-3 headline wave) · Status: GATE (G0/Stage-0) · Opened 2026-07-23
Tier 2 · Identification risk: low-moderate (validation/backtest, honest-null ready)
Countries: 25+ European (EEA + UK; the ESRB acts cover 18 unique countries, controls are the unwarned EEA rest)
Target ladder: Journal of Financial Stability -> Journal of Banking and Finance -> International Journal of Forecasting (indicator-horse-race variant).

## The gap

Between 2016 and 2022 the ESRB issued formal, dated, country-specific Warnings and
Recommendations on residential real estate vulnerabilities: eight warnings in 2016
(AT, BE, DK, FI, LU, NL, SE, UK), five warnings plus six recommendations in 2019
(warnings CZ, DE, FR, IS, NO; recommendations to the 2016 cohort BE, DK, FI, LU, NL,
SE), and five warnings plus two recommendations adopted December 2021 and published
February 2022 (warnings BG, HR, HU, LI, SK; recommendations AT, DE). This is a
complete, public, pre-shock supervisory ranking of European housing-credit risk,
issued immediately before the sharpest rate shock in the euro area's history. The
ESRB's own follow-up reports assess compliance (whether countries acted), not
outcomes (whether the risk assessment was right). Nobody has confronted the acts
with the realised 2022-2026 distress record. UK-8 proved the genre (backtest the
supervisor, honestly, with MDEs); this internationalises it across 25+ countries at
the exact moment the exercise is decidable.

## Research questions

- RQ1: Did warned/recommended countries show higher subsequent RRE credit distress
  (defaulted-share formation on residential exposures in the EBA transparency panel,
  EU-SILC arrears rates) than unwarned peers, conditional on experienced rate
  pass-through and house-price correction size?
- RQ2: Which of the scoreboard indicators underlying the assessments (overvaluation,
  household leverage, lending standards, fixation shares) carried the predictive
  content for realised distress, and which were noise?
- RQ3 (bounding, not identification): how far can a null be explained by the
  warnings working, that is macroprudential measures adopted post-warning
  (borrower-based measures, buffers, documented in the ESRB's own follow-up
  compliance reports), reported as bounds on a self-defeating-prophecy account,
  never as an identified effect?

## Lead datasets

- ESRB Warnings and Recommendations index pages (public legal acts, esrb.europa.eu),
  downloaded at this gate 2026-07-23; the full RRE register parsed with identifier,
  adoption date, publication date and country. VERIFIED on disk.
- EBA EU-wide Transparency Exercise full-database CSVs, six vintages TE2020-autumn
  through TE2025, already on disk from the UK-19 gate (referenced in place, not
  copied; about 746 MB under UK19-ifrs9-stage-discretion/data/raw/). Country-level
  RRE outcome established at this gate: IRB retail exposures secured by real estate
  property (exposure class 406), original exposure (item suffix 20505) and of-which
  defaulted (item suffix 20515), by counterparty country, bank-aggregated, quarterly
  2020-03 through 2025-06. VERIFIED on disk.
- Eurostat EU-SILC arrears on mortgage or rent payments (ilc_mdes06), country x
  year, 2003-2025, open API, no registration; downloaded at this gate. VERIFIED on
  disk. Second, independent outcome system.
- Eurostat house price index annual (prc_hpi_a, 2015=100), downloaded at this gate;
  the boom-selection confounder measure and the price-correction conditioner.
  VERIFIED on disk.
- G1 additions (named, open): ECB MFI lending rates (pass-through conditioner), BIS
  DSRs, ESRB risk scoreboard back-issues (indicator vintages as-of warning date; the
  hindsight-leakage check is a G1 obligation), UK MLAR arrears (on disk, UK outcome
  leg), ESRB follow-up compliance reports (RQ3 bounds).

## Nearest neighbours and the delta

1. UK-8 (in-programme, submission-ready): first backtest of a supervisory climate
   stress test against realised insolvencies. Delta: different instrument
   (macroprudential RRE assessments), international register, 25+ countries; the
   validation-protocol contribution transfers, the data does not overlap.
2. ESRB's own follow-up reports (2024): compliance assessments (whether countries
   acted), not outcome validation (whether the risk assessment was right). Delta:
   the outcome confrontation is the unwritten half.
3. Early-warning-model literature (ESRB/ECB working papers, Lang et al. lineage):
   builds models to predict crises; does not backtest the institution's issued
   warnings as decisions. Delta: the audit object is the official act, not a model.
   G3 caution (binding): the wave-3 scout scan was truncated and did not
   exhaustively rule out an academic ESRB-warning outcome backtest; the mandatory
   topic-and-data-source search must clear this before any first claim, and the
   UK-8/A11 lesson applies: narrow the claim to exactly what is true.

## The pre-specified attack on the abstract statistic

The abstract carries the warned-vs-unwarned distress differential (or rank
correlation) conditional on shock size. Attack first, before any defence:

- (i) The shock was not the same shock: pass-through architecture means identical
  policy moves delivered different household shocks; the differential must be
  computed conditional on experienced-rate change and house-price correction, and
  unconditional numbers are reported only as descriptives.
- (ii) Outcome-definition heterogeneity: NPL definitions are EBA-harmonised but
  forbearance conventions differ; the differential must survive substituting
  EU-SILC arrears for banking defaulted shares (two independent measurement systems
  agreeing is the robustness claim).
- (iii) The obvious confounder, named: warnings target credit-fuelled booms, so
  warned countries were selected on high house-price and credit growth; any raw
  warned-vs-unwarned contrast confounds the assessment's information with the
  selection rule. Matching strategy: compare within strata of pre-warning boom
  intensity (2015-2021 HPI growth, household credit growth), report the differential
  on the common-support subset, and present the selection gradient itself as a
  finding (the design compares realised distress against the risk ranking, not
  against a treated/control fiction; the framing must never drift causal).
- The policy-response confound is RQ3's explicit bound, stated in the abstract if
  binding: with about 30 countries this may be an honest-null-with-MDE paper, and
  that is an acceptable, publishable outcome.

## Guardrails (programme rules, all inherited)

- Public data only; direct open downloads; no account, no login, no wall bypass.
- Measurement/validation framing throughout; no causal claim is load-bearing;
  warned-country assignment is non-random by construction and stated as such.
- MDE reported for every null claim; exact small-sample rank inference (UK-2
  discipline) with about 30 countries.
- Scoreboard indicator vintages reconstructed as-of-warning-date (no hindsight
  leakage); vintage availability is a named G1 check.
- Instrument changes dated, never pooled silently: EBA sample recomposition across
  vintages (UK banks exit after TE2020A), CRR3 exposure-class relabelling in
  TE2025, SILC methodology (UK exits after 2018; survey-year timing stated).
- Coverage honesty: the EBA counterparty-country cell is the EBA-sample banks'
  aggregate, not the national banking system; per-country bank counts and exposure
  mass reported; thin cells (LI notably) flagged, not imputed.
- Every number from a deterministic, seeded Python pipeline in the shared venv;
  results/ and RESULTS.md the single source of truth; independent QA audit before
  manuscript numbers (G2).
- House style: 0 em dashes, British spelling, no emphasis; .docx via the shared
  converter; verified references; three-referee red team and revisions (G5).

## Stage gates

- G0 scaffold and Stage-0 identification gate (this workspace; code/00_stage0.py on
  real downloaded data; verdict in STAGE0.md and results/stage0.json). Named checks:
  (1) the full ESRB RRE acts register with country and date from the ESRB's own
  pages; (2) per warned country an open realised-distress series 2022-26 plus the
  same for unwarned controls; (3) the first-cut warned x deterioration contingency
  table with the boom-selection confounder named and a matching sketch; (4) power:
  the MDE for the warned/unwarned difference and whether an honest null is
  informative.
- G1 data-real: ECB/BIS conditioners, scoreboard vintage archive, UK MLAR leg,
  follow-up compliance measure dataset (RQ3), forbearance-adjacent robustness
  series; panel assembly 2014-2026.
- G2 results-real: pipeline plus QA audit; the abstract statistic (conditional
  differential or rank correlation) named and attacked first per the list above.
- G3 draft: references verified; the mandatory novelty re-scan (no academic ESRB
  RRE-warning outcome backtest) cleared by topic and data source.
- G4 .docx via the shared converter.
- G5 red-teamed (three referees) and revised. Then commentary and programme report
  updated.
