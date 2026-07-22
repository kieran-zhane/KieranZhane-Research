# UK31 (E7) - Stage-0 identification report

Run: code/00_stage0.py against the real files in data/raw/carbon_forecast_archive/ on
2026-07-21 (shared venv). Machine-readable copy: results/stage0.json.

## Verdict: MARGINAL

The core design exists in the data and is well-powered, but three documented constraints keep
it thin on the axes the programme cares about. A MARGINAL verdict is a successful gate outcome:
it says build the national forecast-reliability-and-decision-regret paper, scope it honestly to
a single 12-month window, and treat the regional and marginal arms as bounded extensions rather
than headline claims.

## What the design needs, and whether the data shows it

The headline design is a forecast evaluation plus a decision-consequence simulation on the
national carbon-intensity signal. It needs, per half-hour target window: the forecast as it was
published at each horizon, and the settled actual. Both are present in one table
(national_intensity: window_utc, capture_utc, forecast, actual; horizon = window_utc minus
capture_utc). The checks below confirm the unit, the join and the horizons are all observable.

## Named Stage-0 checks (from NEXT-WAVE-ENERGY.md, E7)

Check (i): clone and audit the community archive's actual coverage and gaps.
Check (ii): confirm own forward capture is feasible (start the cron regardless of go/no-go).
Check (iii): re-scan the MEF / 24-7 literature for a GB operational-signal audit before
commitment (deferred to G2, per SPEC).

## Results (real numbers)

A. National forecast archive (the error record)
- 13 monthly databases on disk: 2023-03 to 2024-02 (12 months) plus 2026-07 (partial, 6 days).
- 1,954,558 national rows total; 1,281,810 forward forecasts (published before their target
  half-hour); 1,269,903 forecast-versus-actual error observations. This reproduces the
  project's own "all data" figure of 1,282,436 to within the partial-month edges.
- Per-month window coverage is 91 to 97% of the theoretical 48 half-hours per day across the
  full 2023 months; 2024-02 is a partial 6 days (the scrape stopped) and 2026-07 is the
  resumed partial month.
- Contiguity: one gap, 2024-02 to 2026-07, of 28 missing months. Longest contiguous run is
  2023-03 to 2024-02 (12 months). The README runbook explains the gap: GitHub auto-disables
  the scheduled workflow after 60 days without commits, and the project was resumed in
  July 2026.

B. Horizon observability and window-level join (the decisive check)
- Forward-forecast captures by horizon: 54,310 at 0 to 2h; 162,834 at 2 to 8h; 433,108 at
  8 to 24h; 645,137 at 24 to 48h; zero beyond 48h (the API's forecast horizon cap). Every
  device-relevant horizon is richly populated.
- 15,187 of 15,907 distinct target windows (95.47%) carry both a 24 to 48h-ahead forecast and
  a settled actual. The forecast trajectory joins to a final actual by window_utc with no
  cross-source matching required. RQ1 and RQ2 are computable.

C. Independent settled-actual series (context, not the scoring actual)
- reference.sqlite:ngeso_history holds 95,407 rows (94,798 with an actual) spanning
  2017-09-11 to 2023-03-31, about 5.4 years of NESO's published final national values.
- It ends where the forecast archive begins, so it overlaps the forecast archive on only 859
  windows (5.4%). It is therefore a historical-context and climatology series, not an
  independent cross-check of the 2023 forecasts. The scoring actual for the design is the
  in-table actual column (joined at 95.47%, check B), which is sufficient.
- ci_index_bands covers 2017 to 2030 (70 rows): the very-low to very-high thresholds needed to
  define the index-band decision boundaries for the regret strategies are available for the
  whole period.

D. Regional arm (a scoping constraint)
- regional_intensity has 18 regions and a forecast column but no actual column: the API
  publishes regional carbon intensity as a forecast only, with no measured regional outturn.
- Consequence: regional forecast-versus-actual accuracy is not directly observable from this
  source. Only forecast revisions are observable, or a modelled regional actual reconstructed
  from regional generation mix and emission factors (a modelled, not published, actual). RQ1's
  regional component is therefore limited and must be scoped or dropped. The national arm is
  unaffected.

E. Marginal-wedge inputs (RQ3)
- generation_mix is present per half-hour with nine fuel columns (biomass, coal, gas, hydro,
  imports, nuclear, other, solar, wind): 57,441 rows for 2023, 6,560 for 2024, 225 for the
  partial 2026-07. These are the average-mix inputs.
- Marginal-unit inference still requires Elexon fuel-mix / balancing-mechanism data (a
  separate open input, not in this download). RQ3 inputs exist; the wedge's cleanliness is
  unproven and the corner is academically crowded, so RQ3 stays a bounded extension.

F. Capture rate and own-forward-capture feasibility
- Representative month 2023-06: 1,451 distinct capture slots over 32.9 days against a
  twice-hourly ideal of 1,580, a capture rate of about 91.8%, with zero recorded gap rows.
  This matches the project's stated ~90% capture and confirms gaps are treated as gaps.
- Live API probe on 2026-07-21 returned forecast 184 and actual 174 for a half-hour: both
  fields present, so an own twice-hourly forward capture is feasible immediately.

## Consequences for the build

- Build the national forecast-reliability-and-decision-regret paper (RQ1 national, RQ2). It is
  computable now on 1.27 million error observations and a 95.47% window join, with all
  device-relevant horizons populated.
- Scope the paper to the contiguous 2023-03 to 2024-02 window. State the 28-month gap as a
  boundary. The single-year span means the "skill drift through time" and multi-regime
  ambitions are out of reach; the "accuracy degrades when the signal is most valuable" question
  (RQ1) survives within-2023 as a wind-share and index-band conditioning, not as a cross-year
  drift claim.
- Treat the regional arm as revisions-only or drop it; do not claim regional accuracy against a
  published actual that does not exist.
- Keep RQ3 as a bounded average-versus-marginal wedge, adopt the RSER 2025 caveats, and re-scan
  the MEF literature before committing (G2 precondition).

## User-side standing action (recommended, not taken by this gate)

Start an own twice-hourly forward capture of the Carbon Intensity API now, independent of the
go / no-go on this paper. The live probe confirms feasibility; the archive gap of 2024-02 to
2026-07 is exactly the loss this mirror prevents going forward. Creating a scheduled task is a
persistent configuration change and is left for the user to authorise. A minimal loop fetches
the five endpoints (national intensity, regional, generation) every 30 minutes and appends to a
local SQLite, mirroring the community project's ingest step. Every un-captured slot is
permanently unrecoverable (the API keeps no history), so the value of starting is monotone in
time.
