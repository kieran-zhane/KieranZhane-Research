# UK-39 response to reviewers (round 2)

The revised draft was read by four parties. Three were referees: R1, a forecasting
methodologist writing as handling editor and recommending reject; R2, an official-statistics
and administrative-data referee recommending major revision; and R3, a structural-break
econometrician recommending major revision. In parallel an adversarial number-verifier
checked 96 claims against the released outputs and returned CLAIM_FAILS on three material
findings and five minor ones.

We accept the verdict. All three material findings are correct, all three are in the Dutch
leg or in the cross-register comparison the Dutch leg enters, and one of them is the same
defect class this programme committed itself to eliminating: an attack that could not fail.
Nothing below was conceded on the strength of a report alone. Every finding was recomputed
against the artefacts before a word of the manuscript was altered, by a new seeded script
`code/9x_redteam_fixes.py` whose output is frozen in `results/redteam_fixes.json`. That
script makes one pass over the 6,185,693-certificate Dutch register so that the two
diagnoses it needed could be computed rather than asserted, and it runs in 46 seconds at
SEED = 0. Where a recomputation confirmed a reviewer, the new number is given with the file
it came from. Where a reviewer was wrong, that is reported in its own section rather than
buried.

The revision does five things. It restates the Dutch classification identity at the level
at which it holds and names the two fields for which it does not, with a computed diagnosis
of why. It recomputes the manufactured jump under both estimators for all five registers, so
that the central table is like for like. It implements the Dutch backward dating test that
had been hard-coded, reports that it fails, and withdraws the claim and the count that
depended on it. It re-runs the least-favourable-cut rule mechanically over every dimension
the pipeline varies, which moves the forecasting headline down and adds five sign-reversing
cuts the earlier table did not report. And it withdraws eleven claims outright rather than
softening them; they are listed together below.

## The three material failures

### M1. The Dutch classification identity, restated

The abstract and Section 5.3.1 claimed that the born fields' populated share equals the
month's new-method share in all 120 months to a maximum absolute deviation of 0.0000
percentage points for every one of the ten born fields. Confirmed as false against our own
`results/nl_break_battery.json`. The 0.0000 figure was computed for the demonstration field
alone at line 159 of `code/12_nl_break_battery.py` and generalised to ten fields in prose;
the ten-field block in the same file records BAGPandIDs at 31.0614 percentage points and
Temperatuuroverschrijding at 6.3883. The second of those appeared nowhere in the manuscript.

The claim is withdrawn and replaced by the computed result, which is more informative than
the claim it replaces because the test discriminated.

- The ten born fields carry three distinct monthly population patterns, not ten. Eight
  fields share one identical series, and the two failures each carry their own. Reporting
  the passes as eight independent confirmations would have been a second error, and R1 was
  right to flag the collinearity; we now state it.
- The shared pattern, which includes the demonstration field Energiebehoefte, matches the
  month's new-method share exactly across all 120 months, to 0.000016 of a percentage point
  in the event month.
- Temperatuuroverschrijding fails because it is populated conditionally on the dwelling and
  on the release. Computed on the raw file: within new-method certificates it is carried by
  100.000 per cent of residential basic assessments, 96.418 per cent of residential detailed
  assessments, 64.877 per cent of non-residential basic and 57.361 per cent of
  non-residential detailed ones, and by 100 per cent of certificates under the 2020, 2022
  and 2023 method releases against 94.464 per cent under 2024 and 93.947 per cent under
  2025.
- BAGPandIDs fails because it is a building-register identifier: 86.659 per cent of
  residential and 91.029 per cent of non-residential new-method certificates carry it, and
  1,042 pre-event certificates in 53 of the 54 pre-event months carry it too, all of them
  under the older calculation methods.
- The verifier asked whether BAGPandIDs should have been excluded here as it already was
  from the backfill test. It should have been, and we say so. Applying the pre-declared
  structural-zero screen to the identity population leaves nine fields, of which eight
  satisfy the identity and Temperatuuroverschrijding still does not, so the exclusion does
  not restore unanimity and we do not use it to.
