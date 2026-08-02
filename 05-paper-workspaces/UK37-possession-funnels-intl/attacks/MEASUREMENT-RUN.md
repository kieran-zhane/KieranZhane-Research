# UK-37 measurement rebuild: run report

Scribe transcription of `results/measurement.json`. No recomputation, no
adjudication. Values are copied from the JSON and shown to at most five decimal
places.

**Revised 2026-08-02 for the repair round.** Six mechanical defects recorded by
the adjudication were repaired in `code/meas`, the register and the SPEC, and the
blocks they touch were re-run into `results/measurement.json`. This report is the
transcription of the repaired object. No verdict was re-adjudicated and no claim
status was touched. Section 8 lists what moved. The one field that changes the
attack table is M9's real verdict, and M9 was inadmissible before the repair and
is inadmissible after it, so C9 is untested either way.

## 1. Run provenance

| field | value |
|---|---|
| script | `code/meas/run_measurement.py` |
| register | `attacks/ATTACK-REGISTER-MEASUREMENT.md` |
| spec | `SPEC-MEASUREMENT.md` |
| seed | 0 |
| run_order | 1. both controls for every attack; 2. real case |
| generated | 2026-08-01T05:06:35 |
| seconds_total | 13370.3 |
| repair round, pass A | `code/meas/repair_2026_08_02.py`, 2026-08-02, 3464 figures moved |
| repair round, pass B | `code/meas/repair_2026_08_02b.py`, 2026-08-02, 4 fields moved, no number |

Inputs, with sha256 as recorded:

| input | path | sha256 |
|---|---|---|
| primary_workbook | `/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research/05-paper-workspaces/UK16-arrears-without-possessions/data/raw/mlar-statistics-detailed-long-run.xlsx` | `b0afc4d91697632cb05ebf8458e303d828dc5214679cf7c5358270de036e7a6d` |
| second_series_csv | `/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research/05-paper-workspaces/UK37-possession-funnels-intl/data/raw/moa-open-data.csv` | `67b8ac6b677928f8a73d90a5a3bfee77c7e0a4bd707add7833bd7533ce1540ee` |
| procedure_module | `/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research/05-paper-workspaces/UK37-possession-funnels-intl/code/meas/meascore.py` | `ca6a5228e301e173ecabf4558322290f9799b2bf557c42b980b67b8db3be4013` |

The procedure module's sha256 moved from
`690099dee935b430d4c62e87556d61a04d2b142515d788412ce6f30c61d8235e` because
`level_shift()` was repaired, and its executable-line count moved from 661 to 690
for the same reason. Both values are recorded at M26. Neither is a claim; M26's
certified property is that the hash is identical before and after every run,
which it is, and that a grep of the executable lines for series-specific tokens
returns zero matches, which it does.

Recorded totals: `n_attacks` 37, `n_admissible` 28, `n_inadmissible` 9.
Among the admissible, SURVIVES M1, M2, M3, M6, M7, M12, M13, M14, M17, M18, M26,
M27, M37 (13); WEAKENED M15, M16, M35 (3); OVERTURNED M4, M5, M8, M21, M24, M28,
M30, M31, M33, M34, M36 (11). Inadmissible M9, M10, M11, M19, M20, M22, M23, M25,
M29 (9). M32 is recorded VOID and is counted inside the admissible set.

## 2. Attack table, M1 to M37

Claim text is the target line from the register. CF is the CONTROL-FALSE verdict,
required OVERTURNED; CT is the CONTROL-TRUE verdict, required SURVIVES.

