# UK-26 RESULTS - payment practices as a distress signal (G2, post red-team)

All numbers below are computed by the pipeline in `code/` on the real downloaded
payment-practices export (98.9 MB, sha256 in `data/raw/DATA-MANIFEST.md`) and the
on-disk shared-infrastructure Gazette, register and accounts artefacts. Nothing is
estimated, assumed or carried over from Stage 0.

This file reflects the review round 1 corrections. The repaired control pool
(see the Red-team corrections section at the end) is now the paper's control
pool; the pre-repair numbers are preserved in `results/headline.json`,
`results/attack_cessation.json`, `results/attack_composition.json` and
`results/support.json`, and every repaired number is in
`results/redteam_fixes.json` with its pre-repair counterpart. Scripts, all
SEED=0 and deterministic, run in order: `01_panel.py`, `02_headline.py`,
`03_attack_cessation.py`, `04_attack_composition.py`, `05_support.py`,
`9x_redteam_fixes.py`. The frozen matched-control design lives in
`code/common.py` and was fixed before any outcome comparison ran.

Analysis panel: 111,286 raw reports; one period-end typo row (year 3025) and 1,882
duplicate firm-period rows (same firm, same reporting period, latest filing kept)
are dropped, leaving 109,403 reports from 10,149 reporters, 2017 to 2026. 101,635
reports carry both signal fields (average time to pay and the share of invoices not
paid within agreed terms); 15,871 carry the no-payments-made nil flag, and the two
states overlap: 8,103 nil-flagged reports carry values on both signal fields, and
the 7,768 reports with missing signal fields are all nil-flagged. Validity in the
pipeline is defined by field presence, not by the nil flag (a red-team correction
to the Methods description; the code was always field-presence). 69 reporters have
a subsequent Gazette insolvency event in the bounded on-disk record (55
administrations, 9 CVL liquidator appointments, 5 winding-up orders; events
2022-02 to 2024-11); those 69 belong to 56 corporate groups (see Finding 2a). The
repaired control pool is 9,888 reporters: the 10,080 with no Gazette event in the
bounded record, minus 6 whose company numbers appear in the on-disk Gazette CVL
census for 2022-2024 and minus 186 in insolvency-adjacent register status at
2026-07 (which removes, by company number, the five ISG entities that entered
administration inside the window via a multi-company notice). Median filing lag
after the period end is 29 days.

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

## Finding 1 (headline) - the deterioration statistic is a null on the primary metric on every cut; one post-review cut on the secondary metric is marginally clear of one half

55 of the 69 failed reporters are eligible (the other 14 have fewer than three
valid pre-event disclosures). Matched sets on the repaired pool hold a median of
869 controls per event (range 23 to 6,517); 43 of 55 events are sector matched,
the rest cohort-only because the failed firm's SIC is unknown (mostly dissolved
firms) or its sector cell is thin.

30 of 55 failed reporters deteriorate more than their matched-control median:
0.545 (Wilson 0.415 to 0.670), exact binomial p = 0.590. The mean placement of
the failed firm's change within its control distribution is 0.517 against a
seeded randomisation null with 95th percentile 0.564 (one-sided p = 0.334,
10,000 draws). The magnitudes are as empty as the ranks: the median within-firm
change in average days to pay is +0.0 days for failed reporters, +0.0 days for
their matched controls, and the median paired difference is +0.5 days with a
seeded bootstrap 95 per cent interval of -2.5 to +2.5 days. The late-share
metric gives 28/55 = 0.509 (Wilson 0.381 to 0.636), median paired difference
+0.25 points (bootstrap -2.5 to +5.0).

Minimum detectable effect, as the null claim requires: the normal-approximation
fixed point gives 0.685 (equivalently 0.315) at 55 events. The exact two-sided
binomial calculation, adopted at the protocol v2 round (`code/v2/_a2.json`),
gives a rejection region of k <= 19 or k >= 36 at n = 55 (size 0.0300), exact
power 0.7395 at a true share of 0.685, an exact 80 per cent MDE of 0.697 at 55
events (0.698 at the group-level 49), and 0.725 under a seeded permutation over
the 49 corporate-group blocks. Exact values are the quoted ones.

