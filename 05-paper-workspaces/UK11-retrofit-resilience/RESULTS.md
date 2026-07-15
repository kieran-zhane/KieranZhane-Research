# UK-11 Results — "Do Retrofits Pay Their Way?"

All numbers below were computed on 15 July 2026 by the pipeline in `code/`
running on the raw files listed in `data/raw/MANIFEST.md`. Nothing is
simulated. Reproduce with:

```
.venv/bin/python code/01_download.py   # downloads all raw data, writes manifest
.venv/bin/python code/02_clean.py      # builds LA(2023) x year panel
.venv/bin/python code/03_analysis.py   # all regression results (JSON dump)
.venv/bin/python code/04_figures.py    # Figure_1..3 at 300 dpi
```

## Data assembled

| Dataset | Source | Coverage after cleaning |
|---|---|---|
| ECO measures by LA (cumulative, per edition) | DESNZ Household Energy Efficiency detailed reports 2018–2025 (8 editions) | 296 England LADs (April-2023 boundaries) x 8 year-ends (Dec 2018–Dec 2025); 2,368 rows |
| ECO annual delivery flows | first differences of the above | 296 LADs x 7 years (2019–2025); 2,072 rows; 1 negative cell (0.05%, revisions) floored at 0 |
| Sub-regional fuel poverty | DESNZ editions 2019–2026 (data years 2017–2024) | 296 LADs x 8 years; 2,368 rows; LIHC metric 2017–18, LILEE 2019–24 (tagged, never spliced) |
| Possession claims by LA | MoJ Mortgage & Landlord Possession statistics, Q1 2026 CSV bundle (528,532 raw rows, 2003–2026Q1) | 296 LADs x 2017–2025; mortgage + landlord (private + social + accelerated) claims |
| IMD 2019 | MHCLG File 10 LA summaries | 296 LADs (average score) |
| Households denominator | ONS Census 2021 TS041 (Nomis) | 296 England LADs |
| Green Homes Grant vouchers | DESNZ final voucher release (Oct 2022), Table 2.3 | 49,355 measures across England LADs |
| Merged analysis panel | `data/processed/analysis_panel.csv` | 2,664 rows = 296 LADs x 9 years (2017–2025) |

Validation checks (printed by `02_clean.py`):
- England cumulative ECO measures to Dec 2025 = **3,641,293**, exactly matching
  the England row of DESNZ Table 1.4 (March 2026 edition).
- Aggregated England fuel-poverty rate 2024 = **9.95%**, matching the published
  "All households" row of the 2026 edition Table 1 (2,472,012 / 24,845,794 = 9.9494%).
- Annual England ECO flows recovered by differencing editions: 2019: 179,129;
  2020: 278,988; 2021: 345,522; 2022: 124,053; 2023: 216,819; 2024: 277,149;
  2025: 206,946.

## Headline findings

### A. ECO is targeted at deprived areas (selection, shown first)

Cross-section of 296 LADs, cumulative ECO measures per 1,000 households to Dec 2021:

- corr with IMD 2019 average score: **r = 0.697**
- corr with baseline (2019, LILEE) fuel-poverty rate: **r = 0.508**
- mean intensity by IMD quintile: Q1 (least deprived) **57.0** -> Q2 76.5 -> Q3 88.4
  -> Q4 119.0 -> Q5 (most deprived) **198.9** measures per 1,000 households
  (a 3.5x gradient).

Any naive cross-sectional regression of outcomes on retrofit intensity is
therefore dominated by programme targeting; all causal-leaning specifications
below are within-LA.

### B. Two-way fixed effects, LILEE years 2019–2024 (296 LADs, cluster-robust by LA)

- **B1** fp_rate on lagged cumulative ECO intensity (per 100 measures/1,000 hh),
  LA + year FE: **b = -1.759 pp (se 0.315, p < 0.001)**, N = 1,776, R² = 0.858.
  Interpretation: within LA, a 100-measures-per-1,000-households increase in the
  accumulated retrofit stock is associated with a 1.76 pp lower subsequent
  fuel-poverty rate.
- **B2** fp_rate on lagged one-year flow (per measure/1,000 hh):
  b = +0.012 (se 0.008, p = 0.135), N = 1,480 — single-year flows are too noisy;
  the association operates through the accumulated stock.
- **B3** placebo: next-year flow "predicting" current fuel poverty:
  b = -0.008 (se 0.009, **p = 0.355**) — no significant lead effect, so the B1
  result is not obviously an artefact of delivery chasing short-run
  fuel-poverty changes (levels-based targeting is absorbed by LA FE).

### C. Long difference over the ECO4 era (Δ fuel poverty 2021→2024, N = 296)

- Raw: **-0.523 pp per 10 measures/1,000 hh** (se 0.082, p < 0.001), R² = 0.378.
- Adding baseline 2021 fuel-poverty rate + IMD score: coefficient collapses to
  **-0.060 pp per 10 measures/1,000 hh (se 0.033, p = 0.067)**, R² = 0.867.
  Honest reading: most of the raw cross-LA association is targeting +
  mean reversion; the residual association stays negative but is only
  marginally significant.

