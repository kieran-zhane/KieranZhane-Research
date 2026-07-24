# UK-39 response to reviewers (round 1)

The draft, on how administrative field histories manufacture the structural breaks that
forecasters detect, was read by four parties. Three were referees for the International
Journal of Forecasting: R1, a forecasting and nowcasting methodologist; R2, a time-series
econometrician working on structural-break testing; and R3, an editor-adjacent generalist
whose remit was contribution, fit and the desk-reject question. In parallel an adversarial
number-verifier was set the single task of trying to break the paper's arithmetic against
its own released outputs. The verifier reported that the headline reconciles at its
least-favourable cut, and returned four defects: two transcription errors that mattered and
two minor ones. The referees raised, between them, one integrity correction to a detector
claim, a fit concern that both R1 and R3 made a condition of any positive recommendation,
several methods-tightening points, and a set of framing and literature gaps.

Nothing was conceded on the strength of the reports alone. Every finding named below was
recomputed against the stored pipeline outputs before any word of the manuscript was
altered. The detector reading was re-derived from `results/headline.json`; the forecasting
result was produced by a new seeded script `code/09_forecasting_demo.py` with output in
`results/forecasting_demo.json`; the serial-correlation-robust check was produced by
`code/10_robustness_sc.py` with output in `results/robustness_sc.json`; the transcription
fixes were checked against `results/schema_chronology.json` and the field matrices. Where a
recomputation confirmed a reviewer, it is reported as confirmed and the new number is given
with the file it came from. Where it did not, that is reported too.

The revision does four things. The four per-register demonstrations are unchanged: they
survive both pre-specified attacks and both the referees' and the verifier's scrutiny, and
not one of their headline numbers moved. A new forecasting demonstration was added, which is
the paper's answer to the central fit concern and is described first below. One detector
claim was withdrawn outright, and its withdrawal strengthens the thesis rather than weakening
it. The permutation p-value was demoted from evidentiary to illustrative and a
serial-correlation-robust check was added in its place. And the census around the
demonstrations remains weakened, exactly as the pre-attack draft already reported it; the
revision does not soften that disclosure and in two places sharpens it.

## Point-by-point

### The adversarial number-verifier

The verifier's four defects were all transcription errors in the manuscript against
correctly computed outputs; none touched a pipeline result.

1. The Freddie backfill horizons were transposed in Section 5.2. Confirmed and corrected
   against `results/schema_chronology.json`: Release 25 of September 2020 backfilled
   borrower_assistance_status_code to 2014-01, delinquency_due_to_disaster to 2014-04, and
   payment_deferral_flag to 2016-11. The sentence was reworded so that the fields and their
   horizons match in order, and Appendix Table A1 carries the same three dates.

2. The France DPE July pooled volume was stale. Section 5.4 had quoted 95,413 lodgements
   from a Stage-0 figure. Confirmed and corrected to 104,714, which is 15,747 plus 79,666
   plus 9,301 and reconciles with the 0.806 July populated share as 84,348 divided by
   104,714. The corrected figure now stands against the 194,360 old-register lodgements of
   June 2021 in the anticipation-phenomenon sentence.

3. The Energy Performance Certificate 2014 share was rounded wrongly. Section 5.3 read
   "3.2 per cent"; the computed value is 0.0328. Confirmed and corrected to 3.3 per cent,
   consistent with the full-file census.

4. The reporting_only tally was stated two ways. Section 6.1 read "six events reporting_only"
   while the clean set is seven classification rows. Confirmed and corrected: there are five
   documented reporting_only events, recorded as seven clean-set classification rows because
   the RdSAP 9.92 go-live spans three rows. The Netherlands NTA 8800 switch is a sixth
   reporting_only event but is data-blocked and so is not headline-eligible, which is why the
   clean set is seven rows and not eight. The Section 5.3 reference to the Unique Property
   Reference Number entering the published extract was also fixed to November 2021.

### R1, forecasting and nowcasting methodologist

R1's principal objection was that the paper demonstrated an inference artefact but had not
shown it costs a forecaster anything, and that without a forecasting result the fit to this
journal was not established.

1. A forecasting demonstration was added as Finding 6, Section 5.6, computed by
   `code/09_forecasting_demo.py` at seed zero with output in `results/forecasting_demo.json`.
   The target is the Freddie serious-delinquency share, the fraction of loan-months ninety or
   more days past due, a genuine forecastable distress series and not the born field. Forecasts
   are direct h-step ordinary-least-squares autoregressions with the lag order chosen by the
   Akaike criterion over one to four at each origin in real time, an expanding window, and
   evaluation over the pre-COVID target dates 2014-02 to 2019-12 so the genuine 2020 break is
   out of sample. The analyst monitors the naive borrower-assistance share; a real-time sup-F
   on that predictor places its largest break at 2014-01 or 2014-02 at every origin from 2014
   to 2019, with F between 1,293 and 5,249, because the 2020 surge is not yet observed. The
   schema-naive analyst resets the estimation window at that break in the manner of Pesaran and
   Timmermann; the schema-aware analyst, told by the field-birthday audit that 2014-02 is a
   2020 backfill horizon, does not. With a post-crisis 2011-01 start, the reset raises one-step
   root mean squared forecast error by 17.4 per cent, from 0.0264 for the aware pipeline to
   0.0310 for the naive one over 64 forecasts, and mean absolute forecast error by 8.5 per
   cent, with a Diebold and Mariano statistic of 1.58 at a one-sided p of about 0.06. The loss
   is largest immediately after the reset, at a 2014-15 root-mean-squared-error ratio of 1.28,
   and decays but never closes.

