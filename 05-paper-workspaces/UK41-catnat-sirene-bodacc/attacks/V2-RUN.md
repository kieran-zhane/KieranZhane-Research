# UK-41 v2 run log, ANALYST, ROUND 2

Run 2026-08-06 against the AMENDMENT, ROUND 2 block of attacks/ATTACK-REGISTER-V2.md
(attacks A7 to A10 on claims K1 to K4). Shared venv, SEED=0, 400 draws, deterministic,
no new downloads, no falsification condition altered, no control adjusted after its
verdict was seen. Python 3.13.11, numpy 2.4.6.

Scripts: code/v2/{lib_r2,a7_misassign,a8_clustering,a9_closure,a10_wedge,
consolidate_r2}.py. Machine-readable output: results/v2_results.json and
results/v2/a7.json, a8.json, a9.json, a10.json.

The round-1 run log is preserved unchanged as attacks/V2-RUN-ROUND1.md. The round-1
block of results/v2_results.json is preserved verbatim inside the new file under the
key "round1_preserved". Nothing adjudicated in round 1 was overwritten.

## Preflight

Round 1's pins bind and were re-checked inside A8 rather than re-run separately, since
the register makes reproduction of the frozen interval a void condition of A8 itself.
Scheme (a) of A8 on the real flood-2023 clean cut returned Delta -0.04034103 per 1,000
with a 95 per cent commune-cluster interval of -0.7034588 to +0.5760988, identical to
the frozen values, so the run is not void and the round-2 machinery is the frozen
estimand. Cell definition, epoch and the 310 populated cells are as recorded in
V2-RUN-ROUND1.md.

Second independent check: A7 cell flood2023 under handling B with C reproduces round
1's A2 corrected values exactly, m 0.11172 and x 0.04077 on 361,954 rows.

## Verdict table

| attack | claim | control claim-false (must OVERTURN) | control claim-true (must SURVIVE) | admissible | verdict on real data |
|---|---|---|---|---|---|
| A7 | K1 misassignment band | OVERTURNED | SURVIVES | yes | OVERTURNED |
| A8 | K2 the null and its bound | OVERTURNED | WEAKENED | NO | INADMISSIBLE |
| A9 | K3 closure bound | OVERTURNED | SURVIVES | yes | SURVIVES |
| A10 | K4 wedge is reassignment | OVERTURNED | SURVIVES | yes | SURVIVES |

Claim status after round 2: K1 overturned, K2 dropped for want of an admissible test,
K3 survives, K4 survives.

## A7 against K1, misassignment band. ADMISSIBLE, OVERTURNED

Controls, both built and run before the real data on identical attack code.

Claim-false (every seat equal to its own commune except intra-city arrondissement
siblings, plus 4 per cent no-seat rows; 30.0 per cent of rows placed on an
arrondissement code, 5.9 per cent given a sibling seat, 4.0 per cent no seat):
m_min 0.00000, x_min 0.00000, verdict OVERTURNED as required.

Claim-true (13 per cent of seats sent to an out-of-department control commune, every
code live, no no-seat rows): m_min 0.12917, x_min 0.12917, verdict SURVIVES as
required. Attack admissible.

Real data, all 12 cells of the programmatic 2 x 2 x 3 factorial, printed in full:

| cohort | no-seat | code | rows | dropped | m | x |
|---|---|---|---:|---:|---:|---:|
| flood2023 | A | C | 362,624 | 4,424 | 0.11336 | 0.04070 |
| flood2023 | A | D | 367,048 | 0 | 0.11199 | 0.04021 |
| flood2023 | B | C | 361,954 | 4,424 | 0.11172 | 0.04077 |
| flood2023 | B | D | 366,378 | 0 | 0.11037 | 0.04028 |
| flood2022 | A | C | 415,050 | 4,434 | 0.10641 | 0.02759 |
| flood2022 | A | D | 419,484 | 0 | 0.10529 | 0.02730 |
| flood2022 | B | C | 414,772 | 4,434 | 0.10581 | 0.02761 |
| flood2022 | B | D | 419,206 | 0 | 0.10469 | 0.02732 |
| drought2022 | A | C | 2,189,014 | 27,784 | 0.11322 | 0.03322 |
| drought2022 | A | D | 2,216,798 | 0 | 0.11180 | 0.03281 |
| drought2022 | B | C | 2,183,962 | 27,784 | 0.11117 | 0.03330 |
| drought2022 | B | D | 2,211,746 | 0 | 0.10977 | 0.03288 |

