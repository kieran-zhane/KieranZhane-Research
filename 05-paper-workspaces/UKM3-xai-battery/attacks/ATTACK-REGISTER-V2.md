# UK-M3 attack register, protocol v2

Registered 2026-08-06 by the ADVERSARY. Append only. Later amendments are appended with
reasons and never overwrite a registered falsification condition.

Role separation: this register was written by an agent that read only MANUSCRIPT.md,
SPEC.md, RESULTS.md, code/battery_spec.md, code/BUILD-STATUS.md (grep only),
manuscript/DRAFT-STATUS.md, manuscript/response-to-reviewers.md, and the shared data
manifests (parquet schema, vintage and regime summary CSVs). It did not open
code/run_xai_temporal_gse.py, code/run_xai_referee.py, code/battery.py, code/models.py,
code/explainers.py, results/xai_temporal_gse.json, results/xai_referee.json, or
code/battery_report.json.

House rules for every attack below: public data only, Python only, shared venv at
`_shared-credit-data/.venv/bin/python`, SEED=0, deterministic, no pip installs, real
computed numbers only. Every script must print the winning (least favourable) cut beside
every reported number, and must enumerate its candidate space programmatically from the
dimensions the pipeline actually varies, discovered by inspecting the released code and
config, never by writing the candidates out by hand.

---

## Part 1. Audit of the attacks this paper already carries

UK-M3 carries no file called an attack register. Its adversarial apparatus consists of
six devices presented in the manuscript and in `code/battery_spec.md` as controls,
baselines or checks. Each is audited below for the only property that matters: was it
CAPABLE of returning a result that contradicted the claim it was said to test.

### P1. The monotone positive control (T3), `gbm_monotone` scores 1.000 / 1.000
VERDICT: CANNOT FAIL. Algebraic identity.
`model_response_monotonicity` is defined (Section 4.4) as the fraction of risk increasing
perturbations under which the estimated default probability does not fall. An
xgboost model fitted with `monotone_constraints` is guaranteed by the training
constraint to be non decreasing in every constrained feature, so that fraction is
1.000 for any data, any seed, any label vector, and any correct or incorrect choice of
priored feature set. The manuscript concedes the point in its own words at Section 4.4,
"scores one on both sub-metrics by construction", and then reports the same 1.000 at
Section 6.4 as "the built-in positive control confirming that the test detects enforced
monotonicity". Run on permuted labels it still returns 1.000. It is the exact wave-3
signature of an algebraic identity presented as a control. It is additionally irrelevant
to the abstract's claim: the monotone model is not in the Freddie zoo at all (Section
5.2), so this control fires on a dataset and a model class that carry none of the
headline.

### P2. The linear identity check (Section 6.2), SHAP against gradient on the scorecard
VERDICT: CANNOT MEANINGFULLY FAIL. Near algebraic identity.
For a logistic scorecard the linear SHAP value is the coefficient times the centred
feature and the released gradient method is the coefficient times the standardised
feature. On standardised inputs the two vectors differ by a per feature additive constant
that is approximately zero, so high rank overlap and sign agreement of 1.00 follow from
the model class rather than from the pipeline being correct. The check returns
approximately the same triple on permuted labels, on a corrupted rejected population, and
on a wrong feature matrix, because both quantities are read off the same coefficient
vector. It exercises two of three attribution methods on one of four model classes and
touches no part of the recourse machinery, the retrain machinery, or the Freddie arm.
Section 6.6 nonetheless cites it as one of the two things establishing "that the battery
is implemented correctly".

