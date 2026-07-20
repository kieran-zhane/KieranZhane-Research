# UK-19. Same Shock, Different Stages: Provisioning Discretion and the Information Content of IFRS 9 Staging in Europe's Public Bank Data

Candidate code CR-4 (NEXT-WAVE-CREDIT.md) · Pillar: credit risk, bank provisioning and model risk · Status: GATE (G0/Stage-0) · Opened 2026-07-20
Tier 1-2 · Identification risk: moderate
Target ladder: Journal of Financial Stability -> Journal of Banking and Finance -> Journal of Financial Intermediation. Accounting-frame stretch variant: Journal of Accounting and Economics (where the nearest neighbour landed; a stretch target, not the plan).

## The gap

The credible IFRS 9 staging evidence (Behn and Couaillier and successors) runs on AnaCredit,
supervisory loan-level data unavailable to outside researchers and on the programme's excluded
list. The EBA EU-wide transparency exercises publish bank-by-bank IFRS 9 exposures by stage
(stage 1/2/3 splits) by country of counterparty and portfolio, at semi-annual to quarterly
reference dates, for roughly 120 banks, as clean CSVs with data dictionaries. This public panel
spans COVID (2020), the rate shock (2022-24) and the 2023 banking stress, and no published
academic paper has used it for the staging-discretion question. Two banks holding the same
country-sector portfolio can report very different stage-2 shares; whether that dispersion is
information (earlier recognition) or discretion (capital management), and whether stage-2
inflows predict subsequent stage-3/NPL migration bank by bank, is open on public data. The
regulatory hook is live: procyclicality of ECL and the Basel output-floor interaction are on
the EBA/BCBS agenda through 2027. A further timing fact raises the stakes: the EBA
transparency exercise series ends with the 2025 exercise (disclosure moves to the Pillar 3
Data Hub), so the 2016-2025 panel is now a closed, complete object of study.

## Research questions

- RQ1: How dispersed is stage-2 classification conditional on portfolio composition,
  and is dispersion stable within banks over time (a staging style fixed effect)?
  Stage-0 correction: conditioning runs on portfolio-mix controls (exposure-class,
  country and NACE mixes) plus the TE2025 within-exposure-class cross-section, because
  no country x stage split exists in the data (STAGE0.md check C).
- RQ2: Does a bank's stage-2 inflow predict its own subsequent stage-3/NPL formation
  6-24 months ahead (is staging informative), and does predictive content vary with
  capital headroom (the discretion test on public data)?
- RQ3: Did staging behave asymmetrically across regimes: COVID (overlays, payment
  holidays), the 2022-24 rate shock, and the 2023 stress; did banks that staged earlier
  suffer smaller subsequent loss surprises?
- RQ4: What does the dispersion imply for supervisory comparability: how much of the
  cross-bank coverage-ratio variation is portfolio vs style (a variance decomposition
  supervisors can act on)?

## Lead datasets (all open, no registration; verified live 2026-07-20)

- EBA EU-wide Transparency Exercise, full-database CSVs (four-file structure: tr_cre,
  tr_mrk, tr_sov, tr_oth, with SDD data dictionary and TR_Metadata), eba.europa.eu.
  Downloaded at gate: exercises 2020 autumn, 2021, 2022, 2023, 2024, 2025, giving
  reference dates 2020-03 through 2025-06; predecessor exercises back to 2016 (and
  2011-2015 before that) remain available for G1 backfill. Where the stage split lives
  (established at Stage-0): the core bank x quarter stage 1/2/3 panel (gross carrying
  amount and impairment, loans at amortised cost) is in tr_oth's financial-assets
  template in every vintage; tr_cre's NPE template adds NP-of-which-stage-3 by exposure
  class in every vintage and the full stage split by exposure class in TE2025 only; no
  counterparty-country x stage split exists in any vintage (see STAGE0.md check C).
  Capital (CET1, headroom) is in tr_oth.
