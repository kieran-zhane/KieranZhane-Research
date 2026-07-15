# RESULTS — UK-8: The First Backtest, UK Edition

**Status: G2 results-real.** Every number below was computed by the listed command on
data downloaded by `code/01_download.py` (provenance: `data/raw/MANIFEST.md`).
Pipeline: `01_download.py → 02_clean.py → 03_analysis.py → 04_figures.py`, run with
`.venv/bin/python` (pinned `requirements.txt`) on 2026-07-15.

## 0. Data actually used

| dataset | rows/coverage | producing command |
|---|---|---|
| Insolvency Service record-level company insolvencies, GB | 214,420 records (203,686 England & Wales; 10,734 Scotland), 2016-01 to 2026-05, SIC 2007 to 5-digit | `01_download.py`; parsed in `02_clean.py` |
| E&W section×quarter panel (analysis panel) | 902 rows = 41 quarters (2016Q1–2026Q1) × 22 SIC sections; 199,656 E&W insolvencies after dropping partial 2026Q2 | `02_clean.py` → `data/processed/insolvency_section_quarter.csv` |
| CBES Chart 4.4 sectoral projections | 7 sectors × 3 scenarios, digitised from p. 43 of the BoE CBES results PDF | `02_clean.py` → `data/processed/cbes_chart44_sectoral.csv` |
| ONS energy intensity by SIC section | 20 sections, 1990–2024; 2019 values used | `02_clean.py` → `data/processed/energy_intensity_section.csv` |
| DESNZ QEP 3.4.1 non-domestic prices | 89 quarters, 2004Q1–2026Q1 | `02_clean.py` → `data/processed/qep_prices_quarterly.csv` |

CBES digitisation method: no machine-readable annex exists, so Chart 4.4 (p. 43) was
rendered at 4× and bar heights measured by colour segmentation, calibrated by
least-squares on the axis gridlines (`02_clean.py::digitise_cbes_chart44`). Precision
≈ ±0.5 pp; all uses below are rank-based, which is insensitive to this error.

**CBES Chart 4.4 values as digitised** (pp change in cumulative 30-year bank
impairment rate vs year 0; exposure shares printed on the chart):

| CBES sector (SIC mapping) | exposure share % | Early Action | Late Action | No Additional Action |
|---|---|---|---|---|
| Manufacturing, coke & petrol (C19) | 0.43 | 30.4 | 29.5 | 12.1 |
| Gas, steam, electricity & AC supply (D35) | 2.25 | 20.7 | 18.7 | 7.0 |
| Petrol & gas extraction, mining & quarrying (B05–09) | 1.94 | 40.1 | 46.3 | 19.8 |
| Manufacturing, other (C13–33 excl 19) | 6.90 | 39.1 | 39.4 | 20.1 |
| Manufacturing, food (C10–12) | 1.25 | 13.9 | 14.2 | 12.3 |
| Crop & animal production (A01) | 1.12 | 8.4 | 10.3 | 9.5 |
| Forestry & fishing (A02–03) | 0.04 | 7.6 | 8.2 | 8.1 |

CBES Late Action is the NGFS Delayed Transition (disorderly) scenario as
operationalised by the Bank (CBES results PDF p. 21).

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

- **Aggregate: expected 60,718, actual 79,547 → excess +18,829 (+31.0%).**
- Highest % excess: Education **+79.3%**, Agriculture/forestry/fishing **+54.7%**,
  Other services **+54.0%**, Information & communication **+46.1%**,
  Transport & storage **+45.8%**, Real estate **+42.3%**.
- Lowest: Water/waste **−12.1%**, Manufacturing **+14.8%**, Electricity & gas supply
  **+15.1%**, Mining & quarrying **+21.9%**, Administrative services **+20.9%**.
- The realized toll is concentrated in low-energy-intensity, consumer-facing services,
  not in the energy-intensive industrial sectors.

By CBES Chart 4.4 sector (`data/processed/excess_by_cbes_sector.csv`):

| CBES sector | expected | actual | % excess |
|---|---|---|---|
| Manufacturing (food) | 441 | 804 | **+82.3%** |
| Crop & animal production | 133 | 217 | **+63.2%** |
| Manufacturing (coke & petrol) | 3.5 | 5 | +42.9% (tiny cells) |
| Forestry & fishing | 52.5 | 70 | +33.3% |
| Petrol & gas extraction, mining | 105 | 128 | +21.9% |
| Gas, steam, electricity & AC supply | 262.5 | 302 | +15.1% |
| Manufacturing (other) | 5,110 | 5,569 | **+9.0%** |
| Rest of economy | 54,684 | 72,577 | **+32.7%** |

## 3. Backtest: did CBES/NGFS sectoral rankings predict the realised toll? **No.**

Command: `.venv/bin/python code/03_analysis.py` → `data/processed/rank_correlations.csv`.

- **Spearman ρ (CBES Late Action pp vs realised % excess, n=7) = −0.536 (p=0.215).**
- Early Action: ρ = −0.536 (p=0.215). No Additional Action: ρ = −0.143 (p=0.760).
- Pearson r (Late Action vs % excess): −0.573 (p=0.178).
- Robustness — window 2022Q2–2024Q4 (fully post-CIGA): ρ = −0.643 (p=0.119).
  Excluding bulk-processed cases: ρ unchanged (−0.536).
