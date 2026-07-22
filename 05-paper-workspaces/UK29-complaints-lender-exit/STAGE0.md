# UK29 (CR-7) Stage-0 report, run 2026-07-22

Verdict: PASS. The design exists in the data. All eight named identification
checks were resolved on the real downloaded files by code/00_stage0.py; the
machine-readable copy is results/stage0.json. Every number below was printed
by that script from the workbooks in data/raw/. Nothing here is estimated or
carried over from an earlier run.

This run re-derived the panel from source rather than trusting the previous
pass. Two defects in the earlier loader were found and fixed, and two checks
the design needs but did not have (C7 exposure, C8 panel-wide events) were
added. The headline verdict is unchanged, but several numbers moved and one
earlier claim was wrong. All of it is recorded below under Corrections.

Data assembled: two open half-yearly firm-level conduct series. FCA
firm-specific complaints, 27 half-years (2012 H2 to 2025 H2), with a dedicated
Consumer Credit reporting sheet in 20 of them. FOS business-specific
complaints about named businesses, 32 half-years (2009 H1 to 2025 H1),
carrying the ombudsman uphold rate. About 12.9 MB total, all direct open
download, no registration and no wall bypassed.

## C1. FCA firm-level complaints panel: PASS

- 27 firm-level workbooks on disk. The dedicated Consumer Credit sheet (firm
  name, group, complaints received, complaints closed, percentage upheld) is
  present in 20 periods, 2016 H1 to 2025 H2.
- 2,668 consumer-credit firm-period rows; 315 distinct firms after name
  normalisation. The firm-period unit the hazard design needs is constructible
  directly, subject to the exposure caveat in C7.
- The uphold rate is present in every period. It is a clean fraction in 16 of
  20 periods and appears in count form in the 2021 H2 to 2022 H2 vintages, a
  column-layout change flagged as a G1 harmonisation rather than a data gap.
- Latest-period consumer-credit complaints received span 1 to 600,919 per
  firm, median 1,657. The upper figure is the live motor-finance commission
  wave, already visible in the record.
- The whole-return (all-product) firm count is about 219 firms per recent
  half-year, so the panel also supports an all-product context layer.

## C2. FOS business-specific complaints panel: PASS

- 32 business-level workbooks on disk, 2009 H1 to 2025 H1. The series predates
  the 2013 start assumed in the proposal by four years.
- 7,320 business-half-year rows; 697 distinct businesses after normalisation.
  Each row carries total new cases, a product-group split including Banking
  and Credit, and the ombudsman percentage upheld.
- The ombudsman uphold rate parses as a clean fraction in 28 of 32 periods. It
  is the quality-adjusted redress signal the design leans on, distinct from
  the firm-reported uphold rate in the FCA return.
- One period is missing inside the span: 2024 H2. Its page returned HTTP 404
  to open clients on 2026-07-21 and no bypass was attempted. FCA covers that
  half-year, so no window is lost.
- Publication threshold: businesses with 30 or more new and 30 or more
  resolved complaints in the half-year are named, lower than the FCA
  threshold, so FOS names more and smaller firms.

## C3. Consumer-credit segment isolable in both sources: PASS

- FCA: the Consumer Credit sheet is the segment. In 2019 H1 it holds 153 firms
  and 459,455 complaints received, the payday-redress peak.
- FOS: the Banking and Credit product-group column isolates the credit slice.
  153 businesses report Banking and Credit complaints in 2019 H1, and 144 to
  161 in the four most recent half-years.
- Taxonomy caveat, carried and not fatal: FOS bundles banking with credit
  under one product group, so isolating pure high-cost credit is name-based,
  using the case-study roster the design already builds. The FCA Consumer
  Credit sheet is cleaner because consumer-credit firms report there
  separately.

## C4. Join quality measured (name join; register and CH are a user-side layer)

- The published complaints files carry firm or business NAME and GROUP but no
  FRN. The FOS to FCA link is therefore a name join. Measured in 2019 H1: 151
  FCA Consumer Credit firms and 152 FOS Banking and Credit businesses share 88
  names after normalisation, 58% and 58% each way.
- Measured across all 18 periods both sources cover, the exact-normalised
  match rate runs 55% to 84% with a median of 61%. The single-period figure
  quoted previously was not an outlier, but the range matters: the join is
  materially worse in some half-years than the headline suggests.
- That range is the honest starting point for the moderate-to-high
  identification risk the proposal flagged. Fuzzy matching, group-name
  reconciliation and the FCA Register lift it; the residual is small firms
  named in only one source.