- R3's point that "all 120 months" overstates the evidential base is confirmed. Fifty-four
  months carry only old-method certificates and 48 only new-method ones; of the 18 mixed
  months only January 2021 has a minority family above 1 per cent, at 22.271 per cent of
  4,782 certificates. The identity can bind materially in one month and we now say so.
- R2 and R3 both argued that the test cannot discriminate reporting_only from
  phenomenon_linked for a field only the new method computes, because a genuinely new
  phenomenon observable only under the new method would satisfy the identity exactly. That
  is correct and the logical claim is narrowed accordingly: the identity discriminates
  instrument-determined from dwelling-conditional population, and the classification rests
  on the documentary reading corroborated by the Energieklasse witness, which exists under
  both method families and is where a real change in dwelling performance would have shown.

### M2. The Netherlands row is now computed by the paper's own statistic

Confirmed. Section 4.1 defines the manufactured jump as the difference of post- and
pre-event segment means inside the local evaluation window, four rows used it, and lines 146
to 156 of `code/12_nl_break_battery.py` computed the Dutch row as a single month-on-month
change instead.

All five rows are now computed under both estimators and both are reported in Table 1, D1
for the segment-mean difference and D2 for the month-on-month step. Under D1 the values are
Freddie +0.2309, HMDA +15.25, EPC +71.2096, DPE +97.8606 and EP-Online +99.3376; under D2
they are +0.0753, +15.25, +48.3641, +80.5508 and +77.7290. Two consequences follow and both
are carried into the abstract. The Netherlands and not France is the ceiling under the
paper's own definition, so the range is +0.23 to +99.34 rather than +0.23 to +97.86. And the
floor under the month-on-month estimator is +0.08 rather than +0.23, so the abstract now
carries both floors rather than the one that flattered the paper.

### M3. The Dutch backward test, implemented rather than asserted

Confirmed, and this is the finding we take hardest, because it is the same defect class as
the severity attack that was rebuilt out of a companion paper in this programme. Lines 264
to 276 of `code/12_nl_break_battery.py` wrote `documented_events_in_this_register` as 1 and
`documented_events_contradicted_by_population_history` as 0. No population history was read.
No comparison was performed. No configuration of the data could have produced any other
answer. The claim it supported, that the Netherlands joins the mortgage-application register
as one of two registers in which population history dates the schema event correctly on its
own, is withdrawn, and so is the two-of-five count.

The test is now implemented in `fix3_dutch_backward_test` and it fails. The field set
attributed to the documented event is derived from the register's own certificate-level
method stamp rather than from a list: 19 of the 42 columns are populated on no old-method
certificate and on at least one new-method certificate. Two never reach the 1 per cent
populated-share threshold used elsewhere in the paper and are set aside, leaving 17. Of
those 17, population history alone dates 10 to January 2021 under both naive rules, and
misdates 7: two project-identifier fields and the four requirement fields to February 2021,
August 2022 or January 2024, and the forfaitair renewable-energy share to June 2022. Running
this paper's own single-shift sup-F at 15 per cent trimming on each of the 42 columns finds
27 candidate events with a jump of at least 5 percentage points: 13 at the documented event,
10 within one month of it, and 4 at months with no documented event, two of the four at
-71.35 and -68.61 percentage points.

What would have overturned this test in the other direction, and what the earlier version
asserted without checking, was every event-linked field dating to January 2021 under both
rules and no column moving materially anywhere else. That outcome was available to the test
and the data did not produce it.

The result is better for the paper's method claim than the assertion it replaces. Because
EP-Online stamps the method release on every certificate, the join this paper recommends can
be run inside the data: the 2020, 2022, 2023, 2024 and 2025 releases first take a majority
of a month's certificates in January 2021, June 2022, July 2023, July 2024 and June 2026,
and three of the four undocumented movements coincide with a release change to within a
month. One, a 5.05-point movement in the building-identifier field in January 2024, remains
unexplained and is marked undocumented. So the register that fails the population-history
test most instructively is also the one that demonstrates the remedy.

## The claims withdrawn

Stated as withdrawals, not as softenings.

1. That the born fields' populated share equals the month's new-method share in all 120
   months at 0.0000 percentage points for every one of the ten born fields.