The pre-specified cut table, recomputed on the repaired pool
(`9x_redteam_fixes.py`, `rt3_after_pool_C`):

| cut | k/n | share | Wilson 95 | binomial p |
|---|---:|---:|---|---:|
| primary, avg days | 30/55 | 0.545 | 0.415-0.670 | 0.590 |
| primary, late share | 28/55 | 0.509 | 0.381-0.636 | 1.000 |
| naive event-date cutoff, avg days | 29/55 | 0.527 | 0.398-0.653 | 0.788 |
| naive event-date cutoff, late share | 29/55 | 0.527 | 0.398-0.653 | 0.788 |
| calendar-demeaned, avg days | 30/55 | 0.545 | 0.415-0.670 | 0.590 |
| calendar-demeaned, late share | 30/55 | 0.545 | 0.415-0.670 | 0.590 |
| sector-matched events only | 22/43 | 0.512 | 0.368-0.654 | 1.000 |
| actively filing controls, avg days | 30/55 | 0.545 | 0.415-0.670 | 0.590 |
| actively filing controls, late share | 31/55 | 0.564 | 0.433-0.686 | 0.419 |

Red-team cuts added at review (same statistic, same events):

| cut | k/n | share | Wilson 95 |
|---|---:|---:|---|
| strict-valid (nil-flagged reports out), avg days | 26/51 | 0.510 | 0.377-0.641 |
| strict-valid (nil-flagged reports out), late share | 26/51 | 0.510 | 0.377-0.641 |
| group de-duplicated (one event per corporate group), avg days | 26/49 | 0.531 | 0.394-0.663 |
| baseline-matched controls (same tercile), avg days | 30/55 | 0.545 | 0.415-0.670 |
| baseline-matched controls (same tercile), late share | 35/55 | 0.636 | 0.504-0.751 |

Attack outcome, restated after review. On the primary metric (average days to
pay) the null SURVIVES everything: its eight cuts (five pre-specified, three
red-team) span 0.510 to 0.545, the nine pre-specified cuts across both metrics
span 0.509 to 0.564, and every one of those intervals contains one half. On the
secondary
metric (late share) the null survives every pre-specified cut, but the
baseline-matched red-team cut, which restricts each event's controls to the
same tercile of the control baseline distribution to neutralise mean reversion
in a bounded metric, sits at 35/55 = 0.636 with a Wilson interval of 0.504 to
0.751: marginally clear of one half on the interval criterion (exact binomial
p = 0.058). Under the standing rule this is the least favourable cut in the
paper and the abstract quotes it. The honest statement is now: failing
reporters show no detectable within-firm deterioration on the disclosed average
days to pay under any cut; on the disclosed late share, deterioration masked by
mean reversion cannot be ruled out, and at 55 events the design cannot settle
it. Both metrics remain nulls on the frozen pre-specified accounting; the
qualification comes from a cut the review added and is reported with it.

## Finding 2 (attack 1, filing cessation) - the deterioration null is not a staleness artefact, and silence is the real signal

Gap anatomy first, since a failing firm may simply stop filing. Across all 69
failed reporters the gap from the last filing of any kind to the event has median
15.1 months (p25 4.8, p75 33.5, maximum 71.6); 38 of 69 (0.551, Wilson 0.434 to
0.662) filed nothing in the 12 months before the event despite the half-yearly
duty. Among the 55 eligible firms the gap from the last valid disclosure has median
11.1 months (p25 3.6, p75 28.6). The final observed disclosure therefore sits about
one to two filing cycles before failure, and any last-report statistic is a
statistic about that vantage point.

Three tests of whether cessation manufactures the null (repaired pool):

- Naive event-date cutoff. Measuring controls to the event date instead of the
  failed firm's last filing date (controls fresher by construction) moves the
  headline to 29/55 = 0.527 on both metrics. Alignment is not hiding a signal.
- Staleness terciles. Splitting the 55 events by the gap: fresh (up to 5.5 months)
  9/19 = 0.474 (Wilson 0.273 to 0.683), mid (5.5 to 21.1) 11/18 = 0.611 (0.386 to
  0.797), stale (21.1 to 53.4) 10/18 = 0.556 (0.337 to 0.754). No gradient. The
  cells are small (MDE per tercile is a share of about 0.80) and the terciles sit
  outside the least-favourable-cut accounting, which is over full-sample cuts.
