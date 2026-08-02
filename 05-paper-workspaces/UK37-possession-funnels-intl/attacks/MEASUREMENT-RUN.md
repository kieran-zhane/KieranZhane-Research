# UK-37 measurement rebuild: run report, all three runs

Scribe transcription. No recomputation, no adjudication. Values are copied from the results objects and
shown to at most six decimal places.

Rewritten 2026-08-02 by the RECORD KEEPER. The previous version of this file transcribed the primary run
only and did not carry the re-registered results or the second application at all. It now carries all
three, and it names the single authoritative object they were merged into.

## 0. The four objects and which one is authoritative

| object | script | scope | run | sha256 | status |
|---|---|---|---|---|---|
| `results/measurement.json` | `run_measurement.py` | M1 to M37, primary series | 2026-08-01T05:06:35, repaired 2026-08-02, 13370.3s | `4b6f9d36bcaca1481483d250f0456b176d4767928b0eece98bc790a6f618391f` | superseded in part, retained |
| `results/measurement_reregistered.json` | `run_rereg.py` | the nine re-registered attacks, M29 split | 2026-08-02T07:00:59, 32.2s | `e9d7219efc4d4e497955a847af83f1386038e3f150523bcb7038b683ccd47e3b` | governing for its ten rows |
| `results/measurement_second.json` | `second_application.py` | M30 to M33, Central Bank of Ireland panel | 2026-08-02T05:44:32Z | `681038a7aadc7dca591a6b41ec39f4d65fd8967456b476cf62b37d905ce73352` | governing for its four rows |
| `results/measurement_final.json` | RECORD KEEPER merge | all 38 entries, one row each | 2026-08-02 | rebuilt on demand | AUTHORITATIVE |

Every number the manuscript asserts must come from a certified claim in the certification repair round
or from `results/measurement_final.json`, and must be traceable to it. The three source objects are kept
on disk and none was edited. Each row of the final object carries a provenance field naming the object
it came from and the rows it supersedes. All three runs used seed 0 and built both controls before the
real case.

Supersession rule, as applied. The re-registered run governs M9, M10, M11, M19, M20, M22, M23 and M25 in
full and replaces the primary run's single M29 row with M29a and M29b. The second application governs
M30, M31, M32 and M33. Everything else is the primary run unchanged. Where the governing adjudication
contradicts a source object the adjudication governs and the override is written into the row's
provenance; this happens once, at M31. Provenance counts in the merged object: 24 rows from the primary
run, 10 from the re-registered run, 4 from the second application.

Inputs, with sha256 as recorded by the primary run. Primary workbook
`UK16-arrears-without-possessions/data/raw/mlar-statistics-detailed-long-run.xlsx`,
`b0afc4d91697632cb05ebf8458e303d828dc5214679cf7c5358270de036e7a6d`. Second series
`data/raw/moa-open-data.csv`, `67b8ac6b677928f8a73d90a5a3bfee77c7e0a4bd707add7833bd7533ce1540ee`.
Procedure module `code/meas/meascore.py`,
`ca6a5228e301e173ecabf4558322290f9799b2bf557c42b980b67b8db3be4013`.

The procedure module's sha256 moved from
`690099dee935b430d4c62e87556d61a04d2b142515d788412ce6f30c61d8235e` because `level_shift()` was repaired,
and its executable line count moved from 661 to 690 for the same reason. Both are recorded at M26.
Neither is a claim. M26's certified property is that the hash is identical before and after every run,
which it is, and that a grep of the executable lines for series-specific tokens returns zero matches,
which it does. The second application neither imported nor called nor edited the module, and its hash is
unchanged across that run too.

## 1. The governing tally, 38 entries

CF is the CONTROL-FALSE verdict, required OVERTURNED. CT is the CONTROL-TRUE verdict, required SURVIVES.
Reportable is null wherever the attack is inadmissible. The From column names the object each row came
from: P is the primary run, R the re-registered run, S the second application.

