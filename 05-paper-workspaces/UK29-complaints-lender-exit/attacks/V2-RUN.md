# UK-29 protocol v2 run: ANALYST record

Run 2026-08-07 against `attacks/ATTACK-REGISTER-V2.md`, read from disk and executed as
registered. Shared venv, SEED = 0, Python only, public data only. Every number below is
computed; nothing is transcribed from the manuscript. Machine outputs:
`results/v2_a1.json` to `results/v2_a8.json`, `results/v2_a5_ctrlT_diag.json`,
`results/v2_a6_calendar.json`, consolidated in `results/v2_results.json`.
Scripts: `code/v2/`.

Controls were built and run BEFORE the real panel in every case. No falsification condition
was altered. No control was relaxed after it failed.

## The result in one line

Eleven attack limbs, one admissible. Of nine registered claims, one is certified and eight
are untested. Nothing is withdrawn by attack, because ten of the eleven limbs could not be
shown capable of returning the right answer on a case whose truth was known.

| Limb | Control F | Control T | Verdict |
|---|---|---|---|
| A1 least favourable over the derived space | 200/200 on the minimum, 7/200 on naming (need 180) | 0/200 (need 190) | INADMISSIBLE |
| A2 size-matched placebo null | 200/200 | 189/200 (need 190) | INADMISSIBLE |
| A3 derived segment confound | 200/200 | 100/200 (need 190) | INADMISSIBLE |
| A4 1,000-complaint selection | register makes it the false case | 49/200 (need 190) | INADMISSIBLE |
| A5 uphold divergence | 200/200 | 185/200 (need 190) | INADMISSIBLE |
| A6a manuscript numeric sweep | 7/10 (need 9) | 0 new flags | INADMISSIBLE |
| A6b calendar arithmetic | 11/11 | does not fire; Table 1 reproduces | ADMISSIBLE, SURVIVES |
| A7a conditional scale | 191/200 | 61/200 (need 190) | INADMISSIBLE |
| A7b peak at h = 1 | 187/200 (need 190) | 27/200 | INADMISSIBLE |
| A7c decay not composition | 200/200 | 0/200 (need 190) | INADMISSIBLE |
| A8 panel build | 19/200 (need 190) | 0/200 | INADMISSIBLE |

The failure pattern is one-directional and it is not the wave-3 pattern. Wave 3 and batch A
found attacks that could not OVERTURN. Here nine of the ten failures are on CONTROL-T: the
attacks overturn a claim that is true by construction. At twelve events the registered
thresholds sit inside the sampling noise of the estimator they adjudicate, so the attacks
discriminate in one direction only. An attack that always overturns certifies nothing.

## Attack by attack

### A1. Least favourable cut over the derived candidate space

The space was derived, not listed: `code/v2/a1_derive_space.py` ast-parses the five pipeline
scripts and the library and writes `attacks/derived_space.json` before anything is fitted. It
recovers the h ladder `range(0, 5)`, the four `type_sets` keys, the percentile constants 0.5,
0.8 and 0.9, and the `n_prior >= 2` constant, which the register's step 2 then unions with
leave-one-event-out, estimator, risk-set convention, composition and control pool. Full
Cartesian product with at least 6 events and at least 200 control rows: 27,256 cells.

CONTROL-F returns a minimum at or below 1.50 on 200 of 200 panels, so the enumerator does
find a low cell. It names the redrawn subset as the argmin on 7 of 200 against the registered
180. The diagnosis is in the space itself: on 142 of the 200 panels the argmin sits on a cell
where the percentile constant subsets cases and controls to the top decile, leaving six
events inside a pool that no longer separates them.

CONTROL-T is decisive. On panels generated with the same log odds ratio log(3.5) in every
cell, the enumerator returns a minimum at or above 3.12 on 0 of 200, median minimum 0.367.
The register anticipated exactly this failure mode and its consequence: the enumerator
manufactures low minima, so its verdict against the real panel is worthless.

Recorded but not adjudicated: 27,256 cells, minimum 0.126, median 4.640, 28.6 per cent of
cells with an interval covering 1.00, minimum excluding percentile-cut cells 2.066.