### D. Payment distress (possession claims per 1,000 households, TWFE 2019–2025)

- Landlord claims on lagged cumulative ECO intensity: b = -0.025
  (se 0.148, **p = 0.864**), N = 2,066 — null.
- Mortgage claims: b = -0.042 (se 0.029, **p = 0.145**), N = 2,064 —
  negative but not significant.
  No detectable area-level effect of retrofit intensity on court possession
  claims over this window.

### E. ECO3→ECO4 rule change as an instrument: assessed and rejected

- Median annual delivery fell from 6.41 (ECO3 era, 2019–21) to 4.93
  (ECO4 era, 2022–25) measures per 1,000 hh; LA-level intensities are highly
  persistent across waves (r = 0.778).
- The wave-to-wave shift in delivery loads on baseline deprivation
  (IMD: b = -0.287, p < 0.001, conditional on baseline fuel poverty;
  baseline fuel poverty: b = +0.186, p = 0.134); joint F = **5.9** —
  a weak instrument, and, decisively, the shifter is deprivation-linked and
  therefore directly predicts fuel-poverty dynamics (mean reversion,
  differential energy-price exposure). **Exclusion restriction not credible;
  IV estimates are not reported as causal.** The paper's identification rests
  on the TWFE + placebo-lead evidence with the selection analysis stated
  up front.

### Event-style contrast (Figure 3, computed group means)

Mean LILEE fuel-poverty rate relative to 2021, top vs bottom quartile of
ECO4-era delivery intensity:

| year | top quartile | bottom quartile |
|---|---|---|
| 2019 | -0.05 | +0.31 |
| 2020 | -0.05 | -0.12 |
| 2021 | 0.00 | 0.00 |
| 2022 | -0.08 | -0.10 |
| 2023 | -2.53 | -0.58 |
| 2024 | **-4.76** | **-1.07** |

Pre-ECO4 paths are flat and parallel; divergence opens only after ECO4
delivery accumulates (2023–24). Caveat: high-delivery LAs are more deprived,
and the national 2023–24 fuel-poverty fall (energy prices + stock efficiency
improvements) may itself be steeper in inefficient-stock areas — this figure
is descriptive support for B1, not standalone causal proof.

## Figures (300 dpi, colour-blind-safe, in `figures/`)

- **Figure_1.png** — *Cumulative ECO delivery intensity across England local
  authorities.* Ranked distribution of cumulative ECO measures per 1,000
  households (Jan 2013–Dec 2025) for 296 LADs, coloured by IMD 2019 quintile.
  Median 103; maximum Bradford, 602; minimum Isles of Scilly, 0. The
  most-deprived quintile dominates the upper tail — ECO targeting by design.
- **Figure_2.png** — *Retrofit intensity and subsequent fuel-poverty change.*
  Binned scatter (20 equal-count bins) of ECO measures per 1,000 households
  delivered 2022–2024 against the change in LILEE fuel-poverty rate
  2021→2024. Panel (a) raw: slope -0.052 pp per measure/1,000 hh (robust
  se 0.008). Panel (b) residualised on 2021 fuel-poverty rate and IMD 2019
  score: slope -0.006 (robust se 0.003).
- **Figure_3.png** — *Fuel poverty around the ECO4 rollout.* Mean fuel-poverty
  rate relative to 2021 for top vs bottom quartile of ECO4-era delivery
  intensity, 2019–2024, with the ECO4 start (April 2022) marked.

## Methodological notes (honesty items)

1. **Fuel-poverty metric change**: LIHC (data years ≤2018) vs LILEE (≥2019).
   Regressions use LILEE years only; LIHC years retained for descriptives.
   The large national LILEE falls in 2023–24 data years are in the published
   data (energy prices and stock-efficiency improvements) and are absorbed by
   year fixed effects; identification is cross-LA within year.
2. **ECO flows** are first differences of cumulative counts across annual
   publication editions, so publication revisions land in the year they are
   published rather than the year the measure was installed; exactly one
   LA-year cell was negative (floored at 0).
3. **Boundary harmonisation**: everything is aggregated to April-2023 English
   LADs (n = 296) with an explicit predecessor->successor code map
   (2019–2023 reorganisations; Barnsley/Sheffield 2023 code relabels).
   IMD average scores for merged LAs are unweighted means of predecessors.
4. **Denominator**: Census 2021 TS041 households, held fixed across years so
   that intensity variation reflects measure counts, not denominator drift.
5. ECO is delivered GB-wide; the analysis is England-only because sub-regional
   fuel poverty exists for England only.
6. The ECO4-era flow sum (2022–2024 editions) includes any late-recorded ECO3
   measures installed January–March 2022 (scheme phases overlap publication
   years); this attenuates rather than manufactures the ECO3/ECO4 contrast.
