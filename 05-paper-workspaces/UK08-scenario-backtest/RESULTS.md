# RESULTS — UK-8: The First Backtest, UK Edition

**Rev 2 — post-audit corrections applied, 2026-07-15** (audit: `audit/AUDIT.md`,
verdict CONFIRM WITH CORRECTIONS; all six required corrections implemented).
**Status: G2 results-real.** Every number below was computed by the listed command on
data downloaded by `code/01_download.py` (provenance: `data/raw/MANIFEST.md`).
Pipeline: `01_download.py → 02_clean.py → 03_analysis.py → 04_figures.py`, run with
`.venv/bin/python` (pinned `requirements.txt`) on 2026-07-15.

**Rev 2 changes** (vs Rev 1): (1) headline count definition switched to the Insolvency
Service's recommended definition — non-bulk, excluding 'Administration to CVL'
(double-counted companies) and 'Moratorium' — with the Rev 1 broader definition
dual-reported as a robustness variant; (2) Chart 4.4 digitisation calibration fixed
(spurious 55-pp gridline removed; scale bias −2.1% corrected); (3) baseline
sensitivity section added; (4) wording fixes (§3 sector ordering; missing-industry
share); (5) vacuous ex-bulk robustness replaced by the composition robustness that
binds; (6) licence/disclosure statements for the manuscript added (§8).

## 0. Data actually used

| dataset | rows/coverage | producing command |
|---|---|---|
| Insolvency Service record-level company insolvencies, GB | 214,420 records (203,686 England & Wales; 10,734 Scotland), 2016-01 to 2026-05, SIC 2007 to 5-digit | `01_download.py`; parsed in `02_clean.py` |
| E&W section×quarter panel (analysis panel) | 902 rows = 41 quarters (2016Q1–2026Q1) × 22 SIC sections; 189,806 official-definition / 199,656 all-records E&W insolvencies after dropping partial 2026Q2 | `02_clean.py` → `data/processed/insolvency_section_quarter.csv` |
| CBES Chart 4.4 sectoral projections | 7 sectors × 3 scenarios, digitised from p. 43 of the BoE CBES results PDF | `02_clean.py` → `data/processed/cbes_chart44_sectoral.csv` |
| ONS energy intensity by SIC section | 20 sections, 1990–2024; 2019 values used | `02_clean.py` → `data/processed/energy_intensity_section.csv` |
| DESNZ QEP 3.4.1 non-domestic prices | 89 quarters, 2004Q1–2026Q1 | `02_clean.py` → `data/processed/qep_prices_quarterly.csv` |

**Count definition (headline).** Per the Insolvency Service README shipped with the
record-level data: exclude bulk cases, 'Administration to CVL' and 'Moratorium'.
Verified reconciliation: under this filter the record-level file reproduces the
published Table 1b total for 2023 (25,164; quarterly 5,957 / 6,403 / 6,007 / 6,797)
and Table 1c Manufacturing 2023 (1,993) **exactly** (computed in this workspace;
the audit verified the full section×year grid). The Rev 1 broader all-records
definition is retained as `broad` everywhere.

**CBES digitisation.** No machine-readable annex exists, so Chart 4.4 (p. 43) was
rendered at 4× and bar heights measured by colour segmentation, calibrated by
least-squares on the axis gridlines (`02_clean.py::digitise_cbes_chart44`). Rev 2
fixes the calibration (candidates capped at the 50-pp axis maximum). Corrected values
agree with the audit's independent re-digitisation to ≤0.2 pp; stated precision
**±0.5 pp**. All uses are rank-based, and the sector ranking is identical under
pipeline and audit values in all three scenarios.

**CBES Chart 4.4 values as digitised (Rev 2)** (pp change in cumulative 30-year bank
impairment rate vs year 0; exposure shares printed on the chart):

| CBES sector (SIC mapping) | exposure share % | Early Action | Late Action | No Additional Action |
|---|---|---|---|---|
| Manufacturing, coke & petrol (C19) | 0.43 | 29.9 | 29.0 | 12.0 |
| Gas, steam, electricity & AC supply (D35) | 2.25 | 20.4 | 18.5 | 7.1 |
| Petrol & gas extraction, mining & quarrying (B05–09) | 1.94 | 39.4 | 45.4 | 19.5 |
| Manufacturing, other (C13–33 excl 19) | 6.90 | 38.5 | 38.7 | 19.9 |
| Manufacturing, food (C10–12) | 1.25 | 13.8 | 14.0 | 12.3 |
| Crop & animal production (A01) | 1.12 | 8.4 | 10.2 | 9.5 |
| Forestry & fishing (A02–03) | 0.04 | 7.6 | 8.2 | 8.2 |

