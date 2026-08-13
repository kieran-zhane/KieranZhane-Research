# UK-26 response to reviewers (round 1)

The draft titled "Silence Before Failure: The Distress-Signal Content of Mandatory
Payment-Practices Disclosure" was returned by two referees, both recommending major
revision, and in parallel by an adversarial verifier whose only task was to refute the
paper's claims against its own pipeline. The verifier passed every programmatic check
of the quoted numbers and returned a failing verdict on the prose:
two material failures (a named-firm anecdote contradicted by the pipeline's own output,
and a false uniqueness claim about the level intervals) and two minor ones (an
internally inconsistent count in the ISG autopsy and an undisclosed clustering of
events within corporate groups). The referees found, independently of the verifier and
of each other, the two defects that matter most: a control pool containing failures
inside its own event window, and inference that treats visibly grouped events as
independent.

Nothing was conceded on the strength of the reports alone. Every finding was
recomputed against the artefacts before any text changed (`code/9x_redteam_fixes.py`,
output `results/redteam_fixes.json`, written up in the Red-team corrections section of
`RESULTS.md`; pre-repair outputs preserved unaltered). Every material objection
survived verification and is implemented below. The recomputation also found one
defect the review missed (an eighth corporate-group cluster), found several of the
review's own numbers to be wrong in detail, and produced one genuinely new result the
review only conjectured: the baseline-matched cut that turns the secondary-metric null
into a marginal open question. The paper that emerges claims less on the drift margin,
carries a smaller silence number in the abstract, and is more useful on every margin
it retains.

## Point-by-point

### 1. The control pool contained failures inside its own window (Referee 2, strongest objection; verified)

Finding. Five ISG entities that entered administration in September 2024, inside the
bounded 2022-01 to 2024-12 window, sat in the control pool with register status In
Administration, because the Gazette extraction takes one company number per
multi-company notice and the ISG administration is one notice covering six companies.
The referee's counts verified exactly: the five appeared in the matched control sets
of 26 of the 55 eligible events, 65 appearances in total.

Confirmed and repaired. The control pool now excludes, by company number and never by
name, (i) the 6 reporters whose numbers appear in the on-disk Gazette CVL census for
2022-2024, which is wider than the 2023-only CVL bound used for events, and (ii) the
186 reporters in insolvency-adjacent register status at the 2026-07 snapshot, the
status screen being used only to purge non-survivors from the pool, never to build
failure labels. The pool falls from 10,080 to 9,888 and the five ISG entities leave
it. The full notice-level repair the referee ultimately wants (parsing every company
number from every multi-company notice; there are 46 such notices in the bounded
sample) is not possible from the on-disk feed, whose content is truncated at source
before the second company number appears; it is now the first named action of the
full-window replication, and the manuscript states that 69 events is a floor even
within its own window.

Effect, before and after. Headline drift: 30/55 = 0.545 unchanged; the nine-cut range
moves from 0.491-0.564 to 0.509-0.564. Silence: 37/68 = 0.544 unchanged on the failed
side; the control silence rate falls from 0.269 to 0.260 (mean) and 0.286 to 0.278
(pooled), so the risk ratio rises from 2.02 to 2.10 (mean) and from 1.90 to 1.96
(pooled), and the Newcombe difference from +0.258 to +0.266. Levels and the nil-taper
result are unchanged to three decimals. The referee predicted attenuation and the
prediction was right: the contamination had been working against the paper's own
findings. Dropping the 509 dissolved reporters as well (a further sensitivity) moves
the silence risk ratio to 2.18 and nothing else materially.

### 2. Event independence: the 69 events are 56 corporate groups (Referee 1, first major point; verifier; verified and extended)

Finding. Both reports identified same-group clusters treated as independent events,
led by the McColl's complex: seven entities, two administrations in May 2022 and five
CVLs on a single day in May 2023, all seven sharing the identical five-date filing
sequence ending 2020-08-13, all seven scored silent. Referee 1 further showed three
McColl entities enter the drift sample with literally identical within-firm changes.

