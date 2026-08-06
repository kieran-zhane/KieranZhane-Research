# UK-19 attack register, adversarial protocol v2

Written 2026-08-06 by the ADVERSARY. Append only. Later amendments are appended with
reasons and are never overwritten.

Role separation. The author of this file has read MANUSCRIPT.md, SPEC.md, RESULTS.md,
STAGE0.md, data/raw/DATA-MANIFEST.md and manuscript/response-to-reviewers.md. It has NOT
opened code/*.py or results/*.json. It has read the raw EBA CSVs in data/raw/ and the SDD
dictionary, which are source data and not pipeline output, in order to derive candidate
spaces from the data rather than list them by hand. It has not opened
data/interim/panel.parquet, because that file embodies the pipeline's own construction
choices.

Independent reproduction check performed while deriving candidate spaces, from raw
tr_oth item suffix 21019 across the six vintages, with no pipeline code involved: 2,343
bank-quarters, 142 banks, 22 contiguous reference dates 2020-03 to 2025-06, stage-2 share
mean 0.0950 and standard deviation 0.0723. These match the manuscript exactly. The panel
itself is not in doubt.

---

## Part one. Audit of the attacks the paper already carries

The paper's pre-specified attack is stated in SPEC.md ("the abstract-carrying statistic
named and attacked first: denominators, mix shifts, redefinitions") and implemented as the
specification ladder of Section 4.5, plus a set of supporting checks. Each is judged below
on one question only: was it CAPABLE of returning a result that contradicted the claim it
was said to test.

### Genuine, capable of failing

A. The confound ladder S1b and S3 (portfolio composition, 48 controls; plus credit
quality, 53 controls). The second-stage estimator truncates sigma2_mu at zero, so a null
outcome was attainable, and the attack did bite: 0.865 falls to 0.551 and the paper
reports the 76.9 per cent reduction prominently. GENUINE.

B. S2, credit quality alone. Returned 0.868, marginally ABOVE the baseline, and the paper
reports and explains it rather than suppressing it. GENUINE.

C. S4, home-supervisor fixed effects. GENUINE, and the follow-up jackknife on the
difference returned a result against the paper's interest (S3 and S4 indistinguishable,
p = 0.187), which is direct evidence the process was not purely self-serving.

D. The randomisation null on the style share (within-quarter bank-label shuffle, 500
draws, median 0.000, 95th percentile 0.012). This is in substance a claim-false positive
control for the estimator and it passes. GENUINE, and it is the kind of warrant protocol
v2 asks for. Credit where due.

E. The second randomisation null, for the split-half correlation (1,000 draws, median
minus 0.003, standard deviation 0.100, 95th percentile 0.172, maximum 0.324). Its observed
standard deviation matches the analytic 1/sqrt(n-3) = 0.098, which is a genuine internal
check that the shuffle behaves. GENUINE.

F. The out-of-time split-half validation with per-half first stages, together with the S0
identity check (0.918 under all three constructions, because a quarter-dummy first stage
is exactly within-quarter demeaning). The identity is a real estimator check. GENUINE.

G. The SDD item concordance audit. This is the best-constructed check in the paper: it
returns zero mismatches for 2019 to 2024 and non-zero mismatches at 2018, 2017, 2016 and a
total mismatch at 2015. A test that fires on cases where the defect is present and does not
fire where it is absent is exactly a two-sided positive control. GENUINE.

H. The discretion-free benchmark of Table 3. GENUINE, and it FAILED in the red-team round:
the "roughly twice as persistent" claim was withdrawn outright once sigma_eps was put in
the table. An attack that has already overturned one of the paper's own claims is
demonstrably capable of failing.

### Defective, and one of them carries the abstract

I. THE LEAST FAVOURABLE ROBUSTNESS CUT, Table 4. This is the wave-3 hand-written candidate
list signature and it is load-bearing, because the 0.318 it produces is the LOWER ENDPOINT
OF THE ABSTRACT'S INTERVAL. Four cuts are tried, all at a single specification (S3) and a
single value of each threshold. The dimensions the pipeline actually varies are wider:

  - The support of T_i, derived from the raw data rather than listed, is
    {2, 4, 6, 8, 10, 11, 12, 13, 14, 15, 16, 18, 20, 22}. The paper reports the baseline
    T >= 4 and one restriction, T >= 16. The thresholds 18, 20 and 22 are all strictly
    more restrictive than 16, all leave at least 79 banks and at least 1,738 observations,
    and none is reported. The paper's own explanation for why T >= 16 binds, that
    continuously reporting banks hold the most mutually similar portfolios and are
    therefore most fully absorbed by controls that are 90.6 per cent between bank,
    predicts monotone worsening in exactly that unreported direction. This is the UK-35
    defect class: a minimum truncated in the dimension that would lower it.
  - The size threshold EUR 10bn is a chosen number, not a derived one. On the bank-level
    median loan book the deciles are p10 = EUR 6,276m, p25 = EUR 15,724m, p50 = EUR
    45,549m, p75 = EUR 129,665m, p90 = EUR 462,127m. EUR 10bn sits between the tenth and
    twenty-fifth percentiles, so the whole upper three quarters of the size distribution is
    untried.
  - Specification and sample are never crossed. S4 on the full panel gives 0.475 and S3 on
    the continuous-reporter core gives 0.318; S4 on that core is not computed anywhere.
  - The measurement-scope dimension the paper itself flags as inflating a style estimate,
    the ratio of the amortised-cost stage book to the tr_cre loan total (median 0.9948,
    fifth percentile 0.7096), is measured but never used as a sample restriction.

  VERDICT: the claim "0.318 the lowest figure any reported cut produces" is literally true
  and the claim the abstract makes, that the interval runs from 0.318, is a claim about a
  minimum over a hand-listed candidate set. It is untested in the v2 sense. Attack A1
  tests it.

J. The seam test for template redefinition, Section 5.14. The paper states in terms that
"every vintage seam is the same calendar step, June to September, so the seam indicator is
perfectly collinear with that calendar step and the test can only fail to find a break".
That is a self-declared unfailable attack. Its honesty is creditable and does not make it
admissible: it cannot return a verdict contradicting the claim. INADMISSIBLE. The
data-side redefinition claim is therefore untested; the dictionary-side claim (item G
above) is tested and passes, and is the only support the redefinition finding has.

K. S1a, the mechanical denominator control. A single regressor on 2,311 observations cannot
materially move a variance ratio, and it moved it by 0.0001. Formally capable of failing,
practically not, and it should not be described as separating a channel. LOW POWER.

L. The verdict scale itself. No numeric falsification condition was ever registered. The
outcome "WEAKENED, not overturned" was assigned after 0.551 was seen. Because the
estimator truncates at zero and the F statistic is 23.5, the only observed value that
would have produced OVERTURNED was sigma2_mu exactly zero, an outcome with essentially no
probability. The statistic could vary; the verdict effectively could not. This is the soft
form of the wave-3 "verdict written as literals" signature.

### Two manuscript-level defects found during the audit, independent of any attack

M. The abstract quotes, for the binding 93-bank cut, "a split-half correlation of 0.257".
RESULTS.md, Section 5.7 and response-to-reviewers item 5 all state that this figure was
never recomputed under the corrected estimator and still carries the look-ahead leak of
correction A. A number the paper knows to be computed with a defect is carried in the
abstract without its caveat.

N. Table 2 prints a split-half r of 0.586 for S4 while Section 5.5 states that "no single
figure should be quoted for this row". The table and the text contradict each other.

### Summary of part one

Nine of the twelve checks audited are genuine, two of them (D and G) carry the kind of
built-in positive control protocol v2 demands, and one (H) has already overturned a claim.
That is a materially better record than the wave-3 base rate. One check is inadmissible
(J), one is low powered (K), the verdict scale was never numeric (L), and one check (I) is
a hand-written candidate list that sets the lower endpoint the abstract carries. The paper
was never independently red-teamed on I, and I is where the risk is concentrated.

---

## Part two. Registered attacks

Every attack below carries two positive controls. The claim-false control must return
OVERTURNED. The claim-true control must return SURVIVES. An attack failing either gate is
inadmissible and its claim is recorded as untested, which is not the same as true.

House rules for the ANALYST: public data only, shared venv python, SEED = 0, deterministic,
no pip installs, real computed numbers only. The winning cell must be printed beside every
reported minimum. The falsification conditions below may not be altered.

---

### A1. The abstract's interval lower endpoint is a minimum over a hand-listed candidate set

CLAIM ATTACKED. Abstract: "We therefore report the interval 0.318 to 0.865, not a point."
Conclusion: "the least favourable sample cut, the 93 continuously reporting banks, leaves
0.318". Section 5.3: "0.318 the lowest figure any reported cut produces".

CONFOUND. The reported minimum is taken over four hand-chosen cuts at one specification.
If the minimum over the space the pipeline actually varies is materially lower, the
abstract's interval is wrong at the end that matters, because the upper endpoint 0.865 is
the unattacked specification and no confound attack can move it.

EXACT COMPUTATION. Build the candidate space programmatically. No dimension value may be
typed by hand.

  D1 specification. Enumerate the pipeline's first-stage specification registry and retain
     every element whose control block set is a superset of (portfolio union quality),
     that is the attacked specification and anything richer. Discovered by inspecting the
     registry object in code/, not by listing.
  D2 minimum quarters per bank. sorted(unique(T_i)) computed on the assembled panel.
  D3 outcome tail treatment. The set of tail fractions that appear as numeric constants in
     any trimming or winsorising call anywhere in code/, discovered by regex over the
     source, union {0}.
  D4 minimum loan book. The deciles q in {0.0, 0.1, ..., 0.9} of the bank-level median
     gross loan book.
  D5 minimum core-lending share. The same deciles of the bank-level median core-lending
     weight.
  D6 measurement-scope purity. The same deciles of the bank-level median ratio of the
     tr_oth amortised-cost stage total to the tr_cre loan total.

  Admissibility of a cell, applied mechanically and not by preference: at least 50 banks
  with T_i at least 4 and at least 500 retained observations. Run the identical two-stage
  estimation in every admissible cell of the full cross product. Report

     LAMBDA_MIN = min over admissible cells of the style share,

  and print the winning cell, its bank count, its observation count, its sigma_mu, its F
  and its degrees of freedom beside it. Also print the ten lowest cells so that the
  minimum is not read as a lone artefact.

FALSIFICATION CONDITION.
  OVERTURNED if LAMBDA_MIN < 0.230. That is 0.318 minus one delete-one-bank jackknife
    standard error of 0.0882, a number the paper itself computed, so a minimum below it is
    outside the paper's own sampling noise.
  WEAKENED if 0.230 <= LAMBDA_MIN < 0.318.
  SURVIVES if LAMBDA_MIN >= 0.318.

  PRE-SPECIFIED FALLBACK, to be applied without judgement. A minimum over a large grid is
  downward biased. If the claim-true positive control below fails, that is, if the attack
  returns OVERTURNED on a panel where the claim is true by construction, then the primary
  threshold is void and the condition becomes: OVERTURNED if the observed LAMBDA_MIN falls
  below the 5th percentile of the LAMBDA_MIN distribution over 200 claim-true synthetic
  draws; SURVIVES otherwise; WEAKENED if it falls between the 5th and 25th percentiles.

POSITIVE CONTROL, CLAIM FALSE, must return OVERTURNED. Synthetic panel on the real
(bank, quarter) skeleton and the real control matrix, outcome generated as
s = quarter effect + X beta + mu_i * 1[T_i < 16] + eps, with mu drawn so that the full
panel S3 style share reproduces roughly 0.55 and eps iid. The persistent component is
absent among continuous reporters by construction, so the true minimum over the space is
near zero. The attack must return OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE, must return SURVIVES. Synthetic panel on the same skeleton,
outcome generated as s = quarter effect + X beta + mu_i + eps with mu_i iid across ALL
banks, drawn independently of T_i, book size, core-lending share and scope purity, and eps
iid with constant variance across banks, calibrated so the full-panel S3 style share is
roughly 0.55. No subsample cut can lower the style share other than by sampling noise. The
attack must return SURVIVES.

---

### A2. Is the surviving component and its out-of-time persistence carried by a handful of specialised institutions

CLAIM ATTACKED. Abstract: "What survives on the full panel is persistent out of time, with
a split-half correlation of 0.612 ... against a randomisation null for that correlation
whose 95th percentile is 0.172 and whose maximum over 1,000 draws is 0.324." Section 5.2:
"What survives is nonetheless nowhere near chance."

CONFOUND. The paper discloses three institutions whose staging is extreme and near
constant: Morgan Stanley Europe Holding SE at a mean 67.6 per cent with 1.2 per cent core
lending, Volkswagen Financial Services AG at 58.1 per cent, Kommuninvest Grupp at 0.0 per
cent across all 22 quarters. A Pearson correlation on 106 bank means and a variance ratio
are both dominated by a few extreme, near-constant points. If a handful of banks carry the
result, "banks supervised by the same authority, holding similar published portfolios ...
still occupy stable and different staging positions" is a statement about outliers.

EXACT COMPUTATION. Greedy least-favourable deletion curve. Let n be the number of banks
entering the statistic. For m = 0, 1, ..., ceil(0.10 n), at each step delete the single
remaining bank whose deletion most reduces the statistic, refit the whole two-stage
estimation on the survivors, and record the path for both statistics:
  (a) the S3 style share, n = 126, and
  (b) the S3 split-half Pearson correlation with per-half first stages, n = 106.
Print the identity of each deleted bank in order.

FALSIFICATION CONDITION. Thresholds are the paper's own published nulls, so adjudication
reads two numbers.
  OVERTURNED if deleting at most ceil(0.05 n) banks drives the split-half correlation
    below 0.172, or drives the style share below 0.012.
  WEAKENED if those thresholds are crossed only between ceil(0.05 n) and ceil(0.10 n)
    deletions.
  SURVIVES if neither threshold is crossed within ceil(0.10 n) deletions.

POSITIVE CONTROL, CLAIM FALSE, must return OVERTURNED. Synthetic panel in which exactly
four banks carry a large persistent effect and every other bank has mu_i = 0, calibrated
so the full-sample split-half correlation reproduces roughly 0.61. Deleting those four must
drive the correlation below 0.172.

POSITIVE CONTROL, CLAIM TRUE, must return SURVIVES. Synthetic panel in which mu_i is iid
across all banks at the observed dispersion, truncated at plus or minus two standard
deviations so no bank is extreme. Adversarial deletion of 10 per cent of banks must not
drive the correlation below 0.172 nor the style share below 0.012.

---

### A3. Is the discretion-free benchmark a scale artefact rather than a classification result

CLAIM ATTACKED. Abstract: "Its persistent share exceeds that of objective deterioration
measured on the same books, 0.613 against 0.282 to 0.392 under identical controls ... what
the comparison establishes is that a bank's rank in the stage-2 distribution is more
stable." Section 5.6 and Section 6.1 rest the surviving comparability claim on the stage-2
share carrying about a third of the objective measures' relative quarterly noise.

CONFOUND. The objective measures have means of 0.29, 3.00 and 2.90 per cent against the
stage-2 share's 9.42 per cent. Relative transitory noise falls mechanically with the level
of a ratio: smaller numerators, coarser reporting granularity, more near-zero cells. If
sigma_eps / mean is simply a decreasing function of the mean across every ratio this panel
contains, the stage-2 share is unremarkable and the rank-stability claim is a magnitude
effect, not a classification effect. The paper never tests this, and it is the objection
that survives the red team's Table 3 correction rather than being answered by it.

EXACT COMPUTATION. Derive the comparison set programmatically: every bank-quarter ratio the
pipeline constructs, taken as every numeric panel column whose values lie in [0, 1] on at
least 99 per cent of non-missing rows and which is not the stage-2 share itself. This picks
up the exposure-class weights, the sector weights, the country weights, the standardised
and internal-ratings-based split, the quality ratios and the coverage ratios. For each,
run the identical S3 first stage, the identical trimming rule and the identical ANOVA, and
record mean, sigma_mu, sigma_eps, sigma_eps / mean and lambda. Fit
  log(sigma_eps / mean) = a + b log(mean)
by ordinary least squares across the derived set EXCLUDING the stage-2 share. Report b, the
fit's residual standard deviation, the stage-2 share's studentised residual from that fit,
and the lambda the fitted relation predicts at the stage-2 share's own mean and sigma_mu.

FALSIFICATION CONDITION.
  OVERTURNED if the stage-2 share's studentised residual lies inside plus or minus 1.96
    AND the lambda predicted by the fitted level-noise relation at its mean is at least
    0.55, that is the relation alone reproduces most of the observed 0.613.
  WEAKENED if the studentised residual lies inside plus or minus 1.96 but the predicted
    lambda is below 0.55.
  SURVIVES if the studentised residual is at most minus 1.96, that is the stage-2 share is
    significantly quieter than a ratio of its magnitude should be.

POSITIVE CONTROL, CLAIM FALSE, must return OVERTURNED. Substitute for the stage-2 share a
synthetic ratio with no classification content, built by rescaling a mechanical panel
quantity, for example the general-government exposure weight, to the stage-2 share's mean
while preserving its own between and within structure. The attack must place it inside plus
or minus 1.96 and return OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE, must return SURVIVES. Substitute a synthetic measure at the
stage-2 share's mean whose within-bank noise has been divided by three, so it is genuinely
far quieter than its level predicts. The attack must return a studentised residual at or
below minus 1.96 and SURVIVES.

---

### A4. The predictive null and the "costs discrimination" claim

CLAIM ATTACKED. Abstract: "Staging does not predict the bank's own four-quarter-ahead
stage-3 formation (coefficient 0.0083, standard error 0.0180, minimum detectable effect
0.159 points, which is 7.2 per cent of the evaluation sample's mean stage-3 share and 0.26
of the outcome's own standard deviation) and costs 0.006 of area under the curve."

CONFOUND, part a. The regressor is an ESTIMATED bank effect from eleven quarters and
therefore carries estimation error. Classical attenuation biases the coefficient on true
style toward zero and inflates the minimum detectable effect in true-construct units by
1 / reliability. The reported 0.26 of a standard deviation is an MDE against the estimated
regressor, not against the construct the abstract names.

CONFOUND, part b. The area-under-the-curve delta of minus 0.0058 is a mean over five folds
with 73 events and carries no uncertainty anywhere in the paper. The paper's own fold
values run 0.734 to 0.913, a spread more than ten times the delta.

EXACT COMPUTATION.
  (a) Reliability of the first-half style estimate, computed two ways: analytically as
      rho = T_bar sigma2_mu / (T_bar sigma2_mu + sigma2_eps) on the first-half S3
      residuals with T_bar the harmonic mean of first-half quarters per bank; and
      empirically by splitting the first half again into quarters 1 to 5 and 7 to 11,
      correlating the two bank means and applying the Spearman-Brown correction. Report
      MDE_corrected = 0.26 / rho, expressed in units of the outcome's own standard
      deviation of 0.604 pp, under both reliability estimates, and adjudicate on the
      larger rho, which is the reading most favourable to the paper.
  (b) Bank-clustered paired bootstrap of the area-under-the-curve delta, 1,000 draws,
      resampling banks with replacement and recomputing the grouped five-fold
      cross-validated delta on each draw. Report the 2.5 and 97.5 percentiles, the width,
      and the share of draws with a negative delta.

FALSIFICATION CONDITION.
  Part a: OVERTURNED if MDE_corrected exceeds 0.50 of the outcome's own standard
    deviation. WEAKENED if it lies in (0.35, 0.50]. SURVIVES if at most 0.35.
  Part b: OVERTURNED if the 95 per cent bootstrap interval on the delta contains zero and
    its width exceeds 0.05, that is the sign is unresolvable at nearly ten times the
    reported effect. WEAKENED if it contains zero with width at most 0.05. SURVIVES if it
    excludes zero.
  The attack's overall verdict is the worse of the two parts.

POSITIVE CONTROLS, PART A. Claim false, must return OVERTURNED: synthetic panel in which
true style has an effect on the outcome of exactly 0.30 of the outcome's standard deviation
per standard deviation of TRUE style, above the claimed 0.26 minimum detectable effect, and
in which the regressor handed to the test is a noisy estimate with the observed reliability.
Over 200 draws the test must fail to reach 5 per cent significance in a majority of them,
which demonstrates the claimed MDE is false, and the attack must return OVERTURNED. Claim
true, must return SURVIVES: the same synthetic with a true effect of exactly zero and a
regressor observed without error, so reliability is one by construction; the test must be
non-significant in at least 95 per cent of 200 draws and MDE_corrected must come out at or
below 0.35.

POSITIVE CONTROLS, PART B. Claim false, must return OVERTURNED: synthetic in which the
added feature is pure random noise, so its true delta is zero; the bootstrap interval must
contain zero with width above 0.05. Claim true, must return SURVIVES: synthetic in which
the added feature genuinely destroys discrimination by construction, with a true delta near
minus 0.10; the bootstrap interval must exclude zero.

---

### A5. The EUR 357.5bn comparability magnitude is priced at the midpoint of the paper's own interval

CLAIM ATTACKED. Abstract: "Priced at 2025Q2 the surviving dispersion is EUR 357.5bn, 23.2
per cent of the stage-2 stock." Section 5.13 calls the counterfactual "deliberately
conservative".

CONFOUND. The residual style used for the pricing is the full-panel S3 residual, which is
the middle of the paper's own reported 0.318 to 0.865 interval, not its lower end. If the
least favourable admissible specification is right, the residual persistent standard
deviation is roughly 1.84 pp rather than 3.25 pp and the reallocation should fall
correspondingly. A number described as conservative should hold at the conservative end of
the paper's own interval. The pricing also mixes populations: style is estimated on 126
banks over 22 quarters and priced on the 105 banks reporting at 2025Q2.

EXACT COMPUTATION. Hold the pricing population fixed at the 105 banks reporting at 2025Q2
and the denominator fixed at the EUR 1,544,083m stage-2 stock, so that only the style
input varies. Recompute the gross reallocation, in EUR m and as a percentage of that
stock, under three style inputs:
  (i)   the full-panel S3 residual style, as a reproduction check of the published 23.2
        per cent;
  (ii)  the residual style re-estimated on the winning least favourable cell from A1, then
        applied to every one of the 105 banks for which it is defined, reporting how many
        of the 105 that is;
  (iii) the full-panel S4 residual style.

FALSIFICATION CONDITION.
  OVERTURNED if the reallocation under (ii) falls below 11.6 per cent of the 2025Q2
    stage-2 stock, that is below half the headline 23.2 per cent.
  WEAKENED if it falls between 11.6 and 18.6 per cent, a relative fall of more than a
    fifth.
  SURVIVES if it is at least 18.6 per cent.
  If (i) does not reproduce 23.2 per cent to within 0.5 percentage points, the attack halts
  and the reproduction failure is reported, because the pricing route is then not the one
  the paper describes.

POSITIVE CONTROL, CLAIM FALSE, must return OVERTURNED. Synthetic in which the residual
style on the least favourable cell is zero for every bank by construction, so the true
reallocation there is zero.

POSITIVE CONTROL, CLAIM TRUE, must return SURVIVES. Synthetic in which mu_i is identical
across every cell by construction, so the reallocation under (ii) equals that under (i) up
to Monte Carlo tolerance; the attack must return SURVIVES with (ii) within one percentage
point of (i).

---

## Part three. Claims recorded as untestable rather than given a decorative attack

U1. "This is unexplained persistent heterogeneity, an upper bound on discretion rather
than evidence of it." No computation on this panel can contradict an upper-bound framing,
because any residual magnitude whatsoever is consistent with at most that much discretion,
and the panel carries no benchmark of correct staging. The framing is honest and it is
doing real work in the paper, but it is unfalsifiable and must not be counted as a
validated claim. The risk to manage in the manuscript is that a reader takes the phrase
"staging style" as though the bound had been shown to bind.

U2. "No template redefinition is detected" on the data side. The seam test cannot return a
break, by the paper's own statement, because the seam indicator is perfectly collinear with
the June to September calendar step. Untested. The dictionary concordance audit is the only
admissible support for the redefinition finding, and it is a good one. The manuscript should
carry the redefinition claim on the dictionary evidence alone and should not present the
seam test as corroboration.

U3. The split-half correlations reported for the four Table 4 robustness cuts, including
the 0.257 the abstract carries. These were never recomputed under the corrected estimator
and carry a known look-ahead leak that the paper documents. They are not untestable in
principle; they are simply not computed. Recomputing them is a repair, not an attack, and
it should be done before the abstract quotes 0.257 again.

---

## Adjudication note

The ADJUDICATOR compares each computed statistic with the registered condition above and
records SURVIVES, WEAKENED or OVERTURNED. No judgement about whether the finding is really
fine is admissible at that step. An attack whose claim-false control does not return
OVERTURNED, or whose claim-true control does not return SURVIVES, is struck from the record
and its claim is reported as untested.
