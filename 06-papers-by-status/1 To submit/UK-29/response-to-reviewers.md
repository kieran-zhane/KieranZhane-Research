# UK-29 response to reviewers (round 1)

The draft titled "Complained Out of Existence: Ombudsman Data, Redress Shocks and Lender Exit
in UK Consumer Credit" was returned by two referees, both recommending major revision, and in
parallel by an adversarial verifier whose only task was to refute the paper's claims against
its own pipeline. The verifier reproduced every headline number exactly and returned minor
issues with five confirmed imprecisions. The referees' principal
objections converged on a single spot: the abstract-carrying statistic, the h = 4 timing-cut
odds ratio of 3.12, was printed with no confidence interval anywhere in the manuscript while
the favourable headline carried its full interval; its permutation null had never actually
been run for the coefficient (the code permuted only the AUC); its minimum detectable effect
was quoted from the wrong event count; and its composition and calendar anchoring were less
clean than the text implied.

Nothing was conceded on the strength of the reports alone. Every material finding was
recomputed against the stored panel before any text changed (`code/9x_redteam_fixes.py`,
output in `results/redteam_fixes.json`, summarised in the "Red-team corrections" section of
`RESULTS.md`; SEED=0, 2,000 draws per Monte Carlo object, add-one p-value convention). All
of the substantive findings held. Two of the reviewers' factual assertions did not survive
recomputation and are recorded below rather than quietly dropped.

The revision changes no headline point estimate. It adds the uncertainty the paper did not
have, withdraws three claims outright, narrows two, and re-labels the estimator honestly.
The finding is unchanged in direction, halved in nothing further, and materially more
honest about what twelve events can support.

## Point-by-point

### 1. The least favourable statistic had no interval (both referees, and the standing rule)

Finding. The h = 4 odds ratio of 3.12 carried no confidence interval anywhere in the paper,
while the h = 0 headline's 2.69 to 15.69 appeared in the abstract. From the deposited beta
(1.1392) and clustered standard error (0.3245) the implied interval is 1.65 to 5.90, whose
lower half sits below the design's own detectability floor. Both referees identified this as
a violation in spirit of the programme's standing least-favourable-cut rule.

Confirmed and corrected. Table 2 now carries the firm-clustered Wald 95 per cent interval at
every rung; the h = 4 interval, 1.65 to 5.90, is recomputed exactly as the referees derived
it and appears in the abstract beside the point estimate. The interval does not span one at
any rung. Because the referees also asked for inference that does not lean on the Wald
machinery the paper says it distrusts, every rung now carries a Firth penalised estimate
(h = 4: 3.01, interval 1.38 to 6.60; headline: 6.28 against the MLE 6.50, confirming Referee
2's own re-fit) and the headline carries a firm-cluster bootstrap percentile interval (2.83
to 19.24 over 2,000 resamples, none degenerate). The division of labour is now stated in
Section 6.4: permutation nulls carry significance, the clustered Wald interval is the quoted
interval, Firth and bootstrap are its agreement checks.

### 2. The MDE quoted against the strictest cut was the wrong one (Referee 2, verifier)

Finding. The abstract and three sections compared the h = 4 estimate to a minimum detectable
ratio of 2.25, the 12-event figure; the h = 4 cut has 11 events and its own Schoenfeld floor
is 2.33.

Confirmed and corrected. All comparisons at h = 3 and h = 4 now use 2.33; the abstract states
that the point estimate clears the floor and that the interval's lower half does not. The
Schoenfeld formula itself is now flagged as an approximation imported from the Cox design.
The 10-event floor (2.43) is used for the leave-one-out sets.

### 3. "Outside the permutation null at every horizon" was untrue and is withdrawn (Referee 2's strongest objection, verifier)