Confirmed, and the review undercounted. Deterministic clustering (co-filing
signature; same event date and type; identical distinctive first name token) finds
seven multi-entity groups: McColl's (7), Stewart Milne (3), Interserve (2),
Wilko/Wilkinson (2), Communisis (2), HHGL/Hampden (2), and one neither report found,
Spicers/OfficeTeam (2), whose members share identical four-date co-filing signatures
and failed by CVL 30 days apart, both silent. 69 events collapse to 56 groups, one
fewer than Referee 1 estimated.

Implemented. The abstract now carries the group-level silence result: one event per
group at the group's first event date, ties at a shared date broken against the
silence hypothesis, giving 28/55 = 0.509 silent against a mean matched-control rate
of 0.256 (pooled 0.273), risk ratio 1.99 (mean) and 1.87 (pooled), Newcombe
difference +0.236 (+0.108 to +0.363), zero of 10,000 seeded draws. A later
adversarial sweep of the silence cut space (648 cells) put the pooled ratio between
1.55 and 2.94 and found seven corner cells whose difference intervals cover zero, so
the superlative label this document originally attached to the group-level cut is
withdrawn, and the abstract carries the sweep range beside the cut instead. The second-stage cut the referee requested, excluding every event whose
group has a strictly earlier in-sample event (nine events, including the five McColl
CVLs whose entire silence windows postdate the group's published administrations),
gives 31/59 = 0.525, risk ratio 2.04 (mean) and 1.92 (pooled): the
survivorship-mechanics component reduces the estimate and does not remove it. The
drift statistic de-duplicated to one event per group is 26/49 = 0.531 (Wilson 0.394
to 0.663), a null with an exact MDE of 0.698 at that count. Group structure is now
in the data section (Section 3.2), not a linkage footnote.

### 3. The Buckingham anecdote was contradicted by the pipeline's own output (verifier M1; Referee 1, third major point; verified)

Finding. The draft said Buckingham Group Contracting fell silent 14 months before its
September 2023 administration. The panel shows continuous filing to 2023-07-31, 43
days before the event; `attack_cessation.json` scores it failed_silent false; its
disclosures improved to the end (average days 44.0 to 39.0, late share 19.5 to 14.0,
final late share below its control median of 20).

Confirmed and withdrawn. The claim is withdrawn, not softened. Section 5.6 now
presents Buckingham as what the data show it to be: the register's false-negative
mode, a failure invisible on drift, on levels and on silence alike, and the concrete
face of the silence signal's 0.544 sensitivity. The companion sentence, that the two
named autopsies span exactly the two channels the panel analysis found, is withdrawn
with it. Every named-firm anecdote in the paper is now verified programmatically
against the panel (`rt1_autopsies` in the released JSON): entity-level baselines,
finals, directions, gaps and silence flags. The same check corrected the ISG sentence
the verifier flagged as internally inconsistent: average days to pay falls in four of
the six entities (Construction 41 to 17, Retail 36 to 33, Interior Services 32.5 to
10, Fit Out 41 to 33), not three, and Table 3 now reports one decimal so that its
baselines reconcile exactly with `support.json`.

### 4. "The only interval in the paper clear of one half" was false (verifier M2; verified)

Finding. The draft called the final late-share level interval (0.727, Wilson lower
bound 0.598) the only interval in the paper clear of one half. Three other level
intervals also clear it: final average days 0.523-0.766, baseline average days
0.504-0.751, baseline late share 0.523-0.766.

Confirmed and corrected, with the interpretation the correction forces. All four
level intervals clear one half, and the sentence now says so. The substantive
consequence is stated wherever levels appear: because baseline levels separate as
clearly as final levels, the level signal is a chronic trait of the firms that fail,
not deterioration while observed. The levels-versus-changes contrast, which the
draft asserted without a test, now carries a McNemar test on the identical 55 events:
on the late share, 19 events are above the control median in level but not in change
against 7 the reverse (exact p = 0.029); on average days, 10 against 4 (p = 0.180).

### 5. Methods said "valid (non-nil)"; the code defines validity by field presence (both referees; verified)

Finding. Section 4.1 and the code docstring described nil returns as excluded from
signal paths, but `01_panel.py` defines a valid report by the presence of both signal
fields. 8,103 nil-flagged reports carry values (Referee 2's count is exact; Referee
1's "8,143" is not) and enter signal paths; 42 of 55 eligible failed firms have one
inside their two-report baseline, including the first reports of all five
2018-cohort autopsy firms.

Confirmed and corrected in both directions. The Methods now state field-presence
validity and the 8,103-report overlap, Section 3.1 no longer presents the valid and
nil counts as disjoint, and the export's internal contradiction (a no-payments flag
on value-carrying reports) is documented as a data finding in its own right. The
strict variant the referees asked for is run: excluding the contradictory reports
from signal paths gives 26/51 = 0.510 on both metrics, so the headline does not
depend on the definition. Section 5.5's nil-taper result now carries the flag's
demonstrated unreliability as its stated caveat.

### 6. Baseline mean reversion, and the cut that changed a conclusion (Referee 1, fourth major point; verified with consequence)

Finding. Failed firms enter with higher baselines than controls (43 against 36 days;
37.5 against 26 late share), the metrics are bounded, and matching never conditioned
on the baseline level of the metric being differenced, so the drift comparison is
biased toward the null by construction.

Confirmed, implemented, and the referee's conjecture was right in a way the paper
must now carry. Restricting each event's controls to the same tercile of the control
baseline distribution leaves the primary metric at 30/55 = 0.545 but moves the late
share from 28/55 = 0.509 to 35/55 = 0.636, Wilson 0.504 to 0.751, exact binomial
p = 0.058: marginally clear of one half on the interval criterion. Under the
programme's standing rule this is now the least favourable cut reported in the paper
and the abstract quotes it. The null claim is scoped accordingly throughout: absent
on the primary metric under its eight cuts spanning 0.510 to 0.545; on the secondary metric,
masked deterioration cannot be ruled out at 55 events, and the baseline-matched
late-share drift joins the pre-registered hypotheses for the full-window
replication. Mean reversion also joins Section 6.1 as a named mechanism.

### 7. The silence claim needed operating characteristics, not a risk ratio (Referee 2, fifth major point; Referee 1, fifth major point; verified)

Finding. The title's temporal claim was supported only as prevalence at the event
date; lead time, sensitivity, false-positive load and the detection lag were absent,
and one sentence conflated the 29-day filing lag with the silence-detection lag.

Confirmed and implemented. Section 6.2 now reports: silence onset precedes the
Gazette event by a median of 21.6 months among the 37 silent failed reporters (p25
13.6, p10 5.3, minimum 1.6); 31 of 68 never trip the flag, a sensitivity of 0.544
against a matched-date false-positive rate of 0.260; at the 0.68 per cent in-window
base rate the implied PPV is 1.4 per cent, roughly 70 silent survivors per silent
failed firm; and the detection lag under the 365-day definition is at least a year,
the 29-day figure being the register's update lag. The real-time sentence is
withdrawn. The referee's own lead-time median (21.6 months) reproduced exactly. The
30-day event-date shift the referee suggested was run and changes nothing (37/68,
risk ratio 2.12 on the mean rate). The screening claim is rewritten as triage
alongside the disclosed levels, and the faster missed-deadline variant of the flag
goes to the replication with the hazard design.

### 8. Silence conflated breach with scope exit (Referee 2, third major point; verified)

Finding. Section 6.2 asserted the silent failed reporters were "in each case,
visibly non-compliant", contradicting the paper's own concession that duty
thresholds are unobservable; the 2025 uplift of the Companies Act size thresholds
will mechanically expand legitimate silence.

Confirmed and withdrawn. Silence is presented throughout as an exit-or-evasion
composite; the "visibly non-compliant" sentence is withdrawn; the threshold uplift
for financial years beginning on or after 6 April 2025 is added to Sections 6.2 and
6.5 with the operational consequence stated: the control silence rate must be
re-estimated under the new thresholds before any screen is deployed. Separating
shrinkage from evasion is assigned to the accounts-based threshold arm, which was
already the costed scale-up.

### 9. Strategic misreporting was missing from the mechanism list (Referee 2, fourth major point; verified)

Finding. The disclosures are self-reported and unaudited; the drift null cannot
distinguish firms that do not deteriorate from firms that do not disclose
deterioration; the metric-divergence mechanism rested on one group anecdote.

Confirmed and implemented. Misreporting is now the fifth mechanism in Section 6.1,
the abstract and conclusion mark the null as a null on disclosed numbers, and the
divergence mechanism has the panel statistic the referee asked for, reported in
Section 5.4: opposite-signed metric changes in 21/55 = 0.382 of failed reporters
(Wilson 0.265 to 0.514) against a matched-control mean of 0.310, elevated but not
distinctive, which demotes divergence from anecdote to measured contributor. Disclosure-accuracy testing
(bunching substrate, iXBRL cross-validation) is stated as not yet run.

### 10. The risk ratio and the difference used different denominators (both referees, minor; verified)

Confirmed and corrected. The draft quoted the risk ratio against the mean per-event
control rate beside a Newcombe difference against the pooled rate without naming
either. Both denominators are now defined in Section 4.4 and reported together
everywhere; the abstract quotes the pooled-rate ratio, which is the less favourable
of the two on every cut; and the pooled interval's overstated precision (control
firms recur across events) is stated in Methods and Limitations, with the per-event
simulation named as the primary inference.