- Silence as a predictor in its own right. At each event date, the failed firm is
  scored silent if it filed nothing in the prior 365 days, and the same score is
  computed for its cohort-and-sector matched controls (duty established at least
  550 days; one young failed firm excluded; no minimum-control threshold on this
  leg, an asymmetry with the drift leg that is stated, with the smallest control
  set at 14). Failed: 37/68 = 0.544 silent (Wilson 0.427 to 0.657). Matched
  controls on the repaired pool: mean silence rate 0.260 (pooled 46,823/168,596 =
  0.278). Expected silent failed under the control rates is 17.7; observed is 37;
  a seeded simulation from the per-event control rates produces 0 of 10,000 draws
  at or above 37 (one-sided p below 0.0001 at the simulation's resolution). Risk
  ratio 2.10 against the mean per-event control rate, 1.96 against the pooled
  rate; Newcombe difference against the pooled rate +0.266 (+0.149 to +0.379).

The composite margin, silent at the event or deteriorating beyond the control
median, is reported for completeness only (it mixes a real signal with a
chance-level component): 50/68 = 0.735 (Wilson 0.620 to 0.826). It is excluded
from the manuscript.

## Finding 2a (red team) - the 69 events are 56 corporate groups, and the silence signal survives de-duplication

Three deterministic rules cluster the failed reporters into corporate groups
(`rt4_groups`): a co-filing signature (one firm's pre-event filing-date set is a
subset of the other's, at least three shared dates, same last filing date), same
event date and type, and an identical distinctive first name token. Seven
multi-entity groups emerge: the McColl's complex (7 entities: Martin Retail
Group and Charnwait Management, administrations 2022-05-16; Bracklands, TM
Vending, TM Group Holdings, Thistledove and Martin McColl Retail, CVLs
2023-05-31, all seven sharing the identical five-date filing sequence ending
2020-08-13), Stewart Milne (3), Interserve (2), Wilko/Wilkinson (2), Communisis
(2), HHGL/Hampden (2) and Spicers/OfficeTeam (2, a cluster the review itself
missed: identical four-date co-filing signatures, CVLs 30 days apart, both
silent). 69 events collapse to 56 groups; the 68 duty-established silence events
collapse to 55.

- Group de-duplicated silence (one event per group, the group's first event,
  ties at the same date broken against the silence hypothesis): 28/55 = 0.509
  silent (Wilson 0.381 to 0.636) against a matched-control mean of 0.256 (pooled
  0.273). Risk ratio 1.99 against the mean rate, 1.87 against the pooled rate;
  Newcombe difference +0.236 (+0.108 to +0.363); 0 of 10,000 seeded draws reach
  the observed count. This is the cut the abstract quotes; its earlier
  superlative label is withdrawn (see the protocol v2 round below) and the
  abstract carries the v2 sweep range beside it.
- Second-stage events excluded (any event whose group has a strictly earlier
  in-sample event; their pre-event silence windows can postdate the group's own
  published failure, which is survivorship mechanics, not early warning): 9
  events out, 31/59 = 0.525 silent, risk ratio 2.04 (mean) / 1.92 (pooled),
  simulation p below 0.0001.
- v2 cut-space sweep (A4, `code/v2/_a4.json`): 648 cells crossing three
  de-duplication levels, three control pools, three matching rules, a tenure
  floor of four reports, a 30-day event-date shift, silence windows of 183, 365
  and 548 days and duty thresholds of 550 and 730 days. Pooled risk ratio 1.55
  to 2.94 over the 648 cells; seven cells, all sector-matched-events cells at
  the 548-day window under the 30-day shift (five of the seven on the
  pre-repair pool), have difference intervals covering zero; the minimum-ratio
  cell (17/47 = 0.362 against pooled 0.233, ratio 1.55, sim p 0.024) is not one
  of the seven. The registered condition fired, so the earlier superlative
  label for the group-level cut ("least favourable defensible") is withdrawn
  and the sweep range is reported wherever the group-level cut appears.
- Group de-duplicated drift (one event per group, ties broken against the null
  claim): 26/49 = 0.531 (Wilson 0.394 to 0.663), exact MDE 0.698 (normal
  approximation 0.695). Unchanged as a null.
  The three McColl entities in the eligible 55 carry literally identical
  within-firm changes (+2.5 on average days), so de-duplication matters for the
  independence assumption even where the point estimate barely moves.

## Finding 2b (red team) - silence operating characteristics

The silence comparison is prevalence at matched dates, and its operating
characteristics are now stated rather than implied (`rt6`): sensitivity 0.544 at
a matched-date control silence rate (false-positive rate) of 0.260; 31 of the 68
duty-established failed reporters never trip the silence flag before their
event. Among the 37 silent, silence onset (last filing plus 365 days) precedes
the Gazette date by a median of 21.6 months (p25 13.6, p10 5.3, minimum 1.6,
maximum 59.6). With the in-window base rate of 0.68 per cent, the implied PPV of
a silence screen at matched dates is 1.4 per cent, roughly 70 silent survivors
per silent failed reporter. Silence is detectable only 365 days after the last
filing by definition: the register's 29-day filing lag is its update lag, not
the silence-detection lag. Shifting event dates back 30 days (Gazette
publication lag) leaves the result unchanged (37/68, risk ratio 2.12 on the
mean rate).

## Finding 3 (attack 2, composition and mandate) - the null is not composition, and the mandate changes cannot touch it

- Calendar drift is real and the design already nets it out. The panel median late
  share falls from about 25 to 15 points and median average days to pay from 35 to
  31 between 2018 and 2025 (`results/panel.json`; the endpoint halves are partial
  and excluded from that description). Recomputing the headline on half-year
  panel-median demeaned values moves it to 30/55 = 0.545 on both metrics: nothing.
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
  firms that themselves filed within 365 days of the event date gives 0.545 on
  average days and 0.564 on the late share.
- The silence signal is not marginal-filer composition. Restricting both sides to
  firms with at least four lifetime reports: failed silent 26/54 = 0.481 (Wilson
  0.354 to 0.611) against a matched-control mean of 0.185, risk ratio 2.60 (mean)
  / 2.50 (pooled), seeded simulation p below 0.0001.

## Finding 4 - the distress content of the disclosed metrics is a level trait, and all four level intervals clear one half

Post-attack decomposition, exploratory relative to the frozen headline: replacing
within-firm changes with levels on the identical repaired matched sets,

| level measure | k/n | share above control median | Wilson 95 | failed median | control median |
|---|---:|---:|---|---:|---:|
| final average days to pay | 36/55 | 0.655 | 0.523-0.766 | 41.0 | 35.0 |
| baseline average days to pay | 35/55 | 0.636 | 0.504-0.751 | 43.0 | 36.0 |
| final late share | 40/55 | 0.727 | 0.598-0.827 | 40.0 | 20.0 |
| baseline late share | 36/55 | 0.655 | 0.523-0.766 | 37.5 | 26.0 |

All four intervals clear one half (a red-team correction: an earlier draft
wrongly called the final late share the only such interval). That baseline
levels separate as clearly as final levels is the point: failed reporters enter
the record already stretched and leave it stretched. The levels story is about
who fails, not about deterioration while observed; the within-firm drift
statistic is a null because the level gap predates the first disclosure. A
McNemar test on the identical 55 events (`rt8`) makes the levels-versus-changes
contrast a tested statement for the first time: on the late share, 19 events are
above the control median on the final level but not on the change, against 7 the
other way (p = 0.029); on average days the split is 10 against 4 (p = 0.180).
This is why Stage-0's raw peek (last-report days to pay 40.5 against a panel
median of 33) looked like a signal; it was a level gap, not a drift. The finding
was not the pre-named carrier and goes to the full-window replication as a named
hypothesis, not into the abstract's claims.