2. That the Netherlands joins the mortgage-application register as one of two registers in
   which population history dates the schema event correctly on its own, and the two-of-five
   count that rested on it.
3. That the manufactured jumps run from +0.23 to +97.86 percentage points as one statistic
   across five registers.
4. That in all five cleared registers the naive series breaks at the documented schema
   event. In the mortgage-performance register it breaks at a backfill horizon seventy-nine
   months before the documented event, which itself leaves no signature.
5. That the Dutch event supplies the paper's only field death. It supplies the only
   documented one; the certificate register carries an undocumented one, its glazed-area and
   glazed-type fields running at 86.75 per cent of 2024 lodgements, 46.38 per cent of 2025
   and 0.00 per cent of 2026.
6. That 59 mortgage-application fields are born at a stroke and that 59 is a floor. The
   computed counts are 88 new names and 35 disappearing names; the rename adjustment is a
   documentary judgement that no script implements.
7. That two events are classified undocumented. One classification row is.
8. That the five registers are computed at full file or full register. Four are; the
   mortgage-performance leg is a full read of 27 origination-year vintages, one third-quarter
   file per year, out of roughly 107 quarterly files.
9. That the forecasting headline is +17.4 per cent. Under this paper's own 15 per cent
   trimming rule the monitor cannot fire until the June 2016 origin and the headline is
   +10.5 per cent.
10. That the permutation p-value carries weight of evidence, and the Bonferroni arithmetic
    attached to it. For three of the four monthly series the observed sup-F equals the sup-F
    of the sorted series exactly, so the reported p of 1/(1+B) is forced.
11. That the Dutch register carries no chronology of its own and that a within-month share is
    safe from survivorship for every Dutch measurement. It carries five stamped method
    releases; and the survivorship defence covers the birth from a structural zero but not
    the death series or the Energieklasse witness.

## The least-favourable-cut rule, re-run end to end

R1 observed that the rule was honoured for the manufactured jump and not for the paper's
other two abstract-carrying numbers. Confirmed, and the rule has been re-run mechanically
over every dimension the pipeline varies.

On the magnitude, 22 cells over five registers, two estimators, three local-window
half-widths of 24, 36 and 48 months, two naive column definitions in the certificate
register, and all ten fields in the Dutch clean set. The floor is Freddie under the
month-on-month estimator at +0.0753 percentage points and under the Section 4.1 estimator at
+0.2309; the ceiling is EP-Online at +99.3376. The window half-width moves no break month
and moves the jumps by at most 3.45 percentage points. The certificate register's populated
share gives +84.39 against its Y-share's +71.21, and R3 was right that the paper had used
one column for the jump and the other for the dating without saying so; both are now labelled.

On the forecasting side, 24 cuts over estimation start, horizon, lag rule, minimum
post-reset window, the origin at which the reset is acted on, and the monitor's trimming
rule. The headline moves to +10.5 per cent. The least favourable cut overall is -52.1 per
cent and within the paper's own stated scope condition is -6.3 per cent, and both are now in
the abstract rather than in prose. Five of the 24 cuts reverse sign.

## The referees' methods points, recomputed

- The real-time monitor's trimming rule (R2, R3). Confirmed exactly. `supf_argmax` in
  `code/09_forecasting_demo.py` uses a fixed five-observation edge while Section 4.2 states
  15 per cent trimming throughout. Rerun at all 71 origins under both rules: under the edge
  rule the argmax is 2014-01 or 2014-02 at 67 origins, first at June 2014; under 15 per cent
  trimming the break is inadmissible until the June 2016 origin, after which it is the
  argmax at all 43 remaining origins. Deferring the reset accordingly gives +10.5 per cent
  over 70 forecasts with a Diebold and Mariano statistic of 1.098, which reproduces R3's
  figure of +10.5 per cent to the decimal. That is now the headline.
- The lag-order mechanism (R3). Confirmed to the decimal. Fixing the lag order at one for
  both pipelines gives +0.66 per cent with a Diebold and Mariano statistic of 0.115 and a
  mean absolute error change of -3.09 per cent; fixing it at two gives +17.41 per cent. The
  mechanism is now stated in the abstract, in Section 5.8 and in the limitations.