- EBA stress-test datasets (2018/2021/2023/2025, open) for capital-headroom covariates
  where the transparency capital templates need supplementing.
- EBA IFRS 9 monitoring reports (2021, 2023) for institutional benchmarks.
- UK note: UK banks drop out of EBA exercises post-Brexit. The 2020 autumn exercise is
  the last with UK banks (verified at this gate: 6 UK banks at reference dates 2020-03
  and 2020-06). The UK arm runs on BoE ACS/FSR aggregates and UK banks' Pillar 3
  reports as a comparison layer, not the core panel.

## Nearest neighbours and the delta

1. Behn and Couaillier, Same same but different: credit risk provisioning under IFRS 9
   (ECB WP 2841; published as Weak capital, weak provisions, Journal of Accounting and
   Economics 81, 2026). Heterogeneity and capital-management motives on AnaCredit
   loan-level data. Delta: their data is supervisory-only and euro-area loan-level; this
   paper is the reproducible public-data counterpart, extends past COVID into the rate
   shock and the 2023 stress, and adds the predictive-content test (staging to future
   NPL) they do not run.
2. EBA IFRS 9 monitoring reports (2021, 2023). Official descriptive monitoring, no panel
   econometrics, no prediction. Delta: research design on the same underlying reporting
   universe.
3. Stress-test-based IFRS 9 work (e.g. Kund and Rugilo, JBF) on transition impacts in
   EBA stress data. Delta: transparency actuals, not stress projections; staging
   dynamics, not capital impact.

## Method sketch

Assemble the bank x reference-date stage panel from the transparency financial-assets
template (with the exposure-class NPE axis and, for TE2025, the within-class stage
cross-section); fixed-effects variance decomposition of
stage-2 shares (portfolio mix vs bank style); dynamic panel of stage-3 formation on
lagged stage-2 inflows interacted with capital headroom; regime-split analysis using the
CreditShift taxonomy transplanted to bank-level data; class-conditional discipline
(stage-3 events are the minority class; evaluate prediction on them). The
abstract-carrying statistic (the style share of variance) gets the G2 confound attack
first: mechanical denominators and portfolio-mix shifts.

## Guardrails (programme rules, all inherited)

- Public data only; direct open downloads; no account, no login, no wall bypass.
- Measurement-first framing: the panel, the dispersion decomposition and the predictive
  audit are the product; no structural causal claim is load-bearing.
- MDE reported for every null claim.
- Class-conditional metrics on rare events: stage-3 formation is the minority outcome;
  headline evaluation is on the event class, never accuracy-flattered marginals.
- Confound attack before the abstract statistic is trusted: mechanical denominator
  effects (exposure growth), portfolio-mix shifts within cells, template redefinitions
  across exercises (dictionary-audited at G1).
- Every number from a deterministic, seeded Python pipeline in the shared venv;
  RESULTS.md is the single source of truth; independent QA audit before manuscript
  numbers (G2).
- House style: 0 em dashes, British spelling, no bold or italic emphasis; .docx via the
  shared converter; verified references; three-referee red team and revisions (G5).

## Stage gates

- G0 scaffold and Stage-0 identification gate (this workspace; code/00_stage0.py run on
  the real downloaded data; verdict in STAGE0.md and results/stage0.json).
- G1 data-real: full vintage backfill to 2016 (and the UK 2016-2020 arm), dictionary
  audit of stage-item definitions across exercises, panel assembly with LEI-keyed
  linkage, portfolio-cell harmonisation, event-count table per regime.
- G2 results-real: pipeline plus QA audit; the abstract-carrying statistic (style share
  of stage-2 variance) named and attacked first (denominators, mix shifts, redefinitions).
- G3 draft: references verified, nearest-neighbour delta stated in the introduction.
- G4 .docx via the shared converter.
- G5 red-teamed (three referees) and revised. Then commentary and programme report
  updated.