| attack | claim it tests | CF | CT | admissible | real | reportable |
|---|---|---|---|---|---|---|
| M1 | C1: the published series asserts rho_full = 5.6965 over 2009 to 2025 | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |
| M2 | C2: the eight adjudicating cells are individually large | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |
| M3 | C3: each label-stable segment asserts less than half the straddling contrast | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |
| M4 | C4 restated: the tiling check is a live run-void detector | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED |
| M5 | C5: the Notes sheet dates the reclassification to 2016Q1, one quarter earlier than the statutory date | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED |
| M6 | C6: nine dated reporting-instruction statements, two material | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |
| M7 | C7: a second documented change sits inside the terminal endpoint year | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |
| M8 | C8: a material differential level shift at the documented date | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED |
| M9 | C9: the pre segment is not contaminated, so the integrity branch does not fire | WEAKENED | SURVIVES | no | OVERTURNED | not reportable |
| M10 | C10: 13.7 per cent of the regulated arrears denominator arrives in the move quarter | OVERTURNED | WEAKENED | no | WEAKENED | not reportable |
| M11 | C11: the excised bridge is itself undecided, interval spanning 1.00 | OVERTURNED | OVERTURNED | no | OVERTURNED | not reportable |
| M12 | C12: the width floor fails, SE = 0.7860 against 0.20 | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |
| M13 | C13: the failure is not a small-numbers problem | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |
| M14 | C14: the failure is entirely dispersion, phi 280.05 against an allowance of 18.13 | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |
| M15 | C15: the dispersion is not a pandemic artefact | OVERTURNED | SURVIVES | yes | WEAKENED | WEAKENED |
| M16 | C16: no registered variant rescues the comparison | OVERTURNED | SURVIVES | yes | WEAKENED | WEAKENED |
| M17 | C17: the verdict is UNDERPOWERED at step 1, under both dispersion specifications | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |
| M18 | C18: the procedure returns COLLAPSES when the contrast is false by construction | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |
| M19 | C19: the procedure returns SURVIVES when the contrast is true by construction | OVERTURNED | OVERTURNED | no | OVERTURNED | not reportable |
| M20 | C20: the power floor overrides a favourable truth, at the width floor in C1 and the event floor in C2 | OVERTURNED | OVERTURNED | no | OVERTURNED | not reportable |
| M21 | C21: a documented perimeter move acting alone manufactures a headline of the size and direction predicted | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED |
| M22 | C22 restated: the interval on rho_stable does not separate 1.50 from 2.20 | OVERTURNED | WEAKENED | no | WEAKENED | not reportable |
| M23 | C23: withdrawal is equally not licensed, because the three-part reclassification finding did not fire | OVERTURNED | OVERTURNED | no | OVERTURNED | not reportable |
| M24 | C24 restated: the conjunction of C17, C22 and C23 holds and entails the quoted sentence | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED |
| M25 | C25: the undocumented break scan fires in 9 of 45 candidate quarters | OVERTURNED | OVERTURNED | no | OVERTURNED | not reportable |
| M26 | C26 restated: one module, no series-specific branch, all five states reachable, controls passing on both panels | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |
| M27 | C27 restated: H_screen_at_phi_screen agrees with the realised width-floor outcome | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |
| M28 | C28 second clause: the two segmentation rules produce different verdicts | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED |
| M29 | C29: the width floor, not the event or denominator floor, is the binding constraint | SURVIVES | SURVIVES | no | SURVIVES | not reportable |
| M30 | C30: the CBI series admits the same estimand | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED |
| M31 | C31: the publisher's own documentation dates the contaminating moves to a quarter | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED |
| M32 | C32 restated: controls pass, run not void, procedure completes, verdict deterministic | OVERTURNED | SURVIVES | yes | VOID | VOID |
| M33 | C33: at least one series exercises a terminal state MLAR does not | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED |
| M34 | C34: overdispersion far above Poisson as a rule, not as an exception | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED |
| M35 | C35: MLAR's dispersion is not an outlier within the panel | OVERTURNED | SURVIVES | yes | WEAKENED | WEAKENED |
| M36 | C36: R2-A3 was recorded admissible while its two-sided control had failed, which protocol v2 section 2 does not permit | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED |
| M37 | C37: a positive control can be registered with the confound running in the wrong direction and still pass | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |

M32 carries the recorded void reason: the second full application is DELETED
rather than weakened; M32 is void and M33 is OVERTURNED by cardinality 1, per
section 6 of the register.

M9's real verdict moved from WEAKENED to OVERTURNED in the repair round, because
its MDS80 is now computed on the register's own difference standard error rather
than on the standard error of the differenced regression. M9's two controls did
not move and M9 was inadmissible before the repair and is inadmissible after it,
so nothing the attack returns is reportable and C9 is untested either way. The
totals above are unchanged: 13 SURVIVES, 3 WEAKENED, 11 OVERTURNED, 1 VOID among
the 28 admissible, 9 inadmissible.

## 3. The thirteen recorded deviations

**D1. Controls involving random draws.** Registered: the control verdict is the
modal verdict over seeds 0 to 20 and the per-seed verdicts are printed.
Implemented: exactly that, every control built from a random construction is
evaluated at all 21 seeds and the modal verdict governs. Effect recorded: none.

**D2. M4 control assignment.** Registered: CONTROL-FALSE is the mixed-convention
case, CONTROL-TRUE is the real panel and SYN-A computed from a single loaded
panel. Implemented: CONTROL-FALSE is the interior-cell perturbation, CONTROL-TRUE
is the mixed-convention case together with the held-fixed real panel. Effect
recorded: none on the real verdict, which is read from the registered
falsification conditions unchanged.

**D3. M6 cell population.** Registered: three pattern families over every
non-numeric cell of every sheet. Implemented: over every non-numeric cell of every
sheet of at least 25 characters carrying at least one reporting-instruction
keyword, the filter the adjudicated enumeration used. Effect recorded: the union
count is 9, the registered value.

**D4. M8, M9 and M25 estimation sample.** Registered: re-run the R2-A3 step 2
level-shift estimator unchanged. Implemented: the level-shift estimator runs on
the published panel from its first quarter, which is the sample R2-A3 and the
restriction test used; the procedure itself runs on the claimed span from the base
year. Effect recorded: reproduces the adjudicated differences and standard errors
exactly.