- The concentration of the loss (verifier). Confirmed. The three largest months contribute
  93.28 per cent of the summed squared-error loss differential, and dropping December 2017
  alone halves the headline to +9.28 per cent. Both are now disclosed.
- The dose-response in the length of the discard (R2). Confirmed and added. Starts of
  2013-01 and 2013-07 give +14.0 and -4.0 per cent, so the effect decays to zero and through
  it as the discard shortens. We also state that the naive window is invariant to the
  estimation start once the reset fires, so those cuts vary only the aware analyst's history.
- The straw-man comparator (R1, R3). Partly accepted. We no longer attribute the
  discard-everything rule to Pesaran and Timmermann or to the optimal-weighting literature,
  because neither prescribes it, and we say plainly that what is priced is a common reaction
  rather than the optimum. We have not replaced the comparator with an optimal-window rule in
  this revision, and we mark that as the principal outstanding item.
- The degenerate inferential layer (R3). Confirmed and adopted. We verified that the
  observed sup-F equals the sup-F of the sorted series for the certificate register on both
  columns, for the French register and for the Dutch register, and does not for the mortgage
  register, where 146.6 sits below 228.7. The permutation column is out of Table 1, the
  Bonferroni sentence is deleted, the residual-standard-deviation ratios are relabelled as
  descriptive, and the witness break dates are no longer treated as identified.
- The Freddie row as a different object (R1, R3). Accepted. Table 1 and Section 5.1 now say
  that this register's detected break sits at a backfill horizon seventy-nine months before
  its documented schema event, which leaves no signature at all, and the abstract says so
  too.
- The extent language (R1, R2, verifier). Accepted. The mortgage leg is described as 27
  origination-year vintages throughout.

## Where the reviewers were wrong, or went further than the evidence

We record these because the standing rule is that a recomputation reports what it finds in
both directions.

1. R1 wrote that the manufactured jump "has no configuration of the data in which it comes
   out small for a well-populated field" and inferred that picking photo_supply instead of
   mains_gas_flag, or a sparse French field, would move the least-favourable cut at will. The
   first clause is correct and we have adopted the point that the statistic is a magnitude and
   not a test. The inference is not supported by the clean set the paper actually has:
   photo_supply is populated on 86.19 per cent of 2015 lodgements against mains_gas_flag's 88.65, sweeping all ten
   fields in the Dutch clean set moves that register's value only between +84.07 and +99.34,
   and the verifier's own check put the certificate register's smallest clean-set field far
   above the +0.23 floor. The floor is set by the incidence of borrower assistance in the
   mortgage register, not by field choice.
2. R3's central objection states that every quantity offered as a warrant, including the
   sup-F itself, "is a deterministic consequence of the series being a step from a structural
   zero" and that none could have returned a different answer. For the certificate, French
   and Dutch series we confirm this exactly and have acted on it. For the mortgage register it
   is not true: the observed sup-F is 146.6 and the sup-F of the sorted series is 228.7, so
   the observed arrangement does not attain the permutation supremum there. That is the one
   register whose demonstration series is not a clean step, which is also why it is the least
   favourable cut.
3. R1 wrote that the French witness "cannot fail" because it is a union of the two
   generations' area fields and is therefore about one by construction. The mechanism is real
   and we now state it, but the conclusion overshoots: the witness reaches exactly 100 per
   cent in 13 of its 158 months and falls as low as 95.59 per cent, so the union is not
   automatic. R1's other point about that witness, that the same-construct claim between the
   two generations' definitions is documentary and cannot be shown from non-overlapping data,
   is correct and is now stated where the witness is introduced.
4. R2 wrote that the forecasting exercise is refuted by Finding 2 because the monitored
   column did not exist in any 2014 to 2019 vintage of the file. The factual premise is
   correct and we have adopted the reframing: this is a latest-vintage pseudo-out-of-sample
   backtest and is now described as one. But the conclusion that the reset argument
   "collapses" does not follow, because the analyst's estimation sample at each origin is
   truncated at that origin by construction, so the 2020 surge is not in the sample at any
   evaluated origin whatever the file as a whole contains.
