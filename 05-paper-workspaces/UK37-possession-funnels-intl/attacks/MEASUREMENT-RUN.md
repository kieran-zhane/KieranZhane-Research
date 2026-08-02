# UK-37 measurement rebuild: run report

Scribe transcription of `results/measurement.json`. No recomputation, no
adjudication. Values are copied from the JSON and shown to at most five decimal
places.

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

Inputs, with sha256 as recorded:

| input | path | sha256 |
|---|---|---|
| primary_workbook | `/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research/05-paper-workspaces/UK16-arrears-without-possessions/data/raw/mlar-statistics-detailed-long-run.xlsx` | `b0afc4d91697632cb05ebf8458e303d828dc5214679cf7c5358270de036e7a6d` |
| second_series_csv | `/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research/05-paper-workspaces/UK37-possession-funnels-intl/data/raw/moa-open-data.csv` | `67b8ac6b677928f8a73d90a5a3bfee77c7e0a4bd707add7833bd7533ce1540ee` |
| procedure_module | `/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research/05-paper-workspaces/UK37-possession-funnels-intl/code/meas/meascore.py` | `690099dee935b430d4c62e87556d61a04d2b142515d788412ce6f30c61d8235e` |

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
| M9 | C9: the pre segment is not contaminated, so the integrity branch does not fire | WEAKENED | SURVIVES | no | WEAKENED | not reportable |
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
| M27 | C27 restated: H_screen agrees with the realised width-floor outcome | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES |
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

## 3. The twelve recorded deviations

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
the chronology. Effect recorded: the required property, H_screen at or above 1
while the realised width floor fails, is met on both books.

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

## 4. Adjudicated values taken unchanged from the restriction test

Source recorded in the JSON: `attacks/v2r3_restriction.json`.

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

Level shifts:

| target | breaks used | regulated gamma (se) | non-regulated gamma (se) | difference (se) | 95 per cent interval | fires |
|---|---|---|---|---|---|---|
| 2016Q1 | 2014Q2, 2016Q1, 2016Q2, 2020Q1 | -0.53895 (0.1826) | -0.10936 (0.15729) | -0.4296 (0.04404) | [-0.5176, -0.34159] | true |
| 2016Q2 | 2014Q2, 2016Q2, 2020Q1 | -0.93995 (0.30489) | -0.46661 (0.20167) | -0.47333 (0.13446) | [-0.74196, -0.20471] | true |
| 2016Q3 | 2014Q2, 2016Q2, 2016Q3, 2020Q1 | -0.35016 (0.16659) | -0.08109 (0.11522) | -0.26907 (0.06301) | [-0.39499, -0.14314] | false |

Residual correlation 0.91812, 0.91334 and 0.91516 respectively, `corr_corrected`
false in all three, 69 quarters in all three.

Integrity tests: 2014Q2 difference -0.24449 (se 0.12915), interval [-0.5025,
0.01352], exceeds trigger false, excludes zero false, fires false. 2015Q2
difference -0.27698 (se 0.13109), interval [-0.53886, -0.01509], exceeds trigger
false, excludes zero true, fires false. Integrity branch fires false, primary
variant V1.

Undocumented break scan: 45 candidates, maximum absolute difference at 2021Q3,
difference 0.45407, interval [0.24305, 0.66509], fires true; 11 firing quarters,
2015Q4 (-0.40961, [-0.61891, -0.20031]), 2021Q1 (0.41824, [0.14886, 0.68762]),
2021Q3 (0.45407, [0.24305, 0.66509]), 2021Q4 (0.41584, [0.19847, 0.63321]),
2022Q1 (0.40385, [0.17643, 0.63128]), 2022Q2 (0.36741, [0.11713, 0.6177]),
2024Q4 (0.35178, [0.13224, 0.57132]), 2025Q1 (0.39235, [0.20892, 0.57578]),
2025Q2 (0.40607, [0.23959, 0.57255]), 2025Q3 (0.39984, [0.23282, 0.56685]),
2025Q4 (0.38239, [0.20357, 0.56121]).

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

| book | n quarters | df | phi_screen | first, last complete year | P_first | P_last | sum inverse | k_screen | phi_max_screen | H_screen | predicted width floor | event floor | min endpoint year total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EW possessions, regulated book | 77 | 72 | 580.40188 | 2007, 2025 | 14502.0 | 4940.0 | 0.00109 | 1.23077 | 24.32545 | 0.04191 | fail | pass | 4940.0 |
| EW possessions, non-regulated book | 77 | 72 | 212.77442 | 2007, 2025 | 13407.0 | 4478.0 | 0.00119 | 1.23077 | 22.1602 | 0.10415 | fail | pass | 4478.0 |

M27's agreement table over these two books records H_screen 0.04191 and 0.10415,
predicted fail and realised fail in both rows, zero disagreements, signature
["counts"], no disallowed arguments, comparability H_a 6.29112 and H_b 6.69933,
H_seasonal 7.96535 and H_flat 6.78531, relative gap 0.06489.

## 6. The 246-series screening panel

245 rows are computed and 1 is not. Every computed row records
`predicted_width_floor` fail, and `H_screen` below 1 in all 245 (M34 records
`n_H_screen_below_one` 245, `share_H_screen_below_one` 0.9959).

| publisher | grain | rows | computed | H_screen min (series) | H_screen max (series) | event floor passes |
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
`H_screen`, `predicted_width_floor`, `event_floor_pass`,
`min_endpoint_year_total`, `phi_min_grid`, `phi_max_grid` and
`H_screen_at_phi_min`.

Panel-wide dispersion recorded at M34: `phi_min_grid` median 1.59591, q1 1.23592,
q3 2.51042; `phi_max_grid` median 28.52714.

M35 ranks the primary regulated book within the 13-series national subset on the
field it names `H_screen`, value 0.29312, rank 6 of 13; panel median 0.34786, q1
0.04192, q3 0.40266, IQR 0.36074, Tukey fence [-0.49918, 0.94377], panel extremum
false, outside fence false. Leave-one-publisher-out ranks: Central Bank of Ireland
2, Consejo General del Poder Judicial 6, Instituto Nacional de Estadistica 5,
Ministry of Justice 6; ranks moving more than two, Central Bank of Ireland.

### Synthetic control rows beside the panel

| construction | where recorded | n | phi_screen range | H_screen range | predicted width floor | event floor | H_screen below 1 |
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