**D5. M25 CONTROL-TRUE planting.** Registered: SYN-A0 with nine differential
shifts of 0.5 log points planted at nine of the 45 candidate quarters.
Implemented: nine shifts of +0.5 planted cumulatively, the literal reading; an
alternating-sign variant was also run and is reported. Effect recorded: the
control fails under both variants, for the reason recorded against M25.

**D6. M27 CONTROL-FALSE mechanism.** Registered: a series whose published counts
are large at the start and end of the record but tiny in the four adjudicating
endpoint years. Implemented: a series whose published record extends well beyond
the adjudicating window at both ends, so the first and last complete published
years are not adjudicating years, with the terminal years excluded as endpoints by
the chronology. Effect recorded, corrected in the repair round: the substitute
delivers the two disagreements the falsification condition counts, but in the
MIRROR of the registered direction. The recorded control carries
`H_screen_at_phi_screen` of 0.435209 and 0.550265, both predicting failure,
against realised width-floor passes on both books. It is NOT the registered
construction of `H_screen` at or above 1 against a realised failure, and the
earlier wording of this note, which said the registered property was met on both
books, was wrong. The control still discharges its function, which is to make the
attack return OVERTURNED when the screening statistic and the realised outcome
part company. Registered as amendment A2 in the attack register.

**D7. M28 CONTROL-FALSE construction.** Registered: a constructed panel where the
documented date and the largest data-driven break fall in the same quarter.
Implemented: a dispersed panel carrying a dominant undocumented break, on which
the two rules return the same terminal verdict at every seed. Effect recorded:
none on the real verdict.

**D8. M27, M28, M32 and M33 second panel.** Registered: the demonstration set
contains the second published series. Implemented: the second full application is
deleted under SPEC section 3.3, so M27's demonstration set is the two books of the
primary series, M28 runs on the primary panel only, M32 is void and M33 is decided
on a demonstration set of one. Effect recorded: recorded against each attack.

**D9. M30 reconciliation rule.** Registered: check that the sum over Entity Group
and Format equals the published total where a total row exists, to 0.5 per cent.
Implemented: the open second-series file publishes no total row over Entity Group
or Format, so the publisher's own stock-flow identity across the repossessions
block is used instead, at the same tolerance. Effect recorded: the identity also
settles the flow-versus-stock check the register asks for.

**D10. M14 and M15 dispersion allowance.** Registered: OVERTURNED if
`phi_min_grid` is at or below 18.132. Implemented: the constant 18.132 is held
fixed across the real case and both controls, exactly as the register writes it.
Effect recorded: none.

**D11. M37 overlapping bands.** Registered: OVERTURNED if the crossing is further
than 0.02 from 1.00; WEAKENED if the crossing lies between 0.02 and 0.10 from
1.00. Implemented: WEAKENED inside 0.02 to 0.10, OVERTURNED beyond 0.10. Effect
recorded: none, the measured crossing is at 1.000000.

**D12. M26 both panels.** Registered: run the four controls on both panels through
the same module and record eight verdicts. Implemented: the four controls are run
through the same module under the two call configurations the two panels require,
giving eight verdicts. Effect recorded: recorded against M26.

**D13. M4, M27 and M28 control substitutions, register amendment.** Registered:
the register requires every replaced control construction to be appended to its
amendment log, and the log recorded None. Implemented: amendments A1 (M4), A2
(M27) and A3 (M28) appended to `attacks/ATTACK-REGISTER-MEASUREMENT.md`,
append-only, with the reason for each substitution and what the substitute
actually built; A4 and A5 record the two code repairs that touch a registered
quantity. Effect recorded: no number moves. M4 and M28 returned OVERTURNED, so
nothing is certified on a substituted control, and M27's substitution is now
described in the direction it was actually built.

## 4. Adjudicated values taken unchanged from the restriction test

Source recorded in the JSON: `attacks/v2r3_restriction.json`. These are the
restriction test's own outputs, carried across without recomputation, and the
repair round did not touch them. Two consequences follow and both are stated here
rather than left to be inferred. The C8 level shifts in this section are the
restriction test's, computed under its own break set and under the standard error
that section 2.3 of the register had not yet been enforced against; the level
shifts this pipeline computes are in section 5, they name their break set, and
they carry both standard errors. The C25 break-scan line in this section is
likewise the restriction test's; the scan this pipeline runs is in section 5 and,
on the register's own difference standard error, fires in none of its 45
candidate quarters.

| item | value |
|---|---|
| C1 rho_full | 5.69653 |
| C3 rho_pre, rho_post | 1.68746, 1.68450 |
| C4 tiling residual | 0.0 |
| C8 level shift 2016Q1 | -0.51822 |
| C8 level shift 2016Q2 | -0.46868 |
| C11 rho_bridge | 2.00404, 95 per cent interval [0.73270, 5.48134] |
| C14 phi | 280.05281, 292.76921 |
| C17 verdict | UNDERPOWERED |

C2, the eight adjudicating cells, possessions P and arrears denominator A:

| cell | P | A |
|---|---|---|
| regulated 2009 | 36978.0 | 217796.5 |
| regulated 2015 | 7077.0 | 125754.0 |
| regulated 2018 | 4620.0 | 137601.0 |
| regulated 2025 | 4940.0 | 135745.75 |
| non_regulated 2009 | 15985.0 | 170320.0 |
| non_regulated 2015 | 4050.0 | 77150.75 |
| non_regulated 2018 | 2973.0 | 47367.5 |
| non_regulated 2025 | 4478.0 | 39076.75 |

C10, the perimeter jump. Status run, quarter 2016Q2, preceding quarters 2015Q2,
2015Q3, 2015Q4, 2016Q1. Regulated: A at break 148688.0, mean of the previous four
quarters 128273.5, change 20414.5, change 15.9148 per cent. Non-regulated: A at
break 62108.0, mean of the previous four quarters 71856.75, change -9748.75,
change -13.5669 per cent. Implied share of the regulated arrears denominator
0.13730. Recorded note: descriptive only; the register forbids using a small
measured jump to argue that a COLLAPSES verdict should be disregarded.

C12, the width floor: threshold SE 0.2, threshold interval ratio 2.2, k 1.23077,
sum of inverse P over the eight cells 0.00146, phi times that sum 0.40786, allowed
by register 0.02641, SE 0.78602, interval ratio 21.78437, MDE80 9.04692, MDE80
implied by the floor 1.7514, maximum phi the floor allows at these counts 18.132,
passes false.

C15, sub-window phi: pre 2009 to 2015 152.7853; post 2018 to T 206.931; post 2018
to T excluding 2020 and 2021 60.8009.

C25, the break scan: 45 candidates, firing at 2015Q4, 2021Q1, 2021Q3, 2021Q4,
2022Q1, 2025Q1, 2025Q2, 2025Q3, 2025Q4 (nine quarters). Maximum at 2015Q4,
difference regulated minus non-regulated -0.41044, 95 per cent interval [-0.59881,
-0.22206], fires true.

Step 0 of the run records the generalised module against these adjudicated
values, identical on 10 of 10 quantities: rho_pre 1.68746, rho_post 1.68450,
rho_bridge 2.00404, rho_full 5.69653, rho_stable 3.61747, se_ln_rho_stable
0.78602, MDE80 9.04692, k 1.23077, phi_segment_dummy 280.05281, verdict
UNDERPOWERED.

## 5. Primary-series procedure output

Label primary; stock convention mean4Q, alternative Q4; phi specification
segment_dummy. Ladder: survives lower bound 2.2, collapses lower bound 1.5,
segment floor 1.2. Floors: event 25, denominator 500, width SE 0.2, width ratio
2.2.

Segmentation, status segmented: base year 2009, pre end 2015, post base 2018,
terminal year 2025, first documented change 2016Q1, last documented change 2016Q3,
buffer 6 quarters, pre-end fallback 2013, post-base alternative 2019, endpoint
years excluded 2016, 2017, 2020, 2021, complete years 2009 to 2025 inclusive
(17 years).

Phi used 280.05281 under segment_dummy (n 120, df 108); the literal
specification gives 292.76921 (n 120, df 110).

Level shifts. Two difference standard errors are printed for every level shift.
`se registered` is `sqrt(se_R^2 + se_N^2)`, which is what section 2.3 of the
register fixes and is therefore the primary quantity; `se HAC differenced` is the
Newey-West standard error of the differenced regression, which earlier runs
reported under the primary name. The books' residuals correlate at about 0.92,
which is why the two differ by a factor of two to five. `fires` reads the
registered interval; `fires (HAC)` reads the other one and is printed only so the
change is auditable.

| target | breaks used | regulated gamma (se) | non-regulated gamma (se) | difference | se registered | 95 per cent interval, registered | fires | se HAC differenced | 95 per cent interval, HAC | fires (HAC) |
|---|---|---|---|---|---|---|---|---|---|---|
| 2016Q1 | 2014Q2, 2016Q1, 2016Q2, 2020Q1 | -0.53895 (0.1826) | -0.10936 (0.15729) | -0.4296 | 0.241 | [-0.9112, 0.05201] | false | 0.04404 | [-0.5176, -0.34159] | true |
| 2016Q2 | 2014Q2, 2016Q2, 2020Q1 | -0.93995 (0.30489) | -0.46661 (0.20167) | -0.47333 | 0.36555 | [-1.20361, 0.25694] | false | 0.13446 | [-0.74196, -0.20471] | true |
| 2016Q3 | 2014Q2, 2016Q2, 2016Q3, 2020Q1 | -0.35016 (0.16659) | -0.08109 (0.11522) | -0.26907 | 0.20255 | [-0.67384, 0.1357] | false | 0.06301 | [-0.39499, -0.14314] | false |

Residual correlation 0.91812, 0.91334 and 0.91516 respectively, `corr_corrected`
false in all three, 69 quarters in all three. The differences themselves did not
move; only which standard error stands beside them did.

