# UK-M3 protocol v2 run, ANALYST record

Run 2026-08-06 against `attacks/ATTACK-REGISTER-V2.md`. Every attack was implemented
exactly as registered. For every attack both controls were built and run BEFORE the
attack's own result was read. No falsification condition was altered. New code lives in
`code/v2/`; per attack JSON in `attacks/out/`; the collected object in
`results/v2_results.json`.

## 0. Provenance and reproduction

The released pipeline was reused, not rebuilt. `code/v2/common.py` imports
`run_xai_temporal_gse` and repoints only its parquet source, because the scratchpad copy
the released script pointed at no longer exists; the canonical shared store holds the
identical 107 quarterly parts. `code/v2/reproduce.py` confirms exact reproduction before
any attack: pre-crisis n = 1,199,999 at 0.006011, crisis n = 800,001 at 0.033020, cutoff
202209, and for all three models the crisis recourse survival, the bootstrap mean and both
thresholds match `results/xai_temporal_gse.json` to 1e-9 (scorecard 0.513605 / 0.943027,
gbm 0.656250 / 0.836496, mlp 0.561538 / 0.827885).

## 1. Verdict table

| Attack | Claim | Control 1 (claim FALSE) | Control 2 (claim TRUE) | Admissible | Verdict |
|---|---|---|---|---|---|
| A1 calm placebo boundary | C1 crisis attribution | FAIL, returned SURVIVES | FAIL, returned WEAKENED | NO | INADMISSIBLE, C1 UNTESTED |
| A2 matched-threshold per model | C2 | pass, OVERTURNED | FAIL, returned OVERTURNED | NO | INADMISSIBLE, C2 UNTESTED |
| A3 sigma denominator | C1 sigma multiples | FAIL, max abs z 2.72 | FAIL, z 0.40 not >= 6 | NO | INADMISSIBLE, C1 UNTESTED |
| A4 rank-one reason rate | C3 | pass | pass, 0.140 | YES | OVERTURNED |
| A5 matched-threshold direction | C6 | pass | pass | YES | WEAKENED |
| A6 top-driver flip | C4 | pass, persistence 0.000 | FAIL, persistence 0.000 | NO | INADMISSIBLE, C4 UNTESTED |
| A7 common applicant set | C5 | pass, OVERTURNED | pass, SURVIVES | YES | WEAKENED |
| A8 verbatim quotation | C7 | pass, not found | pass, found at anchor | YES | OVERTURNED |

## 2. A1, the calm placebo boundary. INADMISSIBLE.

Candidate space derived programmatically from `orig_year` on the pre_gfc parts: vintages
1999 to 2004, first crisis vintage 2005, giving ten (cutpoint, window) boundaries, printed
in `attacks/out/a1.json`. Both controls were run first and both failed, so the ten
boundaries were not run and no placebo result is reported.

CONTROL 1, claim FALSE. A pseudo-crisis retrain block was drawn from pre-crisis rows
outside the training and evaluation slices and reweighted by oversampling 36-month
defaulters until its rate equalled the published crisis rate: n = 100,000, rate 0.033020,
difference from target 0.0000 percentage points. The registered requirement was
D >= 0.215 for the scorecard. Observed drops were scorecard minus 0.057, gbm minus 0.016,
mlp minus 0.061. The attack returned SURVIVES on a case the register defines as
claim-false, so it is not shown capable of firing on a base-rate confound.

CONTROL 2, claim TRUE. The retrain block was replaced by a bootstrap resample of the
pre-crisis training rows, so the drop should be near zero. Observed: scorecard plus 0.1165
against a SURVIVES ceiling of 0.107, gbm minus 0.047, mlp minus 0.103. The scorecard
returned WEAKENED where SURVIVES was required.

