# UK-7 Results — Cannibalisation and Credit: Revenue Risk in the UK Renewables Fleet

**Status: G2 (results-real).** Every number below was computed by the pipeline on
downloaded data. Reproduce with:

```
.venv/bin/python code/01_download.py   # downloads all raw data, writes data/raw/MANIFEST.md
.venv/bin/python code/02_clean.py      # typed parquet tables in data/processed/
.venv/bin/python code/03_analysis.py   # all numbers below; CSVs in data/processed/analysis/
.venv/bin/python code/04_figures.py    # figures/Figure_1..4 (300 dpi PNG)
```

Downloaded 2026-07-15. All sources open (OGL v3 / Elexon open data); no API keys.

## Data

| Dataset | Source | Rows | Span |
|---|---|---|---|
| Actual CfD Generation and avoided GHG emissions | LCCC Data Portal (CKAN) | 110,639 | 2016-06-30 to 2026-07-05 (daily, per CfD unit) |
| IMRP actuals (GB day-ahead hourly reference price) | LCCC Data Portal | 87,984 | 2016-06-30 to 2026-07-13 (hourly) |
| CfD Contract Portfolio Status (register) | LCCC Data Portal | 612 contracts | AR1–AR7 + Investment Contracts |
| Auction Outcomes (strike prices by round) | LCCC Data Portal | 569 projects | AR1–AR7 |
| Forecast CfD Payments | LCCC Data Portal | 1,380 | Q3–Q4 2026 determinations |
| Elexon MID (market index, half-hourly, cross-check) | Elexon Insights API | 328,494 raw / 164,118 SP after VW-aggregation | 2016-09-12 to 2026-07-15 |
| REPD Q1 2026 | DESNZ | 14,316 parsed records (manifest line count 15,919 incl. embedded newlines) | GB+NI planning database |

Provenance, URLs and sha256 checksums: `data/raw/MANIFEST.md`.

## (i) Capture prices and cannibalisation (Figure 1)

Capture price = generation-weighted mean of unit-day `Weighted_IMRP` (verified
unit-specific: up to 69 distinct values per day across units). Baseline =
time-averaged hourly IMRP. Full table: `data/processed/analysis/capture_ratios.csv`.

| Year | Offshore wind | Onshore wind | Solar PV | Baseline IMRP (£/MWh) |
|---|---|---|---|---|
| 2017 | 1.02 | — | 0.95 | 45.32 |
| 2019 | 0.96 | 0.94 | 0.96 | 42.94 |
| 2021 | 0.98 | 0.95 | 0.84 | 117.85 |
| 2022 | 0.86 | 0.87 | 1.00 | 204.70 |
| 2023 | 0.95 | 0.96 | 0.96 | 94.13 |
| 2024 | 0.92 | 0.88 | 0.89 | 72.52 |
| 2025 | 0.91 | 0.89 | 0.85 | 80.66 |
| 2026* | 0.90 | 0.89 | 0.91 | 92.95 |

*2026 partial (to early Jul). Solar PV fleet <30 GWh/yr before 2025 (five AR1
units), so early solar ratios are noisy; 2025–26 reflects the AR4+ build-out
(291.2 GWh 2025; 566.9 GWh in H1 2026 alone).*

Headline: **wind capture ratios fell from ~1.00–1.02 (2017–18) to 0.88–0.92
(2024–26; offshore 2024 = 0.9249)** — an 8–12 % generation-weighted revenue
discount to the market average, materialising as the CfD fleet grew from
1.5 TWh (2017) to 27.2 TWh/yr intermittent (2025: offshore 25,363 +
onshore 1,522 + solar 291 GWh). *(Range corrected per audit/AUDIT.md D1.)*

## (ii) Negative-price hours and exposure (Figure 2)

Primary series: LCCC IMRP actuals (hourly GB day-ahead price — the actual CfD
intermittent reference price). Cross-check: Elexon MID (half-hourly market
index; negative hours = negative SPs / 2). Tables:
`negative_hours.csv`, `negative_exposure.csv`.

| Year | Neg. hours (day-ahead IMRP) | Neg. hours (Elexon MID) | Min IMRP (£/MWh) |
|---|---|---|---|
| 2017 | 0 | 20.5 | 1.57 |
| 2018 | 0 | 5.5 | 9.09 |
| 2019 | 1 | 29.5 | −2.84 |
| 2020 | 91 | 160.5 | −38.80 |
| 2021 | 8 | 32.5 | −14.47 |
| 2022 | 22 | 66.5 | −44.51 |
| 2023 | 98 | 210.0 | −51.52 |
| 2024 | 155 | 241.0 | −23.77 |
| 2025 | 168 | 242.5 | −32.17 |
| 2026* | 56 | 116.5 | −41.08 |

Exposure of CfD generation (share of annual generation occurring on days with
≥1 negative day-ahead hour): offshore wind 11.9 % (2024), 10.0 % (2025);
onshore wind 13.8 % (2024), 12.1 % (2025); solar 9.9 % (2024), 6.2 % (2025).
Wind fleets generate **1.6–2.2× more per day on negative-price days** than on
other days (range of the intensity ratio over full years 2019–2025) — the mechanical driver of
cannibalisation and of the AR4+ negative-price payment rule's bite.

## (iii) CfD top-up vs market revenue (Figure 3)

Market revenue = generation × reference price (unit-day Weighted_IMRP for
intermittent; BMRP for baseload); top-up = actual CfD payments (negative =
generator pays back). Table: `payment_flows.csv`. Portfolio totals (£m nominal):

