# UK-40 Stage-0 gate: OpenFEMA NFIP Risk Rating 2.0 claims-side validation

Run date: 2026-07-23. Pipeline: code/00_stage0.py (shared venv, SEED=0), all numbers
below computed from live OpenFEMA API responses cached under data/raw/api_cache
(manifest in data/raw/MANIFEST.md; 63.4 MB total, well under the 2 GB cap).
Machine-readable results: results/stage0.json.
Verification: the full pipeline was independently re-run from the cached payloads
later the same day and every number below reproduced exactly; the carrier counts
were also cross-checked by hand against the raw cached API responses (quarterly
RR2.0 2022 counts sum to 3,201,989; SC 149,509/123,959; claims 2024 102,016;
Helene 58,071). The re-run also surfaced the v2 deprecation notice now recorded
in the access log.

## VERDICT: MARGINAL

The design exists in this data and every named check computed on real downloads, but
the phase-in overlap that powers the RR2.0-versus-legacy head-to-head is one loss
year deep, not five, and it is dominated by a single event. Exactly what is thin is
stated at the end. Nothing is blocked; no user-side action is needed.

## Access log

OpenFEMA API v2 endpoints (api/open/v2/FimaNfipPolicies, api/open/v2/FimaNfipClaims)
and v1 metadata entities (OpenFemaDataSets, OpenFemaDataSetFields) all served
programmatic requests with a polite identifying User-Agent; no registration, no
wall, no CAPTCHA. The fema.gov HTML dataset pages (403 to naive fetchers in the
scout session) were not needed; the official data dictionary was taken from the
OpenFemaDataSetFields API entity. The API intermittently returns HTTP 503 on
expensive year-plus-rateMethod conjunctive count queries under load; the pipeline
chunks these into quarterly windows (documented in code, cache-resumable). This is
load shedding, not a block.

Dataset state at retrieval: FimaNfipPolicies v2 recordCount 73,601,802;
FimaNfipClaims v2 recordCount 2,721,780; both lastRefresh 2026-07-21.

Deprecation notice (printed from the live metadata, recorded in stage0.json):
both v2 datasets are deprecated, their data frozen as of 1 June 2026, and the v2
endpoints will be removed by 15 October 2026, replaced by v3 successors (NFIP
Redacted Policies v3 and NFIP Redacted Claims v3; the FIMA prefix is dropped).
Consequences: the 2026 loss year in this gate is truncated at the freeze date,
and the G1 build must target the v3 endpoints and re-confirm field semantics
there. Neither changes the verdict; both are binding G1 items below.

## Check 1: rateMethod and premium field semantics (official dictionary). CONFIRMED

The Policies v2 data dictionary (81 fields) documents rateMethod with legacy codes
1-9 and A-W (Manual, Specific, PRP, newly mapped, and so on) plus a distinct value:
"RatingEngine : Risk Rated policies where FEMA calculates the rates based on various
risk factors". This is the Risk Rating 2.0 marker. The verifier relay is confirmed.

First-appearance census (national policies effective in month, computed):
2021-08: 0; 2021-09: 0; 2021-10: 52,288; 2021-11: 38,908; 2022-04: 293,408;
2023-04: 292,196. RatingEngine appears exactly at October 2021, matching the RR2.0
new-business start date (1 October 2021), and covers renewals from the 1 April 2022
phase (visible in the 2022-04 jump). The code cleanly separates RR2.0 from legacy
across the phase-in.

totalInsurancePremiumOfThePolicy [integer]: "Total Insurance Premium of the Policy
in whole dollars. Negative values indicate a refund." Present and usable; the
premium-as-risk-score numerator exists. Claims v2 (73 fields) also carries
rateMethod with the same code list, so realised claims attach to a rating regime
directly on the claim side.

## Check 2: Claims v2 coverage through the 2024-25 loss years. CONFIRMED

National claim counts by yearOfLoss (computed): 2020: 33,184; 2021: 46,697;
2022: 60,209; 2023: 21,684; 2024: 102,016; 2025: 13,114; 2026: 2,078.
Named events present in the floodEvent field (computed): Hurricane Ian 48,776;
Hurricane Idalia 5,521; Hurricane Helene 58,071; Hurricane Milton 21,664.
Coverage through the 2024-25 loss years is real. The register was refreshed two
days before retrieval, but the v2 data content is frozen as of 1 June 2026 (see
the deprecation notice above), so the 2026 loss-year count is truncated at the
freeze and late-reported 2025 claims may still develop on the v3 register.

## Check 3: join keys and granularity. CONFIRMED (cell-level, as pre-specified)

42 field names are shared between Policies v2 and Claims v2. Usable common cell
keys: censusTract (11-digit), countyCode, reportedZipCode, latitude/longitude
(rounded to 1 decimal place by design), ratedFloodZone, rateMethod, occupancyType,
originalConstructionDate, reportedCity; state via propertyState (policies) and
state (claims). There is no shared property or policy identifier (id is a row GUID).
The finest workable join is census tract by rating/structure attributes by time,
which is exactly the cell-level design the spec pre-commits to. Key completeness in
the South Carolina extract: censusTract non-null on 99.2 percent of policy rows and
99.8 percent of 2022 claim rows.

## Check 4: regimes by year and the phase-in overlap. CONFIRMED WITH A NARROWING