The control-2 number is a finding in its own right, because it is a property of the paper's
own null rather than of this attack: a single further bootstrap draw, constructed exactly
as the released `bootstrap_zoos` constructs them, moved scorecard recourse survival to
0.8265 against a published eight-draw bootstrap mean of 0.9430 with a published standard
deviation of 0.0236. That is 4.9 published standard deviations from the mean of the
distribution it was drawn from, and 27 per cent of the entire published crisis drop of
0.429. A3's sixty-four-draw run corroborates it: the released eight draws span 0.905 to
0.976 with a standard deviation of 0.0236, while sixty-four draws of the same construction
span 0.847 to 0.990 with a standard deviation of 0.0348, forty-seven per cent larger.

The register also directs that control 1's number be reported whatever verdict A1 returns,
as the base-rate versus regime decomposition the paper does not have. It is: matching the
crisis 36-month default rate on calm rows produces no recourse collapse at all (scorecard
minus 0.057), so the base-rate jump alone accounts for none of the published 0.429.

## 3. A2, the matched-threshold verdict per model. INADMISSIBLE.

Per-bootstrap matched survivals were retained at the pre-registered B = 10, with matched
standard deviations, z, exact Clopper-Pearson intervals on the matched crisis survival, and
the exceedance rank.

CONTROL 1, claim FALSE, passed: with the crisis model replaced by the pre-crisis model
re-thresholded under the identical matching rule, z was minus 2.33, minus 1.84 and
minus 3.56, so the attack returned OVERTURNED as required.

CONTROL 2, claim TRUE, FAILED. Each model class was refitted on the pre-crisis rows with
`credit_score` rank-reversed and re-thresholded under the identical matching rule.
Required: z >= 2.0 for all three. Observed: scorecard 8.65, gbm 0.80, mlp minus 0.15, so
the attack returned OVERTURNED where SURVIVES was required.

The control construction is not inert, which is the point.
`attacks/out/a2_ctrl_diag.json` records that the reversal is exact (Spearman minus 1.0000
on the column, identical sorted values) and that the refitted models are massively
reordered: area under the curve falls from 0.874 to 0.386 (scorecard), 0.865 to 0.585
(gbm) and 0.869 to 0.495 (mlp); the Spearman correlation between base and reversed scores
on the evaluation pool is 0.012, 0.160 and minus 0.088; the declined-set Jaccard overlap is
0.15, 0.19 and 0.13. The matched-threshold recourse statistic therefore cannot detect a
near-total reversal of the risk ordering for two of the three models. C2 is UNTESTED.

## 4. A3, the sigma denominator. INADMISSIBLE.

B grid derived as the released B0 = 8 doubled, plus the pre-registered value: 8, 10, 16,
32, 64. Per-bootstrap survivals retained throughout.

CONTROL 1, claim FALSE, FAILED. Leave-one-draw-out, each held-out draw treated as the
regime value: required max abs z below 2.0 for the scorecard. Observed 2.72 at B = 64 and
2.19 at the released B = 8 (gbm 4.29 and 4.27, mlp 2.51 and 3.05). The statistic declares
an ordinary draw from the bootstrap's own distribution to be beyond estimation variance.

CONTROL 2, claim TRUE, FAILED. The regime model was replaced by the same class fitted on
pre-crisis rows with the label vector permuted, so it carries no signal at all. Required
z >= 6.0 for the scorecard. Observed z = 0.40 (survival 0.9219), gbm 0.93, mlp 0.94. The
raw recourse-survival statistic cannot separate a signal-free model from the bootstrap
baseline, because the threshold is re-estimated as the 0.75 quantile of that model's own
training scores, so a near-constant score vector still approves roughly the same share of
near-median counterfactual profiles.

C1's sigma multiples are UNTESTED. For the record, and reported as measurement rather than
as an adjudicated attack result, the B grid moves them: scorecard z 18.19, 14.88, 14.30,
15.21, 12.14 across B = 8, 10, 16, 32, 64; gbm 1.96, 2.22, 2.73, 2.78, 3.37; mlp 5.91,
4.91, 5.70, 5.53, 5.44. The 95 per cent interval on the standard deviation at B = 64 spans
a factor of 1.34 to 1.63 by resampling and 1.42 by chi square for every model.

## 5. A4, the rank-one reason change rate. ADMISSIBLE. OVERTURNED.

