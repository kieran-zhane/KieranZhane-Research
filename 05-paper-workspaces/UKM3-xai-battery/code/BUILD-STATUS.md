# UK-M3 BUILD-STATUS

Run date: 2026-07-18 · env: macOS/arm64, Python 3.13, shared venv
`_shared-credit-data/.venv` · deps present: numpy 2.4.6, pandas 3.0.3, scikit-learn
1.9.0, scipy 1.18.0, **xgboost 3.3.0**, lightgbm 4.6.0, **shap 0.52.0**,
matplotlib 3.11.0, xlrd 2.0.2.

The one-line honest read: **the battery is fully built and ran end-to-end on UCI
Taiwan; that is the MACHINERY DEMO, not the Q1 empirical headline. The temporal /
regime-retraining arm — where the paper's wedge (recourse robustness under
retraining) becomes a publishable claim — is GSE-gated and is currently stubbed
by a labelled within-Taiwan covariate shift.**

---

## REAL NOW (built, ran, numbers are the code's actual output)

| Component | Status | Evidence |
|---|---|---|
| Model zoo (scorecard / gbm / mlp / gbm_monotone) on Taiwan, protected cols dropped | ✅ ran | `models.py`; test AUC 0.731 / 0.782 / 0.768 / 0.780 |
| ≥3 attribution methods → per-instance top-k adverse-action reasons | ✅ ran | `explainers.py` (SHAP, gradient/linear, occlusion + global permutation) |
| T1 cross-method disagreement (overlap@k, sign-agree, Kendall-tau) | ✅ ran | overlap@3: scorecard 0.810 → mlp 0.515 |
| T2 stability under **bootstrap** retrain (estimation variance) | ✅ ran | rank-stab@3: scorecard 0.784 → mlp 0.536 |
| T3 monotonicity (explanation-consistency + model-response) | ✅ ran | gbm_monotone = 1.000/1.000 (positive control fires) |
| T4 recourse validity + robustness under **bootstrap** retrain | ✅ ran | validity ≥0.94 all models; robustness mlp 0.732 |
| Pre-specification of every metric before results | ✅ | constants + metric fns defined at top of `battery.py` |
| Machine-readable results + figure | ✅ | `battery_report.json`, `../figures/Figure_3_battery.png` |
| Protected-attribute exclusion (ECOA/Reg-B: SEX, MARRIAGE, AGE) | ✅ | dropped from model features; kept in `meta` for group slices |

Built-in validations that fire (evidence the machinery is correct, not just
green):
- **Linear identity check:** on the logistic scorecard, SHAP ≈ gradient
  (coef·x): overlap@3 = 0.943, sign-agreement = **1.000**, Kendall-tau = 0.912.
- **Monotone positive control:** the xgboost-constrained `gbm_monotone` scores
  **exactly 1.000** on both T3 sub-tests; the unconstrained `gbm` scores 0.840 —
  so T3 detects enforced monotonicity and the difference is not noise.
- **Recourse degrades sensibly with model flexibility:** robustness falls
  scorecard (1.00) → gbm (0.93) → mlp (0.73), matching intuition that flexible
  boundaries make promised recourse fragile.

---

## GSE-GATED (implemented as interface; run only as a labelled STUB)

| Component | Status | What unblocks it |
|---|---|---|
| **Recourse robustness under a real TEMPORAL / macro-regime retrain** (the wedge's headline number) | ⛔ stubbed | Freddie Clarity SFLLD and/or Fannie Data Dynamics registration → reuse M2 regime splits. Currently stood in by `_covariate_shift_zoo` (train young → re-check on model trained old), **clearly labelled `_STUB`** in code, JSON and figure. |
| **Cross-regime explanation stability** (T2 across GFC/COVID/rate-shock) | ⛔ not run | same GSE base; Taiwan has no time axis, so only estimation-variance stability is honest now. |
| Protected-group (fairness) slice of every test | ◻ partial | SEX/MARRIAGE/AGE retained in `meta`; HMDA (no-login) adds race/ethnicity for the FCA/PRA + EBA/ECB fairness framing. Group-conditional split not yet wired into the battery loop. |

Why the stub is honest and not a fake headline: Taiwan is a **single Apr–Sep 2005
window**. A bootstrap retrain measures estimation noise; the covariate-shift
retrain induces a genuine population shift but is **not** a macro-regime boundary.
Both are labelled as such everywhere they appear. The number that would go in an
abstract — "X% of adverse-action recourse silently breaks across the
GFC→COVID→rate-shock retraining boundary" — is **not produced here** and must not
be claimed until the GSE base exists.

---

## Documentation gate (blocks manuscript, not code)

- `battery_spec.md` maps each test to EBA/REP/2023/28 + ECB IMG (July 2025) using
  **only confirmed facts/URLs** from `NOVELTY-GATE.md`. The **verbatim,
  page-anchored regulatory sentences** are deliberately left as
  `[verbatim clause — PENDING PDF PIN]` rather than paraphrased-in-quotes, to
  avoid inventing regulatory text. A dedicated G3 reference-verification pass must
  pin them from the source PDFs before drafting.
- **Paraphrase over-reach flagged by adversarial verification (2026-07-18):** three
  supervisory *paraphrases* in `battery_spec.md` extend beyond the four facts
  CONFIRMED in `NOVELTY-GATE.md` and must be pinned to a specific source sentence
  or removed at G3: (i) "ongoing monitoring" attributed to EBA; (ii)
  "consistent with expert/economic judgement" attributed to EBA **and** ECB;
  (iii) "adequately explainable ⇒ determinate" — determinacy is the author's own
  inference from the confirmed phrase, hedged as "presupposes", and must never be
  rendered as regulatory text. Confirmed-fact baseline: EBA = explainability is a
  *main challenge* + principle-based recommendations + no quantitative protocol;
  ECB = "adequately explainable" + model-life-cycle/validation framing. Nothing
  beyond that is settled.

## Novelty positioning (from NOVELTY-GATE.md — gap: NARROWING)
Nearest competitors exist (Ye & Chen 2025, arXiv:2511.04980, US-anchored; Shivogo
John 2025, arXiv:2511.03807, stability-under-retraining). M3's honest contribution
is **the combination as one battery mapped to EU supervisory text, with
recourse-robustness-under-retraining as the least-covered axis** — NOT "first XAI
evaluation for credit". The intro must do this differentiation explicitly or a
reviewer will call it derivative.

## Reproduce
```bash
cd UKM3-xai-battery/code
"/…/_shared-credit-data/.venv/bin/python" battery.py   # ~2.5–3 min; SEED=0, deterministic
```
