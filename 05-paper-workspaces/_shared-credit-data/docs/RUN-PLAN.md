# Real-data run plan — methods trio on Freddie SFLLD (from 2026-07-19)

Data in hand: Freddie SFLLD **1999–2019 + 2022–2025** (99 quarters, 32 GB).
**Gap: 2020–2021 (COVID origination vintages) are absent** — flagged to user; the
regime-shift headline runs on the **GFC boundary** as primary, rate-shock as secondary.
COVID slots in later if those two years are added (adapter + plan already handle it).

## Regime design (decision, default unless user overrides)
Regime keyed on **origination vintage** (adapter `DEFAULT_REGIME_BINS`): pre_gfc
1999–2004, gfc 2005–2008, post_gfc_calm 2009–2019, [covid 2020–2021 — MISSING],
rate_shock 2022–2024, post_rate_shock 2025. Rationale: a cross-sectional loan-level PD
model (features at origination -> ever-default) with time-ordered train/calibration/test
across vintage boundaries. The exchangeability break the papers are about is the macro
environment each cohort was originated into and lived through.

## Foundation (building now, background)
`build_freddie_foundation.py` -> full-population per-vintage default table
(`freddie_vintage_summary.csv`, `freddie_regime_summary.csv`) + a seeded stratified
sample (<=50k loans/quarter) in `freddie_sample_parts/` for the compute-heavy work.
First real fact to check: does the **GFC vintage default rate spike** (expect roughly
15–25% for 2006–2008 vs ~2–4% calm)? That validates the whole regime premise.

## M1 — conformal PD under regime shift (the headline)
On the stratified sample (loan-level, ever-default label, 10 origination features):
- Fit PD model on a calm-era training block; split-conformal calibrate; test coverage
  ON each later regime block. RQ1: does split-CP lose nominal coverage crossing into the
  GFC (and rate-shock) block? Report marginal + regime-conditional coverage, set size.
- RQ2: do Weighted-CP (covariate-shift weights), Mondrian (per-regime), and ACI restore
  coverage, at what set-size cost? Table across alpha in {0.05, 0.1, 0.2}.
- RQ3 fairness/equal-reliability: group-conditional coverage across OBSERVABLE groups the
  SFLLD carries (credit-score bands, LTV bands, first-time-homebuyer, region) — NOT
  protected attributes (absent here; HMDA linkage is the future extension). Mondrian by
  group equalises reliability.
- Lifetime-PD (survival) arm: discrete-time hazard -> conformalised lifetime-PD band;
  within-regime nominal, across-GFC coverage loss + ACI/regime-conditional repair.
Writes `UKM1/RESULTS.md` (every number reproduced) + figures. Replaces the pre-registered
plan in the manuscript with real results.

## M2 — CreditShift benchmark
Materialise the fixed regime splits (build-script, licence-safe) on the real data; run the
baseline zoo (logistic, GBM, MLP) + standardized decay suite (AUC decay, ECE decay, CP
coverage decay, per-group drift) across the GFC and rate-shock boundaries. Leaderboard +
`UKM2/RESULTS.md`.

## M3 — regulator-aligned XAI battery (temporal arm = the wedge)
Train the model zoo on a calm-era block; recompute adverse-action explanations; measure
recourse robustness + explanation stability **across a real GFC (and rate-shock) retrain
boundary** (not the Taiwan bootstrap stub). This is the GSE-gated headline the draft held
as a plan. `UKM3/RESULTS.md`.

## Scale strategy
Full population only for streamed aggregates (default table). All model/CP/XAI experiments
on the seeded stratified sample (~4–5M loans) — tight coverage estimates, tractable, fully
reproducible (SEED=0). Survival person-period builder currently row-wise (slow); run it on
a per-regime subsample or vectorise before full-scale.

## After results
Drop real numbers into M1/M3 manuscripts (Section 5 plan -> Section 6 results), embed
figures, build visual abstracts, convert to .docx (G4, house style + native OMML), then the
three-referee red team. M2 gets its first full manuscript.
