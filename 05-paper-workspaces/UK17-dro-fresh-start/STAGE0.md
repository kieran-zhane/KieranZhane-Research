# UK-17 (CR-2) Stage-0 report: DRO fee abolition and eligibility cliffs

Run 2026-07-20 · code/00_stage0.py · machine-readable copy in results/stage0.json
All numbers computed from the raw files listed in data/raw/DATA-MANIFEST.md (all open
downloads, OGL v3, retrieved 2026-07-20).

## Verdict: PASS

The design exists in the data. All eight named identification checks pass; nothing is
registration-walled; no user-side unblock is needed.

## The named checks, with the real numbers

### S0.1 Existence and coverage of the monthly outcome

Long-run CSV (Individual Insolvency Statistics, June 2026 release): monthly England and
Wales counts 2000-01 to 2026-06, 318 months, zero calendar gaps, by instrument
(bankruptcy, DRO, IVA), seasonally adjusted and not, plus the creditor/debtor bankruptcy
split. The DRO series starts 2009-04 (the instrument's introduction). All five dated
reforms sit inside coverage with at least 12 months on each side:

- 2021-06 criteria widening: 146 pre / 61 post months
- 2023-02 DRO hubs: 166 / 41
- 2023-10 debt-packager referral ban in force: 174 / 33
- 2024-04 fee abolition: 180 / 27
- 2024-06 ceiling and vehicle-limit rise: 182 / 25

### S0.2 The April 2024 discontinuity is observable (the treatment is visible)

NSA DROs: March 2024 = 2,592; April 2024 = 3,808; May 2024 = 4,006; June 2024 = 3,869.

- Fee-only window (2024 Q2, before the 28 June 2024 ceiling change) vs 2024 Q1 mean:
  2,797 to 3,894 per month, +39.2%.
- Year on year at the step: April 2024 vs April 2023 +59.7%; May vs May +59.9%.
- Twelve months post (2024-04 to 2025-03) vs twelve pre: 32,902 to 45,925, +39.6%.
- Calendar 2024 vs 2023: 31,717 to 43,249, +36.4%.
- Post-reform record months continue through the sample (maximum 4,637 in 2026-03).

Cross-check against the proposal's claims: the proposal's "45,917 DROs in the year,
+41%" reconciles almost exactly with the observed 12-month post-reform sum of 45,925
(+39.6% on the corresponding pre window; small revision and window differences). The
proposal's "~78% within weeks" is NOT reproduced at monthly granularity; the observed
step is +47% month on month and about +60% year on year. The 78% figure evidently came
from a sub-monthly or commentary comparison; the paper should quote the monthly-granular
numbers. The step is unmistakable either way.

### S0.3 The substitution margin is observable

Bankruptcy and IVA monthly series are complete (zero missing months 2019-2026). Twelve
months post vs pre April 2024: bankruptcies 662 to 619 per month (-6.6%), IVAs 5,206 to
5,466 (+5.0%). Both margins move much less than DROs (+39.6%), so the decomposition of
the surge into acceleration, substitution and net entry has real variation to work with,
and the creditor/debtor bankruptcy split needed for the voluntary-filing margin is
present throughout.

### S0.4 Pre-period depth for the ITS and seasonal counterfactual

180 monthly DRO observations before 2024-04 (15 full years including the 2021-2023
reform layer to be modelled explicitly). Comfortably enough for seasonal structure.

### S0.5 The LA-level long-difference and the IMD join

Location workbook Table 3a (DROs by LA, 2015 to 2025): 316 lower-tier E&W LADs, of which
294 English; zero suppressed or missing DRO cells in 2023, 2024 or 2025. Join to IMD 2019
File 10 (317 LADs on 2019 boundaries): 285 of 294 English LADs match exactly (96.9%);
the 9 unmatched are the post-2019 mergers (North Yorkshire, Cumberland, Westmorland and
Furness, Somerset etc.), fixable with a deterministic 2019-to-current crosswalk at G1.
Coherence: the LA table's 2024 E&W DRO sum (43,016) is 99.5% of the long-run CSV's
calendar-2024 total (43,249), so the two publications agree. Ward-level CSV also loads
(30,278 rows) as the finer-geography reserve.

### S0.6 The provider-level IO layer (scoped honestly)

IVA Outcomes and Providers 2025, Table 3: 25 firms, annual registrations 2015 to 2025
AND monthly registrations January 2023 to December 2025 (36 months, spanning the October
2023 packager-ban and the 2024 DRO reforms, which is better than the annual granularity
the proposal assumed). Concentration is real: top-5 firms took 49.9% and the top firm
15.8% of 2023-2025 registrations. Finding that narrows RQ3: firm-level TERMINATION rates
are not published in this edition; termination outcomes exist only as aggregate cohort
rates by registration year (Table 2). RQ3's provider-outcome arm is therefore scoped to
registration dynamics and market structure, plus aggregate termination cohorts, unless
earlier editions (2021-2024, all still live) carry firm-level outcome tables (check at
G1). This is a scope adjustment, not a blocker.

### S0.7 Breathing Space granularity and the institutional comparators

The G1 confirmation the proposal flagged is resolved: Breathing Space is monthly inside
the long-run CSV (2021-05 to 2026-06, 62 months, standard and mental-health split;
2026 H1 mean 4,958 registrations per month). Scotland and Northern Ireland instrument
tables are present in the monthly workbook (the different-regime comparators for the
synthetic-counterfactual arm). The monthly IVA outcomes workbook also loads.

## Design facts to carry forward (not blockers)

1. The fee-only identification window is three months (2024-04 to 2024-06) before the
   ceiling change lands; thereafter the two reforms pool. The ITS treats both as dated
   steps; the fee elasticity headline rests on the Q2 window and on the eligibility
   margin being a different population (ceiling binds at 30-50k debt; the fee margin
   binds at the bottom).
2. IMD is England-only; Wales drops from the distributional arm (22 Welsh LADs).
3. The 2019-boundary crosswalk for 9 merged English LADs is needed at G1.
4. Provider transfer caveat and the November 2025 case-management backlog note apply to
   the firm-level registration series.

## Check-by-check condition table

- monthly_series_complete_no_gaps: PASS
- all_five_reforms_inside_coverage_with_12m_windows: PASS
- april2024_jump_observable: PASS
- substitution_series_complete: PASS
- preperiod_depth_60m_plus: PASS
- la_imd_join_above_90pct: PASS
- la_coherence_within_10pct: PASS
- provider_table_usable: PASS
