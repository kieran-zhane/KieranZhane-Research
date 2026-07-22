# UK-19 RESULTS - staging style in the EBA transparency panel (G2)

All numbers below are computed by the pipeline in `code/` on the real downloaded EBA
EU-wide transparency exercise CSVs (six vintages, about 782 MB, `data/raw/DATA-MANIFEST.md`).
Nothing is estimated, assumed or carried over from Stage 0.

Scripts, all SEED=0 and deterministic, run in order:
`01_ingest.py` (5.7s, dictionary audit and extraction), `02_panel.py` (0.8s, panel assembly),
`03_headline.py` (3.5s, the named statistic), `04_attack.py` (22s, the confound attack),
`05_support.py` (1.6s, supporting findings).
Machine-readable outputs: `results/ingest.json`, `results/panel.json`, `results/headline.json`,
`results/attack.json`, `results/support.json`.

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
| S3 + BOTH confounds (the attack) | 0.6362 | 3.25 pp | 2.93 pp | 0.5514 | 23.5 | 0.591 |
| S4 + home-supervisor fixed effects | 0.7054 | 2.72 pp | 2.87 pp | 0.4747 | 17.6 | 0.458 |

Attack outcome: WEAKENED, not overturned. The two confounds remove 76.9 per cent of the
persistent between-bank variance in the stage-2 share. The style share falls from 0.865 to
0.551 and the persistent component from 6.76 pp to 3.25 pp. What remains is nowhere near
chance: the F statistic against no bank effect is 23.5 on (125, 2104) degrees of freedom
(p below 1e-300), and a randomisation null that shuffles bank labels within each quarter,
preserving quarter composition and the residual marginal distribution, produces a style
share with median 0.000 and 95th percentile 0.012 over 500 draws, against the observed
0.551. A bank-cluster bootstrap gives a composition range of 0.235 to 0.575 with median
0.434; that median sits below the point estimate by construction, because resampling banks
with replacement shrinks the number of distinct portfolios and lets the near-time-invariant
portfolio controls absorb more style. It is reported as a composition sensitivity, not as
an unbiased interval.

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

| measure | mean | style share, quarter only | style share, after portfolio | sigma_mu / mean |
|---|---:|---:|---:|---:|
| stage-2 share (the classification under study) | 9.42% | 0.852 | 0.613 | 0.405 |
| performing but past due 30-90 days | 0.29% | 0.639 | 0.392 | 0.547 |
| non-performing ratio | 3.00% | 0.592 | 0.314 | 0.525 |
| stage-3 share | 2.90% | 0.547 | 0.282 | 0.524 |
| total coverage ratio | 1.93% | 0.651 | 0.328 | 0.434 |
| stage-2 coverage ratio | 4.24% | 0.867 | 0.703 | 0.475 |
| stage-1 coverage ratio | 0.29% | 0.896 | 0.720 | 0.591 |

Each row is trimmed at its own 0.1 and 99.9 percentiles so that a single reporting artefact
in a ratio with a small denominator cannot drive the comparison; the stage-2 row therefore
runs on 2,340 of the 2,343 observations and its mean reads 9.42 per cent against 9.50 per
cent untrimmed.

Conditional on the same portfolio, the stage-2 classification is roughly twice as persistent
a bank characteristic (0.613) as the objective day-count and regulatory deterioration
measures on those same books (0.28 to 0.39). Two constructions that are pure model output,
the stage-1 and stage-2 coverage ratios, are the most persistent of all (0.720 and 0.703),
which is what one would expect if the expected-credit-loss model itself is a bank trait.

The counterpoint is reported in the same table and must be carried into the paper: relative
to their own means the objective measures are MORE dispersed across banks (sigma_mu / mean
of 0.52 to 0.55) than the stage-2 share (0.405). The stage-2 share is not more dispersed;
it is more persistent. The claim this supports is about the stickiness of classification,
not about its spread.

## Finding 4 - the surviving style predicts nothing about the bank's own stage-3 formation (null, with MDE)

Style is estimated on the first eleven quarters only and scored on the last eleven, so
nothing looks ahead. Outcome: the change in the bank's stage-3 share over the following four
quarters. Sample 675 bank-quarters, 102 banks, targets 2022-12 to 2024-06, quarter effects
and the credit-quality controls included, standard errors clustered by bank.

| regressor | coefficient | s.e. | p | effect per SD | MDE at 80% power, 5% |
|---|---:|---:|---:|---:|---:|
| persistent staging style | +0.0083 | 0.0180 | 0.646 | +0.026 pp | 0.159 pp |
| within-bank deviation from own style | +0.0049 | 0.0113 | 0.665 | +0.016 pp | 0.100 pp |

Both are null. The minimum detectable effects are tight relative to the object: a one
standard deviation move in staging style would have had to shift the four-quarter change in
the stage-3 share by 0.159 pp to be detected, against a mean stage-3 share of 2.90 pp, so
the design can exclude effects larger than about 5 per cent of the stage-3 level per
standard deviation of style.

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
  0.318 (sigma_mu 1.84 pp, F = 10.9, split-half r = 0.257 with p = 0.013; bootstrap
  composition range 0.104 to 0.288). This is the least favourable robustness cut and it is
  the one a referee will run. Other cuts are milder: banks with at least half the book in
  core lending give 0.528, banks with a loan book above EUR 10bn give 0.515, and winsorising
  the stage-2 share at the 1st and 99th percentiles gives 0.463.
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
  the randomisation null and the cross-validation folds, all drawn from a seeded generator or
  a deterministic splitter. The full pipeline re-runs end to end in about 34 seconds and
  reproduced identical figures on a second run.