Integrity tests, on the same two standard errors. 2014Q2 difference -0.24449,
registered se 0.49403, registered interval [-1.23143, 0.74244], exceeds trigger
false, excludes zero false, fires false; HAC differenced se 0.12915, interval
[-0.5025, 0.01352]. 2015Q2 difference -0.27698, registered se 0.42627, registered
interval [-1.12856, 0.5746], exceeds trigger false, excludes zero false, fires
false; HAC differenced se 0.13109, interval [-0.53886, -0.01509]. Integrity branch
fires false, primary variant V1. The branch's non-firing is unchanged, but the
route to it is: under the registered standard error neither interval excludes
zero, whereas under the differenced-regression one the 2015Q2 interval did.

Undocumented break scan: 45 candidates, maximum absolute difference at 2021Q3,
difference 0.45407, registered se 0.34253, registered interval [-0.23021,
1.13835], fires false; on the registered standard error the scan fires in 0 of 45
candidate quarters. The same maximum carries a differenced-regression se of
0.10563 and interval [0.24305, 0.66509], on which it fires, and on that standard
error 11 quarters fire: 2015Q4, 2021Q1, 2021Q3, 2021Q4, 2022Q1, 2022Q2, 2024Q4,
2025Q1, 2025Q2, 2025Q3, 2025Q4. Both counts are recorded, `n_firing` 0 and
`n_firing_hac_differenced` 11. No claim rests on either: C25 is untested, its
attack M25 having been inadmissible, and the register forbids the manuscript the
2015Q4 break.

Variants:

| variant | windows pre / bridge / post | convention | rho_pre | rho_bridge | rho_post | rho_full | rho_stable | SE(ln rho_stable) | LB | interval ratio | MDE80 | k | band |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V1 (primary) | 2009-2015 / 2015-2018 / 2018-2025 | mean4Q | 1.68746 | 2.00404 | 1.68450 | 5.69653 | 3.61747 | 0.78602 | 0.77506 | 21.78437 | 9.04692 | 1.23077 | COLLAPSES |
| V2 | 2009-2013 / 2013-2018 / 2018-2025 | mean4Q | 1.31906 | 2.56374 | 1.68450 | 5.69653 | 3.19406 | 0.85269 | 0.60051 | 28.29064 | 10.90507 | 1.45455 | COLLAPSES |
| V3 | 2009-2015 / 2015-2019 / 2019-2025 | mean4Q | 1.68746 | 2.18135 | 1.54758 | 5.69653 | 3.59622 | 0.82726 | 0.71067 | 25.60693 | 10.15519 | 1.33333 | COLLAPSES |
| V4 | 2009-2015 / 2015-2018 / 2018-2025 | Q4 | 1.58578 | 2.02066 | 1.69383 | 5.42757 | 3.37394 | 0.78602 | 0.72288 | 21.78437 | 9.04692 | 1.23077 | COLLAPSES |

All four variants record `status` computed, `informative` false, tiling identity
log residual 0.0 with `tiling_identity_ok` true, and a single failing floor, the
width floor. Governing intervals, all analytic: V1 [0.77506, 16.88407], V2
[0.60051, 16.98889], V3 [0.71067, 18.19807], V4 [0.72288, 15.74741]. Realised
maximum phi and H: V1 18.13153 and 0.06474, V2 15.40711 and 0.05502, V3 16.36872
and 0.05845, V4 18.13153 and 0.06474. Minimum cell P and A: V1 2973.0 and
39076.75, V2 2973.0 and 39076.75, V3 3555.0 and 39076.75, V4 2973.0 and 37002.0.
V1 also records ln rho_stable 1.28578, rho_bridge se 0.51336, rho_bridge interval
[0.73270, 5.48134], minimum segment rho 1.68450, T 2025, S 16, L_pre 6, L_post 7.

Decision: verdict UNDERPOWERED at step 1, primary variant V1, reason and sole
failing floor "width floor: SE(ln rho_stable) = 0.7860 > 0.2", no downgrades
applied, LB 0.77506. Procedure verdict UNDERPOWERED.

Reclassification finding: label NONE_OF_THE_THREE_REGISTERED_LABELS, condition i
false, condition ii true, condition iii false, rho_full 5.69653, rho_bridge
2.00404, interval [0.73270, 5.48134].

Transferred controls through the primary configuration:

| control | required | verdict | pass | rho_full | rho_stable | LB | SE | failing floors |
|---|---|---|---|---|---|---|---|---|
| SYN-A | COLLAPSES | COLLAPSES | true | 2.97673 | 1.06228 | 0.89760 | 0.08594 | none |
| SYN-B | SURVIVES | SURVIVES | true | 7.98377 | 3.02779 | 2.52561 | 0.09253 | none |
| SYN-C1 | UNDERPOWERED | UNDERPOWERED | true | 19.39701 | 2.79600 | 1.54568 | 0.27580 | width floor, SE = 0.2758 > 0.2 |
| SYN-C2 | UNDERPOWERED | UNDERPOWERED | true | 18.06135 | 2.52552 | 1.02183 | 0.41697 | event floor, min cell P = 20.0 < 25; denominator floor, min cell A = 446.0 < 500; width floor, SE = 0.4170 > 0.2 |

