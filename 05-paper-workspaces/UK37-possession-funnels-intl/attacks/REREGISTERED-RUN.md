# UK-37 round 4: the nine re-registered attacks

ANALYST B, 2026-08-02. Scope: the repaired successors of M9, M10, M11, M19, M20,
M22, M23, M25 and M29 in `attacks/ATTACK-REGISTER-MEASUREMENT.md` section R4.2, on
the primary series only; the Irish panel and every certified claim are untouched.
Code `code/meas/rereg.py` and `code/meas/run_rereg.py`, results
`results/measurement_reregistered.json`, shared venv, SEED 0, no pip installs, 32.2
seconds. Both controls were built and run before the real case in all nine.

## Tally

| attack | CONTROL-FALSE | CONTROL-TRUE | admissible | real |
|---|---|---|---|---|
| M9 | OVERTURNED 21/21 | SURVIVES 21/21 | yes | **OVERTURNED** |
| M10 | OVERTURNED 21/21 | WEAKENED 21/21 | **no** | (WEAKENED, not reportable) |
| M11 | OVERTURNED 21/21 | SURVIVES 20/21, coverage 20/21 | yes | **SURVIVES** |
| M19 | OVERTURNED 21/21 | SURVIVES 21/21 | yes | **SURVIVES** |
| M20 | OVERTURNED | SURVIVES | yes | **SURVIVES** |
| M22 | OVERTURNED 21/21 | SURVIVES 21/21 | yes | **SURVIVES** |
| M23 | OVERTURNED 21/21 | SURVIVES 21/21 | yes | **SURVIVES** |
| M25 | not run | not run | **dropped** | drop condition fired |
| M29b | OVERTURNED 16/21 modal | SURVIVES | yes | **SURVIVES** |
| M29a | not run | not run | dropped by the ADVERSARY as untestable | |

Seven of nine are now admissible on two-sided controls, against nought of nine last
round; one is inadmissible for an arithmetic reason given below, and one fired its
own registered drop condition. The screening panel M29b reads is taken unchanged
from `results/measurement.json`.

## Constructions, all solved numerically and none hand listed

| construction | free parameter, solved | what it is verified at |
|---|---|---|
| SYN-B-FAR | `r_fall` 6.206829615253106, stock scale 2.0 | noiseless `rho_stable` exactly 5.000000; seed-0 SE 0.096002; minimum cell 1,498 (binding scale for the 1,000 floor is 1.346) |
| SYN-B-FAR-THIN | scale 0.04710128697246249 | seed-0 SE 0.303867, above the registered 0.30; minimum cell 80, so only the width floor fails |
| SYN-C1 | SYN-B-FAR on SYN-NB(60), no thinning | minimum possession cell 1,039, minimum arrears cell 29,732 over 21 seeds |
| SYN-C2 | `n_core_a0` 538.1395342873095 | noiseless minimum cell exactly 10.0; realised minima 3 to 16, never 25 |
| SYN-A-13.7 | second-charge stock 40,708.05 | share 0.137000, `target_gain` 21,274.62 |
| M9 CONTROL-FALSE | scale 0.014070306158310498 on the bracket [0.001, 1.0] | `se_difference` 0.186780 above 0.1250, MDS80 0.523358 inside [0.45, 0.75] |
| SYN-WITHHOLD and M23 CONTROL-FALSE | within-year amplitude 0.44895141515638437 | estimated dispersion 279.99033 |
| SYN-DENOM | arrears 460, possessions 400 | minimum arrears 460, minimum possession 381, `sum(1/P)` 0.019633267 against a budget of 0.026406, dispersion 1.0, SE 0.172454, bound ratio 1.96604 |

## M9. ADMISSIBLE, and C9 as restated is OVERTURNED

Controls. CONTROL-FALSE returns OVERTURNED at 21 of 21 seeds and fires on the
MDS80 condition, as R4.1.1 requires, with MDS80 0.523358 at 2014Q2 and 0.575110 at
2015Q2. CONTROL-TRUE returns SURVIVES at 21 of 21, MDS80 0.021295 and 0.021547,
its interval on the absolute difference unable to reach 0.35.