| attack | claim | CF | CT | admissible | real | reportable | from |
|---|---|---|---|---|---|---|---|
| M1 | C1: the published series asserts rho_full 5.6965 over 2009 to 2025 | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | P |
| M2 | C2: the eight adjudicating cells are individually large | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | P |
| M3 | C3: each label-stable segment asserts less than half the straddling contrast | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | P |
| M4 | C4 restated: the tiling check is a live run-void detector | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED | P |
| M5 | C5: the Notes sheet dates the reclassification to 2016Q1 | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED | P |
| M6 | C6: nine dated reporting-instruction statements, two material | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | P |
| M7 | C7: a second documented change sits inside the terminal endpoint year | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | P |
| M8 | C8: a material differential level shift at the documented date | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED | P |
| M9 | C9 restated: the integrity branch could have detected the shift it reads against | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED | R |
| M10 | C10: 13.7 per cent of the regulated arrears denominator arrives in the move quarter | OVERTURNED | WEAKENED | no | WEAKENED | null | R |
| M11 | C11: the excised bridge is undecided, interval spanning 1.00 | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | R |
| M12 | C12: the width floor fails, SE 0.7860 against 0.20 | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | P |
| M13 | C13: the failure is not a small-numbers problem | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | P |
| M14 | C14: the failure is entirely dispersion, phi 280.05 against an allowance of 18.13 | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | P |
| M15 | C15: the dispersion is not a pandemic artefact | OVERTURNED | SURVIVES | yes | WEAKENED | WEAKENED | P |
| M16 | C16: no registered variant rescues the comparison | OVERTURNED | SURVIVES | yes | WEAKENED | WEAKENED | P |
| M17 | C17: the verdict is UNDERPOWERED at step 1 under both dispersion specifications | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | P |
| M18 | C18: the procedure returns COLLAPSES when the contrast is false by construction | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | P |
| M19 | C19 restated: the procedure returns SURVIVES when the contrast is true by construction | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | R |
| M20 | C20: the power floor overrides a favourable truth at two different floors | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | R |
| M21 | C21: a documented perimeter move alone manufactures a headline of the size predicted | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED | P |
| M22 | C22 narrowed: the interval on rho_stable does not separate 1.50 from 2.20 | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | R |
| M23 | C23: withdrawal as a measurement artefact is not licensed | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | R |
| M24 | C24 restated: the conjunction of C17, C22 and C23 entails the quoted sentence | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED | P |
| M25 | C25: the undocumented break scan | not run | not run | DROPPED | null | null | R |
| M26 | C26 restated: one module, no series-specific branch, five states reachable | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | P |
| M27 | C27 restated: the screening statistic agrees with the realised width-floor outcome | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | P |
| M28 | C28 second clause: the two segmentation rules produce different verdicts | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED | P |
| M29a | C29 event-floor limb | not run | not run | DROPPED | null | null | R |
| M29b | C29 denominator limb: the width floor is the binding constraint | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | R |
| M30 | C30: the CBI series admits the same estimand | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED | S |
| M31 | C31: the publisher's documentation dates the contaminating moves to a quarter | OVERTURNED | WEAKENED | no | OVERTURNED | null | S |
| M32 | C32 restated: controls pass, run not void, procedure completes, verdict deterministic | OVERTURNED | SURVIVES | yes | VOID | VOID | S |
| M33 | C33: at least one series exercises a terminal state MLAR does not | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED | S |
| M34 | C34: overdispersion far above Poisson as a rule, not as an exception | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED | P |
| M35 | C35: MLAR's dispersion is not an outlier within the panel | OVERTURNED | SURVIVES | yes | WEAKENED | WEAKENED | P |
| M36 | C36: R2-A3 was recorded admissible while its two-sided control had failed | OVERTURNED | SURVIVES | yes | OVERTURNED | OVERTURNED | P |
| M37 | C37: a positive control can be registered with the confound running the wrong way | OVERTURNED | SURVIVES | yes | SURVIVES | SURVIVES | P |

Totals recomputed from the merged rows: 38 entries, 34 admissible, 19 SURVIVES, 3 WEAKENED, 11
OVERTURNED, 1 VOID; 2 inadmissible, M10 and M31; 2 dropped, M25 and M29a. This reproduces the governing
tally exactly. Round 3 was 28 admissible and 9 inadmissible.

Two rows carry an entry the source object does not. M31 is recorded INADMISSIBLE here although the
second application records admissible true: the registered CONTROL-TRUE returned WEAKENED and the
substituted CONTROL-TRUE-FULL is an unamended control substitution, which section 1 of the register does
not permit. M32 carries the section 6 coupling as recorded on M30 rather than on M31, since M31
certifies nothing; the disposition is identical either way.

## 2. Run A, the primary run

`code/meas/run_measurement.py`, controls before the real case in every attack. Repaired 2026-08-02 in
two passes, `repair_2026_08_02.py` moving 3464 figures and `repair_2026_08_02b.py` moving 4 fields and
no number.

### 2.1 Adjudicated values taken unchanged from the restriction test

Source `attacks/v2r3_restriction.json`, carried across without recomputation: C1 rho_full 5.696531; C3
rho_pre 1.687458 and rho_post 1.684499; C4 tiling residual 0.0; C11 rho_bridge 2.004041; C14 phi
280.05281 and 292.76921; C17 verdict UNDERPOWERED.

C2, the eight adjudicating cells, possessions P against arrears denominator A. Regulated: 2009 36978.0
and 217796.5; 2015 7077.0 and 125754.0; 2018 4620.0 and 137601.0; 2025 4940.0 and 135745.75.
Non-regulated: 2009 15985.0 and 170320.0; 2015 4050.0 and 77150.75; 2018 2973.0 and 47367.5; 2025 4478.0
and 39076.75.