### A2. The size-matched placebo null

Pseudo-exiters drawn from the same lagged (tau minus 5) within-period percentile decile,
distinct firms, risk set rebuilt draw by draw, 2,000 draws.

CONTROL-F (exit generated from lagged size alone) returns OVERTURNED on 200 of 200: the
attack can fail. CONTROL-T (exit from the event-return covariate with the lagged position
broken) returns SURVIVES on 189 of 200 against the registered 190. The eleven misses are all
WEAKENED, every one on the p-value clause, with matched-null p between 0.0055 and 0.0185
against the registered 0.005. One replicate short.

Recorded but not adjudicated: h = 0 observed 6.486 inside the attack (6.502 on the paper's
own risk set), size-matched null median 2.684, matched p 0.0005; h = 4 observed 3.117,
null median 2.625, matched p 0.209.

### A3. The segment confound with the segment derived

k-means at k = 2, 3, 4 on the four registered firm features at SEED = 0 with 50 restarts.
All twelve exiters fall in one cluster at every k, so the cluster-only model separates
completely and its odds ratio is not finite.

CONTROL-F returns OVERTURNED on 200 of 200. CONTROL-T returns SURVIVES with the adjusted
estimate within 15 per cent of the unadjusted on 100 of 200. The 15 per cent clause is not
what fails: it holds on 182 of 200. The verdict clause fails, because on true-by-construction
panels the median unadjusted odds ratio is 4.552 and 36.5 per cent of panels land at or below
the registered SURVIVES boundary of 4.00 before any cluster is entered.

Recorded but not adjudicated: cluster-adjusted h = 0 odds ratios 7.27, 6.90, 6.88 at
k = 2, 3, 4 against 6.50 unadjusted.

### A4. The 1,000-complaint recovery as selection on the regressor

The register's step 1 fits an AR(1) to log intensity within firm with period effects. On
2,332 transitions it returns rho = 0.9999 and sigma = 0.635, that is a unit root. Propagated
forward under the naming floor this produces 19.1 restricted events per simulated panel
against the 50 in the data, and a no-effect null whose median restricted odds ratio is 0.181,
nowhere near the 1.00 the construction is supposed to embody.

CONTROL-T, which is the register's admissibility test for this attack, injects a true
gradient of 2.32 calibrated to 50 restricted events. The recovered interval covers 2.32 on 49
of 200 panels against the registered 190. The p-value clause passes on 200 of 200. The
simulation machinery detects a gradient but cannot recover its size, so the attack cannot be
read as evidence about the size of the observed 2.32.

### A5. The uphold divergence

Both control arms were run against the FULL registered verdict, that is the residual limb and
the intensity-decile-matched firm-side gap limb together, because the registered verdict is a
conjunction. CONTROL-F returns OVERTURNED on 200 of 200, median exiter residual 0.05
percentage points, which is the zero the generator builds in. CONTROL-T returns SURVIVES with
a residual at or above 15 points on 185 of 200 against the registered 190. The diagnostic in
`results/v2_a5_ctrlT_diag.json` shows 13 of the 15 misses breach the matched-gap floor of 10
points, not the residual: the generator's own matched gap has a median of 15.7 points and a
twelve-firm bootstrap around it.

Recorded but not adjudicated: slope of the ombudsman rate on the firm rate minus 0.008
(interval minus 0.115 to plus 0.099), exiter mean residual 15.74 points (10.28 to 21.19),
decile-matched firm-side gap 17.18 points (4.98 to 27.33), matched ombudsman gap 16.92
points.

### A6a. The manuscript numeric sweep

901 leaves across the five results objects; 37 numeric literals in the abstract and 810
elsewhere. CONTROL-F perturbs ten literals drawn at random by 1 to 20 per cent and requires
nine flags. It returns seven. The three that escape are the literals `0`, `1` and `3`:
perturbing zero is the identity, and one and three land on other leaves inside the tolerance.

The sweep's own output confirms the control's warning. Four abstract figures it reports as
unmatched, 25.5, 41.6, 56.9 and 36.1, are in fact stored in `support.json` as the fractions
0.2555, 0.4160, 0.5692 and 0.3614: the registered matcher has no per-cent convention. Two
more, 2016 and 95, are a year and a confidence level. The unmatched list is not usable as
evidence and is not reported as such.