## Finding 4a (red team) - metric divergence is real but not distinctive

The two disclosed metrics move in opposite directions within firm for 21/55 =
0.382 of eligible failed reporters (Wilson 0.265 to 0.514) against a
matched-control mean of 0.310 (`rt7`). Opposite-signed movement is common
everywhere and only modestly elevated among failing reporters: the ISG anecdote
now has a panel statistic, and it carries the mechanism as a contributor, not a
distinctive marker.

## Finding 5 - the nil-return taper distinguishes nothing; exit on both sides is silence

The last pre-event filed report is a nil return for 0 of 55 eligible failed
reporters (Wilson upper bound 0.065) against a matched-control rate of 0.011 at
the same cutoff. The v2 contrast attack (A6, `code/v2/_a6.json`) makes the null
explicit: P(0 of 55) under the matched-control rate is 0.564 (0.477 pooled,
0.563 Poisson binomial), the Newcombe difference is -0.013 (-0.014 to +0.052),
and the control rate would have to exceed 0.053 for a zero count to be
surprising at the 5 per cent level. The taper is therefore not claimed as a
distinguishing behaviour of failing firms (the earlier framing of the zero
count as a contrast with tapering is withdrawn); what stands is that exit from
the disclosure record, on both sides, is silence rather than a taper through
no-payments returns. Caveat from the nil-validity audit (`rt5`): 8,103
nil-flagged reports carry values on both signal fields, so the flag itself is
unreliable as filed, and this finding is about the flag as filed.