National policies by effective year (computed):

| year | total | RR2.0 (RatingEngine) | legacy | RR2.0 share |
|---|---|---|---|---|
| 2020 | 4,174,908 | 0 | 4,174,908 | 0.0% |
| 2021 | 4,089,509 | 132,597 | 3,956,912 | 3.2% |
| 2022 | 3,856,897 | 3,201,989 | 654,908 | 83.0% |
| 2023 | 3,737,194 | 3,733,275 | 3,919 | 99.9% |
| 2024 | 3,701,244 | 3,687,476 | 13,768 | 99.6% |
| 2025 | 3,572,415 | 3,559,013 | 13,402 | 99.6% |

Both regimes coexist at scale in the 2022 effective-year cohort (3.20m RR2.0 against
0.65m legacy), and the in-force overlap during calendar 2022 is larger still because
the 3.96m legacy policies effective in 2021 remained on risk into 2022 (terms run to
their renewal dates, legacy renewals permitted until 31 March 2023). The script's
pre-set console flag "both regimes above 1m in the 2022 cohort" printed False
(legacy 654,908): the 1m bar was a script convention, not a spec commitment, but it
is reported rather than buried. The overlap window is real; it is however confined
to loss year 2022 plus terms running into early 2023. From 2023 the legacy side is
extinct (0.1 to 0.4 percent, and the residual 2024-25 legacy codes need a semantics
check at G1 before any use).

## Check 5: seeded one-state sample panel (South Carolina, SEED=0). COMPUTES

Extract: all 149,509 SC policies effective in 2022 (RR2.0 123,959 / legacy 25,550)
and all 2,774 SC claims with loss years 2022-2025 (by year: 2022: 1,243;
2023: 541; 2024: 899; 2025: 91; top events: Ian 1,071, Helene 369, December
Nor'easter 322, Debby 288). Stored as parquet under data/processed/.

Tract-by-regime panel: 2,164 cells; 646 cells with at least 20 policies; 220 tracts
hold both regimes at 20-plus policies each (the within-geography overlap the design
needs). Exposure-weighted 2022 claim frequency per cell against the cell's mean
premium rate (premium per dollar of combined building and contents coverage):

- RR2.0 arm: 426 cells, 1,165 claims in cells; Spearman(premium rate, realised
  frequency) = 0.159 (p = 9.9e-04); cell-level AUC on the claim class = 0.865.
- Legacy arm: 220 cells, 51 claims in cells; Spearman = 0.281 (p = 2.3e-05);
  cell-level AUC = 0.850.

The premium-versus-realised-claims confrontation therefore computes end to end on
real data, in both regimes, at the pre-specified granularity. These are gate
statistics from one state and one cohort year; they are not paper results and no
direction should be read into the RR2.0-versus-legacy comparison from them.

Event concentration (pre-registered attack, quantified): 1,071 of 1,243 SC claims
with 2022 losses are Hurricane Ian (86.2 percent). Nationally Ian is 48,776 of
60,209 (81.0 percent) of 2022-loss claims. Leave-one-event-out is binding exactly
as the spec anticipated.

## Exactly what is thin (the MARGINAL content)

1. The regime head-to-head is one loss year, not five. The spec's RQ1 window
   "realised 2022-2026" holds only for the RR2.0 calibration leg. The
   legacy-versus-RR2.0 difference-in-discrimination lives in the October 2021 to
   March 2023 overlap, so its realisations are the 2022 loss year plus part of
   2023. Helene and Milton (2024) fall in a 99.6 percent RR2.0 book and provide no
   legacy comparator.
2. The overlap comparison is Ian-conditional at first pass. Ian is 81 percent of
   2022-loss claims nationally and 86.2 percent in the SC sample. The pre-registered
   leave-Ian-out robustness will rest on roughly 11,400 national non-Ian 2022 claims
   plus early-2023 losses, split across regimes; the MDE for that cut must be
   computed at G2 and may be wide.
3. Legacy-side claim events are scarce per state-cohort cell (51 in SC cells against
   1,165 RR2.0). The build must pool nationally and construct in-force (not
   effective-year) cohorts to give the legacy arm claim mass, at extra pipeline cost
   (exposure day-count weighting is already prototyped in the gate code).
4. G1 items surfaced: migrate the build to the v3 endpoints (v2 is deprecated,
   frozen as of 1 June 2026 and removed by 15 October 2026) and re-confirm
   rateMethod and premium field semantics on v3 before any pull; semantics of
   the residual 2023-25 legacy codes (3,919 to 13,768 policies per year);
   countyCode caveat in the dictionary (project-level counties; use censusTract
   or state for aggregation); censusTract vintage alignment across the two
   datasets (both dictionary entries reference decennial updates; the
   concordance must be pinned before any tract join).

## Consequence for the paper

Proceed to G1 with the design as specified, with RQ1 restated as: (a) the
difference-in-discrimination test inside the 2022(-early-2023) overlap window,
event-conditional caveats front and centre and MDE reported; and (b) the 2022-2026
RR2.0 calibration backtest (premium versus realised frequency and severity) as the
five-year leg. This is the narrowing the scout file itself flagged as the honest
risk; nothing found at Stage-0 contradicts the design, and every input the build
needs is open and downloading today.