Screening statistic on the two primary books:

This table carries `H_screen_at_phi_screen`, the screening headroom evaluated at
`phi_screen`. It is not `H_screen_at_phi_min_grid`, the headroom at the most
favourable defensible dispersion, which is the field M35 ranks on and which for
the regulated book is 0.293119 against the 0.041911 below. The two are separate
statistics under separate registered computations and shared one name until the
repair round.

| book | n quarters | df | phi_screen | first, last complete year | P_first | P_last | sum inverse | k_screen | phi_max_screen | H_screen_at_phi_screen | predicted width floor | event floor | min endpoint year total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EW possessions, regulated book | 77 | 72 | 580.40188 | 2007, 2025 | 14502.0 | 4940.0 | 0.00109 | 1.23077 | 24.32545 | 0.04191 | fail | pass | 4940.0 |
| EW possessions, non-regulated book | 77 | 72 | 212.77442 | 2007, 2025 | 13407.0 | 4478.0 | 0.00119 | 1.23077 | 22.1602 | 0.10415 | fail | pass | 4478.0 |

M27's agreement table over these two books carries `H_screen_at_phi_screen` and
records 0.04191 and 0.10415, predicted fail and realised fail in both rows, zero
disagreements, signature ["counts"], no disallowed arguments, comparability H_a
6.29112 and H_b 6.69933, H_seasonal 7.96535 and H_flat 6.78531, relative gap
0.06489.

## 6. The screening panel: 245 computed series

246 rows were assembled, 245 are computed and 1 is not, and every count below is
over the 245 computed. The share the earlier version of this report gave, 0.9959,
was a computed numerator over an uncomputed denominator and has been removed. The
statement is that `H_screen_at_phi_min_grid` is below 1 in 245 of 245 computed
series, which M34 records as `n_H_screen_at_phi_min_grid_below_one` 245,
`width_floor_statement` "245 of 245 computed series",
`share_over_computed_series` 1.0, `n_series_assembled` 246, `n_series_computed`
245, `n_series_not_computed` 1, `denominator` "computed series only". Every
computed row also records `predicted_width_floor` fail.

The per-publisher table below carries `H_screen_at_phi_screen`; the panel-wide
width-floor count in the paragraph above carries `H_screen_at_phi_min_grid`. Both
columns exist on every computed row and they are not interchangeable.

| publisher | grain | rows | computed | H_screen_at_phi_screen min (series) | H_screen_at_phi_screen max (series) | event floor passes |
|---|---|---|---|---|---|---|
| Ministry of Justice | court | 210 | 209 | 0.00289 (EW mortgage repossessions, Woolwich County Court) | 0.08342 (EW mortgage repossessions, Wellingborough County Court) | 114 of 209 |
| Ministry of Justice | national | 4 | 4 | 0.01420 (EW mortgage repossessions) | 0.03083 (EW mortgage claims) | 4 of 4 |
| Consejo General del Poder Judicial | TSJ | 19 | 19 | 0.01493 (ES ejecuciones presentadas, CASTILLA - LA MANCHA) | 0.11368 (ES ejecuciones presentadas, ASTURIAS, PRINCIPADO) | 17 of 19 |
| Consejo General del Poder Judicial | national | 2 | 2 | 0.04417 (ES ejecuciones hipotecarias presentadas) | 0.29658 (ES lanzamientos practicados) | 2 of 2 |
| Central Bank of Ireland | format | 4 | 4 | 0.00032 (IE repossessions, Banks PDH) | 0.05049 (IE repossessions, Non-Banks PDH) | 2 of 4 |
| Central Bank of Ireland | national | 4 | 4 | 0.00014 (IE repossessions, Banks) | 0.04905 (IE repossessions, Non-Banks) | 3 of 4 |
| FCA and Bank of England | national | 2 | 2 | 0.04191 (EW possessions, regulated book) | 0.10415 (EW possessions, non-regulated book) | 2 of 2 |
| Instituto Nacional de Estadistica | national | 1 | 1 | 0.02636 (ES ejecuciones iniciadas, vivienda principal) | 0.02636 (same series) | 1 of 1 |

By publisher the panel is Ministry of Justice 214, Consejo General del Poder
Judicial 21, Central Bank of Ireland 8, FCA and Bank of England 2, Instituto
Nacional de Estadistica 1. By grain it is court 210, TSJ 19, national 13,
format 4. Across all computed rows the event floor passes in 145 and fails in
100.

