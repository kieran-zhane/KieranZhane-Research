# UK-M1 — build status (machinery phase)

**Date:** 2026-07-18 · **Phase:** code + validation only (no manuscript) · **Gate:** G0→ (scaffold built, GSE-gated for the empirical headline)

This records exactly what is **real and runnable now** versus what is **blocked on
GSE data**. The shared conformal machinery lives in
`../_shared-credit-data/code/` (documented in that folder's `README.md`); UK-M2
and UK-M3 reuse it.

## What is REAL now (built, run, validated)

- **Shared venv** at `../_shared-credit-data/.venv` with the full trio dependency
  set installed and importing: pandas 3.0.3, numpy 2.5.1, scipy 1.18.0,
  scikit-learn 1.9.0, matplotlib, statsmodels, xlrd, openpyxl — **plus** all
  three optional learners, which build and `.fit()` on this box (macOS/arm64,
  Py 3.13): **xgboost 3.3.0, lightgbm 4.6.0, shap 0.52.0**. No fallback was
  needed; the `gbm`/permutation fallbacks are documented in case a future
  environment cannot build them.
- **Importable library** (`../_shared-credit-data/code/`): `data.py`, `models.py`,
  `splits.py`, `metrics.py`, `conformal.py`. Every method is implemented and
  exercised:
  - split-CP with **LAC** and **APS** scores;
  - **Mondrian** (group-conditional) CP;
  - **Weighted** CP (covariate-shift likelihood-ratio weights via a domain classifier);
  - **ACI** (online α update).
- **Synthetic regime panel** (`generate_regime_panel`) with a *known* covariate
  shift + a *known* macro-shock concept shift and stored ground-truth PD, seeded
  only through its `seed` argument.
- **Validation harness ran and PASSED** (`code/validate.py`; outputs in
  `code/validation_out.txt`, `code/validation_figure.png`, exit code 0):
  - **(A) Exchangeable sanity** — UCI Taiwan random split, split-CP coverage lands
    on nominal: LAC 0.8976 (α=0.1) / 0.7972 (α=0.2); APS 0.8971 / 0.8020
    (8 seeds). German matches. *The core guarantee is implemented correctly.*
  - **(B1) Regime-shift loss + repair (the mandated demonstration)** — on the
    synthetic panel, split-CP calibrated pre-crisis **loses coverage** on the
    post-crisis era: **0.811** vs nominal 0.90. **ACI restores it to 0.900**
    online, at a set-size cost (avg set 1.25 → 1.53). Weighted-CP gives a partial
    repair (+0.02) — it corrects the covariate component only, not the macro-shock
    concept component. A within-source-era control holds nominal (0.902),
    isolating the boundary crossing as the cause.
  - **(B2)** Weighted-CP validated in its ideal (pure covariate-shift) setting:
    0.886 → 0.896.
  - **(C)** Mondrian equalises per-group coverage: gap 0.078 → 0.009.

This reproduces, in miniature and with controllable ground truth, the paper's
intended **negative-then-repair** result: standard split CP forfeits coverage
across a regime boundary; adaptive/weighted CP restore it at a quantifiable
efficiency cost.

## What is GSE-GATED (cannot be done until data lands)

- **Every empirical claim of the paper.** RQ1–RQ3 (coverage across GFC / COVID /
  2022–24 rate-shock; weighted/ACI/Mondrian repair; HMDA-linked group fairness)
  require **Freddie Mac / Fannie Mae Single-Family Loan Performance 1999–2025**,
  which is **user-registration-walled** (see `../_shared-credit-data/docs/DATA-ACCESS.md`).
  None of the numbers above are a stand-in for those results.
- **UCI Taiwan / German are prototyping scaffolds only** — single-period
  cross-sections with **no regime structure**. They validate machinery; they
  cannot carry a regime-shift headline. The synthetic panel demonstrates the
  *mechanism* with known ground truth but is **not** empirical evidence.
- **Nearest-neighbour / novelty gate at G3** still stands (see
  `../_shared-credit-data/docs/NOVELTY-GATE.md`): differentiate from Lee 2026
  (CP-under-temporal-shift, non-credit) on domain + regime taxonomy + first
  coverage evaluation of split vs weighted/ACI/Mondrian across defined macro
  boundaries. Pin the Cox-PH+conformal credit citation before drafting.

## Plug-in path when GSE data arrives

The GSE loader only has to emit a DataFrame of feature columns + a binary
`default` column + a `regime`/`date` column (contract in
`../_shared-credit-data/code/README.md`, "Data-adapter contract"). Then
`frame_to_xy` + `regime_ordered_split` + the existing conformal classes run
unchanged; swap the synthetic panel for the GSE frame and re-point `validate.py`
Section B at real regime boundaries. No conformal code changes are anticipated.

## Honest one-line status

Machinery **built and validated on public + synthetic data**; the paper's
empirical contribution remains **blocked on GSE registration** and nothing here
should be reported as the empirical result.
