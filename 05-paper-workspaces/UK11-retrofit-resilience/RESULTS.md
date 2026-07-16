# UK-11 Results — "Do Retrofits Pay Their Way?"

**Rev 3 — post-red-team computations** (G5 red team: three referees,
all recommending major revision; see `manuscript/red-team/` and
`05-paper-workspaces/ADJUDICATIONS.md` §A4. R2 re-ran `03_analysis.py` and
regenerated `analysis_summary.json` byte-identical; no computational error
was found — the failures were inferential. Sections H–N below are new
computations in `code/05_redteam.py`; every referee-asserted number was
recomputed independently rather than adopted, and AGREE/DISAGREE verdicts
are recorded in `data/processed/redteam_summary.json`
→ `referee_crosschecks`.)

> ## Rev 3 headline change — read before citing anything below
>
> **The −1.76 pp headline does not survive the full control battery.** It
> halves but survives region × year FE (−0.920, p < 0.001); it goes to zero
> once baseline-attribute × year controls are added (+0.175, p = 0.314).
> Section H is now the paper's governing result: within-LA estimates of the
> metric effect are **not separable from regional and attribute-profile
> trends**, exactly as all three referees predicted.
>
> **The metric effect, where it is estimable at all, is statistically
> indistinguishable from pure definitional reclassification** (Section J:
> accounting band 0.87–3.88 pp per 100 measures/1,000 hh contains the
> −1.76 pp headline).
>
> **The possessions null is uninformative, not evidence of absence**
> (Section K: the design could not detect complete elimination of
> possession risk among treated households — it would require a 245% fall
> against baseline).
>
> Sections B, C, F and G below are retained **as computed** (they reproduce
> exactly) but are superseded in interpretation by H–N. The defensible
> claim is now the one in ADJUDICATIONS §A4: *the subsidy moves the
> indicator it is scored against by an amount indistinguishable from
> definitional reclassification, and open data cannot say whether hardship
> changed.*

All numbers below were computed on 15 July 2026 by the pipeline in `code/`
running on the raw files listed in `data/raw/MANIFEST.md`. Nothing is
simulated. Reproduce with:

```
.venv/bin/python code/01_download.py   # downloads all raw data, writes manifest
.venv/bin/python code/02_clean.py      # builds LA(2023) x year panel
.venv/bin/python code/03_analysis.py   # Rev 2 results (analysis_summary.json)
.venv/bin/python code/05_redteam.py    # Rev 3 results (redteam_summary.json)
.venv/bin/python code/04_figures.py    # Figure_1..4 at 300 dpi
```

*(`04_figures.py` reads `redteam_summary.json` for Figure 4, so run
`05_redteam.py` before it. Both JSON outputs are deterministic — seeded
bootstraps, verified byte-identical across re-runs.)*

## Outcome framing (audit E1; sharpened in Rev 3 — read first)

The fuel-poverty outcome is the **official LILEE metric**: a household is
LILEE-fuel-poor only if it has low income **and** lives in a dwelling with a
fuel-poverty energy-efficiency rating below Band C. ECO measures raise that
rating, so retrofits can remove households from the metric **by
definition**. Every fuel-poverty coefficient below is therefore an effect on
the **official fuel-poverty metric** — the policy target — and is *not*
evidence of reduced financial hardship by itself.

**Rev 3 corrections to this framing:**

1. *"Partly by definition" is now quantified* (Section J): the headline sits
   **inside** the pure-reclassification accounting band, so the data cannot
   reject that the whole measured effect is definitional.
2. *The definitional story operates at the household definition and at the
   national/regional totals, NOT at LA level* (R1 MAJOR 1). The small-area
   model predicts LA rates from **static attributes** (tenure, dwelling
   age/type, household composition, Mosaic, region) that retrofit does not
   change, constrained to regional totals. An LA's own delivery therefore
   has no direct pathway into its own published rate. Section H tests this
   directly and finds the within-LA estimate is not separable from
   regional/attribute-profile trends.
