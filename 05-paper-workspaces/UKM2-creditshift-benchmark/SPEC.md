# UK-M2 — CreditShift: A Public Benchmark for Credit Models Under Regime Change

**Pillar P2 · Tier 2 · high-citation candidate · Status: SCAFFOLD (G0)**

**Working title:** *"CreditShift: Benchmarking Default-Prediction Robustness Across Three Crises"*

## The gap
Vision has WILDS; tabular ML has TableShift; **credit has no temporal/regime OOD
benchmark** despite the GSE files spanning three distinct crises (GFC, COVID +
forbearance, 2022–24 rate shock). Every "robust credit ML" paper invents its own splits,
so results are incomparable. Benchmark papers are undervalued by convention, overvalued
by citation counts — a deliberate infrastructure play that makes M1 and M3 cheaper.

## Research questions
- RQ1: How much do state-of-the-art credit models degrade — discrimination, calibration,
  AND coverage — across regime boundaries under standardized splits?
- RQ2: Which adaptation strategies (reweighting, domain-robust objectives, recalibration,
  conformal wrappers — reuses M1) actually help, and when?
- RQ3: What monitoring statistics best anticipate degradation (lead-lag against the
  delayed-label reality of credit)?

## Method
- Curate fixed, documented, versioned regime-based train/test splits from Fannie/Freddie.
  **Redistribute as code + build scripts** (respect GSE licence — do NOT redistribute the
  raw data; ship the recipe that reproduces the splits byte-identically from the user's
  licensed download).
- Baseline zoo: logistic scorecard → GBM (XGBoost/LightGBM) → simple MLP; each with and
  without adaptation.
- Standardized metric suite: AUC decay, ECE/calibration decay, CP coverage decay, fairness
  drift. Fixed seeds, fixed splits, one-command reproduction.
- Position within model-risk regulation (SR 11-7, ECB TRIM).

## Dependency
Downstream of M1 (uses its CP wrappers and coverage metric). Most data-dependent of the
trio: **cannot be built on any no-registration dataset** — the multi-crisis span is the
benchmark. Blocked until GSE data is obtained. Build the harness + build-script skeleton
now against a synthetic/regime-simulated stub so it runs instantly on real data.

**Targets:** International Journal of Forecasting → EJOR → (NeurIPS D&B dataset track as a
visibility complement, not a thesis paper).
