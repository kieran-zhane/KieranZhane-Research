# UK-11 Results — "Do Retrofits Pay Their Way?"

**Rev 2 — post-audit corrections applied** (independent QA verdict:
CONFIRM G2 WITH CORRECTIONS, see `audit/AUDIT.md`; reproduction was
byte-identical, corrections R1–R7 and cautions E1–E7 are implemented below;
sections F and G are new post-audit computations).

All numbers below were computed on 15 July 2026 by the pipeline in `code/`
running on the raw files listed in `data/raw/MANIFEST.md`. Nothing is
simulated. Reproduce with:

```
.venv/bin/python code/01_download.py   # downloads all raw data, writes manifest
.venv/bin/python code/02_clean.py      # builds LA(2023) x year panel
.venv/bin/python code/03_analysis.py   # all regression results (JSON dump)
.venv/bin/python code/04_figures.py    # Figure_1..3 at 300 dpi
```

## Outcome framing (audit E1 — read first)

The fuel-poverty outcome is the **official LILEE metric**: a household is
LILEE-fuel-poor only if it has low income **and** lives in a dwelling with a
fuel-poverty energy-efficiency rating below Band C. ECO measures raise that
rating, so retrofits can remove households from the metric **partly by
definition**, and the sub-regional LA figures are model-based small-area
estimates whose inputs include the dwelling-stock characteristics that the
treatment itself changes. Every fuel-poverty coefficient below is therefore
an effect on the **official fuel-poverty metric** — the policy target — and
is *not* evidence of reduced financial hardship by itself. The hardship test
in this design is the possession-claims analysis (Section D), which is null.

## Data assembled

| Dataset | Source | Coverage after cleaning |
|---|---|---|
| ECO measures by LA (cumulative, per edition) | DESNZ Household Energy Efficiency detailed reports 2018–2025 (8 editions) | 296 England LADs (April-2023 boundaries) x 8 year-ends (Dec 2018–Dec 2025); 2,368 rows |
| ECO annual delivery flows | first differences of the above | 296 LADs x 7 years (2019–2025); 2,072 rows; 1 negative cell (Oxford 2019, −2; 0.05%, a revision) floored at 0 |
| Sub-regional fuel poverty | DESNZ editions 2019–2026 (data years 2017–2024) | 296 LADs x 8 years; 2,368 rows; LIHC metric 2017–18, LILEE 2019–24 (tagged, never spliced) |
| Possession claims by LA | MoJ Mortgage & Landlord Possession statistics, Q1 2026 CSV bundle (528,532 raw rows, 2003–2026Q1) | 2,657 of 2,664 LA-years 2017–2025 (Isles of Scilly mostly absent; Melton 2020 and City of London 2023 missing on the mortgage side) |
| IMD 2019 | MHCLG File 10 LA summaries | 296 LADs (average score) |
| Households denominator | ONS Census 2021 TS041 (Nomis) | 296 England LADs |
| Green Homes Grant vouchers | DESNZ final voucher release (Oct 2022), Table 2.3 | 49,355 measures across England LADs |
| Merged analysis panel | `data/processed/analysis_panel.csv` | 2,664 rows = 296 LADs x 9 years (2017–2025) |

Coverage notes (audit R1, R6): six pre-2013/14 GSS code relabels
(Northumberland, Gateshead, East Hertfordshire, St Albans, Stevenage,
Welwyn Hatfield) used by the fuel-poverty 2019/2020 editions were added to
the successor map post-audit, so the fuel-poverty join is now complete at
296 LADs in all 8 data years including the two LIHC years (previously those
6 LAs were unmatched in 2017–18; no regression or headline number was
affected — regressions use LILEE years only). Barnsley and Sheffield are
carried under their pre-relabel GSS codes (E08000016/E08000019), following
the Census TS041 extract; the 2023-style codes E08000038/E08000039 in newer
sources are mapped onto them (1:1 relabels).

Validation checks (printed by `02_clean.py`, independently confirmed by the
audit against re-downloaded gov.uk files):
- England cumulative ECO measures to Dec 2025 = **3,641,293**, exactly matching
  the England row of DESNZ Table 1.4 (March 2026 edition).
- Aggregated England fuel-poverty rate 2024 = **9.95%**, matching the published
  "All households" row of the 2026 edition Table 1 exactly
  (2,472,012 / 24,845,794 = 9.9494%).
- Annual England ECO flows recovered by differencing editions
  (raw edition differences; audit R2): 2019: 179,127 (179,129 after flooring
  the single negative Oxford cell); 2020: 278,988; 2021: 345,522;
  2022: 124,053; 2023: 216,819; 2024: 277,149; 2025: 206,946.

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

- **B1** official fuel-poverty rate on lagged cumulative ECO intensity
  (per 100 measures/1,000 hh), LA + year FE:
  **b = -1.759 pp (se 0.315, p < 0.001)**, N = 1,776, R² = 0.858.
  Interpretation: within LA, a 100-measures-per-1,000-households increase in
  the accumulated retrofit stock is associated with a 1.76 pp lower
  subsequent **official (LILEE) fuel-poverty rate**. Because LILEE is defined
  on sub-Band-C efficiency, part of this is the metric responding to
  efficiency upgrades by construction (see Outcome framing above); it is
  evidence that ECO moves the policy metric, not by itself evidence of
  reduced hardship.