3. *The possessions analysis (Section D) is not a hardship verdict* — its
   null is uninformative at this design's power (Section K), and it bounds
   only the severe **financial-legal** margin. Thermal-comfort hardship
   relief is invisible to every financial-distress measure used here.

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
  **[SUPERSEDED IN REV 3 — Section H]** This coefficient does not survive
  the full control battery: it halves under region × year FE (−0.920) and
  goes to zero under attribute × year controls (+0.175, p = 0.314). It is
  retained here as the computed baseline, not as a finding.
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
  claims over this window.
  **[SUPERSEDED IN REV 3 — Section K]** These nulls are **uninformative**,
  not evidence of absence: the design's MDE exceeds complete elimination of
  possession risk among treated households (245% of baseline required).
  The Rev 2 sentence claiming these were "direct evidence on household
  financial distress" showing no "resilience payoff" is **withdrawn**.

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

**[RE-SCOPED IN REV 3 — Sections I, L, M]** The Rev 2 claim that this
"corroborates the TWFE finding in sign, significance, and dynamics" is
**withdrawn**. Section M shows the designs agree at e = 0–2 (within 0.10 pp)
but diverge to 2.0–2.2× at e = +3/+4; Section I shows the ATT doubles across
defensible thresholds (−0.62 to −1.26 pp) and that TWFE weights are 72.4%
on the always-treated LAs the CS design excludes; Section L shows the
driving cohort is never pre-tested. The designs agree where the data can
discipline them and diverge exactly where confounding would appear.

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
**[QUALIFIED IN REV 3 — Section L]** The pre-trend tests reported here and
in Section F are **underpowered**: per-event MDEs are 0.58–1.17 pp, larger
than the overall ATT they are meant to protect (−0.76 pp), and the cohort
supplying 43 of 87 treated LAs (and all of e = +4) contributes **zero**
placebos. "Clean pre-trends" is withdrawn.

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
- **Figure_4.png** (new in Rev 3) — *The estimated metric effect does not
  survive controls for regional and attribute-profile trends.* Estimated
  effect of +100 cumulative ECO measures per 1,000 households on the
  official (LILEE) fuel-poverty rate, England LADs, LILEE data years
  2019–2024, under five specifications: LA + year FE (the published
  headline, −1.76 pp); + region × year FE (−0.92 pp); + IMD 2019 × year
  (+0.11 pp, n.s.); + baseline fuel poverty × year (+0.59 pp); and the full
  battery (+0.18 pp, n.s.). Bars are 95% confidence intervals from
  LA-clustered standard errors; filled markers are significant at 5%.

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

---

# Rev 3 — post-red-team computations (Sections H–N)

Produced by `.venv/bin/python code/05_redteam.py` → `data/processed/redteam_summary.json` (deterministic: re-runs are byte-identical). Figure_4.png is produced by `code/04_figures.py`.


## H. The decisive test: region × year FE and attribute × year controls

Unanimous referee requirement (R1 MAJOR 1b, R2 M1b, R3 MAJOR 2). The corrected measurement mechanism says the small-area model's predictors are static attributes retrofit cannot change, so an LA's own delivery has no direct pathway into its own published rate; the within-LA estimates may be regional/attribute-profile improvement misallocated across LAs. Region × year FE absorbs the regional-total channel; attribute × year absorbs national re-estimation loading on LA attribute profiles.

Estimated with a purpose-written high-dimensional FE routine (`hdfe()` in `05_redteam.py`, alternating projections + manual cluster-robust vcov). This was necessary because LA FE (296) + region × year FE (54) exceeds the number of clusters (296), which makes statsmodels' cluster vcov singular (NaN SEs). **Validation: on the baseline specification `hdfe()` reproduces statsmodels exactly** (match = True), b = -1.7587, se = 0.3146.

| Specification | b (pp per +100 measures/1,000 hh) | se | p | verdict |
|---|---|---|---|---|
| LA + year FE (published headline) | -1.7587 | 0.3146 | 0.0000 | **significant** |
| + region × year FE | -0.9198 | 0.2225 | 0.0000 | **significant** |
| + IMD 2019 × year | +0.1062 | 0.3253 | 0.7443 | not significant |
| + baseline (2019) fuel poverty × year | +0.5851 | 0.2691 | 0.0305 | **significant** |
| **Full battery** (region × year + IMD × year + baseline FP × year) | +0.1753 | 0.1737 | 0.3137 | not significant |

