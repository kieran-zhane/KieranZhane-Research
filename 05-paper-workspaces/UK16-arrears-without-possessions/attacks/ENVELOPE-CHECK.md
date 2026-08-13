# UK-16 envelope check and reframe measurement

Run 2026-08-07 by the ANALYST. Tool: `_shared-tools/candidate_space.py` v1.0
(the shared, validated deriver; levels read off the pipeline sources, never
supplied). Script: `code/v2/envelope_check.py`. Log: `code/v2/envelope.log`.
Machine output: `code/v2/_envelope.json`. Deterministic, no RNG, shared venv.

ESTIMATOR VALIDATION BEFORE ANY EXTREME WAS TRUSTED: 102 published cells
reproduced to within 0.0015 of the paper's own JSON (E1 all 30 convention
cells, E1b all 18 severity cells, E2 all 15 published window cells, E2d the
same 15, E3 all 24 published cells). The estimators are the paper's own
algebra, re-run, not a reimplementation from prose.

## 1. Inputs taken as settled, not re-litigated

UK-37, under full v2 certification, settled the segment question against this
paper: the MLAR regulated against non-regulated comparison cannot be read
across the March 2016 second-charge reclassification (the workbook's Notes
sheet dates the move to 2016Q1 and states it three times; about 13.7 per cent
of the regulated arrears denominator arrives in the move quarter; a
documentation-first restriction to label-stable windows returns UNDERPOWERED,
quarterly dispersion about 280 against a Poisson allowance of about 18; a
further documented change at 2025Q2 reclassifies arrears cases as possessions
inside the terminal year). UK-16's own v2 register run corroborated all of it
on this exact table (V2-A1 UNDERPOWERED terminal with both substantive
OVERTURNED routes firing; V2-A2 OVERTURNED; V2-A4 OVERTURNED; V2-A5 WEAKENED,
the segment divergence dating to the moratorium unwind at 2021Q1, not to a
conduct instrument).

Separately and needing no attack: the recorded headline "2.55 to 3.82 across
cuts" is wrong on its face. The published regulated cuts run 2.554 to 7.513,
and 3.82 is the pooled 2023-25 figure, not a cut maximum.

Consequence for scope: every quantity built on the section A/B split across
2009 to 2023-25 is retired, which takes the segment contrast (2.55 / 3.82 /
0.98 and the perimeter-incidence sentences) and the mix-standardised half of
the "fully attacked" chain (1.40 / 1.22). The section C aggregate is invariant
to the A/B move (A + B equals the published C total on all six count items in
all 77 quarters), so the aggregate statistics survive the perimeter critique
and are what this envelope bounds.

One consequence for anyone re-running the check. The script still evaluates the
retired reference year, so three of the extremes it computes belong to that
scope and are deliberately absent from this record: 8.4005 and 3.1118 on the
severity-cut family, 0.004838 on the four-quarter window family, and 0.5297 on
the eight-quarter one, each at D_ref_year=2009. They are withheld rather than
overlooked. Printing them here would put figures from a retired scope back into
circulation, which is what the withdrawal sweep exists to prevent; recording
that they exist, and that the omission is deliberate, is the honest middle
course between publishing them and leaving a silent gap where a reader running
the code would find numbers this file does not mention.

## 2. Machine-readable extremes

Spaces: E1 headline convention grid; E1b severity family; E2 flow-matched
aggregate on the code-derived family; E2d the same statistic on the
data-derived (w, l) grid with UK-37's power floors; E3 the fully attacked
aggregate (RETIRED by section 1; enveloped for the record because the abstract
currently carries it). Cells: src = possession source, den = stock
denominator, w = inflow window length in quarters, l = lag in quarters,
mix = standardisation base, sev = severity cut. Reference year 2009 in every
cell. n = evaluated / admissible / full product per year stratum.

