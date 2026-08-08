# UK-M3 — Regulator-aligned XAI evaluation battery (code)

*"Explainability the Supervisor Can Use: Operationalising Regulatory Expectations
for ML Credit Models."* Pillar P2 · Tier 3.

**The battery IS the contribution** — not another classifier. The model zoo exists
only to give the battery something to explain across model classes (SPEC.md
guardrail: *resist drifting into a model bake-off*). Every test maps to a cited
supervisory expectation in [`battery_spec.md`](battery_spec.md).

## What this is (and is not)
- **IS:** four pre-specified test families that operationalise EBA/REP/2023/28 +
  ECB Guide to Internal Models (July 2025) expectations into runnable numbers, on
  a scorecard → GBM → MLP zoo, demonstrated on UCI Taiwan.
- **IS NOT the Q1 empirical headline.** UCI Taiwan is a **single Apr–Sep 2005
  cross-section (30k rows)** — the *machinery demo*. The headline
  recourse-robustness-**under-temporal-retraining** result needs a real
  macro-regime boundary and is **GSE-gated** (Freddie Clarity / Fannie Data
  Dynamics, registration-walled). See [`BUILD-STATUS.md`](BUILD-STATUS.md) and
  `_shared-credit-data/docs/DATA-ACCESS.md`.

## Files
| File | Role |
|---|---|
| `models.py` | Taiwan model zoo: `scorecard` (logistic), `gbm` (xgboost), `mlp`, `gbm_monotone` (constrained). ECOA-protected columns (SEX/MARRIAGE/AGE) **dropped** from features; one shared standardised space; economic monotonicity priors declared in code. |
| `explainers.py` | ≥3 per-instance attribution methods — **SHAP** (Linear/Tree/Permutation per model), **gradient/linear** saliency, **occlusion** counterfactual attribution — plus a global permutation-importance cross-check; `topk_reasons` turns attributions into adverse-action reasons. |
| `battery.py` | The four pre-specified test families (T1–T4). Runs on Taiwan, prints every number, writes `battery_report.json` and `../figures/Figure_3_battery.png`. |
| `battery_spec.md` | Test → supervisory-sentence mapping (confirmed facts only; verbatim PDF pins flagged as a G3 TODO). |
| `battery_report.json` | Full machine-readable results of the last run. |

## The four tests (see `battery_spec.md` for the regulatory mapping)
- **T1 Cross-method disagreement** — rank-overlap@k, sign-agreement, Kendall-tau
  across SHAP/gradient/occlusion on the SAME rejected applicant.
- **T2 Stability under retraining** — top-k / full-ranking / global-ranking
  stability across `B` honest bootstrap retrains.
- **T3 Monotonicity consistency** — explanation-monotone-consistency (value↔
  attribution rank-corr vs prior) + method-independent model-response
  monotonicity.
- **T4 Recourse validity + robustness** — does a bounded actionable counterfactual
  flip the decision, and does it **still** flip after a retrain (bootstrap = real;
  covariate-shift = labelled STUB for the GSE temporal arm). **This last axis is
  the paper's wedge** (carried here across a real dated boundary, which the
  nearest competitors do not do).

## Run it
```bash
cd UKM3-xai-battery/code
"/…/_shared-credit-data/.venv/bin/python" models.py      # zoo sanity (AUCs, thresholds)
"/…/_shared-credit-data/.venv/bin/python" explainers.py  # top-3 reasons, 3 methods
"/…/_shared-credit-data/.venv/bin/python" battery.py     # full battery (~2.5–3 min)
```
Uses the shared venv and imports the shared credit-data library via `sys.path`
(`_shared-credit-data/code`). Everything is seeded (`SEED=0`); no global RNG.

## Machinery-demo numbers (UCI Taiwan — NOT the paper's empirical headline)
| Model | Test AUC | T1 overlap@3 | T2 rank-stab@3 | T3 model-mono | T4 validity | T4 robust (retrain / shift-STUB) |
|---|---:|---:|---:|---:|---:|---:|
| scorecard | 0.731 | **0.810** | 0.784 | 0.923 | 1.000 | 1.000 / 1.000 |
| gbm | 0.782 | 0.587 | 0.684 | 0.840 | 0.990 | 0.926 / 0.927 |
| mlp | 0.768 | 0.515 | **0.536** | **0.699** | 0.943 | **0.732** / 0.886 |
| gbm_monotone | 0.780 | 0.530 | 0.699 | **1.000** | 0.990 | 0.954 / 0.962 |

Reading (RQ-aligned): the linear scorecard's methods largely **agree** (overlap
0.81; SHAP≈gradient with sign-agreement 1.00 — a built-in machinery check),
whereas the ML models **disagree substantially** (0.51–0.59). The
monotone-constrained GBM passes monotonicity **perfectly (1.000)** and has the
**best recourse robustness**, at **essentially no accuracy cost** (0.780 vs 0.782
AUC). The **MLP fails most axes** and ~27% of its promised recourse breaks under a
bootstrap retrain — this exercises the battery's wedge *axis* (recourse
robustness under retraining) on demo data; the paper's actual wedge number,
robustness across a real GFC/COVID/rate-shock boundary, is GSE-gated and not
produced here.