### 11. Minor points

All implemented: Table 3 reports one decimal (the rounding inconsistencies the
referees listed are gone); the cut table no longer calls the sector-matched
subsample a full-sample cut; the staleness terciles are labelled as outside the
least-favourable-cut accounting; the composite silent-or-deteriorating margin
(0.735) is removed from the manuscript and retained in RESULTS.md as
reported-for-completeness; "p below 0.0001" is everywhere qualified as the
simulation's resolution (0 of 10,000 draws); the half-yearly cadence tolerance (150
to 220 days) is defined; the silence leg's missing minimum-control threshold is
stated with its smallest control set (14); the 550-day rule's one-sidedness is
stated with its symmetry; the edge-half medians are excluded from the panel-tide
description; the sector-after-outcome selection direction is stated in Section 3.3;
reference [2] now cites the 2025 amendment instrument alongside the 2024 one; and
reference [11]'s publication status is flagged for the programme's dedicated
reference-verification pass rather than guessed here. The numerical coincidence
between the placement-null 95th percentile (0.564) and the least favourable
pre-specified cut share (0.564) is left unremarked in the manuscript as the two
now sit in different tables with different labels; the coincidence is noted here
for the record.

One point was noted but not adopted. Referee 2 suggested the front-matter target
journal and red-team status lines "must go before submission". The status line now
records the red team as completed rather than pending; the target-journal line is
programme metadata that is stripped at submission formatting, and it stays in the
working draft. A related discrepancy for the editor: the verification metadata
described the venue as Journal of Banking and Finance, an earlier header targeted
Journal of Financial Stability, and the second adversarial round's ladder moved the
target to British Accounting Review; the current header is authoritative.