CBES Late Action is the NGFS Delayed Transition (disorderly) scenario **as
operationalised by the Bank** (CBES results PDF p. 21, which also notes the CBES
scenarios "are not identical to those produced by the NGFS").

## 1. Dating the shock (`03_analysis.py`, `data/processed/shock_dating.csv`)

- Non-domestic gas price, 2019 average: **2.333 p/kWh**; electricity: **12.239 p/kWh**.
- Gas first reached ≥2× its 2019 average in **2022Q2**; peaked **2023Q1 at 6.925 p/kWh
  (2.97× 2019)**. Electricity peaked **2023Q4 at 27.898 p/kWh (2.28× 2019)**.
- Crisis window used throughout: **2021Q3–2024Q4** (wholesale spike from Aug/Sep 2021;
  retail non-domestic prices remain far above baseline through 2024).

## 2. Realised excess insolvencies (E&W), 2021Q3–2024Q4 vs 2019 baseline

Command: `.venv/bin/python code/03_analysis.py` → `data/processed/excess_by_section.csv`.
Baseline = 2019 mean quarterly count per sector; expected = baseline × 14 quarters;
excess = actual − expected. Sections O, T, U (not meaningfully subject to corporate
insolvency / negligible counts) and V (industry not captured) excluded.

- **Aggregate (official definition): expected 58,894, actual 78,588 → excess +19,694
  (+33.4%).** Broad definition: +18,829 (+31.0%).
- Highest % excess (official): Education **+83.9%**, Other services **+56.5%**,
  Agriculture/forestry/fishing **+53.6%**, Transport & storage **+50.2%**,
  Information & communication **+48.6%**, Real estate **+42.2%**.
- Lowest: Water/waste **−8.4%**, Electricity & gas supply **+10.2%**, Manufacturing
  **+20.1%**, Administrative services **+22.5%**, Construction **+25.8%**.
- The realised toll is concentrated in low-energy-intensity, consumer-facing services
  rather than energy-intensive industry, though under the official definition mining
  & quarrying (+36.3%) sits slightly above the all-section aggregate.

### Baseline sensitivity (Rev 2; `data/processed/baseline_sensitivity.csv`)

The aggregate excess is **baseline-sensitive** and the headline must be read as
"relative to a flat 2019 baseline", 2019 being the highest pre-pandemic year:

| baseline (official definition) | expected | excess | % excess |
|---|---|---|---|
| flat 2019 [HEADLINE] | 58,894 | +19,694 | **+33.4%** |
| 2019 seasonal-matched | 58,729 | +19,859 | +33.8% |
| 2017–19 average | 54,268 | +24,320 | **+44.8%** |
| linear pre-trend 2016–19, extrapolated | 69,738 | +8,850 | **+12.7%** |

(Broad definition: +31.0% / +31.4% / +31.6% / +12.2%. The near-identity of the
2017–19 broad variant is an artefact of bulk cases inflating 2017–18 broad counts;
official counts were rising steeply pre-COVID, so an average-based baseline raises
the excess while a trend-based counterfactual roughly halves it.) The sectoral
*rankings* in §3–4 are less exposed, as a common baseline shift moves all sectors
together; sector-specific pre-trends are not modelled.

By CBES Chart 4.4 sector, official definition
(`data/processed/excess_by_cbes_sector.csv`):

| CBES sector | expected | actual | % excess (official) | % excess (broad) |
|---|---|---|---|---|
| Manufacturing (food) | 406 | 782 | **+92.6%** | +82.3% |
| Crop & animal production | 133 | 215 | **+61.7%** | +63.2% |
| Petrol & gas extraction, mining | 91 | 124 | +36.3% | +21.9% |
| Forestry & fishing | 52.5 | 70 | +33.3% | +33.3% |
| Manufacturing (coke & petrol) | 3.5 | 4 | +14.3% (tiny cells) | +42.9% |
| Manufacturing (other) | 4,781 | 5,445 | **+13.9%** | +9.0% |
| Gas, steam, electricity & AC supply | 245 | 270 | +10.2% | +15.1% |
| Rest of economy | 53,256 | 71,803 | **+34.8%** | +32.7% |

## 3. Backtest: did CBES/NGFS sectoral rankings predict the realised toll? **No — robust in direction, definition-dependent in magnitude.**

