# UK-14 Stage 0 gate — VERDICT: MARGINAL (design exists; three thin axes named)

Run 2026-07-20 by code/00_stage0.py against real downloaded data (data/raw/, see
DATA-MANIFEST.md). Machine-readable results: results/stage0.json. MARGINAL here
means: every named identification check passes structurally and the paper's design
exists in the open data, but three coverage axes are thinner than the candidate
section assumed, and each one changes the paper's scoping. Nothing requires a
user-side unblock.

## Named check (i): wind-forecast archive BMU coverage and vintage consistency

National archive: 144,793 rows, one row per settlement period, 2018-04-17 to
2026-07-20, 3,017 of 3,017 calendar days present (100.0 per cent day coverage,
99.64 per cent of days with all 48+ settlement periods). Registered capacity grows
11,305 MW (2018) to 24,140 MW (2026), so the skill-drift RQ has its 2.1x fleet
growth in-sample. Archive and current-file schemas match.

Vintage consistency, the real finding: the archive's Forecast_Timestamp lies before
the target day for 98.8-100 per cent of rows in 2018-2022 and 2024, but only 65.8
per cent (2023), 86.6 per cent (2025) and 47.3 per cent (2026). Median target-minus-
stamp lag falls from ~27.6 h to 11.2 h (2026). The stamp behaves as a
publication/re-archival time in those years, so day-ahead status is not verifiable
from this file alone. Mitigation verified, not assumed: Elexon's WINDFOR dataset
serves every historic forecast vintage with a true publishTime (sample on disk:
16 vintages over 2 days, raw/elexon_windfor_sample_2023-06.json). The G2 pipeline
reconstructs day-ahead vintages from WINDFOR and uses the NESO archive as the
incentive-forecast cross-check.

BMU level: the portal's historic BMU resources cover 2024 (209 BMUs, 3,546,588
rows, complete year) and 2025 (214 BMUs, 3,683,474 rows, complete year) only, plus
a rolling current-day file (225 BMUs). No BMU archive exists for 2018-2023 or 2026
year-to-date. On the six sampled days (three storm, three calm) all 48 settlement
periods and 191-211 BMUs are present and 100 per cent of rows were issued before
the target day (09:00 D-1). Consequence: the unit-level audit is a two-full-year
sub-panel (7.2M rows, four named storms); the 2018-2026 skill-drift analysis is
national-level. This narrows the "unit-level, full-archive" claim of the proposal
and is the main reason the verdict is MARGINAL rather than PASS.

Join keys: NESO BMU names match Elexon B1610 metered-unit names (prefix-stripped)
at 86.12 per cent (180 of 209) on the Eowyn day; unmatched units are mostly
embedded or aggregated farms (e.g. AG-BEDF03) that are outside B1610 by
construction, which the curtailment-aware outturn handling must document.

## Named check (ii): demand-forecast archive granularity

Confirmed: the 2018-2026 historic day-ahead demand archive is CARDINAL POINTS, not
settlement periods (57,643 rows, 3,123 days, median 22 rows per day, 18 distinct
cardinal points, types F/P/T). However the Day Ahead Half Hourly Demand Forecast
Performance dataset provides a half-hourly day-ahead forecast WITH outturn and APE
from 2021-04-01 to 2026-07-20 (92,945 rows, 99.69 per cent of days complete).
Mean APE by year: 2.14, 2.36, 2.34, 2.41, 2.69, 3.21 per cent (2021-2026) — a
monotone deterioration since 2023 that is itself a headline-candidate result.
Design consequence: the demand arm runs half-hourly from 2021-04 and
cardinal-point from 2018; Elexon INDO (sampled, 48 SP/day) supplies independent
outturn.

## Named check (iii): PV_Live back-history alignment with NESO embedded-solar

The full embedded forecast archive is on disk: 37.6M rows across 2019-06-18 to
2026-06-25, ~8,600 hourly vintages per year, horizons 0-13 days. A day-ahead
extract (latest vintage issued the day before the target) covers 92.6-96.6 per
cent of file days per year and is saved to data/processed/embedded_da_*.parquet.
Alignment against PV_Live national outturn over five sample months spanning
2019-2026: the zero-offset join wins (corr 0.9632 on 2,924 daylight half-hours,
vs 0.9534 and 0.9473 at plus/minus 30 minutes), MAE 536 MW, bias -211 MW.
Capacity definitions: NESO embedded-solar capacity over PV_Live installed capacity
ratio is 0.879-1.017 across the sample months, so the definitions track each other
within ~12 per cent and the audit must normalise by stated capacity (NESO's own
definition document is on disk). Alignment is verified; the archive begins 2019-06,
not 2018, so the solar arm is 2019-06 onwards.

Note: the 2025 file introduces a source_file column and NESO migrated to a new
forecast system in June 2026 (the Jun-Dec 2026 dataset, verified reachable
server-side); the migration date is a mandatory break-test point in G2.

## Generic gate: events and the economic layer

All seven named storms (Arwen, Eunice, Babet, Henk, Isha, Darragh, Eowyn) are
covered by the national wind archive, the embedded day-ahead extract and the
half-hourly demand panel (7 of 7); four of seven (2024 onwards) also have BMU-level
forecasts. Economic translation verified on the Eowyn day: 48 settlement periods of
system prices (-19.0 to 140.6 GBP/MWh) with net imbalance volume present
(max absolute NIV 1,537 MWh).

## Why MARGINAL and not PASS or FAIL

The design exists end to end in open data: forecasts, outturns, joins, storms and
prices all load and connect with printed numbers. Three axes are thinner than the
candidate section assumed and are now scoped into the design rather than
discovered later:
1. BMU-level history is 2024-2025 only (two years, not eight);
2. national archive vintage stamps are unreliable in 2023/2025/2026 and day-ahead
   status there must be reconstructed from Elexon WINDFOR (mitigation verified on
   real data);
3. demand is half-hourly only from 2021-04 (cardinal points before), and embedded
   solar starts 2019-06.
No registration wall exists anywhere in the stack; no user-side action is needed.
Proceed to G1/G2 with the scoped design.
