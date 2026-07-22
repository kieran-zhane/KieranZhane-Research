# UK-26 RESULTS - payment practices as a distress signal (G2)

All numbers below are computed by the pipeline in `code/` on the real downloaded
payment-practices export (98.9 MB, sha256 in `data/raw/DATA-MANIFEST.md`) and the
on-disk shared-infrastructure Gazette, register and accounts artefacts. Nothing is
estimated, assumed or carried over from Stage 0.

Scripts, all SEED=0 and deterministic, run in order: `01_panel.py` (6s, panel
assembly), `02_headline.py` (32s, the named statistic), `03_attack_cessation.py`
(61s, the filing-cessation attack), `04_attack_composition.py` (97s, the
composition and mandate attack), `05_support.py` (77s, levels, nil returns,
autopsies and the cut table). The frozen matched-control design lives in
`code/common.py` and was fixed before any outcome comparison ran. Machine-readable
outputs: `results/panel.json`, `results/headline.json`,
`results/attack_cessation.json`, `results/attack_composition.json`,
`results/support.json`.

Analysis panel: 111,286 raw reports; one period-end typo row (year 3025) and 1,882
duplicate firm-period rows (same firm, same reporting period, latest filing kept)
are dropped, leaving 109,403 reports from 10,149 reporters, 2017 to 2026. 101,635
reports carry both signal fields (average time to pay and the share of invoices not
paid within agreed terms); 15,871 are nil returns, which are filings, not
missingness. 69 reporters have a subsequent Gazette insolvency event in the bounded
on-disk record (55 administrations, 9 CVL liquidator appointments, 5 winding-up
orders; events 2022-02 to 2024-11); the control pool is the 10,080 reporters with
no Gazette event in that record. Median filing lag after the period end is 29 days.

---

## The statistic named before the attack

The abstract-carrying statistic, named in `code/common.py` before computation: the
share of eligible failed reporters whose within-firm rise in average days to pay,
from their own baseline (mean of their first two valid disclosures) to their final
pre-insolvency disclosure, strictly exceeds the median rise among their matched
surviving controls, measured to the same calendar cutoff, the failed firm's last
observed filing date. Ties count against the hypothesis; the null under
exchangeability is one half; the interval is Wilson 95 per cent. Eligibility is at
least three valid disclosures filed before the event. Controls are reporters with
no Gazette event, at least three valid disclosures filed by the same cutoff, a
first valid period end within 12 months of the failed firm's (cohort alignment) and
the same SIC 2007 section where the failed firm's section is known. The share of
invoices not paid within agreed terms is the pre-named secondary metric on the same
design.

## Finding 1 (headline) - the named deterioration statistic is a null, and the null survives both attacks

55 of the 69 failed reporters are eligible (the other 14 have fewer than three
valid pre-event disclosures). Matched sets hold a median of 898 controls per event
(range 23 to 6,636); 43 of 55 events are sector matched, the rest cohort-only
because the failed firm's SIC is unknown (mostly dissolved firms) or its sector
cell is thin.

30 of 55 failed reporters deteriorate more than their matched-control median: 0.545
(Wilson 0.415 to 0.670), exact binomial p = 0.590. The mean placement of the failed
firm's change within its control distribution is 0.517 against a seeded
randomisation null with 95th percentile 0.564 (one-sided p = 0.338, 10,000 draws).
The magnitudes are as empty as the ranks: the median within-firm change in average
days to pay is +0.0 days for failed reporters, the median matched-control change is
+0.0 days, and the median paired difference is +0.5 days with a seeded bootstrap 95
per cent interval of -2.5 to +2.5 days. The late-share metric gives 27/55 = 0.491
(Wilson 0.364 to 0.619), median paired difference +0.0 points (bootstrap -2.5 to
+5.0).

Minimum detectable effect, as the null claim requires: with 55 events the sign
statistic detects a true exceedance share of 0.685 (equivalently 0.315) at 80 per
cent power and 5 per cent two-sided. Deterioration shares between roughly 0.5 and
0.68 cannot be ruled out at 55 events; what the data say is that the point estimate
sits at 0.545 and every variant of the design spans one half.

The attack was then run, before any defence, against the two obvious confounds.
The full cut table (`05_support.py`):

