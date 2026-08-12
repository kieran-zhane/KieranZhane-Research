# UK-19 RESULTS - staging style in the EBA transparency panel (G2)

All numbers below are computed by the pipeline in `code/` on the real downloaded EBA
EU-wide transparency exercise CSVs (six vintages, about 782 MB, `data/raw/DATA-MANIFEST.md`).
Nothing is estimated, assumed or carried over from Stage 0.

Scripts, all SEED=0 and deterministic, run in order:
`01_ingest.py` (5.7s, dictionary audit and extraction), `02_panel.py` (0.8s, panel assembly),
`03_headline.py` (3.5s, the named statistic), `04_attack.py` (22s, the confound attack),
`05_support.py` (1.6s, supporting findings), `06_redteam_fixes.py` (8.7s, the verified
red-team corrections).
Machine-readable outputs: `results/ingest.json`, `results/panel.json`, `results/headline.json`,
`results/attack.json`, `results/support.json`, `results/redteam_fixes.json`.

An adversarial verifier checked 218 claims against this pipeline and returned five confirmed
failures: a look-ahead leak in the first stage behind every split-half figure, a missing
confidence interval on the headline, a persistence comparison whose ordering was driven by a
term the table omitted, a null benchmarked against the wrong statistic, and two description
errors. All five are computed and repaired in the section "Red-team corrections" at the end of
this file, and every figure they touch is corrected in place above. Read that section before
quoting anything from this one.

Analysis panel: 2,343 bank-quarter observations on 142 banks over 22 contiguous quarters,
2020-03 to 2025-06, 29 home supervisors. 99 to 120 banks per quarter (median 105.5);
114 banks with at least 8 quarters, 93 with at least 16, 79 with all 22. At 2025-06 the
panel holds EUR 16,422,842m of loans and advances at amortised cost, of which
EUR 1,544,083m are stage 2.

---

## The statistic named before the attack

The abstract-carrying statistic, fixed in `code/03_headline.py` before any control was
added, is the staging-style share of variance: the fraction of the cross-bank variance in
the IFRS 9 stage-2 share of loans and advances at amortised cost that is a persistent
bank-level component once common quarter effects are removed. It is estimated by an
unbalanced one-way ANOVA variance decomposition that charges the first-stage design's
degrees of freedom against the within-bank residual, so it is not inflated by fitting a
dummy per bank, and it is cross-checked by an out-of-time split-half validation and by a
randomisation null.

## Finding 1 (headline) - the statistic survives the attack but loses two thirds of its content

Unconditionally the stage-2 share is almost entirely a bank trait. Quarter effects explain
0.38 per cent of its variance. The persistent bank component has a standard deviation of
6.76 pp against a within-bank transitory standard deviation of 2.67 pp, a style share of
0.865 (126 banks, 2,311 observations, F(125, 2164) = 118.7). Out of time the number holds:
splitting the panel at 2022-12, a bank's style in the first eleven quarters correlates with
its style in the last eleven at r = 0.918 (Spearman 0.759, n = 106 banks), an out-of-sample
variance share of 0.842.

The attack was then run. Adding portfolio composition and observed credit quality to the
first stage:

| spec | first-stage R2 | sigma_mu | sigma_eps | style share | F | split-half r |
|---|---:|---:|---:|---:|---:|---:|
| S0 quarter effects only | 0.0038 | 6.76 pp | 2.67 pp | 0.8652 | 118.7 | 0.918 |
| S1a + mechanical denominator dilution | 0.0040 | 6.76 pp | 2.67 pp | 0.8651 | 118.6 | 0.917 |
| S1b + full portfolio composition | 0.5252 | 3.90 pp | 3.10 pp | 0.6129 | 30.0 | 0.655 |
| S2 + observed credit quality only | 0.0958 | 6.45 pp | 2.51 pp | 0.8680 | 121.5 | 0.931 |
| S3 + BOTH confounds (the attack) | 0.6362 | 3.25 pp | 2.93 pp | 0.5514 | 23.5 | 0.612 |
| S4 + home-supervisor fixed effects | 0.7054 | 2.72 pp | 2.87 pp | 0.4747 | 17.6 | 0.586 |

The split-half column for S0, S3 and S4 is the corrected figure from `06_redteam_fixes.py`,
which fits the first stage separately in each half. The S1a, S1b and S2 rows still carry the
uncorrected pooled-first-stage figure of 0.917, 0.655 and 0.931; those three specifications
are not used for any persistence claim. The published pooled-first-stage values for the three
corrected rows were 0.918 (S0, identical because a quarter-dummy first stage is exactly
within-quarter demeaning and cannot transmit information across halves), 0.591 (S3) and 0.458
(S4). See correction A.

Attack outcome: WEAKENED, not overturned. The two confounds remove 76.9 per cent of the
persistent between-bank variance in the stage-2 share. The style share falls from 0.865 to
0.551 and the persistent component from 6.76 pp to 3.25 pp. The delete-one-bank jackknife
puts a 95 per cent interval of 0.379 to 0.724 around the 0.551 and 0.258 to 0.692 around the
0.475, so the two are not statistically distinguishable (difference 0.077, jackknife standard
error of the difference 0.058, z = 1.32, p = 0.187). See correction B. What remains is
nowhere near chance: the F statistic against no bank effect is 23.5 on (125, 2104) degrees of
freedom (p below 1e-300), and a randomisation null that shuffles bank labels within each
quarter, preserving quarter composition and the residual marginal distribution, produces a
style share with median 0.000 and 95th percentile 0.012 over 500 draws, against the observed
0.551. That null is for the style share only. The separate null for the split-half
correlation, which is a different statistic on a different scale, has median -0.003, 95th
percentile 0.172 and maximum 0.324 over 1,000 draws, against the observed 0.612. The two must
never be juxtaposed. See correction D. A bank-cluster bootstrap gives a composition range of
0.235 to 0.575 with median 0.434; that median sits below the point estimate by construction,
because resampling banks with replacement shrinks the number of distinct portfolios and lets
the near-time-invariant portfolio controls absorb more style. It is reported as a composition
sensitivity, not as an unbiased interval.