m band 0.10469 to 0.11336, minimum at flood2022 B D, maximum at flood2023 A C.
x band 0.02730 to 0.04077, minimum at flood2022 A D, maximum at flood2023 B C.

Registered threshold: OVERTURNED if x_min < 0.030 or m_min < 0.080. x_min is 0.02730,
so the claim is OVERTURNED. The m half of K1 holds comfortably in every cell, at
0.1047 or more against a floor of 0.080; the control-set half does not, because the
flood-2022 cohort puts only 2.73 to 2.76 per cent of seats inside the control set
against a floor of 0.030. K1 as registered is a three-cohort band and it fails on one
cohort, so the verdict is OVERTURNED and no narrower restatement is admissible in this
round.

No-seat shares, recorded because the frozen headline reports 0.00 per cent: flood2023
0.183 per cent, flood2022 0.066 per cent, drought2022 0.228 per cent.

## A8 against K2, firm clustering. INADMISSIBLE, claim K2 dropped

Firm geometry, reported as registered. f, the share of exposed rows whose SIREN has
establishments in more than one commune anywhere in the frozen universe, is 0.19512.
g, the share of the 3,160 exposed openings contributed by such SIRENs, is 0.32342.
There are 344,182 distinct exposed SIRENs over 367,048 exposed rows, a mean of 1.0664
exposed rows per SIREN and a maximum of 276. So a third of the events sit on firms
whose rows are split across resampling units, which is the confound the attack was
registered to test, and it is not small.

Claim-false control (500 synthetic SIRENs spread uniformly over the 845 exposed
communes, 15 of them carrying a post-window opening on every one of their rows):
Delta +24.98034 per 1,000; interval (a) commune cluster +24.39105 to +25.57262, width
1.182; (b) SIREN cluster +11.06976 to +38.99759, width 27.928; (c) two-way multiplier
+12.34112 to +41.08176, width 28.741. U_max +41.08176, verdict OVERTURNED as required.
The control also does the job it was designed for: with firms spanning communes the
commune-cluster interval is 24 times too narrow.

Claim-true control (every row its own SIREN, so no firm spans communes, openings drawn
independently at 8.61 per 1,000 exposed and 8.65 per 1,000 control): Delta +0.06147;
(a) -0.23406 to +0.38606; (b) -0.24628 to +0.35976; (c) -0.54078 to +0.58345.
U_max +0.58345 against a SURVIVES boundary of +0.58. Verdict WEAKENED where SURVIVES
is required. THE ATTACK FAILS ITS CLAIM-TRUE CONTROL.

Why it fails, recorded because the diagnosis is the transferable output. The SURVIVES
boundary of +0.58 was frozen from round 1's observed commune-cluster upper endpoint,
+0.57610, and not derived from the design. A8 then adds two resampling schemes that
are, correctly, no narrower than the commune-cluster scheme. On a world built so that
the claim is true, the two-way multiplier interval alone reaches +0.58345, three and a
half thousandths of a unit above the boundary. The margin is small, and the realised
synthetic excess of +0.06147 rather than the -0.04 the construction targets contributes
about 0.10 of it, but the shape of the defect does not depend on that draw: a boundary
set at an observed interval endpoint cannot be cleared by a procedure whose whole
purpose is to widen the interval, so SURVIVES is close to unreachable for this attack
whatever the data say. Re-drawing the control until it passed is exactly the adjustment
protocol section 2 forbids, and it was not done.