| cut | k/n | share | Wilson 95 | binomial p |
|---|---:|---:|---|---:|
| primary, avg days | 30/55 | 0.545 | 0.415-0.670 | 0.590 |
| primary, late share | 27/55 | 0.491 | 0.364-0.619 | 1.000 |
| naive event-date cutoff, avg days | 29/55 | 0.527 | 0.398-0.653 | 0.788 |
| naive event-date cutoff, late share | 29/55 | 0.527 | 0.398-0.653 | 0.788 |
| calendar-demeaned, avg days | 30/55 | 0.545 | 0.415-0.670 | 0.590 |
| calendar-demeaned, late share | 30/55 | 0.545 | 0.415-0.670 | 0.590 |
| sector-matched events only | 22/43 | 0.512 | 0.368-0.654 | 1.000 |
| actively filing controls, avg days | 30/55 | 0.545 | 0.415-0.670 | 0.590 |
| actively filing controls, late share | 31/55 | 0.564 | 0.433-0.686 | 0.419 |

Attack outcome: SURVIVES, as a null. The nine full-sample cuts range from 0.491 to
0.564 and every interval contains one half. Under the standing rule the abstract
quotes the least favourable cut for the null claim, which is the strongest apparent
signal: 0.564 (Wilson 0.433 to 0.686) on the late share against actively filing
controls, still indistinguishable from chance. A firm's own disclosed payment
deterioration, measured within firm against matched survivors, is not the distress
signal the regime's designers might have hoped for. What the two attacks found
instead is below.

## Finding 2 (attack 1, filing cessation) - the deterioration null is not a staleness artefact, and silence is the real signal

Gap anatomy first, since a failing firm may simply stop filing. Across all 69
failed reporters the gap from the last filing of any kind to the event has median
15.1 months (p25 4.8, p75 33.5, maximum 71.6); 38 of 69 (0.551, Wilson 0.434 to
0.662) filed nothing in the 12 months before the event despite the half-yearly
duty. Among the 55 eligible firms the gap from the last valid disclosure has median
11.1 months (p25 3.6, p75 28.6). The final observed disclosure therefore sits about
one to two filing cycles before failure, and any last-report statistic is a
statistic about that vantage point.

Three tests of whether cessation manufactures the null:

- Naive event-date cutoff. Measuring controls to the event date instead of the
  failed firm's last filing date (controls fresher by construction) moves the
  headline to 29/55 = 0.527 on both metrics. Alignment is not hiding a signal.
- Staleness terciles. Splitting the 55 events by the gap: fresh (up to 5.5 months)
  9/19 = 0.474 (Wilson 0.273 to 0.683), mid (5.5 to 21.1) 11/18 = 0.611 (0.386 to
  0.797), stale (21.1 to 53.4) 10/18 = 0.556 (0.337 to 0.754). No gradient: even
  firms whose final disclosure lands within one filing cycle of failure show no
  excess within-firm deterioration. The cells are small (MDE per tercile is a share
  of about 0.80), so this rules out only large fresh-report effects, but the point
  estimate in the freshest cell is on the wrong side of one half.
- Silence as a predictor in its own right. At each event date, the failed firm is
  scored silent if it filed nothing in the prior 365 days, and the same score is
  computed for its cohort-and-sector matched controls (duty established at least
  550 days, so at least one half-yearly report has fallen due since first filing;
  one young failed firm excluded). Failed: 37/68 = 0.544 silent (Wilson 0.427 to
  0.657). Matched controls: mean silence rate 0.269 (median 0.270; pooled
  49,323/172,371 = 0.286). Expected silent failed under the control rates is 18.3;
  observed is 37; a seeded simulation from the per-event control rates produces 0
  of 10,000 draws at or above 37, one-sided p below 0.0001. Risk ratio 2.02;
  Newcombe difference +0.258 (+0.140 to +0.371).

Silence at the event date is roughly twice as common among failing reporters as
among matched survivors, and the deterioration null is not rescued by any
cessation correction the data allow. The composite margin, silent at the event or
deteriorating beyond the control median, covers 50/68 = 0.735 (Wilson 0.620 to
0.826) of failed reporters, but that composite mixes a real signal with a chance
level component and is reported for completeness, not as a headline.

## Finding 3 (attack 2, composition and mandate) - the null is not composition, and the mandate changes cannot touch it

- Calendar drift is real and the design already nets it out. The panel median late
  share falls from about 25 to 15 points and median average days to pay from 35 to
  31 between 2018 and 2025 (`results/panel.json`), so a raw within-firm change
  fights a population tide. Recomputing the headline on half-year panel-median
  demeaned values moves it to 30/55 = 0.545 on both metrics: nothing.
