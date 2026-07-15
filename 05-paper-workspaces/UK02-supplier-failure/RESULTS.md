# RESULTS — UK-2 "Energy-Supplier Failure and the Cap-Squeeze: Evidence from Public Market Data"

**Status: G2 results-real · Rev 2 — post-audit corrections applied (audit/AUDIT.md, verdict CONFIRM WITH CORRECTIONS).** All numbers computed 2026-07-15 by the commands shown, on data downloaded the same day (`data/raw/MANIFEST.md`). Python: `.venv` (`requirements.txt`).

Rev 2 changes vs Rev 1 (all audit corrections implemented):
- **C1** at-risk denominator convention disclosed; start-of-quarter (look-ahead-free) exposure dual-reported throughout (§2, §3).
- **C2** squeeze recomputed on a consistent TDCV basis (2.7 MWh elec / 11.5 MWh gas, matching the portal's restated cap series); anchors now −£975 (2021 Q4) / +£2,107 (2023 Q1).
- **C3** hazard-association framing; concentration p-value labelled descriptive (post-hoc window); M2 gas HR < 1 framed as conditional/mediation only (VIF computed); spark spread now enters a model (M4); working title revised to drop the causal "kills" phrasing.
- **C4** census narrative quarter-labels aligned to the code's convention; **C5** Bulb 1.7m-vs-NAO ~1.6m and Avro 580k-vs-600k count conflicts recorded in event `notes`; **C6** palette ΔE computation added as `code/05_palette_check.py`; **C7** Ofgem SoM Jan-2026 counting-basis footnote added; archived third-party HTML gitignored.

Pipeline (run in order from the paper folder):

```
.venv/bin/python code/01_download.py        # Ofgem data-portal chart data + Wikipedia founded years
.venv/bin/python code/01b_compile_events.py # failure event list, source archiving + validation
.venv/bin/python code/02_clean.py           # processed panels (TDCV-consistent squeeze; SOQ exposure)
.venv/bin/python code/03_analysis.py        # all statistics below
.venv/bin/python code/04_figures.py         # Figure_1..3
.venv/bin/python code/05_palette_check.py   # CVD palette validation (exit 0 = all PASS)
```

## 1. Data compiled (command: `01_download.py`, `01b_compile_events.py`)

| dataset | contents | rows / span |
|---|---|---|
| `data/raw/supplier_failures.csv` | failure events 2016–2025, each row with ceased-trading date, appointed SoLR, approx. customers, source URLs, and recorded count conflicts | **56 events** (51 domestic incl. Bulb special administration; 5 non-domestic-only) |
| `data/raw/ofgem_active_domestic_suppliers.csv` | Ofgem data portal: active domestic suppliers by fuel type (GB), quarterly end-of-quarter snapshots | Dec 2004 – Dec 2025; 40 (Dec-2015) → **70 peak (Mar-2018 and Jun-2018 snapshots, i.e. 2018 Q1/Q2)** → 17 (Dec-2025) |
| `data/raw/ofgem_supplier_entries_exits.csv` | Ofgem data portal: supplier entries and exits, quarterly | 2016 Q1 – 2025 Q4 |
| `data/raw/ofgem_elec_day_ahead_monthly.csv` | GB electricity day-ahead baseload, monthly average, £/MWh | Jun 2010 – Mar 2026 |
| `data/raw/ofgem_gas_day_ahead_monthly.csv` | GB gas (NBP) day-ahead, monthly average, p/therm | Oct 2009 – Mar 2026 |
| `data/raw/ofgem_spark_dark_spreads.csv` | Ofgem spark & dark spreads, monthly, £/MWh (spark central-efficiency used in M4) | Oct 2007 – Mar 2026 |
| `data/raw/ofgem_cap_costs_direct_debit.csv` | default tariff cap level + wholesale allowance per period, Direct Debit; **portal series is restated at current TDCVs (2,700 kWh / 11,500 kWh)** | 2018/19 winter – Jul-Sep 2026 (24 cap periods) |
| `data/raw/supplier_census_named.csv` | named supplier spells with Wikipedia-sourced entry years | 71 spells, 29 with entry year |

Event-list validation (enforced in code): every row ≥1 fetched source URL; **every 2021–22 failure ≥2 independent sources** (audit: all 32 carry 3–5). All 12 source pages archived HTTP 200 (`data/raw/SOURCES_ARCHIVE.csv`). External ground truth (audit §5): the NAO's June-2022 figures — 28 SoLR failures since July 2021 plus Bulb — match the pipeline count exactly; the 70-supplier 2018 peak matches the NAO exactly.

Descriptives (command: `03_analysis.py`, section A):

- Domestic failures by year: 2016: 1 · 2018: 7 · 2019: 8 · 2020: 4 · **2021: 26** · 2022: 3 · 2025: 2 (2017, 2023, 2024: 0)
- Approx. domestic customers affected, summed over events: **5,934,250** (Bulb largest at 1.7 m per the compiled lists; NAO reports ~1.6 m — conflict recorded in the event row)
- Census counting basis: Ofgem data-portal methodology (active licensed suppliers with customers, white labels excluded). *Footnote for the manuscript:* Ofgem's State of the Market highlights (Jan 2026) cites "22 active suppliers" on a different counting basis; the portal series (17 at Dec-2025) is this paper's stated basis.

## 2. Temporal concentration on the 2021 spike (command: `03_analysis.py`, section A)

**Descriptive statistic — the window (Aug 2021–Feb 2022) was chosen after inspecting the data; the p-values are not confirmatory tests.** Census snapshots are end-of-quarter survivor counts; both conventions reported (the end-of-quarter figure divides 2021 Q4 exposure by the 26 survivors counted *after* that quarter's 14 failures, hence the look-ahead-free start-of-quarter figures are the safer citation):

| quantity | end-of-quarter (Rev-1 convention) | **start-of-quarter (look-ahead-free)** |
|---|---|---|
| failures in window | 26/51 (51.0 %) | 26/51 (51.0 %) |
| supplier-months in window | 214/4,998 = 4.28 % | 282/5,067 = 5.57 % |
| exact binomial p (descriptive) | 2.3 × 10⁻²² | 1.5 × 10⁻¹⁹ |
| rate in window (per 100 supplier-months) | 12.15 | 9.22 |
| rate outside window | 0.52 | 0.52 |
| **rate ratio** | 23.2× | **17.6×** |

Peak months: Sep 2021 (9), Nov 2021 (9), Oct 2021 (4).

## 3. Population-level hazard model (PRIMARY; command: `03_analysis.py`, section B)

Quarterly Poisson GLM 2016 Q1–2025 Q4 (40 quarters, 51 events), offset log(active suppliers), HC0 robust SEs. "Squeeze" = cap wholesale allowance − market wholesale cost of the typical dual-fuel customer, both on the **current-TDCV basis (2.7 MWh elec + 11.5 MWh gas)**, per £500/yr shortfall; 0 pre-cap. All effects are **hazard associations**, not causal estimates.

| model (offset basis) | covariate | hazard ratio | 95 % CI | p |
|---|---|---|---|---|
| M1 (end-of-Q) | gas day-ahead, per +£50/MWh | 5.25 | 1.98–13.97 | 0.0009 |
| M1 (start-of-Q) | gas day-ahead, per +£50/MWh | 4.67 | 2.00–10.87 | 0.0004 |
| **M2a (end-of-Q)** | cap squeeze, per £500/yr shortfall | **3.03** | 1.94–4.74 | 1.2 × 10⁻⁶ |
| **M2a (start-of-Q)** | cap squeeze, per £500/yr shortfall | **2.73** | 1.95–3.82 | 4.9 × 10⁻⁹ |
| M2 joint (end-of-Q) | cap squeeze | 11.80 | 3.32–41.92 | 0.0001 |
| M2 joint (end-of-Q) | gas (conditional on squeeze) | 0.10 | 0.02–0.67 | 0.017 |
| M2 joint (start-of-Q) | cap squeeze | 9.42 | 2.87–30.90 | 0.0002 |
| M2 joint (start-of-Q) | gas (conditional on squeeze) | 0.12 | 0.02–0.77 | 0.025 |
| M3 NB robustness (end-of-Q, α=1) | cap squeeze | 6.48 | 2.00–21.04 | 0.002 |
| M3 NB robustness | gas | 0.25 | 0.03–1.86 | 0.18 (n.s.) |
| M4 spark spread (end-of-Q) | spark spread (central eff.), per +£10/MWh | 1.42 | 1.12–1.81 | 0.003 |

Interpretation (audit-checked): the M2 gas reversal is **not** a collinearity artifact — corr(gas, squeeze) = 0.28, VIFs 1.18–1.32 (computed in §B) — it is a conditional (mediation) decomposition: once the cap-vs-wholesale margin is held fixed, the raw gas-price gradient is absorbed. **The conditional gas HR < 1 must not be read as a protective effect.** Post-2022 quarters combine high gas prices with large positive allowances (+£2,107/yr in 2023 Q1) and zero failures; 2021 Q4 combines a −£975/yr shortfall with 14 failures. The negative-binomial check attenuates the gas term to non-significance while the squeeze term survives. The spark spread (a generation margin, M4) is positively associated with failure hazard but is a robustness/title check, not the retail mechanism.

### Lagged specifications (early-warning check; SOQ exposure; only pre-quarter information)

| spec | covariate | hazard ratio | 95 % CI | p |
|---|---|---|---|---|
| L1a | gas, lagged 1 quarter | 1.99 | 0.81–4.92 | 0.14 (n.s.) |
| **L1b** | cap squeeze, lagged 1 quarter | **1.86** | 1.15–3.00 | **0.012** |
| L2a | gas, lagged 2 quarters | 0.80 | 0.39–1.63 | 0.53 (n.s.) |
| L2b | cap squeeze, lagged 2 quarters | 1.43 | 1.03–1.99 | 0.032 |

Honest reading: the gas price *level* has no significant lagged association — the contemporaneous M1 gradient does not survive as a leading indicator. The **cap squeeze does carry one- and two-quarter-ahead signal** (L1b/L2b), and the allowance side of the squeeze is set in advance by Ofgem, so a squeeze-based indicator is partially ex-ante by construction. The paper's framing is therefore: *contemporaneous hazard association with the cap-squeeze mechanism, with modest lagged predictive content through the squeeze* — not general early-warning prediction from raw prices. (Lag models show overdispersion, Pearson χ²/df 2.8–5.3; treat CIs cautiously.)

## 4. Kaplan–Meier by entry cohort (command: `03_analysis.py`, section C)

Named subsample: 29 spells with Wikipedia-infobox entry years (year precision; entry = 1 July of founding year), 9 failure events. **Caveats: (i) entry years available for only 9 of 51 domestic failures; (ii) survivors enter via Wikipedia notability, which correlates with size/incumbency, so the incumbent survival advantage is partly a notability artifact. Log-rank p is descriptive.**

| cohort | n | events | S(10y) | median survival |
|---|---|---|---|---|
| pre-2010 incumbent | 15 | 2 | 1.00 | not reached |
| 2010–2014 entrant | 4 | 2 | 0.38 | 8.4 y |
| 2015+ entrant | 10 | 5 | 0.34 | 6.3 y |

Log-rank across cohorts: χ² = 12.58, p = 0.002 (descriptive).

## 5. Cox PH with time-varying covariates (command: `03_analysis.py`, section D)

lifelines `CoxTimeVaryingFitter`, supplier-month panel (29 suppliers, 2,314 supplier-months, 9 events, 2016-01–2025-12), ridge penalizer 0.01:

- gas day-ahead, per +£10/MWh: HR 0.970 (0.789–1.192), p = 0.77
- cap squeeze shortfall, per £500/yr: HR 0.942 (0.403–2.202), p = 0.89
- supplier age (years): HR 0.972 (0.933–1.012), p = 0.17
- age-only, unpenalized: **HR 0.836 per extra year of age (0.725–0.964), p = 0.014**

The supplier-level Cox is underpowered (9 events) and the named subsample under-represents 2021 crisis casualties; the population model (§3) is the paper's hazard-ratio estimate for market-wide covariates. The age gradient is directionally consistent with the KM cohort contrast.

## 6. Figures (command: `04_figures.py`; 300 dpi, Okabe-Ito CVD-safe palette)

Palette validation **computed by `code/05_palette_check.py`** (Machado et al. 2009 severity-1 protan/deutan simulation, CIE Lab ΔE; target ≥ 12): Figure 1 mark set min ΔE = 43.3; Figure 1c fill pair = 91.9; Figure 2 cohort set = 37.2; Figure 3 set = 33.8; all five checked sets PASS (worst pooled-across-figures pair 17.9, deutan — those marks never co-occur in one figure). Line styles / direct labels provide secondary encoding; single y-axis per panel.

- **Figure_1.png** — *Figure 1: The 2021 cap-squeeze failure cluster. (a) Monthly GB domestic supplier failures (SoLR appointments plus the Bulb special administration), 2015–2025; (b) GB day-ahead wholesale prices, monthly averages, £/MWh (gas converted from p/therm at 29.3071 kWh/therm); (c) price-cap wholesale allowance minus contemporaneous market wholesale cost, typical dual-fuel Direct-Debit customer on the current-TDCV basis, £/year — negative (vermillion) = squeeze; 2021 Q4 quarterly mean −£975/yr. Shaded band: Aug 2021–Feb 2022. Sources: Ofgem data portal; failure list compiled from Ofgem SoLR notices and four corroborating published lists.*
- **Figure_2.png** — *Figure 2: Kaplan–Meier survival by entry cohort, named subsample (29 suppliers, 9 failures; entry years from Wikipedia infoboxes, year precision; notability-selection caveat in §4). Shaded: 95 % CIs. Log-rank χ² = 12.6, p = 0.002 (descriptive).*
- **Figure_3.png** — *Figure 3: Cap-squeeze margin vs realised failure hazard, price-cap era (2019 Q1–2025 Q4). Points: quarters (x = cap wholesale allowance − market wholesale cost, £/year, current-TDCV basis; y = domestic failures per 100 supplier-months, end-of-quarter exposure). Curve: Poisson fit (M2a) with 95 % CI.*

## 7. Data provenance summary

- **Failure events**: Ofgem press releases/guidance (GB Energy, Solarplicity, Toto, Rebel, Tomato) + five published failure lists (The Energy Shop, EnergyScanner, AquaSwitch, Choose.co.uk, BusinessEnergyUK), fetched and archived 2026-07-15; per-row URLs in the CSV; ≥2 sources per 2021–22 event; count conflicts (Bulb, Avro, National Gas and Power) recorded in `notes`. Date discrepancies (± days, announcement vs appointment) noted per row; analysis is monthly/quarterly.
- **Census, wholesale prices, cap levels**: Ofgem data portal chart data served by everviz (`https://app.everviz.com/inject/{id}/`; audit confirmed payloads byte-identical to the live portal and OGL-licensed). The cap series is restated by Ofgem at current TDCVs; the squeeze uses the matching basis (see `02_clean.py`).
- **Entry years**: Wikipedia infoboxes via MediaWiki API (28 unique suppliers parsed; CC BY-SA — attribute in the data-availability statement).
- **Licence hygiene**: archived third-party HTML under `data/raw/sources/` is for local verification only and is gitignored (`.gitignore`); Ofgem data is OGL v3.
- Non-domestic-only failures (CNG, MA Energy, Xcel, National Gas and Power, Uttily) retained in `supplier_failures.csv` flagged `domestic_supplier=False`, excluded from the domestic analysis.