## Claims withdrawn

Withdrawal is the honest outcome in each case, listed here rather than left to the
diff.

1. That Buckingham Group Contracting fell silent 14 months before its September
   2023 administration, and that the two named autopsies span exactly the two
   channels the panel found. Withdrawn in full; the pipeline's own output
   contradicts both. Buckingham filed to within 43 days of failure, improving on
   both metrics, and is now the paper's false-negative exhibit.
2. That the final late-share level interval is the only interval in the paper clear
   of one half. Withdrawn; all four level intervals clear one half, and the levels
   finding is restated as a chronic trait of who fails rather than deterioration.
3. That the 38 long-silent failed reporters were in each case visibly
   non-compliant. Withdrawn; duty thresholds are unobservable and silence is an
   exit-or-evasion composite.
4. That silence is observable in real time at a median filing lag of 29 days.
   Withdrawn as a description of the silence signal, whose detection lag is at
   least 365 days by definition; the 29-day figure describes the register's
   content updates only.
5. That the deterioration null holds unqualified on both disclosed metrics.
   Withdrawn in part: the null is retained on the primary metric under every cut,
   and on the secondary metric the baseline-matched cut (0.636, Wilson 0.504 to
   0.751) leaves masked deterioration an open question, stated as such in the
   abstract.
6. The implicit independence of the 69 events, and the ISG-only framing of
   multi-entity failure. Withdrawn; the events are 56 corporate groups, the
   abstract carries the group-level silence numbers, and the entity-level numbers
   are reported beside them.