- Region × year FE alone retains 52.3% of the headline (-1.759 → -0.920), still p < 0.001. **Headline survives region × year FE: True** (at half magnitude).
- The **full battery drives it to zero and slightly positive** (+0.175, p = 0.314); it retains -10.0% of baseline. **Headline survives full controls: False.**
- Adding IMD × year alone is sufficient to kill it (+0.106, p = 0.744). Adding baseline-fuel-poverty × year alone flips it *positive and significant* (+0.585, p = 0.031) — i.e. once LAs with different baseline fuel poverty are allowed different national trajectories, the negative association reverses. This is what convergence/mean-reversion by baseline level, rather than local delivery, produces.

**Interpretation (honest):** the within-LA metric result is not separable from regional and attribute-profile trends. The LA-level causal narrative goes, exactly as ADJUDICATIONS §A4 anticipated. See **Figure_4.png**.

The CS-style design tells the same story: with region × year removed from the outcome, the post-onset ATT falls from −0.757 to **-0.275 pp** (boot se 0.130, p = 0.034) — a 64% attenuation, retaining nominal significance but at roughly a third of the published magnitude.


## I. Threshold sensitivity and the estimand (R2 M3, R3 M6)

Independently recomputed — **not adopted from R2**:

| Threshold | τ (measures/1,000 hh) | overall post ATT | boot se | p | cohorts (2020/21/23/24) | always-treated excluded | never-treated |
|---|---|---|---|---|---|---|---|
| p70 | 9.02 | -0.624 | 0.258 | 0.016 | 46/26/7/11 | 65 | 141 |
| p75 | 10.26 | -0.757 | 0.267 | 0.005 | 43/27/7/10 | 51 | 158 |
| p80 | 12.44 | -1.257 | 0.270 | 0.000 | 33/24/11/7 | 40 | 181 |

**Report as a range, not a point estimate: the ATT spans -0.62 to -1.26 pp across defensible thresholds — a factor of 2.02×.** R2's assertion that the headline doubles between p70 and p80 is **confirmed** (all three of their values AGREE within 0.005 pp).

### Estimand: who the CS design covers vs what TWFE weights

| CS class | n | mean IMD 2019 | mean 2021 LILEE rate (%) | mean cumulative stock Dec-2021 (/1,000 hh) |
|---|---|---|---|---|
| Never-treated (controls) | 158 | 15.89 | 10.70 | 62.8 |
| Treated cohorts (the ATT sample) | 87 | 22.21 | 13.72 | 121.6 |
| Always-treated (EXCLUDED) | 51 | 27.98 | 16.03 | 223.5 |

- The excluded always-treated LAs are the programme's **most-treated core** (mean stock 223.5 vs 121.6/1,000 hh for the cohorts) and its most deprived (IMD 28.0 vs 15.9 for never-treated). All four of R2's balance figures AGREE with my computation.
- **The two estimators do not weight the same LAs.** Computed TWFE weights (share of within-LA regressor variance, FWL): always-treated **72.4%**, treated cohorts 23.2%, never-treated 4.4%. So TWFE is dominated by precisely the LAs the CS design drops, while the CS ATT describes mid-intensity, late-onset adopters. 'Corroboration' between them was never an apples-to-apples comparison.

## L. Pre-trend composition (R2 M2) — the test is near-vacuous

| event time | cohorts contributing | calendar years | treated LAs | ATT (pp) | pre-trend MDE at 80% power |
|---|---|---|---|---|---|
| -4 | [2024] | [2020] | 10 | -0.037 | 0.58 |
| -3 | [2023, 2024] | [2020, 2021] | 17 | +0.044 | 0.68 |
| -2 | [2023, 2024] | [2021, 2022] | 17 | -0.088 | 1.17 |
| -1 | [2021, 2023, 2024] | [2020, 2022, 2023] | 44 | -0.367 | 0.69 |
| 0 | [2020, 2021, 2023, 2024] | [2020, 2021, 2023, 2024] | 87 | -0.221 | — |
| 1 | [2020, 2021, 2023] | [2021, 2022, 2024] | 77 | -0.475 | — |
| 2 | [2020, 2021] | [2022, 2023] | 70 | -0.512 | — |
| 3 | [2020, 2021] | [2023, 2024] | 70 | -1.255 | — |
| 4 | [2020] | [2024] | 43 | -1.933 | — |

