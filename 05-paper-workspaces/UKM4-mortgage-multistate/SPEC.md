# UK-M4 — Mortgage Risk Under Regime Change: Dynamic Competing-Risk Learning, Spatial Dependence, and Out-of-Time Calibration

**Pillar P2 · methods-led · Status: SCAFFOLD (G0) · Added 2026-07-20 (user goal)**
**Target ladder: International Journal of Forecasting → EJOR.**
**Portfolio status: ninth constituent paper of the PhD-by-publication (user decision); on
completion the critical commentary and programme report are updated to include it.**

## Contributions (as proposed by the user, scoped honestly)
1. A leakage-free multistate mortgage-performance dataset (build recipe, licence-compliant:
   no SFLLD rows redistributed).
2. Joint prediction of prepayment, delinquency, cure, modification and foreclosure
   (competing risks / multistate transitions), not a single binary default label.
3. A spatial-temporal survival model compared with econometric and deep-learning
   benchmarks. SCOPE: SFLLD geography is state / MSA / 3-digit-ZIP, so "spatial" means
   REGIONAL dependence (MSA/state frailty or clustering, Moran's I on residuals), never
   property-level. The comparison is a CALIBRATION test, not a bake-off (M3 guardrail).
4. Evaluation across the financial crisis, COVID-19 and the rate-hiking regime
   (the programme's vintage-regime taxonomy; COVID forbearance is now REPRESENTABLE
   as a state pathway rather than a caveat — a key wedge).
5. Portfolio-level loss and calibration analysis (uses the performance file's loss fields;
   out-of-time, transition-specific calibration is the headline lens).
6. Reproducible code, model cards and sensitivity tests (SEED=0, deterministic,
   versioned recipe like UK-M2).

## Why this paper (the portfolio's own limitations demand it)
- UK-M2 limitation five: the fixed-horizon binary label treats prepaid loans as survivors
  and prepayment speeds are not regime-invariant; "a competing-risks or survival label
  would separate prepayment from default and is left to a later version." UK-M4 is that
  version.
- UK-M1's conformalised lifetime-PD band inherits the imbalance pathology (open problem);
  the multistate hazard framework re-attacks it.
- The COVID forbearance confound (caveated in every M1/M2 COVID number) becomes measurable
  structure: forbearance/modification is a transition, not a label defect.

## Novelty verdict (gate run 2026-07-20 — see NOVELTY-GATE.md; verdict NARROWING)
The delta is the CONJUNCTION, never a single axis: full-exit multistate panel (incl.
modification/forbearance as a real state) x three model families x transition-specific
calibration audited REGIME-BY-REGIME incl. the 2022-24 rate shock (every neighbour's
window ends by 2022; ours runs to 2025Q3) x portfolio loss x a released panel recipe.
Spatial is DEMOTED to a controlled component (Kündig & Sigrist, EJOR 2026, own the
spatial-ML-loss axis). No "first multistate/ML/calibration on Freddie" claims (each
taken: Bocchio 2023 / Blumenstock 2022, Kündig-Sigrist 2026 / Medina-Olivares 2026).
The calibration lens = the multistate generalisation of the programme's class-conditional
coverage claim, using named biostat CR-calibration machinery (Austin 2022; Alberge 2026).

## Headline research questions
- RQ1: How well do competing-risk transition probabilities calibrated in a calm regime
  hold OUT-OF-TIME across the GFC, COVID and rate-shock regimes, transition by transition
  (prepay, delinquency, cure, modification, foreclosure)? Where does calibration break,
  and is the break transition-specific (the multistate analogue of class-conditional
  coverage)?
- RQ2: Does modelling prepayment jointly with default correct the cross-regime
  comparability defect UK-M2 documented (prepay-censoring bias in fixed-horizon labels)?
- RQ3: Does regional (MSA/state) dependence carry incremental predictive/calibration
  signal out-of-time, beyond loan-level covariates?
- RQ4: What do transition-calibration failures imply for portfolio-level loss under each
  regime (loss fields, realised vs predicted)?

## Guardrails (programme rules, all inherited)
- Public data only (Freddie SFLLD on disk; licence: never redistribute rows; ship recipes).
- Every number from a deterministic, seeded Python pipeline; RESULTS.md is the single
  source of truth; independent QA audit before manuscript numbers (G2).
- Novelty gate BEFORE pipeline (competing-risks mortgage literature is mature: Deng,
  Quigley and Van Order 2000 is canonical; ML survival exists; the delta must be explicit).
- Stage-0 feasibility BEFORE pipeline: confirm all five states are observable in countable
  quantity per regime in the monthly performance files on disk.
- No shuffled CV across regime boundaries; strict out-of-time design; leakage audit
  (post-origination information never enters origination-time features).
- House style: .docx via the shared converter, native OMML, 0 em dashes, British spelling,
  verified references (verified.csv), three-referee red team + revisions (G5).

## Stage gates
G0 scaffold (this file) -> G1 data-real (transition counts per regime verified on disk) ->
G2 results-real (pipeline + QA audit; the abstract-carrying statistic named and attacked
first) -> G3 draft (references verified, nearest-neighbour delta stated) -> G4 .docx ->
G5 red-teamed + revised. Then: commentary + programme report updated (ninth paper).