Command: `.venv/bin/python code/03_analysis.py` → `data/processed/rank_correlations.csv`.

- **Headline (official definition): Spearman ρ (CBES Late Action pp vs realised %
  excess, n=7) = −0.321 (p=0.482)**; post-CIGA window 2022Q2–2024Q4: **−0.500
  (p=0.253)**. Pearson r: −0.438 (p=0.326).
- Broad definition (Rev 1 headline): ρ = −0.536 (p=0.215); post-CIGA −0.643 (p=0.119).
- Composition variants (official): CVL-only ρ = −0.200 (n=6; coke-&-petrol drops out,
  zero 2019 CVL baseline); compulsory-only over 2023Q1–2024Q4 ρ = −0.036.
- **Across all Late Action variants computed here, ρ ranges from −0.04 to −0.64
  (definition/window variants: −0.32 to −0.64); it is never positive.** The finding:
  *the ranking inversion is robust in direction across definitions and windows, but
  its magnitude is definition-dependent, and it is CVL-led — the compulsory-
  liquidation margin alone shows essentially no correlation in either direction.*
  (Note: the range quoted here is as computed by `03_analysis.py`; a "−0.79" figure
  circulated in coordination does not correspond to any variant computed in this
  workspace or stated in `audit/AUDIT.md`, and is not reported.)
- Early Action gives identical ρs to Late Action (the two scenarios rank the seven
  sectors identically); No Additional Action: ρ = +0.214 (official) / −0.143 (broad).
- Sector detail (official definition): two of the three sectors with the *lowest*
  projected Late Action stress — crop & animal production (10.2 pp) and food
  manufacturing (14.0 pp); forestry & fishing (8.2 pp) is the lowest — had the
  *highest* realised excess (+61.7%, +92.6%). Of the two *highest*-projected sectors,
  other manufacturing (38.7 pp) came in at +13.9%, far below the rest-of-economy
  benchmark (+34.8%), while oil & gas extraction/mining (45.4 pp) came in at +36.3% —
  marginally *above* the benchmark under the official definition (below it, +21.9%
  vs +32.7%, under the broad definition).
- Small-n caveat: with n=7 none of these correlations is statistically significant at
  conventional levels; the direction (rank inversion) is the finding, not a precise
  magnitude.

## 4. Energy-intensity gradient — also inverted (weaker under official definition)

- **Spearman ρ (ONS 2019 energy intensity vs % excess, official, n=18 SIC sections) =
  −0.189 (p=0.453)**; post-CIGA window −0.166 (p=0.510); broad definition −0.255
  (p=0.307).
- OLS of % excess (official) on log10(intensity): slope **−6.4 pp per tenfold
  intensity increase** (Figure 3).
- DiD (log quarterly insolvencies, 2019Q1–2024Q4, high-intensity tercile
  {A,B,C,D,E,H} vs low tercile {J,K,L,M,N,P}, post = 2021Q3+, section & quarter FE,
  SEs clustered by section — only 12 clusters, so inference is indicative):
  **high×post = −0.093 log points (SE 0.077, p=0.231), n=288** under the official
  definition; −0.115 (SE 0.075, p=0.123) under the broad definition. High-energy-
  intensity sectors saw, if anything, *smaller* insolvency increases.
  (`data/processed/did_estimates.csv`)

## 5. Confounders (documented, not "controlled away")

Causal claims are deliberately avoided; the backtest is descriptive because the crisis
window is saturated with policy interventions:

1. **CIGA 2020 winding-up restrictions (Jun 2020–Mar 2022)** suppressed insolvencies
   before and in the first three quarters of the window; part of measured "excess" is
   mechanical catch-up. Robustness window 2022Q2–2024Q4 addresses this; the rank
   inversion strengthens under both definitions (official −0.50; broad −0.64).
2. **Composition shift (CIGA mechanism):** the CVL share of E&W cases rose sharply
   while compulsory liquidations were suppressed, and the inversion is CVL-led:
   CVL-only ρ = −0.20 (n=6), compulsory-only (2023Q1–2024Q4 recovery) ρ = −0.04.
   The inversion's magnitude is therefore composition-dependent.
3. **Energy Bill Relief Scheme (Oct 2022–Mar 2023)** and **Energy Bills Discount
   Scheme (Apr 2023–Mar 2024, with an Energy & Trade Intensive Industries top-up)**
   subsidised exactly the high-energy-intensity firms CBES flags — one candidate
   explanation for the inverted gradient (scenarios assume no such fiscal shield).