- **Cohort 2020 (43 of 87 treated LAs, and the sole source of e = +4) contributes ZERO pre-onset placebos** — confirmed (True). Its only pre-year is 2019 and the short-difference placebo needs 2018, a LIHC year outside the estimation panel. R2's finding **AGREES**.
- e = +4 rests on a single cohort (43 LAs, calendar 2024 only); e = −4 rests on 10 LAs.
- The joint Wald (2.95, df 4, p = 0.566) passes, but its **power is the point**: per-event MDEs are 0.58–1.17 pp, i.e. the test cannot detect pre-trends smaller than roughly the size of the overall ATT itself (−0.76 pp). A passed test at this power licenses very little; 'clean pre-trends' cannot stand.
- The e = −1 placebo (−0.367 pp) is ~half the overall ATT and shares its sign, consistent with anticipation or differential trends.

## M. TWFE-implied dose vs CS profile (R2 M5)

| event time | extra stock vs never-treated (/1,000 hh) | TWFE-implied ATT | CS ATT | ratio |
|---|---|---|---|---|
| +0 | 10.84 | -0.19 | -0.22 | 1.16× |
| +1 | 21.71 | -0.38 | -0.48 | 1.25× |
| +2 | 27.38 | -0.48 | -0.51 | 1.06× |
| +3 | 35.72 | -0.63 | -1.25 | 2.00× |
| +4 | 50.73 | -0.89 | -1.93 | 2.17× |

**R2 is right and the claim must be re-scoped.** The designs agree closely at e = 0–2 (ratios 1.06–1.25×, within 0.10 pp) and diverge to **2.0–2.2× at e = +3/+4** — precisely the cells identified from calendar 2023–24 with no pre-tested cohort. All five of R2's implied-dose values AGREE with mine within 0.02 pp. The Rev 2 claim that 'sign, significance and dynamics all match' is **withdrawn**: the designs agree where the data can discipline them and diverge exactly where differential-shock confounding would appear.

## J. Definitional-channel calibration (R1 MAJOR 3, R3 MAJOR 5)

The paper's central adjective ('partly by definition') quantified for the first time, from published inputs, with stated assumptions.

**Inputs computed (not assumed):**

- Measures per treated household **m = 1.722** = 3,641,293 ECO measures ÷ 2,114,533 households receiving ECO (HEE 2025 ed, T1.4 ÷ T1.6, England rows).
  - **DISAGREE with R1**: R1 assumed 1.3–1.5 measures per treated home (→ 65–75 homes per 100 measures/1,000 hh). The published ratio is **1.72**, so 100 measures/1,000 hh treats **58.1** homes per 1,000 households (5.81% of stock), not 65–75. R1's dilution arithmetic was ~20% optimistic.
- Band-crossing share **s**: **the ECO band matrix is NOT published**. HEE T4.4 publishes pre/post EPC matrices for the Exchequer-funded schemes only — T4.4a: LAD Phase 1 pre- and post-install EPC upgrade matrix, T4.4b: LAD Phase 2 pre- and post-install EPC upgrade matrix, T4.4c: LAD Phase 3 pre- and post-install EPC upgrade matrix… (LAD Phases 1–3, HUG Phases 1–2, SHDF Waves 1–2.2); `J_eco_band_matrix_published = False` in both the 2024 and 2025 editions. The pooled grant-scheme analogue over 109,382 sub-Band-C dwellings gives s_analogue = **0.742** — used as a *labelled analogue*, never as an ECO figure (SHDF waves reach s ≈ 0.95–1.00 and inflate it; LAD/HUG run s ≈ 0.38–0.60).
- **f** (share of treated households LILEE-counted pre-treatment): not published at all; entered as a grid. ECO3/ECO4 eligibility runs through means-tested benefits and requires sub-Band-C dwellings, so f is high by construction but not observable.