The honest reading is a bound rather than a point. The portfolio controls have a mean
between-bank variance share of 0.906 (median 0.944), against 0.870 for the stage-2 share
itself: a bank's exposure-class, sector and country mix barely moves within the bank, so
partialling it out removes much of what a bank fixed effect would remove even where the
causal content is staging policy. 0.551 is therefore a lower bound on style and 0.865 an
upper bound. Public data cannot point-identify between them, and the paper must say so.

## Finding 2 - the whole of the attack is portfolio; credit quality does nothing

The two confounds are not symmetric. Observed credit quality on its own (non-performing
ratio, performing but past-due 30-90 days, non-performing of which stage 3, forborne share,
non-performing coverage) explains 9.6 per cent of the stage-2 share's variance and leaves
the style share at 0.868, marginally ABOVE the 0.865 baseline, because it removes transitory
within-bank variation as well as between-bank variation. Portfolio composition on its own
explains 52.5 per cent and cuts the style share to 0.613. Of the joint 76.9 per cent
reduction in persistent variance, essentially all is portfolio.

Within portfolio, the mechanical denominator channel is not the culprit. The share of the
loan book in central-bank, government, interbank and other-financial counterparties, which
are nearly always stage 1, has a standard deviation of 20.2 pp across bank-quarters, yet
controlling for it alone moves the style share from 0.8652 to 0.8651. The dilution operates
through the same near-invariant composition as everything else, not as a separate mechanical
artefact.

## Finding 3 - staging is a bank trait to a degree that objective deterioration on the same books is not

The identical decomposition, same panel, same portfolio controls, applied to measures of the
same loan books that carry no classification discretion:

| measure | mean | style share, quarter only | style share, after portfolio | sigma_mu | sigma_eps | sigma_mu / mean | sigma_eps / mean |
|---|---:|---:|---:|---:|---:|---:|---:|
| stage-2 share (the classification under study) | 9.42% | 0.852 | 0.613 | 3.81 pp | 3.03 pp | 0.405 | 0.322 |
| performing but past due 30-90 days | 0.29% | 0.639 | 0.392 | 0.16 pp | 0.20 pp | 0.547 | 0.682 |
| non-performing ratio | 3.00% | 0.592 | 0.314 | 1.57 pp | 2.32 pp | 0.525 | 0.775 |
| stage-3 share | 2.90% | 0.547 | 0.282 | 1.52 pp | 2.42 pp | 0.524 | 0.837 |
| total coverage ratio | 1.93% | 0.651 | 0.328 | 0.84 pp | 1.20 pp | 0.434 | 0.622 |
| stage-2 coverage ratio | 4.24% | 0.867 | 0.703 | 2.01 pp | 1.31 pp | 0.475 | 0.309 |
| stage-1 coverage ratio | 0.29% | 0.896 | 0.720 | 0.17 pp | 0.11 pp | 0.591 | 0.369 |

Each row is trimmed at its own 0.1 and 99.9 percentiles so that a single reporting artefact
in a ratio with a small denominator cannot drive the comparison; the stage-2 row therefore
runs on 2,340 of the 2,343 observations and its mean reads 9.42 per cent against 9.50 per
cent untrimmed. The sigma_eps columns were added by `06_redteam_fixes.py`; the earlier
version of this table reported sigma_mu / mean alone, which is what allowed the ordering to
be read as a statement about the persistent component.

The ordering of style shares is real but it is not what the earlier draft said it was. The
style share is a signal-to-noise ratio, sigma2_mu / (sigma2_mu + sigma2_eps), and once both
terms are in the table the source of the stage-2 row's lead is unambiguous. Relative to its
own mean the stage-2 share has a SMALLER persistent component than the objective measures
(0.405 against 0.52 to 0.55) and a much smaller transitory component (0.322 against 0.68 to
0.84, a factor of 2.4). Equalising the transitory term reverses the ordering in both
directions: give the stage-2 share the objective measures' mean relative noise and its style
share falls from 0.613 to 0.219, the lowest of the four; give the objective measures the
stage-2 share's relative noise and they rise to 0.726, 0.726 and 0.743, all above the stage-2
share's own 0.613. The earlier claim that the stage-2 classification is roughly twice as
persistent a bank characteristic is therefore withdrawn. It was a statement about the
denominator.

What the table does support, stated so that the decomposition backs it: a bank's position in
the cross-sectional distribution of stage-2 shares is far more stable quarter to quarter than
its position in the objective deterioration distributions, because the stage-2 share carries
proportionally about a third of their quarterly noise. That is a claim about the stability of
a bank's rank, which is what makes it a comparability problem, and it is the claim the
out-of-time split-half correlation independently supports. In absolute percentage points both
of the stage-2 share's components are larger than the objective measures' (3.81 pp persistent
and 3.03 pp transitory against 1.57 and 2.32 for the non-performing ratio), because its mean
is three times larger; the normalisation by the mean is what makes the relative comparison,
and it cuts against the paper on the persistent component.