Real. MDS80 is 1.379453 at 2014Q2 and 1.112394 at 2015Q2, both far above the 0.35
the branch reads against, so the OVERTURNED condition fires at both dates. The
differences are -0.24524 and -0.27744 with standard errors 0.49231 and 0.39700
under the register's section 2.3 formula. The differenced-regression HAC errors
give MDS80 0.336268 and 0.342909, the two numbers the certification quotes as
sitting just below the trigger; they are printed beside the governing ones and not
read. The restated C9 is therefore false on this panel: the branch's failure to
fire is a statement about its power, not about the segment. The manuscript may not
say the pre segment is clean, nor that the branch could have detected 0.35.

## M10. INADMISSIBLE, and the reason is arithmetic rather than a bad build

Controls. CONTROL-FALSE returns OVERTURNED and fires first on the target-relative
gain condition, which is what R4.1.3 was written for. CONTROL-TRUE returns
WEAKENED at 21 of 21 seeds: the four cells at the transfer date on SYN-A-13.7 are
0.137000 and 0.156465 under the quarter-stock convention and 0.032874 and
0.054687 under the four-quarter-mean convention. The construction is verified at
the registered 13.7 per cent to six decimal places, so the control is built
exactly as written; the condition it is read against cannot be met.

Why no sizing can meet it. A transfer landing in one quarter enters the
four-quarter-mean convention divided by four. Sweeping the moved segment over 400
sizes from 2,000 to 600,000 accounts, no size puts all four cells inside 10 to 18
per cent: the smallest size at which every share reaches 0.10 is 104,890.4, the
largest at which every share stays at or below 0.18 is 47,105.28, and the two sets
are disjoint. The cell the CONTROL-TRUE must occupy is empty by arithmetic, as
M29a's event-floor cell is.

Real, recorded but not reportable. The registered gain reproduces at 20,414.50,
the gain at the publisher's documented date of 2016Q1 is 15,831.00, and the four
cells at 2016Q2 are 0.137298, 0.047771, 0.041019 and -0.058498. The one-line
repair, confining the WEAKENED condition to the quarter-stock convention or
widening the band, changes a falsification condition and belongs to the ADVERSARY.

## M11. ADMISSIBLE, and C11 SURVIVES

Selection rule and controls. The bridge spans 2016Q1 to 2017Q4, eight quarters,
and the registered mean model carries a constant, a trend and three seasonal
terms, so the residual degrees of freedom are 3 per book, below 4, and `phi_span`
is selected deterministically, reproducing the register's own stated prediction.
CONTROL-FALSE returns OVERTURNED at 21 of 21, seed-0 interval [1.888741,
4.703103]; CONTROL-TRUE returns SURVIVES at 20 of 21 with coverage of 1.00 by the
governing interval at 20 of 21 seeds, clearing the registered 18.

The control the register names is not the control it specifies. The entry says
"SYN-A's bridge at a true contrast of 1.000", but SYN-A's measured bridge contrast
is about 2.98 by construction, because the relabelling manufactures it. On SYN-A
itself coverage is 10 of 21 and the modal verdict is OVERTURNED, so the attack
would be inadmissible; on the construction whose bridge contrast is truly 1.000,
SYN-A with no population moving, dispersed at SYN-NB(280), coverage is 20 of 21.
The truth specification governs and both results are recorded.

Real. `rho_bridge` 2.004041 with a governing interval of [0.670966, 5.985667] at
`phi_span` 331.1928. It includes 1.00 and its lower bound is 0.671, below the 0.90
weakening trigger, so C11 SURVIVES. The registered-dispersion interval [0.732701,
5.481336] is printed and not read, and `phi_bridge` is not admissible here.

## M19. ADMISSIBLE, and C19 as restated SURVIVES

Verification. Noiseless `rho_stable` 5.000000, nought per cent from the printed
target; seed-0 SE 0.096002; minimum adjudicating cell 1,498.