**The bound.** Per 100 measures/1,000 households, mechanical LILEE exits ≈ h × s × f ÷ 10 pp, where h = 100/m = 58.1 treated homes:

| s (band-crossing) | f = 0.5 | f = 0.7 | f = 0.9 |
|---|---|---|---|
| **0.742** (grant-scheme analogue) | 2.15 pp | 3.02 pp | 3.88 pp |
| 0.3 | 0.87 pp | 1.22 pp | 1.57 pp |
| 0.4 | 1.16 pp | 1.63 pp | 2.09 pp |
| 0.5 | 1.45 pp | 2.03 pp | 2.61 pp |

**PURE-RECLASSIFICATION BAND: 0.87 to 3.88 pp per 100 measures/1,000 households.**

**The −1.76 pp headline lies INSIDE this band (`headline_inside_band = True`).** Equivalently (R3's framing): the headline implies **0.176 LILEE exits per measure** (AGREE with R3's 0.18), which pure definitional removal alone would comfortably produce at any plausible (s, f).

R1's band (~1–3 pp) **AGREES** with my computed 0.87–3.88 pp on substance, though by an offsetting-errors route: R1 over-estimated treated homes per measure and under-estimated the band-crossing share.

**This is the paper's strongest finding, not its weakest.** The data cannot reject that the entire measured metric effect is definitional reclassification. Per ADJUDICATIONS §A4, the claim becomes: not 'partly definitional' but **'indistinguishable from wholly definitional'**.


## K. Possessions: the null is uninformative (R1 MAJOR 2, R3 MAJOR 4)

### K1. Minimum detectable effects — required before any null is reported

| Outcome | b | se | p | mean (/1,000 hh) | MDE at 80% power | MDE as % of mean | 95% CI |
|---|---|---|---|---|---|---|---|
| Landlord claims (pooled) | -0.0255 | 0.1481 | 0.8636 | 2.92 | 0.415 | 14.2% | [-0.316, +0.265] |
| — arrears-driven only (private + social) | -0.2232 | 0.0931 | 0.0165 | 2.12 | 0.261 | 12.3% | [-0.406, -0.041] |
| — accelerated (s.21 no-fault) | +0.1990 | 0.0904 | 0.0278 | 0.81 | 0.253 | 31.4% | [+0.022, +0.376] |
| Mortgage claims | -0.0419 | 0.0288 | 0.1453 | 0.64 | 0.081 | 12.6% | [-0.098, +0.015] |

### K2. Dilution arithmetic

100 measures/1,000 hh treats 5.81% of an LA's stock (computed, Section J). For the area-level MDE to arise from that treated minority, treated households' claim rates would have to fall by:

| Outcome | area MDE | implied required fall among treated (/1,000) | as % of baseline |
|---|---|---|---|
| Landlord (pooled) | 0.415 | 7.14 | **245%** |
| Arrears-driven only | 0.261 | 4.49 | **212%** |
| Accelerated (s.21) | 0.253 | 4.36 | **541%** |
| Mortgage | 0.081 | 1.39 | **217%** |

**R1's central claim is CONFIRMED: the design could not detect even complete elimination of possession risk among treated households** (`K_landlord_mde_exceeds_elimination = True`); detection would require a 245% fall — i.e. more than eliminating all claims. The null is close to guaranteed by dilution and is **not evidence of absence**.

- **AGREE** with R1 on the landlord MDE: mine 0.415 vs their 0.41 claims/1,000.
- **DISAGREE** with R1 on the baseline rate: R1 assumed England landlord claims run at 4–6 per 1,000 households; the computed panel mean is **2.92** per 1,000 (2019–2025, which includes the COVID collapse). Their conclusion is unaffected — a lower baseline makes the required fall *larger* (245%), strengthening their point.

### K3–K6. Claim decomposition, COVID exclusion, and the same control battery applied symmetrically