Two constructions that are pure model output, the stage-1 and stage-2 coverage ratios, have
the highest style shares of all (0.720 and 0.703), and the same caution applies to them: both
have low relative transitory terms (0.369 and 0.309). The reading that the expected-credit-loss
model is itself a bank trait is consistent with the table but is not established by the style
share alone.

## Finding 4 - the surviving style predicts nothing about the bank's own stage-3 formation (null, with MDE)

Style is averaged over the first eleven quarters only and scored on the last eleven. In
`05_support.py` the first stage behind that style is still fitted by pooled OLS on all 22
quarters, so the paper's no-look-ahead assurance, since withdrawn, was not true of the code
as published; correction A re-runs the test with the first stage fitted on the first half
alone and the result is unchanged. Outcome: the change in the bank's stage-3 share over the following four
quarters. Sample 675 bank-quarters, 102 banks, base observation dates 2022-12 to 2024-06 and
therefore target dates 2023-12 to 2025-06, quarter effects and the credit-quality controls
included, standard errors clustered by bank. The earlier version of this line called the base
dates targets, which was wrong by four quarters.

| regressor | coefficient | s.e. | p | effect per SD | MDE at 80% power, 5% |
|---|---:|---:|---:|---:|---:|
| persistent staging style | +0.0083 | 0.0180 | 0.646 | +0.026 pp | 0.159 pp |
| within-bank deviation from own style | +0.0049 | 0.0113 | 0.665 | +0.016 pp | 0.100 pp |

Both are null. A one standard deviation move in staging style would have had to shift the
four-quarter change in the stage-3 share by 0.159 pp to be detected. The right denominator is
the evaluation sample's own mean stage-3 share, which is 2.20 per cent, not the trimmed
full-panel mean of 2.90 per cent used in the earlier draft: the corrected figure is 7.2 per
cent of the stage-3 level per standard deviation of style, not 5.5 per cent. Against the
outcome's own standard deviation in that sample, 0.604 pp, the minimum detectable effect is
0.263 of one standard deviation. Reported both ways because the second is the scale-free one.

Class-conditional evaluation on the minority outcome, as the rare-event rule requires. The
event is a rise in the stage-3 share of more than 0.5 pp over four quarters: 73 events in
675 bank-quarters, base rate 10.8 per cent. Grouped five-fold cross-validation with folds
split by bank, mean of per-fold AUCs:

| model | AUC | delta |
|---|---:|---:|
| portfolio and credit quality only | 0.7988 | |
| + staging style and within-bank deviation | 0.7930 | -0.0058 |
| + raw stage-2 share | 0.8278 | +0.0290 |
| raw stage-2 share alone | 0.6966 | |

Staging information orthogonal to portfolio and quality does not merely fail to help, it
costs discrimination, at every threshold tested: -0.018 for any rise (327 events), -0.010
for a rise above 0.25 pp (142 events), -0.005 for a rise above 1 pp (34 events). The raw
stage-2 share does add 0.029, but that increment is the portfolio and quality information
the share embeds, which the residualised components no longer carry. On this panel, the
part of staging that is a bank's own persistent choice is not information about that bank's
subsequent credit-impairment formation.

## Finding 5 - the capital-headroom interaction is not robust (null)

In the pooled specification the interaction of staging style with the CET1 ratio is positive
and nominally significant (+0.772, s.e. 0.301, p = 0.012), with the deviation interaction
weaker (+0.371, s.e. 0.219, p = 0.093), which would read as staging being informative only
among better-capitalised banks. It does not survive an interpretable restatement. Re-running
the predictive regression within CET1 terciles gives style coefficients of -0.013 (p = 0.49,
45 banks), -0.013 (p = 0.72, 56 banks) and +0.017 (p = 0.41, 44 banks); none is significant
and the pattern is a monotone but statistically empty gradient. Cross-sectionally, style and
the bank's median CET1 ratio are unrelated (Spearman -0.055, p = 0.568, 112 banks). Two
nominally significant interaction terms out of the specification's coefficient set, not
corroborated by the split, is reported here as a null with the tercile standard errors as
the MDE, not as the discretion result the design hoped for. The public data also lacks the
binding constraint: the transparency exercise does not publish bank-level SREP requirements,
so the CET1 ratio is a level, not a headroom.

## Finding 6 (RQ4) - what supervisors can and cannot decompose in coverage ratios

| coverage measure | mean | style share, quarter only | after portfolio | after portfolio and quality | residual sigma_mu |
|---|---:|---:|---:|---:|---:|
| total coverage of loans at amortised cost | 1.93% | 0.651 | 0.328 | 0.546 | 0.41 pp |
| stage-2 coverage | 4.24% | 0.867 | 0.703 | 0.630 | 1.73 pp |
| stage-3 coverage | 41.93% | 0.866 | 0.616 | 0.195 | 1.21 pp |

Stage-3 coverage is the one provisioning ratio that observables largely explain: its style
share falls to 0.195 once portfolio and quality are in. Stage-2 coverage does not fall below
0.630. The non-monotonicity in the total coverage row (0.328 rising to 0.546 when quality is
added) is the same mechanism as Finding 2: the quality controls strip within-bank variation
as well as between-bank variation, so the ratio can rise. It is reported rather than
smoothed.

## Finding 7 (RQ3) - style is stable across regimes; the crisis did not create it

