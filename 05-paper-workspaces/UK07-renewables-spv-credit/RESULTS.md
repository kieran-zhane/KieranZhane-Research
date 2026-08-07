# UK-7 Results — Cannibalisation and Credit: Revenue Risk in the UK Renewables Fleet

**Revision: Rev 4 — post-v2-adjudication repair (2026-08-07).** The v2 adversarial
run (attacks/V2-RUN.md) and the envelope check (attacks/ENVELOPE-CHECK.md) found
that `code/02_clean.py` halved every B1610 metered volume on the false premise
that the `quantity` field is MW; it is MWh per half-hour settlement period, a unit
pinned by the field's own ceiling (Seagreen's plant-level maximum is 0.9977 of its
nameplate half-hour energy cap, with zero periods above it in four years). The
divide is removed and the pipeline re-run: every AR3 attributed volume and premium
in £m doubles exactly (the arithmetic is linear in volume); per-MWh figures,
capture prices and indexed strikes are ratios of halved numbers and are unchanged.
The vintage premium is **£80.96 m**, not £40.5 m, and the earlier one-at-a-time
"bounded £40.5-66.4 m" statement is withdrawn: over all 1,080 admissible
combinations of the six computation conventions the total ranges **£0 m to
£242.28 m** with winning cells as recorded in §9.3. The A6 trend-share
percentages (98/81) are withdrawn as unstable; the A3 "declined its contract"
wording is withdrawn; the A5 zero is restated as series-specific. Sections below
carry the corrected values. Every number below was computed by the pipeline on
downloaded data. Reproduce with:

```
.venv/bin/python code/01_download.py   # all raw data incl. Elexon B1610; writes data/raw/MANIFEST.md
.venv/bin/python code/02_clean.py      # typed parquet tables in data/processed/
.venv/bin/python code/03_analysis.py   # all numbers below; CSVs in data/processed/analysis/
.venv/bin/python code/04_figures.py    # figures/Figure_1..8 (300 dpi PNG)
```

Downloaded 2026-07-16. All sources open (OGL v3 / Elexon open data); no API keys.

> **Rev 3 scope.** Section 9 answers the G5 red team (R1/R2/R3 + ADJUDICATIONS §A3)
> with new computations only — no new framing, no adopted numbers. Where a
> referee supplied an expected value, it was recomputed independently and the
> agreement (or disagreement) is recorded in §9.8.
>
> **Rev 3 presentation correction (2026-07-16).** Four partial-year 2026 cells in
> §(i) and §(iii) still carried Rev 2 values, which the snapshot note above
> predicted would move on re-download but which were not applied; and one figure
> in §9.3 was rounded inconsistently with its table. All re-verified against the
> Rev 3 CSVs and corrected: §(i) 2026 baseline IMRP 92.95 → **93.07**
> (`capture_ratios.csv`); §(iii) 2026 portfolio market revenue 1,630 → **1,639**,
> top-up 1,331 → **1,338**, total 2,961 → **2,977** (`payment_flows.csv`; top-up
> share 44.9 % unchanged); §9.3 Seagreen 688.0 → **687.9** GWh (CSV 687.949 at
> Rev 3; 1,375.898 after the Rev 4 unit correction; the
> rest of that table was 1 dp). **No full-year figure moved** — every value the
> audit and Referee 2 verified is unchanged, as the snapshot note states. The
> §(ii) 2026 row (56 negative hours, 116.5 MID, −41.08 minimum) was checked and
> is already correct.

## Data