Consequence, per register Part 3R: the attack is deleted and K2 is dropped. There is no
third round for that claim. The real-data numbers were computed by the same script and
are recorded in results/v2/a8.json for the archive, marked as carrying no verdict:
Delta -0.04034, (a) -0.70346 to +0.57610, (b) -0.43174 to +0.39492, (c) -0.87936 to
+0.84314. They are not a result and must not be quoted as one. What can be said is only
that no admissible test of the bound on the insolvency null exists in this round.

## A9 against K3, closure bound. ADMISSIBLE, SURVIVES

Control sets, enumerated programmatically: primary 22,910 communes; 2016 to 2020 CatNat
purge 16,140; department purge 3,702, where 82 departments carry a flood-2023 certified
commune. All three clear the pre-declared 2,000 floor, so all six cells are computable
and the NOT COMPUTABLE escape is not invoked anywhere.

Claim-false control (1.5 per cent of exposed establishments surviving the post window
converted to post-window closures, exposed arm only): points primary any +10.345,
purge1620 any +12.173, purgedept any +12.345, each above the +7.35 reference with both
intervals excluding zero, so verdict OVERTURNED as required. Recorded against the
register's descriptive sentence that every computable cell must fire: the three
restricted-outcome cells do not, at +0.622, +2.674 and +2.368, because planting an
establishment closure does not cease the parent legal unit, so the restricted outcome
barely moves. Admissibility is judged on the registered verdict mapping, which is "any
computable cell", and that mapping returns OVERTURNED.

Claim-true control (the identical 1.5 per cent conversion applied symmetrically in the
exposed and the primary control arm): no cell exceeds +7.35, the largest being +2.160,
verdict SURVIVES as required. Attack admissible.

Real data, all six cells with both bootstrap schemes, 12 intervals:

| control set | outcome | Delta per 1,000 | commune-cluster 95 pc | SIREN-cluster 95 pc |
|---|---|---:|---|---|
| primary | any closure | -2.4547 | -7.172 to +1.872 | -3.652 to -1.333 |
| primary | parent ceased | +0.1314 | -3.867 to +4.341 | -0.854 to +1.164 |
| purge 2016-2020 | any closure | -0.6263 | -6.041 to +3.397 | -1.903 to +0.513 |
| purge 2016-2020 | parent ceased | +2.1838 | -2.657 to +6.279 | +1.015 to +3.246 |
| department purge | any closure | -0.4548 | -6.173 to +4.754 | -1.777 to +0.778 |
| department purge | parent ceased | +1.8778 | -3.124 to +6.688 | +0.733 to +2.995 |

Every computable point estimate is at or below the +7.35 reference, the range being
-2.4547 to +2.1838, so the verdict is SURVIVES. U_close, the maximum upper endpoint
over the 12 intervals, is +6.6877 per 1,000, at the department-purge restricted cell
under the commune-cluster scheme. That is the number the manuscript quotes as the bound
on the closure margin, with no direction attached to any point estimate.

Two observations recorded without a verdict attached, because no threshold was
registered for them. The two outcome definitions straddle zero, from -2.4547 to
+2.1838, which is why K3 can only ever be a bound. The SIREN-cluster intervals are
narrower than the commune-cluster ones on this margin, the opposite of the direction
A8's confound predicts, so closure risk is more strongly clustered by commune than by
firm.

## A10 against K4, the wedge is arm reassignment. ADMISSIBLE, SURVIVES

Claim-false control (destination drives the wedge: seat set to commune everywhere, an
outcome-independent 12.4 per cent of exposed rows selected, then event-carrying rows
sent to control communes and event-free rows to other exposed communes): observed omega
+1.43516, permutation null mean +0.30308 with a 2.5 to 97.5 range of +0.29382 to
+0.31494, R 0.2112, and the paired interval excludes zero in all three cohorts. Verdict
OVERTURNED as required, on both limbs of the condition.

Claim-true control (the same outcome-independent 12.4 per cent selection, destinations
drawn uniformly from the union of the 22,910 control and the 845 exposed communes):
omega +0.08727, null mean +0.07536, R 0.8636, paired intervals cover zero in 3 of 3
cohorts. Verdict SURVIVES as required. Attack admissible. This is the construction the
register specified in place of round 1's outcome-dependent A3 claim-true build, and the
substitution the register forbade was not made.