- Exit dating and accounts covariates: the link to the FCA Financial Services
  Register (status and permission-cancellation dates) and to Companies House
  accounts (redress provisions versus impairments in the notes;
  administrators' reports) is name to FRN or company number through
  free-but-registered APIs. These are user-side unblocks for G1, not Stage-0
  blockers: the named exits the paper is built on are externally dated and are
  all observable here (C5). Note that the SPEC's stronger claim, that exit is
  simply readable inside the panel as the last-observed period, does not
  survive C8 below and should be retired.

## C5. Named failed lenders observable with pre-exit signal: PASS (decisive)

Of 13 named failed or wound-down high-cost and near-prime lenders, all 13 are
observable in at least one source and 12 in both. Each shows a complaint
volume build, then disappearance from the register at or after its public
exit.

- Wonga (WDFC UK / Wonga.com), stated exit 2018: FCA peak 24,814 received at
  2018 H1, last FCA 2018 H1; FOS 14 periods, last 2019 H1.
- CashEuroNet UK / QuickQuid / Pounds to Pocket, stated exit 2019: FCA peak
  21,485 received at 2018 H1, last FCA 2019 H1; FOS 12 periods, last 2019 H2.
- Instant Cash Loans / Money Shop / Payday UK, stated exit 2019: FCA peak
  180,239 received at 2020 H1 on a twelve-month reporting window, last FCA
  2020 H1; FOS 9 periods, last 2019 H2.
- CURO Transatlantic / WageDayAdvance, stated exit 2019: FCA peak 16,345
  received at 2018 H2, last FCA 2018 H2; FOS 6 periods, last 2019 H2.
- Elevate Credit International / Sunny, stated exit 2020: FCA peak 15,701
  received at 2018 H2, last FCA 2019 H2; FOS 9 periods, last 2020 H1.
- MYJAR, stated exit 2020: FCA peak 8,948 received at 2018 H2, last FCA 2021
  H1; FOS 10 periods, last 2020 H2.
- Provident Personal Credit (home credit), stated exit 2021: FCA peak 41,060
  received at 2020 H2, last FCA 2021 H2; FOS 20 periods, last 2021 H2.
- Greenwood Personal Credit, stated exit 2021: not in the FCA Consumer Credit
  sheet; FOS only, 3 periods, last 2021 H1.
- Active Securities / 247Moneybox, stated exit 2022: FCA peak 9,294 received
  at 2018 H2, last FCA 2020 H1; FOS 8 periods, last 2019 H2.
- Amigo Loans (guarantor), stated exit 2023: FCA peak 35,095 received at 2021
  H1, last FCA 2022 H2; FOS 13 periods, last 2021 H1.
- Morses Club (home collected credit), stated exit 2023: FCA peak 11,729
  received at 2022 H2, last FCA 2023 H2; FOS 10 periods, last 2023 H1.
- Oakam, stated exit 2023: FCA peak 1,081 received at 2021 H1 on a
  twelve-month reporting window, last FCA 2021 H1; FOS 4 periods, last 2021
  H1.
- Bamboo (near-prime), stated exit 2025: FCA peak 2,357 received at 2020 H2,
  last FCA 2025 H2; FOS 11 periods, last 2025 H1.

2 of these peak observations sit on a twelve-month reporting window rather
than a six-month one, including the largest. They are not directly comparable
to half-yearly peaks; see C7 and Corrections.

The redress-driven death mechanism the paper claims, a complaint surge and
then exit, is present in the record and not only in the narrative.

## C6. Regime windows: PASS

- Consumer Duty (July 2023, first full period 2023 H2): FCA Consumer Credit
  has 15 periods before and 5 from; FOS has 29 before and 3 from. Both support
  a structural-break test, FOS with a long pre-period. The post-period is
  short on both sides, so the break test will be low-powered and must report
  its own MDE at G2.
- Motor-finance commission episode (2024 onward): 4 FCA and 2 FOS periods from
  2024 H1, and single-firm complaint counts up to 600,919 in 2025 H2 show the
  episode is live in the data for the real-time monitoring arm.

## C7. Exposure homogeneity of the unit: MEASURED

This check is new in this run and it qualifies how the panel may be used.

- The design calls its unit a firm-half-year. The FCA return is filed on
  firm-specific accounting windows, and some firms report annually. 95 of
  2,668 consumer-credit rows (3.6%) cover twelve months rather than six.
- Of 1,241 rows whose reporting window parses, only 37.7% start in the modal
  month. The rest are staggered across the calendar, so a half-year label is
  an assignment made by the publisher, not a common observation window.
- Consequence for the design, stated rather than buried: raw complaint volumes
  are not comparable across rows without an exposure adjustment, and the
  affected rows include the largest single observations in the panel. G1 must
  carry a documented exposure normalisation (per-month rate, or a
  window-length offset in the hazard model) before any volume covariate is
  used.

## C8. Panel-wide exit events and class balance: PASS

RQ1 is a hazard model evaluated class-conditionally on exits, so Stage-0 must
count the events the panel supplies, not only the 13 named lenders.

- The FCA consumer-credit panel gives 315 firms over 20 periods and 2,972
  at-risk firm-periods.
- 165 disappearance events: firms whose last observed reporting period
  precedes the final panel period. Of these, 50 had 1,000 or more complaints
  in their final observed period and 115 had fewer.
- Positive class rate 5.55% of at-risk firm-periods. The minority-class
  framing the design assumed is correct, and the class-conditional evaluation
  rule is therefore binding, not decorative.
- Disappearance is a proxy for exit, not exit itself: a firm also leaves the
  sheet when its whole-return volume falls below the FCA publication
  threshold. 102 firms (32.4%) disappear and then reappear inside the panel,
  across 325 firm-periods. That is the measured misfire rate of the proxy, and
  it is the strongest argument for the FCA Register layer at G1. Worked
  example from the panel: AXA Insurance UK Plc is absent for 14 periods inside
  its own span and is plainly not an exit.
- That churn is real and not a name-matching artefact. Of the 102 gap-bearing
  firm keys, 0 have a near-duplicate key elsewhere in the panel at a 0.90
  similarity cutoff, so the absences are genuine absences from the published
  sheet rather than firms whose names drifted between vintages. 45 firms are
  seen in a single period only.
- Read together, these say the panel-wide event count is an upper bound on
  true exits and is dominated by threshold churn. The 13 named lenders in C5
  are externally dated and clean, so RQ2's decomposition and the case-study
  arm stand on open data alone; the panel-wide hazard arm of RQ1 needs the
  Register to separate exit from dropout before its labels are trustworthy.
- Minimum detectable effect. On Schoenfeld's formula at alpha 0.05 two-sided
  and 80% power for a standardised covariate, 165 events detect a hazard ratio
  of 1.24 or larger; restricting to the 50 large-volume events gives 1.49. A
  complaint covariate whose true effect is weaker than that will not be
  detectable in this panel, and G2 must not claim a null below that bound.

## Corrections to the previous Stage-0 pass

1. Sheet selection. The earlier loader located the Consumer Credit sheet by
   its table number, matching a "(1.8)" prefix. The number moves across
   vintages: it is "(1.7)" in 2016 H1 and "(1.9)" in 2016 H2, where "(1.8)" is
   the Upheld sheet. Both 2016 halves were therefore dropped. Matching on the
   sheet name recovers them. The panel is 20 periods and 2,668 rows, not 18
   periods and 2,575 rows, and spans from 2016 H1, which is what the proposal
   claimed all along.
2. The 180,239 figure. Instant Cash Loans is a Yearly reporter and that count
   covers 01-07-2019 to 30-06-2020. Describing it as a half-year peak, as the
   previous report and the SPEC both did, overstates the comparison against
   half-yearly reporters. The count itself is correct and was verified
   directly against the raw sheet; only its window was mislabelled.
3. Join rate. The previously reported 58% was a single period. The full range
   across all overlapping periods is now reported.

## Caveats carried forward, none verdict-changing

1. The FOS to FCA join is name-based because no FRN is published. The link to
   the FCA Register and Companies House for exit dates and accounts is name to
   FRN or company number via free-but-registered APIs, a G1 user-side layer.
   This is the moderate-to-high identification risk the proposal named, now
   measured rather than assumed.
2. Publication thresholds left-censor small firms (FOS 30 new and 30 resolved;
   FCA main return). This selects the redress-driven deaths in, because they
   were large complaint generators by construction, but quiet small failures
   are not individually named. The paper states this as a scope limit.
3. Uphold-rate column layout varies by vintage. 16 of 20 FCA and 28 of 32 FOS
   periods are already clean; the rest are a mechanical G1 harmonisation.
4. Exposure is heterogeneous (C7) and the exit proxy is noisy (C8). Both are
   measured above and both have a named G1 remedy.
5. Identification honesty: complaints are endogenous to firm scale and product
   mix, so the claim is predictive content and mechanism decomposition, not a
   causal treatment of complaints. Class-conditional evaluation is mandatory
   because exits are the minority class.

## User-side unblocks needed for G1, not for Stage-0

- FCA Financial Services Register API key: confirms exit dates and separates
  genuine exit from threshold dropout (the 32.4% misfire rate above).
- Companies House API key: filed accounts for the redress-versus-impairment
  decomposition in RQ2.
- FOS 2024 H2 workbook, if FOS republishes it or a user downloads it
  interactively.
- Bank of England Bankstats consumer-credit aggregates for the RQ4
  denominator, open and direct, simply not yet pulled.