| Dataset | Source | Rows | Span |
|---|---|---|---|
| Actual CfD Generation and avoided GHG emissions | LCCC Data Portal (CKAN) | 110,720 | 2016-06-30 to 2026-07-06 (daily, per CfD unit) |
| IMRP actuals (GB day-ahead hourly reference price) | LCCC Data Portal | 88,008 | 2016-06-30 to 2026-07-14 (hourly) |
| CfD Contract Portfolio Status (register) | LCCC Data Portal | 612 contracts | AR1–AR7 + Investment Contracts |
| Auction Outcomes (strike prices by round) | LCCC Data Portal | 569 projects | AR1–AR7 |
| Forecast CfD Payments | LCCC Data Portal | 1,380 | Q3–Q4 2026 determinations |
| Elexon MID (market index, half-hourly, cross-check) | Elexon Insights API | 328,542 raw / 164,166 SP after VW-aggregation | 2016-09-12 to 2026-07-16 |
| **CfD-to-BM-Unit mapping** *(Rev 3)* | LCCC Data Portal | 161 rows / 115 CfDs | current mapping |
| **Elexon BM Unit registry** *(Rev 3)* | Elexon Insights API | 3,035 BMUs | current |
| **Elexon B1610 metered output, AR3 offshore BMUs** *(Rev 3)* | Elexon Insights API | 891,880 half-hourly rows (20 BMUs) | 2022-07-13 to 2026-07-09 |
| REPD Q1 2026 | DESNZ | 14,316 parsed records (manifest line count 15,919 incl. embedded newlines) | GB+NI planning database |

Provenance, URLs and sha256 checksums: `data/raw/MANIFEST.md`.

**Snapshot note (Rev 3).** LCCC updates daily, so Rev 3 re-downloaded on 2026-07-16
(Rev 2: 2026-07-15). Every **full-year** figure R2 verified is *unchanged*
(offshore 2024 capture ratio 0.9249; offshore 2025 0.9143; onshore 2025 0.8892;
solar 2025 0.8484; 2025 negative hours 168; AR4 2025 gap −£2.95/MWh). Only the
2026 partial year moved (IMRP hours 4,655 → 4,679; +81 generation rows).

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
| 2026* | 0.90 | 0.89 | 0.91 | 93.07 |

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
Wind fleets generate **1.6–2.0× as much per day on negative-price days** as on
other days (intensity ratio restricted to adequately sampled years, §9.4) — a
driver of cannibalisation and of the AR4+ negative-price payment rule's bite.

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
| 2026* | 1,639 | 1,338 | 2,977 | 44.9 % |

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

**AR3 non-activation finding (as of the 2026-07-16 register snapshot):** zero of
22 AR3 contracts are Live; 15 (5,454.0 MW, all offshore wind) remain "Pre-Start
Date", 4 are terminated, and 3 are "Pre-MDD" (Remote Island Wind) — no AR3
generation appears in the settlement data. The statement is dated, not
timeless: the earliest register expected start (Sofia, 2026-07-31) postdates
the snapshot by 15 days. Contract-status table computed from the
portfolio-status register (03_analysis / contracts.parquet). *(Composition
corrected per audit/AUDIT.md D3.)* **Interpretation caution (audit):**
non-activation of the CfD ≠ plants not built — several AR3 offshore projects
are operational with register expected start dates 2026–2028; absence from CfD
settlement reflects delayed contract activation (merchant operation in the
interim), not absent generation. Only nine of the 22 contracts (49.4 % of
contracted MW, at Seagreen, Dogger Bank A and Dogger Bank B) could have
activated and did not; the vintage-wide "declined" wording of earlier drafts
is withdrawn (v2 A3).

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
  no AR3 contract had activated as of the 2026-07-16 snapshot. Sources: LCCC
  Actual CfD Generation dataset; LCCC IMRP actuals.*

---

# 9. Rev 3 — post-red-team computations

All produced by `code/03_analysis.py` (Rev 3 section) on the 2026-07-16 snapshot.

## 9.1 Price-base correction (R1 M1, R2 #1) — `auction_strikes_by_round.csv`

The old column `cw_strike_2012GBP_MWh` was **silently mislabelled**: AR7 rows carry
DESNZ's 2024 base. Fixed by renaming to `cw_strike_award_base`, adding an explicit
`price_base` column (2012 for AR1–AR6; 2024 for AR7), and adding
`cw_strike_2012_common` on one base.