| Outcome | K1 baseline TWFE | K3 excl. 2020–21 moratorium | K4 + region × year FE | K6 full battery |
|---|---|---|---|---|
| Landlord (pooled) | -0.0255 (p=0.864) | -0.3311* (p=0.015) | +0.6610* (p=0.000) | +0.4188* (p=0.018) |
| Arrears-driven only | -0.2232* (p=0.017) | -0.4848* (p=0.000) | +0.1130 (p=0.347) | +0.0758 (p=0.566) |
| Accelerated (s.21) | +0.1990* (p=0.028) | +0.1557* (p=0.011) | +0.5478* (p=0.000) | +0.3436* (p=0.001) |
| Mortgage | -0.0419 (p=0.145) | -0.1857* (p=0.000) | +0.0523* (p=0.048) | +0.0644* (p=0.027) |

\* significant at 5%.

**New finding (R1 M2a was right that pooling matters — but not in the direction they expected).** The pooled landlord null (−0.026, p = 0.86) conceals two offsetting significant coefficients: arrears-driven claims **-0.223** (p = 0.017) and accelerated s.21 claims **+0.199** (p = 0.028), which nearly cancel (−0.223 + 0.199 ≈ −0.025). Excluding the COVID moratorium sharpens both (arrears -0.485, p < 0.001).

**But it does not survive the symmetric test.** Subjecting the arrears result to the *same* battery that killed the metric headline (Section H) drives it to **+0.0758** (p = 0.566): `K_arrears_survives_full_battery = False`. Under region × year FE alone it is already insignificant (+0.113, p = 0.347). Reporting the decomposition as a hardship finding while the metric result was held to a stricter standard would be exactly the asymmetry R3 criticised, so it is reported here as **fragile and not a finding**.

### K5. CS-style onset design on possessions (R3 MAJOR 4.3)

The null now gets the paper's best design, not its weakest:

| Outcome | CS post-onset ATT | boot se | p | MDE at 80% power |
|---|---|---|---|---|
| Landlord (pooled) | -0.2226 | 0.1466 | 0.129 | 0.410 |
| Arrears-driven only | -0.2484 | 0.1215 | 0.041 | 0.340 |
| Mortgage | -0.1308 | 0.0259 | 0.000 | 0.073 |

The CS design returns larger negative point estimates than TWFE, but on the same uninformative power footing (Section K2) and without the region/attribute conditioning that Section H shows is decisive. No hardship conclusion is drawn either way.


## N. Cost side: ECO levy incidence (R1 MAJOR 5)

ECO is a supplier obligation recovered through energy bills. Computed from published supplier-reported costs (HEE 2025 ed T5.1, delivery + administrative), over GB households (28,415,721, HEE T1.4 row K03000001):

| Installation year | ECO cost (GB) | per GB household-year |
|---|---|---|
| 2019 | £0.410bn | £14.41 |
| 2020 | £0.548bn | £19.28 |
| 2021 | £0.756bn | £26.61 |
| 2022 | £0.505bn | £17.76 |
| 2023 | £1.516bn | £53.34 |
| 2024 | £1.901bn | £66.90 |
| 2025 | £1.462bn | £51.46 |

- Mean **2023–25 levy: £57.23 per GB household-year**; cumulative programme cost 2013–2025: **£11.32bn**.
- **DISAGREE with R1 (materially).** R1 estimated 'roughly £1bn/yr … ~£35–40 per dual-fuel bill'. The published figures show ECO4-era costs running at **£1.63bn/yr** (2024 alone: £1.90bn), i.e. **£57 per household-year** — roughly 50% higher than R1's figure. R1's direction is right and their point is strengthened, not weakened.
- The levy falls on **all** bill-payers, including sub-Band-C low-income households who never receive a measure. Because LILEE's income arm is net of modelled fuel costs, the levy pushes the indicator **up** on the income arm while retrofits push it **down** on the efficiency arm: the indicator nets two opposing arms of the same policy.
- **'The distributional side is unambiguous' is withdrawn.** The net distributional effect is the delivery gradient minus the levy incidence, and this design cannot sign it (per-decile incidence needs consumption-by-income-decile data — see BLOCKERS).
