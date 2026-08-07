# UK-M1 measurement stage: within-regime placebo and envelope check

ANALYST run 2026-08-07. Orchestrator-mandated measurements, run after the batch A
protocol-v2 pass (`attacks/V2-RUN.md`). The manuscript was not edited. Nothing in
this file adjudicates a registered attack; the two registered verdicts of batch A
(A2 OVERTURNED, A5 SURVIVES) stand as recorded. Shared venv, SEED = 0, no installs,
sequential execution only.

Code: `code/v2/a8_placebo.py`, `code/v2/a9_envelope_precompute.py`,
`code/v2/a9_envelope_space.py`. Machine output:
`results/placebo_within_regime.json`, `results/envelope_cov_table.json`,
`results/envelope_check.json`.

---

## 1. The within-regime placebo, reported first as mandated

QUESTION. `assign_regime` in `_shared-credit-data/code/gse_freddie.py` maps
origination year to the regime label, so every regime boundary in this paper is
also a vintage displacement. UK-M2 and UK-M3 ran within-regime placebos and both
came back against their papers. Does a vintage boundary INSIDE the calm pre_gfc
regime reproduce UK-M1's default-class coverage collapse?

DESIGN. The paper's own headline pipeline unchanged
(HistGradientBoostingClassifier, random_state = 0, max_iter = 300, per-class LAC
thresholds). 36-month arm: train 300k / calibrate 60k / control 50k from pre_gfc
vintages 1999 to 2001; placebo out-of-time fold of 60k from pre_gfc vintages 2002
to 2004. No regime boundary is crossed. Spill audit measured on the folds: 0.0000
of calibration defaults and 0.0000 of placebo defaults have their credit event at
or after 200712 (latest event 200710), so by the paper's own crisis calendar the
placebo is entirely calm on both sides. A 60-month arm restricted to vintages
whose windows close before 200712 (calibrate 1999 to 2000, test 2002) is run as a
spill-guarded companion.

MACHINERY GATES, run with the same code path. Exchangeable control (a fresh 60k
draw from the same 1999 to 2001 block): T = -1.31pp at alpha 0.1, so the placebo
does not fire on exchangeable data. Real-boundary control (60k from gfc, same
calibration): T = +23.66pp, so it fires where a real boundary exists. Both gates
pass.

RESULT, 36-month arm, default-class coverage at alpha 0.1 (Wilson 95% intervals):

| cell | covD | interval | n_def | AUC |
|---|---:|---|---:|---:|
| pre-2002 control (in-block) | 0.879 | [0.844, 0.908] | 398 | 0.857 |
| exchangeable OOT (gate) | 0.893 | [0.860, 0.918] | 428 | 0.859 |
| placebo vintage OOT 2002-04 | 0.774 | [0.722, 0.819] | 283 | 0.860 |
| real gfc boundary (gate) | 0.643 | [0.622, 0.663] | 2,010 | 0.767 |

T_placebo = +10.55pp at alpha 0.1 and +20.19pp at alpha 0.2. The placebo and
control intervals are disjoint: the within-regime collapse is real, not noise.
The 60m spill-guarded arm, displacement only about two years: T_placebo = +5.60pp
against a real-boundary +31.08pp.

THE SHARPEST SINGLE FACT. AUC is FLAT across the placebo boundary (0.857 control,
0.860 placebo) while default-class coverage falls 10.6 points. "Discrimination
holds while coverage collapses", the paper's signature and its title clause, is
reproduced in full inside one calm regime with no macroeconomic boundary anywhere
in the label windows.

PER-VINTAGE DECAY CURVE (alpha 0.1, calibration 1999-2001, one cell per
origination year, same fitted model):

| vintage | regime | covD | n_def |
|---|---|---:|---:|
| 1999 | pre_gfc | 0.876 | 307 |
| 2000 | pre_gfc | 0.924 | 552 |
| 2001 | pre_gfc | 0.887 | 416 |
| 2002 | pre_gfc | 0.846 | 369 |
| 2003 | pre_gfc | 0.693 | 202 |
| 2004 | pre_gfc | 0.726 | 292 |
| 2005 | gfc | 0.654 | 500 |
| 2006 | gfc | 0.647 | 1,492 |
| 2007 | gfc | 0.658 | 3,468 |
| 2008 | gfc | 0.576 | 2,407 |