| regime | quarters | n | banks | median stage-2 | IQR | style, quarter only | style, after both | residual sigma_mu |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| covid | 2020-03..2021-06 | 651 | 126 | 8.30% | 7.60 pp | 0.839 | 0.565 | 2.67 pp |
| reopening | 2021-09..2022-03 | 306 | 107 | 8.49% | 7.07 pp | 0.947 | 0.528 | 1.97 pp |
| rate shock | 2022-06..2023-03 | 436 | 115 | 8.43% | 6.95 pp | 0.930 | 0.518 | 2.66 pp |
| bank stress 2023 | 2023-06..2023-12 | 321 | 111 | 8.40% | 6.52 pp | 0.969 | 0.518 | 2.12 pp |
| post | 2024-03..2025-06 | 629 | 111 | 8.27% | 6.00 pp | 0.967 | 0.657 | 3.74 pp |

The median stage-2 share is remarkably flat across five years and four regimes (8.27 to 8.49
per cent), the cross-bank IQR narrows steadily (7.60 pp to 6.00 pp), and the attacked style
share sits in a band of 0.518 to 0.657 throughout. Whatever this persistence is, it was not
manufactured by COVID overlays and it did not wash out afterwards.

## Finding 8 - the surviving style is EUR 358bn of stage-2 classification

Across the 126 banks with at least four quarters, the residual style that survives the attack
runs from -3.96 pp at the tenth percentile to +3.72 pp at the ninetieth, a 7.68 pp spread on
a mean stage-2 share of 9.50 pp. Priced on the 105 banks reporting at 2025-06: if every bank
applied the median style to its own book, EUR 188,724m would leave stage 2 and EUR 168,825m
would enter it, a gross reallocation of EUR 357,549m, 23.2 per cent of the EUR 1,544,083m
stage-2 stock. That is the supervisory-comparability number, and it is computed on the
attacked residual, not on the raw dispersion.

## Finding 9 - no template redefinition is detected, but the test is weak by construction

The SDD publishes an official item concordance across every exercise. Audited in
`01_ingest.py`: the five-digit item suffix this pipeline keys on is identical to the 2025
item for all 288 to 329 concorded items in every exercise from TR2019 to TR2024, zero
mismatches. Mismatches begin only at TR2018 (5), TR2017 (5), TR2016 (6) and become total at
TR2015 (229 of 229), which bounds any future backfill.

The six vintages tile the timeline with no overlapping reference date (22 dates, none in two
exercises), so no restatement comparison is possible. The seam test is therefore the only
direct check: across 501 seam steps the median absolute quarter-on-quarter move in the
stage-2 share is 0.355 pp against 0.506 pp across 1,664 within-vintage steps
(Mann-Whitney p = 0.0001), so seam moves are if anything smaller and no break is detected.
The test is weak by construction and this is recorded rather than glossed: every seam is the
same calendar step, June to September, so the seam indicator is perfectly collinear with
quarter seasonality and the test can only fail to find a break. What the seams do carry is
population churn: the median symmetric difference in the reporting bank set is 0.099 at
seams against 0.029 within vintages, so bank entry and exit is concentrated at exercise
boundaries and any level series must be read on a fixed bank set.

## Finding 10 - the TE2025 by-class cross-section validates the panel measure

The 2025 exercise is the only vintage publishing the full stage split by exposure class, so
the core-lending stage-2 share can be computed directly rather than proxied. On 426
bank-quarters over 108 banks: the median stage-2 share on non-financial corporate and
household lending is 9.28 per cent against 7.52 per cent on all counterparties, confirming
that the whole-book denominator does dilute the level; but the cross-bank ranking is barely
affected (Spearman 0.911 between the core and whole-book measures, 0.856 between the core
measure and the panel's tr_oth measure), and the IQR is similar (6.72 pp core, 6.18 pp whole
book). Computed on the true core-lending measure over those four quarters the style share is
0.939 (sigma_mu 9.39 pp, sigma_eps 2.40 pp), higher than the panel baseline, which is
consistent with the dilution channel being a level effect rather than a ranking effect. Four
quarters is too short a window to attack, so this stands as validation of the measure, not
as an independent estimate of style.

---

## Provenance, caveats and known limits

- Data. Six EBA EU-wide transparency exercise vintages (2020 autumn, 2021, 2022, 2023, 2024,
  2025) downloaded open from eba.europa.eu on 2026-07-20, no registration anywhere in this
  candidate. Byte counts, sha256 and source URLs in `data/raw/DATA-MANIFEST.md`. The stage
  panel is tr_oth items *21019 and *21029 (gross carrying amount and accumulated impairment
  on loans and advances at amortised cost, by stage). Portfolio and quality controls are
  tr_cre items *20605, *21301, *20502, *20603, *20613 and *20703. Capital is tr_oth *20140.
- Sample construction. One row per LEI and reference date; no reference date appears in two
  vintages, so no de-duplication rule was needed and no restatement was applied. Rows require
  a positive total of stage 1, 2 and 3 gross carrying amounts; all 2,343 surviving rows have
  a stage-2 share inside [0, 1], so no observation is trimmed for the headline. Variance
  components use banks with at least four quarters (126 of 142 banks, 2,311 of 2,343 rows).
- Two measurement scopes are mixed and the gap is measured, not assumed. The stage panel is
  amortised cost only; the tr_cre controls cover loans at amortised cost and fair value. The
  ratio of the two totals has median 0.9948 with a fifth percentile of 0.7096, so the mix
  controls are proxies for the amortised-cost book, not identities, and a bank with a large
  fair-value loan book is measured with more error.