2. The result is reported with its confounds disclosed, which R1 asked for explicitly. It is
   robust to horizon, at plus 14.7 per cent for three-step forecasts, and to start, at plus
   17.5 per cent for a 2012-01 start at one step and plus 22.9 per cent for a 2012-01 start at
   three steps. It has a stated boundary: a plain first-order autoregression reset is roughly
   neutral, because persistence forgives the data loss, and a crisis-spanning window reverses
   the sign, since a 2008-01 start at six steps makes the reset help by about 52 per cent
   because dropping the 2008 to 2010 crisis data genuinely aids the long-horizon forecast.
   That confound is disclosed in Section 5.6 and is why the headline uses a post-crisis
   same-regime start where the discard is pure information loss. The two conditions under which
   the artefact is dangerous are stated: an artefact break that dominates the monitored
   predictor in real time before any genuine later break, and a target whose discarded history
   is drawn from the same regime as the forecast period.

3. The abstract now leads with the forecasting cost and is split into two paragraphs, a
   demonstration paragraph and a weakened-census-and-redefined-method paragraph, as R1
   requested. The weakened disclosures are not softened in the rewrite.

4. A numbered pre-flight checklist for forecasters was added as Section 7.3, framed as a
   pre-registration protocol for a series rather than a post-hoc robustness check: enumerate
   every field the series depends on, compute each field's population history, join it to the
   register's release documentation, run the cross-vintage identity test, classify each event
   before any break test, carry a same-construct witness where one exists, and only then admit
   the series to a break test or a window reset.

5. The generality framing was recast. The paper no longer says it "generalises"; Sections 1
   and 7.2 now present four independent replications that establish existence and mechanism
   across a disclosure-design gradient, silent to one-stroke to re-versioned, and lead the
   generality claim with that gradient. The word "first" is not reintroduced.

6. The title was changed so it does not claim what the second attack defeated. The working
   instrument is the join of population history and release documentation, not the population
   history alone, and the subtitle now foregrounds the forecasting cost and the join rather
   than the history.

### R2, time-series econometrician

R2 raised the one integrity correction, the demotion of the permutation p, the trimming
inconsistency, the cross-recursion ranking, the Freddie witness status, and the
register-count overstatement.

1. The Freddie detector-ranking claim was wrong and is withdrawn. The prior draft said binary
   segmentation ranks the birthday first and that the birthday outranks the genuine break. R2
   identified this as a residual-variance artefact, and recomputation from `results/headline.json`
   confirms it. The F of 1,280.1 quoted for the 2014-02 birthday is a child-segment statistic
   computed on the pre-COVID subsample, whose residual standard deviation of 0.044 percentage
   points is about thirteen times smaller than the 0.559-point full-sample residual standard
   deviation the root split runs on, so the two F values sit on different scales and cannot be
   ranked against each other. Under every standard detector the dominant Freddie break is the
   2020 COVID assistance surge: single-shift sup-F is 146.6 at 2020-04, the ordinary-least-squares
   CUSUM peaks at 2020-03, and the binary-segmentation root split is at 2020-04. The birthday is
   a strong secondary break, at a local sup-F of 760.5 at 2014-02. The abstract, Section 5.5,
   Section 6.3, Table 3, Appendix Table C1 and the ranking keys in the results files were all
   corrected. The reframing strengthens the thesis: because no detector separates the
   manufactured break from the genuine one, only a schema chronology surfaces the birthday, which
   is the paper's whole argument stated at its hardest case.

2. The permutation p-value was demoted from evidentiary to illustrative in the abstract,
   Table 1 and Section 6.3, and the weight of the demonstration now rests on magnitude in
   residual standard deviations. In its place a serial-correlation-robust check was added,
   computed by `code/10_robustness_sc.py` with output in `results/robustness_sc.json`: a
   Newey-West heteroskedasticity-and-autocorrelation-consistent Wald test on a shift dummy at
   the documented break date, which is the asymptotic sup-F-at-a-known-break machinery of
   Andrews that the battery already cites. The HAC Wald statistics are 10,085.6 for the Energy
   Performance Certificate mains-gas flag and 51,090.1 for the France DPE floor-area field,
   against a chi-square-with-one-degree-of-freedom five per cent threshold of 3.841, three to
   four orders of magnitude above it. For Freddie the manuscript states plainly that the
   break-test p is not serial-correlation-robust; the warrant for the Freddie birthday is the
   structural zero, no active-assistance loan-month in 308,661,711 loan-months from 2000-01 to
   2013-12, a Wilson 95 per cent upper bound of 1.2 times ten to the minus eight, against
   2,469,037 assistance loan-months afterwards.

