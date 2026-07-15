# UK-12 RESULTS — "Does the Label Lie?" (computed results log)

**Status: G2 confirmed — Rev 2, post-audit corrections applied** (independent QA
audit `audit/AUDIT.md`, verdict *CONFIRM G2 WITH CORRECTIONS*, 2026-07-15;
reproduction exact, unit construction ruled sound; all eight audit items
addressed in this revision — see §5).

Every number below was computed by the commands shown, on real downloaded data
documented in `data/raw/MANIFEST.md`. Full machine output:
`data/processed/analysis_output.txt`; cleaning provenance:
`data/processed/cleaning_log.txt`.

Pipeline (run from the paper root, venv at `.venv`):

```
.venv/bin/python code/01_download.py   # raw data + MANIFEST.md
.venv/bin/python code/02_clean.py      # lsoa_panel.parquet, la_panel.csv
.venv/bin/python code/03_analysis.py   # analysis_output.txt, fig3_coefficients.csv
.venv/bin/python code/04_figures.py    # figures/Figure_1..3.png
```

## 0. Design and measurement (what is openly available — task 2b answer)

- **Modelled-energy variable available openly, exactly:** MHCLG live table
  **D3** ("Domestic Energy Performance Certificates for all dwellings by floor
  area, size, energy use, carbon dioxide emissions and fuel costs"), sheet
  `D3_by_LA`, column **"Energy Consumption Current (kWh/m2 pa)"** — the sum over
  certificates lodged in each local authority × quarter of the EPC's modelled
  energy consumption intensity (SAP/RdSAP: space heating + hot water + lighting
  under standardised occupancy). Dividing by "Number Lodgements" gives the mean
  modelled intensity (verified: 178,042 / 522 = 341.08 for Adur 2008/4; audit
  re-verified Manchester 2024/4 = 200.51 and Brent 2023/2 = 213.93 to full float
  precision). **The band-composition × band-average construction was therefore
  NOT needed**: an open aggregate of modelled kWh/m²/yr exists at LA level.
  Band shares (table D1) are used as an alternative label measure in robustness.
  **Source-mislabel note (audit #8):** MHCLG's D3 column header "Average Energy
  Use per Dwelling" is mislabelled at source — its units are kWh/m²/yr, not kWh
  per dwelling. The pipeline derives the intensity from the totals and does not
  rely on that header.
- **Modelled kWh per dwelling** = (window mean intensity, kWh/m²/yr) × (window
  mean certificate floor area, m²), certificates lodged **2020Q1–2024Q4**
  ("recent" window; "pre" window 2015Q1–2019Q4 used for the 2019 comparison).
  Floor area comes from the same certificates — no external assumption. Known
  upward bias: E[I]·E[A] ≥ E[I·A] when intensity and floor area covary
  negatively within cells (audit: between-cell covariance is negligible, ±0.65%
  at LA level; within-cell not computable from open aggregates).
- **Metered** = DESNZ annual domestic gas + electricity consumption (all end
  uses, actual behaviour/occupancy/prices), divided by electricity meters
  (household proxy; see §2 [1e] for the Census-household rebasing). **Timing
  note (audit #7):** the DESNZ gas year runs mid-May to mid-May (the "2024" gas
  year is May 2024–May 2025) and gas figures are weather-corrected, vs
  calendar-year electricity and calendar-quarter EPC windows.
- **Scope wedge — direction (audit #1):** the SAP modelled figure *excludes*
  appliances and cooking; metered *includes* them. The wedge inflates the
  metered numerator, so every headline ratio below **overstates** how much of
  the label is realized: the scope difference cannot explain the gap — it
  deepens it (quantified in §2 [1e]: like-for-like ratio ≈ 0.52).
- **Ecological design**: all statements are area-level (LSOA/LA), certificates
  lodged are a selected flow (sold/let/new dwellings), not the stock. The
  *level* of the ratio mixes definition with behaviour; the estimand is the
  cross-area/cross-decile *pattern*. Property-level tier blocked on user
  registration (BLOCKERS.md).

## 1. Datasets downloaded (01_download.py; provenance in data/raw/MANIFEST.md)

| dataset | file | rows/size | span |
|---|---|---|---|
| DESNZ domestic electricity by LSOA (stacked CSV) | `elec_domestic_LSOA_stacked_2010-2024.csv` | 639,300 rows (74.4 MB) | 2010–2024, 51,147 area codes incl. Scottish DZ |
| DESNZ domestic gas by LSOA (stacked CSV) | `gas_domestic_LSOA_stacked_2010-2024.csv` | 639,300 rows (75.7 MB) | 2010–2024 |
| DESNZ electricity by LA (stacked CSV) | `elec_LA_stacked_2005-2024.csv` | 1.5 MB | 2005–2024 |
| DESNZ gas by LA (stacked CSV) | `gas_LA_stacked_2005-2024.csv` | 1.1 MB | 2005–2024 |
| MHCLG EPC live table D1 (band counts by LA × quarter) | `EPC_D1_domestic_by_EER_band.ods` | 23,464 LA-quarter rows | 2008Q4–2026Q1 |
| MHCLG EPC live table D3 (floor area, energy use by LA × quarter) | `EPC_D3_domestic_floorarea_energyuse.ods` | 23,464 LA-quarter rows | 2008Q4–2026Q1 |
| MHCLG English IMD 2019 File 7 | `IMD2019_File7_all_scores_ranks_deciles.csv` | 32,844 LSOAs | 2019 (2011 LSOAs) |
| ONS Open Geography LSOA11→LSOA21→LAD22 best-fit lookup (ArcGIS API export) | `LSOA11_LSOA21_LAD22_lookup.csv` | 35,796 rows | — |
| DESNZ sub-regional fuel poverty (LILEE), 2024 data | `fuel-poverty-sub-regional-2026-2024-data-tables.xlsx` | Table 4: 33,755 LSOAs | 2024 |
| MoJ mortgage & landlord possession CSVs (LA level) | `moj_possession_CSVs.zip` → `LA CSV.csv` | 528,532 rows | 2003–2026Q1 |
| ONS Census 2021 TS054 tenure, LTLA (Nomis bulk) *(Rev 2)* | `census2021-ts054.zip` → `census2021-ts054-ltla.csv` | 331 LTLAs → 318 harmonised LAs | Census day 2021 |
| DESNZ ECUK 2025 end-use tables (Table U3) *(Rev 2)* | `ECUK_2025_End_Use_tables.xlsx` | 1970–2024 annual | domestic end-use split |

**Attribution (audit #6):** Contains public sector information licensed under
the **Open Government Licence v3.0**. Source: Office for National Statistics
licensed under the Open Government Licence v.3.0; contains OS data © Crown
copyright and database right 2022 (ONS Open Geography lookup). Census 2021 and
TS054 estimates are © Crown copyright, ONS. DESNZ, MHCLG and MoJ statistics are
Crown copyright, OGL v3.0.

**MoJ allocation note (audit #7):** possession rows with unallocated local
authority ("Not Identified", la_code 1000; ~2% of 2025 mortgage claims) cannot
be assigned and are excluded from LA numerators.

Cleaning (02_clean.py → `cleaning_log.txt`): analysis years 2019, 2022, 2023,
2024; 35,672 E&W 2021-LSOAs matched per year (Scottish data zones dropped:
29,572 rows); 96.3% of LSOA-years have gas data; IMD re-based onto 2021 LSOAs by
population weighting (33,755 English LSOA21s, deciles re-ranked equal-count);
all geographies harmonised to the post-April-2023 LA map (318 E&W LAs, 296
England); Census TS054: 24,783,164 E&W households, 7,362,426 mortgaged (incl.
shared ownership), 9,251,251 rented; possession rates use year-matched meter
denominators (2019 claims / 2019 meters — audit #7 fix); `lsoa_panel.parquet`
142,688 rows; `la_panel.csv` 1,272 rows (318 LA × 4 years, 97 cols), EPC
coverage 100%, possessions coverage 99.7%.

## 2. Headline findings (03_analysis.py → analysis_output.txt)

### [1] The gap is large and universal; the fixed-benchmark ratio fell in the crisis

*(Heading reworded per audit #4: under contemporaneous EPC windows the
stock-consistent gap is ~0.65 in both 2019 and 2024 — what fell in the crisis
is metered consumption against any fixed benchmark, not a widening of the
window-matched gap.)*

National aggregates (E&W, household-weighted; modelled = recent EPC window):

| year | metered kWh/hh | modelled kWh/dw | ratio |
|---|---|---|---|
| 2019 | 15,169 | 19,885 | **0.763** |
| 2022 | 12,793 | 19,881 | **0.643** |
| 2023 | 13,022 | 19,878 | **0.655** |
| 2024 | 12,967 | 19,874 | **0.652** |

- LA distribution of the gap ratio: 2024 median **0.674** (p10 0.497, p90
  0.783); **100% of 318 LAs** have metered < modelled in 2022, 2023 and 2024
  (98.4% already in 2019). Extremes 2024: 0.200 (Isles of Scilly, off-gas
  artefact) to 0.955 (Brent).
- Window-matched 2019 check: against certificates lodged 2015Q1–2019Q4 the 2019
  national ratio is **0.649** (LA median 0.675, 100% below 1). Under
  contemporaneous windows the gap is ~0.65 in *both* periods; the fixed
  2020–24-window ratio fell 0.763 → 0.652 because metered consumption fell
  ~14.5% in the crisis. Both facts reported; the 2019 *level* under the fixed
  window additionally reflects newer, better-rated lodgements.
- **The label carries almost no cross-area signal for realized consumption:**
  corr(modelled, metered) across LAs 2024: per-dwelling r = **0.019** (Spearman
  0.102); intensity basis r = **0.025** (Spearman 0.170). (2019: r = 0.013 /
  0.034.)
- Mean LA modelled intensity 230.1 kWh/m²/yr vs metered-per-EPC-floor-area
  149.3 kWh/m²/yr (2024).

### [1d] Off-gas robustness

Median 2024 gap: all LAs 0.674; LAs with gas meters ≥70% of electricity meters
(n=284) **0.693**; ≥85% (n=199) **0.700**. On-gas LSOAs only, decile gradient
D1 = 0.603, D10 = 0.831 (D1/D10 = 0.725) — the gap and its gradient are not an
off-gas artefact.

### [1e] Scope and denominator sensitivity *(Rev 2; audit #1 and #2, computed)*

**Like-for-like (SAP-scope) ratio.** Restricting metered consumption to the SAP
end-use scope using the appliances + cooking share of domestic end-use computed
from ECUK 2025 Table U3 (downloaded, `ECUK_2025_End_Use_tables.xlsx`):

| year | appliances+cooking share (ECUK U3) | SAP-scope metered kWh/hh | like-for-like ratio | headline |
|---|---|---|---|---|
| 2019 | 17.8% | 12,472 | **0.627** | 0.763 |
| 2022 | 20.1% | 10,219 | **0.514** | 0.643 |
| 2023 | 20.3% | 10,378 | **0.522** | 0.655 |
| 2024 | 20.4% | 10,318 | **0.519** | 0.652 |

On common scope the 2024 shortfall is ~48%, larger than the headline 35%: **the
scope wedge cannot explain the gap — it deepens it; the headline 0.652 is
conservative.** (ECUK Table U3 is a UK all-fuel national split; applied as a
national sensitivity parameter.)

**Denominator.** 2024 electricity meters 26,517,262 vs Census 2021 households
24,783,164 (meters **+7.0%**, deflating the ratio): on a Census-household basis
the 2024 national ratio is **0.698** (headline 0.652). Pattern claims (cross-LA
r ≈ 0.02, 100% of LAs below the line, decile gradient) are invariant to these
level rescalings; the level should be read as ≈0.65 with a sensitivity band of
roughly 0.52 (like-for-like scope) to 0.70 (Census households), per the audit's
§2.4 bounding.

### [2] Social patterning (England, IMD 2019; Figure 2)

LSOA construction: gap_i = LSOA metered kWh/hh ÷ its LA's EPC-modelled
kWh/dwelling (modelled is only open at LA level — the decile gradient is
therefore driven by within-LA differences in *metered* use; without LSOA-level
modelled data it conflates dwelling size with behavioural shortfall, stated in
the caption).

- 2024 household-weighted mean gap by decile: D1 **0.602** → D10 **0.830**
  (D1/D10 = **0.726**); 2019: D1 0.691 → D10 0.969 (ratio 0.713). Monotone
  non-decreasing from D6 upward in both years.
- Metered consumption itself: 2024 D1 11,540 vs D10 17,081 kWh/hh (ratio 0.676).
- Between-LA (WLS, weights = households, England, 2024): log gap on z(IMD
  score): beta = **+0.0260** (HC1 se 0.0083, p = 1.7e-03) — more-deprived *LAs*
  have slightly *higher* gap ratios; the deprivation gradient in Figure 2 is a
  within-LA phenomenon. Both facts reported.
- **The label-vs-meter inversion** (England LAs 2024, WLS of z(measure) on
  z(IMD)): labels say deprived areas are more energy-intensive per m²
  (beta = +0.292, p = 6e-05) yet have *fewer* E–G certificates (−0.181,
  p = 1e-05); meters say their households use *less* energy in total (−0.170,
  p = 9e-03) though more per EPC-floor-area-m² (+0.331, p = 3e-09).

### [3] Distress gradients: does the label survive the meter? (Figure 3)

England LAs, cross-section; z-scored regressors; income deprivation controlled;
WLS (households); HC1. Label = EPC modelled kWh/m²/yr (recent window); metered =
kWh/hh 2024. Outcomes are per 1,000 households **(all tenures)** unless stated.
LILEE fuel poverty embeds an EPC-based efficiency component — its label link is
partly mechanical (stated).

| outcome (n, mean) | label alone | label with metered | metered alone | metered with label | verdict |
|---|---|---|---|---|---|
| Fuel poverty rate 2024, % (296, 9.72) | +0.760 (0.093) | **+0.852 (0.098)** | −0.154 (0.131), n.s. | −0.375 (0.085) | label **survives** (partly mechanical) |
| Landlord claims 2025 /1000hh (295, 3.15) | −1.060 (0.185) | **−1.171 (0.189)** | +0.144 (0.192), n.s. | +0.450 (0.147) | label **survives** |
| Mortgage claims 2025 /1000hh (295, 0.87) | −0.021 (0.021), n.s. | **−0.055 (0.016)** | +0.120 (0.014) | +0.135 (0.016) | metered dominates |
| Repossessions 2025 /1000hh (295, 1.16) | −0.323 (0.100) | **−0.382 (0.098)** | +0.138 (0.082), n.s. | +0.238 (0.065) | label **survives** |

R² ("both" spec): fuel poverty 0.556; landlord claims 0.355; mortgage claims
0.363; repossessions 0.278.

### [3e] Tenure-exposure robustness *(Rev 2; audit #3, required for the novel claim)*

Census 2021 TS054: mortgaged = owns with mortgage/loan + shared ownership;
rented = social + private. All WLS (households), HC1, income controlled, n=295.

**Mortgage claims 2025:**

| specification | label | metered | tenure term |
|---|---|---|---|
| per 1,000 all-tenure hh + mortgaged-share control | −0.049 (0.017, p=3.5e-03) | **+0.100 (0.022, p=4.3e-06)** | z_mort +0.070 (p=5.8e-03) |
| per 1,000 **mortgaged** hh | −0.268 (0.076, p=3.9e-04) | +0.150 (0.077, p=5.1e-02) | — |
| per 1,000 mortgaged hh + mortgaged-share control | −0.316 (0.074, p=2.1e-05) | **+0.453 (0.099, p=4.3e-06)** | z_mort −0.610 (p=7.5e-04) |

**Landlord claims 2025:**

| specification | label | metered | tenure term |
|---|---|---|---|
| per 1,000 all-tenure hh + rented-share control | −0.522 (0.138, p=1.6e-04) | **+0.711 (0.133, p=8.2e-08)** | z_rent +1.700 (p=5.5e-20) |
| per 1,000 **rented** hh | −1.905 (0.317, p=1.9e-09) | **+1.578 (0.304, p=2.0e-07)** | — |

Honest reading (reported exactly as computed): the metered-vs-label contrast on
mortgage distress **survives tenure adjustment** — metered stays positive and
significant in the tenure-controlled specs (+0.100, p=4e-06; +0.453, p=4e-06)
and is borderline in the uncontrolled per-mortgaged-household spec (+0.150,
p=0.051), while the label coefficient is negative in every spec. For landlord
claims, adjusting for rental exposure *strengthens* the pattern: within rental
exposure, higher metered use predicts more claims (+0.711/+1.578) and
worse-labelled areas still show fewer (−0.522/−1.905). Realized consumption,
not the label, carries the court-distress signal; tenure exposure was masking,
not creating, the metered association.

Reading of [3]+[3e] overall: the *label* gradient survives conditioning on
realized consumption for fuel poverty (partly mechanical), landlord claims and
repossessions — but with a sign structure that undercuts naive green-credit
narratives: conditional on income deprivation and tenure exposure,
*worse-labelled* areas have **fewer** court possession actions, while *higher
metered consumption* predicts **more** of every court-based distress outcome.
All associational, area-level.

Robustness (all in analysis_output.txt): label as share E–G gives the same
qualitative pattern ([3b]); unweighted OLS the same ([3c]); LSOA-level
supplementary (n = 33,754): fp_rate on z(metered) −0.122 (se 0.024) with income
controlled ([3d]).

## 3. Figures (04_figures.py → figures/, 300 dpi, colour-blind-safe palette
blue/aqua/yellow, CVD adjacent-pair ΔE ≥ 47 computed in-session)

- **Figure_1.png** — *Metered vs EPC-modelled consumption, England & Wales local
  authorities, 2024.* Each point one LA (size ∝ households); x: EPC-modelled
  energy use of certificates lodged 2020Q1–2024Q4 (mean kWh/m²/yr × mean floor
  area, kWh per dwelling per year); y: metered domestic gas + electricity 2024
  (kWh per household per year); dashed 45° line = label matches meter. All 318
  LAs lie below the line; median ratio 0.67. Caption note: modelled covers
  heating/hot water/lighting at standard occupancy; metered covers all end uses
  at actual occupancy — a wedge that makes the shortfall *conservative*
  (like-for-like ratio ≈ 0.52, §[1e]); the cross-LA dispersion (r ≈ 0.02 with
  metered) is the point.
- **Figure_2.png** — *Performance gap by IMD 2019 decile of LSOA, England,
  2019 vs 2024.* Household-weighted mean of (LSOA metered kWh/hh ÷ LA
  EPC-modelled kWh/dwelling); deciles 1 (most deprived) → 10. 2024: 0.602 →
  0.830; 2019: 0.691 → 0.969. Caption note: modelled only open at LA level, so
  the within-LA gradient reflects metered differences (including dwelling
  size); ecological, not household-level, inference.
- **Figure_3.png** — *Distress gradients under label vs metered measures.*
  Standardised WLS coefficients (95% CI, HC1) on the EPC label (blue) and
  metered use (yellow), alone and jointly, income deprivation controlled, for
  fuel poverty 2024 and MoJ landlord claims / mortgage claims / repossessions
  2025 per 1,000 households (all tenures), England LAs. Tenure-exposure
  robustness in §[3e].

## 4. Honest-limits register (must appear in any manuscript)

1. Ecological: area aggregates; no household-level claim. The possession
   results are associational; no causal language ("bills cause arrears" is not
   supported).
2. EPC live tables describe certificates *lodged* (selected flow, ~29.3m
   lodgements 2009–2026Q1), not the stock.
3. Modelled ≠ metered by definition (end-use coverage, standard occupancy);
   the scope wedge makes the headline conservative (§[1e]); levels are
   indicative within ≈0.52–0.70, patterns are the estimand.
4. Intensity × floor-area product biased up if certificate-level cov(I, A) < 0;
   between-cell covariance is negligible (audit §2.3); within-cell not
   computable from open aggregates (bounded in audit §2.4).
5. Off-gas unmetered fuels attenuate metered totals (robustness §1d); meters
   exceed Census households by ~7% and vary across areas (second homes, voids) —
   quantified in §[1e].
6. LILEE fuel poverty mechanically embeds the label.
7. IMD 2019 re-based to 2021 LSOAs: **split children (5.33% of 2021 LSOAs)
   replicate their 2011 parent's IMD score; merged/irregular LSOAs (0.35%) take
   population-weighted parent scores** (audit-corrected shares; previous "<1%"
   understated the split-replication share).
8. Possession claims allocated to LAs by court records (MoJ methodology);
   ~2% of 2025 mortgage claims are unallocated ("Not Identified") and excluded.
9. DESNZ gas year is mid-May–mid-May and weather-corrected; electricity is
   calendar-year; EPC windows are calendar quarters.

## 5. Audit-correction ledger (Rev 2)

| audit item | disposition |
|---|---|
| #1 scope wedge unquantified | §[1e]: computed from downloaded ECUK 2025 Table U3 (appliances+cooking 17.8–20.4%); like-for-like ratio 0.519–0.627; explicit conservative-direction statement in §0 and Figure 1 caption |
| #2 meter denominator | §[1e]: meters +7.0% vs Census 2021 households (computed); Census-basis ratio 0.698; invariance of pattern claims stated |
| #3 tenure confound on possession results | Census TS054 downloaded; §[3e]: tenure-share controls and per-mortgaged/per-rented denominators; contrast survives; outcomes now labelled "all tenures" |
| #4 "widened in the crisis" heading | §[1] heading and text reworded: window-matched gap ~0.65 in both periods; fixed-benchmark fall = crisis fall in metered use |
| #5 honest-limit #7 shares | reworded with computed shares (5.33% splits, 0.35% merges) |
| #6 OGL/ONS attribution | added to §1 |
| #7 gas-year, MoJ Not-Identified, 2019 denominators | notes added (§0, §1, limits #8–9); 2019 possession rates now use 2019 meter denominators (02_clean.py) |
| #8 MHCLG column mislabel | note added in §0 |