Controls and real. SYN-B-FAR-THIN returns UNDERPOWERED at 21 of 21 seeds, SE
0.284223 to 0.359755, only the width floor failing, so SURVIVES is returned at 0
of 21 and the attack overturns. SYN-B-FAR returns SURVIVES at 21 of 21, lower
bounds 3.997172 to 4.860641, every one clear of 2.20.

Near-threshold power, reported and read for no verdict. On SYN-B, whose true
`rho_stable` is 2.775 and 26.1 per cent above the SURVIVES threshold, the
procedure returns SURVIVES at 15 of 21 seeds, a per-seed rate of 0.7143: the
number the old control failed on, kept as a property of the procedure.

## M20. ADMISSIBLE, and C20 SURVIVES

Verification, controls and real. SYN-C2's realised minimum cell never reaches 25
(maximum 16); SYN-C1's minimum possession cell is 1,039 and its minimum arrears
cell 29,732. SYN-B-FAR returns SURVIVES, so feeding it to the attack overturns on
two conditions, while SYN-C1 and SYN-C2 return UNDERPOWERED throughout. SYN-C1's
failing floors are exactly the width floor at 21 of 21 seeds and contain the event
floor at 0 of 21, against a registered tolerance of 2, and SYN-C2 shows the event
floor at 21 of 21 against a registered 19. SYN-C1's SE runs 0.445916 to 0.692399.

## M22. ADMISSIBLE, and C22 as narrowed SURVIVES

Verification and controls. CONTROL-TRUE's smallest SE over 21 seeds and four
dispersion choices is 0.262482, above the registered 0.25, and it returns SURVIVES
at 21 of 21; CONTROL-FALSE's seed-0 SE is 0.096002, at or below the registered
0.15, giving bound ratios 1.45692, 1.75480, 1.39390 and 1.35020, all at or below
2.20, so the attack overturns.

Real. SE 0.786018, 1.594056, 0.283320 and 0.339678 under the registered
dispersion, the annual-grain dispersion, the block bootstrap and the grid
minimum, giving bound ratios 21.78435, 517.33873, 3.03622 and 3.78687. Every one
exceeds 2.20, so the interval does not separate the ladder's thresholds under any
dispersion choice the register enumerates. Whether it contains 1.50 or 2.20 is
printed as a diagnostic and read for nothing.

## M23. ADMISSIBLE, and C23 SURVIVES

Verification, controls and R4.1.2. SYN-WITHHOLD at seed 0 has minimum segment
contrast 1.561143 (registered floor 1.55), `rho_full` 5.471031 (floor 5.00) and a
bridge lower bound of 0.868823 (ceiling 0.95), and returns SURVIVES at 21 of 21
with conditions (i) and (ii) holding and (iii) failing. CONTROL-FALSE returns
OVERTURNED at 21 of 21 seeds, firing on the three-part reclassification condition
at 21 of 21 and on the segment floor at 0 of 21, exactly the separation R4.1.2
demands; its seed-0 bridge interval is [1.331978, 8.507993].

Real. Condition (i) holds, the band at step 3 is COLLAPSES; condition (ii) holds,
`rho_full` 5.696531; condition (iii) fails, because `rho_bridge` 2.004041 clears
1.80 but its lower bound is 0.732701 under the registered dispersion and 0.670966
under `phi_span`, both below 1.00. The minimum segment contrast is 1.684499, above
1.20. Withdrawal as a measurement artefact is therefore not licensed. M11 returns
SURVIVES, so the coupling at section 6 does not bind, and the withdrawn "neither
reading is licensed" framing does not return, C24 staying overturned on its own
terms.

## M25. DROPPED under its own registered drop condition

The ladder was searched in the registered order; no planted shift clears the
scan's own registered null 99th percentile.

| S, log points | seed-0 firings | registered null p99 | clears |
|---|---|---|---|
| 0.5 | 14 | 21.0 | no |
| 1.0 | 16 | 28.01 | no |
| 1.5 | 16 | 29.0 | no |
| 2.0 | 16 | 29.0 | no |
| 3.0 | 16 | 29.0 | no |