**Deflator, verified not adopted.** DESNZ publishes AR7 in *both* bases, which
identifies it exactly: 65.45/91.20 = 0.717654 and 64.23/89.49 = 0.717733 →
**0.717694**. Independent corroboration: the CfD CPI indexation factor implied by
the settlement record for 2024 (contracts that activated; median across 17 units)
is **1.391**, against the DESNZ-implied 1/0.7177 = **1.3934** — agreement to 0.17 %.
The referees' 0.7177 is therefore confirmed by an independent internal route.

Capacity-weighted awarded strikes on a **common 2012 base**:

| Technology | AR4 | AR5 | AR6 | AR7 (as published, 2024) | **AR7 (2012 base)** | AR7 vs AR6 |
|---|---|---|---|---|---|---|
| Offshore wind | 37.35 | — | 57.39 | 90.91 | **65.25** | **+13.7 %** (real re-rating) |
| Onshore wind | 42.47 | 52.29 | 50.90 | 72.24 | **51.85** | **+1.9 %** (flat) |
| Solar PV | 45.99 | 47.00 | 50.07 | 65.23 | **46.82** | **−6.5 %** (a *decline*) |
| Floating offshore | 87.30 | — | 139.93 | 216.49 | **155.37** | **+11.0 %** (not +55 %) |

**Only offshore wind's post-AR4 re-rating survives the correction.** Onshore is flat
against AR5 (£52.29) and AR6 (£50.90); solar AR7 sits **below** AR6 and roughly at
AR5; floating rises 11 %, not the ~55 % the unadjusted sequence implies. Figure 8.

## 9.2 Six-hour consecutive negative episodes (R1 M2) — `six_hour_episodes.csv`

The AR2/AR3 carve-out triggers only on **≥6 consecutive** negative day-ahead hours;
Table 3's all-hours count is the AR4+ regime. Computed on the hourly IMRP series
with runs spanning midnight (`negative_episodes_all.csv` holds every run):

| Year | Episodes ≥6 h | Hours in them | All negative hours | Qualifying share | Longest episode | CfD gen on qualifying days |
|---|---|---|---|---|---|---|
| 2017 | **0** | **0** | 0 | — | 0 h | 0 GWh |
| 2018 | **0** | **0** | 0 | — | 0 h | 0 GWh |
| 2019 | **0** | **0** | 1 | 0 % | 1 h | 0 GWh |
| 2020 | 3 | 37 | 91 | 40.7 % | 17 h | 165.9 GWh (1.1 %) |
| 2021 | **0** | **0** | 8 | 0 % | 3 h | 0 GWh |
| 2022 | 2 | 14 | 22 | 63.6 % | 8 h | 358.8 GWh (2.1 %) |
| 2023 | 7 | 69 | 98 | 70.4 % | 17 h | 722.9 GWh (3.9 %) |
| 2024 | 9 | 78 | 155 | 50.3 % | 16 h | 974.9 GWh (4.1 %) |
| 2025 | **10** | **111** | 168 | 66.1 % | 17 h | 1,068.0 GWh (3.9 %) |
| 2026* | 3 | 39 | 56 | 69.6 % | 18 h | 310.5 GWh (2.0 %) |

**This replaces the §7.1 haircut anchor.** Two consequences:

1. **The "two orders of magnitude" claim is not computable and must be dropped.**
   The qualifying count in 2017–2019 — when the AR2/AR3 deals were financed — was
   **exactly zero**, not "near zero". A ratio against zero is undefined. The
   defensible statement: the AR2/AR3 carve-out produced **zero qualifying
   day-ahead episodes** in 2017–2019 and now triggers ~10 times a year, costing
   111 h in 2025. *(Rev 4: the unqualified wording used here at Rev 3 was
   withdrawn per v2 A5 — the zero is series-specific, holding on the hourly
   IMRP while the intraday MID records episodes in 2017 and 2019.)*
2. **The qualifying subset is substantial, not marginal.** R1 speculated it "could
   be a small fraction" of the all-hours count; it is **50–70 % since 2022**
   (66.1 % in 2025). The AR2/AR3 haircut is materially smaller than the AR4+ one
   but the same order of magnitude — 111 h vs 168 h in 2025.