| space | statistic | year | n_eval | n_adm | n_prod | true_min | true_min_cell | true_max | true_max_cell | published_min | published_max | floor_correct | ceiling_correct |
|---|---|---|---:|---:|---:|---:|---|---:|---|---:|---:|---|---|
| E1 | headline C(Y) | 2023 | 10 | 10 | 10 | 3.549 | src=MLAR, den=Q1 | 5.161 | src=UKF, den=Q4 | 3.549 | 5.161 | YES | YES |
| E1 | headline C(Y) | 2024 | 10 | 10 | 10 | 3.080 | src=MLAR, den=Q1 | 3.763 | src=UKF, den=Q4 | 3.080 | 3.763 | YES | YES |
| E1 | headline C(Y) | 2025 | 10 | 10 | 10 | 2.484 | src=MLAR, den=Q3 | 2.652 | src=UKF, den=Q4 | 2.484 | 2.652 | YES | YES |
| E1 | headline C(Y) | all | 30 | 30 | 30 | 2.484 | src=MLAR, den=Q3, 2025 | 5.161 | src=UKF, den=Q4, 2023 | 2.484 | 5.161 | YES | YES |
| E1b | severity family | 2023 | 6 | 6 | 6 | 3.788 | sev=all arrears cases | 10.591 | sev=10 per cent or more | 3.788 | 10.591 | YES | YES |
| E1b | severity family | 2024 | 6 | 6 | 6 | 3.112 | sev=all arrears cases | 8.400 | sev=10 per cent or more | 3.112 | 8.400 | YES | YES |
| E1b | severity family | 2025 | 6 | 6 | 6 | 2.528 | sev=all arrears cases | 7.327 | sev=10 per cent or more | 2.528 | 7.327 | YES | YES |
| E2 | flow-matched C_flow(Y), code family | 2023 | 10 | 12 | 12 | 1.966 | src=MLAR, w=4, l=4 | 4.204 | src=UKF, w=4, l=0 | 1.966 | 3.761 | YES | NO, true max higher |
| E2 | flow-matched C_flow(Y), code family | 2024 | 10 | 12 | 12 | 1.884 | src=MLAR, w=8, l=4 | 2.615 | src=UKF, w=4, l=4 | 1.884 | 2.222 | YES | NO, true max higher |
| E2 | flow-matched C_flow(Y), code family | 2025 | 10 | 12 | 12 | 1.547 | src=MLAR, w=4, l=4 | 1.869 | src=UKF, w=8, l=4 | 1.547 | 1.812 | YES | NO, true max higher |
| E2s | duration share of log compression, pct | 2023 | 10 | 12 | 12 | 0.5 | src=UKF, w=4, l=0 | 49.2 | src=MLAR, w=4, l=4 | n/a | n/a | n/a | n/a |
| E2s | duration share of log compression, pct | 2024 | 10 | 12 | 12 | 25.9 | src=UKF, w=4, l=4 | 44.2 | src=MLAR, w=8, l=4 | n/a | n/a | n/a | n/a |
| E2s | duration share of log compression, pct | 2025 | 10 | 12 | 12 | 34.8 | src=UKF, w=8, l=4 | 53.0 | src=MLAR, w=4, l=4 | 35.9 | 53.0 | NO, true min lower | YES |
| E2d | flow-matched C_flow(Y), data grid | 2023 | 156 | 288 | 288 | 1.779 | src=MLAR, w=1, l=7 | 5.113 | src=UKF, w=1, l=0 | 1.966 | 3.761 | NO, true min lower | NO, true max higher |
| E2d | flow-matched C_flow(Y), data grid | 2024 | 156 | 288 | 288 | 1.273 | src=MLAR, w=1, l=11 | 2.821 | src=UKF, w=1, l=6 | 1.884 | 2.222 | NO, true min lower | NO, true max higher |
| E2d | flow-matched C_flow(Y), data grid | 2025 | 156 | 288 | 288 | 1.259 | src=MLAR, w=1, l=4 | 2.351 | src=UKF, w=1, l=9 | 1.547 | 1.812 | NO, true min lower | NO, true max higher |
| E2d4 | flow-matched, data grid, w >= 4 | 2023 | 90 | 216 | 216 | 1.821 | src=MLAR, w=4, l=7 | n/a | n/a | 1.966 | 3.761 | NO, true min lower | n/a |
| E2d4 | flow-matched, data grid, w >= 4 | 2024 | 90 | 216 | 216 | 1.518 | src=MLAR, w=4, l=8 | n/a | n/a | 1.884 | 2.222 | NO, true min lower | n/a |
| E2d4 | flow-matched, data grid, w >= 4 | 2025 | 90 | 216 | 216 | 1.395 | src=MLAR, w=4, l=2 | n/a | n/a | 1.547 | 1.812 | NO, true min lower | n/a |
| E3 | fully attacked, code family, RETIRED | 2023 | 10 | 12 | 24 | 1.347 | src=MLAR, w=8, l=4, mix=2009 | 3.831 | src=MLAR, w=4, l=0, mix=year | 1.347 | 3.426 | YES | NO, true max higher |
| E3 | fully attacked, code family, RETIRED | 2024 | 10 | 12 | 24 | 1.374 | src=MLAR, w=8, l=4, mix=2009 | 2.421 | src=MLAR, w=4, l=4, mix=year | 1.374 | 1.803 | YES | NO, true max higher |
| E3 | fully attacked, code family, RETIRED | 2025 | 10 | 12 | 24 | 1.220 | src=MLAR, w=4, l=4, mix=2009 | 2.116 | src=MLAR, w=8, l=4, mix=year | 1.220 | 1.425 | YES | NO, true max higher |