- Sector composition differs exactly as the confound feared, and it still does not
  produce the signal. Construction (SIC section F) is 23.4 per cent of failed
  reporters with known SIC (11/47, Wilson 0.136 to 0.372) against 5.8 per cent of
  the panel. But construction events show no within-firm deterioration signal
  (4/10 = 0.400, Wilson 0.168 to 0.687), non-construction known-SIC events give
  18/33 = 0.545 (0.380 to 0.702), and restricting to the 43 sector-matched events
  gives 22/43 = 0.512 (0.368 to 0.654).
- Mandate changes cannot reach the events. All 55 final pre-event disclosures were
  filed under Regime-1; no failed reporter was ever measured under the 2024-25
  amendments (Regimes 2 and 3 enter the export only from 2024).
- Population churn is modest and cohort-matched away. Distinct filers per year run
  6,306 to 7,536 across 2018-2025 with 213 to 834 entrants a year after the 2018
  wave; 48 of 55 eligible failed firms have their first valid period end in
  2017-18, and controls are matched within 12 months of first valid period end by
  construction.
- Quiet controls are not flattering the comparison. Restricting control sets to
  firms that themselves filed within 365 days of the event date (removing possible
  hidden shrinkage or distress among controls) gives 0.545 on average days and
  0.564 on the late share, the least favourable cut quoted in Finding 1.
- The silence signal is not marginal-filer composition. Restricting both sides to
  firms with at least four lifetime reports: failed silent 26/54 = 0.481 (Wilson
  0.354 to 0.611) against a matched-control mean of 0.192, risk ratio 2.51, seeded
  simulation p below 0.0001. The least favourable silence cut is the primary one
  (risk ratio 2.02, difference +0.258 with interval +0.140 to +0.371), and it is
  the one quoted.

## Finding 4 - the distress content of the disclosed metrics is a level trait, not a drift

Post-attack decomposition, exploratory relative to the frozen headline: replacing
within-firm changes with levels on the identical matched sets,

| level measure | k/n | share above control median | Wilson 95 | failed median | control median |
|---|---:|---:|---|---:|---:|
| final average days to pay | 36/55 | 0.655 | 0.523-0.766 | 41.0 | 35.0 |
| baseline average days to pay | 35/55 | 0.636 | 0.504-0.751 | 43.0 | 36.0 |
| final late share | 40/55 | 0.727 | 0.598-0.827 | 40.0 | 20.0 |
| baseline late share | 36/55 | 0.655 | 0.523-0.766 | 37.5 | 26.0 |

Failed reporters pay later than their matched survivors throughout their disclosure
history, not just at the end: they enter the record already stretched (baseline
late share median 37.5 against 26.0) and leave it stretched (final late share
median 40.0 against 20.0, twice the control level, placement 0.727 with a Wilson
lower bound of 0.598, the one interval in this file clear of one half). The
within-firm drift statistic is a null because the deterioration largely predates
the first disclosure: the level discriminates, the change does not. This is why
Stage-0's raw peek (last-report days to pay 40.5 against a panel median of 33)
looked like a signal; it was a level gap, not a drift. The finding was not the
pre-named carrier and goes to the full-window replication as a named hypothesis,
not into the abstract.

## Finding 5 - failing reporters do not fade out through nil returns; they stop filing outright

The last pre-event filed report is a nil return for 0 of 55 eligible failed
reporters (Wilson upper bound 0.065) against a matched-control rate of 0.011 at the
same cutoff. Exit from the disclosure record ahead of failure is abrupt silence,
not a taper through no-payments returns, which is consistent with silence rather
than reported values carrying the signal.

## Finding 6 - autopsies: ISG and Buckingham replay the panel; Carillion is absent by construction

Carillion has 0 reports in the export, verified by string scan of the raw file: it
collapsed in January 2018 before its first report under the regime fell due.
Carillion motivates the regime; it cannot appear in the sample, and the manuscript
must say so.

A linkage nuance the full-window pull must fix: the ISG administration is one
multi-company Gazette notice from which the extraction takes a single company
number (06954059), so only ISG Fit Out and Buckingham Group Contracting sit in the
69-event set; the other five ISG entities are autopsy exhibits here, not linked
events.