The single non-computed row is EW mortgage repossessions, Mayors and City of
London Court, Ministry of Justice, court grain, status "fewer than two complete
calendar years"; it records `phi_screen` 0.27732 and null for `n_quarters`,
`H_screen_at_phi_screen`, `predicted_width_floor`, `event_floor_pass`,
`min_endpoint_year_total`, `phi_min_grid`, `phi_max_grid` and
`H_screen_at_phi_min_grid`. M34 names it and its status in
`series_not_computed`, and it is excluded from every denominator.

Panel-wide dispersion recorded at M34: `phi_min_grid` median 1.59591, q1 1.23592,
q3 2.51042; `phi_max_grid` median 28.52714.

M35 ranks the primary regulated book within the 13-series national subset on
`H_screen_at_phi_min_grid`, and it records `ranked_on` as
"H_screen_at_phi_min_grid, NOT H_screen_at_phi_screen"; value 0.29312, which is
the headroom at the most favourable defensible dispersion and not the 0.04191 the
tables above carry. Rank 6 of 13; panel median 0.34786, q1
0.04192, q3 0.40266, IQR 0.36074, Tukey fence [-0.49918, 0.94377], panel extremum
false, outside fence false. Leave-one-publisher-out ranks: Central Bank of Ireland
2, Consejo General del Poder Judicial 6, Instituto Nacional de Estadistica 5,
Ministry of Justice 6; ranks moving more than two, Central Bank of Ireland.

### Synthetic control rows beside the panel

All three columns below carry `H_screen_at_phi_screen`.

| construction | where recorded | n | phi_screen range | H_screen_at_phi_screen range | predicted width floor | event floor | H_screen_at_phi_screen below 1 |
|---|---|---|---|---|---|---|---|
| pure Poisson 0 to 9 | M34 CONTROL-FALSE | 10 | 0.73194 to 1.19615 | 18.03129 to 29.42231 | pass, all 10 | pass, all 10 | 0 of 10, share 0.0 |
| NB(100) 0 to 9 | M34 CONTROL-TRUE | 10 | 71.59531 to 112.98783 | 0.14644 to 0.27965 | fail, all 10 | pass, all 10 | 10 of 10, share 1.0 |
| SYN-THIN, thin book | `SYN_THIN_screening_row` | 1 | not recorded | 0.00904 | width floor false | event floor false | 1 of 1 |

Grid dispersion for the two synthetic sets: pure Poisson `phi_min_grid` median
0.75811, q1 0.69889, q3 0.90775, `phi_max_grid` median 27.76628; NB(100)
`phi_min_grid` median 85.5921, q1 76.3419, q3 93.47061, `phi_max_grid` median
107.72763. SYN-THIN is recorded as publisher synthetic, grain national, minimum
endpoint year total 24.0.

M35's two controls carry the same target value 0.29312 against synthetic panels of
10: CONTROL-FALSE rank 1 of 10, panel median 27.13659, q1 22.42541, q3 28.80282,
IQR 6.37741, fence [12.85929, 38.36893], panel extremum true, outside fence true,
verdict OVERTURNED at all 21 seeds; CONTROL-TRUE rank 6 of 10, panel median
0.27679, q1 0.09627, q3 0.57984, IQR 0.48357, fence [-0.62909, 1.30519], panel
extremum false, outside fence false, verdict SURVIVES at all 21 seeds.

## 7. The SPEC section 3.3 fallback

Fires: true.

Trigger, as recorded: M31 OVERTURNED, the second series' reclassification dates
cannot be established from the publisher's own documentation to a quarter, because
no publisher documentation is on disk and no download was made.

Consequence, as recorded: the second full application is DELETED rather than
weakened; M32 is void and M33 is OVERTURNED by cardinality 1, per section 6 of the
register.

Deviation D8 records the downstream effect on the four coupled attacks: M27's
demonstration set becomes the two books of the primary series, M28 runs on the
primary panel only, M32 is void and M33 is decided on a demonstration set of one.

## 8. The repair round of 2026-08-02

Six mechanical defects were recorded by the adjudication of 2026-08-02 and all six
are repaired. Nothing below re-adjudicates anything: every verdict in this report
is whatever the unchanged falsification conditions return on the repaired code,
and no claim status was touched. `results/measurement.json` records the whole of
it at `repair_round`, including the 3464 individual figures pass A moved and the 4
fields pass B moved.