- Thin and unusual cells. 49 banks contribute fewer than 16 quarters, 359 bank-quarters in
  all, and they carry a disproportionate share of the raw dispersion: the raw standard
  deviation of the stage-2 share is 0.0723 on the full panel and 0.0498 on the 93 banks with
  at least 16 quarters. On that continuously reporting core the attacked style share falls to
  0.318 (sigma_mu 1.84 pp, F = 10.9; bootstrap composition range 0.104 to 0.288). This is the
  deepest single cut, but it is NOT the floor: the v2 envelope below shows the crossed cuts go
  lower, to 0.128 at S4. It also sits below the full-panel jackknife lower confidence
  limit of 0.379, so it is a sample-composition effect and not sampling error restated. The
  split-half r of 0.257 (p = 0.013) originally reported for this cut was a pooled-first-stage
  figure carrying the leak of correction A and is superseded: the v2 recomputation under the
  corrected per-half estimator gives 0.4637. Other one-at-a-time cuts are milder: banks with
  at least half the book in core lending give 0.528, banks with a loan book above EUR 10bn
  give 0.515, and winsorising the stage-2 share at the 1st and 99th percentiles gives 0.463.
- Specialised institutions are in the panel and they matter. Morgan Stanley Europe Holding SE
  reports a mean stage-2 share of 67.6 per cent with 1.2 per cent of its loans and advances
  in non-financial corporate or household lending; Volkswagen Financial Services AG reports
  58.1 per cent with 94.3 per cent core lending over its four quarters; Kommuninvest Grupp
  reports 0.0 per cent across all 22 quarters. These are correct readings of the published
  data, not errors, and any level statistic on this panel is a statistic about a universe
  that includes them.
- What the design cannot support. It cannot separate persistent staging policy from
  persistent portfolio characteristics that the published mix categories capture, because
  those categories are 90.6 per cent between-bank by variance; the attacked figure is a lower
  bound and the unconditional figure an upper bound. It cannot attribute the surviving
  component to discretion as opposed to unobserved portfolio risk, since the transparency
  exercise publishes no loan-level or PD-level detail. It cannot test capital-management
  motives properly, because bank-level SREP requirements are not published, so no true
  headroom variable exists. It cannot observe stage flows, only stocks, so "stage-2 inflow"
  in the proposal is measured as a change in a stock and any within-quarter round trip is
  invisible. There is no counterparty-country by stage split in any vintage, so RQ1's
  original country-by-sector conditioning cell does not exist, exactly as the Stage-0 gate
  recorded. UK banks leave after the 2020 autumn exercise (6 GB banks at 2020-03 and 2020-06,
  none thereafter), so the UK arm remains a comparison layer and not a panel.
- Regime windows are an analyst choice, fixed before estimation in `code/common.py`, and the
  EBA publishes no regime label.
- Determinism. SEED=0 throughout; the only stochastic elements are the bank-cluster bootstrap,
  the randomisation nulls and the cross-validation folds, all drawn from a seeded generator or
  a deterministic splitter. The full pipeline re-runs end to end in about 43 seconds including
  `06_redteam_fixes.py` and reproduced identical figures on a second run.

---

## Red-team corrections

An adversarial verifier checked 218 claims and returned five confirmed failures. All five are
computed in `code/06_redteam_fixes.py` and written to `results/redteam_fixes.json`. Two of the
five change a headline number, one withdraws a claim, one adds an uncertainty the paper did not
have, and one is a pair of description errors. None of them overturns the paper's finding, and
one of them makes it slightly stronger.

### A. The look-ahead leak in every split-half figure

`04_attack.py` line 161 and `05_support.py` line 168 fit the first stage by pooled OLS on all
22 quarters and restrict only the AVERAGING of residuals to each half. The 53 control
coefficients used to build style_h1 are therefore estimated partly on second-half data, so the
assurances that nothing in the second half informs the first-half estimate and that nothing
looks ahead were both literally false as the code stood, and both were withdrawn. Recomputed two ways: (i) first stages
fitted separately within each half, using only that half's rows and that half's imputation
medians; (ii) a first stage fitted on the first half alone whose control coefficients are then
applied out of sample to the second half, with the second half's own quarter means removed
afterwards, a step that uses no bank identity and so cannot carry a bank's own second-half
position into its estimate.

| spec | published, pooled first stage | (i) per-half first stages | (ii) H1 first stage applied OOS to H2 |
|---|---:|---:|---:|
| S0 quarter effects only | 0.918 | 0.918 | 0.918 |
| S3 both confounds (the attack) | 0.591 | 0.612 | 0.623 |
| S4 plus home-supervisor effects | 0.458 | 0.586 | 0.409 |

S0 is identical under all three because a quarter-dummy first stage is exactly within-quarter
demeaning, so no information can cross the split; that identity is the check that the corrected
estimator is doing what it claims. At S3 the leak was DEFLATING and the published 0.591 was
conservative, which is the direction the verifier expected and it is confirmed: the corrected
figures are 0.612 (Spearman 0.562) and 0.623 (Spearman 0.554), both on the same 106 banks. The
verifier's expected magnitude of about 0.76 for variant (ii) is NOT reproduced. 0.623 is what
the estimator gives, and it is not an artefact of the quarter-demeaning convention: leaving the
second half in levels instead gives 0.623 as well. 0.612 is adopted as the headline persistence
number because per-half first stages are the cleaner statement of the claim being made.