## Finding 6 - autopsies: ISG replays the panel; Buckingham is the miss case; Carillion is absent by construction

Carillion has 0 reports in the export, verified by string scan of the raw file: it
collapsed in January 2018 before its first report under the regime fell due.
Carillion motivates the regime; it cannot appear in the sample, and the manuscript
must say so.

The ISG administration is one multi-company Gazette notice ("ISG ENGINEERING
SERVICES LIMITED and other companies") from which the extraction takes a single
company number (06954059), so only ISG Fit Out and Buckingham Group Contracting
sit in the 69-event set. The red-team consequence is no longer a nuance: the
other five ISG entities sat in the control pool until the repair (Red-team
corrections, item 3). 46 notices in the bounded sample are multi-company
notices of this kind.

| entity | reports | span | avg days first two -> last | late share first two -> last |
|---|---:|---|---|---|
| ISG Construction (00450103) | 13 | 2018-06 to 2024-06 | 41.0 -> 17.0 | 43.0 -> 21.0 |
| ISG Retail (02721627) | 13 | 2018-06 to 2024-06 | 36.0 -> 33.0 | 41.5 -> 51.0 |
| ISG Interior Services Group UK (02989004) | 13 | 2018-06 to 2024-06 | 32.5 -> 10.0 | 44.5 -> 50.0 |
| ISG Central Services (02997684) | 9 | 2020-06 to 2024-06 | 31.0 -> 35.0 | 26.5 -> 52.0 |
| ISG Fit Out (06954059, Gazette-linked) | 13 | 2018-06 to 2024-06 | 41.0 -> 33.0 | 35.0 -> 48.0 |
| ISG Engineering Services (10289327) | 11 | 2019-06 to 2024-06 | 31.0 -> 36.0 | 24.5 -> 49.0 |
| Buckingham Group Contracting (02181671, Gazette-linked) | 11 | 2018-06 to 2023-06 | 44.0 -> 39.0 | 19.5 -> 14.0 |

The ISG group's late share rises into the September 2024 administration in five of
six entities (to 48-52 per cent of invoices paid outside agreed terms), while its
average days to pay falls in four of them (Construction 41 to 17, Retail 36 to 33,
Interior Services 32.5 to 10, Fit Out 41 to 33): the two disclosed metrics move in
opposite directions inside one failing group. All six ISG entities filed their
final report for the period to June 2024 and failed within months, so the group is
a fresh-filing failure.

Buckingham Group Contracting is the miss case, and an earlier draft got it
wrong. It filed continuously to within 43 days of its September 2023
administration (last filing 2023-07-31, `failed_silent` false in the pipeline's
own output), improving on both metrics into its final report (average days 44 to
39, late share 19.5 to 14, final late share below the control median of 20). A
prior claim that it "fell silent 14 months before" its administration is
withdrawn: Buckingham was invisible on drift, on levels and on silence alike. It
is the paper's false-negative exhibit, and the register's three margins all
missed it.

---

## Red-team corrections (review round 1)

Every correction was verified against the artefacts before implementation, and
recomputed in `code/9x_redteam_fixes.py` (output `results/redteam_fixes.json`).
Before/after, in the order of severity assigned by the review:

1. Control-pool contamination (referee 2, confirmed). Five ISG entities that
   entered administration in September 2024, inside the bounded 2022-01 to
   2024-12 window, sat in the control pool with control_pool=True and register
   status In Administration, because the Gazette extraction takes one company
   number per multi-company notice. They appeared in the matched control sets
   of 26 of 55 eligible events (65 appearances). Repair: the control pool
   excludes (i) any reporter whose company number appears in the on-disk
   Gazette CVL census for 2022-2024 (6 reporters; the paper's own bounded
   record covers CVLs 2023 only) and (ii) any reporter in insolvency-adjacent
   register status at 2026-07 (186 reporters), which catches the ISG five by
   company number without name matching. Pool: 10,080 to 9,888. Effect:
   headline unchanged at 30/55 = 0.545; cut range moves from 0.491-0.564 to
   0.509-0.564; silence risk ratio moves from 2.02 to 2.10 (mean-rate
   denominator; the mean control rate falls from 0.269 to 0.260, the pooled
   rate from 0.286 to 0.278, the pooled-rate ratio rises from 1.90 to 1.96,
   and the Newcombe difference from +0.258 to +0.266, per
   `results/attack_cessation.json` against `rt3_silence_pool_C`); levels and
   nil-taper unchanged. The contamination had
   attenuated the paper's own findings, exactly as the referee predicted. A
   further cut excluding dissolved reporters from the pool (9,379 controls)
   moves the silence risk ratio to 2.18 and nothing else materially.
2. Event independence (both referees, confirmed and extended). The 69 events
   belong to 56 corporate groups; seven multi-entity groups identified by
   deterministic rules, including one (Spicers/OfficeTeam) the review missed.
   Group-level silence (28/55 = 0.509, risk ratio 1.87 against the pooled
   control rate, difference +0.236, interval +0.108 to +0.363) is now the
   abstract-carrying silence number; its superlative label was later withdrawn
   at the protocol v2 round and the v2 sweep range is carried beside it.
   Second-stage exclusion (9 events) gives 31/59 = 0.525, risk ratio 1.92
   (pooled): the survivorship-mechanics objection does not overturn the signal.
3. Buckingham anecdote (verifier M1, confirmed). Withdrawn and corrected; see
   Finding 6. Every named-firm anecdote is now checked programmatically
   (`rt1_autopsies`): gap 43 days, failed_silent false, both metrics improving,
   ISG directions four-of-six falling on average days (an earlier draft said
   three).
4. "Only interval clear of one half" (verifier M2, confirmed). All four level
   intervals clear one half, not one of four; see Finding 4. The corrected
   interpretation, that baseline separation makes the level signal a trait of
   who fails rather than deterioration, is now stated wherever levels appear.
5. Methods-code mismatch on nil validity (both referees, confirmed). Methods
   said "valid (non-nil)"; the code defines validity by field presence, and
   8,103 nil-flagged reports carry values (42 of 55 eligible failed firms have
   one in their two-report baseline, including all five 2018-cohort autopsy
   firms' first reports). The Methods now state field-presence validity and
   the overlap; a strict-valid sensitivity (nil-flagged reports excluded from
   signal paths) gives 26/51 = 0.510 on both metrics: the headline is
   insensitive to the definition.
6. Baseline mean reversion (referee 1, confirmed with consequence). Failed
   baselines are higher than control baselines (43 vs 36 days; 37.5 vs 26 late
   share) and the metrics are bounded, so the drift comparison is biased
   toward the null by construction. The baseline-matched cut (controls from
   the same baseline tercile) leaves average days at 0.545 but moves the late
   share to 35/55 = 0.636 (Wilson 0.504 to 0.751, exact binomial p = 0.058),
   marginally clear of one half. The null claim is accordingly scoped to the
   primary metric, and the abstract quotes this cut as the least favourable.
7. Silence operating characteristics (referee 2, confirmed). Lead time,
   sensitivity, false-positive rate, PPV and detection lag now reported
   (Finding 2b); the "visibly non-compliant in each case" sentence and the
   real-time framing at the 29-day filing lag are withdrawn.
8. Denominator audit (both referees, confirmed). The risk ratio was quoted
   against the mean per-event control rate while the Newcombe difference used
   the pooled rate. Both denominators are now reported everywhere; the
   abstract quotes the pooled-rate ratio, which is the less favourable.

Claims withdrawn in full: the Buckingham silence anecdote; "the only interval
in the paper clear of one half"; "in each case, visibly non-compliant"; silence
as observable "in real time at a median filing lag of 29 days"; the two-metric
scope of the unqualified deterioration null (now primary-metric only); the
implicit independence of the 69 events. The composite silent-or-deteriorating
margin (0.735) is removed from the manuscript as uninterpretable. Where the
review was itself wrong is recorded in
`manuscript/response-to-reviewers.md`.

---

## Protocol v2 round (August 2026)

Eight attacks were registered in `attacks/ATTACK-REGISTER-V2.md`, run in
`code/v2/` and adjudicated in `attacks/V2-ADJUDICATION.md` on an independent
rebuild that reproduced every checked number (16 of 16 drift cells, 6 of 6
silence cells, all 14 Table 1 rows, all four level rows). Consequences carried
into the manuscript:

- A2 (exact power). Exact two-sided power at 0.685 is 0.7395 at n = 55; the
  exact 80 per cent MDE is 0.697 (0.698 at n = 49) and 0.725 under the
  group-block permutation. The 80-per-cent claim at 0.685 is withdrawn; the
  unexcluded range in the manuscript is 0.5 to 0.70, or 0.725 respecting
  blocks.
- A4 (silence cut space). See Finding 2a: ratio 1.55 to 2.94 over 648 cells,
  seven corner cells covering zero; superlative label withdrawn.
- A5 (trait or signal). Silence is a pre-failure signal, not a fixed filing
  trait: the group-level difference decays from +0.236 at the event to +0.086
  three years out (7/38 silent, pooled control rate 0.098, interval -0.006 to
  +0.236, sim p 0.133), 0.366 of its at-event value, while the pooled ratio
  stays flat (1.87 at the event, 1.88 three years out) because the control
  rate falls with distance from the event. Scale dependence is stated in the
  manuscript beside the ratio.
- A6 (nil taper). See Finding 5: P(0 of 55) = 0.564 under the matched-control
  rate; the zero count distinguishes nothing.
- A7 (size-and-age comparator) and A8 recovery leg and A3 (drift cut space):
  inadmissible as registered (falsification controls not constructible), so
  those claims are UNTESTED, and the manuscript says the comparator is
  untested rather than defended.
- Entity-level silence ranges, denominators separated: pooled 1.92 to 2.17 and
  mean-rate 2.04 to 2.18 across the entity cuts (established filers 2.50
  pooled, 2.60 mean).
- Envelope check (`attacks/ENVELOPE-CHECK.md`, `code/v2/_envelope.json`). The
  space derived from the pipeline's own code is metric x cutoff_mode, four
  cells; the silence statistic is flat over it (share 0.509, pooled rate
  0.273, ratio 1.87 in every cell, winning cell D_metric=avg_days,
  D_cutoff=event, identical in all four). The four governing thresholds
  (SILENCE_DAYS 365, DUTY_ESTABLISHED_DAYS 550, COHORT_DAYS 366, MIN_CONTROLS
  5) are single constants the pipeline never sweeps: 28/55 and 0.273 are
  single-cell results with respect to them, the A4 sweep bounds the window and
  duty dimensions on its own grid, and nothing bounds the cohort window or the
  minimum-control rule.

Six claims were withdrawn at this round; the withdrawn strings, one per line
(sweep patterns live in `attacks/WITHDRAWN.txt`):

- withdrawn: "purged of every identifiable within-window failure" (the pool
  screens reach only the bounded Gazette record and the insolvency-adjacent
  statuses; 509 pool members are absent from the snapshot).
- withdrawn: the claim that the design "detects a true share of 0.685 at 80 per cent power".
- withdrawn: the range in which "0.5 and 0.68 remain unexcluded" (now 0.5 to 0.70, or 0.725 on blocks).
- withdrawn: "the least favourable defensible cut" label for the group-level silence cut.
- withdrawn: the nil-taper contrast as a distinguishing behaviour ("they stop outright").
- withdrawn: the mixed-denominator "entity-level 1.96 to 2.18" range (pooled and mean now separated).
- withdrawn: the response document's "twelve cuts spanning 0.510 to 0.564" (correct: eight primary-metric cuts, 0.510 to 0.545).

---

## Provenance, caveats and known limits

- Data. The full PPR export downloaded anonymously 2026-07-20 (111,286 reports,
  98,940,224 bytes, sha256 in `data/raw/DATA-MANIFEST.md`, Open Government Licence
  v3.0); Gazette insolvency notices from the shared on-disk sample (windows:
  winding-up orders and administrations 2022-01 to 2024-12, CVLs 2023 only, with
  the UK-10 CVL census 2022-2024 used only to purge the control pool); register
  snapshot 2026-07-01 for SIC and status. No registration wall crossed anywhere.
- The 69-event record is a deliberately bounded lower bound, and within its own
  window it is a floor: 46 multi-company notices in the bounded sample carry only
  one extractable company number each, and the ISG case shows a single such
  notice can hide five reporter events. The first G1 scale-up action is the full
  2017-2026 Gazette pull with multi-company notice parsing.
- Control contamination after the repair. The repaired pool still contains firms
  that failed before 2022 or after 2024-12 without an insolvency-adjacent status
  at 2026-07; this residual attenuates failed-versus-control contrasts. The
  silence and level signals are if anything understated; the deterioration null
  could in principle also be attenuation, which is what the MDE bounds and the
  full-window replication are for.
- Duty thresholds are unobservable here. A silent reporter may have legitimately
  left scope (fallen below the size thresholds, group restructuring), so silence
  is an observable screening signal, a composite of exit and evasion, not proven
  non-compliance. The roughly 50 per cent uplift of the Companies Act monetary
  size thresholds for financial years beginning on or after 6 April 2025 will
  mechanically expand legitimate silence under the extended regime; any
  operational use must re-estimate the control silence rate under the new
  thresholds. Separating shrinkage from evasion needs the iXBRL threshold arm,
  which is the costed G1 accounts scale-up.
- Event dates are Gazette publication dates, which lag the underlying appointment
  or order by days to weeks; all gap statistics inherit that lag, and the 30-day
  shift cut in `rt6` bounds its effect on the silence result (none).
- The disclosures are self-reported, director-approved and unaudited; accuracy is
  untested here. The drift null is a null on disclosed numbers: "failing firms do
  not deteriorate" and "failing firms do not disclose their deterioration" are
  both consistent with it, and the manuscript says so.
- Sector is register SIC at 2026-07 and is missing for 22 of 69 failed reporters
  (20 dissolved, 2 unclassified); their events are cohort-matched only. Sector
  measured after the outcome is also selected: dissolved failed firms are exactly
  the ones without it.
- Panel hygiene: one period-end typo row (year 3025) excluded; 1,882 duplicate
  firm-period rows dropped keeping the latest filing; 98.8 per cent of reporting
  periods are consistent with the half-yearly cadence (period lengths 150 to 220
  days); the 8,103 nil-flagged value-carrying reports are in the valid set by
  field presence, with the strict-valid sensitivity above.
- Finding 4 (levels) is a post-attack decomposition, not the pre-named statistic;
  it enters the full-window replication as a named hypothesis, not the abstract.
- The silence comparison is prevalence at event dates under matched sampling, not
  a hazard model: control silence cannot be followed to a failure outcome inside
  the bounded window. The pooled-denominator Newcombe interval treats 168,596
  control-date observations from about 9,900 firms recounted across events as
  independent, which overstates its precision; the per-event simulation is the
  primary inference. The survival machinery waits on the full-window pull.
- What the design cannot support: no causal claim about payment behaviour; no
  incremental-signal-over-financials claim yet (the iXBRL covariate arm is G1);
  no gaming or bunching claims in this file (RQ3 substrate verified at Stage-0,
  analysis not yet run).
- Determinism. SEED=0 throughout; the stochastic elements (placement null,
  bootstrap, silence simulations) draw from seeded generators; the pipeline
  re-runs end to end in about 10 minutes on the shared venv including the
  red-team script.