- **B2** fp_rate on lagged one-year flow (per measure/1,000 hh):
  b = +0.012 (se 0.008, p = 0.135), N = 1,480 — single-year flows are too noisy;
  the association operates through the accumulated stock.
- **B3** placebo: next-year flow "predicting" current fuel poverty:
  b = -0.008 (se 0.009, **p = 0.355**) — no significant lead effect.
  Caveat (audit E3): this placebo is flow-based while B1's treatment is the
  stock, and delivery is highly persistent across waves (r = 0.778), so the
  lead test has limited power against slow-moving targeting-on-trends; the
  heterogeneity-robust check in Section F is the stronger design.

### C. Long difference over the ECO4 era (Δ official fuel poverty 2021→2024, N = 296)

- Raw: **-0.523 pp per 10 measures/1,000 hh** (se 0.082, p < 0.001), R² = 0.378.
- Adding baseline 2021 fuel-poverty rate + IMD score: coefficient collapses to
  **-0.060 pp per 10 measures/1,000 hh (se 0.033, p = 0.067)**, R² = 0.867.
  Honest reading (audit E7 — this conservative estimate leads the paper):
  most of the raw cross-LA association is targeting + mean reversion; the
  residual association stays negative but is only marginally significant.

### D. Payment distress — the hardship outcome (possession claims per 1,000 households, TWFE 2019–2025)

- Landlord claims on lagged cumulative ECO intensity: b = -0.025
  (se 0.148, **p = 0.864**), N = 2,066 — null.
- Mortgage claims: b = -0.042 (se 0.029, **p = 0.145**), N = 2,064 —
  negative but not significant.
  No detectable area-level effect of retrofit intensity on court possession
  claims over this window. Since Section B's metric outcome is partly
  mechanical, these nulls are the paper's only direct evidence on household
  financial distress, and they do not show a resilience payoff.

### E. ECO3→ECO4 rule change as an instrument: assessed and rejected

- Median annual delivery fell from 6.41 (ECO3 era, 2019–21) to 4.93
  (ECO4 era, 2022–25) measures per 1,000 hh; LA-level intensities are highly
  persistent across waves (r = 0.778).
- The wave-to-wave shift in delivery loads on baseline deprivation
  (IMD: b = -0.287, p < 0.001, conditional on baseline fuel poverty;
  baseline fuel poverty: b = +0.186, p = 0.134). The joint model F of that
  regression — a **shifter-relevance diagnostic**, not an IV first-stage F
  (audit R4) — is **5.9**: the candidate shifter is weak, and, decisively,
  it is deprivation-linked and therefore directly predicts fuel-poverty
  dynamics (mean reversion, differential energy-price exposure).
  **Exclusion restriction not credible; no IV estimates are reported as
  causal.** Identification rests on the TWFE + Section F evidence with the
  selection analysis stated up front.

### F. Heterogeneity-robust check (audit E2) — Callaway–Sant'Anna-style, new in Rev 2