C12, the width floor: threshold SE 0.2, threshold interval ratio 2.2, k 1.230769, sum of inverse P over
the eight cells 0.001456372, phi times that sum 0.40786, allowed by register 0.026406, SE 0.786018,
interval ratio 21.78437, MDE80 9.046915, MDE80 implied by the floor 1.7514, maximum phi the floor allows
at these counts 18.132, passes false.

C15, sub-window phi: pre 2009 to 2015 152.7853; post 2018 to T 206.931; post 2018 to T excluding 2020
and 2021 60.8009.

Step 0 records the generalised module against these values, identical on 10 of 10 quantities: rho_pre
1.687458, rho_post 1.684499, rho_bridge 2.004041, rho_full 5.696531, rho_stable 3.617469,
se_ln_rho_stable 0.786018, MDE80 9.046915, k 1.230769, phi_segment_dummy 280.05281, verdict
UNDERPOWERED.

The C10 perimeter jump is descriptive arithmetic with no admissible attack behind it. Quarter 2016Q2,
regulated A at break 148688.0 against a previous four-quarter mean of 128273.5, change +20414.5;
non-regulated A at break 62108.0 against 71856.75, change -9748.75; implied share of the regulated
arrears denominator 0.13730. C10 is DROPPED AS UNTESTABLE; see section 5.

### 2.2 Primary-series procedure output

Label primary, stock convention mean4Q with alternative Q4, phi specification segment_dummy. Ladder:
survives lower bound 2.2, collapses lower bound 1.5, segment floor 1.2. Floors: event 25, denominator
500, width SE 0.2, width ratio 2.2.

Segmentation, status segmented: base year 2009, pre end 2015, post base 2018, terminal year 2025, first
documented change 2016Q1, last documented change 2016Q3, buffer 6 quarters, pre-end fallback 2013,
post-base alternative 2019, endpoint years excluded 2016, 2017, 2020 and 2021, complete years 2009 to
2025. Phi used 280.05281 under segment_dummy (n 120, df 108); the literal specification gives 292.76921
(n 120, df 110).

Level shifts. Two difference standard errors are printed for every level shift. The registered one is
`sqrt(se_R^2 + se_N^2)`, which section 2.3 of the register fixes and which is therefore the primary
quantity; the HAC differenced one is the Newey-West error of the differenced regression, which earlier
runs reported under the primary name. The books' residuals correlate at about 0.92, which is why the two
differ by a factor of two to five.

| target | breaks used | difference | se registered | 95 per cent interval, registered | fires | se HAC | fires (HAC) |
|---|---|---|---|---|---|---|---|
| 2016Q1 | 2014Q2, 2016Q1, 2016Q2, 2020Q1 | -0.4296 | 0.241 | [-0.9112, 0.05201] | false | 0.04404 | true |
| 2016Q2 | 2014Q2, 2016Q2, 2020Q1 | -0.47333 | 0.36555 | [-1.20361, 0.25694] | false | 0.13446 | true |
| 2016Q3 | 2014Q2, 2016Q2, 2016Q3, 2020Q1 | -0.26907 | 0.20255 | [-0.67384, 0.1357] | false | 0.06301 | false |

Residual correlation 0.91812, 0.91334 and 0.91516, correction not applied in any of the three, 69
quarters in all three.

Integrity tests, on the same two errors. At 2014Q2 the difference is -0.24449, registered se 0.49403,
registered interval [-1.23143, 0.74244], fires false; the HAC differenced se is 0.12915. At 2015Q2 the
difference is -0.27698, registered se 0.42627, registered interval [-1.12856, 0.5746], fires false; the
HAC differenced se is 0.13109. The integrity branch fires false and the primary variant is V1. Under the
registered error neither interval excludes zero, whereas under the differenced-regression one the 2015Q2
interval did.

Undocumented break scan: 45 candidates, maximum absolute difference at 2021Q3, difference 0.45407,
registered se 0.34253, fires false; on the registered error the scan fires in 0 of 45 candidate
quarters. The same maximum carries a differenced-regression se of 0.10563 on which it fires, and on that
error 11 quarters fire. Both counts are recorded and no claim rests on either. C25 is dropped and the
register forbids the manuscript the 2015Q4 break.