| Year | Market revenue | CfD top-up | Net total | Top-up share |
|---|---|---|---|---|
| 2017 | 243 | 420 | 663 | 63.4 % |
| 2019 | 775 | 1,496 | 2,271 | 65.9 % |
| 2021 | 2,118 | 997 | 3,115 | 32.0 % |
| 2022 | 3,488 | −346 | 3,142 | −11.0 % |
| 2023 | 1,932 | 1,394 | 3,325 | 41.9 % |
| 2024 | 2,261 | 2,360 | 4,621 | 51.1 % |
| 2025 | 2,730 | 2,640 | 5,370 | 49.2 % |
| 2026* | 1,630 | 1,331 | 2,961 | 44.9 % |

2022 is the only net-payback year (−£346 m; offshore −£173 m, onshore −£117 m,
baseload −£52 m, solar −£3 m). 25,910 of 110,639 unit-days have negative
payments. In H1 2026 the solar fleet as a whole is already a net payer
(−£9.71 m; AR4 solar alone −£9.80 m, partially offset by other rounds —
per audit/AUDIT.md D2).

## (iv) Strike vs reference price by allocation round (Figure 4)

Awarded strikes (2012 real £/MWh for IC–AR6; **AR7 values are stored in DESNZ's
2024 price base** — £89.49–£91.20 ≡ £64.23–£65.45 in 2012 prices per the official
AR7 results page (manuscript-stage verification); capacity-weighted, Final auction outcomes;
`auction_strikes_by_round.csv`): offshore wind AR1 117.77 → AR2 62.14 →
AR3 40.67 → AR4 37.35 → AR6 57.39 → AR7 90.91; solar AR1 65.80 → AR4 45.99 →
AR5 47.00 → AR6 50.07 → AR7 65.23; onshore AR1 82.04 → AR4 42.47 → AR5 52.29 →
AR6 50.90 → AR7 72.24.

Realized (nominal, generation-weighted; `realized_strike_vs_reference.csv`),
2025: Investment Contract strike £204.38 vs capture £73.83 (gap £130.55/MWh);
AR1 £153.44 vs £70.97 (gap £82.47); AR2 £86.60 vs £74.92 (gap £11.68);
AR4 £65.68 vs £68.63 (gap **−£2.95** — below market). In 2022 AR1 and AR2 both
paid back (gaps −£49.60 and −£79.81/MWh).

**AR3 non-activation finding:** zero of 22 AR3 contracts are Live; 15
(5,454.0 MW, all offshore wind) remain "Pre-Start Date", 4 are terminated,
and 3 are "Pre-MDD" (Remote Island Wind) — no AR3 generation appears in the
settlement data. Contract-status table computed from the portfolio-status
register (03_analysis / contracts.parquet). *(Composition corrected per
audit/AUDIT.md D3.)* **Interpretation caution (audit):** non-activation of the
CfD ≠ plants not built — several AR3 offshore projects are operational with
register expected start dates 2026–2028; absence from CfD settlement reflects
delayed contract activation (merchant operation in the interim), not absent
generation.

## Fleet context (REPD Q1 2026, operational GB+NI)

Onshore wind 15,271 MW (778 sites); offshore wind 15,129 MW (48); solar PV
10,918 MW (1,393); battery 4,755 MW (171). Table: `repd_operational_fleet.csv`.
The CfD register's 612 contracts thus cover only part of the fleet — merchant,
RO and FiT capacity carries the capture-price risk quantified above without a
strike-price hedge.

## Figures (300 dpi PNG, colour-blind-safe palette, produced by code/04_figures.py)

- **Figure_1_capture_ratio.png** — *Figure 1: Capture ratios (generation-weighted
  capture price ÷ time-averaged hourly day-ahead price) for the CfD offshore
  wind, onshore wind and solar PV fleets, GB 2017–2026. Values below 1 indicate
  price cannibalisation; open markers mark partial years. Sources: LCCC Actual
  CfD Generation dataset; LCCC IMRP actuals.*
- **Figure_2_negative_hours.png** — *Figure 2: Negative-price hours per year in
  the GB power market, 2017–2026: hourly day-ahead reference price (LCCC IMRP)
  and half-hourly intraday market index (Elexon MID, volume-weighted across
  providers). 2026 partial to mid-July.*
- **Figure_3_payment_flows.png** — *Figure 3: CfD portfolio revenue split
  between market revenue at reference prices and CfD top-up payments,
  £ million nominal, 2017–2026. Red segment: net generator payback in 2022.
  Bar labels give the net total. Source: LCCC Actual CfD Generation dataset.*
- **Figure_4_strike_vs_reference.png** — *Figure 4: Generation-weighted
  CPI-indexed nominal strike prices by allocation round vs the annual mean GB
  day-ahead price, 2017–2026. Investment Contracts and AR1 lock in strikes 2–3×
  recent market prices, while AR4 strikes sit at or below market. AR3 is absent:
  no AR3 contract has activated. Sources: LCCC Actual CfD Generation dataset;
  LCCC IMRP actuals.*

## Note for next stage (not attempted here)

Companies House SPV matching: link the 612 CfD register counterparties (and
REPD operators) to Companies House numbers to attach accounts/charges data for
project-credit analysis. The register's `Name_of_CFD_Unit` and REPD
`Operator (or Applicant)` fields are the join keys to fuzzy-match.