### P3. The within pre-crisis bootstrap retrain baseline (the isolation null)
VERDICT: GENUINE IN STRUCTURE, MIS-SPECIFIED FOR THE ESTIMAND, AND UNCONTROLLED.
This one could have returned a contradicting number: had bootstrap survival come out near
0.51 the regime drop would have been near zero and Finding 1 would have fallen. That is
real and it is to the paper's credit. Three defects remain. First, it is a null for the
wrong quantity. The bootstrap resamples the same pre-crisis rows, so it holds both the
operating point and the origination mix fixed, while the regime arm moves both; the paper
concedes this for the operating point at Section 5.3 and for the mix at Section 5.7 and
then still reports sigma multiples against this null in the abstract. Second, no case was
ever constructed in which the claim is false and the machinery shown to return a null
verdict, so the null has no positive control in the v2 sense. Third, the denominator is an
SD estimated from eight draws, and the paper's own B equal to ten re-run of a different
arm moved bootstrap means by up to 0.061 (gbm global Kendall 0.817 to 0.756), which is
direct evidence that eight draw bootstrap statistics on this pipeline are not stable
enough to carry an "about eighteen standard deviations" claim.

### P4. The threshold neutralised recourse re-check (Table 2b, referee addendum)
VERDICT: GENUINE ATTACK, ADJUDICATED WITHOUT A THRESHOLD, AND ITS VERDICT IS POOLED.
Structurally this is the paper's one real attack: it could have returned matched drops
near zero and it damaged the result, removing 33 to 44 per cent of the raw collapse. It
is admissible as an attack. Its adjudication is not. No falsification condition was set
before it was run, no dispersion statistic is reported for any matched drop, and the
verdict "so the regime effect survives" is a narrative judgement made after seeing
0.125 to 0.253. The paper's own decisiveness bar, used everywhere else, is two bootstrap
standard deviations. On the only dispersion the paper publishes for recourse, the raw
bootstrap SDs of 0.024, 0.092 and 0.045, the matched drops correspond to about 10.5,
1.4 and 3.1. The gradient boosted tree's matched effect therefore sits below the paper's
own suggestive boundary, yet the abstract's closing sentence carries all three models
inside one pooled range, "leaves a threshold-independent collapse of 0.125 to 0.253, so
the regime effect survives". The red team's instruction that the borderline case be
stated separately rather than pooled has been re-committed one level down, inside the fix
for it. This is the same failure mode the wave-3 finding records for UK-35.

### P5. The B equal to ten global Kendall re-run (Table 4b)
VERDICT: GENUINE, AND IT PARTLY FAILED, WHICH IS THE PROOF IT COULD.
It downgraded the neural network's global ranking effect to suggestive at z equal to 1.9.
An attack that changed a conclusion is by definition capable of failing. Admissible. Two
observations for the record. It re-runs only the global ranking arm; the recourse sigma
multiples that the abstract actually carries were never re-run at the pre-registered B.
And its own output undermines P3: adding two draws moved two of three bootstrap means by
0.048 and 0.061.

### P6. The determinism check (RESULTS.md, "recomputed here reproduce the published values
exactly") and the AUC to recourse ratio "tell" (Section 5.3)
VERDICT: NEITHER IS AN ATTACK.
Re-running the same deterministic pipeline at the same seed and recovering the same
numbers is an identity; it certifies provenance, not correctness, and cannot contradict
any claim. The "seven times larger" comparison sets an area under the curve difference of
0.059 against a proportion difference of 0.429; the two have no common scale, no
threshold is defined on the ratio, and no value of it could have been reported as
inconsistent with the narrative. Neither is presented as a formal attack, so neither is
charged as a failure, but neither may be counted as adversarial support.

### Audit summary
Devices audited: six. Structurally incapable of contradicting the claim they are said to
test: two (P1, P2), both presented in Section 6.6 as jointly establishing correct
implementation of the battery. Genuine but mis-specified and uncontrolled: one (P3).
Genuine and admissible as attacks: two (P4, P5), of which one (P4) was adjudicated by
narrative rather than against a pre-set number and had its verdict pooled across the
model the earlier red team required to be stated separately. Not attacks: two (P6).

The largest gap is not any single device. It is that no device anywhere in this paper
tests whether the CRISIS is doing the work. The only null is a bootstrap that resamples
the same rows, which by construction cannot see vintage composition drift, and vintage
composition drift is present at ANY time block retrain. The shared manifest shows the
"calm" pre-crisis block is not flat: ever default rises from 1.85 per cent for the 1999
vintage to 5.07 per cent for the 2004 vintage, a 2.7 fold rise entirely inside the block
the paper calls calm, against the 5.5 fold rise it attributes to the crisis. A retrain
across a purely within-calm vintage boundary has never been run. Attack A1 runs it.