| defect | where it was | what was done |
|---|---|---|
| 1. level-shift standard error | `meascore.py level_shift()` reported the HAC error of the differenced regression under the name the register fixes at section 2.3 | the registered `sqrt(se_R^2 + se_N^2)` is now the primary `difference_se` and drives `ci_excludes_zero` and `fires`; the differenced-regression value is printed beside it as `difference_se_hac_differenced` with its own interval and flag, for every level shift the pipeline reports |
| 2. B3 break-set provenance | the JSON printed B3 as five quarters including 2015Q2, which no M6 enumeration returns | the computation was right and the field was wrong: B3 on the real panel is now printed as the registered three plus every M6 union quarter inside the span, ten distinct quarters, with its provenance string; the synthetic controls' B3 is labelled as a constructed stand-in |
| 3. panel denominator | M34 reported 245 of 246 with a share of 0.9959, a computed numerator over an uncomputed denominator | restated as 245 of 245 computed, with the uncomputed series named and its status recorded, and 0.9959 removed |
| 4. two statistics sharing one name | the panel column and M35's ranking statistic were both called `H_screen` | they are `H_screen_at_phi_screen` and `H_screen_at_phi_min_grid` everywhere, and every table that carries either says which |
| 5. control substitutions | M4, M27 and M28 had their claim-FALSE constructions replaced and the amendment log said None | amendments A1 to A5 appended to the attack register, append-only; M27's deviation note corrected to the mirror direction the control was actually built in |
| 6. SPEC wording | the SPEC said the width floor fails by a factor of about four on MDE | corrected to 5.166, which is MDE80 9.046915 against the 1.7514 the floor implies |

Figures that moved and are worth naming. Every level-shift standard error and
interval in section 5, and the firing flags that read them. M9's MDS80, from
0.336268 and 0.342909 to 1.379453 and 1.112394 at 2014Q2 and 2015Q2, which moves
M9's real verdict from WEAKENED to OVERTURNED; M9 was and remains inadmissible.
The undocumented break scan's firing count on the primary panel, from 11 to 0 on
the registered standard error, with 11 retained beside it as the
differenced-regression count. `meascore.py`'s sha256 and its executable-line
count, 661 to 690, both recorded at M26. Everything else that moved is a field
rename or a field addition.

### M8's break sets, their provenance and both standard errors

B1 is the single tested break alone, no other break in the design. B2 is the
registered set {2014Q2, 2016Q2, 2020Q1}. B3 is that registered set plus every
quarter the M6 union enumeration returns inside 2009 to 2025, which is eight
quarters (2015Q1, 2015Q4, 2016Q1, 2019Q4, 2020Q1, 2020Q2, 2024Q3, 2025Q2), giving
ten distinct quarters: 2014Q2, 2015Q1, 2015Q4, 2016Q1, 2016Q2, 2019Q4, 2020Q1,
2020Q2, 2024Q3, 2025Q2. The tested date is added to the design where it is not
already in the set, and the `breaks` field beside each row is the membership
actually fitted. The M8 falsification conditions read `ci95_corr`, the correlation
correction M8 registers explicitly, and that column did not move.

| row | breaks fitted | difference | se registered | 95 per cent interval, registered | se HAC differenced | 95 per cent interval, HAC | se corr | 95 per cent interval, corr |
|---|---|---|---|---|---|---|---|---|
| B1 at 2016Q1 | 2016Q1 | -0.51418 | 0.44106 | [-1.393, 0.36465] | 0.13194 | [-0.77706, -0.25129] | 0.13713 | [-0.78742, -0.24094] |
| B1 at 2016Q2 | 2016Q2 | -0.49086 | 0.45841 | [-1.40426, 0.42254] | 0.14709 | [-0.78394, -0.19777] | 0.15026 | [-0.79026, -0.19146] |
| B2 at 2016Q1 | 2014Q2, 2016Q1, 2016Q2, 2020Q1 | -0.4271 | 0.21361 | [-0.85303, -0.00117] | 0.03816 | [-0.5032, -0.351] | 0.06121 | [-0.54915, -0.30505] |
| B2 at 2016Q2 | 2014Q2, 2016Q2, 2020Q1 | -0.46868 | 0.30091 | [-1.06853, 0.13118] | 0.11675 | [-0.70141, -0.23594] | 0.11304 | [-0.69402, -0.24334] |
| B3 at 2016Q1 | the ten quarters above | -0.26491 | 0.01937 | [-0.3036, -0.22623] | 0.00409 | [-0.27308, -0.25675] | 0.00622 | [-0.27733, -0.25249] |
| B3 at 2016Q2 | the ten quarters above | -0.07387 | 0.14801 | [-0.36946, 0.22173] | 0.05298 | [-0.17968, 0.03195] | 0.04861 | [-0.17095, 0.02321] |

The two B3 differences, -0.26491 and -0.07387, are the values that overturn M8:
both are below the registered materiality trigger of 0.35 once the publisher's
other documented quarters are modelled as breaks. They are unchanged by the
repair; only the set beside them is now named correctly.

Figures that did NOT move, and were checked: rho_full 5.69653, rho_pre 1.68746,
rho_post 1.68450, rho_stable 3.61747, SE(ln rho_stable) 0.78602, MDE80 9.04692,
the eight adjudicating cells, phi 280.05281 and 292.76921, the procedure's
terminal state UNDERPOWERED at step 1 on the width floor, M27's 0.041911 and
0.104149 and its 6.49 per cent comparability gap, and M35's 0.293119 at rank 6 of
13 inside a Tukey fence of [-0.499184, 0.943765]. Every block the repair touched
was rebuilt read-only from the current modules and compared leaf by leaf against
the stored object: zero mismatches.
