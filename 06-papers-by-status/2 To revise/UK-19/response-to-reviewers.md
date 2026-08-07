# UK-19 response to reviewers (round 1)

The draft titled "How Much of IFRS 9 Stage 2 Is a Bank Trait?" was returned by three referees, a
banking economist, an applied econometrician and a handling editor, all three recommending major
revision, and in parallel by an adversarial verifier whose only task was to try to refute the
paper's own claims against its own pipeline. The verifier checked 218 claims and returned a
failing verdict, with five confirmed failures: a look-ahead leak in the first stage behind every
split-half figure, a missing confidence interval on the headline, a persistence comparison whose
ordering was driven by a term the table omitted, a null benchmarked against a different
statistic, and a pair of description errors. The referees independently raised the first of the
two internal inconsistencies described below.

Nothing was conceded on the strength of the reports alone. Every material finding was recomputed
against the stored panel and the released JSON outputs before any text was altered
(`code/06_redteam_fixes.py`, output in `results/redteam_fixes.json`, written up in the
"Red-team corrections" section of `RESULTS.md`). All of them held, one of them held in the
paper's favour, and in four places the recomputation showed the verifier's own reasoning or
expected magnitude to be wrong. Those four are recorded below rather than quietly dropped,
because a response document that reports only the corrections that went against the paper is not
a record.

The revision changes two headline numbers, adds an uncertainty the paper did not have, withdraws
one claim outright, and repairs one code defect whose repair made the result slightly stronger.
The finding is weakened in precision and unchanged in direction.

## Point-by-point

### 1. The abstract quoted a narrower interval than the paper's own body

Finding. The abstract quoted a robustness interval of 0.475 to 0.865 for the persistent staging
component. Section 6.4 of the same manuscript gave 0.318 to 0.865, and Section 5.7 identified the
continuously reporting core, not any control set, as the binding constraint. The abstract was
therefore quoting the second-lowest rung of the ladder as though it were the floor.

Confirmed and corrected. The binding cut is the 93 banks reporting in at least sixteen of the
twenty-two quarters: 1,984 observations, first-stage R-squared 0.5826, persistent standard
deviation 1.84 percentage points, style share 0.3177, F = 10.9, split-half correlation 0.257 with
p = 0.013. That figure sits below the full-panel delete-one-bank jackknife lower confidence limit
of 0.379 on the attacked specification, so it is a genuine sample-composition effect and not
sampling error restated, and it is what sets the lower end of the interval. The abstract, the
introduction and the conclusion now all carry 0.318 to 0.865, and Section 5.3 states explicitly
that the identification width dominates the sampling width. The 0.475 rung remains in the ladder,
where it belongs, with the precision caveat of item 4 attached to it.

### 2. The split-half correlation was benchmarked against the wrong statistic's null

Finding. The abstract benchmarked a split-half correlation of 0.591 against a randomisation null
whose 95th percentile was 0.012. That 0.012 is the null for the style share, a variance ratio
truncated at zero whose null median is exactly 0.000 by construction of the estimator. A Pearson
correlation on roughly 106 bank means has a null centred on zero with a standard deviation near
1 / sqrt(n - 3), about 0.098. The two numbers are two orders of magnitude apart in scale and the
juxtaposition carried no information.

Confirmed and corrected. A second randomisation null was built for the correlation itself, by the
same within-reference-date label shuffle applied to the attacked residuals and re-running the same
split-half estimator over 1,000 draws. On the corrected per-half first stages it has median minus
0.003, standard deviation 0.100, 95th percentile 0.172, 99th percentile 0.246 and maximum 0.324,
with zero of 1,000 draws reaching the observed value, giving an empirical one-sided p below 0.001.
The observed null standard deviation of 0.100 matches the 0.098 the analytic approximation
predicts, which is the check that the shuffle behaves. The paper now states the corrected
comparison, 0.612 against a null 95th percentile of 0.172 and a maximum of 0.324, and Section 4.4
states in terms that the style-share null and the correlation null are different nulls for
different statistics and must not be juxtaposed. The style-share null of 0.012 over 500 draws is
retained where it is valid, benchmarking the attacked style share of 0.551.