S4 is the one place where the direction depends on the variant, and it is reported rather than
resolved. Per-half first stages give 0.586, well above the published 0.458, because 29
home-supervisor dummies fitted within a half absorb less than the same dummies fitted on the
pooled panel. Applying the first half's supervisor coefficients out of sample to the second
half gives 0.409 (Spearman 0.337, p = 0.00042), below the published figure, because those
coefficients transfer poorly. Both remain far outside the null in D. The honest statement is
that the S4 out-of-time correlation is between 0.41 and 0.59 depending on how the supervisor
effects are estimated, and no single figure should be quoted for it.

The predictive test of Finding 4 was re-run on a style built from an H1-only first stage, so
that the no-look-ahead assurance is true of the code and not only of the averaging step. Same
sample of 675 bank-quarters and 102 banks: the style coefficient moves from +0.0083 (s.e.
0.0180, p = 0.646) to +0.0103 (s.e. 0.0174, p = 0.554), with the minimum detectable effect per
standard deviation moving from 0.159 pp to 0.143 pp. The null is unchanged.

The split-half figures for the robustness cuts in the caveats below, including the 0.257 on the
continuous-reporter core, were NOT recomputed under the corrected estimator at this round and
remained pooled-first-stage figures. The v2 round closed this: the corrected per-half figure for
the continuous-reporter core is 0.4637 (see the v2 addendum), so the expectation of conservatism
is confirmed for that cut and the 0.257 is superseded.

### B. A confidence interval on the headline

The paper reported no uncertainty on the style share at all. A delete-one-bank jackknife over
all 142 banks in the panel, re-running the full two-stage estimation on each of the 142
leave-one-out samples:

| spec | style share | jackknife s.e. | 95 per cent interval | min and max leave-one-out |
|---|---:|---:|---|---:|
| S0 quarter effects only | 0.8652 | 0.0849 | 0.699 to 1.032 | 0.783 to 0.876 |
| S3 both confounds | 0.5514 | 0.0882 | 0.379 to 0.724 | 0.482 to 0.568 |
| S4 plus home-supervisor effects | 0.4747 | 0.1108 | 0.258 to 0.692 | 0.384 to 0.491 |

The S0 upper limit exceeds the parameter's upper bound of one, which is what a normal-approximation
interval does to a variance ratio near the boundary; it is reported as computed rather than
truncated silently.

S3 and S4 are NOT statistically distinguishable. Because the two estimates use every observation
in common, the correct test is a jackknife on the difference rather than a comparison of two
marginal intervals: the difference is 0.0767 with a jackknife standard error of 0.0581, z = 1.32,
p = 0.187, and a 95 per cent interval of -0.037 to 0.190 that contains zero. The naive
independent-sample standard error would have been 0.142, so treating the two as independent
would have understated the precision, and even that comparison fails to separate them. The S3
lower confidence limit of 0.379 falls below the S4 point estimate of 0.475, and the two
intervals overlap over their whole upper and lower ranges respectively.

Two consequences for how the ladder is quoted. The gap between S3 and S4 cannot be described as
a measured reduction; it is within noise, and the correct reading of S4 is that absorbing
supervisor effects does not detectably change the persistent component rather than that it
lowers it. And the 0.318 of the continuous-reporter cut sits below the S3 lower confidence
limit of 0.379, so that cut is a genuine sample-composition effect and not a restatement of
sampling error.

### C. What the persistence comparison actually shows

The style share is lambda = sigma2_mu / (sigma2_mu + sigma2_eps), so an ordering across measures
can be produced entirely by the transitory denominator. The earlier Table 3 reported sigma_mu /
mean and omitted sigma_eps / mean, and the omitted column is the one that carries the result.
Computed on the same trimmed samples with the same MIX controls, the four measures the claim
compared:

| measure | mean | lambda after portfolio | sigma_mu | sigma_eps | sigma_mu / mean | sigma_eps / mean |
|---|---:|---:|---:|---:|---:|---:|
| stage-2 share | 9.42% | 0.613 | 3.81 pp | 3.03 pp | 0.405 | 0.322 |
| performing but past due 30-90 days | 0.29% | 0.392 | 0.16 pp | 0.20 pp | 0.547 | 0.682 |
| non-performing ratio | 3.00% | 0.314 | 1.57 pp | 2.32 pp | 0.525 | 0.775 |
| stage-3 share | 2.90% | 0.282 | 1.52 pp | 2.42 pp | 0.524 | 0.837 |

The mean relative transitory term across the three objective measures is 0.765 against 0.322 for
the stage-2 share, a factor of 2.37. Two counterfactuals settle it. Assign the stage-2 share the
objective measures' mean relative noise and its style share falls from 0.613 to 0.219, which is
below all three of them. Assign each objective measure the stage-2 share's relative noise and
they rise to 0.743, 0.726 and 0.726, all above the stage-2 share's own 0.613. The ordering
reverses completely in both directions, so it is a statement about the denominator.

Verdict: YES, the stage-2 share is simply a smoother quarterly series than the past-due and
non-performing ratios once each is scaled by its own mean, and the "roughly twice as persistent"
claim is withdrawn. The defensible replacement is that a bank's rank in the stage-2 distribution
is markedly more stable over time than its rank in the objective deterioration distributions,
which is a comparability claim and is what the out-of-time split-half correlation measures
directly. Relative to its own mean the stage-2 share's persistent component is SMALLER than the
objective measures', 0.405 against 0.52 to 0.55, and the paper must not imply otherwise. In
absolute percentage points both components of the stage-2 share are larger than the objective
measures', because its mean is three times theirs; the normalisation by the mean is what makes
the comparison relative, and on that normalisation the paper loses the persistent-component
argument and keeps only the noise argument.