| variant | pre / bridge / post | conv | rho_pre | rho_bridge | rho_post | rho_full | rho_stable | SE | LB | ratio | MDE80 | k | band |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V1 primary | 2009-2015 / 2015-2018 / 2018-2025 | mean4Q | 1.687458 | 2.004041 | 1.684499 | 5.696531 | 3.617469 | 0.786018 | 0.77506 | 21.78437 | 9.046915 | 1.230769 | COLLAPSES |
| V2 | 2009-2013 / 2013-2018 / 2018-2025 | mean4Q | 1.31906 | 2.56374 | 1.684499 | 5.696531 | 3.19406 | 0.85269 | 0.60051 | 28.29064 | 10.90507 | 1.454550 | COLLAPSES |
| V3 | 2009-2015 / 2015-2019 / 2019-2025 | mean4Q | 1.687458 | 2.18135 | 1.54758 | 5.696531 | 3.59622 | 0.82726 | 0.71067 | 25.60693 | 10.15519 | 1.333330 | COLLAPSES |
| V4 | 2009-2015 / 2015-2018 / 2018-2025 | Q4 | 1.58578 | 2.02066 | 1.69383 | 5.42757 | 3.37394 | 0.786018 | 0.72288 | 21.78437 | 9.046915 | 1.230769 | COLLAPSES |

All four record status computed, informative false, a tiling identity log residual of 0.0, and a single
failing floor, the width floor. Realised maximum phi and H: V1 18.13153 and 0.06474, V2 15.40711 and
0.05502, V3 16.36872 and 0.05845, V4 18.13153 and 0.06474.

Decision: verdict UNDERPOWERED at step 1, primary variant V1, sole failing floor the width floor at SE
0.7860 against 0.2, no downgrades applied. Reclassification finding: label
NONE_OF_THE_THREE_REGISTERED_LABELS, condition i false, condition ii true, condition iii false.

Transferred controls through the primary configuration, all four passing their requirement. SYN-A
required and returned COLLAPSES, rho_stable 1.06228, SE 0.08594, no failing floor. SYN-B required and
returned SURVIVES, rho_stable 3.02779, LB 2.52561, SE 0.09253, no failing floor. SYN-C1 required and
returned UNDERPOWERED, SE 0.27580, width floor failing. SYN-C2 required and returned UNDERPOWERED, SE
0.41697, with the event, denominator and width floors all failing.

### 2.3 The screening panel

246 rows were assembled, 245 are computed and 1 is not, and every count is over the 245 computed.
`H_screen_at_phi_min_grid` is below 1 in 245 of 245 computed series, the share over computed series is
1.0, and every computed row records a predicted width-floor failure. Of the 245, 222 cannot pass the
width floor at any dispersion. The withdrawn share 0.9959 was a computed numerator over an uncomputed
denominator and is gone.

Two statistics, never interchangeable. `H_screen_at_phi_screen` is the panel column;
`H_screen_at_phi_min_grid` is the headroom at the most favourable defensible dispersion and is the field
M35 ranks on. For the regulated book they are 0.041911 and 0.293119.

Composition by publisher and grain, with computed rows and event-floor passes: Ministry of Justice court
210 rows, 209 computed, 114 passing; Ministry of Justice national 4, 4, 4; Consejo General del Poder
Judicial TSJ 19, 19, 17; Consejo General del Poder Judicial national 2, 2, 2; Central Bank of Ireland
format 4, 4, 2; Central Bank of Ireland national 4, 4, 3; FCA and Bank of England national 2, 2, 2;
Instituto Nacional de Estadistica national 1, 1, 1. Across all computed rows the event floor passes in
145 and fails in 100.

The single non-computed row is EW mortgage repossessions, Mayors and City of London Court, status "fewer
than two complete calendar years", named in `series_not_computed` and excluded from every denominator.

Screening statistic on the two primary books: regulated `phi_screen` 580.40188, `H_screen_at_phi_screen`
0.041911, predicted width floor fail, event floor pass, minimum endpoint year total 4940.0;
non-regulated 212.77442, 0.104149, fail, pass, 4478.0. M27's agreement table over these two rows records
zero disagreements and a comparability gap of 6.489 per cent.

Panel dispersion at M34: `phi_min_grid` median 1.59591, q1 1.23592, q3 2.51042; `phi_max_grid` median
28.52714. M35 ranks the regulated book 6 of 13 in the national subset on `H_screen_at_phi_min_grid`
0.293119, panel median 0.34786, Tukey fence [-0.499184, 0.943765], panel extremum false, outside fence
false.

### 2.4 The thirteen deviations of run A, in one line each

D1 controls with random draws evaluated at all 21 seeds, modal verdict governs, no effect. D2 M4 control
assignment reassigned, no effect on the real verdict. D3 M6 cell population filtered to cells of at
least 25 characters carrying a reporting-instruction keyword, union count 9 as registered. D4 M8, M9 and
M25 estimation sample is the published panel from its first quarter, reproducing the adjudicated
differences exactly. D5 M25 CONTROL-TRUE planted cumulatively, both sign variants run. D6 M27
CONTROL-FALSE delivers the two disagreements in the MIRROR of the registered direction, carrying
0.435209 and 0.550265 predicting failure against realised passes; registered as amendment A2. D7 M28
CONTROL-FALSE built as a dispersed panel with a dominant undocumented break, no effect. D8 the second
application is deleted, so M27's demonstration set is the two primary books, M28 runs on the primary
panel, M32 is void and M33 is decided at cardinality 1. D9 M30's reconciliation uses the publisher's
stock-flow identity because no total row is published. D10 the 18.132 allowance is held fixed across the
real case and both controls. D11 M37's WEAKENED band placed inside 0.02 to 0.10, no effect at a measured
crossing of 1.000000. D12 M26's four controls run through the same module under two call configurations,
eight verdicts. D13 amendments A1 to A5 appended to the register for the M4, M27 and M28 substitutions
and the two code repairs.

