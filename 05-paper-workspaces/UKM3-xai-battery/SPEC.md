# UK-M3 — A Regulator-Aligned Evaluation Battery for Explainable Credit Models

**Pillar P2 · Tier 3 · Status: SCAFFOLD (G0)**

**Working title:** *"Explainability the Supervisor Can Use: Operationalising Regulatory Expectations for ML Credit Models"*

## The gap
SHAP-*application* papers are dead. Explanation *evaluation* is open: almost no work tests
explanations against criteria supervisors actually articulate (EBA ML-IRB follow-up 2023;
ECB Guide to Internal Models 2025 revision) — stability, cross-method disagreement,
plausibility against economic priors, recourse robustness under retraining. The XAI
"disagreement problem" is documented generically but not for **adverse-action reasons** in
credit, which is where US ECOA/Reg-B actually bites.

## Research questions
- RQ1: How often do standard XAI methods (SHAP, LIME, integrated gradients, permutation)
  disagree on the top adverse-action reasons for the SAME rejected applicant, and what
  drives the disagreement?
- RQ2: Which model classes pass a supervisory-aligned battery (stability under
  resampling/retraining, monotonicity consistency, recourse validity over time) at what
  accuracy cost?
- RQ3: Can the battery be standardized as an open audit protocol?

## Method
- Codify EBA/ECB/FCA-PRA criteria into quantitative tests (the battery IS the contribution).
- Apply to a model zoo (scorecard → GBM → neural) on GSE loan-performance data; reuse M2's
  regime splits for the temporal/retraining-shift experiments.
- Release the audit suite as an installable package.

## Guardrails
- The contribution is the *evaluation battery*, not another classifier — resist drifting
  into a model bake-off. Every test must map to a cited supervisory sentence.
- Disagreement metrics must be pre-specified (rank-overlap@k, sign-agreement) before seeing
  results, or the "how often do they disagree" number is p-hackable.

## Data
Reuses M2's GSE splits + optional HMDA linkage for the adverse-action/fairness angle (HMDA
is direct-download, no registration — confirm in DATA-ACCESS.md). Least data-blocked on the
machinery, but the headline temporal-stability results need the GSE base.

**Targets:** EJOR → Decision Support Systems → International Journal of Forecasting.