CONTROL-T is worth recording on its own account. A clean re-run of `01_panel.py` through
`9x_redteam_fixes.py` from the raw workbooks into a scratch tree regenerates all five results
objects and raises zero new flags on 901 leaves. The pipeline is deterministic and the stored
objects are what the code produces.

The four numbers the ADVERSARY flagged in advance all resolve to a results leaf: the big-book
p-value 3.7e-07 is `attack.attack2.big_book.wald_p`, the row-level null maximum 1.12 is
`headline.logit.perm_abs_beta_max` at 1.1180, and 6,696 and 2,651 are `panel.fos.rows` and
`panel.fos.bc_uphold_rows`. None appears in `RESULTS.md`, which is a housekeeping point, not
a reproducibility one.

### A6b. The calendar arithmetic

The register gave this limb no positive control, so as registered it could not be adjudicated
at all. A control pair was added and is recorded in the deviations below. CONTROL-F displaces
one event's h = 4 window end forward by exactly enough to put its own gap at 23 months and
requires the check to fire: it fires on 11 of 11. CONTROL-T is the unmodified panel, where
the check must not fire and Table 1's own h = 0 column must reproduce: it does not fire, and
all twelve of Table 1's months-to-exit-year values reproduce exactly from `end_year`,
`end_month` and the roster exit years with no stored gap read.

Result: the minimum recomputed h = 4 gap is 25 months against the registered floor of 24, and
the h = 4 gaps run 25 to 55 months, which is what Section 6.3 says. C7 SURVIVES.

### A7. Scale, peak and decay

The register asks for one CONTROL-F on which all three sentences are false. A flat horizon
profile and the absence of a persistent-scale effect are mutually exclusive, so F and T were
each split into two arms; the split is documented in the `a7_run.py` docstring and in the
deviations below.

Scale: CONTROL-F 191 of 200, CONTROL-T 61 of 200. The T arm carries a true conditional scale
odds ratio of 2.0 and the attack recovers a median of 4.057, but its interval covers 1.00 on
more than two thirds of panels. Peak: CONTROL-F 187 of 200, CONTROL-T 27 of 200. Decay:
CONTROL-F 200 of 200, CONTROL-T 0 of 200. Every limb inadmissible.

Recorded but not adjudicated: the conditional scale odds ratio in the equivalent basis is
1.075 with a firm-clustered interval 0.381 to 3.030; the paired firm-cluster bootstrap gives
h = 1 minus h = 0 at plus 0.163 (minus 0.242 to plus 0.764) and h = 0 minus h = 4 on the
balanced set at plus 0.676 (minus 0.169 to plus 1.550).

### A8. Panel build

CONTROL-F corrupts the window parser on a random 10 per cent of rows and requires the
exposure limb to fire, or a movement of at least 15 per cent attributable to the corruption,
on 190 of 200. It reaches 19. The attack cannot see a one-in-ten window-parser corruption.

CONTROL-T is degenerate as registered. Permuting `firm_group` changes no quantity the
analysis touches, so the rebuilt panel IS the real panel and the control returns the real
panel's verdict, WEAKENED, on all 200 replicates. A control that can only pass when the
attack survives on the real data cannot certify the attack. Both controls fail.

Recorded but not adjudicated: h = 0 and h = 4 across the four exposure variants run 6.14 to
6.89 and 2.37 to 3.39 against the base 6.50 and 3.12, the largest single move being the 24.0
per cent fall at h = 4 when the 141 frequency-label rows are dropped; leave-one-out
standardisation moves h = 0 by minus 9.6 per cent; the median within-firm uphold jump at
crosswalk boundaries is 5.46 points against 5.03 elsewhere; Finding 5's firm-side gap is
16.22 points on all rows and 17.29 excluding count-form rows.

## Three things that are wrong in the manuscript and needed no attack to find

These are arithmetic and definitional facts checked directly against the panel and against
the paper's own printed numbers. They are recorded here because they are true whatever the
attacks do, and they are not counted as attack verdicts.

