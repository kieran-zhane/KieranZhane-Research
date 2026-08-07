# UK-11 Results — "Do Retrofits Pay Their Way?"

> ## Rev 5 WITHDRAWAL — read this before anything below it
>
> **Date** 2026-08-07. **Source** `attacks/ENVELOPE-CHECK.md`, computed by
> `attacks/envelope_check.py` on `_shared-tools/candidate_space.py` v1.0.
> **Everything below this box that treats the clean-controls interval as a
> bound on the specification family is WITHDRAWN.** The estimates themselves
> reproduce exactly; it is the bound reading of them that fails.
>
> **What was claimed.** That the deepest effect the clean-controls interval
> admits is **0.300 pp**, below the 0.87 pp floor of the reclassification
> band, so the published local rate registers less than the minimum
> mechanical reclassification local delivery would produce.
>
> **What the specification family actually admits.** The four dimensions
> `code/v2/a2_interval.py` varies were derived from that file by AST
> inspection: 7 pre-determined control subsets, 3 treatment definitions,
> 6 windows, 2 weightings. Product **252 cells, all admissible, all
> computable, all computed.** Every extreme below is quoted with the cell
> that produced it, controls · treatment · window · weighting.
>
> | Family | Extreme | Value | Winning cell |
> |---|---|---|---|
> | 252 cells (all pre-determined subsets) | min b | **−4.9987** (se 1.1325, p 1.4e−05) | `hh_census2021` · `cum_eco_dec` · 2021–2024 · hh-weighted |
> | | max b | +2.7123 | `imd_avg_score` · `cum_eco_per1000_lag` · 2019–2022 · hh-weighted |
> | | min L | **−7.2185** | `hh_census2021` · `cum_eco_dec` · 2021–2024 · hh-weighted |
> | | max U | +4.2451 | `imd_avg_score` · `cum_eco_per1000_lag` · 2019–2022 · hh-weighted |
> | 72 cells (§5.2's own clean controls) | min b | **−1.3814** (se 0.4658, p 0.0033) | `imd_avg_score`+`region` · `cum_eco_dec` · 2021–2024 · hh-weighted |
> | | max b | +1.0807 (se 0.4270, p 0.0119) | `hh_census2021`+`imd_avg_score`+`region` · `cum_eco_per1000_lag` · 2019–2022 · hh-weighted |
> | | min L | **−2.2944** | `imd_avg_score`+`region` · `cum_eco_dec` · 2021–2024 · hh-weighted |
> | | max U | +1.9885 | `hh_census2021`+`imd_avg_score`+`region` · `cum_eco_dec` · 2019–2022 · hh-weighted |
> | 24 cells (+ this paper's own lagged stock) | min b | **−1.1884** (se 0.3803, p 0.0020) | `imd_avg_score`+`region` · `cum_eco_per1000_lag` · 2021–2024 · hh-weighted |
> | | min L | **−1.9338** | same cell |
>
> Counts: 97 of 252 significantly negative at 5%, 92 with b ≤ −0.87; 8 of 72
> significantly negative, 19 with L ≤ −0.87; 4 of 24 significantly negative,
> all four with b ≤ −0.87.
>
> **The published cell reproduces exactly**: `imd_avg_score`+`region` ·
> `cum_eco_per1000_lag` · 2019–2024 · unweighted → b = +0.0755, se = 0.1913,
> p = 0.6935, 95% CI [−0.2996, +0.4505], N = 1,776, 296 clusters. So does
> §6.4's own annual-flow concession (−1.0123, −0.9790, −0.9282, −0.8990).
> The harness is this paper's estimator on this paper's data.
>
> **The dimension that carries it is the window, and it was never varied.**
> Holding §5.2's controls and this paper's own lagged cumulative stock:
> 2019–2022 **+0.806** (p 0.033) unweighted and **+1.033** (p 0.012)
> hh-weighted; 2019–2023 +0.318 / +0.445; **2019–2024 (published) +0.075
> (p 0.694) / +0.129**; 2020–2023 +0.091 / +0.229; 2020–2024 −0.147 / −0.114;
> **2021–2024 −0.963 (p 0.005) / −1.188 (p 0.002)**. The published estimate
> is the mid-point of a monotone profile whose ends are significant at 5%
> with opposite signs.
>
> **The star, measured.** A one-at-a-time star through the published cell
> reaches 15 of 252 (5.95%) with range [−1.4041, +0.8059], and 10 of 72
> (13.9%) with range [−0.9633, +0.8059]. True minima sit outside by 3.595 and
> 0.418. The published 0.300 pp is not even a star extreme: it is the base
> cell's own lower limit, 1 of 252 cells.
>
> **Is the deepest cell real or selection?** The paper's own zero-effect
> construction (LA+year fitted values, σ = 1.0344, seed 0, 200 reps) says
> both. Over 72 cells the deepest lower limit −2.2944 is reached by 36.5% of
> zero-effect replications, which is why a max-over-cells limit should never
> have been published as a bound in either direction. Over 24 cells the depth
> is not selection noise: 0.5% of reps reach b ≤ −1.1884 and 3.5% reach
> L ≤ −1.9338. Neither reading rescues the bound.
>
> **What replaces it, and what does not.** The honest statement is that
> **this design cannot bound the metric effect.** It is NOT that the effect
> is probably small, and NOT a vaguer null. The band [0.87, 3.88] now lies
> *inside* what the family admits rather than clear of it, so it is neither
> excluded nor confirmed. The measurement argument is untouched and now
> carries the paper: the LILEE indicator cannot separate genuine welfare
> improvement from definitional reclassification, which is a definitional
> claim resting on the published construction of the indicator and the
> published methodology of the small-area model, not on the null.
>
> **Why this workspace missed it.** `code/v2/a2_interval.py` already
> enumerates these 252 cells and `results/v2_a2.json` already records the
> −7.218 lower limit. A2's admissibility gate applied a threshold calibrated
> for a *single* interval (`WEAK = 0.60`) to a *max-over-252-cells* statistic;
> under its own zero-effect control the max reached 2.31, the gate failed, and
> the attack was filed `UNTESTED (attack inadmissible)`. The gate was wrong,
> not the sweep.
>
> **Known blind spots** (`ENVELOPE-CHECK.md` §10): only six files were
> parsed; `code/05_redteam.py` could not be audited because
> `candidate_space.py` raises `TypeError` rather than `DiscoveryError` on its
> module-level `hdr = None` (a bug in the shared tool, reported there); three
> of the four dimensions are runtime-derived; and one treatment level known to
> be missing, `eco_flow_per1000_lag` at `code/03_analysis.py:104`, would widen
> the space. **252 is a lower bound on the true space.**

**Rev 4 — post-round-2 computations** (second G5 red team: three fresh
*Ecological Economics* referees; see `manuscript/red-team/round2-*` and
`05-paper-workspaces/ADJUDICATIONS.md` **§A6 and §A7**, both binding.
Round-2 R2 (econometrician) re-estimated Table 4 by independent full-dummy
least squares — all five coefficients reproduced exactly — regenerated both
JSONs and all four figures byte-identically, and attacked the null with an
adversarial Monte Carlo, a pairs-cluster bootstrap and a clean-controls
specification. **The null survived every attack.** Sections O–V below are
new computations in `code/06_round2.py`; every referee-asserted number was
recomputed independently rather than adopted, with AGREE/DISAGREE verdicts
in `data/processed/round2_summary.json` → `round2_referee_crosschecks`
(18 checked, 17 AGREE, 1 DISAGREE — a Monte Carlo calibration difference
that does not touch the inference; see Section R).

> ## Rev 4 headline change — read before citing anything below
>
> **The headline null now rests on CLEAN CONTROLS, not the full battery.**
> The Rev 3 battery conditioned on baseline (2019) fuel poverty × year. That
> control is **treatment-exposed**: **55.3%** of the Dec-2025 ECO stock
> (2,012,689 of 3,641,293 measures) **predates the 2019 "baseline"**, and
> corr(stock₂₀₁₈, fp₂₀₁₉) = **0.501**. If the metric effect this paper tests
> for exists, fp₂₀₁₉ embeds it. Conditioning on it is conditioning on a
> treatment-affected variable — a bad control, by the paper's own method.
>
> The specification the Rev 3 battery skipped uses **pre-determined controls
> only** (region × year FE + IMD 2019 × year; a boiler cannot move IMD 2019,
> which is built from 2015–2018 data):
>
> **b = +0.075, se = 0.191, p = 0.694, 95% CI [−0.300, +0.451]**
> (Section O; N = 1,776, 296 clusters). **This is the Rev 4 headline null.**
>
> **The +0.585 "signature of convergence" claim is WITHDRAWN** (§A7.2). It is
> what a noise-laden, treatment-exposed baseline control produces under
> several DGPs, only one of which is convergence. Baseline-FP × year is
> retained in the table as a **flagged diagnostic**, not as a control.
>
> **The null is a result, and is now shown to be one rather than asserted:**
> - The battery **absorbs 43.3% of the within-(LA,year) treatment variance
>   and leaves 56.7%**, and the treatment SE **falls** 0.315 → 0.173 — the
>   opposite of a no-variation artefact's signature (Section Q).
> - Adversarial Monte Carlo on the **real treatment paths**: a true
>   homogeneous −1.0 survives the battery at **−0.98**; a true effect
>   proportional to baseline FP (the worst case for collinearity) survives at
>   **−1.31**; and, added after the v2 adjudication, a true homogeneous effect
>   at the **conventional magnitude itself (−1.759)** survives at **−1.765 to
>   −1.771** across four calibrated confounder structures
>   (`results/v2_a3.json`, 200 reps each, seed 0). **Only the zero-effect DGP
>   reproduces the observed collapse** (Section R). The Rev 4 abstract's
>   phrase "a true effect of conventional magnitude" described a run that
>   imposed −1.0; it now describes a run that imposes −1.759.
>
> **[WITHDRAWN IN REV 5 — see the box at the top of this file. The paragraph
> below is retained as the record of what was claimed, not as a result. The
> exclusion fails at admissible cells: over §5.2's own 72 clean-controls
> cells the coefficient reaches −1.3814 (p 0.0033) with an interval reaching
> −2.2944 at `imd_avg_score`+`region` · `cum_eco_dec` · 2021–2024 ·
> hh-weighted, so the interval CONTAINS the band rather than sitting clear of
> it. The cumulative-stock retreat below is also false: the concession varied
> the treatment holding the window at 2019–2024; varying the window on the
> cumulative stock breaks it.]**
>
> ~~**The band is now used in its FALSIFIABLE direction** (§A7.3), and after the
> v2 adjudication it is stated on the interval rather than on a bootstrap
> count: the deepest effect the clean-controls interval admits is **0.300 pp**
> (full battery 0.164 pp), so every reclassification floor above 0.300 pp is
> outside it, including the 0.87 pp floor of the Section J grid. The published
> local rate registers **less than the minimum mechanical reclassification**
> local delivery would produce — an out-of-sample confirmation of the §5.1
> transmission model (Section S) — for the **cumulative-stock** treatment and
> not for the annual flow.~~ Band *containment*, as used in Rev 3 §6.4, is
> near-unfalsifiable and is demoted: the floor is a grid choice, not a
> computed bound.
>
> **The buried positives are reported and are NOT disposed of by the ceiling**
> (§A6, as corrected by the v2 adjudication). Under the full battery,
> `landlord_all` (+0.419, p = 0.018) and `landlord_accelerated_s21`
> (+0.344, p = 0.0007) **survive and are positive**; only the arrears margin
> collapses. The Rev 3 flag `K_arrears_survives_full_battery=False` was
> **true but partial**, and the manuscript generalised it to the whole table.
> Measured against the **dilution feasibility ceiling** at the population
> baseline (0.170 claims/1,000 pooled landlord) the survivors sit at 2.47×,
> 7.35× and 1.73×; since Section T itself adopts a treated baseline of 3× the
> population mean, only the s.21 margin at 7.35× is disposed of, and the
> infeasibility verdict is **WITHDRAWN for the pooled landlord and mortgage
> margins** (Section P). **The tenure channel does NOT explain them either**
> — see the correction to §A6 below.
>
> **The levy side is now SIGNED** (§A6 / round-2 R1 MAJOR 6): the ECO levy is
> **regressive under both bracketing pass-through assumptions** (Section V).
> Rev 3's "cannot sign it" is withdrawn for the levy arm; the *net* effect
> remains uncomputable.
>
> Sections B, C, F and G are retained **as computed** (they reproduce
> exactly) but are superseded in interpretation by H–V.

> ### Correction to ADJUDICATIONS §A6 — the tenure hypothesis is REFUTED
>
> §A6 adopted round-2 R2's resolution that the surviving positive possession
> coefficients are residual confounding "most plausibly tenure composition
> (ECO targets private-rented stock; s.21 exists only there), which the
> battery does not control", and directed: *"If a private-rented-share × year
> control absorbs the coefficient, say so and the finding is a targeting
> artefact. If it survives, the paper has a second, independent, positive
> result — and must report it as such."*
>
> **It was tested and it survives, essentially untouched.** Adding
> private-rented-share × year (Census 2021 TS054) to the battery moves the
> s.21 coefficient from **+0.344 (p = 0.0007) to +0.345 (p = 0.00018)** —
> i.e. not at all. Controlling for private *and* social rented share × year
> gives +0.319 (p = 0.00038). The pooled landlord margin behaves the same way
> (+0.419 → +0.417).
>
> **Neither branch of §A6's disjunction is what the data show.** The
> coefficient is not a tenure artefact (the control does nothing, and the v2
> A7 attack shows that control completely absorbs a calibrated pure-tenure
> coefficient of the same size, 0.3440 → 0.0004, before leaving the real one
> at 0.0013), but it is also not a creditable second finding: the s.21 margin
> is **7.35× the dilution feasibility ceiling**. For the pooled landlord
> (2.47×) and mortgage (1.73×) margins that disposal **does not hold** at the
> 3× treated baseline Section T adopts, and it is withdrawn there. The honest
> statement is narrower and less satisfying than either option §A6
> anticipated: **the s.21 margin is infeasible as a treatment effect, the
> pooled landlord and mortgage margins cannot be ruled out on feasibility
> grounds, and the specific confounder proposed to explain any of them is not
> the explanation.** They remain unexplained. This is reported, not resolved
> — Section P.

> ### v2 adjudication (2026-08-06) — what is tested and what is not
>
> `attacks/V2-ADJUDICATION.md` is binding on this file. Its result: **one
> claim certified, one overturned, five untested, plus two abstract clauses
> that failed on this workspace's own record with no attack at all.** An
> independent rebuild (statsmodels OLS on explicit dummies, LA-clustered, from
> the raw workbooks) reproduced **every load-bearing number exactly** — the
> conventional −1.7587 (se 0.3148), the clean-controls +0.0755, the full
> battery +0.1753, 56.74% retention, r = 0.6967, the ceilings and their
> ratios, and the 5.807% treated share. Nothing in the arithmetic is wrong.
>
> | Attack | Claim | Status |
> |---|---|---|
> | A1 | band exclusion | **UNTESTED** (true-world control fails at 0.820) |
> | A2 | the headline null and its interval | **UNTESTED** (0 of 200 reps meet SURVIVES) |
> | A3 | only a zero-effect process | **UNTESTED** (false-world control fails) |
> | A4 | positives infeasible as treatment effects | **OVERTURNED**, withdrawn for 2 of 3 margins |
> | A5 | the 49–245% range | **UNTESTED** (threshold unreachable on its own grid) |
> | A6 | strongly targeted, r = 0.70 | **UNTESTED** (true-world control fails at 0.254) |
> | A7 | the tenure hypothesis is refuted | **CERTIFIED** |
>
> **Six of seven registered claims therefore carry no admissible test, and the
> one certified claim is a supporting one.** UNTESTED is not the same as
> false and not the same as true. The repairs applied to this file, the
> manuscript, `BLOCKERS.md`, `manuscript/response-to-reviewers.md`,
> `manuscript/visual-abstract.py` and `code/06_round2.py` are items 1 to 9 of
> the adjudication's required-changes table; `code/v2/a4_a5_ceiling.py` was
> corrected for the T4.3 column slice and the England-only TS054 denominator
> (m\* moves under 1%, no verdict moves).

All numbers below were computed by the pipeline in `code/` running on the raw
files listed in `data/raw/MANIFEST.md` (Sections A–N on 15–16 July 2026;
Sections O–V on 16 July 2026). Nothing is simulated **except** the Monte
Carlo outcomes in Section R, which are explicitly labelled as simulated and
are generated on the **real, observed treatment paths** — the treatment is
never simulated. Reproduce with:

```
.venv/bin/python code/01_download.py   # downloads all raw data, writes manifest
.venv/bin/python code/02_clean.py      # builds LA(2023) x year panel
.venv/bin/python code/03_analysis.py   # Rev 2 results (analysis_summary.json)
.venv/bin/python code/05_redteam.py    # Rev 3 results (redteam_summary.json)
.venv/bin/python code/06_round2.py     # Rev 4 results (round2_summary.json)
.venv/bin/python code/04_figures.py    # Figure_1..5 at 300 dpi
```

*(`04_figures.py` reads `redteam_summary.json` for Figure 4 and both JSONs
for Figure 5, and `06_round2.py` reads `redteam_summary.json`, so the order
above matters. All three JSON outputs are deterministic — seeded bootstraps
and a seeded Monte Carlo, verified byte-identical across re-runs.)*

**Rev 4 re-run status.** The whole pipeline was re-run end to end.
`analysis_summary.json` and Figures 1–3 regenerate **byte-identical** to Rev
3. `redteam_summary.json` and Figure 4 **change**, in two places only, both
intended: the `hdfe()` degrees-of-freedom fix (Section H note) and the Table 6
two-way FWL correction (Section I). `round2_summary.json` and Figure 5 are new.

**Rev 4 dependency addition:** `pypdf` (methodology-document verification,
Section U). `requirements.txt` updated.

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
- **Figure_4.png** (new in Rev 3; SEs updated in Rev 4) — *The estimated
  metric effect does not survive controls for regional and attribute-profile
  trends.* Estimated effect of +100 cumulative ECO measures per 1,000
  households on the official (LILEE) fuel-poverty rate, England LADs, LILEE
  data years 2019–2024, under five specifications: LA + year FE (the
  conventional estimate, −1.76 pp); + region × year FE (−0.92 pp); + IMD 2019
  × year (+0.11 pp, n.s.); + baseline fuel poverty × year (+0.59 pp); and the
  full battery (+0.18 pp, n.s.). Bars are 95% confidence intervals from
  LA-clustered standard errors; filled markers are significant at 5%.
  *Rev 4:* regenerated with the corrected `hdfe()` dof (two CIs are ~0.3%
  narrower; nothing else moves). *Rev 5 (2026-08-07): the label fix declared
  in Rev 4 had never reached the PNG.* `code/04_figures.py` L198 still
  hard-coded the withdrawn tick label
  `"LA + year FE\n(published headline)"`, so the rendered figure, and the
  copy embedded in `manuscript/UK11.docx`, still carried that withdrawn
  string. The source line is now `"(conventional estimate)"` with a
  do-not-reinstate comment, and both the PNG and the .docx are rebuilt from
  it. Nothing has been published; the Rev 3 label read as a
  prior-publication claim (round-2 R2 Minor 3, R3).
- **Figure_5.png** (new in Rev 4; **rebuilt in Rev 5**) — *The clean-controls
  specification family overlaps the reclassification band.* Same estimand and
  units as Figure 4, under four single specifications estimated over 2019–2024:
  the conventional estimate (−1.76 pp); + region × year FE (−0.92 pp); the
  clean-controls headline **cell** (region × year FE + IMD × year,
  pre-determined controls only: +0.08 pp, p = 0.69); and the full battery
  (+0.18 pp, n.s.). **A fifth column, new in Rev 5, is not a specification but
  the family**: the coefficient range over all 72 admissible clean-controls
  cells, −1.38 to +1.08, drawn as a box, inside a whisker marking the deepest
  and shallowest interval limits any admissible cell reaches, −2.29 and +1.99.
  The shaded region is the pure-reclassification accounting band (0.87–3.88 pp,
  sign-flipped). *Rev 4 claimed both null intervals lay entirely above the
  band; that reading is WITHDRAWN.* The family overlaps the band, so these
  statistics neither exclude nor confirm pure reclassification. The family
  numbers are read at draw time from `attacks/envelope_check.json`, so the
  figure cannot drift from the envelope check. Bars on the four single
  specifications are 95% CIs from LA-clustered SEs.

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
| LA + year FE (conventional estimate) | -1.7587 | 0.3146 | 0.0000 | **significant** |
| + region × year FE | -0.9198 | **0.2219** | 0.0000 | **significant** |
| + IMD 2019 × year | +0.1062 | 0.3253 | 0.7443 | not significant |
| + baseline (2019) fuel poverty × year | +0.5851 | 0.2691 | 0.0305 | **DIAGNOSTIC ONLY — treatment-exposed control (Rev 4, §A7.2)** |
| **Clean controls** (region × year + IMD × year) — **Rev 4 headline** | **+0.0755** | **0.1913** | **0.6935** | **not significant** |
| Full battery (region × year + IMD × year + baseline FP × year) | +0.1753 | **0.1732** | 0.3123 | not significant |

**Rev 4 correction — `hdfe()` degrees-of-freedom bug (§A7.5, round-2 R2
Minor 1).** The absorbed-parameter count was
`Σ levels − (n_groups − 1)`, which assumes the FE incidence graph has **one
connected component**. That is right for LA + year (every LA appears in
every year) but **wrong for LA + region × year**: a region × year cell only
connects authorities *within its own region*, so the graph has **nine**
components — one per government office region. The true absorbed count is
296 + 54 − 9 = **341**, not 349. `K_total` was overcounted by 8, inflating
the dof correction and the SEs by ≈ 0.3%. **Fixed** (`n_fe_components()`,
union-find over the FE levels). Nothing moves materially and nothing
changes sign or significance: the two affected SEs go 0.2225 → **0.2219**
(row 2) and 0.1737 → **0.1732** (row 5), and the component count is now
exported as `n_fe_components` on every estimate. Direction was conservative,
but a hand-rolled estimator carrying the paper's central claim must be
right. **My corrected SEs now match round-2 R2's independent exact-rank
values (0.2219, 0.1732) exactly.** The Rev 3 baseline row is unaffected
(LA + year genuinely has one component, absorbed = 301).

**Rev 4 — the Rev 3 reading of row 4 is WITHDRAWN.** Rev 3 read the
+0.585 sign flip as "what convergence/mean-reversion by baseline level,
rather than local delivery, produces". That is one DGP among several that
produce it, and the control generating it is itself treatment-exposed
(Section O): 55.3% of the Dec-2025 stock predates the 2019 baseline, and
corr(stock₂₀₁₈, fp₂₀₁₉) = 0.501. Row 4 is retained as a **flagged
diagnostic** and is not interpretable as evidence of convergence. The
headline moves to the clean-controls row (Section O).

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
- **The two estimators do not weight the same LAs.** Computed TWFE weights (share of the regressor's residual variance after **two-way (LA and year) FWL partialling**): always-treated **72.0%**, treated cohorts **9.0%**, never-treated **19.0%**. So TWFE is dominated by precisely the LAs the CS design drops, while the CS ATT describes mid-intensity, late-onset adopters. 'Corroboration' between them was never an apples-to-apples comparison.

> **Rev 4 correction — Table 6's weight column (§A7.4, round-2 R2 MAJOR 5).
> Two of three published cells failed to reproduce under their own label.**
> Rev 3 reported "share of TWFE regressor variance" as **72.4 / 23.2 / 4.4**
> (always-treated / cohorts / never-treated), computed from **within-LA
> demeaning only**. But the TWFE estimator's FWL weights come from **two-way**
> residualisation — LA *and* year. The year FE absorb the common national
> growth of the cumulative ECO stock, which is large and which the Rev 3
> figure left in the regressor. Correct two-way partialling gives
> **72.0 / 9.0 / 19.0**.
>
> | CS class | Rev 3 (within-LA only) — **superseded** | **Rev 4 (two-way FWL)** |
> |---|---|---|
> | Always-treated (EXCLUDED by CS) | 72.4% | **72.0%** |
> | Treated cohorts (the CS ATT sample) | 23.2% | **9.0%** |
> | Never-treated (CS controls) | 4.4% | **19.0%** |
>
> **The 72.4% headline and the qualitative claim survive** — 72.0% vs 72.4%,
> and TWFE remains dominated by exactly the authorities the group-time design
> excludes, which is the point the paper makes with this table. **The
> companion cells do not survive**: the cohorts' weight falls by a factor of
> ~2.6 and the never-treated's rises by a factor of ~4.3. Both Rev 3 cells
> were artefacts of incomplete partialling. My recomputation reproduces
> round-2 R2's independent two-way figures (72.0 / 9.0 / 19.0) to within
> 0.04 pp on every cell. The superseded column is retained in
> `redteam_summary.json` under
> `I_twfe_weight_by_class_within_LA_only_superseded` so the error is
> auditable rather than erased. Propagate to the manuscript's Table 6, §6.3
> and §8.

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

The paper's central adjective ('partly by definition') quantified for the first time, from published delivery totals plus two share parameters that are **not** published (the ECO band-crossing share `s`, entered as a labelled grant-scheme analogue, and the pre-treatment LILEE share `f`, entered as a grid), with stated assumptions.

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

**But it does not survive the symmetric test.** Subjecting the arrears result to the *same* battery that killed the metric headline (Section H) drives it to **+0.0758** (p = 0.566). Under region × year FE alone it is already insignificant (+0.113, p = 0.347). Reporting the decomposition as a hardship finding while the metric result was held to a stricter standard would be exactly the asymmetry R3 criticised, so the arrears margin is reported as **fragile and not a finding**.

> ### Rev 4 — the "fragile" label was applied to the wrong scope (§A6). READ THIS BEFORE USING THE TABLE ABOVE.
>
> Rev 3 exported a single boolean, `K_arrears_survives_full_battery = False`,
> and the manuscript generalised it to the whole table. **The flag was true
> but partial.** It described the *arrears* margin. It was not true of the
> table: under the same battery, **two other margins survive, both
> positive**.
>
> | Margin (`K6_*_full_battery`) | coef | p | Rev 4 verdict |
> |---|---|---|---|
> | Landlord, arrears-only | +0.076 | 0.565 | **collapses** |
> | **Landlord, pooled** | **+0.419** | **0.018** | **survives — positive** |
> | **Accelerated / s.21 (no-fault)** | **+0.344** | **0.0007** | **survives — positive** |
> | Mortgage | +0.064 | 0.027 | **survives — positive** |
>
> Applying "fragile" to margins that *survived* is the same asymmetry the
> paper exists to criticise, and it is fatal to a paper whose authority is
> evidential hygiene. **A "fragile"/"null" label must be applied per-margin,
> never per-table, and a boolean summary flag must name its scope.**
>
> **Fixed in Rev 4.** The flag is renamed
> `K_arrears_ONLY_margin_survives_full_battery_negative`, and every margin
> now gets an explicit exported verdict under
> `K_full_battery_verdict_by_margin`. The surviving positives are
> interpreted — not buried and not celebrated — in **Section P**: all three
> exceed the dilution feasibility ceiling at the population baseline, but
> after the v2 A4 overturn only **s.21 (7.35×)** clears the 3× treated
> baseline this file adopts in Section T, so **only s.21 is infeasible as a
> treatment effect**; pooled landlord (2.47×) and mortgage (1.73×) are
> unexplained rather than disposed of. Note that no one lied and the pipeline
> did exactly what it was told: a true statement about a subset became a false
> statement about the set. That is the programme-level lesson, and the v2
> overturn is the same lesson at one remove — a disposal computed at one
> baseline was reported as if it held at every baseline the same file calls
> plausible.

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
- **'The distributional side is unambiguous' is withdrawn.** The net distributional effect is the delivery gradient minus the levy incidence, and this design cannot sign the **net** effect (benefit incidence at household level is unavailable in open data — see BLOCKERS).
- **[SUPERSEDED IN REV 4 — Section V]** The Rev 3 statement that the *levy arm* could not be signed without Living Costs and Food Survey / NEED data was **wrong, and conceded**: round-2 R1 (MAJOR 6) was right that the ONS **Family Spending decile tables** are published under OGL — the same licence class as every other source in this pipeline — and permit a first-order incidence calculation with no microdata access. Section V computes it. **The levy is regressive under both bracketing pass-through assumptions.** Only the *net* claim remains uncomputable.

---

# Rev 4 — post-round-2 computations (Sections O–V)

Produced by `.venv/bin/python code/06_round2.py` → `data/processed/round2_summary.json` (deterministic: re-runs are byte-identical). Figure_5.png is produced by `code/04_figures.py`. Implements ADJUDICATIONS §A6 and §A7.

**Posture.** The round-2 econometrician attacked this paper's null with independent estimation, independent inference and adversarial simulation, and the null won. A null defended this way is a *result*. Rev 4's job is to make the defence as rigorous as the paper's own standards demand — and to fix the four things round-2 found wrong. Every referee-asserted number below was recomputed, never adopted: **18 cross-checks, 17 AGREE, 1 DISAGREE** (Section R).

## O. The clean-controls headline — baseline fuel poverty is a BAD CONTROL (§A7.1)

### O1. The contamination, verified

The Rev 3 battery conditioned on the 2019 fuel-poverty rate × year, calling 2019 the "baseline". But ECO has run since 2013, so the "baseline" is measured *after most of the treatment*:

| Quantity | Computed | R2 stated | Verdict |
|---|---|---|---|
| England cumulative ECO stock to **Dec 2018** | **2,012,689** | 2,012,689 | — |
| England cumulative ECO stock to **Dec 2025** | **3,641,293** | 3,641,293 | — |
| **Share of the Dec-2025 stock predating the 2019 "baseline"** | **55.27%** | 55.3% | **AGREE** |
| **corr(stock₂₀₁₈ per 1,000 hh, fp₂₀₁₉)**, n = 296 | **0.5008** | 0.501 | **AGREE** |

Both figures verify. **If the metric effect this paper tests for exists, fp₂₀₁₉ embeds it.** Conditioning on baseline-FP × year is therefore conditioning on a treatment-affected variable — a bad control by the paper's own method. Quarantining treatment-contaminated evidence is this paper's whole thesis; it cannot exempt its own tightest specification.

### O2. The specification the Rev 3 battery skipped

**Region × year FE + IMD 2019 × year.** Both controls are **pre-determined** with respect to ECO delivery: IMD 2019 is built from 2015–2018 income/employment/education data (a boiler cannot move it), and region is fixed by geography. No treatment-exposed regressor enters.

| | Computed | R2 stated | Verdict |
|---|---|---|---|
| **b** (pp per +100 measures/1,000 hh) | **+0.0755** | +0.0755 | **AGREE** |
| **se** | **0.1913** | 0.1913 | **AGREE** |
| **p** | **0.6935** | 0.694 | **AGREE** |
| **95% CI** | **[−0.300, +0.451]** | [−0.30, +0.45] | **AGREE** |

N = 1,776; 296 clusters; 341 absorbed parameters across **9 FE components**.

**The null stands on clean controls alone, with 91% of the full battery's precision** (se 0.1913 vs 0.1732). **This is the Rev 4 headline.** The full battery is retained with its baseline-FP arm explicitly flagged as treatment-exposed.

**What the CI admits, stated plainly, and what it does not.** The clean-controls interval at the **published cell** admits effects to **−0.29956 pp** per 100 measures/1,000 hh (0.29956 / 1.759 = 1/5.87; a sixth would be 0.29317, which that interval does not support, v2 adjudication item 4). **Rev 5: this is a property of one cell and was wrongly carried as a family bound.** Over the 72 cells of §5.2's own clean-controls definition the deepest admitted effect is **2.2944 pp** at `imd_avg_score`+`region` · `cum_eco_dec` · 2021–2024 · hh-weighted, not 0.300. The phrase "a fifth of the conventional estimate" is withdrawn wherever it appears. A null quoted with its interval is still only a null at its own cell; the family here is not null, with 8 of 72 cells significantly negative.

## Q. The null is not a no-variation artefact (§A7.1)

If the battery had absorbed the treatment variation itself, "no effect" would mean "no identifying variation left". Residualise the **treatment** on each specification's full control set and measure what survives:

| Specification | sd(residualised treatment) | share of baseline **variance** retained | treatment se |
|---|---|---|---|
| Baseline (LA + year FE) | 0.1646 | 100.0% | 0.3146 |
| + region × year FE | 0.1388 | 71.1% | 0.2219 |
| **Clean controls** (region × year + IMD × year) | 0.1245 | **57.2%** | 0.1913 |
| **Full battery** | **0.1240** | **56.7%** | **0.1732** |

| Quantity | Computed | R2 stated | Verdict |
|---|---|---|---|
| Variance **absorbed** by the full battery | **43.26%** | 43.3% | **AGREE** |
| Variance **retained** | **56.74%** | 56.7% | **AGREE** |
| sd(treatment), baseline | **0.1646** | 0.1646 | **AGREE** |
| sd(treatment), full battery | **0.1240** | 0.1240 | **AGREE** |
| Treatment SE, baseline → full battery | **0.315 → 0.173** | 0.315 → 0.174 | **AGREE** |

**The battery leaves 56.7% of the identifying variance, and the treatment SE FALLS by 45%.** The controls remove far more *outcome* noise than *treatment* variation. A specification that had destroyed the identifying variation would show the SE **rising**; this one nearly halves it. The null is not a no-variation artefact. **This diagnostic is four lines of code and must be reportable** — it is the difference between "no evidence of effect" and "evidence of no effect".

## R. Adversarial Monte Carlo on the real treatment paths (§A7.1)

Would the battery kill a *true* effect of the conventional estimate's magnitude? Simulate outcomes on the **observed treatment paths** (x is never simulated) under known DGPs:

**y_it = α_i + δ_t + β_i·x_it + γ_t·bfp_i + ε_it**

α_i, δ_t, γ_t and σ(ε) are **calibrated by least squares on the real outcome** (LA FE + year FE + year × baseline-FP); β is then imposed. σ(ε) = **1.0344 pp**; the calibrated convergence loadings γ_t on baseline FP run 0 (2019) → −0.145 → −0.176 → −0.321 → −0.505 → **−0.638** (2024) — i.e. the convergence-on-baseline channel is real, strong and concentrated in 2023–24, exactly as the confounding story requires. 200 replications per DGP, seed 20260716.

| DGP | true β̄ | TWFE | clean controls | **full battery** |
|---|---|---|---|---|
| **Zero effect**, convergence only | 0.00 | **−2.214** | −0.188 | **−0.008** |
| **Homogeneous β = −1.0** | −1.00 | −3.200 | −1.160 | **−0.978** |
| **Heterogeneous β ∝ baseline FP** (mean −1.0) | −1.00 | −3.593 | −1.507 | **−1.313** |

| Quantity | Computed | R2 stated | Verdict |
|---|---|---|---|
| Homogeneous −1.0 survives the battery at | **−0.978** | −0.989 | **AGREE** |
| Heterogeneous (∝ baseline FP) survives at | **−1.313** | −1.318 | **AGREE** |
| Zero-effect DGP, full battery | **−0.008** | +0.011 | **AGREE** |
| Zero-effect DGP, **TWFE** | **−2.214** | −0.838 | **DISAGREE** |

**Which DGP reproduces the OBSERVED collapse?** Observed full battery = +0.175; observed TWFE = −1.759.

| DGP | z of observed full-battery vs DGP | verdict |
|---|---|---|
| **Zero effect** | **+0.93** | **consistent** |
| Homogeneous −1.0 | +5.84 | **REJECTED** |
| Heterogeneous ∝ baseline FP | +8.04 | **REJECTED** |

**A true homogeneous effect of −1 survives the battery essentially undamaged (−0.98). A true effect concentrated in high-baseline authorities — the configuration most collinear with the controls, i.e. the worst case — survives at −1.31, with its magnitude intact. Only the zero-effect DGP reproduces the observed pattern.** The observed collapse is therefore **evidence of absence** of an LA-level association, not absence of evidence.

### R2 (v2 item 1). The conventional magnitude itself, −1.759, imposed

The Rev 4 abstract said the simulation "recovers a true effect of conventional magnitude". **It imposed −1.0 against a conventional −1.759 — 57% of the magnitude the word names**, which §6.2 of the manuscript stated plainly and the abstract did not. No attack was needed to find this. It is repaired by running the magnitude, not by softening the word (`code/v2/a3_monte_carlo.py`, 200 reps per DGP, seed 0, nuisance recalibrated by least squares per confounder structure; `results/v2_a3.json`):

| Confounder structure in the DGP | σ(ε) | full battery, mean over 200 reps | share inside the observed interval |
|---|---|---|---|
| baseline FP × year | 1.0344 | **−1.7693** | 0.000 |
| region × year | 0.6757 | **−1.7658** | 0.000 |
| IMD × year | 1.1843 | **−1.7708** | 0.000 |
| baseline FP and region × year | 0.5717 | **−1.7647** | 0.000 |

**A true homogeneous effect at the conventional magnitude survives the full battery at −1.765 to −1.771 under every confounder structure, and none of the four lands inside the observed interval in a single replication.** The abstract's sentence is now true of a run the paper cites. The v2 machinery reproduces the paper's own Section R processes as special cases (homogeneous −1.0 under bfp × year returns −1.010 against the paper's −0.98; baseline-FP-loaded returns −1.314 against −1.31), so this is the same object estimated twice, not two different exercises.

### The one DISAGREE, stated honestly

**R2's zero-effect DGP produces a TWFE of −0.838; mine produces −2.214.** Neither hits the observed TWFE (−1.759): R2's undershoots it by about half, mine overshoots by about a quarter. This is a **calibration difference in an unobserved object** — the strength of the convergence-on-baseline channel — not a substantive disagreement. Mine is calibrated by least squares on the real outcome rather than by assumption, which is why it loads that channel more heavily.

**It does not touch the inference.** What discriminates the DGPs is the *full-battery* coefficient, and there both implementations agree closely (R2 +0.011, mine −0.008, observed +0.175). If anything my calibration is **the more adversarial of the two**: a stronger convergence channel gives the battery more to absorb and gives a true effect more opportunity to be destroyed — and a true −1.0 still survives it at −0.98. Recorded as `R_disagreement_with_r2`.

## S. The band-EXCLUSION result, stated on the interval (§A7.3, v2 item 2)

If the LA-published rate mechanically registered local band-crossings, **the LA-level coefficient could not be smaller in magnitude than the band's floor**. Read it off the analytic interval, with a pairs-cluster bootstrap (B = 999, authorities resampled with replacement and **re-labelled as distinct clusters**, seed 11) as a check on the covariance rather than as a second test:

| | **Full battery** | **Clean controls** |
|---|---|---|
| Analytic b (se) | +0.1753 (0.1732) | +0.0755 (0.1913) |
| Bootstrap se | **0.1750** | 0.1832 |
| Bootstrap percentile CI | **[−0.143, +0.557]** | [−0.253, +0.465] |
| Draws below zero | 135 / 999 (13.5%) | 331 / 999 (33.1%) |
| Draws at or below the band floor (−0.87) | 0 / 999 | 0 / 999 |
| **Deepest effect the interval admits (analytic)** | **0.164 pp** | **0.300 pp** |

**v2 correction (adjudication item 2).** The draw-count row is retained as a
record but is **no longer used as an exclusion test**: under a true zero at the
paper's own calibrated σ, 18.0% of replications put at least one draw at or
below the floor, so `0 of 999` is not reproducible in worlds where the claim is
true (`results/v2_a1.json`). What the bootstrap establishes here is that its
standard errors bracket the analytic ones (0.1832 vs 0.1913 clean; 0.1750 vs
0.1732 battery), i.e. the covariance check. That covariance check stands, and
is all this bootstrap establishes.

**Rev 5 WITHDRAWAL.** ~~The exclusion is stated on the interval instead:
B\* = 0.2996 pp is the deepest effect any of the four limits admits, so every
reclassification floor above 0.300 pp lies outside — including the 0.87 pp grid
floor.~~ Both rows above are properties of **two cells** of a **252-cell**
family, and the "four limits" are four cells, not four families. Over the 72
cells satisfying §5.2's own clean-controls definition the deepest limit is
**−2.2944** at `imd_avg_score`+`region` · `cum_eco_dec` · 2021–2024 ·
hh-weighted, whose coefficient is −1.3814 (se 0.4658, p 0.0033). 19 of those 72
cells have L ≤ −0.87. The reclassification floor is **not** excluded. See the
Rev 5 box at the top of this file.

| Quantity | Computed | R2 stated | Verdict |
|---|---|---|---|
| Bootstrap draws ≤ −0.87 (full battery) | **0 of 999** | 0 of 999 | **AGREE** |
| Bootstrap se (full battery) | **0.1750** | 0.1757 | **AGREE** |
| Share of draws below zero | **13.5%** | 13.8% | **AGREE** |

**WITHDRAWN IN REV 5.** ~~The data REJECT the hypothesis that the published local rate registers even the minimum mechanical reclassification from local delivery. The local rate registers **less than** minimum mechanical reclassification. This is an out-of-sample confirmation of the §5.1 transmission model.~~ The rejection was computed at one cell and asserted over a family; over §5.2's own 72 clean-controls cells it fails, and 19 of them have lower limits at or below −0.87. The §5.1 transmission model is **not** confirmed out of sample here. It rests on the published methodology of the small-area model, which states that LA rates are predicted from static attributes constrained to regional totals, and that documentary basis is unaffected. What survives from this section: the analytic and bootstrap inferences bracket each other (0.173 vs 0.175), so the covariance does not depend on the hand-rolled vcov, and Section Q's over-absorption diagnostics hold at the headline cell.

**The v2 conditions were the right instinct and the wrong shelter.** (1) The withdrawn sentence was conditioned on the **cumulative-stock** treatment because on the **annual flow**, inside the paper's own control space over 2019–2024, the four cells return lower limits of **−1.012, −0.979, −0.928 and −0.899**, all below the 0.87 floor (`results/v2_a2_cells.csv`). That concession varied the **treatment** while holding the **window** at 2019–2024. Varying the window instead, on the cumulative stock, breaks the claim on **both** cumulative definitions: at 2021–2024 the clean-controls coefficient is −0.963 (p 0.005) unweighted and −1.188 (p 0.002) hh-weighted on the lagged stock, and −1.3814 (p 0.0033) on the contemporaneous stock. The retreat to "it holds for the cumulative stock, the treatment used throughout" is therefore also withdrawn. (2) The band's floor rests on an **unpublished** pre-treatment share `f`; that remains true and is now the surviving point rather than a caveat on an exclusion.

### Containment is near-unfalsifiable, and so, it turns out, is exclusion (stated against our own interest)

Rev 3 deployed the band in its **containment** direction (§6.4: "the −1.76 headline lies inside the band"). **That use is weak and close to irrefutable.** The band spans a factor of **4.5**, and **its floor is a grid choice** (s = 0.3, f = 0.5 — the lowest cell of a sensitivity grid we chose), not a computed bound. With s = 0.2 or f = 0.3 the floor drops toward ~0.3, and then essentially any conventional estimate in this literature would be "inside" it. Containment is demoted to an illustrative magnitude comparison.

**WITHDRAWN IN REV 5.** ~~Exclusion is falsifiable and is the result to lead with. The exclusion result is not an artefact of a conveniently high grid floor — it is established at the floor the grid actually produces, and three of the paper's own estimates fall below that floor.~~ Exclusion was indeed the falsifiable direction, and it was falsified: not by a lower floor but by admissible cells of the paper's own specification family whose coefficients are deeper than the floor and whose intervals contain the band. The three estimates listed as falling below the floor are three cells of 252. **Neither containment nor exclusion is the result to lead with.** The result to lead with is that the family admits both, so these statistics cannot adjudicate, and the measurement argument carries the paper instead.

Wording (round-2 R2 Minor 3, R3): **"statistically indistinguishable from pure definitional reclassification" must go** from the abstract, Highlights and §6.4. The band has no sampling distribution; containment of a point estimate is arithmetic, not a test. "Quantitatively indistinguishable" is defensible; the CI-overlap statement ([−2.38, −1.14] lies inside the band) does hold.

## P. The buried positives — feasibility ceiling and the tenure channel (§A6)

### P1. The dilution feasibility ceiling

Under the paper's own dilution model, the **largest area-level effect any treated-household change can generate** is bounded by (treated share of stock) × (treated households' claim rate) — attained when every treated household's claim risk goes to zero. 100 measures/1,000 hh treats **58.07 homes per 1,000 households = 5.81% of the stock** (Section J).

| Margin | population baseline (/1,000) | **feasibility ceiling** (/1,000) | full-battery \|b\| | **m\* = × ceiling** | infeasible at the 3× treated baseline? |
|---|---|---|---|---|---|
| **Landlord (pooled)** | 2.92 | **0.1696** | 0.4188 | **2.47×** | **NO — WITHDRAWN (v2 A4)** |
| Landlord, arrears-only | 2.12 | 0.1229 | 0.0758 | 0.62× | no (and it collapses anyway) |
| **Accelerated (s.21)** | 0.81 | 0.0468 | 0.3436 | **7.35×** | **YES — retained** |
| **Mortgage** | 0.64 | 0.0372 | 0.0644 | **1.73×** | **NO — WITHDRAWN (v2 A4)** |

**Ceiling at the population baseline: 0.1696 claims/1,000** — R2 stated ~0.17. **AGREE.**

> **v2 A4 is ADMISSIBLE and OVERTURNED (adjudication item 3).** The ceiling
> scales with the treated group's own baseline, and **Section T of this same
> file adopts 3× the population mean as R1's case**, using it to withdraw the
> 245% headline. A coefficient below 3× the 1× ceiling is therefore feasible at
> a baseline this workspace already treats as plausible. Two of the three
> margins Rev 4 labelled infeasible fire on that test **on the ceiling the
> paper itself publishes**: pooled landlord at **2.47** and mortgage at
> **1.73**. On the ANALYST's independently derived ceiling (tenure-consistent
> denominators, England-only TS054) they are **3.08** and **1.52**. Either way
> the verdict moves. **The infeasibility disposal is WITHDRAWN for the pooled
> landlord and mortgage margins and RETAINED for s.21 only, at 7.35.**

**What that leaves.** A programme reaching ~5.8% of an area's stock cannot move an area-level claim rate by 7.35× the ceiling through *any* causal channel, so the **s.21** margin remains **infeasible as a treatment effect** and is residual confounding. The **pooled landlord (+0.419, p = 0.018)** and **mortgage (+0.064, p = 0.027)** coefficients are **not** disposed of by this arithmetic: they survive the battery, they are positive, they cannot be ruled out on feasibility grounds at a plausible treated baseline, and P2 shows tenure composition does not explain them either. They are **unexplained** — reported, not resolved, and not claimed as effects in either direction. Two of the three CS ATTs clear 5%: the mortgage ATT (−0.131, p < 0.001) is 3.5× its own ceiling and stays outside the 3× test, while the arrears ATT (−0.248, p = 0.041) is 2.0× its ceiling of 0.1229 and stays inside it.

### P2. The tenure channel — TESTED, and it does NOT explain them

§A6.3 directed: ECO targets private-rented stock; s.21 exists only there; the battery has no tenure control; **test it**. Added private-rented-share × year (Census 2021 TS054, Nomis NM_2072_1; 296/296 LAs matched, England mean PRS 19.4%, range 10.0–48.3%):

| Margin | full battery | **+ private-rented × year** | + private *and* social rented × year | clean controls + tenure × year |
|---|---|---|---|---|
| **Accelerated (s.21)** | +0.3436 (p = 0.0007) | **+0.3449 (p = 0.00018)** | +0.3194 (p = 0.00038) | +0.3612 (p = 0.00016) |
| Landlord (pooled) | +0.4188 (p = 0.018) | **+0.4172 (p = 0.019)** | +0.3661 (p = 0.027) | +0.4605 (p = 0.010) |
| Landlord, arrears-only | +0.0758 (p = 0.565) | +0.0745 (p = 0.583) | — | — |
| Mortgage | +0.0644 (p = 0.027) | +0.0640 (p = 0.015) | — | — |

> ### **The s.21 coefficient SURVIVES the tenure control, essentially untouched: +0.344 → +0.345.** The tenure hypothesis is REFUTED.

**Neither branch of §A6.3's disjunction is what the data show.** §A6 (adopting round-2 R2's resolution) proposed that the surviving positives are "most plausibly tenure composition". **They are not.** The control that was supposed to absorb them does nothing — the coefficient moves by 0.001 and becomes *more* significant. Controlling social rented share × year as well moves it only to +0.319.

**But s.21 is not a creditable second finding either**, because P1 stands independently *for that margin*: at **7.35× the feasibility ceiling**, no causal channel can produce it.

> **v2 A7 is ADMISSIBLE and the refutation is CERTIFIED (adjudication item 7),
> with the power demonstration the register asked for.** A control that does
> nothing proves nothing unless it can be shown to do something. Building a
> synthetic outcome in which the tenure channel is the only channel, scaled so
> the induced full-battery coefficient matches the observed **+0.3436**
> (achieved +0.3440), adding private-rented-share × year drives it to
> **+0.0004** — complete absorption — against the **0.0013** by which the same
> control moves the real coefficient (200 reps, seed 0, `results/v2_a7.json`).
> Every other TS054 category with power over the synthetic coefficient leaves
> the real one within 0.022. **Qualification to carry into the paper: the
> calibration scale is λ = −157.5**, so absorption is shown in a world where
> the tenure channel loads ~157× more strongly, with the opposite year profile,
> than least squares on the real data returns.

**The honest statement is narrower and less satisfying than either option §A6 anticipated:** the **s.21** margin is **infeasible as a treatment effect**, the **pooled landlord and mortgage** margins are **not disposed of** by the ceiling (v2 A4, P1 above), and **the specific confounder proposed to explain any of them is not the explanation**. They remain **unexplained** — plausibly differential post-2022 cost-of-living and eviction dynamics in high-delivery areas, which this design cannot separate. Reported, not resolved. The renoviction/displacement margin belongs in the future-work agenda as a live question, **not** as a finding this paper has evidence for in either direction.

## T. Re-basing the 245% arithmetic (§A7.6; round-2 R1 and R2 concur)

The 245% figure divides the required fall by the **all-tenure, all-household panel mean** (2.92/1,000). That equates treated households' baseline claim rate with the population average — which **the paper's own targeting result refutes** (r = 0.70 on IMD; eligibility via means-tested benefits; sub-Band-C dwellings). The required fall is presented as a **function of the treated-group baseline** instead:

**Landlord (pooled)** — area MDE 0.415/1,000 requires treated-household claims to fall by **7.14/1,000**:

| Treated-group baseline | = claims/1,000 | **required fall** | detectable by complete elimination? |
|---|---|---|---|
| 1× population mean (**the Rev 3 assumption**) | 2.92 | **244.6%** | no |
| 2× | 5.84 | 122.3% | no |
| **3× (R1's case)** | 8.76 | **81.5%** | **yes** |
| 4× | 11.68 | 61.2% | **yes** |
| 5× | 14.60 | 48.9% | **yes** |

**At 3× the population mean the required fall is 81.5%** — R1 stated ~82%. **AGREE.**

| Margin | required fall (/1,000) | at 1× | at 3× | at 5× |
|---|---|---|---|---|
| Landlord (pooled) | 7.14 | 244.6% | 81.5% | 48.9% |
| Arrears-only | 4.49 | 212.1% | 70.7% | 42.4% |
| Accelerated (s.21) | 4.36 | 541.4% | 180.5% | 108.3% |
| Mortgage | 1.39 | 216.9% | 72.3% | 43.4% |

**What survives and what does not.** The **qualitative conclusion survives every entry**: the design is grossly underpowered for any plausible effect, and the null is uninformative. **The specific "245%" headline does not survive**, and **"the design could not have detected the complete elimination of possession risk among treated households" is FALSE for the landlord margin at treated baselines ≥ 3× the mean** — not implausible for benefit-receiving social renters. Both appear in the abstract and Highlights and must be restated as: *"would require falls of roughly 49–245% of plausible treated baselines — implausible at any point in the range."*

### T2. The per-margin dilution factors are NOT all 5.81% (round-2 R1 MAJOR 5)

Landlord claims can only fall among the **renter** subset of treated households; mortgage claims only among the **owner-occupier** subset. From HEE 2025 ed **T4.3** (ECO block, 2013–2025, GB, 2,536,586 households of known tenure):

| Tenure of ECO recipients | share |
|---|---|
| **Owner-occupied** | **69.9%** |
| Rented (private) | 14.2% |
| Rented (social) | 15.9% |
| → **renter share** | **30.1%** |

- Effective treated share for the **landlord** margin: **1.75%** of stock (not 5.81%).
- Effective treated share for the **mortgage** margin: **4.06%** of stock (and only the *mortgaged* part of that).

**Correcting for the tenure mix makes both margins LESS detectable, not more: it strengthens the underpowered-design conclusion.** It also confirms R2's observation that a large share of ECO homes are owner-occupied and face **zero** landlord-claim risk by construction — the dilution is worse than the headline arithmetic assumed.

## U. The static-predictor claim across ALL SIX panel editions (round-2 R1 MAJOR 8)

§5.1's "no direct pathway" argument rests on the sub-regional model's predictors being static attributes retrofit cannot change. Rev 3 verified this against the **2026 edition only**, whose wording is "the LILEE fuel poverty model **currently** uses…". The panel spans data years 2019–2024, published across the **2021–2026** editions. R1 is right that this needed checking. All six were machine-read (`pypdf`, full text).

The five superseded editions are **not on gov.uk** — the methodology page carries only the current edition and replaces the PDF in place at each annual update — so editions 2021–2025 were retrieved from the **UK Government Web Archive** (snapshots recorded in `MANIFEST.md`).

| Edition (data year) | variables stated | predictor set | efficiency terms as model inputs | regional constraint stated |
|---|---|---|---|---|
| **2021** (2019) | **seven** | Tenure, Dwelling age, Household composition, Mosaic, Dwelling type, **Government office region**, **No qualifications** | **0** | yes |
| **2022** (2020) | **seven** | Tenure, Dwelling age, Household composition, Mosaic, Dwelling type, **Government office region**, **Employment status** | **0** | yes |
| **2023** (2021) | **six** | Tenure, Dwelling age, Household composition, Mosaic, Dwelling type, **Employment status** | **0** | yes |
| **2024** (2022) | **six** | Tenure, Dwelling age, Household composition, Mosaic, Dwelling type, **Employment status** | **0** | yes |
| **2025** (2023) | **six** | Tenure, Dwelling age, Household composition, Mosaic, Dwelling type, **Employment status** | **0** | yes |
| **2026** (2024) | **six** | Tenure, Dwelling age, Household composition, Mosaic, Dwelling type, **Government office region** | **0** | yes |

Term counts are taken **after stripping the metric's own name** ("Low Income Low Energy Efficiency (LILEE)") — the only occurrences of "energy efficiency" in any of these documents are inside the *indicator's title*, not its inputs. Searched, in every edition, across the whole document: **EPC 0, SAP 0, FPEER 0, "energy efficiency" 0, "efficiency rating" 0, "energy performance" 0, insulation 0, retrofit 0, boiler 0, heating 0**.

**Verdict: the static-predictor claim HOLDS across the entire panel window, uniformly.** §5.1's claim is **not** bounded to the verified year, and the 2026 edition's "currently uses" **understates its own stability**. Every predictor in every edition is a static dwelling/household/area attribute (five of the six are Experian commercial attributes; the sixth is a 2011 Census aggregate) that a retrofit does not change. Every edition states the regional-constraint step — the 2021/2022 editions via the consolidation step ("small incremental changes are made randomly at a COA level, until the totals … match the published regional totals"), the 2023–2026 editions via "constrained to the regional fuel poverty totals". The transmission mechanism is therefore **the regional constraint plus annual re-estimation**, exactly as Rev 3's reference audit found for 2026 — in all six years.

**The predictor SET does change across editions, and this is worth reporting** (it does not weaken the claim; it sharpens the paper's broader point):
- **2021 → 2022:** "no qualifications" replaced by "employment status". **DESNZ states this itself:** the change "means it is not reliable to monitor year on year trends."
- **2023:** dropped from seven variables to six (government office region removed).
- **2026:** "employment status" replaced by "government office region"; the predictor set was "newly determined for this year's statistics".

**None of these introduces an efficiency-linked input**, so the transmission argument is untouched. But an official small-area series whose own producer warns its year-on-year movements are not reliably interpretable, and whose predictor set is re-determined between editions, is **further evidence for this paper's central claim about the indicator's fitness as an evaluation outcome** — reported here, and available to §5.1.

**Reconciliation (R1's second half of MAJOR 8):** the claim that re-estimation is "annual" needs qualifying. The 2022 edition states factors "will not be reviewed annually" precisely to establish a more robust time series; the 2026 edition states the predictor set "were newly determined for this year's statistics". So re-estimation is **periodic and discretionary, not mechanically annual**. §3/§5.1 should say so.

## V. Levy incidence by income decile — the levy side is now SIGNED (round-2 R1 MAJOR 6)

Rev 3 declined to sign the levy's distributional effect, citing the need for consumption-by-income-decile data. **R1 is right and Rev 3 was wrong**: the ONS **Family Spending** decile tables are published workbooks under **OGL v3.0** — the same licence class as every other source in Table 1 — and permit a first-order incidence calculation with no microdata access. Computed from **Family Spending workbook 1, FYE 2025, Table 3.1** (detailed household expenditure by **disposable income** decile, UK), against the Section N levy of **£57.23 per household-year = £1.101/week**:

| Decile | mean disp. income £/wk | energy exp. £/wk | **energy as % of income** | levy % of income (**flat**) | levy % of income (**∝ consumption**) |
|---|---|---|---|---|---|
| **1 (lowest)** | 205 | 26.10 | **12.73%** | **0.5369%** | **0.3901%** |
| 2 | 374 | 29.90 | 7.99% | 0.2943% | 0.2450% |
| 3 | 500 | 30.40 | 6.08% | 0.2201% | 0.1863% |
| 4 | 629 | 34.20 | 5.44% | 0.1750% | 0.1666% |
| 5 | 760 | 33.70 | 4.43% | 0.1448% | 0.1359% |
| 6 | 894 | 37.00 | 4.14% | 0.1231% | 0.1268% |
| 7 | 1,057 | 37.90 | 3.59% | 0.1041% | 0.1099% |
| 8 | 1,258 | 38.60 | 3.07% | 0.0875% | 0.0940% |
| 9 | 1,591 | 41.00 | 2.58% | 0.0692% | 0.0790% |
| **10 (highest)** | 2,732 | 50.40 | **1.84%** | **0.0403%** | **0.0565%** |

**SIGN: REGRESSIVE under both bracketing pass-through assumptions.**

- **Flat per-household pass-through:** decile 1 pays **0.537%** of income vs decile 10's **0.040%** — a **13.3×** ratio. Regressive by construction.
- **Pass-through proportional to energy consumption:** decile 1 pays **0.390%** vs decile 10's **0.057%** — a **6.9×** ratio. **Still regressive**, and for the reason R1 gave: energy expenditure shares fall steeply with income (12.73% → 1.84%), so even a levy that scales perfectly with consumption takes a larger income share from poorer households.

**The sign is robust to the pass-through assumption; only the magnitude moves.** This is the levy counterpart of Table 2's delivery gradient, and it converts §6.6's two-arms paragraph from rhetoric to arithmetic: the indicator nets a **regressive** levy arm against a **progressively-targeted** delivery arm and reports the difference as progress.

**Caveats, stated:** (1) Family Spending is **UK**; the ECO levy is **GB**-wide and the fuel-poverty outcome is **England**-only. (2) These are **band calculations under two bracketing assumptions**, not an estimated incidence model — actual supplier pass-through by tariff type and payment method is not published. (3) This signs the **levy arm only**. (4) Decile means are gross-of-levy, so the shares are first-order approximations. **The NET distributional effect (delivery benefits minus levy incidence by decile) remains uncomputable** and is not claimed — benefit incidence at household level is unavailable in open data. R1 explicitly permits the net effect to remain uncomputed; it is the levy side alone that was computable and should have been computed.

---

# Rev 5 — figures asserted outside the manuscript, recorded here so they trace

## W1. Estimation size of the accelerated (s.21) possession rows

The accelerated-claims rows of Section P2, and the Table A5 column built from
them, are estimated on **N = 2,061 authority-years across 295 clusters**, not on
the 296 clusters the fuel-poverty panel uses. The missing cluster is
**E06000053 (Isles of Scilly)**, which contributes no accelerated-claims
observation in any year of the window: counting non-null `accel_claims` rows in
`data/processed/analysis_panel.csv` over 2019 to 2025 returns 2,061 rows across
295 of the 296 authorities, with E06000053 the only authority absent
throughout, which is consistent with the possessions coverage note in Appendix
Table A4. Read from
`data/processed/round2_summary.json`, key
`P_tenure_channel/landlord_accelerated_s21/full_battery/{n, n_clusters}`, and
identical across all four columns of the P2 table. The manuscript reports the
coefficients rather than the per-row cluster count, so this record is where the
figure lives; round-2 R2 minor 6 asked for it.

## W2. Abstract length, computed from the manuscript

Counted from the `## Abstract` block of `manuscript/MANUSCRIPT.md` at Rev 5:

| Convention | Count |
|---|---|
| Whitespace split, hyphenated compounds counted once | **250** |
| Whitespace split, hyphenated compounds split at the hyphen | 258 |
| Whitespace split, the one inline equation counted as a single word | **248** |
| `manuscript/UK11.docx`, as Word counts it (OMML object in place) | **248** |

The two figures the response letter states to the editor are the 250 and the
248. The Rev 4 response letter asserted **251** and **249** for those same two
conventions. Both were one word too high; Rev 5 states 250 and 248, and the
letter records the correction. No word cap is asserted: `03-journals/SUBMISSION-FACTS.md` carries no
abstract limit for Ecological Economics, and the letter says so rather than
citing one.
