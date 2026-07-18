# UK-M1 — Conformal Prediction for Credit Risk Under Regime Shift

**Pillar P2 · Tier 1 · methods backbone (reused by M2, M3) · Status: SCAFFOLD (G0)**

**Working title (catchy-but-truthful, to be finalised):** *"Coverage Is Not Discrimination: Distribution-Free Default Prediction When the Macro Regime Moves"*

## The gap (confirm still open, mid-2026)
Conformal prediction (CP) is mature in ML but near-virgin in credit risk; the two
literatures barely intersect. Credit papers report AUC/Gini, never *coverage*. Loan
panels violate exchangeability exactly when guarantees matter most — macro shocks.
Regulators (SR 11-7, ECB model-risk guidance) increasingly demand uncertainty
statements. **The honest, publishable core is a negative-then-repair result:** standard
split CP loses coverage across regime boundaries, and weighted/adaptive CP partially
restores it at a quantifiable efficiency cost.

## Research questions
- RQ1: Do standard conformal PD sets hold their nominal coverage across the GFC, COVID,
  and 2022–24 rate-shock regimes in GSE data — and precisely where and by how much do
  they fail?
- RQ2: Can macro-regime-weighted / adaptive CP (Mondrian, weighted-CP under covariate
  shift, ACI) restore finite-sample coverage, and at what set-size (efficiency) cost?
- RQ3: Does group-conditional (Mondrian) coverage deliver a workable *equal-reliability*
  fairness guarantee across borrower groups (HMDA-linked where possible)?

## Method (design is data-agnostic; runs the moment GSE data lands)
- Discrete-time survival / annual default framing on GSE loan performance 1999–2025.
- Time-ordered splits at regime boundaries; proper-train / calibration / test with NO
  leakage across the boundary (this is the whole point — do not shuffle).
- CP variants: split-CP (baseline), Mondrian/group-CP, weighted-CP (Tibshirani et al.
  covariate-shift weighting), adaptive CI (Gibbs & Candès ACI), conformalised survival
  for lifetime-PD bands (IFRS-9 framing).
- Evaluation: marginal + regime-conditional coverage, set size, capital-impact
  translation. Coverage is the headline metric, not AUC.

## Guardrails (session learnings — see ../ADJUDICATIONS.md, ../PAPER-PROTOCOL.md)
- Name the abstract-carrying statistic up front (regime-conditional coverage gap) and
  attack it against the two most obvious confounds (label-timing / delayed defaults;
  origination-mix shift vs. true covariate shift) BEFORE writing prose.
- No shuffled CV anywhere near a regime claim. Any accidental exchangeability = the paper.
- Nearest-neighbour search mandatory at G3: has anyone done CP-on-GSE-across-crises? If a
  close prior exists, reposition honestly.

## Data
See ../_shared-credit-data/docs/DATA-ACCESS.md — primary base Freddie Mac / Fannie Mae
Single-Family Loan Performance 1999–2025. Requires user registration (see blocker doc).
UCI/static sets are NOT adequate (no regime structure) — prototyping only.

**Targets:** EJOR → International Journal of Forecasting → Decision Support Systems.