Grid enumerated programmatically as models from the released zoo constructor by methods
from the explainer registry by k from the released constants: 18 cells, printed in the
output. Rank-1 change is k-invariant by definition, so the k axis is reported but inert.
Applicant set as in Finding 2, 150 declined applicants, B = 8 as released.

CONTROL 1, claim FALSE, passed: with the crisis model replaced by the pre-crisis model the
net rate is minus 0.118, minus 0.093 and minus 0.053, outside [0.10, 0.19].
CONTROL 2, claim TRUE, passed: a paired matrix with rank-1 and rank-2 swapped for 21 of
150 applicants returns exactly 0.1400 under all three methods, inside 0.143 plus or minus
0.02.

Scorecard net rank-one change rate: SHAP 0.4092, gradient 0.4200, occlusion 0.4542. Least
favourable cell of the enumerated grid: occlusion, 0.4542. The registered interval is
[0.10, 0.19]; all three methods fall outside it, so C3 is OVERTURNED. The raw regime rank-1
change fractions are 0.527, 0.513 and 0.507, against bootstrap fractions of 0.118, 0.093
and 0.053.

The claim is wrong in the direction of understatement. "Roughly one in seven" should be
roughly one in two: about half of declined applicants receive a different principal reason
under the crisis retrain, and about 41 to 45 percentage points of that is beyond what a
refit alone moves. The defect is the conversion itself, exactly as the register predicted:
a drop in the mean top-three set overlap is not a per-applicant rank-1 change rate, and the
asserted quantity had never been computed.

## 6. A5, the matched-threshold direction check. ADMISSIBLE. WEAKENED.

CONTROL 1, claim FALSE, passed: recomputing the quantile with the reject-rate argument
inverted flags a mismatch far above the 0.002 tolerance for all three models
(0.0044, 0.0031, 0.0031 against published matched thresholds of 0.0587, 0.0477, 0.0619).
CONTROL 2, claim TRUE, passed: the pre-crisis model's own quantile at 1 minus r_pre
reproduces the published tau_pre by a different code path to within 1e-9 for all three
(0.006006, 0.005196, 0.005538).

The matched thresholds reproduce exactly, to 0.00e+00, for all three models, and the sign
of matched minus raw agrees with the published sign in every case, so the anomaly the
register flagged is not an error: the matched threshold is legitimately higher than the raw
one because the crisis-fitted model scores the pre-crisis pool high on
`original_interest_rate`, which the crisis vintages price differently.

What fails is the prose. The Jaccard overlap between the set the pre-crisis model declines
at tau_pre and the set the crisis model declines at the matched threshold, on the same
pool, is 0.5683 (scorecard), 0.4896 (gbm) and 0.4643 (mlp), against a registered bar of
0.90. "Even when the crisis-retrained scorecard is forced to decline the same applicants as
the calm-era scorecard" (Section 5.3 and RESULTS.md) is false as written: matching a reject
rate matches a rate, not a set, and the two declined sets share barely half their members.
C6's numbers stand; C6's sentence must be corrected.

## 7. A6, the top-driver flip under permutation noise. INADMISSIBLE.

R derived programmatically as max(30, 10 x n_repeats) with n_repeats = 10 read from the
released `permutation_importance_global` signature, giving R = 100 independent permutation
seeds per fitted model, 1000 importance runs in all. The flip detector is the pair's modal
rank-1 transition, so that identical code runs the attack and both controls.

CONTROL 1, claim FALSE, passed: the pre-crisis model against a bootstrap retrain of itself
has modal rank-1 credit score on both sides, so no flip is detected and persistence is
0.000 for the scorecard and the neural network, returning OVERTURNED as required.

CONTROL 2, claim TRUE, FAILED. With `credit_score` replaced by independent noise in
training, the noise model's modal rank-1 feature is still credit score, so no flip is
detected and persistence is 0.000 where at least 0.95 was required. The construction's own
stated precondition, "credit_score cannot be rank one", does not hold as implemented,
because standard-normal noise also changes the column's scale: the scaler is refit on a
mean-zero unit-variance column and real credit scores of 600 to 800 then enter prediction
at roughly 600 to 800 standardised units, so permuting that feature destroys the model and
it takes rank one by scale artefact.