7. That within-firm average days to pay falls in three of the six ISG entities.
   Withdrawn and corrected to four of six.
8. The composite silent-or-deteriorating coverage figure (0.735) as a manuscript
   statistic. Removed; it mixes a real signal with a chance-level one.

Nothing in the silence finding's direction is withdrawn: it survives the repaired
pool, group de-duplication, second-stage exclusion, the established-filer cut, the
event-date shift and both denominators, with zero of 10,000 simulation draws
reaching any observed count on any cut.

## Where the review itself was wrong

Recorded because a response that only reports the corrections that went against the
paper is not a record.

1. Referee 1's count of nil-flagged value-carrying reports, "8,143", is wrong; the
   count is 8,103 (Referee 2 had it exactly). The 40-report discrepancy changes no
   conclusion.
2. Referee 1's group census was incomplete and its arithmetic approximate: Stewart
   Milne contributes three events (the verifier's "x2" was also wrong), HHGL/Hampden
   is a genuine cluster Referee 1 omitted, Communisis and Interserve are genuine
   clusters the verifier omitted, and both missed Spicers/OfficeTeam, which only
   the co-filing signature finds. The correct collapse is 69 to 56 groups, one
   fewer than the referee estimated, and the exact group-level result (28/55 =
   0.509, risk ratio 1.87 pooled) is slightly less favourable than the referee's
   own approximate figures; it is the group-level result the abstract carries.
3. Referee 1 stated the five ISG entities are eligible controls for every
   2018-cohort event; in fact they enter 26 of the 55 matched sets (65
   appearances), the counts Referee 2 reported and we verified. The direction of
   the objection is unaffected.
4. The editor's summary attributed to Referee 1 a demand that permutation inference
   be declared primary because Wald intervals cannot be trusted at these event
   counts, with Wald intervals quoted at the headline. No such point appears in
   either report, and no Wald interval appears in the paper: every proportion
   carries a Wilson interval, the drift p-values are exact binomial, and the
   silence inference is a seeded per-event simulation, now labelled as primary in
   Section 4.4. We treated the summary item as a request to make the inference
   labelling explicit and did so, but the premise was false as stated.
5. Referee 2's operating-characteristics arithmetic survives verification almost
   exactly (median lead 21.6 months, 31 never-silent, sensitivity 0.54, about 70
   false alarms per catch against their "about 73", the difference being the
   repaired pool), which is worth recording as the opposite case: a referee who
   recomputed the paper's data correctly from the outside.

## Standing

Both referees judged the paper publishable only after major revision, and the
verifier's failing verdict concerned claims the revision has now withdrawn or
corrected. The repaired paper is smaller in its claims and better defended in each
of them: the control pool contains no within-window failure identifiable from the
bounded Gazette record or the register snapshot; the abstract's silence statistic
is the group-level, pooled-denominator cut (0.509 against 0.273, risk ratio 1.87),
the least favourable of the reported silence cuts, rather than the most favourable
entity-level one; the drift null is scoped to the metric on which
it actually holds, with the cut that qualified it quoted rather than buried; every
named-firm anecdote is machine-checked against the panel; and the operating
characteristics that make the silence signal usable, and modest, are in the paper
rather than left to a referee to compute. One correction moved a headline number in
the paper's favour (the contaminated pool had been suppressing the silence risk
ratio), and it is reported with the same prominence as the corrections that went
the other way.

We would welcome a further round. The full recomputation is deterministic at seed
zero, runs end to end in about ten minutes including the red-team script, and every
number in this document is in `results/redteam_fixes.json` beside its pre-repair
counterpart, so each correction can be checked independently of our description of
it.
