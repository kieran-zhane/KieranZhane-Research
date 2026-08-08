# CreditShift (UK-M2) — BUILD STATUS

**Updated 2026-07-19.** The benchmark has been built and run on the real Freddie
SFLLD. This file supersedes the earlier "DATA-HARD-BLOCKED / synthetic-only"
status: the multi-crisis GSE data is now available (a licensed download prepared
into a stratified loan-level sample), and every number in the paper is produced by
`run_creditshift_gse.py` on that real data.

---

## Canonical artefacts (real, run)

| Component | File | Evidence |
|---|---|---|
| Versioned canonical **split rule** (temporal out-of-time, 5 regimes by origination vintage) | `build_splits.py` → `data/processed/SPLIT_RULE.json` | `rule_version = creditshift-v1.0.0`, `rule_hash` pins the rule; matches `run_creditshift_gse.py` exactly. |
| **Benchmark run** (splits + zoo + decay suite + adaptation + reference ranking) | `run_creditshift_gse.py` | `results/creditshift_gse.json`, SEED=0, ~8s; `rule_version` + `rule_hash` + data release stamped in. |
| **Baseline zoo** (logistic · GBM · MLP · XGBoost · LightGBM) | `run_creditshift_gse.py` | all five fit on the pre_gfc calm train block; per-regime out-of-time evaluation. |
| **Standardized decay suite** (AUC, ECE, Brier, marginal + class-conditional coverage) | `run_creditshift_gse.py` | full suite per model × regime × α∈{0.1,0.2} in the results JSON. |
| **Figures** | `04_figures.py` | `figures/Figure_1..3` regenerated from the results JSON. |
| Reuse of shared machinery (`conformal`, `metrics`, `gse_freddie`) | all | imports resolve; coverage uses the shared per-class LAC + split-conformal implementations. |

## Design (as run)

- Train / calibrate / decay-reference control fold drawn ONLY from the pre_gfc
  calm block (SEED=0 shuffle, positional slice 300k / 60k / 50k).
- Each later regime (gfc, post_gfc_calm, covid_forbearance, rate_shock) a pure
  out-of-time test set of ≤60k loans; per-regime draw seed keyed to canonical
  position so observability changes cannot silently shift a draw.
- 36-month fixed-horizon label; vintages fully observed only (cutoff 202209 at the
  202509 release); rate_shock therefore truncated to 2022Q1–Q3 at this release.
- Reference numbers computed on the ≤50k-loans-per-origination-quarter SEED=0
  stratified sample (4,750,001 eligible loans).

## Retired scaffold

The pre-data scaffold (an earlier `build_splits.py` with three GFC/COVID/RATE_SHOCK
regimes and a within-regime loan-id sha256 fold, plus
`splits_manifest_synthetic.json`) is **removed**. It never matched the pipeline
that produced the paper and would have built a non-reproducing benchmark. There is
now one benchmark, one rule version, one rule hash.

## Honest bottom line

The benchmark is real and versioned: the split logic reproduces byte-identically
from a fixed frame (adversarially verified, attacks/V2-RUN.md A2), and
comparability is pinned on three axes (rule version, data release, zoo). The
earlier claim that the reference scale is regenerated per download is WITHDRAWN
(A3: three frame-determining parameters and the sampling-stream quartet were
unpinned in the shipped documents); rule v1.0.1 now pins them, and the
end-to-end regeneration property is no longer asserted. No model is robust in
absolute terms; the paper reports the boosted-tree cluster rather than a single
winner (see the manuscript §4.4 and Appendix D).