That is an implementation ambiguity in the registered control, so it was re-run once as a
labelled diagnostic with scale-matched independent noise, a random permutation of the
column, which destroys the dependence and preserves the marginal. The precondition then
holds for both models (rank 1 becomes origination interest rate for the scorecard and
original unpaid balance for the neural network), and the persistence is 0.920 and 1.000.
The registered SURVIVES bar is at least 0.95 for both, so the diagnostic also fails.
Control 2 therefore fails under both readings and the verdict does not turn on the
judgement call. C4 is UNTESTED. See `attacks/out/a6_ctrl_diag.json`.

For the record, and not as an adjudicated result: the attack's own statistic is a
persistence of 1.000 over 100 seeds for the specific transition credit score to
origination interest rate for both the scorecard and the neural network, with the
gradient-boosted tree not flipping, which reproduces the published "two of three models".
Had the attack been admissible it would have returned SURVIVES.

## 8. A7, cross-model ordering on a common applicant set. ADMISSIBLE. WEAKENED.

The common set was derived programmatically, not sampled: 22,389 applicants in the
evaluation pool are declined by all three pre-crisis models, and 9,931 of those also have a
valid bounded counterfactual under all three. Both threshold rules were run at the
pre-registered B = 10.

CONTROL 1, claim FALSE, passed: replacing gbm and mlp with two further scorecards fitted on
bootstrap resamples of the same pre-crisis rows gives G = minus 0.0028 raw and minus 0.0071
matched, returning OVERTURNED as required.
CONTROL 2, claim TRUE, passed: replacing the other two crisis models with their own
pre-crisis models gives G = plus 0.5417 raw and plus 0.4003 matched, returning SURVIVES.

On the common set the drops are scorecard 0.4127, gbm 0.2036, mlp 0.3533 under the raw
rule, and scorecard 0.2670, gbm 0.1420, mlp 0.2257 under the matched rule. The scorecard is
still worst under both rules, so the ordering in C5 holds, but the registered materiality
bar is G >= 0.05 under both rules and the matched gap is G = 0.0413. Verdict WEAKENED: the
scorecard is worst, but on a like-for-like population and a matched operating point its
margin over the neural network is four percentage points, not the impression the phrase
"the collapse is worst" carries beside a 0.429 headline.

## 9. A8, verbatim regulatory quotation. ADMISSIBLE. OVERTURNED.

Twenty-one quoted-and-cited clauses were extracted from the manuscript by regular
expression, not by hand. Both source PDFs were fetched live (EBA 1,346,763 bytes, ECB
3,017,629 bytes) and parsed with PyMuPDF. CONTROL 1, claim FALSE, passed: "adequately
explainable" is not found in the July 2025 ECB Guide. CONTROL 2, claim TRUE, passed:
"plausible and intuitive" is found with the nearest preceding paragraph marker 62 as cited.

Two of the twenty-one clauses are not present verbatim, both being the ECB section 9.3
paragraph 43(a) stability sentence, so the registered condition fires and the verdict is
OVERTURNED. The cause matters for the remedy: the Guide reads "hyperparameters selected41
and the randomness", carrying an inline footnote marker inside the quoted span. With
footnote markers stripped all twenty-one clauses are present verbatim and the diagnostic
verdict falls to WEAKENED. This is a quotation-hygiene defect, not a fabrication.

The substantive finding is the anchor. Zero clauses sit outside their cited paragraph,
section or annex, the anchor the register names and the manuscript calls primary. But
twelve of twenty-one carry a page position that does not match: every ECB clause is found
one PDF page later than cited (para 43(a) on 20 not 19, paras 61 and 62 on 24 not 23, para
64 on 25 not 24, para 41 on 19 not 18). The offset is systematic, and
`manuscript/response-to-reviewers.md` already records that the printed-page reconciliation
was never completed. Every EBA page anchor is correct.

## 10. Claim-level status after this run