## 9.3 AR3 deferral premium (R3 #2, ADJUDICATIONS §A3) — `ar3_premium_by_plant*.csv`

Computed from **real metered output**, not estimated:
`premium = Σ_h attributed_MWh_h × (IMRP_h − indexed_nominal_strike_h)`.

- **Output:** Elexon B1610 half-hourly metered generation, 20 BMUs, 891,880 rows.
- **Strike:** AR3 never activated, so **no indexed strike exists in the settlement
  record**. The 2012-real awarded strike (£39.650 / £41.611) is indexed with the CPI
  path identified from contracts that *did* activate (`indexation_path_by_year.csv`;
  median across 17–50 units/year, sd ≤ 0.028; validated against DESNZ above). This
  is the required correction to R1's M1(b): 2012-real strikes are **never** compared
  against nominal prices.
- **Window:** from 1 April of each contract's scheduled delivery year (auction
  register), i.e. once CfD payments were due.

| Plant | Strike (2012) | Attribution | Attributed output | Realized capture | Indexed strike | Premium |
|---|---|---|---|---|---|---|
| Seagreen | £41.611 | 454/1,075 = 0.422 | 1,375.9 GWh | £86.72/MWh | £59.21/MWh | **£37.85 m** |
| Dogger Bank A | £39.650 | 1.000 | 2,083.1 GWh | £74.73/MWh | £56.89/MWh | **£37.18 m** |
| Dogger Bank B | £41.611 | 1.000 | 199.9 GWh | £91.06/MWh | £61.35/MWh | **£5.94 m** |
| Sofia | £39.650 | 1.000 | −0.3 GWh | — | — | **−£0.00 m** |
| Dogger Bank C | £41.611 | — | **no BMU registered** | — | — | **£0.00 m** |

**AR3 vintage total: £80.96 m** on the stated conventions (carve-out-adjusted
**£82.19 m**; full observed merchant window incl. pre-delivery-year output
**£124.72 m**). By year: £0.08 m (2023), £9.37 m (2024), £34.14 m (2025),
£37.37 m (H1 2026). Cells rounded; totals at full precision. Figure 6.
*(Rev 4: all volumes and £m premiums doubled by the B1610 unit correction; the
Rev 3 values were computed under the withdrawn quantity/2 reading.)*

Notes that matter for the manuscript:

- **The realized total is an order of magnitude below R3's speculated "≈£X bn",
  not the two orders recorded at Rev 3** (that record was halved by the unit
  error). The option is real and the per-MWh premium is large (£17.8–29.7/MWh),
  but the realized total is accruing rather than banked **because most of the
  5,454 MW has barely generated**: Sofia is a net importer (−0.3 GWh,
  commissioning), Dogger Bank C has no registered BMU at all, and Dogger Bank B
  only began materially generating in 2026.
- **The carve-out adjustment raises the premium** (£80.96 m → £82.19 m). Correct:
  in a qualifying ≥6 h negative episode an active CfD pays no difference payment,
  so the counterfactual CfD generator also receives the negative market price and
  the premium in those hours is **zero**, not negative. Zeroing those hours
  removes a negative contribution.
- **Convention envelope (replaces the withdrawn attribution bound).** The earlier
  one-dimensional statement is superseded: across all **1,080 admissible cells**
  of the six coded conventions (window x carve-out x price series x indexation x
  attribution, with the quantity unit pinned as MWh per settlement period), the
  vintage total ranges **£0.0000 m** at (window=register_expected_start,
  carve=none, price=imrp_hourly, index=median, attribution=nameplate) — every
  register expected start postdates the metered data, so that window is empty —
  to **£242.2828 m** at (window=earliest_metered, carve=zero_all_negative_hours,
  price=imrp_hourly, index=q25, attribution=unity). The stated-convention figure
  sits at the **39th percentile**; excluding the 180 empty-window zeros the floor
  is **£51.39 m** at (delivery_year_plus1, none, mid_halfhourly_volume_weighted,
  q75, contracted_over_registry_gencap). Distribution: q25 £61.49 m, median
  £88.88 m, q75 £125.10 m. Derivation: attacks/ENVELOPE-CHECK.md Part 2
  (candidate_space.py, strict build).