TWFE with a continuous, cumulative, staggered-intensity treatment is a
weighted average of many 2x2 comparisons with possibly negative weights
(Goodman-Bacon 2021; de Chaisemartin & D'Haultfœuille 2020). As a robust
alternative, treatment was binarised as the **onset of a high-delivery
episode** — the first LILEE-era year in which an LA's annual ECO flow
reached the pooled 75th percentile (10.26 measures/1,000 hh) — and
group-time ATTs on the official fuel-poverty rate were estimated
Callaway & Sant'Anna (2021)-style against **never-treated** controls
(onset cohorts 2020: 43, 2021: 27, 2023: 7, 2024: 10 LAs; never-treated
158; 51 LAs already high in 2019 excluded as always-treated), with
LA-clustered bootstrap SEs (B = 999, seed 11):

- **Overall post-onset ATT = -0.757 pp (bootstrap se 0.267, p = 0.005).**
- Event-time profile (pp): e=0: -0.22 (se 0.16); e=+1: -0.48 (0.26);
  e=+2: -0.51 (0.38); e=+3: **-1.26 (0.36)**; e=+4: **-1.93 (0.48)** —
  the effect on the metric grows as measures accumulate.
- Pre-onset placebo ATTs are small and jointly insignificant:
  e=-4: -0.04; e=-3: +0.04; e=-2: -0.09; e=-1: -0.37;
  **joint Wald = 2.95 (df 4), p = 0.566.**

The heterogeneity-robust design therefore corroborates the TWFE finding in
sign, significance, and dynamics (subject to the same E1 outcome framing).

### G. Event-style contrast and formal pre-trend test (audit R5) — new in Rev 2

Mean LILEE fuel-poverty rate relative to 2021, top vs bottom quartile of
ECO4-era delivery intensity (Figure 3):

| year | top quartile | bottom quartile |
|---|---|---|
| 2019 | -0.05 | +0.31 |
| 2020 | -0.05 | -0.12 |
| 2021 | 0.00 | 0.00 |
| 2022 | -0.08 | -0.10 |
| 2023 | -2.53 | -0.58 |
| 2024 | **-4.76** | **-1.07** |

Pre-2022 paths are **approximately flat and parallel relative to the
post-2022 divergence** (the bottom-quartile path swings 0.43 pp over
2019–21, about a tenth of the later top-quartile divergence). Formal
event-study on the quartile sample (N = 888, LA + year FE, cluster-robust,
2021 base): leads top×2019 = -0.351 (p = 0.304), top×2020 = +0.063
(p = 0.799), **joint pre-trend F = 1.11, p = 0.332**; lags top×2022 = +0.018
(p = 0.949), top×2023 = -1.949 (p < 0.001), top×2024 = -3.692 (p < 0.001).
Caveat: high-delivery LAs are more deprived, and the national 2023–24
fuel-poverty fall may itself be steeper in inefficient-stock areas — this
contrast is descriptive support for B1/F, not standalone causal proof.

## Figures (300 dpi, colour-blind-safe, in `figures/`)

- **Figure_1.png** — *Cumulative ECO delivery intensity across England local
  authorities.* Ranked distribution of cumulative ECO measures per 1,000
  households (Jan 2013–Dec 2025) for 296 LADs, coloured by IMD 2019 quintile.
  Median 103; maximum Bradford, 602; minimum Isles of Scilly, 0. The
  most-deprived quintile dominates the upper tail — ECO targeting by design.
- **Figure_2.png** — *Retrofit intensity and subsequent change in the official
  fuel-poverty metric.* Binned scatter (20 equal-count bins) of ECO measures
  per 1,000 households delivered 2022–2024 against the change in LILEE
  fuel-poverty rate 2021→2024. Panel (a) raw: slope -0.052 pp per
  measure/1,000 hh (robust se 0.008). Panel (b) residualised on 2021
  fuel-poverty rate and IMD 2019 score: slope -0.006 (robust se 0.003).
- **Figure_3.png** — *Official fuel poverty around the ECO4 rollout.* Mean
  fuel-poverty rate relative to 2021 for top vs bottom quartile of ECO4-era
  delivery intensity, 2019–2024, with the ECO4 start (April 2022) marked.
  See Section G for the formal pre-trend test.

## Methodological notes (honesty items)

1. **Partially mechanical outcome (audit E1)**: see "Outcome framing" above —
   fuel-poverty coefficients are effects on the official LILEE metric, which
   responds to efficiency upgrades partly by definition; hardship evidence
   comes from Section D (null).
2. **TWFE weighting (audit E2)**: acknowledged; the Callaway–Sant'Anna-style
   estimator in Section F is the heterogeneity-robust check, and agrees.
3. **Fuel-poverty metric change**: LIHC (data years ≤2018) vs LILEE (≥2019).
   Regressions use LILEE years only; LIHC years retained for descriptives.
   The large national LILEE falls in 2023–24 data years are in the published
   data (energy prices and stock-efficiency improvements) and are absorbed by
   year fixed effects; identification is cross-LA within year.
4. **ECO flows** are first differences of cumulative counts across annual
   publication editions, so publication revisions land in the year they are
   published rather than the year the measure was installed; exactly one
   LA-year cell was negative (Oxford 2019, −2, floored at 0; England 2019
   flow is 179,127 raw, 179,129 after flooring).
5. **Boundary harmonisation**: everything is aggregated to April-2023 English
   LADs (n = 296) with an explicit predecessor->successor code map
   (2019–2023 reorganisations; 2023 Barnsley/Sheffield relabels; and, added
   post-audit, six pre-2013/14 relabels used by the two LIHC-year editions).
   IMD average scores for merged LAs are unweighted means of predecessors.
   Audit hand-checks (Birmingham, Rutland, North Yorkshire aggregation)
   matched the raw workbooks exactly.
6. **Denominator (audit E5)**: Census 2021 TS041 households, held fixed
   across years so that intensity variation reflects measure counts, not
   denominator drift; differential household growth 2013–2025 slightly
   distorts intensity levels across LAs; within-LA identification limits but
   does not remove this.
7. ECO is delivered GB-wide; the analysis is England-only because sub-regional
   fuel poverty exists for England only.
8. The ECO4-era flow sum (2022–2024 editions) includes any late-recorded ECO3
   measures installed January–March 2022 (scheme phases overlap publication
   years); this attenuates rather than manufactures the ECO3/ECO4 contrast.

## Licence and attribution (audit R7)

- DESNZ Household Energy Efficiency statistics, DESNZ sub-regional fuel
  poverty statistics, MoJ Mortgage and Landlord Possession statistics, MHCLG
  English Indices of Deprivation 2019, and DESNZ Green Homes Grant voucher
  statistics: contains public sector information licensed under the
  **Open Government Licence v3.0**.
- Census 2021 TS041 (via Nomis): **Source: Office for National Statistics
  licensed under the Open Government Licence v.3.0.**