### 2.5 The repair round of 2026-08-02 inside run A

Six mechanical defects, all repaired, none re-adjudicated. First, the level-shift standard error: the
registered `sqrt(se_R^2 + se_N^2)` is now the primary difference standard error and drives the exclusion
of zero and the firing flag, with the differenced-regression value printed beside it. Second, B3's
provenance: B3 on the real panel is printed as the registered three quarters plus every M6 union quarter
inside the span, ten distinct quarters, with its provenance string. Third, the panel denominator:
restated as 245 of 245 computed, the uncomputed series named, 0.9959 removed. Fourth, two statistics
sharing one name: they are `H_screen_at_phi_screen` and `H_screen_at_phi_min_grid` everywhere. Fifth,
control substitutions: amendments A1 to A5 appended, append-only, with M27's note corrected to the
mirror direction. Sixth, SPEC wording: the MDE factor corrected to 5.166, which is 9.046915 against the
1.7514 the floor implies.

M8's B3 set is 2014Q2, 2015Q1, 2015Q4, 2016Q1, 2016Q2, 2019Q4, 2020Q1, 2020Q2, 2024Q3 and 2025Q2. The
two B3 differences that overturn M8, -0.26491 and -0.07387, are unchanged by the repair; only the set
beside them is now named correctly.

Figures that moved: every level-shift standard error and interval and the firing flags reading them;
M9's MDS80 from 0.336268 and 0.342909 to 1.379453 and 1.112394; the scan's firing count from 11 to 0 on
the registered error; and the module's hash and line count. Figures that did not move, and were checked:
rho_full 5.696531, rho_pre 1.687458, rho_post 1.684499, rho_stable 3.617469, SE 0.786018, MDE80
9.046915, the eight cells, phi 280.05281 and 292.76921, the terminal state UNDERPOWERED at step 1 on the
width floor, M27's 0.041911 and 0.104149, and M35's 0.293119 at rank 6 of 13.

## 3. Run B, the nine re-registered attacks

`code/meas/rereg.py` and `code/meas/run_rereg.py`, both controls built and run before the real case in
all nine. Scope is the primary series only. Seven of nine are now admissible on two-sided controls,
against nought of nine in round 3; one is inadmissible for an arithmetic reason; one fired its own
registered drop condition. The screening panel M29b reads is taken unchanged from run A.

Constructions, all solved numerically and none hand listed: SYN-B-FAR at `r_fall` 6.206829615253106,
verified at a noiseless rho_stable of exactly 5.000000; SYN-B-FAR-THIN at scale 0.04710128697246249,
seed-0 SE 0.303867; SYN-C1 on SYN-NB(60) with minimum possession cell 1,039; SYN-C2 at `n_core_a0`
538.1395342873095, noiseless minimum cell exactly 10.0; SYN-A-13.7 at share 0.137000; M9's CONTROL-FALSE
at scale 0.014070306158310498 giving MDS80 0.523358; SYN-WITHHOLD at estimated dispersion 279.99033;
SYN-DENOM at arrears 460 and possessions 400.

M9, ADMISSIBLE and C9 as restated OVERTURNED. CONTROL-FALSE OVERTURNED at 21 of 21, firing on the MDS80
condition at MDS80 0.523358, inside the registered [0.45, 0.75]; CONTROL-TRUE SURVIVES at 21 of 21. Real
MDS80 1.379453 at 2014Q2 and 1.112394 at 2015Q2 against a 0.35 trigger, computed on the register's own
`sqrt(se_R^2 + se_N^2)`. The differences are -0.24524 and -0.27744 with errors 0.49231 and 0.39700. The
branch's failure to fire is a statement about its power, not about the segment.

M10, INADMISSIBLE, arithmetic rather than a bad build. CONTROL-FALSE OVERTURNED; CONTROL-TRUE WEAKENED
at 21 of 21 where SURVIVES was required. The construction is verified at 13.7 per cent to six decimal
places, so the control is built exactly as written and the condition it is read against cannot be met:
over 400 sizes from 2,000 to 600,000 accounts, the smallest size at which every share reaches 0.10 is
104,890.4 and the largest at which every share stays at or below 0.18 is 47,105.28, and the two sets are
disjoint.