- The two CBES sectors with the *lowest* projected transition stress (crop & animal
  production +10.3 pp; food manufacturing +14.2 pp Late Action) had the *highest*
  realised excess insolvency (+63%, +82%); the highest-projected sectors (oil & gas
  extraction/mining +46.3 pp; other manufacturing +39.4 pp) came in at +21.9% and
  +9.0%, both *below* the rest-of-economy benchmark of +32.7%.
- Small-n caveat: with n=7 none of these correlations is statistically significant at
  conventional levels; the direction (negative, i.e. rank inversion) is the finding,
  not a precise magnitude.

## 4. Energy-intensity gradient — also inverted

- **Spearman ρ (ONS 2019 energy intensity vs % excess, n=18 SIC sections) = −0.255
  (p=0.307)**; window 2022Q2 onwards: −0.238 (p=0.341).
- OLS of % excess on log10(intensity): slope **−7.9 pp per tenfold intensity increase**
  (Figure 3).
- DiD (log quarterly insolvencies, 2019Q1–2024Q4, high-intensity tercile
  {A,B,C,D,E,H} vs low tercile {J,K,L,M,N,P}, post = 2021Q3+, section & quarter FE,
  SEs clustered by section): **high×post = −0.115 log points (SE 0.075, p=0.123),
  n=288** — high-energy-intensity sectors saw *smaller* insolvency increases.
  Ex-bulk counts: identical to 4 dp (−0.1154, p=0.123).
  (`data/processed/did_estimates.csv`)

## 5. Confounders (documented, not "controlled away")

Causal claims are deliberately avoided; the backtest is descriptive because the crisis
window is saturated with policy interventions:

1. **CIGA 2020 winding-up restrictions (Jun 2020–Mar 2022)** suppressed insolvencies
   before and in the first three quarters of the window; part of measured "excess" is
   mechanical catch-up. Robustness window 2022Q2–2024Q4 addresses this; the rank
   inversion *strengthens* (ρ = −0.64).
2. **Energy Bill Relief Scheme (Oct 2022–Mar 2023)** and **Energy Bills Discount
   Scheme (Apr 2023–Mar 2024, with an Energy & Trade Intensive Industries top-up)**
   subsidised exactly the high-energy-intensity firms CBES flags — one candidate
   explanation for the inverted gradient (scenarios assume no such fiscal shield).
3. CBES projects **credit impairments on large banks' books over 30 years**; realised
   insolvencies are dominated by small companies over 3.5 years. Chart 4.4 sector
   shares (e.g. oil & gas 1.94% of loan books) show bank exposure is skewed to large
   corporates that can absorb input-cost shocks; horizon and unit mismatch are
   inherent to any first backtest and are stated as such.
4. Industry is missing for ~2.2% of E&W records (section V excluded from all tables).
5. Bulk-processed cases (5,740 of 214,420 records) do not move any headline number.

## 6. Figures (all 300 dpi, Okabe-Ito colour-blind-safe, `code/04_figures.py`)

**Figure_1_timeline.png** — *Company insolvencies in England & Wales, quarterly index
(2019 average = 100), 2016Q1–2025Q4: the seven CBES climate-vulnerable sectors
(Chart 4.4 aggregate) vs the rest of the economy (top panel); DESNZ average
non-domestic gas and electricity prices in pence per kWh excl. CCL (bottom panel).
Grey shading marks the energy-crisis analysis window 2021Q3–2024Q4. Throughout the
crisis the rest of the economy rises above the climate-vulnerable aggregate — the
opposite ordering to the CBES sectoral stress ranking. CIGA insolvency restrictions
(Jun 2020–Mar 2022) explain the 2020–21 trough.*

**Figure_2_backtest_scatter.png** — *Realised excess company insolvencies (E&W,
2021Q3–2024Q4 vs 2019 baseline, %) against CBES Late Action projected change in
cumulative 30-year bank impairment rate (pp, digitised from Chart 4.4, p. 43), seven
sectors. Spearman ρ = −0.54 (n=7, p=0.22): the sectoral ranking is inverted, with
food manufacturing and agriculture (lowest projected stress) suffering the largest
realised excess, and other manufacturing plus oil & gas extraction (highest projected
stress) landing below the rest-of-economy benchmark (+33%, dashed line).*

**Figure_3_intensity_gradient.png** — *Realised excess company insolvencies by SIC
section (letters, E&W, 2021Q3–2024Q4 vs 2019, %) against ONS 2019 energy intensity
(TJ per £ million GVA, reallocated to final consumer, log scale), 18 sections.
Spearman ρ = −0.25 (p=0.31); OLS slope −7.9 pp per tenfold intensity increase. The
energy-crisis insolvency toll did not follow the energy-intensity gradient — if
anything it ran the other way, consistent with targeted non-domestic energy-bill
support and a services-led post-moratorium rebound.*

## 7. Reproduction

```bash
cd UK08-scenario-backtest
.venv/bin/python code/01_download.py   # manifests to data/raw/MANIFEST.md
.venv/bin/python code/02_clean.py      # processed tables to data/processed/
.venv/bin/python code/03_analysis.py   # all statistics above (stdout + CSVs)
.venv/bin/python code/04_figures.py    # figures/Figure_{1,2,3}*.png
```