Finding. Methods 4.3 declared the within-period permutation the primary inference, but
`code/03_attack.py` permuted only the AUC; the ladder odds ratios, including the
abstract-carrying 3.12, had Wald-only inference, and the abstract claimed all horizons sat
outside the permutation null. This is the programme's documented methods-say-code-does-not
failure mode.

Confirmed, computed, and the claim is withdrawn. The coefficient permutation now runs at
every rung (2,000 draws, two-sided, add-one): p = 0.0005 at h = 0 to 3, p = 0.0015 at h = 4.
The AUC permutation was re-run at 2,000 draws (previously 1,000 for the ladder): p = 0.0005
at h = 0 to 3, p = 0.004 at h = 4. But two of 2,000 null draws exceed the observed h = 4
coefficient and the h = 4 null's maximum AUC (0.79) exceeds the observed 0.757, so the
correct statement, now made in Section 5.2, is strongly significant and not outside the
null's support. The add-one convention replaces both the stored 0.0 and the printed "below
0.0005", the sidedness of each test is labelled, and per-arm draw counts are stated.

### 4. The row-level permutation scheme was incongruent with the event process (Referee 2)

Finding. The row-level scheme can assign pseudo-events to the same firm in different
periods, leaves pseudo-exiters' other rows in the risk set while real exiters' post-onset
rows were excluded, and ignores within-firm dependence.

Confirmed as a description of the scheme; immaterial in effect. A firm-level permutation
was implemented exactly as the referee specified: each exit identity is reassigned to a
distinct firm active in that period and the pseudo-exiter's later rows are dropped, so each
draw rebuilds the risk set the way the real one was built. Result: p = 0.0005, null absolute
95th percentile 0.588 against the row-level 0.583, null maximum 1.10 against 1.12. The two
nulls are indistinguishable to two decimals and both schemes are now reported.

### 5. The strictest cut silently excluded Wonga, and horizon was confounded with composition (Referee 1)

Finding. Wonga has only three pre-exit returns (it first appears in 2016 H2 on a sheet that
starts 2016 H1), so it drops out at h = 3; the ladder's composition changes across the rungs
the abstract compares, and the text never said so.

Confirmed, disclosed, and the confound is measured rather than argued about. Section 3.3 and
Table 2's notes now state the exclusion and its cause, the abstract says the strictest cut
is computed without Wonga, and the ladder was re-run on the balanced 11-firm set observable
at every horizon: odds ratios 6.05, 7.54, 5.33, 4.94, 3.12 and AUCs 0.837, 0.856, 0.849,
0.833, 0.757 across h = 0 to 4. The halving between h = 0 and h = 4 is fully present on
constant composition. See item 2 under "Where the reviewers were wrong".

### 6. The timing claim was anchored to the exit year but written as if anchored to distress (both referees)

Finding. Methods 4.4 claimed the ladder "requires the signal to survive at horizons that
predate any public distress". The anchor is the formal exit year; for wind-down and scheme
events public distress precedes the exit year by a year or more, and the claim was asserted,
never verified.