5. R2 predicted that a start of 2013-01, discarding 13 months, "would drive it toward zero".
   Directionally confirmed but much weaker than implied: it gives +14.0 per cent against the
   +17.4 per cent of the 2011 start. The sign crossing happens at a 2013-07 start, at
   -4.0 per cent, and both cuts are now in Table 4.
6. R3 reported that a 60-month minimum estimation window "reverses the sign to -4.4 per
   cent". Recomputed inside this paper's own loop it is -3.54 per cent. The sign reversal is
   confirmed and reported; so is the fragility of that cut, which leaves 9 of the 64
   forecasts standing.
7. R3 wrote that the Dutch field-death exhibit's within-month figures make the death "a
   3.1pp step". The two figures are confirmed, 25.413 per cent in December 2020 and 22.271
   per cent in January 2021, and we now report them and label the 49.13-to-0.04 contrast as a
   pooled pre-and-post mean. The characterisation is incomplete rather than wrong: the January
   value is exactly that month's old-method share, so the retired index is carried by every
   old-method certificate and by no new-method one, which is a complete death within the
   instrument and a 3.1-point step only in the pooled series the snapshot's composition
   produces.
8. The verifier noted that the manuscript's Appendix C already states the Section 4.1 Dutch
   value of 99.34 percentage points, and it does. That is a point against us rather than for
   us: the correct value sat in our own appendix while the abstract and Table 1 carried the
   other estimator, which makes the defect an internal contradiction and not merely an
   undisclosed choice.
9. R2 attributed to us a claim that the 2020-04 mortgage break was cleared by this paper's
   protocol. We made no such claim. The criticism nonetheless stands as a gap rather than an
   error: the protocol was not run on that break, Release 24 of April 2020 does coincide with
   it to the month, and we mark running the protocol on it as an outstanding item rather than
   asserting the answer now.
10. On our own record rather than a reviewer's: our identification-stage notes date the
    certificate register's property-reference addition to November 2020 while this paper cites
    November 2021. The exhibit is unaffected, since the 2012 lodgements precede either date by
    most of a decade, but a paper about dating precision should not carry two dates for its
    own leading exhibit, and Section 5.5 now flags it as unresolved against the primary
    release note.

## The minor findings, and the smaller corrections made

The verifier's five minor findings are all confirmed and all corrected: the field-death
uniqueness claim, the mortgage-application birth arithmetic, the classification-row count,
the extent language for the mortgage register, and the concentration of the forecasting
loss. Three further corrections were made on the referees' minor points, each verified first:
the range of the real-time monitor's statistic was misstated in the project results file as
1,293 to 5,249 where the computed range over the origins that select 2014 is 1,292.5 to
7,525.5; the minimum-detectable-effect multiplier of 2.8 is now identified as the sum of two
normal quantiles and its independence assumption disclosed; and the binary segmentation is
now stated to run to depth one. We also record, without correcting it in this revision, that
the abstract remains at 467 words and will need cutting to the target journal's limit at
submission; every sentence in it now carries either a magnitude or a withdrawal, so the cut
should be made against the journal's word count rather than against the disclosures.

## What is not done in this revision

Six referee requests are not met and we say so rather than implying otherwise. The comparator
has not been replaced with a Pesaran and Timmermann optimal window or an optimal-weighting
rule, so the forecasting leg still prices a common reaction rather than the optimum. The
forecast comparison is still a Diebold and Mariano statistic on expanding windows rather than
a Giacomini and White conditional predictive ability test. The born field still does not
enter the forecasting model as a regressor, which was R1's principal structural request. The
protocol has not been run on the genuine 2020-04 mortgage break as a positive control. The
mortgage-application jump has not been recomputed on a 2017-comparable reporting perimeter,
which is R2's substantive point and which we regard as the strongest unaddressed criticism in
the three reports, since the 2018 file does carry reverse-mortgage and open-end flags on
every record and reverse mortgages are age-restricted in a way that bears directly on the
demonstration field. And the coverage statistic R2 asked for, the fraction of each register's
candidate population onsets that the join can classify, is not computed. Each is a
substantive piece of work and each would change a claim rather than its wording, so we prefer
to leave them open than to gesture at them.

---

# Round 1 response, retained for the record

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