### 3. The persistence comparison was a statement about the denominator, and the claim is withdrawn

Finding. The paper claimed that the stage-2 classification is roughly twice as persistent a bank
characteristic as objective deterioration measured on the same books, on the evidence of a style
share of 0.613 against 0.282 to 0.392 under identical controls. The style share is a
signal-to-noise ratio, and the table reported sigma_mu / mean while omitting sigma_eps / mean.
The omitted column carries the result.

Confirmed and the claim is withdrawn. Relative to its own mean the stage-2 share has a smaller
persistent component than the objective measures, 0.405 against 0.547, 0.525 and 0.524, and a much
smaller transitory component, 0.322 against 0.682, 0.775 and 0.837, a factor of 2.37 on the mean
of the three. Two counterfactuals settle it. Give the stage-2 share the objective measures' mean
relative transitory variation and its style share falls from 0.613 to 0.219, below all three of
them. Give each objective measure the stage-2 share's relative transitory variation and they rise
to 0.743, 0.726 and 0.726, all above the stage-2 share's own 0.613. The ordering reverses
completely in both directions, so the lead was produced by the denominator.

The replacement claim is narrower and is what the decomposition actually supports: a bank's
position in the cross-sectional distribution of stage-2 shares is far more stable from quarter to
quarter than its position in the objective deterioration distributions, because the stage-2 share
carries about a third of their quarterly noise relative to its own scale. That is a statement
about the stability of a rank, it is what a supervisory-comparability argument needs, and it is
measured directly and independently by the out-of-time split-half correlation. Table 3 now reports
both variance components, and both Section 5.6 and Section 6.1 state that the persistent component
of staging is not larger relative to its scale.

### 4. No confidence interval was reported on the headline

Finding. The paper reported no sampling uncertainty on the style share at any rung of the ladder,
while describing the step from 0.551 to 0.475 as a reduction attributable to home-supervisor
effects.

Confirmed and corrected. A delete-one-bank jackknife over all 142 banks in the panel, re-running
the full two-stage estimation on each of the 142 leave-one-out samples, gives a standard error of
0.0849 on the baseline 0.8652, with a 95 per cent interval of 0.699 to 1.032; 0.0882 on the
attacked 0.5514, giving 0.379 to 0.724; and 0.1108 on the 0.4747, giving 0.258 to 0.692. The
baseline upper limit crosses the parameter's own upper bound of one, which is what a
normal-approximation interval does to a variance ratio estimated near the boundary, and it is
reported as computed rather than truncated silently.

The consequence is material for how the ladder is read. Because the two specifications are
estimated on the same rows, the correct test of the step from S3 to S4 is a jackknife on the
difference: the difference is 0.0767 with a jackknife standard error of 0.0581, z = 1.32,
p = 0.187, and a 95 per cent interval of minus 0.037 to 0.190 that contains zero. S3 and S4 are
not statistically distinguishable. Section 5.5 and Section 6.2 now say that absorbing
home-supervisor effects does not detectably change the persistent bank component at this sample
size, which is a stronger statement for the paper's purpose than a small measured reduction would
have been and a weaker one than a precise 0.475 would suggest. Section 6.4 states that a reader
who wants a single number should take the interval and not a rung.

### 5. A code defect: the split-half first stage was fitted on all 22 quarters

Finding. `04_attack.py` line 161 and `05_support.py` line 168 fitted the first stage by pooled
ordinary least squares on all 22 quarters and restricted only the averaging of residuals to each
half. The 53 control coefficients behind the first-half bank mean were therefore estimated partly
on second-half data. Two assurances in the paper, that nothing in the second half informs the
first-half estimate and that nothing in the predictive test looks ahead, were untrue as the code
stood.