**REPD status cross-tab (answers R1 M6(a) as a by-product):** Seagreen is the *only*
AR3 plant REPD records **Operational** (1,075 MW, since 2023-10-16). Dogger Bank A&B
(2,400 MW), Sofia (1,400 MW) and Dogger Bank C (1,200 MW) are all **Under
Construction**. So "5,454 MW of operational or commissioning offshore wind is running
merchant" overstates: 1,200 MW (Dogger Bank C) has no BMU and has never generated,
and Sofia's 1,400 MW has produced net −0.3 GWh.

## 9.4 Intensity-ratio sampling (R2 #2) — `negative_exposure.csv`

Added `n_negative_days`, a delta-method 95 % CI, an `adequately_sampled` flag
(≥10 negative days), and a **capacity-normalised (load-factor)** ratio that removes
the within-year fleet-growth confound R2 raised.

| Year | Negative days | Offshore ratio [95 % CI] | Onshore ratio [95 % CI] | Adequate? |
|---|---|---|---|---|
| 2019 | **1** | 1.877 [n/a] | 2.138 [n/a] | no |
| 2020 | 17 | 1.630 [1.46, 1.80] | 1.612 [1.38, 1.84] | yes |
| 2021 | **3** | **2.214** [1.97, 2.45] | 1.640 [1.21, 2.07] | no |
| 2022 | 7 | 1.926 [1.77, 2.08] | 1.837 [1.49, 2.18] | no |
| 2023 | 18 | 1.711 [1.54, 1.88] | 1.984 [1.68, 2.29] | yes |
| 2024 | 28 | 1.629 [1.45, 1.81] | 1.934 [1.65, 2.22] | yes |
| 2025 | 24 | 1.573 [1.38, 1.77] | 1.948 [1.72, 2.18] | yes |

**The headline "1.6–2.2×" must become "1.6–2.0×".** The 2.21 maximum is offshore
2021 — a **three-day** mean. Restricted to adequately-sampled years the wind range
is **1.573–1.984**. Capacity-normalised (load factor) it is **1.46–1.99**, so the
confound R2 flagged moves the lower bound but not the conclusion. Solar's "0.4–1.4"
endpoints are likewise 2019 (one day) and 2020.

## 9.5 Intraday ratio and MID coverage (R2 #3) — `intraday_ratio.csv`

| Year | 2017–19 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026* |
|---|---|---|---|---|---|---|---|---|
| MID/IMRP | **undefined** (IMRP = 0) | 1.764 | **4.062** | **3.023** | **2.143** | 1.555 | 1.443 | 2.080 |
| MID SP coverage | 94.8–95.2 % | 91.3 % | 92.7 % | 96.7 % | 96.7 % | 96.8 % | 97.0 % | 97.0 % |

**"1.4–2.1×" describes only 2020 and 2024–26.** It excludes 2021–2023 (4.06, 3.02,
2.14) and is undefined for 2017–2019, when the MID went negative while the day-ahead
never did. Full-year MID coverage after the zero-volume exclusion is **91.3–97.0 %**,
so **MID negative-hour counts are lower bounds** — to be stated wherever they appear.
(2016 coverage is 56.6 %: the MID series starts 2016-09-12.)

## 9.6 Mechanical-channel test (R1 M4) — `mechanical_decomposition.csv`, Figure 7

Tested with an **exact identity**, not a proxy:
`CR = mean_d(r_d) + N·cov_d(w_d, r_d)`, where `w_d` = daily generation weight and
`r_d` = daily capture price ÷ time-averaged hourly price.

Trend 2019→2025 (2022 excluded as the gas-crisis outlier, per the manuscript):