| Claim | Where it lives | Status |
|---|---|---|
| C1 crisis attribution and sigma multiples | abstract, highlights, 5.3, 7.2, 8 | UNTESTED (A1 and A3 both inadmissible) |
| C2 matched-threshold pooled survival | abstract closing, 5.3, 7.2, 8 | UNTESTED (A2 inadmissible) |
| C3 one in seven principal reasons | 5.4 | OVERTURNED |
| C4 top global driver flip | highlight 4, 5.5, 8 | UNTESTED (A6 inadmissible) |
| C5 collapse worst for the scorecard | 5.3, highlight 4 | WEAKENED |
| C6 matched thresholds and "same applicants" | 5.3, table 2b, RESULTS.md | WEAKENED, numbers stand, prose false |
| C7 verbatim page-anchored mapping | abstract, section 3, table 1 | OVERTURNED on the registered test |
| U1 "axis least covered" superlative | abstract, highlights, 1, 2.5, 7.2, 8 | UNTESTABLE, register part 3 |
| U2 bootstrap isolates estimation variance | 5.2 | UNTESTABLE-AS-TRIVIAL, register part 3 |

## 11. Withdrawal sweep

Run repository-wide by `code/v2/withdrawal_sweep.py` over MANUSCRIPT.md, RESULTS.md,
DRAFT-STATUS.md, response-to-reviewers.md, cover-letter.md, battery_spec.md,
BUILD-STATUS.md, README.md, the figure scripts, SPEC.md and the extracted text of
UKM3.docx. Surviving instances of the distinctive numbers and phrases of every claim this
run overturned or left untested: C1 sigma multiples 68 in 7 files; C1's two competing raw
drops 41 in 4; C2 pooled matched range 39 in 3; C3 "one in seven" 8 in MANUSCRIPT.md and
UKM3.docx; C6 "forced to decline the same applicants" 4 in the same two; C7
"verbatim, page-anchored" and the mis-quoted stability clause 19 in battery_spec.md,
MANUSCRIPT.md and UKM3.docx; U1 superlative 19 in MANUSCRIPT.md, UKM3.docx and
response-to-reviewers.md. Full counts in `attacks/out/withdrawal_sweep.json`. Nothing was
edited; adjudication and correction are separate roles.

## 12. Deviations from the register

1. Data source repointed. The released scripts read the parquet parts from a scratchpad
   path that no longer exists. `code/v2/common.py` repoints `T.LOCAL` to
   `_shared-credit-data/data/processed/freddie_sample_parts`, the canonical copy of the
   same 107 parts, and nothing else. Exact reproduction of every published number is
   asserted first in `code/v2/reproduce.py`.
2. A3's B grid stops at 64. The register says "doubled repeatedly up to the compute
   budget". The grid run is 8, 10, 16, 32, 64; sixty-four bootstrap refits per model was
   the budget available on a loaded machine.
3. A3's controls are adjudicated at the largest B, which is where the register puts the
   attack's own falsification condition. Both controls are also reported at the released
   B = 8, where control 1 also fails (2.19).
4. A6's controls were run for the two models the falsification condition names, the
   scorecard and the neural network; the attack statistic is computed for all three. Its
   flip detector is the pair's modal rank-1 transition, so that identical code runs the
   attack and both controls, with the literal published transition reported beside it.
   Control 2 was run once more as a labelled diagnostic with scale-matched noise, because
   the literal standard-normal implementation defeats the control's own stated
   precondition; both readings fail, so the registered verdict stands unchanged and no
   control was tuned to a passing result.
5. A8's off-anchor test uses the paragraph, section or annex anchor, as registered. Page
   positions are reported separately because Section 3 of the manuscript declares them a
   secondary aid. A footnote-marker-stripped diagnostic is reported beside the registered
   verbatim test; it does not change the registered verdict.
7. A7 uses the full derived intersection rather than a 400-applicant subsample, because the
   register specifies the common set as an intersection and specifies no cap, and because
   the released per-model 400-applicant samples are drawn from different declined sets and
   would not intersect meaningfully.