The self-contamination the ADVERSARY diagnosed is visible directly: the observed
firing count saturates at 16 while the null it must beat rises from 21 to 29 as
the planted signal grows, because the planted shifts are not in the mean model
whose residuals build the null. C25 is UNTESTABLE on this series and is dropped.

Mandatory statement, registered in advance and now due. The smallest shift the
ladder tests, 0.5 log points, already exceeds the observed maximum absolute
difference of 0.41044, so the scan's detection floor lies above the break it
selected and the 2015Q4 break may not be used at M28 or anywhere else. As a
reproduction check, an independently vectorised scanner written for this round and
validated against the registered loop implementation returns the observed 9
firings and the maximum of 0.41044 at 2015Q4 exactly.

## M29b. ADMISSIBLE, and C29's denominator limb SURVIVES

Verification and controls. SYN-DENOM occupies the target cell at seed 0: the
width floor passes at SE 0.172454 and bound ratio 1.96604, the denominator floor
fails at 460 against 500, the event floor passes at 381 against 25, and
`sum(1/P)` is 0.019633267 against a variance budget of 0.026406. It occupies the
cell at 16 of 21 seeds, since the width floor here tolerates a dispersion up to
1.34497 and the realised quasi-Poisson dispersion exceeds that at five seeds; the
modal control verdict is OVERTURNED.

Real. Over the three rows where a published arrears denominator exists, the
cross-tabulation is {denominator passes, width fails} 3 and
{denominator fails, width passes} 0. Across all 246 rows read, 146 fail the width
floor alone against 246 failing some floor, above the registered half.

Coverage limitation, printed rather than buried. The denominator floor is not
evaluable for 243 of the 245 screening series, which are published counts with no
arrears denominator beside them; the evaluable rows are the two books of the
primary series (minimum arrears cells 99,643.50 and 39,076.75) and the
demonstration panel. The Central Bank of Ireland series carry a published arrears
row and would extend the subset; they belong to another analyst.

## Deviations from the register as written

1. M9's scale. `se_difference` is a step function of the common scale because the
   counts are integer draws, so bisection converges to a local crossing rather
   than a unique root. No effect: the realised values satisfy both conditions.
2. M11's bridge window. Taken as the quarters strictly between the two
   adjudicating segments, 2016Q1 to 2017Q4, degrees of freedom counted per book.
   The previous round used 2015Q1 to 2017Q4, which includes an adjudicating year
   and would have selected `phi_bridge`.
3. M11's CONTROL-TRUE. Built to the register's truth specification rather than to
   its name, for the reason above. Decisive, and both readings are reported.
4. M23's dispersion. The register asks for SYN-NB(280) on the bridge possession
   cells, but the bridge interval is built from the 2015 and 2018 annual cells and
   a dispersion estimated on the pre and post quarters, so noise confined to the
   bridge quarters cannot enter it, and negative binomial noise at 280 on the
   annual cells would swing the realised segment contrasts by a factor of three,
   against the register's own requirement that the segment condition cannot fire.
   Built instead at estimated dispersion 279.99033, annual cells carrying only
   Poisson noise at counts of 5,000.
5. M23's CONTROL-TRUE `rho_full`. Segments 1.60, bridge 2.20 and `rho_full` 5.70
   are inconsistent, since 1.60 x 2.20 x 1.60 = 5.632. Segments and bridge
   honoured exactly; the registered verification floor of 5.00 is met.
6. M25's second null. "The candidate break dates included in the mean model"
   implemented as all 45 candidates, a mean model of 48 columns. Diagnostic only.
7. M29b's denominator coverage, as described above.
8. M10's cell count. The register speaks of eight cells at other dates; with the
   two registered dates there are four.

## What this round changes for the claim list

C9 must be dropped or restated as a power failure, since it is now tested and
false. C10 stays untested, the failure being a property of the registered condition
and the repair one line of register text. C11, C19, C20, C22, C23 and C29's
denominator limb move from untested to certified-eligible, each on two working
controls. C25 moves from untested to untestable, with a registered consequence
barring the 2015Q4 break everywhere, and C29's event-floor limb stays dropped.