| Technology | Capture ratio | Price term | Concentration term |
|---|---|---|---|
| Offshore wind | 0.956 → 0.914 (−0.0096/yr) | 0.989 → 0.986 (−0.0002/yr) | −0.034 → −0.071 (−0.0094/yr) |
| Onshore wind | 0.940 → 0.889 (−0.0102/yr) | 0.986 → 0.974 (−0.0020/yr) | −0.046 → −0.085 (−0.0083/yr) |
| Solar PV | 0.957 → 0.848 (−0.0069/yr) | 1.015 → 0.944 (−0.0114/yr) | −0.057 → −0.096 (+0.0045/yr) |

**R1's M4 inference is wrong for wind and right for solar — reported as computed,
not adopted.** R1 inferred a constant concentration from the negative-day intensity
ratio, but that is a two-bin statistic defined on 1–28 days a year; it is *not* the
concentration effect. Across all ~365 days the covariance term is **not** flat: for
wind it does the falling while the price term is flat at ~0.985. For **solar** the
concentration term moves the *wrong way* and the price term carries the decline —
there R1's re-scoping is required. *(Rev 4: the Rev 3 trend-share percentages for
the wind fleets are withdrawn per v2 A6 — the share is a ratio of two fitted trends
whose denominator is small by construction, and across the 513 admissible
decomposition cells it is unbounded, changes sign, and is stable nowhere; the
qualitative split above, price term flat while the concentration term moves, holds
in every admissible cell and is what the manuscript now states.)*

**The honest limit, which R1 reaches by a different route.** Splitting the
concentration term (`N·cov = N·corr(w,r)·sd(w)·sd(r)`): for wind the driver is a
tightening negative output–price correlation (offshore −0.362 → −0.439; onshore
−0.368 → −0.453), with relative-price dispersion flat (~0.30 since 2020). But
`corr(w,r)` cannot separate *"the fleet's profile became more concentrated on cheap
days"* from *"the days the fleet generates on became cheaper because it generates"* —
the equilibrium cannibalisation channel. **So the trend claim still cannot be called
purely mechanical**, and the manuscript must scope it to "operates through the
measured output–price covariance", not "is arithmetic". R1's conclusion stands; R1's
stated evidence for it does not.

## 9.7 AR4 "first vintage below market" (R1 M5, R3 M6) — `ar4_composition.csv`

**The claim is false and must be corrected.** AR1 (−£49.60/MWh) and AR2
(−£79.81/MWh) both realized below their capture prices in 2022. The qualifier is
"the first vintage out of the money **at post-crisis price levels**".

Composition of the −£2.95/MWh 2025 headline — **narrower than R1 supposed**:

| Year | Technology | Units | Generation | Indexed strike | Capture | Gap |
|---|---|---|---|---|---|---|
| 2025 | **Solar PV only** | 17 | **257.9 GWh** | £65.68 | £68.63 | **−£2.95** |
| 2026* | **Solar PV only** | 28 | 522.0 GWh | £66.84 | £85.00 | **−£18.16** |

R1 expected "solar-dominated (plus some onshore)". It is **100 % solar PV** — no
onshore, no offshore. The base is **257.9 GWh = 0.95 %** of the 27,177 GWh
intermittent fleet, and AR4's defining 6,994 MW of offshore wind (£37.35, 2012) has
**not entered settlement at all**. Every appearance of −£2.95 must carry the
volume, the single-technology composition, and the absent-offshore caveat.

## 9.8 Referee expected values vs what I computed