| entity | reports | span | avg days first two -> last | late share first two -> last |
|---|---:|---|---|---|
| ISG Construction (00450103) | 13 | 2018-06 to 2024-06 | 41 -> 17 | 43 -> 21 |
| ISG Retail (02721627) | 13 | 2018-06 to 2024-06 | 36 -> 33 | 42 -> 51 |
| ISG Interior Services Group UK (02989004) | 13 | 2018-06 to 2024-06 | 32 -> 10 | 44 -> 50 |
| ISG Central Services (02997684) | 9 | 2020-06 to 2024-06 | 31 -> 35 | 26 -> 52 |
| ISG Fit Out (06954059, Gazette-linked) | 13 | 2018-06 to 2024-06 | 41 -> 33 | 35 -> 48 |
| ISG Engineering Services (10289327) | 11 | 2019-06 to 2024-06 | 31 -> 36 | 24 -> 49 |
| Buckingham Group Contracting (02181671, Gazette-linked) | 11 | 2018-06 to 2023-06 | 44 -> 39 | 20 -> 14 |

The ISG group's late share rises into the September 2024 administration in five of
six entities (to 48-52 per cent of invoices paid outside agreed terms), while its
average days to pay falls in three of them (Interior Services to 10 days,
Construction to 17): the two disclosed metrics move in opposite directions inside
one failing group, which is one concrete reason a single-metric drift statistic
carries so little. All six ISG entities filed their final report for the period to
June 2024 and failed within months, so the group is a fresh-filing failure;
Buckingham is the other mode, improving on both metrics into its final report
(late share 20 to 14) and then falling silent 14 months before its September 2023
administration. The two named autopsies span the two channels the panel analysis
found: levels and mixed drift while filing, then silence.

---

## Provenance, caveats and known limits

- Data. The full PPR export downloaded anonymously 2026-07-20 (111,286 reports,
  98,940,224 bytes, sha256 in `data/raw/DATA-MANIFEST.md`, Open Government Licence
  v3.0); Gazette insolvency notices from the shared on-disk sample (windows:
  winding-up orders and administrations 2022-01 to 2024-12, CVLs 2023 only);
  register snapshot 2026-07-01 for SIC and status. No registration wall crossed
  anywhere.
- The 69-event record is a deliberately bounded lower bound and the first G1
  scale-up action is the full 2017-2026 Gazette pull (Stage-0's register
  corroboration, 237 reporters in insolvency-adjacent status plus 532 dissolved,
  says the full record is several times larger). Every interval in this file is
  sized to 55 to 69 events; the MDE statements are the honest content of the
  nulls.
- Control contamination. Survivors are defined by absence from a bounded Gazette
  record, so the control pool contains firms that failed before 2022, after
  2024-12, or by CVL outside 2023. This attenuates every failed-versus-control
  contrast: the silence and level signals are if anything understated. The
  deterioration null could in principle also be attenuation, which is exactly what
  the MDE bounds and the full-window replication are for.
- Duty thresholds are unobservable here. A silent reporter may have legitimately
  left scope (fallen below the size thresholds, group restructuring), so silence
  is an observable screening signal, not proven non-compliance. The at-least-four-
  reports cut (risk ratio 2.51) shows the gap is not carried by marginal one-time
  filers; separating shrinkage from evasion needs the iXBRL threshold arm, which
  is the costed G1 accounts scale-up.
- Event dates are Gazette publication dates, which lag the underlying appointment
  or order by days to weeks; all gap statistics inherit that lag.
- Sector is register SIC at 2026-07 and is missing for 22 of 69 failed reporters
  (20 dissolved, 2 unclassified); their events are cohort-matched only, and the
  sector-matched-only cut (0.512) is in the headline table.
- Panel hygiene: one period-end typo row (year 3025) excluded; 1,882 duplicate
  firm-period rows dropped keeping the latest filing; nil returns (15,871) are
  treated as filings for the silence analysis and excluded from signal paths;
  100.0 per cent of nulls in the signal fields are flagged nil returns (Stage-0
  S0-2), so no silent missingness enters the valid-report set.
- Finding 4 (levels) is a post-attack decomposition, not the pre-named statistic;
  it enters the full-window replication as a named hypothesis, not the abstract.
- The silence comparison is prevalence at event dates under matched sampling, not
  a hazard model: control silence cannot be followed to a failure outcome inside
  the bounded window. The survival machinery waits on the full-window pull.
- What the design cannot support: no causal claim about payment behaviour; no
  incremental-signal-over-financials claim yet (the iXBRL covariate arm is G1);
  no gaming or bunching claims in this file (RQ3 substrate verified at Stage-0,
  analysis not yet run).
- Determinism. SEED=0 throughout; the stochastic elements (placement null,
  bootstrap, silence simulations) draw from seeded generators; the pipeline
  re-runs end to end in about 4.5 minutes on the shared venv.
