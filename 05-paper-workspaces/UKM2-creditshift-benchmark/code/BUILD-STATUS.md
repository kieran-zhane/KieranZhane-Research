# CreditShift (UK-M2) — BUILD STATUS

**As of 2026-07-18.** What is real and runs now vs what is blocked on a licensed
GSE download. The one-line verdict: **the harness (split rule + metric suite) is
built and validated end-to-end on synthetic data; every benchmark *number* is
GSE-gated and does not exist yet.**

---

## Real now (runs, validated on synthetic data)

| Component | File | Evidence |
|---|---|---|
| Versioned, licence-clean **split rule** (regime windows + hash folds) | `build_splits.py` | `--synthetic` builds the GFC/COVID/RATE_SHOCK partition; folds land ~50/25/25 by loan-id hash; **content hashes byte-identical on rebuild (determinism PASS)**. |
| Content-hash **manifest** (one-way sha256 receipt, no ID leakage) | `build_splits.py` | `data/processed/splits_manifest_synthetic.json` written; per-cell `loan_id_sha256` + counts. |
| **Rule serialisation** (the redistributable recipe) | `build_splits.py` | `data/processed/SPLIT_RULE.json` (`rule_hash` pins the split). |
| **Baseline zoo** — logistic · GBM · MLP · XGBoost · LightGBM | `baselines.py` | all five fit and score on this build (macOS/arm64, Py 3.13). |
| **Standardized metric suite** — AUC / ECE / CP-coverage decay across regimes | `baselines.py` | decay table + `figures/Figure_1_regime_decay.png`; harness sanity PASS (coverage ~0.90 in ref regime, decays into crisis for every model). |
| Reuse of UK-M1 machinery (`conformal.SplitConformal`, `metrics`, `data.generate_regime_panel`) | both | imports resolve; coverage metric is the shared split-conformal implementation. |
| **GSE loader as a shipped recipe** | `build_splits.py` `load_freddie_frame` | structurally complete + schema-configurable; **raises with registration guidance** at the placeholder path (exit 2). |

**Synthetic-run numbers (STUB VALIDATION — not benchmark results):**
- Split folds per regime ≈ `train 0.50 / cal 0.25 / test 0.25`; rebuild content
  hashes identical (determinism PASS).
- Decay across the synthetic boundary, mean of 5 seeds, α=0.1 (nominal cov 0.90),
  reference regime `R0_calm` → crisis regime `R3_crisis`:
  - **CP coverage:** ~0.906 → ~0.80 (loses ~0.10; **~0.09 below nominal**) for
    every model.
  - **ECE:** ~0.025 → ~0.32 (calibration collapses).
  - **AUC:** ~essentially flat (ΔAUC ≈ +0.005…+0.012) — the macro-shock bump is
    feature-independent, so ranking is preserved while coverage/calibration fail.
    This is the pedagogical core: a discrimination-only review misses the failure.

These validate that the metric code computes and orders the three decays
correctly. They say **nothing** about real credit models — the synthetic panel's
shift is one we injected.

---

## GSE-gated (blocked until a licensed download exists)

| Blocked item | Why | Unblock |
|---|---|---|
| **Every benchmark number** (real AUC/ECE/coverage decay across GFC/COVID/rate-shock) | UK-M2's contribution *is* the multi-crisis span; no no-registration dataset has even two regimes (DATA-ACCESS §4 = **BLOCKED**). | User registers **Freddie Clarity** (+ Fannie Data Dynamics) and downloads SFLLD Standard by origination year. |
| Execution of `load_freddie_frame` / `derive_default` | No licensed rows here; the SFLLD default definition and column positions are **unverified against a live file**. | Supply real files; confirm `FreddieSchema` indices against the current File-Layout PDF. |
| Real feature engineering (LTV, DTI, FICO bands, …) | Out of scope for the split machinery; needed for a credible zoo on real data. | Add a documented feature builder on the licensed origination fields. |
| Cross-GSE robustness (Fannie replication of the Freddie splits) | Fannie not downloaded (registration-walled). | Register Fannie Data Dynamics; the rule applies unchanged (configure Fannie schema). |
| Leaderboard / adaptation arm (reweighting, ACI wrappers, recalibration) | SPEC RQ2; depends on real decay to be meaningful. | After the GSE build, extend `baselines.py` with the adaptation variants (ACI/weighted-CP already exist in the shared `conformal.py`). |

---

## Honest bottom line

The **infrastructure play is done and demonstrably correct**: a licence-compliant,
versioned, deterministic split builder and a standardized three-way (discrimination
/ calibration / coverage) decay suite, proven end-to-end on a synthetic multi-regime
panel and reusing UK-M1's conformal machinery. **No empirical CreditShift result
exists or can exist** until a user completes the free Freddie (and ideally Fannie)
registration and runs these same scripts against the licensed data. The scripts are
written so that is a data-swap, not a rewrite.