### D. The correct null for the split-half correlation

The abstract benchmarked a split-half r of 0.591 against a null 95th percentile of 0.012. That
0.012 is the null for the STYLE SHARE, a variance ratio truncated at zero whose null median is
exactly 0.000 by construction of the estimator. A Pearson correlation on about 106 bank means
has a null centred on zero with a standard deviation near 1 / sqrt(n - 3), roughly 0.098, so the
two numbers are two orders of magnitude apart in scale and the juxtaposition was meaningless.

The correct null, built by shuffling bank labels within each reference date on the S3 residuals
and re-running the same split-half estimator, 1,000 draws:

| residual set | observed r | null median | null 95th pct | null 99th pct | null max | null s.d. |
|---|---:|---:|---:|---:|---:|---:|
| per-half first stages (corrected) | 0.612 | -0.003 | 0.172 | 0.246 | 0.324 | 0.100 |
| pooled first stage (as published) | 0.591 | -0.002 | 0.164 | 0.230 | 0.276 | 0.101 |

Zero of 1,000 draws reached the observed value in either case, giving an empirical one-sided
p below 0.001. The corrected statement is available and clean: a split-half correlation of
0.612 against a randomisation null whose 95th percentile is 0.172 and whose maximum over 1,000
draws is 0.324. The observed null standard deviation of 0.100 matches the 0.098 that the
analytic approximation predicts, which is the check that the shuffle is doing what it should.

### E. Two description errors

(i) The minimum detectable effect of 0.159 pp was divided by the trimmed full-panel mean stage-3
share of 2.90 per cent to yield the withdrawn "about 5 per cent of the stage-3 level" description.
The minimum detectable effect is estimated on the 675-observation second-half evaluation sample,
whose own mean stage-3 share is 2.20 per cent. The corrected figure is 7.2 per cent, not 5.5 per cent. Expressed against
the outcome's own dispersion, which is the scale-free version and the one that should lead, the
outcome has a standard deviation of 0.604 pp in that sample and a mean of -0.020 pp, so the
minimum detectable effect is 0.263 of one standard deviation of the outcome.

(ii) `05_support.py` prints `ev.Period.min()..max()`, which are the BASE observation dates, and
both RESULTS and the manuscript described them as target dates. The outcome is measured four
quarters after the base date. Base observation dates run 2022-12 to 2024-06; target dates run
2023-12 to 2025-06. Both ranges are now stated wherever the sample is described.

### What the verifier missed or got wrong

- The expected magnitude in (A) is wrong. The verifier expected roughly 0.76 for the H1-fitted
  out-of-sample variant at S3. The estimator gives 0.623, and the alternative convention that
  leaves the second half in levels gives 0.623 as well, so the discrepancy is not a convention
  artefact. The direction the verifier identified is confirmed; the magnitude is not.
- (A) at S4 is not a single number. The verifier asked for both variants at S0, S3 and S4 without
  anticipating that they would straddle the published figure at S4, 0.586 against 0.409. That
  specification's out-of-time correlation should not be quoted as a point at all.
- (B) needed a jackknife of the DIFFERENCE, not two marginal intervals. S3 and S4 are estimated
  on the same rows, so their errors are strongly positively correlated; the jackknife standard
  error of the difference is 0.058 against a naive independent-sample 0.142. Comparing the two
  marginal intervals would have understated the precision by a factor of 2.4 and would still have
  reached the same conclusion, but the reasoning would have been wrong.
- (C) has an absolute-versus-relative wrinkle the brief did not flag. In absolute percentage
  points the stage-2 share has both a LARGER persistent component and a LARGER transitory
  component than the objective measures. The reversal is a property of normalising by each
  measure's own mean, which is the normalisation Table 3 already used. The claim is withdrawn on
  the table's own terms, but a reader who prefers absolute units would not see the reversal, and
  that is stated rather than suppressed.
- The randomisation null of 0.012 is correctly described in RESULTS as a null for the style
  share; only the manuscript's abstract and conclusion attach it to the split-half correlation.
  The defect is a manuscript defect, not a pipeline defect.
- Not corrected at this round, and recorded then as an open limitation: the split-half
  correlations in the four robustness cuts, including the 0.257 that the continuous-reporter
  row reported, remained pooled-first-stage figures carrying the same leak. Closed in the v2
  round: the corrected per-half figure for the continuous-reporter core is 0.4637 and the
  0.257 is superseded (v2 addendum below).

---

## Protocol v2 addendum: independent adjudication and the specification envelope (2026-08-08)

An independent ANALYST ran the adversarial v2 protocol against `attacks/ATTACK-REGISTER-V2.md`
(register written blind to the code), then derived the full specification envelope with the
shared tool `candidate_space.py`. Scripts in `code/v2/`, machine outputs
`results/v2_results.json` and `code/v2/envelope.json`, run records `attacks/V2-RUN.md` and
`attacks/ENVELOPE-CHECK.md`. The v2 engine reproduced ten published anchors to within 1e-6
(S3 0.551391, S4 0.474739, T >= 16 cut 0.317738, split-half 0.6116, AUC delta -0.0058,
reallocation 23.16 per cent, and four others), on a basis estimator verified to 1.2e-14
against the published routine.

### The envelope: the published interval was a star range and is withdrawn at both ends