4. CBES projects **credit impairments on large banks' books over 30 years**; realised
   insolvencies are dominated by small companies over 3.5 years. Chart 4.4 sector
   shares (e.g. oil & gas 1.94% of loan books) show bank exposure is skewed to large
   corporates that can absorb input-cost shocks; horizon and unit mismatch are
   inherent to any first backtest and are stated as such.
5. Industry is missing for **2.0% of E&W records over the full panel (1.2% within the
   analysis window)**; section V is excluded from all tables.

## 6. Figures (all 300 dpi, Okabe-Ito colour-blind-safe, `code/04_figures.py`; official count definition throughout)

**Figure_1_timeline.png** — *Company insolvencies in England & Wales (official
Insolvency Service count definition), quarterly index (2019 average = 100),
2016Q1–2025Q4: the seven CBES climate-vulnerable sectors (Chart 4.4 aggregate) vs the
rest of the economy (top panel); DESNZ average non-domestic gas and electricity prices
in pence per kWh excl. CCL (bottom panel). Grey shading marks the energy-crisis
analysis window 2021Q3–2024Q4. Throughout the crisis the rest of the economy rises
above the climate-vulnerable aggregate — the opposite ordering to the CBES sectoral
stress ranking. CIGA insolvency restrictions (Jun 2020–Mar 2022) explain the 2020–21
trough.*

**Figure_2_backtest_scatter.png** — *Realised excess company insolvencies (E&W,
official definition, 2021Q3–2024Q4 vs 2019 baseline, %) against CBES Late Action
projected change in cumulative 30-year bank impairment rate (pp; authors' digitisation
of Chart 4.4, p. 43, © Bank of England), seven sectors. Spearman ρ = −0.32 (n=7,
p=0.48; −0.54 under the broader Rev 1 count definition): the sectoral ranking is
inverted. Two of the three lowest-projected-stress sectors — food manufacturing and
crop & animal production — suffered the largest realised excess, while the
highest-projected sectors landed near (oil & gas extraction/mining, +36%) or far below
(other manufacturing, +14%) the rest-of-economy benchmark of +35% (dashed line).*

**Figure_3_intensity_gradient.png** — *Realised excess company insolvencies by SIC
section (letters, E&W, official definition, 2021Q3–2024Q4 vs 2019, %) against ONS 2019
energy intensity (TJ per £ million GVA, reallocated to final consumer, log scale),
18 sections. Spearman ρ = −0.19 (p=0.45); OLS slope −6.4 pp per tenfold intensity
increase. The energy-crisis insolvency toll did not follow the energy-intensity
gradient — if anything it ran the other way, consistent with targeted non-domestic
energy-bill support and a services-led post-moratorium rebound.*

## 7. Reproduction

```bash
cd UK08-scenario-backtest
.venv/bin/python code/01_download.py   # manifests to data/raw/MANIFEST.md
.venv/bin/python code/02_clean.py      # processed tables to data/processed/
.venv/bin/python code/03_analysis.py   # all statistics above (stdout + CSVs)
.venv/bin/python code/04_figures.py    # figures/Figure_{1,2,3}*.png
```

## 8. Licence and mandatory manuscript disclosures (Rev 2)

- **Bank of England CBES results PDF is © Bank of England (p. 78), not OGL.** It is
  kept in `data/raw/` locally and excluded from any repo by `.gitignore`
  (`data/raw/*` except `MANIFEST.md`); it must not be redistributed.
- The manuscript **must** state: (a) no machine-readable annex of the CBES sectoral
  results exists; the seven sector values were **digitised by the authors** from
  Chart 4.4 (p. 43) by colour segmentation with gridline calibration, precision
  ±0.5 pp (verified against an independent re-digitisation to ≤0.2 pp); (b) source
  attribution "Source: Bank of England, Results of the 2021 Climate Biennial
  Exploratory Scenario (May 2022), Chart 4.4, © Bank of England"; values are
  **re-plotted** (as in Figure 2), the chart image itself is **not reproduced**
  (reproduction would require BoE permission); (c) the NGFS mapping hedge: Late
  Action is the NGFS Delayed Transition scenario *as operationalised by the Bank*,
  and the CBES scenarios "are not identical to those produced by the NGFS" (p. 21).
- Insolvency Service record-level data, ONS environmental accounts and DESNZ QEP are
  **Open Government Licence v3**; acknowledge accordingly (see
  `references/verified.csv`).