1. **The least-favourable description.** The abstract calls 3.12 "the least favourable
   pre-specified robustness cut". Section 5.2 prints 2.98 on the administrations-and-CVA
   subset and 2.63 on the leave-Amigo-out set at the same h = 4 horizon. The independent
   reimplementation reproduces all three: 3.1243, 2.9751, 2.6331.

2. **"Both components carry independent signal" (5.3).** In the equivalent basis
   logit = b z + g scale, which spans the same model as the paper's scale-and-surge fit, the
   conditional scale odds ratio is 1.075 with an interval of 0.381 to 3.030. That is the
   algebra of the paper's own 6.79 and 6.32, and it does not support the sentence that
   follows it.

3. **The naming-floor parenthetical (5.4).** "A final return of at least 1,000 received sits
   at or above twice the six-month naming floor on any window" is false for twelve-month
   returns, whose floor is itself 1,000. Fifteen of the 50 restricted disappearance events
   sit on twelve-month windows.

## What did reproduce

The paper's own numbers survive independent recomputation. The v2 estimator, written for this
run, shares the roster and the built panel with the pipeline but no fitting, standard-error
or event-construction code with `02_headline.py` or `03_attack.py`. It returns 6.5016 against
the published 6.50, 3.1243 against 3.12, 2.6331 against 2.63, 2.9751 against 2.98 and 9.8724
against 9.87. A clean pipeline re-run from the raw workbooks
regenerates all five results objects with zero new mismatches across 901 leaves. Table 1's
months-to-exit-year column reproduces exactly for all twelve events. This paper's
reproducibility is not in question; its attacks are.

## Deviations from the register

1. **A1 CONTROL-F, "one randomly chosen event-type subset of size 6".** No event-type set in
   the pipeline has six members (`admin_and_cva_only` has seven at h = 0 and six only at
   h = 4). The redrawn subset was therefore drawn uniformly from the 56 distinct six-event key
   sets that the derived space itself realises as cell coordinates, which is the reading most
   favourable to the enumerator, since it guarantees the redrawn subset is a cell that can be
   named. The control still fails.
2. **A5 controls evaluated on the full registered verdict.** The registered verdict is a
   conjunction of the residual limb and the matched firm-side gap limb, so both were computed
   on every control replicate. Evaluating the residual limb alone, which is the weaker
   reading, would have returned 200/200 and 199/200 and passed.
3. **A7 controls split into two arms each.** The register's single CONTROL-F requires a flat
   horizon profile and no persistent-scale effect simultaneously; those are mutually
   exclusive, since a flat profile is a persistent-scale effect. F and T were each run as two
   arms, each making false, or true, the sentences it can.
4. **A6b control pair added.** The register supplied no positive control for the calendar
   limb, which would have made the limb unadjudicable. The pair added is stated in full above
   and in `code/v2/a6_calendar.py`. A first build displacing every event by a fixed 12 months
   was discarded because it does not make the claim false for the two events whose gap
   already exceeds 36 months; the build used displaces each event to a 23-month gap.
5. **A2 observed value.** The paper's risk set and the attack's pseudo-exiter rule differ by
   one row, a roster row that is post-onset without being after its own event return, so the
   attack's observed h = 0 odds ratio is 6.486 against the paper's 6.502. Both are recorded
   and neither crosses a threshold.
6. **Worker counts.** Multiprocessing pools were capped at four workers for memory. This
   changes no result: every draw is seeded from a spawned `SeedSequence(0)` stream.

## What the ADVERSARY expected, against what happened

The register predicted A1 and the scale limb of A7 would trigger, A6 would return one or two
unmatched non-abstract numbers, and A8 would survive. A1 and A7a would indeed have triggered
on the real panel, and the scale arithmetic is wrong in the manuscript, but neither attack
can be admitted. A6's sweep returned 181 non-abstract flags, almost all of them matcher
artefacts. A8 would have returned WEAKENED rather than SURVIVES, on the frequency-label rows
the register's Part 2 named in advance as the untested exposure. The one prediction that held
without qualification is that A2 was the attack most likely to change the paper, and it is
the one that missed admissibility by a single replicate.