Confirmed and repaired, and the repair moves the result in the paper's favour. The estimation was
recomputed two ways: first stages fitted separately within each half, on that half's rows and that
half's imputation medians; and a first stage fitted on the first half alone whose control
coefficients are applied out of sample to the second half, with the second half's own
reference-date means removed afterwards, a step that uses no bank identity. At the baseline
specification all three constructions give 0.918 exactly, because a reference-date dummy first
stage is exactly within-quarter demeaning and cannot transmit information across the split; that
identity is the check that the corrected estimator does what it claims. At the attacked
specification the published 0.591 rises to 0.612 with per-half first stages, Spearman 0.562, and
to 0.623 under the out-of-sample variant, Spearman 0.554, on the same 106 banks. The leak was
deflating the published figure. The figure 0.612 is adopted throughout, because per-half first
stages are the cleaner statement of the claim being made.

The predictive test of Section 5.8 was re-run on a style whose first stage is fitted on the first
eleven quarters alone. On the identical 675 bank-quarters and 102 banks the style coefficient
moves from 0.0083 with a standard error of 0.0180 and p = 0.646 to 0.0103 with a standard error of
0.0174 and p = 0.554, and the minimum detectable effect per standard deviation moves from 0.159 to
0.143 percentage points. The null is unchanged and no longer rests on a defective assurance.

One consequence is not repaired and is recorded as an open limitation rather than glossed. The
split-half correlations for the four robustness cuts of Table 4, including the 0.257 on the
continuously reporting core, were not recomputed under the corrected estimator and remain
pooled-first-stage figures carrying the same leak. On the full-panel evidence they should be
conservative in the same direction, but that is an expectation and not a measurement, and the
paper says so where the figures appear.

### 6. Two description errors

Both confirmed and corrected. The minimum detectable effect of 0.159 percentage points had been
divided by the trimmed full-panel mean stage-3 share of 2.90 per cent to yield "about 5 per cent
of the stage-3 level". The effect is estimated on the 675-observation second-half evaluation
sample, whose own mean stage-3 share is 2.20 per cent, so the corrected figure is 7.2 per cent
rather than 5.5 per cent. Expressed against the outcome's own dispersion, which is the scale-free
version and now leads, the four-quarter change has a standard deviation of 0.604 percentage points
and a mean of minus 0.020 in that sample, so the minimum detectable effect is 0.263 of one
standard deviation of the outcome. Separately, the evaluation window was described using the base
observation dates as though they were target dates: base dates run 2022Q4 to 2024Q2 and target
dates, four quarters later, run 2023Q4 to 2025Q2. Both ranges are now stated wherever the sample
is described.

## Claims withdrawn

Withdrawal is the honest outcome in each of these cases and we list them here rather than leave
them to be inferred from the diff.

1. That the IFRS 9 stage-2 classification is roughly twice as persistent a bank characteristic as
   objective deterioration on the same books. Withdrawn in full. The ordering it rested on is
   produced by the transitory denominator of the style share and reverses in both directions when
   that term is equalised. The replacement claim, about the stability of a bank's rank, is
   narrower and is stated in item 3 above.
2. That a split-half correlation of 0.591 stands against a randomisation null whose 95th
   percentile is 0.012. Withdrawn as a comparison, not as a result. The correlation survives
   against its own null with an empirical one-sided p below 0.001, and the corrected benchmark is
   a null 95th percentile of 0.172 and a maximum of 0.324 over 1,000 draws.
3. That the robustness interval on the persistent staging component runs from 0.475 to 0.865.
   Withdrawn and replaced by 0.318 to 0.865, the interval the paper's own Section 6.4 already
   carried.
4. That home-supervisor effects reduce the persistent bank component from 0.551 to 0.475.
   Withdrawn as a measured reduction. The difference is 0.077 with a jackknife standard error of
   0.058 and p = 0.187, and the correct reading is that the reduction is not detectable at this
   sample size.