Coverage decays smoothly with displacement and is already at 0.693 to 0.726 in
the last two CALM vintages, statistically indistinguishable from the first three
crisis vintages (0.647 to 0.658). There is no jump at the 2004/2005 regime
boundary. The paper's own published ordering shows the same signature at the
regime level: the GFC, the largest macro shock in the sample, is the SHALLOWEST
of the four published collapses (13 to 15pp), while the calm post-GFC regime
collapses by 31 to 33pp; the collapse orders by distance from the calibration
vintages, not by shock size.

VERDICT, PLAINLY. The placebo comes back against the paper's framing, as it did
for both siblings, with one difference of degree that must be stated honestly in
both directions.
- Against the paper: a two-to-three-year vintage displacement wholly inside the
  calm regime, with zero crisis-calendar spill, reproduces the paper's entire
  qualitative phenomenon (default-class collapse with flat AUC and intact
  marginal) and 45 to 56 per cent of the same-frame GFC collapse (71 per cent of
  the paper's own printed smallest boundary decay, 14.93pp, batch A). The decay
  curve is smooth through the boundary. "Across every macroeconomic regime
  boundary" attributes to the boundary what out-of-time vintage drift produces
  without one. The mechanism identification (Section 6.4/7.2, already withdrawn
  in batch A) cannot be resurrected in regime terms.
- For the paper: displacement alone does NOT reproduce the full depth. Crisis
  cohorts sit significantly deeper (0.576 to 0.658) than any within-calm
  displaced vintage (0.693 to 0.846), and under UK-M2's registered decision rule
  (T_placebo versus D_min with Wilson tolerance) this placebo does not reach
  OVERTURNED or WEAKENED at either alpha (T = 10.55 against D_min = 14.93, tol =
  16.12 at alpha 0.1; the tolerance is wide because the calm folds carry only 283
  to 428 defaulters). UK-M2's placebo EXCEEDED its D_min outright; UK-M1's does
  not.

CONSEQUENCE. The paper must be REFRAMED, not merely repaired: the estimand is
out-of-time vintage displacement, which regime shifts deepen, not regime
boundaries as such. The residual crisis-specific component (roughly half the GFC
collapse, more in the deeper cells) is real and survives the placebo, which is
more than either sibling retained. For UK-M2/UK-M3/UK-M4: this is the third
placebo of three to indict the boundary framing on the shared backbone; the
finding is now programme-level, not paper-level.

---

## 2. The envelope check

CLAIM MEASURED. Abstract: default-class coverage "collapses across every
boundary, in both macro directions, by 14 to 45 points", anchored by its own
parenthesis to the 0.90 target. Published bound: [14, 45]pp.

SPACE, derived by `_shared-tools/candidate_space.py` v1.0 from the paper's own
analysis sources (`run_multiregime_coverage.py`, `run_gse_coverage.py`,
`run_referee_response.py`; sha256 fingerprints in `results/envelope_check.json`).
Dimensions read off the code, none typed:

- D_seed, 8 levels 0..7, from `seeds = list(range(8))` (run_referee_response.py:97)
- D_horizon, {36, 60}, from `for H in (36, 60)` plus K_HORIZON = 60 and H = 36
- D_regime, {gfc, post_gfc_calm, covid_forbearance, rate_shock}, from
  TEST_REGIMES / REGIMES module literals
- D_score, {lac, aps}, from `for score in ("lac", "aps")` (run_gse_coverage.py:106)
- D_alpha, {0.1, 0.2}, as a STRATUM: the published bound anchors to the 0.90
  target, so the comparison lives inside the 0.1 stratum and the 0.2 stratum is
  reported beside it, never merged.

Product 128 cells; one exclusion rule (degenerate: rate_shock has no vintage
fully observed at 60 months, the pipeline's own date filter empties the cell)
removes 16; 112 admissible cells per stratum, 224 cell-strata, and 112 of 112
evaluated in each stratum, 0 skipped. A one-at-a-time star reaches 13 of 112
cells (11.6 per cent). Fourteen audited constructs were dismissed with recorded
reasons (feature list, class-index loops, output containers, derived
random_state offsets, the repair arms' hard-fixed score, fit budget); the fit
budget (max_iter 300 headline versus 200 in the multi-seed arm) is a residual
axis noted, not multiplied in.

EVALUATION. Statistic per cell: gap_pp = 100 x ((1 - alpha) - default-class
coverage), computed by the paper's HEADLINE pipeline at every cell
(`a9_envelope_precompute.py`; 16 model fits, one per seed x horizon). At seed 0
the table reproduces the paper's own `results/multiregime_coverage.json` to five
decimal places in all five 36m cells, so the envelope is anchored to the paper's
own numbers, not to a reimplementation.

TRUE EXTREMES, alpha = 0.1 stratum (the abstract's own anchor), 112 cells:

- MINIMUM +5.68pp at D_seed=7 | D_horizon=60 | D_regime=gfc | D_score=aps
  (covD 0.843, n_def 4,185)
- MAXIMUM +74.02pp at D_seed=2 | D_horizon=36 | D_regime=covid_forbearance |
  D_score=lac (covD 0.160, n_def 532)

Sub-envelopes, same stratum: lac-only [+6.91 (seed 2, 60m, gfc), +74.02]; the
paper's own seed 0 with its own score [+12.24 (60m gfc), +44.82 (36m covid)];
seed-MEANS, the abstract-parenthesis analogue, [+11.6 (gfc at 60m), +50.9
(covid at 36m)]. Alpha = 0.2 stratum: [+11.17, +77.08] against its 0.80 nominal.

AGAINST THE PUBLISHED BOUND, honestly in both directions:

1. The true extremes sit OUTSIDE the published [14, 45] at BOTH ends, and both
   excursions are unfavourable to the claim as worded. "By at least 14 points
   across every boundary" fails low: gfc cells run at 5.7 to 12.2pp, and the
   paper's OWN Table 2 crisis figure (0.779 at 60m) is a 12.1pp gap, below its
   own abstract's lower bound. "By at most 45" fails high: covid cells reach
   74.0pp per-cell and 50.9pp as a seed mean. The programme's dominant defect,
   the star published as a bound over the product space, is present here
   exactly as in the other sixteen papers: the star (seed 0, lac, alpha 0.1)
   reaches 11.6 per cent of the space and its range does not bound the space.
2. What survives, and should be said just as plainly: every one of the 224
   cell-strata shows a POSITIVE gap. The direction of the phenomenon, default-
   class collapse out of time while the marginal stays high (marginal 0.981 at
   the worst cell), is universal over the paper's entire derived specification
   space, and the seed-mean collapses are mostly DEEPER than the abstract's
   numbers (covid 0.391 against the printed 0.440; post-GFC 0.500 against
   0.533). Batch A's "the phenomenon survives and is larger than reported"
   is confirmed over the full space.
3. Instability the paper must disclose if any covid number is retained: across
   its own eight seeds, the 36m covid cell spans covD 0.160 to 0.638, a
   48-point seed spread on roughly 500 defaulters. The abstract's 45-point
   endpoint rests on the least stable cell in the space. The in-calibration
   control itself spans 0.846 to 0.940 across seeds (mean 0.894 at 36m, 0.901
   at 60m, consistent with the nominal 0.90 in expectation).

LIMITATIONS. The tool's six limitations apply and are printed in the report;
in particular the space is a lower bound (L4: alpha and max_iter are continuous
knobs enumerated only at coded values) and dimensions varied outside the three
parsed sources are invisible (L1).

---

## 3. What follows for the rewrite (measurement only; nothing edited here)

The abstract's quantitative clause "by 14 to 45 points" is not repairable by
adjusting the two numbers: within the alpha 0.1 stratum the defensible per-cell
statement is roughly "by 6 to 74 points depending on cell", the seed-mean
statement roughly "by 12 to 51 points", and any single range must name its
stratum and carry its winning cells. The placebo requires the causal noun to
change: not "across macroeconomic regime boundaries" but "out of time, growing
with vintage displacement and deepened by regime shifts". The in-both-directions
clause should be dropped: the placebo shows collapse with no macro movement at
all, so direction was never the driver. Combined with batch A (A2 OVERTURNED on
the range, mechanism clause untestable as constructed, A5 the only surviving
distinctive claim), the paper's surviving core is: a real, universal,
displacement-driven default-class coverage collapse that marginal coverage
hides, plus a genuine equal-reliability result. That is a publishable negative
paper after reframing; it is not the paper the current abstract describes.

Gate: not run at this stage (measurement only, manuscript untouched).