M11, ADMISSIBLE and C11 SURVIVES. The bridge spans 2016Q1 to 2017Q4, eight quarters, residual degrees of
freedom 3 per book, so `phi_span` is selected deterministically. CONTROL-FALSE OVERTURNED at 21 of 21;
CONTROL-TRUE SURVIVES with coverage of 1.00 at 20 of 21 seeds, clearing the registered 18. Real
rho_bridge 2.004041, sum of inverse P 0.000941027. The governing interval is the registered-window one,
[0.689051, 5.828569] at `phi_span` 315.28811 over 2009Q1 to 2025Q4; see section 5, repair 2. It includes
1.00 and its lower bound is below 0.90, so C11 SURVIVES. The registered-dispersion interval [0.732701,
5.481336] is printed and not read. Under the register's literal name reading of the CONTROL-TRUE,
coverage is 10 of 21 and the modal verdict OVERTURNED; the truth specification governs and both readings
are recorded.

M19, ADMISSIBLE and C19 as restated SURVIVES. SYN-B-FAR-THIN returns UNDERPOWERED at 21 of 21 with only
the width floor failing, so the attack overturns; SYN-B-FAR returns SURVIVES at 21 of 21 with lower
bounds 3.997172 to 4.860641, every one clear of 2.20. Noiseless rho_stable is exactly 5.000000, a
relative difference of 0.0 per cent. On SYN-B, whose true rho_stable is 2.775, the procedure returns
SURVIVES at 15 of 21: a near-threshold power rate, not a verdict.

M20, ADMISSIBLE and C20 SURVIVES. SYN-C1's failing floors are exactly the width floor at 21 of 21 with
the event floor at 0 of 21 against a tolerance of 2; SYN-C2 shows the event floor at 21 of 21 against a
required 19, and no seed returns SURVIVES or WEAKENED. SYN-C1's SE runs 0.445916 to 0.692399.

M22, ADMISSIBLE and C22 as narrowed SURVIVES. CONTROL-FALSE bound ratios 1.45692, 1.75480, 1.39390 and
1.35020, all at or below 2.20; CONTROL-TRUE SE above 0.25 at all seeds. Real SE 0.786018, 1.594056,
0.283320 and 0.339678 under the registered dispersion, the annual-grain dispersion, the block bootstrap
and the grid minimum, giving bound ratios 21.78435, 517.33873, 3.03622 and 3.78687. Every one exceeds
2.20.

M23, ADMISSIBLE and C23 SURVIVES. CONTROL-FALSE OVERTURNED at 21 of 21 firing on the three-part
condition with the segment floor NOT firing at a minimum segment of 1.268429, which is what R4.1.2
requires; CONTROL-TRUE SURVIVES at 21 of 21 with a minimum segment contrast of 1.561143 and rho_full
5.471031. Real: condition (i) holds, the band at step 3 being COLLAPSES; condition (ii) holds at
rho_full 5.696531; condition (iii) fails at a bridge lower bound of 0.732701 under the registered
dispersion and 0.670966 under the governing one. The minimum segment contrast is 1.684499, above 1.20,
so the failure is the one the claim is about.

M25, DROPPED under its own registered drop condition. No rung of the ladder clears the scan's own
registered null 99th percentile: at planted shifts of 0.5, 1.0, 1.5, 2.0 and 3.0 log points the seed-0
firing counts are 14, 16, 16, 16 and 16 against nulls of 21.0, 28.01, 29.0, 29.0 and 29.0. The observed
count saturates at 16 while the null it must beat rises, because the planted shifts are not in the mean
model whose residuals build the null.

M29a, DROPPED AS UNTESTABLE by the ADVERSARY, not run. The width floor implies `P_min >= 25 phi k^2` and
`k >= 1` on every panel, so the event-floor constant 25 is the width floor's own necessary condition at
`phi k^2 = 1` and the cell {event floor fails, width floor passes} is structurally, not empirically,
empty.

M29b, ADMISSIBLE and C29's denominator limb SURVIVES. SYN-DENOM occupies the target cell at seed 0, the
width floor passing at SE 0.172454 and bound ratio 1.96604 while the denominator floor fails at 460
against 500; it occupies the cell at 16 of 21 seeds and the modal control verdict is OVERTURNED. Real:
the cross-tabulation {denominator fails, width passes} is 0, and the width floor is the sole failing
floor for 146 of the 246 rows read, which is 145 of the 245 computed screening series plus the one
demonstration row. The denominator floor was evaluable on only 3 rows, and that must be stated.

Deviations of run B: M9's scale found by bisection on a step function, no effect; M11's bridge window
taken as the quarters strictly between the adjudicating segments; M11's CONTROL-TRUE built to the
register's truth specification rather than to its name, decisive and both readings reported; M23's
dispersion built at an estimated 279.99033 rather than by planting NB(280) noise that cannot enter the
interval; M23's CONTROL-TRUE rho_full reconciled to the registered floor of 5.00, the register's own
three targets being mutually inconsistent; M25's second null implemented over all 45 candidates; M29b's
denominator coverage as recorded above; and M10's cell count of four rather than eight, since only two
dates are registered.