5. That the minimum detectable effect in the predictive test is about 5 per cent of the stage-3
   level. Withdrawn; the correct denominator is the evaluation sample's own mean and the figure
   is 7.2 per cent.
6. That the split-half construction contains no look-ahead. Withdrawn as a description of the
   code as it stood, and made true by the repair in item 5 above.

Nothing in the paper's direction is withdrawn. The persistent component survives the attack at
0.551 with F = 23.5 on 125 and 2,104 degrees of freedom, it validates out of time at 0.612 against
a null maximum of 0.324, and it remains an interval rather than a point.

## Where the fix pass found the review itself to be wrong

Four of the verifier's statements did not survive recomputation, and the record should show them.

1. The expected magnitude in the leakage correction is wrong. The verifier expected roughly 0.76
   for the variant that fits the first stage on the first half and applies it out of sample at the
   attacked specification. The estimator gives 0.623, and the alternative convention that leaves
   the second half in levels rather than removing its own reference-date means also gives 0.623,
   so the discrepancy is not an artefact of the demeaning convention. The direction the verifier
   identified is confirmed and the magnitude is not.
2. The corrected split-half figure at S4 is not a single number. The verifier requested both
   variants at S0, S3 and S4 without anticipating that at S4 they would straddle the published
   figure: per-half first stages give 0.586 with Spearman 0.618, and the out-of-sample variant
   gives 0.409 with Spearman 0.337 and p = 0.00042, because 29 supervisor dummies estimated on
   eleven quarters transfer poorly to the next eleven. Both lie far outside the null. The paper
   now reports both and states that no single figure should be quoted for that row.
3. Comparing S3 and S4 requires the standard error of the difference, not two marginal intervals.
   The verifier's brief asked for an interval on each estimate. The two are computed on the same
   rows and their sampling errors are strongly positively correlated: the jackknife standard error
   of the difference is 0.0581 against a naive independent-sample 0.1416. Treating them as
   independent would have understated the precision by a factor of 2.4. It would have reached the
   same conclusion, that the two are not distinguishable, but by the wrong reasoning.
4. The persistence correction has an absolute-versus-relative wrinkle the verifier did not flag.
   In absolute percentage points both of the stage-2 share's components are larger than the
   objective measures', 3.81 and 3.03 points against 1.57 and 2.32 for the non-performing ratio,
   because its mean is three times theirs. The reversal that retires the claim is a property of
   normalising by each measure's own mean, which is the normalisation the table already used. The
   claim is withdrawn on the table's own terms, and a reader who prefers absolute units would not
   see the reversal. That is now stated in Section 5.6 rather than suppressed.

One further point of location rather than substance. The randomisation null of 0.012 is correctly
described in the results file as a null for the style share; only the manuscript's abstract and
conclusion attached it to the split-half correlation. The defect was a manuscript defect and not a
pipeline defect, and it is recorded that way.

## Standing

Three referees judged the paper to require major revision and their principal objections concerned
exactly the claims the verifier refuted: the interval, the null, and the persistence comparison.
With those corrected we regard the paper as materially more honest than the version they read and
somewhat less bold. The headline is now an interval of 0.318 to 0.865 whose width is set by a
measured property of the data, the persistence result rests on the right null and on a first stage
that no longer looks ahead, the comparison against discretion-free measures is stated as a
rank-stability result rather than as a persistence result, and every rung of the ladder carries a
jackknife interval. One claim was withdrawn entirely and five were narrowed. The one figure the
correction moved in the paper's favour, the split-half correlation rising from 0.591 to 0.612, is
reported with the same prominence as the ones that moved against it.

We would welcome a further round. The full recomputation is deterministic at seed zero, runs end
to end in about 43 seconds, and is released as `code/06_redteam_fixes.py` with
`results/redteam_fixes.json`, so every correction in this document can be checked independently of
our description of it.
