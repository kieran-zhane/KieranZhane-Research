# UK-M4 RESULTS — transition-specific calibration by calendar regime (v3, corrected panel)

All numbers below are produced on the **v3 panel**, built with the corrected state rule
(see "Defect found and corrected" at the end). Sources: `code/03_calibration_gse.py`
(93.7s), `code/04_composition_attack.py` (34.7s), `code/05_spatial_loss.py` (153.7s), all
SEED=0, all reading `ukm4_parts_v3/panel.parquet`: **45,643,356 monthly transition rows
from 856,000 sampled loans across all 107 origination quarters (1999Q1-2025Q3)**, states
derived from the raw SFLLD performance files by `01_extract_states.py` and
`02_build_panel.py`. Machine-readable: `results/calibration_by_regime.json`,
`results/composition_attack.json`, `results/spatial_loss.json`,
`results/transition_counts.json`.

Design: three model families (multinomial logistic hazard, gradient boosting, MLP hazard)
fitted ONLY on calm-era transitions (destination month <= 200612), one fifth of calm loans
held out by loan-id hash as an in-distribution control, then scored out-of-time on each
later calendar regime. No later-regime row enters training or calibration.

Protocol-v2 note (2026-08-08). This file remains the numeric record of the original run.
Interpretive sentences overturned by the red team of 2026-07-22 and by the v2 adjudication
(attacks/V2-RUN.md, attacks/ENVELOPE-CHECK.md) are restated in place below under an explicit
WITHDRAWN marker rather than deleted; the numbers stand. The manuscript's corrected claims
supersede any sentence so marked.

---

## Finding 1 (headline) — pooled calibration passes while transition-specific calibration fails
WITHDRAWN as the paper's organising headline (red team 2026-07-22; register D9): the pooled
figure is a top-label confidence error, the conditional figure a rare-cell index, so the ratio
is rhetorical, not measured; manuscript Appendix B records the retraction. Numbers stand.

Pooled confidence-ECE per regime, all three families, says the models survive:

| model | calm ctrl | gfc | post_gfc | covid | rate_shock | post |
|---|---:|---:|---:|---:|---:|---:|
| multinomial hazard | 0.0039 | 0.0050 | 0.0041 | 0.0389 | 0.0079 | 0.0189 |
| gradient boosting | 0.0071 | 0.0086 | 0.0114 | 0.0496 | 0.0105 | 0.0134 |
| MLP hazard | 0.0036 | 0.0041 | 0.0129 | 0.0468 | 0.0103 | 0.0072 |

Every entry is at or below 0.05, the range a conventional validation would call well
calibrated. The transition-specific audit on the same predictions, same rows, contradicts
this. GBM realised frequency / mean predicted probability / ICI:

| transition | calm ctrl | gfc | post_gfc | covid | rate_shock | post |
|---|---|---|---|---|---|---|
| CURRENT->D30 (0->1) | .0074/.0097/**.0043** | .0086/.0090/**.0051** | .0059/.0079/**.0058** | .0042/.0081/**.0052** | .0051/.0074/**.0049** | .0049/.0081/**.0051** |
| D90->CREDIT_EVENT (2->5) | .0399/.0119/**.0508** | .0294/.0098/**.0386** | .0323/.0086/**.0404** | .0057/.0184/**.0240** | .0090/.0188/**.0275** | .0107/.0179/**.0282** |
| D90->FORB_MOD (2->3) | .0002/.0000/– | .0001/.0000/**.0001** | .0221/.0000/**.0221** | .1875/.0000/**.1875** | .1542/.0000/**.1542** | .2036/.0000/**.2036** |
| FORB_MOD->CURRENT (3->0) | .7586/.6766/– | .7870/.6563/**.2221** | .2690/.7813/**.5834** | .0955/.8779/**.7958** | .1465/.8193/**.7064** | .1566/.7856/**.6737** |
| FORB_MOD->D90 (3->2) | .0115/.0027/– | .0595/.0041/**.0606** | .0799/.0062/**.0834** | .0328/.0012/**.0325** | .1063/.0013/**.1061** | .1195/.0016/**.1193** |
| D90->CURRENT (2->0) | .0740/.0350/**.0991** | .0419/.0583/**.0939** | .0324/.0814/**.1071** | .0285/.0956/**.1168** | .0477/.0940/**.1300** | .0440/.1004/**.1315** |

WITHDRAWN interpretive sentence (register D9), kept as the record of what was claimed:
The contrast is the paper. In COVID the pooled statistic reads 0.0496 while the
forbearance-exit transition carries an ICI of 0.7958, a factor of sixteen. The reason is
arithmetic: the pooled statistic is dominated by the current-to-current and
current-to-early-delinquency mass, and CURRENT->D30 is the one transition that never
breaks (ICI 0.0043 to 0.0058 in every regime, including the crisis). A pooled reliability
check on a multistate model reports the reliability of its most frequent transition.

## Finding 2 — the pooled forbearance collapse is the state changing meaning, not behaviour

The named G2 attack decomposes FORB_MOD->CURRENT by the trigger that put the loan-month in
the state. Composition of the state (loan-months):

| regime | mod flag | assistance | deferral | total |
|---|---:|---:|---:|---:|
| calm control | 87 | 0 | 0 | 87 |
| gfc | 2,892 | 0 | 0 | 2,892 |
| post_gfc | 7,411 | 30,367 | 455 | 38,094 |
| covid | 706 | 119,197 | 6,821 | 123,813 |
| rate_shock | 1,394 | 22,159 | 1,787 | 25,086 |
| post | 424 | 6,197 | 504 | 7,113 |

Realised exit-to-current rate, by trigger source:

| source | calm ctrl | gfc | post_gfc | covid | rate_shock | post |
|---|---:|---:|---:|---:|---:|---:|
| modification flag | 0.759 | 0.787 | 0.852 | 0.846 | 0.869 | 0.866 |
| borrower assistance | – | – | 0.122 | 0.064 | 0.054 | 0.053 |
| payment deferral | – | – | 0.659 | 0.774 | 0.815 | 0.845 |
| pooled | 0.759 | 0.787 | 0.269 | 0.095 | 0.147 | 0.157 |

No source collapses. The modification sub-state is stable and mildly rising across every
regime (0.787 in the GFC on 2,892 months to 0.869 in the rate shock on 1,394). The
deferral sub-state is likewise stable and rising (0.659 to 0.845). Only the assistance
sub-state declines, and modestly (0.122 to 0.054). The pooled rate nevertheless falls from
0.787 to 0.095 because the composition of the state inverts: essentially all modification
in the calm era and the crisis, then 96 per cent borrower assistance in COVID.

The interpretation is therefore not that borrowers in forbearance changed their behaviour.
It is that "forbearance or modification" denotes a different economic object in 2021 than
in 2005 [WITHDRAWN as an economic interpretation: the inversion is substantially a recording
change, since the assistance field does not exist before 2014; manuscript 5.1]. A permanent
modification, after which the loan is contractually current, and a
COVID-era payment suspension, which by design runs for many months, are different states
that a single flag-driven label pools. A model calibrated when the label meant the first
and applied when it means the second is miscalibrated by construction, and no
recalibration of the pooled state repairs the conflation; the sub-states must be modelled
separately. This is a measurement-semantics failure, and it is invisible to every pooled
statistic and to every transition-specific statistic that does not decompose the state.

## Finding 3 — a transition absent from the training regime, which recalibration cannot repair

D90->FORB_MOD has realised frequency 0.0002 in the calm era, where the calm-fitted model
correctly predicts 0.0000, and then 0.0221 post-GFC, 0.1875 in COVID, 0.1542 in the rate
shock and 0.2036 after. The pathway is a policy creation, HAMP-era modification followed by
CARES-Act forbearance. Because the calm-calibrated model assigns it a structural zero, its
ICI simply equals the realised rate, and no monotone recalibration of a probability the
model sets to zero can recover it. This is a state-space break rather than drift, and it is
the one finding that is robust to any sub-state definition, since the pathway is absent
from calm training data however the destination state is defined.

The mirror transition behaves the same way: FORB_MOD->D90 rises from 0.0115 in the calm
control to 0.1063 in the rate shock and 0.1195 after, against predictions of 0.0013 to
0.0016 (ICI 0.106 and 0.119). Loans in assistance increasingly roll into serious
delinquency instead of curing.

## Finding 4 — the direction of the error flips by transition

Foreclosure (D90->CREDIT_EVENT) is UNDER-predicted in the model's own era (calm realised
0.0399 against 0.0119 predicted; GFC 0.0294 against 0.0098) and OVER-predicted afterwards
(COVID 0.0057 against 0.0184; rate shock 0.0090 against 0.0188), as moratoria and longer
timelines suppressed completions. Cure from serious delinquency is over-predicted
off-regime throughout (realised 0.0285 to 0.0477 against 0.0940 to 0.1004 predicted, ICI
0.117 to 0.132). A single scalar adjustment cannot fix a model whose errors point in
opposite directions on different transitions in the same regime. All three families show
the same pattern, so the failure is a property of the regime, not of an estimator.
[The final sentence is WITHDRAWN: RED-TEAM-VERIFICATION item 6 records it as false; only the
boosted family shows the described sign flip, and the multinomial never flips. Manuscript 5.3.]

## Finding 5 — regional dependence is measurable but not exploitable

Population-weighted SD of per-state calibration residuals (states with at least 200
at-risk rows):

| transition | calm ctrl | gfc | post_gfc | covid | rate_shock | post |
|---|---:|---:|---:|---:|---:|---:|
| 0->1 | 0.0011 | 0.0012 | 0.0006 | 0.0008 | 0.0005 | 0.0007 |
| 2->5 | 0.0135 | 0.0173 | 0.0157 | 0.0146 | 0.0144 | 0.0131 |

For the high-volume early-delinquency transition the cross-state dispersion is smaller than
the population-level bias itself and the extreme "states" are small territories (GU, VI),
so geography is calibration noise. For foreclosure there is genuine dispersion of about
0.015, comparable to the population bias, with the largest residuals in large foreclosure
markets (TX +0.053, MI +0.065, CO -0.062, HI -0.065).

The A/B test settles whether that dispersion is usable. Adding a property-state one-hot to
the gradient-boosted model, same training rule, changes out-of-regime ICI by -0.0007 to
-0.0013 on 0->1 (negligible improvement) and by +0.113 to +0.161 on 2->5, making the
foreclosure transition three to six times WORSE calibrated (ICI 0.024-0.051 rising to
0.141-0.202). [The "three to six" multiple is superseded: with the in-sample control value
excluded from the base range the factor is roughly four to seven, as the manuscript's
Section 5.6 now states.] The sparse cell has only 73 to 7,894 events spread over 54 states,
so per-state effects overfit. Regional dependence is real and measurable, but naive regional
controls degrade the thin high-severity transition out-of-regime, which is why the design
treats geography as a controlled component rather than a lever.

## Finding 6 — calibration failure carries to portfolio loss, and aggregate loss hides it

Realised credit-event loss rate against the loss implied by each model's predicted
credit-event hazard and a calm-era severity anchor (0.2201, from 802 calm credit events):

| regime | at-risk loans | realised rate | GBM predicted | factor | realised severity |
|---|---:|---:|---:|---:|---:|
| calm_pre (in-sample) | 247,085 | 0.00037 | 0.00364 | 9.96 | 0.163 |
| gfc | 249,136 | 0.00517 | 0.00504 | 0.98 | 0.422 |
| post_gfc | 451,732 | 0.00639 | 0.00861 | 1.35 | 0.442 |
| covid | 269,412 | 0.00007 | 0.00773 | 105.4 | 0.253 |
| rate_shock | 250,717 | 0.00013 | 0.00627 | 48.1 | 0.290 |
| post | 233,918 | 0.00001 | 0.00209 | 413.8 | 0.067 |

The crisis columns are the instructive ones. Aggregate predicted loss in the GFC is within
2 per cent of realised for the boosted family only: the GFC aggregate factor is 0.976 for
GBM, a 2.43 per cent gap, against 1.123 for the multinomial and 0.696 for the MLP
(spatial_loss.json, arm2 by_regime gfc), so the near-cancellation is family-specific. Read
naively it suggests a model that survived the crisis. It did not: the
frequency channel over-predicts credit events by roughly a factor of two while the severity
anchor under-states realised severity by roughly the same factor (0.422 realised against
the 0.2201 calm anchor), and the two errors cancel. In the modern regimes nothing cancels
and the over-prediction is one to two orders of magnitude, because moratoria and forbearance
broke the mapping from serious delinquency to a completed loss.

---

## Provenance, caveats and known limits

- The calm_pre factor of 9.96 is partly in-sample and is inflated by a GBM-specific
  over-weighting of the near-zero direct CURRENT->CREDIT_EVENT hazard summed over long
  at-risk histories (count factor 5.5x for GBM against 1.2x for the multinomial and 0.8x
  for the MLP). All three families are reported so the artefact is visible. It does not
  affect the out-of-time comparisons, which are the paper's claims.
- Modern-regime credit events are thin (COVID 122 events, rate shock 214, post 73 in the
  2->5 reservoir). The DIRECTION of the loss over-prediction is robust across all three
  families; the exact multiples in COVID, rate shock and post are not, and are reported as
  orders of magnitude rather than point estimates.
- Loss realisation is right-censored for recent vintages: a 2023 loan that will eventually
  produce a loss has not yet done so, which contributes to the small realised rates in the
  last three rows independently of any policy effect. The GFC and post-GFC rows, which are
  fully matured, carry the weight of the cancellation argument.
- The calm-control FORB_MOD cells are thin (87 loan-months, since active assistance is rare
  before 2007), so the GFC row (2,892 months) is used as the early comparison throughout
  Finding 2 rather than the calm control.
- The MLP is capped at 40 iterations and did not fully converge; it is reported for
  agreement of pattern across families, not as a tuned benchmark.
- Training uses 618,199 subsampled rows (the dominant current-to-current cell kept at 8 per
  cent with a compensating weight; the MLP prior-corrected at prediction).
- The panel samples 8,000 loans per origination quarter under a quarter-dependent seed. The
  rule reproduces byte-identically, but point estimates on a full licensed download could
  differ from these sample figures.
- Regime windows are an analyst choice, fixed ex ante and documented; Freddie Mac publishes
  no regime label.

## Defect found and corrected (recorded because it shaped the results)

The G2 composition attack was run against the v2 panel and returned an exit rate of exactly
0.000 for the deferral sub-state in every regime. Attacking that implausible number found a
defect in our own state rule rather than in the data or the models. FORB_MOD was entered
when `payment_deferral_flag` was in {Y, P}, but 'P' denotes a deferral in a PRIOR period,
exactly as `modification_flag` 'P' does, which we had already excluded, and it is
near-permanent once set. Measured on the 2020Q2 performance file: 'P' outnumbers 'Y' by
290,198 to 10,100 loan-months; the flag clears for only 5.7 per cent of flagged loans; and
87.5 per cent of post-set flagged loan-months carry delinquency status 0, meaning the
servicer records the loan as current while our rule recorded it as in forbearance. The rule
therefore trapped performing loans in the state and manufactured the zero exit rate, and
because deferral-triggered months were 89 per cent of the modern state, it also inflated the
pooled collapse that the first draft of Finding 1 reported (0.011 in the rate shock under
the faulty rule against 0.147 once corrected).

The rule now admits only a current-period 'Y'. Verified on 2020Q2: FORB_MOD loan-months fall
from 3,653 to 1,347, of which 2,028 are correctly reclassified as current, and the deferral
sub-state's exit rate becomes 0.659 to 0.845, in line with the modification sub-state rather
than an absorbing artefact. The entire panel was rebuilt (v3) and every analysis re-run; no
number from the v1 or v2 panels survives into this file or the manuscript. The diagnostic is
committed as `code/diag_payment_deferral_semantics.py` so the check is reproducible.