## 4. Run C, the second application

`code/meas/second_application.py`, Python 3.13.11, two consecutive runs byte identical apart from the
timestamp. `meascore.py` was neither imported nor called nor edited. The restriction procedure is not
exercised here, because the second application is not admissible, which is the finding.

The collection gap recorded as certification defect 4 is repaired. Twenty Central Bank of Ireland
documents are on disk, 186 PDF pages and 3,195,848 extractable characters, 16 of them statistical
release PDFs, and `data/processed/cbi_chronology.json` carries twenty entries of which nineteen quote
the publisher's own words against a dated quarter. Every quotation was re-verified mechanically against
the on-disk sources: 19 of 19 main quotations and 8 of 8 corroborating quotations found verbatim in the
exact file each entry names, no failures. One document, `cbi_2026q1_release.pdf`, has no text layer, so
the full-text search covers 19 of the 20.

CONDITION A, checked first: a second full application on `Entity Group` is admissible only if the
publisher's own documentation dates the completion of the non-bank reporting population phase-in to a
quarter. Four entries are classed SEGMENTATION-CRITICAL; three are dated and the fourth, the phase-in
itself, has an empty quotation and a null date, and it is the one the estimand splits on. Over the
searchable corpus: 12,982 occurrences of a non-bank token family, 3 occurrences of any phase-in token
family across the registered patterns, 1 sentence carrying both a non-bank token and a phase-in token,
and 0 sentences carrying a non-bank token, a phase-in token and a date token. CONDITION A is NOT
SATISFIED, on a reproducible search rather than on an absence of effort.

M31, run as registered, controls before the real case. CONTROL-FALSE, whose entries quote only "in
2019", returns the required OVERTURNED at a segmentation-critical pass rate of 0.0000. CONTROL-TRUE as
registered, the minimal one, returns WEAKENED at a pass rate of 1.0000 and a peripheral fail share of
0.6875. The substituted CONTROL-TRUE-FULL returns SURVIVES at 1.0000 and 0.0000. The real case returns
OVERTURNED at a permissive pass rate of 0.5000, a strict rate of 0.0000 and a peripheral fail share of
0.6875.

The registered CONTROL-TRUE returned WEAKENED and the substitution was not amended into the register, so
M31 is INADMISSIBLE and certifies nothing. Its real reading, recorded and not reportable, is that two
segmentation-critical entries fail the quoted-token check even under the permissive family, the phase-in
on an empty quotation and the bank to non-bank transfer entry at 2014Q2, whose quoted sentence carries
no date token at all. Nothing downstream changes: the second application is deleted on CONDITION A and
on M30.

M30 step 2 as amended by A7, controls before the real case. The registered step 2 was vacuous because
the file publishes no total row, so A7 replaced it with two residuals over the five published
Repossessions rows, `R1(t) = end(t) - begin(t) - repossessed(t) - surrendered(t) + disposed(t)` and
`R2(t) = begin(t) - end(t-1)`, at tolerance `max(5, 0.005 x (begin + repossessed + surrendered))`.
CONTROL-FALSE, a hidden third book, returns the required OVERTURNED at R1 0.075000, R2 0.000000 and an
undocumented rate of 0.107143. CONTROL-TRUE, a synthetic panel closing exactly, returns the required
SURVIVES at 0.000000 throughout. The real case returns OVERTURNED at R1 0.236559, R2 0.125000 and an
undocumented R1 rate of 0.161905.

Three registered conditions fire on the real file. R1 fails on 0.161905 of the 105 cell-dates the
publisher's documentation does not cover, against a 0.05 trigger, 17 of 105. R2 fails on 0.055556 of
undocumented cell-dates, 8 of 144. D1's positive share is 0.224299 over 107 non-zero residuals, outside
[0.35, 0.65], and mean absolute R1 is 9.290323 against a tolerance of 5.0. The other discriminators do
not rescue it: D2's slope interval includes zero; D3 explains 0 of the 44 failing R1 cells by the
opening-stock restatement; D4 shows revision concentrating on documented quarters exactly as A7
predicted, with the undocumented residue still clearing the trigger on its own. Under the old
relative-only rule the R1 failing rate is 79 of 186, reproducing the previous round exactly; under A7 it
is 44 of 186, so the overturn is not an artefact of an impossible tolerance.

M32 and M33 are recorded by the section 6 coupling and not computed. M32 is VOID: no Irish panel is
formed, so there is no Irish code path on which the four controls, the tiling residual or determinism
could be evaluated. M33 is OVERTURNED at cardinality 1: the real demonstration set contains one series
returning one terminal state, UNDERPOWERED. The coupling is recorded on M30, which is admissible and
OVERTURNED; the second application records the trigger as M31, and M31 is inadmissible, so the
adjudication reads the coupling on M30. The disposition is identical either way.