3. The trimming was inconsistent. The global sup-F used 15 per cent trimming while the
   binary-segmentation and local calls used none. Confirmed and corrected: 15 per cent
   trimming following Andrews is now applied throughout, in `code/06_headline_break.py`.
   Recomputation shows no substantively used break location moves, because every witness break
   and every demonstration break is well interior to its window, and Section 6 and the results
   file record this.

4. The top-three-breaks-by-segment-F presentation was not a defensible ranking, since
   cross-recursion F values are not comparable. Confirmed and corrected: binary-segmentation
   breaks are now presented in detection order, root split first, with the F-sort dropped and
   each F labelled by the subsample it was computed on, in Section 4.2 and Appendix Table C1.

5. The Freddie witness is a proxy, not a same-construct identifier. Confirmed and addressed by
   reframing. The ninety-days-past-due share measures distress, not the assistance flag itself,
   so Freddie identification now rests on the release documentation, the Release 25 backfill to
   2014-01, and the structural zero, with the witness demoted to a corroborating proxy that
   confirms distress was old and declining at the birthday, at 1.52 per cent in 2014-01 and
   falling 1.03 points across the local window. The Energy Performance Certificate and France
   DPE witnesses are same-construct and remain identifying, as R2 accepted.

6. "Four registers" overstated the break-tested evidence. Confirmed and corrected: the paper
   now states three break-tested registers plus one two-point discontinuity, since the Home
   Mortgage Disclosure register has one pre-year and one post-year on disk and hosts a Wilson-
   interval discontinuity rather than a break battery. The multiple-testing arithmetic is
   Bonferroni across the three break-tested registers, not four, and the header of Section 5.1
   and the abstract were fixed. The Home Mortgage two-point and Wilson treatment was correct as
   it stood and is unchanged.

### R3, editor-adjacent generalist

R3's concern was contribution, fit and whether the paper should be desk-rejected or
re-targeted down the ladder, together with two literature gaps and the scorecard.

1. The fit concern is answered by the forecasting demonstration described under R1 above; it is
   the reason the paper stays at this journal. We considered re-targeting to Data & Policy or
   the Journal of Official Statistics, and decided against it: the added forecasting result,
   +17.4 per cent one-step RMSFE from a textbook window reset at an artefact break, is a
   forecasting result in the journal's core subject, and it is now the paper's lead
   contribution. This decision is recorded here rather than left implicit.

2. The real-time-data literature was added and the paper is positioned against it. Croushore
   and Stark and Orphanides and van Norden are now cited in Section 2.2, and the field-birthday
   pathology is framed as the schema-side complement to their value-side account of revision:
   the cell exists and its number changes in their problem; the cell itself does not exist
   before a schema event in ours, and the two are orthogonal and additive.

3. The forecasting-under-breaks canon was added. Pesaran and Timmermann, Rossi, and Clements
   and Hendry are now cited in Section 2.2, where the earlier draft cited only the break-testing
   classics, and the point is made that every one of those procedures takes a detected break as
   an input and none asks whether it is an artefact of the instrument. With Diebold and Mariano
   for the predictive-accuracy test, the revision adds six references in total.

4. The contribution statement now says up front, in Section 1, that the break-coincidence
   census is deferred to future work and that the contribution is the forecasting-cost
   demonstration, the cross-register replication, and the redefined audit method. The abstract
   split described under R1 carries the same order.

5. A "what survived and what weakened" scorecard was added as Table 3 in Section 6.3, grading
   each claim against the pre-specified attacks and the corrected detector reading, and the
   six-DPE-silent-births material was folded into Section 5.4 rather than left in a separate
   appendix.

6. The census is reported as weakened, plainly and without hedging, in the abstract, Section 6.3
   and the conclusion. Two of four Freddie instrument births, including the antecedent paper's
   payment-deferral exemplar, are phenomenon-linked and leave the clean set; population history
   alone cannot date events in three of five registers, so the tool is a join of population
   history and release documentation; and the Netherlands arm is blocked, so the reach is three
   countries. None of this was introduced to satisfy the review; it was in the pre-attack draft
   and the revision keeps it at full strength.

## Closing

The revision answers the fit concern with a genuine forecasting result rather than an assertion
of relevance: a schema-naive real-time window reset at the 2014 artefact raises one-step
forecast error for the serious-delinquency rate by 17.4 per cent, and a field-birthday audit
removes it, robust to horizon and start with the autoregressive-order and crisis-window
confounds disclosed. It also increases the paper's honesty, because one detector claim that
did not survive recomputation was withdrawn and the permutation p was demoted to an
illustrative floor with a serial-correlation-robust check put in its place. The four per-register
demonstrations are unchanged and survive both attacks and both readers. The census around them
is weakened, and is reported as weakened. The full recomputation is deterministic at seed zero
and released with the scripts and JSON outputs named above, so every correction in this document
can be checked independently of our description of it.
