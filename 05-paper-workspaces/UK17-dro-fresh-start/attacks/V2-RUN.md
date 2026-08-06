# UK-17 protocol v2 run log

ANALYST run, 2026-08-06, against attacks/ATTACK-REGISTER-V2.md.
Scripts: code/v2/{v2common,a1_envelope,a2_persistence,a3_ceiling,a4_did,
a5_deprivation,a6_placebo,mechanical,assemble}.py. Output: results/v2_results.json
and results/v2/*.json. Shared venv, SEED = 0, deterministic, no pip installs.

Every attack was run unchanged on a claim-false case and on a claim-true case
BEFORE it was run on the real series. Two attacks passed both gates. Four did not,
and their claims are recorded UNTESTED, which is not the same as true.

## Result

| attack | claim | control FALSE (needs OVERTURNED) | control TRUE (needs SURVIVES) | admissible | verdict |
|---|---|---|---|---|---|
| A1 | C2 envelope | OVERTURNED | SURVIVES | yes | **SURVIVES** |
| A2 | C3 persistence | OVERTURNED | OVERTURNED | **no** | UNTESTED |
| A3 | C4 ceiling | OVERTURNED | OVERTURNED | **no** | UNTESTED |
| A4 | C5 distress shock | OVERTURNED | SURVIVES | yes | **OVERTURNED** |
| A5 | C6 deprivation | OVERTURNED | WEAKENED | **no** | UNTESTED |
| A6 | C1 placebo support | OVERTURNED | WEAKENED | **no** | UNTESTED |

| mechanical check | verdict |
|---|---|
| M-A withdrawal sweep over code/ and results/ | **OVERTURNED**, two live instances |
| M-B methods against code | **PASS** on every named target |
| M-C the 9,627 / 9,628 inconsistency | 9,628 is correct, three files to fix |

## A1. Derived one-at-a-time specification space. ADMISSIBLE, SURVIVES.

Dimensions derived by introspecting `common.fit_its`, `common.design` and every
literal passed to `fit_and_excess` / `fit_excess` in 03 and 9x. Nine dimensions,
cardinalities: fit start 146, trend order 5, COVID block 223, HAC lags 7, step
subsets 8, seasonality 3, announcement 2, working-day term 2, outcome series 2.
One-at-a-time set: 390 cells, all retained under the registered rule (residual
dof at least p, condition number below 1e12, forward projection finite).

- m, the minimum point excess, is **4,100** at trend order 5, against the
  registered threshold of 2,605.
- z, the share of cells whose interval covers zero, is **1 of 390 = 0.003**,
  against the registered threshold of 0.10.
- Maximum 16,462 with no dated steps entered.
- Verdict: m >= 2,605 and z < 0.10, so **SURVIVES**.

Three things a reader should know beside that verdict.

1. The abstract's least favourable cell is not in the derived space. The
   2023-01 fifteen-month window has n_F = 15 against p = 10, so 2p = 20 > 15 and
   the register's own dof rule rejects it. The published 2,605 and the "+6.0 per
   cent that cannot reject zero" therefore come from a cell the derived
   admissibility rule excludes as under-identified.
2. The derived minimum, 4,100, is BELOW the abstract's "least favourable that
   survives an out-of-sample sign diagnostic is a cubic trend on the primary
   window at 6,421". Quartic gives 5,747 and quintic 4,100, both admissible under
   the register's condition-number rule and neither reported. The registered
   thresholds do not adjudicate this, so it is recorded and not scored.
3. The derived maximum, 16,462, sits above the published envelope top of 11,896.
   The published range is not the range of the design in either direction.

The primary cell reproduces the paper exactly: excess 9,090.9, +24.68 per cent,
interval 7,416 to 10,864, n_fit 96, phi 12.56.

## A2. Post-window x trend-order cross. INADMISSIBLE, C3 UNTESTED.

Post windows derived from the loop in 03_attack (3, 6, 12, 18, 24, 27 months),
trend orders derived to the condition-number limit (1 to 5). Thirty cells.

The claim-true control is a constant 1.247 level shift over all 27 post months,
drawn at the fitted dispersion. On it the attack returned **OVERTURNED**: at
trend orders 4 and 5 the 27-month interval covers zero, and the registered
condition overturns if ANY admissible order does that. Order 1 gives 651 a month
and r = 1.087, order 2 gives 742 and 1.147, order 3 gives 1,026 and 1.308, so the
point estimates behave; the failure is entirely the width of a 27-month
polynomial extrapolation. The attack can condemn and cannot acquit, so its result
on the real series is not reported.

## A3. Deferral-netted fee-only window and fee/ceiling collinearity. INADMISSIBLE, C4 UNTESTED.

The claim-true control is a fee step of +30 per cent decaying log-linearly to
+24 per cent by month twelve, a ceiling step of exactly zero, and 600 orders
moved from March 2024 into April 2024. On it the attack returned **OVERTURNED**,
because R(3) = 0.870, below the registered 1.00. The arithmetic is structural:
the whole deferral is netted off a three-month numerator and off a twelve-month
denominator, which costs the ratio about five percentage points of proportional
excess on the numerator against about one and a half on the denominator, more
than the six-point decay profile supplies. R rises through the grid, 1.15 at
h = 6 and 1.43 at h = 27, but the registered OVERTURNED test is h = 3.
The ceiling leg behaved correctly in both controls: 62 of 64 joint cells put the
ceiling interval wholly above zero on the claim-false case and 0 of 64 on the
claim-true case.

## A4. The decisive control on the treated series' own estimator. ADMISSIBLE, OVERTURNED.

Controls pass cleanly. Same +24.7 per cent shock on both series gives
DiD* = 0.979 with an interval covering 1.00 and B = 1.216, OVERTURNED. Shock on
the DRO series only gives DiD* = 1.224, interval 1.143 to 1.310, B = 0.972,
SURVIVES.

On the real series, with the Breathing Space fit window chosen by the registered
ramp test (nine of twenty-three starts pass; earliest is 2021-06, 34 months):

- control's own counterfactual ratio **B = 0.826**, outside the registered band
  [0.893, 1.12];
- B is below 0.87 at every one of the nine admissible windows, range 0.810 to
  0.864;
- trend-adjusted DRO ratio 1.2468, DiD* = 1.509, interval 1.402 to 1.628,
  minimum detectable ratio 1.113.

Verdict **OVERTURNED** on the first limb. The control series comes in 17 per cent
BELOW its own counterfactual on the same estimator that produces the headline, so
it does not certify that advice demand was flat; it certifies that Breathing
Space fell short of its own trend. This is the paper's own footnote, that the ITS
over-predicts Breathing Space by 18.8 per cent, promoted from a reason to discard
the estimator to the reason the control cannot do the job asked of it. Note that
the difference itself does not vanish: DiD* = 1.509 is larger than the published
1.401 and its interval excludes 1.00. What falls is the claim that the
comparison is decisive, not the sign.

Comparators on the same estimator, reported for scale: Northern Ireland B = 2.09
with DiD* = 0.597 [0.380, 0.871], the NI series running at twice its own
counterfactual; Scotland admits no quarterly fit window under the ramp test at
all, so it cannot be put on this scale.

## A5. The deprivation-gradient null. INADMISSIBLE, C6 UNTESTED.

The claim-true control replaces the 2024 column with a zero-gradient Poisson draw
at seed 0. On it z(Delta) = -0.95, correctly below 1.96, and the live-instrument
scan fires in **16 of 40** derived cells, far above the chance floor of 2, so the
instrument is NOT dead. But the empirical MDE ladder crosses |z| = 1.96 between
2.58 and 3.32 per cent per standard deviation, and the registered SURVIVES band
requires MDE_emp at or below the paper's analytic 2.97, so the control returns
WEAKENED. The attack cannot acquit a true null and is inadmissible.

The substantive content of that failure is worth stating: the design's empirical
minimum detectable gradient is about 3.2 per cent per standard deviation, not the
2.97 the paper reports, so the analytic MDE is an underestimate. That is a
disclosure point, not an adjudicated verdict.

The claim-false control, a real +6 per cent per standard deviation gradient
imposed on the 2024 column, returns z(Delta) = +3.94 and OVERTURNED as required.

## A6. The derived placebo space. INADMISSIBLE, C1 placebo support UNTESTED.

The derived space is 38 admissible fake reform months, not six hand-chosen
Aprils: 2017-05 to 2019-03 and 2021-09 to 2022-11, every other month rejected
for a printed reason (evaluation window overlapping the COVID block, within three
months of a dated reform, or failing n_F at least 2p).

The claim-true control is the no-step synthetic with a +24.7 per cent step
imposed from 2024-04. On it the measured effect is +18.7 per cent, above the
placebo q99 of +17.3, but the derived placebo **maximum is +20.3 per cent**,
above the registered ceiling of +18.1, so the attack returns WEAKENED on a case
where the claim is true by construction. Inadmissible.

The reason is itself informative and is not a verdict: on this machinery, with
no step present anywhere in the evaluation window, a fake reform in November 2022
produces +20.3 per cent. The paper's own six placebos top out at +11.5 per cent.
A placebo distribution built from six hand-chosen Aprils understates the tail of
the distribution the machinery actually generates.

The claim-false control returns OVERTURNED as required: measured effect -5.1 per
cent, share of placebos exceeding it 1.000.

## M-A. Withdrawal sweep over code/ and results/. OVERTURNED.

The ADVERSARY's markdown and docx sweep passed. Extending it into the two
directories the ADVERSARY could not open finds two surviving live instances of
the superseded 5,314:

- `results/attack.json` `.attack1.admissible_min_lower_bound = 5314.2`
- `results/attack.json` `.verdict.attack1_min_lower_bound_excess_admissible = 5314.2`

Both are summary keys presented as current, with no supersession marker, in the
output of the script that predates the correction. RESULTS.md and the manuscript
both carry the correct statement that the envelope is superseded and the lower
bound is 408, and the per-cell value of 5,314.2 for the 2019-01 window is a
legitimate datum wherever it appears as one. 58.2, 2.39 and "pre-committed"
survive only inside withdrawal contexts in code and results, as they do in the
markdown. This is a disclosure defect in an artefact file, not a live claim, but
it meets the registered condition.

## M-B. Methods against code. PASS.

Every named target agrees on scale, estimator and window.

- 96-month fit sample with the COVID block 2020-03 to 2021-05: reproduced, 96.
- Bartlett weights 1 - l/7 at six lags: statsmodels `weights_bartlett(6)` returns
  exactly [1, 6/7, 5/7, 4/7, 3/7, 2/7, 1/7].
- Dispersion floor max{1, .}: present in common.fit_its and replicated in 02, 03
  and 9x.
- Gamma(mu/(phi-1), phi-1): 400,000 draws at mu = 3,000 and phi = 12.56 give a
  variance-to-mean ratio of 12.65. Var = phi mu, not phi^2 mu. Correct.
- MDE = 1.96 sd(E): exact identity in common.cf_summary.
- Primary and sweep runs differ only in draws: identical point 9,090.9, interval
  7,416 to 10,864 at 4,000 draws against 7,409 to 10,837 at 2,000. As stated.
- Appendix A byte-identical reproduction: 02, 03, 04 and 9x re-run in order on
  the shared venv. The sha256 of all six results JSON files is unchanged. The
  claim is true.

## M-C. Consistency.

`headline.json` gives the minimum detectable IVA offset as 9,627.76, so the
correct rounding is **9,628**. RESULTS.md carries 9,627 twice and 9,628 once;
MANUSCRIPT.md carries 9,627 once and 9,628 six times. Three instances to correct.

## What this run decides

C2 survives a specification space forty times larger than the published one, and
C5 does not survive a matched-estimator control. Four of six registered attacks
cannot distinguish a true claim from a false one and their claims are untested.
Nothing here shows C1, C3, C4 or C6 to be wrong. It shows that this paper has one
adjudicated failure, one adjudicated pass and four open questions, and that
describing it as submission ready without saying so would repeat the wave-3
error.