Confirmed and the sentence is withdrawn. The per-event calendar gaps are now computed and
printed: the h = 4 window ends 25 months before the exit-year start for six of eleven
events, 28 to 32 months for three, and 43 and 55 months for Active Securities and Oakam,
whose event returns themselves predate their exit years by 22 and 19 months because both
fell below the publication threshold early (now a column of Table 1). Amigo's h = 4 window
ends September 2020, inside its publicly visible complaints crisis, so the paper no longer
claims that cut predates its distress (see also item 3 under "Where the reviewers were
wrong"). Methods 4.4 now claims a lead on the exit year only, and the abstract's "roughly
two to three years before public failure" is replaced by "at least two years before the exit
year for every event". Leave-one-event-out at h = 4 is reported in full: the odds ratio
spans 2.63 (dropping Amigo; Wald p = 4.7e-04, AUC 0.726) to 3.60 (dropping Oakam); no
deletion crosses one or the 10-event floor of 2.43, and the abstract quotes the 2.63.

### 7. "The claims-management contamination story is tested and fails" was an overreach and is withdrawn (Referee 1)

Finding. The test excludes only the PPI channel (0.01 per cent of exiters' pre-exit FOS
cases against a 52.7 per cent market PPI share). Post-2018 claims-management companies
pivoted to affordability complaints, which land in exactly the Banking and Credit categories
the paper measures, and no public source separates them at firm level.

Confirmed and the sentence is withdrawn. Section 5.2 now states: the PPI channel is excluded
by construction and verified; CMC-originated affordability volume cannot be separated on
public data and is plausibly part of the measured signal; the information-content claim is
robust to that (a CMC-driven surge is still a public, predictive signal); the mechanism
gloss "the redress mechanism itself" is narrowed to "affordability and lending complaints,
whoever originated them". Section 6.4 lists the channel as unmeasurable, not refuted.

### 8. Small-sample bias, event-type heterogeneity and firm-group dependence (Referee 1, orchestrated checks)

Finding. "No Firth correction was needed" conflated separation with small-sample bias; the
roster mixes administrations, a CVA, a scheme, a wind-down and three lapses, which are not
the same economic event; and exit events might share corporate groups.

Confirmed and computed. Firth estimates now accompany every rung (item 1) and the joint
scale-versus-surge model (6.46 and 6.45 against MLE 6.79 and 6.32), so no reported magnitude
rests on the unpenalised MLE alone. Leave-one-type-out: on the administrations and CVA alone
the h = 0 odds ratio is 13.8 on seven events and the h = 4 ratio 2.98 on six, a point
estimate the paper now states sits below that subset's own floor of 3.14; dropping the
three cessation and lapse events gives h = 4 of 4.11 on eight.
The gradient is carried by the insolvency failures, and Section 5.2 now says so. Firm-group
dependence: no two of the twelve events share a published corporate group (the one true
group pair, Provident and Greenwood, was already handled by Greenwood's absence from the
sheet). The per-event documentary appendix with filing references the referee requested
needs the Companies House and Register layers, which remain user-side unblocks; the roster
categories, dates, matched names and gap columns now in the paper are the auditable subset
available on the deposited data.

### 9. Precision theatre on the AUC (Referee 2)

Finding. AUCs reported to three decimals with no sampling uncertainty, on an effective
sample of 12 (11) events, and phrased as an operating characteristic.

Confirmed and corrected. Every AUC now carries an event-resampling bootstrap interval
(h = 0: 0.71 to 0.95; h = 4: 0.63 to 0.87, matching the referee's own bootstrap to within
0.02), the tables print pairs won so the statistic is readable as the sample quantity it is
(1,437 of 1,698 at the headline; 921 of 1,216 at h = 4), the Discussion and Conclusion now
phrase it as "outranked in X of Y pairs" rather than "could be distinguished with
probability", and the abstract rounds to two decimals. The pair-weighting across periods is
disclosed in Methods 4.3.

### 10. Estimand labels: "exposure-adjusted" and "hazard" (Referee 2)

Finding. "Exposure-adjusted" invites a per-account reading the paper's own Attack 2 proves
impossible, and the estimator is a risk-set case-control odds ratio, not a per-period
hazard, since threshold-lapsed firms' final returns precede their exit years with the gap
periods missing informatively.

Confirmed and corrected. The abstract and the named statistic now say
"reporting-window-adjusted (six-month-equivalent)", Section 4.2 states the case-control
character and the informative gaps plainly, the odds-ratio label is used throughout, and
the "hazard ratio" wording survives only inside the Schoenfeld MDE formula, flagged as an
approximation. Table 1's new gap column makes the Active Securities and Oakam gaps visible
rather than reconstructable.

### 11. The verifier's five description errors

All five confirmed and corrected. (i) 25 panel rows strictly exceed the largest event z of
1.8335, not 26; the 26 counts the event row itself. (ii) The uphold harmonisation is 2,102
fraction-form plus 525 count-form equals 2,627; the previous 2,104 counted two rows whose
rate is lost at same-firm-same-period aggregation, and the text now says so. (iii) The
uphold comparator of 41.2 per cent was a median of firm-level medians; the row-level control
median is 43.4 per cent, and Section 5.5 now reports 27.2 against 43.4 with the firm-level
figure labelled as such. Correcting the label widens the reported gap. (iv) "Outside the
permutation null" is withdrawn (item 3). (v) The 11-event MDE is quoted at the strictest
cut (item 2).

### 12. Smaller items

The uphold ladder is stated as running h = 0 to 3, and its non-computation at h = 4 is
explicit. The coded attack verdicts are disclosed as conditioning on h = 2 and h = 3, with
h = 4 disclosed as the strictest rung of the pre-specified sweep rather than one of the
pre-registered criteria rungs. The complaint-level
Wilson bands on the pooled uphold shares are dropped as decorative under firm clustering;
the row-level rank tests carry the comparison. The positive-class-rate Wilson interval is
flagged for serial dependence. The FCA naming thresholds (500 per half-year, 1,000 per
annual return) are stated so the 1,000-complaint cut of Section 5.4 is checkable. The nine
frequency-label-imputed windows among the 83 exiter pre-exit rows are documented, with all
twelve event rows window-parsed. Wonga's 2016 H2 first appearance is stated in the data
section of the paper. The AUC pair-count convention difference between the headline and
the ladder (1,698 against 1,647 pairs, same value to three decimals) is disclosed. Appendix A publishes the matched
firm-name list for the alias audit. References: Williams gains its page range (219-239),
Dou et al. its article number (101620), Rowlingson et al. its pages (527-543); Jou et al.
remains an SSRN working paper as of verification (reference file dated this round) and is
cited as such.

## Claims withdrawn

1. That the estimates sit outside the permutation null at every horizon. Withdrawn. The
   coefficient null had never been run for the ladder; run now, two of 2,000 draws exceed
   the h = 4 coefficient and the null's maximum AUC exceeds the observed 0.757. The
   replacement is the permutation p-value itself at every rung (0.0005 to 0.004).
2. That the timing ladder "requires the signal to survive at horizons that predate any
   public distress". Withdrawn. The anchor is the exit year; Amigo's h = 4 window sits
   inside its public complaints crisis. The replacement claims a lead of at least 25 months
   on the exit year, with the per-event gaps printed.
3. That "the claims-management contamination story is tested and fails". Withdrawn. Only
   the PPI channel is tested and excluded; CMC-originated affordability complaints are
   inseparable on public data and plausibly part of the measured signal. The
   information-content claim survives; the mechanism attribution is narrowed.
4. That the strictest cut clears "the design's minimum detectable hazard ratio of 2.25".
   Withdrawn as stated. The 11-event floor is 2.33; the point estimate 3.12 clears it and
   the interval's lower half does not, which the abstract now says.
5. That the row-level control uphold median is 41.2 per cent. Withdrawn as a label; 41.2
   is the firm-level figure, the row-level figure is 43.4, and the correction widens the
   exiter gap.

Nothing in the paper's direction is withdrawn. The headline reproduces exactly under two
permutation schemes, Firth penalisation and a cluster bootstrap; the strictest cut survives
every single-event deletion; and the naive-proxy inversion, the uphold divergence and the
missing-denominator finding are untouched by the round.

## Where the reviewers were wrong

Three of the reviewers' factual assertions did not survive recomputation, and the record
should show them.

1. Referee 2 conjectured that the row-level permutation's three incongruities with the
   event process were defects "worth ruling out rather than hoping away" at p-values near
   the 0.0005 boundary. Ruled out: the firm-level scheme that repairs all three gives a
   null indistinguishable from the row-level one (absolute 95th percentile 0.588 against
   0.583, maximum 1.10 against 1.12) and the identical p = 0.0005. The criticism of the
   scheme's description was right; the conjectured fragility was not there.
2. Referee 1 asserted that the ladder's decline "cannot be cleanly attributed to horizon
   while composition shifts underneath it" and that part of the h = 2 to h = 3 step was the
   mechanical loss of Wonga. Measured, the constant-composition ladder declines 6.05 to
   3.12 where the mixed ladder declines 6.61 to 3.12, and the h = 2 to h = 3 step on
   constant composition (5.33 to 4.94) is nearly identical to the mixed step (5.43 to
   4.94). The demand for the balanced ladder was correct and is implemented; the assertion
   that composition drives part of the decay is not supported by the recomputation.
3. Referee 1 stated Amigo's h = 4 covariate is "contemporaneous with its publicly announced
   lending pause (November 2020)". The h = 4 window ends in September 2020, two months
   before that announcement. The referee's underlying point survives on the broader record,
   Amigo's complaints crisis was publicly visible through 2020, and the paper adopts it;
   but the specific contemporaneity claim is wrong on the deposited window arithmetic, and
   the manuscript states the dates rather than the referee's version.

One further point of location. Referee 2 objected that a permutation p of 0.0 "should never
be printed as such". The stored JSON does carry 0.0; the manuscript never printed it,
saying "below 0.0005". Both now use the add-one convention, and the defect is recorded as a
results-file convention, not a manuscript claim.

## Standing

Both referees judged the paper not publishable as submitted, for reasons that recomputation
confirmed in full or in part: the abstract-carrying weakened statistic lacked its
interval, its permutation null, its correct detectability floor, its composition
disclosure and its honest calendar anchor. All five are now in the paper, and the
abstract quotes the strictest pre-specified rung with its interval, its Firth companion,
its permutation p, its composition caveat and its worst single-deletion value. No point
estimate moved. The claims withdrawn
are the ones the evidence never supported: a null-exclusion phrase the code had not
computed, a distress-anchoring phrase the design cannot deliver, a contamination test that
addressed a different channel, an MDE from the wrong event count and a mislabelled median.
The paper is more honest than the version the referees read, and the thing it measures, a
public complaints record carrying a two-to-four-year lead on redress-driven lender exits,
survives at exactly the strength the corrected inference supports.

We would welcome a further round. The full recomputation is deterministic at seed zero,
runs in about 8 seconds end to end, and is released as `code/9x_redteam_fixes.py` with
`results/redteam_fixes.json`, so every correction in this document can be checked
independently of our description of it.

## Post-round addendum: adversarial adjudication and the derived-space envelope

After this response was drafted, the manuscript went through a further internal
adversarial adjudication and a machine check of its specification space
(`code/v2/10_envelope.py`; report in `attacks/ENVELOPE-CHECK.md`). Four wording
corrections resulted, none moving a point estimate. First, the description of the
weakened figure as the least favourable cut is withdrawn and rescoped: a static audit of
the pipeline source shows the horizon is the one specification dimension the code
varies, so 3.12 is the minimum over the pre-specified ladder rungs only, and Section 5.2
now prints the true extremes of the code's own sweep with their winning cells, 7.91 at
one return back and 1.71 at the sixth cell, which sits below its own detectability floor
of 2.88 on 7 events. Second, the sentence asserting that the scale and surge components
carry independent signal is withdrawn on algebra: the decomposition spans the same model
as the current covariate plus scale, in which basis persistent scale adds an odds ratio
of 1.07 conditional on the current reading; Section 5.3 now states only the attack's
actual criterion, that the surge component survives the joint fit. Third, the
naming-floor parenthetical in Section 5.4 was wrong for twelve-month reporters and is
corrected to state both floors, with the untested selection acknowledged and no bound
claimed for that stratum. Fourth, the per-account limb of attack 2, which has zero
coverage on every treated unit, is relabelled not testable rather than survives.