Real data. 45,530 exposed rows carry a seat commune different from the establishment
commune. Observed omega +0.32056 per 1,000. Permuting destinations across those rows,
400 SEED=0 draws, gives a null mean of +0.28678 with a 2.5 to 97.5 range of +0.24936 to
+0.32390, so R is 0.8946 against a SURVIVES floor of 0.70. Paired commune-cluster
intervals on omega: flood2023 +0.32056, -0.0250 to +0.6428; flood2022 +0.34221, -0.0922
to +0.8359; drought2022 -0.32157, -1.7636 to +0.4988. Zero is covered in 3 of 3 cohorts
against a floor of 2. Verdict SURVIVES.

Read plainly: 89.5 per cent of the seat-join versus establishment-join discrepancy is
reproduced by shuffling destinations at random across the same misassigned rows, and
the discrepancy itself is indistinguishable from zero in every cohort. The seat address
carries almost no information beyond the mechanical fact that rows change arms.

## Consequences for the paper

K1 is overturned, K2 has no admissible test, K3 and K4 survive. What is left is a
bounded closure null and a negative measurement result about the seat join, plus the
descriptive register geometry that A7 and A8 printed on the way through: an m band of
10.5 to 11.3 per cent, an x band of 2.7 to 4.1 per cent, f 0.195 and g 0.323.

Journal of Financial Stability and Global Environmental Change are both out of reach on
that. The register's own ladder applies: Data and Policy, then Economics Letters, then
IJDRR, with the French-language sweep in front of all three, and the register's Part 3R
instruction stands, that the insolvency arm is retired with a dated note naming A8.

The three out-of-register corrections registered in Part 3R are still outstanding and
must be applied before any number leaves the workspace: the MDE of 0.43 replaced by an
interval bound, the no-seat share of 0.00 per cent replaced by the cohort-specific
figures above, and the RQ4 lag audit removed. The repository-wide withdrawal sweep has
not been run in this round.

## Deviations from the register

1. A7 handling D. The register says a collapsed pair whose parent code is absent from
   commune_size.parquet is treated as equal and retained. Implemented as: after the
   arrondissement collapse, any row whose commune or seat code is absent from
   commune_size.parquet is retained and treated as equal, not only rows that were
   collapsed. Closest faithful reading, and the harsher one for the claim.
2. A7 handling A. A row with no seat row has no seat code to test for presence, so
   under handling A it is exempt from the code-presence rule and is counted as
   differing, which is what handling A means. Without this, handling C would silently
   delete the rows handling A exists to count.
3. A7 window. The register does not name a per-cohort window, so all three cohorts are
   evaluated alive at the post-window start of 2023-01-01, following round 1's wedge
   attack.
4. A7 claim-false control. The register does not fix what share of synthetic rows sit
   on an arrondissement code. Set programmatically at 30 per cent and printed with the
   result; the control's verdict does not depend on the value.
5. A9 claim-false control. Verdict computed with the registered "any computable cell"
   mapping, which returns OVERTURNED. The register's descriptive sentence that every
   computable cell must fire does not hold, and is reported above rather than used as a
   condition.
6. A10 verdict mapping. The register leaves R at or above 0.70 with exactly one cohort
   covering zero unmapped. The rule used is WEAKENED for that case. It did not arise:
   3 of 3 cohorts covered zero in every run.
7. A10 controls. The register names "the 845" exposed destinations, which is the
   flood-2023 pool. Part (a) runs on three cohorts, so each cohort's control build uses
   its own exposed commune pool. Part (b) is computed on flood-2023 as registered.
8. A8 scheme (c). Implemented as one Poisson(1) draw per commune and one per SIREN,
   shared across both arms, which is the two-way reading; the commune index runs over
   the panel vocabulary and the SIREN index over the union of the two arms.
9. Files. V2-RUN.md is this round-2 log. The round-1 log was copied to
   V2-RUN-ROUND1.md before writing, and the round-1 results block is nested inside
   results/v2_results.json, so no adjudicated record was destroyed.