Parity census on E2d (does any admissible cell put the aggregate flow-matched
factor at or below 1): 2023 0 of 156; 2024 0 of 156; 2025 0 of 156. Cells
below the published per-year floor: 25 (2023), 22 (2024), 37 (2025).

Data-span minima for the RETIRED quantities, from the already-adjudicated
V2-A2 run (`attacks/V2-RUN.md`), cited not recomputed:

| quantity | published floor | grid minimum | winning cell | verdict on record |
|---|---:|---:|---|---|
| fully attacked aggregate, any year | 1.220 | 0.686 | (w=1, l=11), 2024 | OVERTURNED |
| fully attacked aggregate, 2025 | 1.220 | 0.974 | (w=1, l=4) | OVERTURNED |
| regulated segment, 2025 | 2.554 | 2.179 | (w=1, l=3) | WEAKENED band |

## 3. Reading, honestly in both directions

1. E1, the headline convention grid, is the first published bound in this
   programme that the derived space CONFIRMS exactly, floor and ceiling, every
   year. `03_headline.py` evaluated the full source x denominator product
   rather than a star, and the abstract's 2.48 floor is the true minimum of
   the derived space. Worth saying plainly.
2. E1b confirms Finding 3 in full: every severity cell in every year sits
   above the headline cell, so the severity attack fails against the claim in
   the informative direction at every point of its space.
3. E2's published floors (1.966 / 1.884 / 1.547) are the true minima of the
   code-derived family; the published tops are not bounds, because the paper
   never crossed its own UK Finance numerator with the window family. The
   error is in the favourable-to-nobody direction (a higher maximum), and the
   floor the standing rule cares about stands.
4. E2d repeats the portfolio's signature defect on the quantity the reframe
   promotes: on the data-derived grid the true floor sits below the published
   floor in every year (1.259 against 1.547 for 2025; 1.273 against 1.884 for
   2024), and not as a one-quarter-window artefact (w >= 4 still gives 1.395,
   1.518, 1.821). The lag of 2 quarters, which the paper never evaluated
   (its lags are 0 and 4 only), supplies the 2025 minimum under w >= 4. In
   the other direction, the sign is unbroken: 0 of the 468 cells computable
   on the data across the three years put the factor at or below parity.
5. E2s: the abstract's "(36 to 53 per cent across inflow-window conventions)"
   duration-share range is not quite the envelope of its own space once the
   source dimension is crossed in: the 2025 floor is 34.8 per cent. One point
   one percentage points, unfavourable direction, dated 2025.
6. E3 is retired by section 1. For the record its code-space floor (1.220) is
   the true minimum of that space, but the quoted family top excluded even
   cells the paper itself computed (mix-at-year cells up to 2.116 in 2025,
   3.831 in 2023), and on the data-span grid V2-A2 already returned
   OVERTURNED (0.686). Nothing here rehabilitates it.

## 4. What survives the reframe, and what the abstract can carry

Everything below is measurement on section C or outside MLAR's segment split,
and none of it is touched by the 2016Q1 move. Proposed abstract-carrying set
for the fixer (this stage edits no manuscript):