| # | Referee | Expected | **Computed** | Verdict |
|---|---|---|---|---|
| 1 | R2 | onshore AR7 ≈ £51.8 (2012) | **£51.85** | ✅ confirmed |
| 1 | R2 | solar AR7 ≈ £46.8, below AR6 £50.07 | **£46.82** (−6.5 % vs AR6) | ✅ confirmed |
| 1 | R2 | floating ≈ £155, +11 % | **£155.37**, **+11.0 %** | ✅ confirmed |
| 1 | R1 | offshore AR7 ≈ £64.2–65.5 (2012) | **£65.25** | ✅ confirmed |
| 1 | R1/R2 | deflator 0.7177 | **0.717694**; corroborated by settlement-implied 1.391 vs 1.3934 | ✅ confirmed independently |
| 2 | R1 | six-hour subset "could be a small fraction" of all negative hours | **50–70 % since 2022** (111 of 168 h in 2025) | ⚠️ **contradicted** — subset is substantial |
| 2 | R1 | AR2/AR3 haircut "two orders of magnitude larger" | 2017–19 = **exactly 0** episodes → ratio **undefined** | ⚠️ **not computable**; claim must be dropped |
| 3 | R3 | AR3 premium "≈£X bn" | **£80.96 m** (Rev 4; the Rev 3 record of £40.5 m here is withdrawn — halved by the B1610 unit error) | ❌ **an order of magnitude lower, but the referee's instinct that the Rev 3 figure was too small was right** |
| 4 | R2 | 2019 = 1 negative day; 2021 = 3 | **1** and **3** | ✅ confirmed |
| 4 | R2 | adequately-sampled wind range ≈ 1.57–1.98 | **1.573–1.984** | ✅ confirmed |
| 5 | R2 | MID/IMRP 4.06 (2021), 3.02 (2022), 2.14 (2023) | **4.062, 3.023, 2.143** | ✅ confirmed |
| 5 | R2 | MID SP coverage 91–97 % | **91.3–97.0 %** (full years) | ✅ confirmed |
| 6 | R1 | intensity ratio flat ⇒ mechanical channel explains level not trend | Wind concentration term does the falling while the price term is flat (~0.985); trend-share percentages withdrawn as unstable (v2 A6) | ❌ **contradicted for wind**; ✅ holds for solar |
| 7 | R1/R3 | AR4 not the first below market (AR1 −49.60, AR2 −79.81) | **−49.60 / −79.81** | ✅ confirmed — claim is false |
| 7 | R1 | AR4 2025 ≈ 258 GWh, ~1 % of fleet, no offshore | **257.9 GWh = 0.95 %**, 100 % solar | ✅ confirmed (and narrower) |

## 9.9 New figures (300 dpi, colour-blind-safe, `code/04_figures.py`)

- **Figure_5_six_hour_episodes.png** — *Figure 5: Hours in ≥6-consecutive-hour
  negative episodes (the AR2/AR3 carve-out regime) against all negative hours (the
  AR4+ regime), GB 2017–2026. No qualifying episode occurred on the contractual
  day-ahead series in 2017–2019, when the AR2/AR3 deals were financed. Source:
  LCCC IMRP actuals.*
- **Figure_6_ar3_premium.png** — *Figure 6: Realized AR3 deferral premium, £80.96 m
  (Rev 4 corrected units), from metered half-hourly output × (day-ahead price −
  CPI-indexed nominal strike), by plant and year. Sofia and Dogger Bank C
  contribute nothing: neither has generated. Sources: Elexon B1610; LCCC.*
- **Figure_7_decomposition.png** — *Figure 7: Exact decomposition of the wind capture
  ratio into a price term and an output-price covariance term. The price term is
  flat at about 0.985; the concentration term does the moving over 2019–2025.
  Source: LCCC settlement record.*
- **Figure_8_price_base.png** — *Figure 8: Capacity-weighted awarded strikes as
  published (mixed price bases) and on a common 2012 base. Only offshore wind
  re-rates after AR4; onshore is flat and solar declines. Source: LCCC auction
  register; DESNZ AR7 dual-basis results.*

Figure 2's MID bar labels now print to one decimal (R2 minor 2: round-half-to-even
made the figure disagree with Table 3).

## Note for next stage (not attempted here)

Companies House SPV matching: link the 612 CfD register counterparties (and
REPD operators) to Companies House numbers to attach accounts/charges data for
project-credit analysis. The register's `Name_of_CFD_Unit` and REPD
`Operator (or Applicant)` fields are the join keys to fuzzy-match.