The published interval (0.318 to 0.865, since withdrawn) was the extreme of 11 of the 144
cells the paper's own code defines: the ladder varied on the full panel only, each cut applied
at S3 only. The full product of the code-derived dimensions (6 specs x T in {4, 16} x core
cut on or off x EUR 10bn cut on or off x tail in {0, 0.001, 0.01} = 144 cells, all
admissible, all evaluated) gives:

| extreme | value | winning cell | diagnostics |
|---|---:|---|---|
| minimum | 0.1276 | S4, T >= 16, w_core >= 0.5, gca_tot >= EUR 10bn, untrimmed | 80 banks, 1,663 obs, sigma_mu 0.99 pp, F = 4.04 on (79, 1486), p ~ 7e-27 |
| maximum | 0.8822 | S2, all reporters, gca_tot >= EUR 10bn, untrimmed | 103 banks, 1,997 obs, sigma_mu 6.78 pp, F = 146.2 |

27 of 144 cells sit below 0.318 and 10 above 0.865; 24 of the 48 confound-admissible (S3/S4)
cells fall below the old floor and 12 below the register's 0.230 noise bar. Certified
sub-space bounds: S3 only, 0.260 to 0.553 (floor cell T >= 16 with w_core >= 0.5 and
gca_tot >= 10bn: 80 banks, 1,663 obs, F = 8.29); S3 or S4, 0.128 to 0.553. The ten lowest
S3/S4 cells all keep 80 to 93 banks, so the breach is not a multiplicity artefact. Data-derived
T support (named cells, identical estimator): S3 gives 0.2741 at T >= 18, 0.2686 at T >= 20,
0.2232 at T >= 22 (79 banks, 1,738 obs, F = 7.3); S4 gives 0.1881 at T >= 16, 0.1497 at
T >= 18, 0.1268 at T >= 20 and 0.1079 at T >= 22 (F = 3.66). Any quoted floor must name its
space: 0.128 bounds the code-derived product space, 0.108 the pre-identified T-support
extension. The qualitative headline survives everywhere: the smallest F in the whole space is
4.04, so no cell accepts the null of no persistent bank component. The manuscript now carries
0.128 to 0.882 with winning cells.

### Adjudicated attack verdicts (each attack carried two positive controls)

- A1 (grid minimum): claim-true control FAILED, pre-specified fallback invoked; SURVIVES
  mechanically but the fallback is degenerate (a quarter of claim-true draws hit an exact zero
  minimum), so the verdict carries no information. The decisive evidence is the named cells
  above and the envelope.
- A2 (bank deletion): both controls passed, admissible. WEAKENED. Greedy deletion takes the
  split-half correlation (n = 106) from 0.6116 to 0.2265 after 6 deletions, below the 0.172
  null at the 9th (0.1379), and to 0.0814 after 11 (10 per cent). The style share (n = 126)
  falls only to 0.3055 after 7 and 0.2220 after 13, never approaching its 0.012 null. The
  manuscript now reports the deletion curve beside the correlation.
- A3 (level-noise relation): INADMISSIBLE (claim-true control failed; the fitted relation's
  residual sd of 0.715 in logs cannot resolve the effect). Claim untested. Descriptive: the
  stage-2 share's sigma_eps/mean of 0.306 sits at studentised +0.287 against the fit, if
  anything noisier than its level predicts, consistent with the Section 5.6 qualification.
- A4a (attenuation): INADMISSIBLE (claim-false construction cannot be claim-false at high
  reliability). Descriptive: analytic reliability 0.9065 corrects the 0.26 SD MDE to 0.287;
  empirical Spearman-Brown reliability 0.678 (from split r = 0.513) corrects it to 0.384. The
  manuscript now quotes 0.29 to 0.38 in construct units.
- A4b (AUC delta uncertainty): INADMISSIBLE (register width threshold 0.05 unreachable: a pure
  noise feature gives width 0.015). Descriptive: bank-clustered bootstrap of the observed
  -0.0058 delta gives [-0.0561, +0.0560], width 0.1121, 56.8 per cent of draws negative. The
  manuscript now quotes the interval and words the claim as no contribution, not measured cost.
- A5 (repricing): INADMISSIBLE (route (ii) conflates population change with style input: only
  49 of the 105 pricing banks are in the winning cell). Descriptive: full-panel S4 style on
  all 105 banks gives EUR 384,828m, 24.9 per cent of the EUR 1,544,083m stock, ABOVE the
  published 23.2 per cent. The manuscript now scopes the pricing to the full-panel attacked
  residual and states that the interval floor cannot be priced on this design.

### Repairs of findings M and N

- M: the 0.257 split-half for the 93-bank cut (abstract and conclusion) was the
  pooled-first-stage figure carrying the look-ahead leak. Recomputed under the corrected
  per-half estimator (`code/v2/08_repairs.py`): S3 gives 0.4637 at T >= 16, 0.4645 at T >= 18,
  0.4748 at T >= 20, 0.3930 at T >= 22; S4 gives 0.3729 at T >= 16 and 0.1496 at T >= 22,
  the last below the 0.172 null. The manuscript now carries 0.464 and reports the S4 deep-cut
  failure.
- N: Table 2 printed a single split-half figure for the S4 row while Section 5.5 forbade one.
  The cell now prints both constructions, 0.586 / 0.409.

Verdict for the paper: the envelope replaces the published interval; the persistent component
itself is confirmed in every cell; A2's WEAKENED verdict and the A4/A5 descriptive
uncertainties are disclosed in the manuscript; A3, A4 and A5 claims are recorded as untested
rather than validated.