1. Headline: 2.53 against 2025 (3.79 against 2023, 3.11 against 2024),
   convention floor 2.48, envelope CONFIRMED (E1).
2. The attacked figure becomes attack A alone, flow-matched: 1.62 at the
   named convention; floor 1.55 on the paper's own family; 1.40 at the least
   favourable w >= 4 cell and 1.26 at the least favourable computable cell of
   the data-derived grid; above parity at every one of the 468 computable
   cells.
   Duration share of the log compression 35 to 53 per cent (48 at the exact
   identity), quoting 34.8 as the floor if the source cross stays in.
3. Severity (Finding 3) unchanged: conditioning deeper raises the factor at
   every cell, to 7.33 on the deepest 2025 band.
4. The episode-peak framing stays mandatory: against the 2015-19 norm there
   is no compression at all (0.87 to 0.92), so the claim is dated to the 2009
   peak by construction.
5. The Charter ITS null with the corrected MDE (11.6 per 1,000, 39 per cent),
   the geography finding (deprivation raises both margins, leverage splits
   them), the months-to-balance crosswalk, the 2008-10 conversion-outlier
   finding, the forbearance-measurement limit and the £20bn correction all
   survive untouched.
6. The segment split is reframed from the paper's central finding to a
   documented measurement limit: the 2016Q1 perimeter move (12.3 to 13.7 per
   cent of the regulated arrears denominator arriving in one quarter), the
   2025Q2 arrears-to-possession reclassification inside the terminal year,
   and the UNDERPOWERED label-stable restriction together mean public MLAR
   data cannot answer the perimeter-incidence question at the current
   standard. That is a finding about the data, in UK-37's mould, and it is
   the honest replacement for the title's "Confined to the Regulatory
   Perimeter", which must go.

Withdrawn strings this reframe adds (for `attacks/WITHDRAWN.txt` once the
fixer lands them; the file currently carries the round-1 withdrawals):
the regulated floor "2.55" and pooled "3.82" as abstract claims; "0.98,
parity with 2009"; "1.40" and "1.22" as fully attacked figures; "sits where
MCOB conduct rules and the Mortgage Charter bind"; "every computed cut lies
above 1" as stated of the fully attacked factor; "No definitional break is
visible".

## 5. Judgement log and limitations

- Dimensions were derived, not typed: stock conventions from the DENOMS
  comprehension and subscript assignment, sources from the NUMERATORS dict,
  windows from the paper's own loop iterables, lags and mix bases by
  data_derived callables scanning the pipeline's own call-site text (flagged
  runtime-derived, L3), the E2d grid from the workbook's quarter index with
  UK-37's certified power floors (events 25, denominator 500; no E2d cell
  tripped them, skips are span-infeasibility only).
- Baseline year was dismissed as a dimension, with the reason recorded in
  every space report: C(Y) is defined as R(2009)/R(Y), and the paper openly
  publishes the framing sensitivity (0.87 to 2.86 across 2008/2010/2019/
  2015-19 baselines). This is the one dismissal a referee could contest; the
  published alternative-baseline numbers are the answer, and they are already
  in RESULTS.md Finding 1.
- The CUTS tuple dismissal documents the truncation this check measures: the
  paper's six named cuts are a subset of the derived window-lag product, and
  the (12,4) cell the tuple omits is genuinely infeasible on the data (a
  lagged 12-quarter window for 2009 needs 2006 quarters; MLAR starts 2007Q1),
  so the code-family truncation is data-forced there; the REAL truncation is
  the lag grid (l in {0,4} against the feasible 0..11), which E2d measures.
- Space sizes are small (this paper's product spaces are tens to hundreds of
  cells, not UK-37's 6,720), so the star-versus-product gap is modest here;
  the binding envelope failure is E2d's lag dimension, not combinatorial
  explosion.
- L1/L2/L4 apply as always: dimensions varied outside the three parsed
  sources, by editing between runs, or over continua are invisible; the E2d
  grid bounds the window-lag continuum at quarterly resolution only.
- Gate: not run at this stage, per remit. `attacks/WITHDRAWN.txt` now exists
  with the round-1 withdrawn strings so the eventual sweep is explicit rather
  than heuristic; the fixer must extend it with the reframe withdrawals
  listed in section 4.