Deviations of run C: M31's CONTROL-TRUE substitution as above; M30's CONTROL-FALSE transposed onto the
A7 identity at the registered 10 per cent magnitude, its margin thin at 0.075000 against 0.05 and not
retuned after the result was seen; M30's steps 1, 3 and 4 not run under A8.4; and the CONDITION A search
covering 19 of 20 on-disk documents.

## 5. The five repairs the adjudication listed as due regardless

1. C26's line count restated from 661 to 690. The results objects already carried 690 at M26, so no
   field moved; the restatement is due in prose. The sentence the manuscript must now use is "zero
   matches across 690 executable lines". 661 still stands in `attacks/CERTIFICATION-MEASUREMENT.md`, the
   superseded round-3 record kept deliberately, and in this file above as a record of the move.

2. M11's `phi_span` recomputed on the registered window. The code took the panel's whole common span,
   2009Q1 to 2026Q1, 69 quarters; the register fixes 2009Q1 to 2025Q4, 68. Both were rebuilt
   independently from the published workbook and both reproduce exactly: the printed window gives
   `phi_span` 331.1928, SE 0.558266 and interval [0.670966, 5.985667]; the registered window gives
   315.28811, SE 0.544697 and interval [0.689051, 5.828569], which the certification quotes as [0.6891,
   5.8286]. The final object carries the registered one and keeps the printed one beside it marked
   WITHDRAWN. Both controls already ran on 68 quarters, so the defect was confined to the real limb, and
   the verdict is unchanged. Recorded and not repaired: `m23_case()` builds its `phi_span` limb by the
   identical construction and carries the same 69-quarter window, and C23 is certified quoting 0.670966
   from it; on the registered window it would be 0.689051 and condition (iii) still fails, so M23
   SURVIVES either way. The repair list names M11 only and the RECORD KEEPER does not adjudicate.

3. Two items struck from the register's A8.4 MAY list, appended and not overwritten. First, "a bank to
   non-bank reclassification is dated by the publisher to 2014Q2": the entry's quoted sentence is "The
   developments in arrears over the quarter include some reclassification adjustments relating to
   non-bank lenders, but this does not impact overall trends", which carries no ISO quarter, no
   Q-plus-year, no bare year, no month name, no quarter word and in fact no digit at all. The quarter
   comes from the release's own reporting period, which is the date laundering M31 exists to catch.
   Restated to: the publisher's words name a reclassification affecting non-bank lenders in the release
   whose reporting period is 2014Q2, and the quarter is the release's reporting period rather than the
   quoted sentence. Second, "five documents and 53 statistical releases searched": what is on disk is 20
   documents, 186 PDF pages, 16 release PDFs and one document with no extractable text layer, so the
   search covers 19 of 20. The 53-release figure is the collector's claim and is not reproducible from
   this workspace. The rest of the MAY list and the whole MAY NOT list are untouched.

4. C10 dropped as UNTESTABLE by the ADVERSARY, in the same terms M29a was dropped. Its WEAKENED band is
   unreachable by construction: a transfer landing in one quarter enters the four-quarter-mean
   convention divided by four, and the two size sets are disjoint at 104,890.4 and 47,105.28. The tally
   does not move, because the drop is of the claim and not of the attack row: M10 stays INADMISSIBLE,
   and M25 and M29a remain the two dropped entries. The workbook figures +20,414.5 and -9,748.75 may be
   quoted only as arithmetic with no attack behind them.

5. M25's mandatory statement, registered in advance and now printed. The scan's detection floor lies
   above the break it selected: the smallest planted shift the ladder tests, 0.5 log points, already
   exceeds the observed maximum absolute difference of 0.41044, so the 2015Q4 break may not be used at
   M28 or anywhere else.

## 6. What the record forbids, and what would move the ladder

The withdrawal target list is in the certification repair round and is reproduced in the final object.
In short: the original C9 and its 0.336268 and 0.342909; C10 as a tested quantity; the 2015Q4 break in
every form and C25's firing counts of 9 of 45 and 11 of 45; the event-floor limb as an empirical result;
the superseded round-3 bridge interval [1.7276, 2.3248] and "the bridge is decided"; "all three
reclassification conditions fire"; 15 of 21 and 16 of 21 read as reliability failures rather than as
near-threshold power; the line count 661; the two struck A8.4 MAY items; M11's printed 331.1928,
0.558266 and [0.670966, 5.985667]; and "246 series" unqualified.

Reachability, recorded for the next agent. The Journal of Official Statistics is reachable in one more
round only by a second real application, and CONDITION B in the register states what would unlock it: a
publisher statement dating the non-bank phase-in completion to a quarter, plus the B1 to B5 gates.
Absent that statement no further attack work moves the ladder, because the deficiency is a missing real
series and not a missing test.