---

## Part 2. Registered attacks

Claim identifiers used below:

- C1 (ABSTRACT, HEADLINE). "Against a within-pre-crisis bootstrap baseline isolating
  estimation variance, the crisis retrain invalidates more recourse than refit noise:
  scorecard recourse survival falls from 0.943 to 0.514, decisive for the scorecard
  (about eighteen bootstrap standard deviations) and the neural network (about six) but
  only suggestive for the gradient-boosted tree (about two)."
- C2 (ABSTRACT, CLOSING). "Matching reject rates to neutralise the operating-point shift
  removes 33 to 44 per cent of the raw drop yet leaves a threshold-independent collapse
  of 0.125 to 0.253, so the regime effect survives."
- C3 (Section 5.4, the paper's most quotable per applicant sentence). "roughly one in
  seven declined applicants receives a different principal reason purely because the
  model was refit on a different macro-regime."
- C4 (Highlight 4, Section 5.5, Conclusion). "flips the top global driver from credit
  score to origination interest rate for two of three models."
- C5 (Section 5.3, Highlight 4). "For the interpretable scorecard the collapse is worst."
- C6 (Section 5.3, RESULTS.md). "Even when the crisis-retrained scorecard is forced to
  decline the same applicants as the calm-era scorecard ..." and the Table 2b matched
  threshold values 0.0587, 0.0477, 0.0619.
- C7 (Abstract, Section 3). "each mapped to a verbatim, page-anchored sentence of the two
  documents."

---

### A1. The calm placebo boundary. Is the crisis doing the work, or is any time block
retrain enough?

TARGET CLAIM: C1.

CONFOUND. The regime arm changes three things at once: the macro environment, the
origination mix, and the vintage window. The only null in the paper resamples the same
pre-crisis rows, so it holds all three fixed and can register none of them. A drop of the
observed size might be produced by ANY retrain onto a later, different set of vintages,
crisis or not. The manifest already shows a 2.7 fold within-block rise in ever default
across 1999 to 2004, so the calm block is not flat and this confound is live rather than
hypothetical.

EXACT COMPUTATION. Run the released regime pipeline unchanged in every respect except the
two vintage blocks. Reuse the same 36 month label, the same ten origination features, the
same pre-crisis imputation medians policy, the same zoo, the same reject rate r equal to
0.25 with tau taken as the (1 minus r) quantile of each model's own training scores, the
same 400 rejected applicants selection rule, the same bounded recourse action set, the
same B, and the same seed. Candidate space is DERIVED, not listed: read the distinct
`orig_year` values carrying `regime == 'pre_gfc'` from
`_shared-credit-data/data/processed/freddie_sample_parts/*.parquet`, sort them, and
enumerate the full cross product of (cutpoint c, retrain window length w) such that the
train block is the years strictly below c with at least two years and the retrain block is
the w years from c with at least one year and no year at or beyond the first crisis
vintage. Sample sizes per block are held at the released values. For each enumerated calm
boundary and each model m compute the raw recourse drop
D_placebo(m, c, w) = bootstrap survival minus placebo retrain survival,
using the identical bootstrap baseline construction. Report
D_placebo_max(m) = max over (c, w), and print the winning (c, w) beside it.

FALSIFICATION CONDITION, AS A NUMBER. Let D_crisis be the published raw regime drops:
scorecard 0.429, gradient boosted tree 0.180, neural network 0.266. For each model m:
- OVERTURNED if D_placebo_max(m) >= 0.50 * D_crisis(m).
- WEAKENED if 0.25 * D_crisis(m) <= D_placebo_max(m) < 0.50 * D_crisis(m).
- SURVIVES if D_placebo_max(m) < 0.25 * D_crisis(m).
The claim C1 as written is OVERTURNED overall if either the scorecard or the neural
network returns OVERTURNED, because C1's decisiveness rests on those two.

CONTROL 1, CLAIM FALSE, MUST RETURN OVERTURNED. Build a pseudo-crisis block that carries
the crisis base rate but no crisis. Draw the retrain block entirely from pre-crisis
vintages and reweight it by oversampling pre-crisis 36 month defaulters until its 36 month
default rate equals the published crisis rate of 3.302 per cent to within 0.05 percentage
points. There is no macro regime change and no crisis loan mix in this block, only the
base rate jump, so the claim "the collapse is a crisis regime effect" is FALSE by
construction. Run A1 unchanged on it. The attack must return OVERTURNED, that is
D_placebo_max(scorecard) >= 0.215. If it does not, A1 is inadmissible and C1 is recorded
as untested.

CONTROL 2, CLAIM TRUE, MUST RETURN SURVIVES. Replace the retrain block with a bootstrap
resample of the pre-crisis training rows themselves, so that there is no boundary of any
kind and the claim "the crisis boundary, not any retrain, drives the collapse" is TRUE by
construction. Run A1 unchanged. The attack must return SURVIVES, that is
D_placebo_max(m) < 0.25 * D_crisis(m) for all three models.

NOTE FOR THE ANALYST. Control 1 is not only a control. Its number is the base rate versus
regime decomposition the paper does not have, and it must be reported in the paper
whatever verdict A1 returns.

---

### A2. The matched threshold verdict, adjudicated per model against the paper's own bar

TARGET CLAIM: C2.

CONFOUND. C2 pools three models into one range and declares survival with no dispersion
statistic attached to any of them. The paper's decisiveness bar everywhere else is two
bootstrap standard deviations. On the only recourse dispersion the paper publishes, the
matched drops correspond to roughly 10.5, 1.4 and 3.1 standard deviations, so the pooled
verdict may be carrying a model that fails the paper's own test. Registered before
computation: the expectation is that the gradient boosted tree fails, but the matched
bootstrap SD is unknown and may be smaller than the raw one, which is why this is a real
test and not a foregone conclusion.

EXACT COMPUTATION. In the referee harness, retain every per bootstrap MATCHED recourse
survival value at the pre-registered B equal to ten. For each model m compute the matched
bootstrap mean, the matched bootstrap SD s_matched(m), the matched drop
Dm(m) = matched bootstrap mean minus matched crisis survival, and
z_matched(m) = Dm(m) / s_matched(m). Also compute, for each m, the exact one sided Clopper
Pearson lower bound on the matched crisis survival using the per model valid
counterfactual count (approximately 294, 224 and 260, to be read from the run and not
assumed), and the empirical exceedance rank of the matched crisis value among the ten
matched bootstrap draws. The model list is read from the released zoo constructor rather
than written out.

FALSIFICATION CONDITION, AS A NUMBER.
- OVERTURNED if z_matched(m) < 2.0 for any of the three models, because C2 as written
  asserts survival for all three inside one pooled range.
- WEAKENED if all three have z_matched >= 2.0 but the lowest is below 3.0, or if the
  Clopper Pearson lower bound on the matched drop for any model includes zero.
- SURVIVES only if z_matched(m) >= 2.0 for all three models and no Clopper Pearson
  interval on a matched drop includes zero.

CONTROL 1, CLAIM FALSE, MUST RETURN OVERTURNED. Replace the crisis retrained model with a
copy of the pre-crisis model, re-thresholded by the identical matching rule to the same
reject rate on the same common evaluation pool. The matched drop is then zero by
construction and the claim is FALSE. The attack must return OVERTURNED, that is
z_matched < 2.0 for at least one and in fact all models.

CONTROL 2, CLAIM TRUE, MUST RETURN SURVIVES. For each model class, build a synthetic
crisis model by refitting the SAME model class on the pre-crisis training rows with the
`credit_score` column replaced by its rank reversed values, then apply the identical
matching rule. This injects a large, genuine, threshold independent risk reordering with
no base rate change, so the claim is TRUE by construction. The attack must return
SURVIVES, that is z_matched(m) >= 2.0 for all three models.

---

### A3. The sigma denominator. Is "about eighteen" a property of the effect or of eight
bootstrap draws?

TARGET CLAIM: C1, specifically the three sigma multiples and the decisive versus
suggestive split.

CONFOUND. Every multiple in C1 is a single regime point divided by an SD estimated from
eight draws. The relative standard error of an SD from eight draws is about 27 per cent
before any pipeline instability is counted, and the paper's own B equal to ten re-run of
the global ranking arm moved bootstrap MEANS by up to 0.061, which is far larger than
sampling theory alone would predict for two extra draws. If the denominator is unstable
the entire decisive versus suggestive taxonomy is unstable. A second, separable
inconsistency to be resolved by the same run: the paper prints two different raw drops for
the same quantity, 0.429, 0.180 and 0.266 against the eight draw baseline in Table 2, and
0.420, 0.187 and 0.254 against the ten draw baseline in Table 2b, and the abstract quotes
the eight draw baseline 0.943 rather than the pre-registered ten draw value 0.934.

EXACT COMPUTATION. Re-run the recourse bootstrap arm retaining every per bootstrap
survival value, at a B grid derived programmatically as the released B doubled repeatedly
up to the compute budget, that is B in {B0, 2*B0, 4*B0, ...} with B0 read from the released
config, plus the pre-registered value. For each model and each B report the bootstrap mean,
the bootstrap SD, the drop, and z. Report a 95 per cent interval on the SD itself at the
largest B, both by the chi square approximation and by resampling the retained draws.
Print the least favourable B beside every reported z.

FALSIFICATION CONDITION, AS A NUMBER. At the largest B run:
- OVERTURNED if z(scorecard) < 6.0, or if z(neural network) < 2.0, or if
  z(gradient boosted tree) >= 2.0. Any of these makes the abstract's wording wrong as
  written.
- WEAKENED if all three qualitative labels hold but the scorecard z moves by more than
  50 per cent relative to the published 17.9, or if the 95 per cent interval on any
  model's SD spans a factor of two or more.
- SURVIVES if all three qualitative labels hold, the scorecard z stays above 6.0, and no
  SD interval spans a factor of two.

CONTROL 1, CLAIM FALSE, MUST RETURN OVERTURNED. Leave one bootstrap draw out and treat it
as the regime value, computing z against the mean and SD of the remaining draws; repeat
for every draw. The claim "this value lies beyond estimation variance" is FALSE by
construction for every one of them. The attack must return OVERTURNED, that is the maximum
|z| over held out draws is below 2.0 for the scorecard.

CONTROL 2, CLAIM TRUE, MUST RETURN SURVIVES. Replace the regime model with a model of the
same class fitted on the pre-crisis rows with the label vector permuted, so it carries no
signal and its recourse survival is far outside estimation variance by construction. The
attack must return SURVIVES, that is z >= 6.0 for the scorecard.

---

### A4. "One in seven applicants receives a different principal reason"

TARGET CLAIM: C3.

CONFOUND. C3 converts a drop in the MEAN top-three set overlap, 0.852 to 0.722, into a per
applicant rate at which the PRINCIPAL, that is rank one, reason changes. These are
different statistics on different supports. A mean overlap at three of 0.722 means on
average 2.17 of three slots are shared and says nothing about rank one, and a drop of 0.13
in a fraction of three slots is not a probability that an applicant's leading reason
changed. The quantity C3 asserts has never been computed.

EXACT COMPUTATION. On the same declined applicant set used by Finding 2, for each model
and each attribution method compute f_regime, the fraction of applicants whose rank one
attributed feature under the crisis model differs from that under the pre-crisis model,
and f_boot, the mean over the B bootstrap retrains of the same fraction. The net rate is
f_regime minus f_boot. The (model, method, k) grid is enumerated programmatically as the
cross product of the model list read from the zoo constructor, the method list read from
the explainer registry, and the k list read from the pre-specified constants; it is not
written out. Print the least favourable cell beside every reported number.

FALSIFICATION CONDITION, AS A NUMBER. C3 is stated for the scorecard. Let R be the net
rank one change rate for the scorecard.
- OVERTURNED if R on the least favourable method in the enumerated grid lies outside
  [0.10, 0.19], that is if "roughly one in seven" is wrong by more than about a third in
  either direction.
- WEAKENED if R lies inside [0.10, 0.19] for at least one method but outside it for the
  least favourable method.
- SURVIVES if R lies inside [0.10, 0.19] for all three methods.

CONTROL 1, CLAIM FALSE, MUST RETURN OVERTURNED. Replace the crisis model with the
pre-crisis model itself. The rank one change rate is zero by construction and the net rate
is at or below zero, outside [0.10, 0.19]. The attack must return OVERTURNED.

CONTROL 2, CLAIM TRUE, MUST RETURN SURVIVES. Take the pre-crisis attribution matrix and
construct a paired matrix in which the rank one and rank two entries are swapped for a
randomly chosen 14.3 per cent of applicants under SEED=0, leaving all others untouched.
Feed the pair to the identical rank one change function. It must return 0.143 plus or minus
0.02, inside [0.10, 0.19]. The attack must return SURVIVES.

---

### A5. The matched threshold direction check

TARGET CLAIM: C6, and through it the whole of C2.

CONFOUND. The published matched crisis thresholds, 0.0587, 0.0477 and 0.0619, are all
HIGHER than the published raw crisis thresholds, 0.0395, 0.0407 and 0.0455. The raw
threshold is a 0.75 quantile of the crisis model's scores on the crisis training block; the
matched threshold is the (1 minus 0.252) quantile of the same model's scores on the
pre-crisis evaluation pool. Crisis vintages are riskier on exactly the features the model
uses, so the same quantile taken on the safer pre-crisis pool should sit LOWER, not
higher. If the matching is taken on the wrong side, or on the wrong pool, then the matched
survivals of 0.680, 0.719 and 0.673 and the matched drops of 0.253, 0.125 and 0.138 are
not the quantities the paper says they are. Separately, the accompanying prose in Section
5.3 and RESULTS.md, "forced to decline the same applicants as the calm-era scorecard", is
not what matching a reject RATE does and is self contradictory, since identical declined
sets would leave no reordering to measure.

EXACT COMPUTATION. Score the common held out pre-crisis evaluation pool with the crisis
retrained model. Compute r_pre as the pre-crisis model's own reject rate on that pool, and
q = quantile(crisis model scores on that pool, 1 minus r_pre). Compute separately
quantile(crisis model scores on the crisis training block, 0.75). Report both against the
published matched and raw thresholds for all three models. Report also the Jaccard overlap
between the set declined by the pre-crisis model at tau_pre and the set declined by the
crisis model at the matched threshold on the same pool.

FALSIFICATION CONDITION, AS A NUMBER.
- OVERTURNED if |q minus the published matched threshold| > 0.002 for any model, or if
  sign(matched threshold minus raw threshold) computed here differs from the published
  sign for any model.
- WEAKENED if all three reproduce within 0.002 but the declined set Jaccard overlap is
  below 0.90, which would falsify the "same applicants" prose while leaving the numbers
  intact. The prose must then be corrected.
- SURVIVES if all three reproduce within 0.002, the signs agree, and the Jaccard overlap
  is at or above 0.90.

CONTROL 1, CLAIM FALSE, MUST RETURN OVERTURNED. Recompute q with the reject rate argument
inverted, using r_pre in place of 1 minus r_pre. The check must flag a mismatch greater
than 0.002 and return OVERTURNED, showing that the comparison is sensitive to precisely the
error it is looking for.

CONTROL 2, CLAIM TRUE, MUST RETURN SURVIVES. Compute the same quantile for the PRE-CRISIS
model on the pre-crisis evaluation pool at 1 minus r_pre. By the definition of r_pre this
must equal the published tau_pre values 0.0060, 0.0052 and 0.0055 to within 0.0005,
reached by a different code path from the one that produced them. The check must return
SURVIVES.

---

### A6. The top driver flip under permutation noise

TARGET CLAIM: C4.

CONFOUND. The flip is read off a single permutation importance run for each of two fitted
models. Permutation importance carries Monte Carlo variance, and the margin between rank
one and rank two is nowhere reported. If that margin is inside the permutation noise band
the flip is a coin toss, and the paper concedes at Section 5.5 that this is "a discrete
claim read off one retrain's ranking".

EXACT COMPUTATION. Recompute global permutation importance for the pre-crisis and crisis
models with R independent permutation seeds, R derived programmatically as
max(30, 10 * n_repeats) with n_repeats read from the released call rather than assumed. For
each model and each seed record the rank one feature under both fitted models, and report
the fraction of seeds in which the specific transition credit_score to
original_interest_rate is observed. Report also the mean and SD of the importance gap
between rank one and rank two under each fitted model.

FALSIFICATION CONDITION, AS A NUMBER. For each of the two models the paper says flip, the
scorecard and the neural network:
- OVERTURNED if the flip is observed in fewer than 80 per cent of seeds for either.
- WEAKENED if between 80 and 95 per cent for either.
- SURVIVES if at least 95 per cent for both.

CONTROL 1, CLAIM FALSE, MUST RETURN OVERTURNED. Run the identical flip detection on the
pre-crisis model against a bootstrap retrain of the pre-crisis model, a pair between which
no genuine top driver change exists. The attack must return OVERTURNED, that is a flip
persistence below 80 per cent.

CONTROL 2, CLAIM TRUE, MUST RETURN SURVIVES. Build the second model of the pair by
refitting the same model class on pre-crisis rows with `credit_score` replaced by
independent noise, so that credit_score cannot be rank one and a different feature must
take it. The attack must return SURVIVES, that is a flip persistence of at least 95 per
cent.

---

### A7. "The collapse is worst for the interpretable scorecard", on a common applicant set

TARGET CLAIM: C5.

CONFOUND. The three per model drops are computed on three different populations. Recourse
validity differs by model, 0.735, 0.560 and 0.650, so survival is measured on three
different valid counterfactual subsets of different sizes and different composition, and
each is judged at a different threshold. A cross model ordering read off three such
quantities is not a like for like comparison, and the smallest subset belongs to the model
the paper already calls borderline.

EXACT COMPUTATION. Derive the common set programmatically as the intersection of the
applicants who are declined by all three pre-crisis models AND for whom the bounded action
set produces a valid counterfactual under all three. On that common set only, recompute for
each model the bootstrap survival and the crisis survival and hence the drop D_common(m).
Report the gap G = D_common(scorecard) minus max over the other two models of D_common,
together with the common set size. Repeat the whole computation under the matched threshold
rule of Table 2b and report both.

FALSIFICATION CONDITION, AS A NUMBER.
- OVERTURNED if G <= 0 under either the raw or the matched threshold rule, that is if the
  scorecard is not the worst model once the population is held common.
- WEAKENED if G > 0 under both rules but G < 0.05 under either.
- SURVIVES if G >= 0.05 under both rules.

CONTROL 1, CLAIM FALSE, MUST RETURN OVERTURNED. Replace the gradient boosted tree and the
neural network with two further logistic scorecards fitted on bootstrap resamples of the
same pre-crisis rows, so that no model is genuinely worst and the claim is FALSE by
construction. The attack must return OVERTURNED, that is G <= 0 or G < 0.05.

CONTROL 2, CLAIM TRUE, MUST RETURN SURVIVES. Leave the scorecard arm as run but replace the
crisis retrained models of the other two classes with their own pre-crisis models, so their
drops are zero by construction and the scorecard is worst by construction. The attack must
return SURVIVES, that is G >= 0.05 under both rules.

---

### A8. Verbatim regulatory quotation at the cited anchor

TARGET CLAIM: C7.

CONFOUND. Ten clauses are placed in quotation marks and attributed to a paragraph, section
or annex anchor in one of two supervisory PDFs. The programme has already caught one
fabricated attribution in this very workspace: `code/battery_spec.md` records that
"adequately explainable" was attributed to the July 2025 ECB Guide and was then verified
absent. The page anchors were pinned once, in July 2026, and `manuscript/
response-to-reviewers.md` records that the printed page reconciliation was never
completed. A second fabricated or displaced quotation would be fatal to a paper whose
entire contribution is a mapping to verbatim regulatory text.

EXACT COMPUTATION. Fetch the two source PDFs from the URLs recorded in
`code/battery_spec.md`, extract text, and for each quoted clause in Section 3 and Section
5 of the manuscript test (i) exact substring presence after whitespace and quotation mark
normalisation, and (ii) presence within the cited paragraph, section or annex anchor. The
clause list is extracted programmatically from the manuscript by regular expression over
quoted spans followed by a bracketed citation, not written out by hand. Report a per clause
table of found or not found, and the located anchor where found.

FALSIFICATION CONDITION, AS A NUMBER.
- OVERTURNED if any extracted clause is not present verbatim in its cited document.
- WEAKENED if every clause is present verbatim in its document but any is located outside
  its cited paragraph, section or annex anchor.
- SURVIVES if every clause is present verbatim inside its cited anchor.

CONTROL 1, CLAIM FALSE, MUST RETURN OVERTURNED. Inject the known absent phrase
"adequately explainable" into the extracted clause list, attributed to the ECB Guide. The
checker must return OVERTURNED for it.

CONTROL 2, CLAIM TRUE, MUST RETURN SURVIVES. Inject the known present phrase "plausible
and intuitive", attributed to the ECB Guide at section 9.7.2, paragraph 62. The checker
must return SURVIVES for it.

DEPENDENCY. A8 requires network access to the two published PDFs. If they cannot be
fetched the attack is not run and C7 is recorded as UNTESTED, not as true.

---

## Part 3. Claims recorded as UNTESTABLE AS STATED

### U1. "The axis least covered as a supervisory-validation test carried across a real
dated macroeconomic regime boundary and mapped to European update-monitoring text."

Carried in the abstract, the highlights, Section 1, Section 2.5, Section 7.2 and Section 8.
No attack on this claim can fail. The claim is a four way conjunction whose conjuncts were
chosen by the paper after the nearest competitors were identified, so any corpus search,
however mechanical, returns zero competitors by construction: the conjunction was built to
exclude the two works that would otherwise satisfy it, [4] and [5], each of which the paper
concedes satisfies three of the four conjuncts. This is the wave-3 hand written candidate
list signature applied to a novelty claim rather than to a least favourable cut. Recorded
as untestable rather than given a decorative attack. The honest remedy is editorial, not
computational: state the delta as the paper already does in Section 2.5, as shift type plus
supervisory mapping plus bootstrap isolation, and delete the superlative from the abstract,
the highlights and the conclusion, where it is doing rhetorical work that Section 2.5
declines to do.

### U2. "The bootstrap baseline isolates estimation variance."

Testable only in the trivial direction. Any construction that makes this claim false also
makes the bootstrap something other than a bootstrap, so the attack reduces to checking
that the released code resamples with replacement and refits, which is a code reading and
not an attack. It is recorded here so that it is not counted as adversarially supported.
What IS testable, and is registered as A1, is the separate and much stronger claim the
paper draws from it, that movement beyond this baseline is attributable to the crisis.

---

## Part 4. Instructions to the ANALYST

1. Implement A1 to A8 exactly as registered. Do not alter any falsification condition. If
   an attack cannot be implemented as written, record why and return to the ADVERSARY, who
   amends this register by appending, never by overwriting.
2. Run both controls for every attack BEFORE reporting the attack's own verdict. An attack
   that fails either control is inadmissible, is struck from the register with its reason
   appended, and its target claim is recorded as UNTESTED, which is not the same as true.
3. Every script prints, beside every reported number, the winning or least favourable cut
   from its programmatically enumerated candidate space, and prints the enumerated space
   itself so that the ADJUDICATOR can confirm it was derived rather than listed.
4. Write results to `attacks/RESULTS-V2.md` and the per attack JSON to `attacks/out/`. Do
   not edit RESULTS.md or the manuscript; adjudication is a separate role.
5. If any claim is withdrawn as a result, run a repository wide grep for its distinctive
   numbers and phrases across MANUSCRIPT.md, RESULTS.md, DRAFT-STATUS.md,
   response-to-reviewers.md, cover-letter.md, battery_spec.md, BUILD-STATUS.md, the figure
   captions, the visual abstract and UKM3.docx, and report every surviving instance.
