# UK-40 attack register, protocol v2

ADVERSARY register under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`, section 2 in
particular. Registered 2026-08-06. Append-only after this line: amendments go at
the foot with a date and a reason and never overwrite what is above.

---

## 0. Blindness declaration

Read to write this register:

- `00-strategy/ADVERSARIAL-PROTOCOL-V2.md` in full
- `00-strategy/WAVE3-VERIFICATION-FINDING.md` in full
- `SPEC.md` in full
- `STAGE0.md`, first 60 lines (verdict, access log, check 1 semantics)
- `RESULTS.md` in full (explicitly permitted by the commissioning instruction)
- `references/VERIFICATION.md` in full (reference-verification report)
- `data/raw/MANIFEST.md`, header block and the list of cached claim windows
- `05-paper-workspaces/UK37-possession-funnels-intl/attacks/ATTACK-REGISTER-MEASUREMENT.md`,
  first 120 lines, for register form only
- `manuscript/MANUSCRIPT.md` in full

Disclosure. `manuscript/MANUSCRIPT.md` is on neither the permitted nor the
forbidden list in the commissioning instruction. It was opened because the claim
inventory to be pruned lives there and nowhere else. It contains no number that
`RESULTS.md`, which is permitted, does not also contain.

Not opened: `code/` in any part, including `04_g2_headline.py`, `05_g2_attack.py`,
`06_g2_support.py` and `g2lib.py`; `results/` in any part, including
`attack.json`, `headline.json` and `support.json`; `data/processed/` in any part.

Nothing was computed. No file under `data/` was read for values.

---

## 1. Diagnosis: the six attacks that could not fail

The paper reports two pre-specified attacks in four applied cuts plus two
combinations, and five construction sensitivities. Six of those tests were
structurally incapable of returning a verdict against the claim they were said to
test. The defect is not carelessness in any one of them. It is one root error
repeated: **the attacks were written against the presumption the paper refutes,
not against the claim the paper makes.** The paper's claim is a null. Every
registered attack removes data or removes variation, which widens the interval,
which preserves the null. A test whose only possible effect is to make the claimed
interval wider cannot contradict a claim of the form "the interval includes zero".

**U1. Leave Hurricane Ian out.** Deletes 92.97 per cent of the RR2.0 claim mass
and 86.45 per cent of the legacy mass, taking the arms from 50,462 / 1,852 to
3,548 / 251. The bootstrap standard error rises from 0.0117 to roughly 0.032 by
construction. A claim of the form "delta AUC is not distinguishable from zero"
cannot be overturned by an operation that multiplies its standard error by
approximately 2.8. Class: **information-destroying test of a null; the falsifying
direction is unreachable by construction.**

**U2. Leave all named events out.** The same defect at greater severity: 1,678 /
172 claims, and the paper's own text concedes the resulting point estimate is
"not distinguishable from zero". This cut is then promoted to the abstract as the
least-favourable cut. It is the cut with the widest interval, so it is the cut
that is most certain to include zero. Class: **as U1, plus the falsification
criterion selects on the statistic's own variance.**

**U3 and U4. The two combinations (reweight plus leave-Ian-out; within-tract plus
leave-Ian-out).** Each inherits U1's deletion in full and adds a restriction on
top of it. They cannot fail for U1's reason, and they add no independent
information because their non-event component was already shown, at U5 and U6, to
move the statistic by less than 0.005. Class: **compositions of an unfailable test
with a null operation.**

**U5. Attack 1, reweighting to pooled state by zone by era.** The reweighting
factors are `w_r(s) = pooled share / regime share`. The same attack reports that
the largest standardised difference between the two books on those three
dimensions is 0.023, 0.040 and 0.072, all far below the 0.10 imbalance threshold.
When every share ratio is within a few per cent of unity, every weight is within a
few per cent of one, and a weighted mean with weights within a few per cent of one
returns approximately the unweighted mean. The attack's own diagnostic proves
before the fact that its adjustment is a near-identity. It moved the statistic by
0.0005. Class: **algebraic near-identity; the adjustment is provably bounded below
the resolution of the thing it is adjusting.**

**U6. Attack 1, within-tract restriction.** Restricting to tracts carrying both
regimes at the 20-contract floor retains 9,726 of 10,802 legacy cells and 50,413
of 50,462 RR2.0 claims. Forty-nine claims out of fifty thousand are removed. The
statistic moves from +0.0161 to +0.0146. This is not a comparison holding
geography fixed; it is the same panel under a different name. Class: **null
restriction; the operation does not change the analysis population.**

Three further defects are not attacks but are the same failure mode and must not
be rebuilt.

**Hand-written candidate set.** The least-favourable-cut rule is applied over the
twelve rows of Table 5. The dimensions the pipeline actually varies are panel
resolution (subcell, tract, block group), contract floor (10, 20, 50), window (W1,
W1x), event deletion (none, Ian, all named), weighting (unweighted, reweighted)
and geographic restriction (all, within-tract): 3 x 3 x 2 x 3 x 2 x 2 = 216
candidate cuts. Twelve were reported and the extremum taken over those twelve.
Protocol v2 rule one forbids exactly this. Note the direction: the truncation
drops the cuts that would have raised the number, that is weakened the reversal,
so the "least-favourable" cut as computed is the cut most favourable to the
paper's thesis.

**MDE as an algebraic identity.** `MDE = 2.802 x se`. Whenever the bootstrap
interval includes zero, `|point| < 1.96 se < 2.802 se = MDE`. The sentence "the
design could see a discrimination gain twice the observed point estimate and there
is none" is therefore true of every null this pipeline can ever produce. It is a
restatement of "the interval includes zero", not evidence about power.

**A claim tested on four units and reported on six.** Table 6 reports Florida,
North Carolina, South Carolina and one pooled row of Texas, Mississippi and Puerto
Rico. The abstract, introduction and conclusion all say the statistic is negative
in "every one of the six sampled states". Three of the six were never evaluated
individually, and the stated reason for pooling them, that each carries few legacy
claims, is the reason their individual estimates would have been the noisiest and
therefore the most likely to be positive.

---

## 2. Prune: what the paper stands on

Ninety-six claims is not a claim set, it is a narrative with numbers in it. Six
claims are kept. Everything else is dropped now, at zero cost, rather than
defended and lost later.

### Kept

- **K1. Regime marker.** On NfipPolicies v3 and NfipClaims v3 the rateMethod value
  `RE` identifies Risk Rating 2.0, first appears in the month of the published
  new-business start, and no other code carries a material share of the
  post-reform book.
- **K2. The bounded discrimination null.** On the W1 overlap panel the difference
  in exposure-weighted claim-class AUC between the two schedules is not
  distinguishable from zero, and the design has power to detect a difference of
  0.05.
- **K3. The pooled positive is not a within-geography phenomenon.** Evaluated
  within geographic units, the difference is at or below zero, and the positive
  pooled value is an aggregation artefact. Reported per state, all six separately.
- **K4. Both schedules rank the same event.** The discrimination each price
  exhibits in the window is carried by coastal surge exposure realised in one
  hurricane, and is not a stable ranking of risk within the same geography.
- **K5. Neither schedule ranks the attritional layer.** On the RR2.0-only
  calibration leg, attritional-claim discrimination does not exceed 0.64 in any
  loss year 2022 to 2025 and the attritional loss ratio is flat across the price's
  own quintiles.
- **K6. The regime marker is a renewal-timing selection margin.** The claims-side
  RR2.0 share exceeds the in-force exposure share in every month of 2022, so
  regime status at loss time is not exogenous to risk.

### Dropped, with the reason

- The sign reversal (-0.0134) and its promotion to the abstract. 172 legacy
  claims, an interval the paper concedes spans zero, and a least-favourable-cut
  rule applied over a hand-written twelve-row list. The defensible statement is
  "no cut produces a difference distinguishable from zero", with no sign claim.
- The tilt statistic T, its two values, its bootstrap intervals and the
  earned-premium reweighting of it. The paper already says it is unstable. A
  statistic that is reported and then disclaimed is a liability with no asset side.
- The 48-fold frequency ratio as a headline number. It is a ratio between two
  books the paper elsewhere says are not comparable; it is arithmetic on K6, not
  independent evidence.
- The four novelty claims of Section 2.6 and the four contributions of the
  introduction ("no prior study ...", "to our knowledge new", "the first out-of-
  sample discrimination metric"). Unfalsifiable by any search that can be run, and
  Section 2.3 already concedes FEMA ran a pre-deployment claims comparison.
- The Dusseau juxtaposition as the paper's "sharpest claim" (Sections 2.3, 6.1,
  abstract framing). `references/VERIFICATION.md` records that the cited article
  carries the publisher's own notice of data and methodological errors under
  post-publication review for a major correction. A headline contrast cannot rest
  on a number under correction. Cite it once, factually, as prior work.
- The W1x window sensitivity. Two additional legacy claims. Decorative.
- The min-10 and min-50 floor sensitivities and the block-group sensitivity as
  separate claims. Folded into K2's robustness statement, reported as a set.
- The Simpson-effect methodological warning stated as a general lesson for "any
  cross-state validation of an insurance price". Keep the finding (K3), drop the
  generalisation to settings not evaluated.
- Section 6.2's epistemic-limit result ("realised losses cannot yet validate a
  modelled-risk price", "the effective number of independent loss events is of
  order one"). This is the paper's most quotable passage and it is an argument,
  not an estimate. Move to discussion, remove from the claim set, and stop
  attaching numbers to it.
- RQ3, the distributional and social-vulnerability arm of `SPEC.md`. Never built.
  Remove from scope in the manuscript rather than leaving it in the research
  questions.
- The decile non-monotonicity detail in Section 5.7.
- All statements of the form "this result holds independently of" (Sections 5.6,
  6.4). Independence was not tested.

### Consequence for the target

The kept set does not support a Journal of Financial Stability paper about whether
the largest climate repricing bought accuracy. It supports a measurement paper:
what an open claims register can and cannot establish about a deployed modelled
price, with a bounded null and one portable selection warning. That is a Climate
Policy paper, one rung down, and it is the honest place on the ladder. If K6 fails
ATT-5, the paper has no portable result and should be reported as a null with a
data limitation.

---

## 3. Admissibility gate binding on every attack in this register

Protocol v2 section 2 requires one control in which the claim is false. On the
wave-3 record that is insufficient: an attack that returns OVERTURNED whatever it
is fed is not an attack either. **Every attack here carries two controls and is
inadmissible until both return as registered.**

- **CONTROL-FALSE.** A construction in which the claim is false. The attack must
  return OVERTURNED.
- **CONTROL-TRUE.** A construction in which the claim is true. The attack must
  return SURVIVES.

Both run through the same code path as the real application with no parameter
changed. Both verdicts are printed beside the real verdict in the results object,
in fields `control_false_verdict` and `control_true_verdict`, with a boolean
`attack_admissible` true only when the first is OVERTURNED and the second is
SURVIVES. An attack returning the same verdict on both controls is deleted and its
claim is reported as untestable, which protocol v2 calls an honest and publishable
limitation. No control failure may be repaired by moving a threshold; the
thresholds in this file are fixed.

Seeds. Every synthetic construction is generated at SEED = 0. Where a control
involves random draws the control verdict is the modal verdict over seeds 0 to 20
inclusive and the per-seed verdicts are printed.

Standing rule, binding on the ANALYST for every number this paper reports. Any
extremum over cuts must be taken over the candidate space enumerated
programmatically from the pipeline's own varied dimensions, and the winning cut
printed beside the number. No candidate list may be written by hand.

Notation, inherited unchanged from `RESULTS.md` section "The statistic named
before the attack": `r_k = P_k / C_k`; `x_k` is exposure in years; `s_c` is the
exposure-weighted mean rate in cell `c`; `y_c` is the claim count; `X_c` is cell
exposure; AUC is the exposure-weighted claim-class AUC of section 4.3; `D` is
`AUC(RR2.0) - AUC(legacy)`; the interval is the 2.5th to 97.5th percentile of a
tract-cluster bootstrap, B = 500, `numpy.random.default_rng(0)`.

---

## 4. The attacks

### ATT-1, for K2. Is the null an absence or a dead instrument?

**Confound.** Cell-level aggregation over a redacted register may destroy the
within-cell price variation that carries any RR2.0 advantage, so the reported null
may be a property of the estimator rather than of the price. The paper's answer,
MDE = 2.802 x se, is an algebraic restatement of the null and carries no
information about power. This attack measures power by injection through the
actual pipeline.

**Computation.**
1. Take the built W1 tract-by-regime panel at the 20-contract floor, unchanged.
2. Define an injected score for the RR2.0 arm only:
   `s_c(lambda) = quantile_transform( (1 - lambda) * rank(s_c) + lambda * rank(y_c / X_c) )`,
   where ranks are computed within the RR2.0 arm, are exposure-weighted average
   ranks with ties averaged, and the quantile transform maps back onto the
   observed distribution of `s_c` so that the score's marginal distribution is
   unchanged. The legacy arm is untouched.
3. For a target gain `D*`, solve for `lambda` by bisection on [0, 1] so that the
   point estimate of `D` computed on the injected panel equals `D*` to within
   0.002. Solve at `D* = 0.033`, `D* = 0.05` and `D* = 0.10`.
4. At each solved `lambda`, run the identical tract-cluster bootstrap, B = 500,
   `default_rng(0)`, and record whether the 95 per cent interval excludes zero.
5. Print `lambda`, `D`, the interval and the exclusion flag for each `D*`.

**Falsification condition.** OVERTURNED if the interval fails to exclude zero at
`D* = 0.10`. WEAKENED if it excludes zero at `D* = 0.10` but not at `D* = 0.05`.
SURVIVES if it excludes zero at `D* = 0.05`. K2's power sentence is then rewritten
to whichever of 0.05 or 0.10 the design actually attains, or the claim is dropped.

**CONTROL-FALSE** (claim false: the design has no power, so the reported null is
uninformative). Run steps 1 to 5 unchanged on a 5 per cent seeded subsample of
tracts, `default_rng(0)`, both arms subsampled together. Required verdict:
OVERTURNED.

**CONTROL-TRUE** (claim true: the design has power and there is no difference).
Run steps 1 to 5 unchanged on a panel built by resampling the real tracts with
replacement to ten times the tract count, each copy given a distinct tract
identifier so bootstrap clusters remain genuine. Required verdict: SURVIVES.

---

### ATT-2, for K3. Is within-geography negativity real, or an artefact of the reporting partition?

**Confound.** The six-state claim is computed on four rows, three of the six
states never being evaluated individually, and the geographic partition was chosen
rather than derived. A different admissible partition may show the difference
positive within geography, which would make K3 an artefact of the partition and
would restore the pooled positive as a real within-geography effect.

**Computation.**
1. Enumerate the partition space programmatically: every geographic level the
   panel keys support, namely state, county (`censusGeoid` characters 1 to 5) and
   tract. No level is written by hand; the list is read from the panel's own key
   columns.
2. At each level, compute `D` for every unit holding at least 20 legacy claims and
   at least 20 RR2.0 claims, with the identical AUC estimator, and the exposure
   weight `W_u` of the unit.
3. Report for each level: the number of qualifying units, the exposure-weighted
   mean `Dbar = sum(W_u D_u) / sum(W_u)`, the count and exposure share of units
   with `D_u > +0.010`, and the pooled `D` on the same units.
4. Report all six states individually with per-state tract-cluster bootstrap
   intervals. Puerto Rico, Mississippi and Texas are reported separately whatever
   their claim counts; where a state falls below the 20-legacy-claim floor it is
   reported as not estimable rather than pooled.

**Falsification condition.** OVERTURNED if `Dbar > +0.010` at the county level, or
if two or more of the six states have a point estimate `D > +0.010`. SURVIVES if
`Dbar <= 0.000` at both state and county level and no more than one state exceeds
+0.010. Otherwise WEAKENED.

**CONTROL-FALSE** (claim false: RR2.0 genuinely out-ranks legacy inside every
geography). Add a within-state rank boost to the RR2.0 score, solved by bisection
per state so that each state's own `D` equals +0.040. Required verdict:
OVERTURNED.

**CONTROL-TRUE** (claim true: legacy weakly ahead inside every geography while
pooling manufactures a positive). Apply a within-state rank boost solved so each
state's own `D` equals -0.020, and leave the cross-state composition untouched so
the pooled estimate stays positive. Required verdict: SURVIVES.

---

### ATT-3, for K4. Is the collapse without Ian a loss of skill, or a change of population?

**Confound.** Deleting Ian claims deletes a geography as well as an event, chiefly
south-west Florida. If the AUC fall is driven by which places remain rather than
by which losses remain, then K4's reading, that both prices rank one event rather
than risk, is wrong, and the correct reading is that the non-Ian sample is a
different and less separable population.

**Computation.**
1. Define `I` as the set of tracts with at least one Ian claim in the W1 panel.
2. Compute `AUC(RR2.0)` and `AUC(legacy)` on three evaluation sets, holding the
   scoring rule and the exposure weights fixed and using the same estimator each
   time:
   (a) all claims in tracts outside `I`;
   (b) non-Ian claims in tracts inside `I`, exposure restricted to `I`;
   (c) non-Ian claims everywhere, which is the paper's existing cut.
3. Print all six AUCs, the claim counts behind each, and the differences.

**Falsification condition.** OVERTURNED if `AUC(RR2.0)` on cut (b) is at or above
0.750, that is if inside Ian's own geography the price still ranks non-Ian losses
at close to its full-window level, which would make the collapse a population
change. SURVIVES if `AUC(RR2.0)` on cut (b) is at or below 0.680. Otherwise
WEAKENED.

**CONTROL-FALSE** (claim false: the price ranks attritional risk within Ian's
geography). Replace `s_c` on the RR2.0 arm by the cell's realised non-Ian claim
rate `y_c^{non-Ian} / X_c`, rank-transformed onto the observed score
distribution. Required verdict: OVERTURNED.

**CONTROL-TRUE** (claim true: the price ranks Ian and nothing else). Replace `s_c`
on the RR2.0 arm by the cell's realised Ian claim rate, rank-transformed the same
way, with ties within the zero-Ian cells broken by `default_rng(0)` so the score
carries no non-Ian information. Required verdict: SURVIVES.

---

### ATT-4, for K5. Is "attritional" an event class or a labelling artefact?

**Confound.** Attritional is defined as `floodEvent` being null. Event labels are
applied administratively and may be applied late, so the attritional set may be
contaminated by unlabelled catastrophe claims, or may simply be the most recent
claims. If so, K5's null is a property of the label rather than of the loss layer.

**Computation.**
1. Diagnostic. Tabulate the share of claims with null `floodEvent` by `yearOfLoss`
   and by `dateOfLoss` month across the pulled six-state claim rows, and print the
   maximum month-on-month change in that share.
2. Label-free redefinition. For each tract, form the distribution of claim counts
   over calendar months in which it has any claim. A claim is **clustered** if its
   own tract-month claim count is at or above the 90th percentile of that tract's
   own claim-month distribution and that tract-month holds at least 5 claims;
   otherwise it is **diffuse**. This definition uses no event label.
3. Recompute the RR2.0 calibration-leg AUC on the diffuse class for each loss year
   2022, 2023, 2024 and 2025, with the identical estimator, and recompute the
   diffuse loss ratio across the price's own exposure-weighted quintiles.
4. Print, per year, the diffuse AUC, the diffuse claim count, and the ratio of the
   top-quintile to the bottom-quintile diffuse loss ratio.

**Falsification condition.** OVERTURNED if the diffuse AUC exceeds 0.700 in two or
more of the four loss years. SURVIVES if it is at or below 0.660 in all four.
Otherwise WEAKENED.

**CONTROL-FALSE** (claim false: the price ranks the diffuse layer). Replace `s_c`
by the cell's realised diffuse claim rate, rank-transformed onto the observed
score distribution, in every year. Required verdict: OVERTURNED.

**CONTROL-TRUE** (claim true: the price ranks the clustered layer only). Replace
`s_c` by the cell's realised clustered claim rate, rank-transformed the same way,
ties broken by `default_rng(0)`. Required verdict: SURVIVES.

---

### ATT-5, for K6. Is the claims-side regime marker in force at loss, or back-filled?

**Confound.** The whole of K6, and the regime attribution behind K2 to K5, assumes
a claim's `rateMethod` records the rating method of the policy in force at the
date of loss. If OpenFEMA instead refreshes that field from the policy's current
or most recent rating method, then the exposure-share against claims-share
divergence of Table 8 is manufactured by the refresh and is not a selection
margin, and the January 2022 figure of 3 per cent of exposure against 79 per cent
of claims is exactly what a back-fill would produce. This is the sharpest test
available on this paper and it is decisive in both directions.

**Computation.**
1. Supplementary pull, six states, loss years 2015 to 2021 inclusive, `rateMethod`
   and `dateOfLoss` and `yearOfLoss` and `censusGeoid` only, from
   `api/open/v3/NfipClaims`, cached and hashed into `data/raw/MANIFEST.md` under
   the standing byte cap and the polite-header rule. No policy pull is needed.
2. No RR2.0-rated policy can exist before 1 October 2021, the published
   new-business start, which `STAGE0.md` check 1 confirms empirically as the first
   month in which the marker appears. Compute
   `pre = 100 * (RE-coded claims with dateOfLoss before 2021-10-01) / (all
   regime-coded claims with dateOfLoss before 2021-10-01)`, over the six states.
3. Print `pre` for the pooled six states, by loss year 2015 to 2021, and by state.
4. Print the same quantity restricted to loss years 2015 to 2019, which are four
   years clear of any phase-in ambiguity.

**Falsification condition.** OVERTURNED if `pre` exceeds 2.0 per cent on the
pooled six-state 2015 to 2021 window, or exceeds 2.0 per cent on the 2015 to 2019
window. SURVIVES if `pre` is at or below 0.5 per cent on both. Otherwise WEAKENED.
If OVERTURNED, K6 is withdrawn and K2 to K5 are re-reported with an explicit
statement that regime attribution on the claims side is not an in-force attribute,
which is itself a publishable measurement finding about the register.

**CONTROL-FALSE** (claim false: the marker is back-filled). Take the real
supplementary claim rows and overwrite `rateMethod` with `RE` independently at
probability 0.82, the December 2022 in-force RR2.0 exposure share, irrespective of
loss date. Required verdict: OVERTURNED.

**CONTROL-TRUE** (claim true: the marker is in force at loss). Take the same rows
and overwrite `rateMethod` with `RE` independently at a probability equal to the
in-force RR2.0 exposure share of the claim's own loss month, which is zero for
every month before October 2021. Required verdict: SURVIVES.

---

### ATT-6, for K1. Is `RE` the whole of Risk Rating 2.0?

**Confound.** The RR2.0 arm is defined as the single code `RE`, established
empirically because the dictionary literal returns no rows. If the new engine
writes any second code, or if a legacy-coded value is in fact a post-reform
product, then every regime contrast in the paper is contaminated at the definition
step.

**Computation.**
1. Enumerate every distinct `rateMethod` value present in the pulled six-state
   policy rows, with row counts by effective month from 2015-01 to 2025-12, and in
   the pulled claim rows with counts by loss month. The value list is read from the
   data, not written down.
2. For each value compute its first effective month with at least 1,000 rows
   nationally in the six-state pull, and its share of the 2023 effective cohort
   and of the 2024 effective cohort.
3. Flag as a candidate unmarked RR2.0 code any value whose first such month is on
   or after 2021-10 and which holds at least 0.5 per cent of the 2023 effective
   cohort. Flag as a candidate surviving-legacy anomaly any value in the documented
   legacy list, other than `G`, holding at least 1.0 per cent of the 2024 effective
   cohort.
4. Recompute the 2022-cohort RR2.0 policy count under the definition `{RE}` and
   under `{RE} union {candidate codes}` and print the percentage difference.

**Falsification condition.** OVERTURNED if the two definitions differ by more than
2.0 per cent of 2022-cohort policies, or if any candidate surviving-legacy anomaly
is flagged. SURVIVES if the difference is at or below 0.5 per cent and no anomaly
is flagged. Otherwise WEAKENED.

**CONTROL-FALSE** (claim false: a second new-engine code exists). Relabel 5 per
cent of `RE` rows, drawn at `default_rng(0)`, to a fabricated code `Z9` and set
their effective months to draws from the observed post-2021-10 `RE` effective-month
distribution. Required verdict: OVERTURNED.

**CONTROL-TRUE** (claim true: `RE` is the whole of it). Relabel 5 per cent of `RE`
rows, drawn at `default_rng(0)`, to the documented legacy code `1` and set their
effective months to draws from the observed 2010 to 2025 effective-month
distribution of code `1`, so no post-reform first appearance is created. Required
verdict: SURVIVES.

---

## 5. Claims registered as untestable

None at registration. If any attack in section 4 fails its admissibility gate, its
claim moves here, is deleted from the claim set, and the confound is reported in
the manuscript as an untested limitation under protocol v2 section 2. The
candidates most likely to land here are K2, whose falsifying direction is
intrinsically hard to reach for a null, and K4, whose two controls are close
together in construction.

---

## 6. Amendments

None.
