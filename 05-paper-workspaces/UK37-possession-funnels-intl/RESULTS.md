# UK-37 RESULTS - when can a contrast in a published administrative table be read? (measurement rebuild, round 4)

All numbers below are computed by the modules in `code/meas/` on the open FCA and
Bank of England Mortgage Lenders and Administrators Return, detailed long run
tables workbook, sheet 1.7, quarterly 2007Q1 to 2026Q1, of which 2009 to 2025 is
used. The file on disk has sha256
`b0afc4d91697632cb05ebf8458e303d828dc5214679cf7c5358270de036e7a6d`. The screening
panel is assembled from published possession and foreclosure count series from
five publishers, and the second application corpus is the Central Bank of
Ireland's own documents and data tables in `data/raw/cbi-docs/`. SEED=0
throughout, one shared virtual environment, no package installation, every figure
computed rather than illustrated.

This file was rebuilt on 2026-08-02 for the MEASUREMENT paper. It replaces the
round-2 within-country finance results file completely. Nothing from that file
survives here as a finding, an illustration, a motivating example or a weakened
version of itself; the record of what was struck is in `SPEC-MEASUREMENT.md`
section 7 and in the certifications under `attacks/`.

Scripts, run in order: `code/meas/run_measurement.py` (the primary run, attacks
M1 to M37 on the primary series, output `results/measurement.json`),
`code/meas/second_application.py` (the second full application, M30 to M33,
output `results/measurement_second.json`), `code/meas/run_rereg.py` (round 4's
re-registration of nine attacks with M29 split, output
`results/measurement_reregistered.json`), `code/meas/repair_2026_08_02.py` and
`repair_2026_08_02b.py` (the six recorded defect repairs and the finishing pass),
`code/13_withdrawal_sweep.py` (the repository-wide withdrawal sweep, output
`results/withdrawal_sweep_measurement.json`),
`code/14m_methods_code_check_measurement.py` (the Methods-versus-code map, output
`results/methods_code_map_measurement.json`) and
`code/9v_visual_abstract_measurement.py` (the figure and its PDF twin).

AUTHORITY RULE. The governing adjudication is
`attacks/CERTIFICATION-REPAIR-ROUND.md`, adjudicated 2026-08-02 under adversarial
protocol v2 round 4 by an agent that wrote none of the spec, the registers, the
fixes or the analyses. It supersedes `attacks/CERTIFICATION-MEASUREMENT.md`,
which stays on disk as the round-3 record. The single authoritative results
object is `results/measurement_final.json`, assembled by the RECORD KEEPER from
the three run objects above under the supersession rule the object itself
records: the re-registered run governs M9, M10, M11, M19, M20, M22, M23 and M25
and replaces the single M29 row with M29a and M29b; the second application
governs M30 to M33 except M31's admissibility, which the adjudication overrides;
everything else is the primary run unchanged. No source object was deleted or
edited. Every sentence below traces to a certified claim in the adjudication or
to that object.

Scripts `01` to `12` and the directories `code/v2/`, `code/v2r2/` and `code/v2r3/`
are the withdrawn arms' pipeline. They are retained unaltered as the audit trail
and nothing in this file is computed by them, with one exception named in the
text: the panel loader `code/v2r2/r2common.py mlar_panel()`, which is reused
because it is the loader the earlier adjudicated work used.

---

## What the adversarial chain settled

publishable against the Journal of Official Statistics ladder in
`SPEC-MEASUREMENT.md`: False. Target restated to the Statistical Journal of the
IAOS, with Data and Policy as the fallback registered in advance at SPEC risk 2.

Tally after the M29 split: 38 entries, of which 34 admissible.

| outcome | n | attacks |
|---|---|---|
| SURVIVES | 19 | M1, M2, M3, M6, M7, M11, M12, M13, M14, M17, M18, M19, M20, M22, M23, M26, M27, M29b, M37 |
| WEAKENED | 3 | M15, M16, M35 |
| OVERTURNED | 11 | M4, M5, M8, M9, M21, M24, M28, M30, M33, M34, M36 |
| VOID | 1 | M32 |
| inadmissible | 2 | M10, M31 |
| dropped | 2 | M25, M29a |

Round 3 was 28 admissible and 9 inadmissible. The ladder walked down one rung
because two things failed together, exactly as SPEC risk 2 registered in advance:
the second full application and the panel headline. The paper that remains is a
single-series measurement note in three parts, the diagnosis, the procedure as an
artefact, and the transportable screening primitive.

## The estimand named before the attack

For book b in {regulated, non-regulated} and years Y0 and Y1, with P the
possession flow in the calendar year and A the arrears stock:

    I(b, Y)   = P(b, Y) / A(b, Y)
    C(b)      = I(b, Y0) / I(b, Y1)
    rho       = C(regulated) / C(non-regulated)

Item 29 is new possessions in the quarter, a flow, summed over the four quarters
of the calendar year. Item 5 is accounts in arrears of at least 1.5 per cent of
balance, a stock, taken as the mean of the four quarter-end values. Section A of
sheet 1.7 is the regulated book and section B the non-regulated one. These are
computed by `code/meas/meascore.py rho_of()` inside `variant()`.

The paper claims no value for rho. Its estimand is the restriction procedure
itself, `code/meas/meascore.py run_procedure()`, a verdict function returning
exactly one of SURVIVES, WEAKENED, COLLAPSES, UNDERPOWERED and UNDECIDABLE
together with the segment statistics, the excised bridge, the dispersion
estimate, the three floors and the reason for the verdict. The procedure is
documentation-first: windows are fixed by the publisher's own dated changes and
by nothing else, at `segment()`. Three power floors are evaluated before any
interpretation, in `variant()`: an event floor of 25 on every adjudicating
numerator cell, a denominator floor of 500 on every adjudicating denominator
cell, and a width floor requiring the standard error of the log stable contrast
to be at or below 0.20 and, when that passes, the governing interval's
upper-to-lower bound ratio to be at or below 2.20.

## Finding 1 (the diagnosis) - the published contrast cannot be read, and what binds is dispersion

A published FCA and Bank of England table, MLAR sheet 1.7, asserts a regulated
against non-regulated compression contrast of 5.6965 on possessions per arrears
case over 2009 to 2025 (M1, SURVIVES; 5.696531 at full precision, both forms
certified). The eight adjudicating cells each carry thousands of possessions (M2,
SURVIVES). Each label-stable segment asserts far less than the straddling
contrast, at 1.687458 before the documented change and 1.684499 after it (M3,
SURVIVES).

The width floor fails: the standard error of the log stable contrast is 0.786018
against a threshold of 0.20 (M12, SURVIVES). The failure is not a small-numbers
problem: the counts alone would give a standard error of 0.0470, the sum of
inverse possession counts over the eight cells being 0.001456372 (M13, SURVIVES).
The binding constraint is dispersion rather than thin counts, at 280.05 against
an allowance of 18.13 (M14, SURVIVES; 280.05281 at full precision under the
primary specification, 292.76921 under the register's literal one, allowance
recorded as 18.132).

Two robustness statements attach, both certified as WEAKENED and both to be
written that way. The dispersion is not only a pandemic artefact, at 152.79 in
the pre segment, but the excess is materially sensitive to trend specification
(M15, WEAKENED). No cell of the variant space rescues the comparison, but the
smallest standard error over the 2,754 cells enumerated is 0.3397 (M16,
WEAKENED); the four hand-listed variants may not be described as that space.

## Finding 2 - the windows come from the publisher's own documentation

The publisher's own note rows carry at least nine dated reporting instructions,
of which two land on sheet 1.7 or inside an endpoint year of the headline
comparison (M6, SURVIVES). A second documented reporting change sits inside the
terminal endpoint year, at 2025Q2 (M7, SURVIVES).

The excised bridge is undecided: the bridge contrast is 2.004041 with a governing
95 per cent interval of [0.6891, 5.8286] that includes 1.00 and a lower bound
below 0.90, at a dispersion selected by a rule fixed before any interval was
inspected, namely 3 residual degrees of freedom per book over the eight bridge
quarters, so the whole-span dispersion governs (M11, SURVIVES). The registered
window interval is the one to quote; the printed one is on the withdrawal target
list, and the code defect that produced it is recorded at repair 2 of
`results/measurement_final.json` and unrepaired in `code/meas/rereg.py m11()`.

MANDATORY STATEMENT, registered in advance at M25 and now due. The undocumented
break scan's detection floor lies above the break it selected: the smallest
planted shift the ladder tests, 0.5 log points, exceeds the observed maximum
absolute difference of 0.41044, so the break the scan selected may not be used at
M28 or anywhere else, and it is not used. Every window used here is fixed by the
publisher's documentation alone.

## Finding 3 - the verdict, and the two readings neither of which is licensed

A documentation-first restriction procedure returns UNDERPOWERED at step 1, on
the width floor, under both dispersion specifications (M17, SURVIVES).

The governing interval on the stable contrast has an upper-to-lower bound ratio
above 2.20 under every dispersion choice the register enumerates, at 21.78435,
517.33873, 3.03622 and 3.78687, so it cannot separate the ladder's thresholds of
1.50 and 2.20 (M22, SURVIVES). Reporting a restricted headline is therefore not
licensed.

Withdrawing the contrast as a measurement artefact is not licensed either: of the
three registered reclassification conditions the first two hold and the third
fails, at a bridge lower bound of 0.732701 under the registered dispersion and
0.670966 under the governing one, with the segment floor cleared at 1.684499 so
the failure is the one the claim is about (M23, SURVIVES). The figure 0.670966 is
certified here as an M23 figure and must never be attributed to M11.

No conclusion about conduct regulation follows from any of this, in either
direction.

## Finding 4 - the procedure as an artefact, with certified capability

The procedure is one module with no series-specific branch: zero matches across
690 executable lines, a sha256 identical before and after every run, all five
terminal states reachable, and eight of eight controls passing (M26, SURVIVES,
restated from the round-3 figure when `level_shift()` was repaired).

It returns COLLAPSES on a panel whose contrast is false by construction (M18,
SURVIVES). On a panel whose true stable contrast is 5.000000, at least twice the
SURVIVES threshold, and whose cells are fat enough that the width floor passes at
every seed, it returns SURVIVES at 21 of 21 seeds, with lower bounds from
3.997172 to 4.860641 (M19, SURVIVES). The near-threshold detection rate of 15 of
21 at a true stable contrast of 2.775 is a power statement about the synthetic
panel, not a verdict, and may only be written as such.

The power floor overrides a favourable truth at two different floors: the
width-floor control fails exactly the width floor at 21 of 21 seeds with the
event floor never firing, and the event-floor control fails the event floor at 21
of 21 (M20, SURVIVES). A positive control can be registered with the confound
running in the wrong direction and still pass, at a measured crossing of 1.000000
(M37, SURVIVES).

METHODS STATEMENT, not a finding (M29a, DROPPED AS UNTESTABLE, arithmetic
verified by the adjudicator). The procedure's three floors are not independent:
the width floor implies that the minimum cell count is at least 25 times the
dispersion times k squared, and k is at least 1 on every panel, so the event
floor is redundant against the width floor whenever the product of dispersion and
k squared is at least 1, and the cell in which the event floor fails while the
width floor passes is structurally, not empirically, empty. This must sit in
Methods, must be labelled structurally empty, and may never be written as a
finding or carry a count.

## Finding 5 - the transportable primitive, reportable only as a count

The screening statistic, `H_screen_at_phi_screen`, is computed from a published
quarterly count series alone by a function whose signature accepts no
segmentation, documentation or second-book argument. It agrees with the realised
width-floor outcome on both books of the demonstration panel, returning 0.041911
and 0.104149, and differs by 6.49 per cent across the registered comparability
pair (M27, SURVIVES). The statistic must be named in full; the bare name is
withdrawn.

The screening primitive is reportable only as a count: 245 of 245 computed
published series fail the width floor, with 222 of them unable to pass at any
dispersion, the complement being the 23 with the arithmetic capacity to pass
(the certification's part three, on the M34 panel). M34 as a dispersion claim is
OVERTURNED and may not be written; only the count form survives.

Within the thirteen national-grain series of the panel the primary regulated
book's dispersion headroom at the most favourable defensible specification is
0.293119, ranking 6 of 13 and sitting inside the panel's Tukey fence of
[-0.499184, 0.943765], so it is not an outlier of that subset; but its rank moves
by more than two positions when the Central Bank of Ireland series are removed,
so this is reported as weakened (M35, WEAKENED).

The width floor and not the denominator floor is the binding constraint: the cell
in which the denominator floor fails while the width floor passes is empty on
evidence, and the width floor is the sole failing floor for 146 of the 246 rows
read (M29b, SURVIVES). MANDATORY COMPANION SENTENCE: the denominator floor was
evaluable on only 3 rows. The 246 rows are the 245 computed screening series plus
one demonstration row and must be described that way.

## Finding 6 - the second full application was attempted and is deleted, on evidence

The second full application was attempted and is deleted on the documentation
branch of the specification, on evidence rather than on a collection gap: 20
documents and 186 PDF pages on disk, quotations reverified at 19 of 19 and 8 of
8.

On this series the segmentation dimension that can be documented, the arrears
duration buckets, is not the dimension the estimand splits on, and the dimension
the estimand splits on is the one the publisher never dates: zero sentences carry
all three tokens. This rests on CONDITION A, a registered admissibility
condition, and NOT on an admissible attack. M31 is inadmissible and certifies
nothing, so the sentence may never be attributed to M31.

The Central Bank of Ireland file does not admit the estimand on its own published
rows: the reconciliation identity fails at 0.161905 of reporting dates the
publisher's documentation does not cover on the first residual and 0.055556 on
the second, both above the registered 5 per cent trigger, and the failing
residuals are systematically signed at a positive share of 0.224299 with a mean
absolute residual of 9.290323 against a tolerance of 5.0 (M30 step 2, OVERTURNED).

## Finding 7 - the negative results, reported in the body

The integrity branch cannot detect the shift it reads against at the registered
pre-segment dates: the minimum detectable shift at 80 per cent power is 1.379453
at 2014Q2 and 1.112394 at 2015Q2 against a 0.35 trigger, so its failure to fire
is uninformative about the pre segment (M9, OVERTURNED). The original form of
that claim is now actively false and is on the withdrawal target list.

The demonstration set is one real series returning one terminal state (M33,
OVERTURNED at cardinality 1). This is a limitation the paper must state, not a
result, and no sentence may imply the demonstration set contains more than one
real series.

## The repairs the adjudication ordered, and their status

| repair | item | status |
|---|---|---|
| 1 | M26's executable line count restated to 690 | applied in prose; the results objects already carried 690 |
| 2 | M11's whole-span dispersion recomputed on the registered 68-quarter window | recorded and independently verified; the code line is NOT repaired, so the repository cannot regenerate the quoted interval |
| 3 | two unsupported items struck from the register's A8.4 MAY list | applied as an APPENDED STRIKE, append-only, original text not overwritten |
| 4 | C10 dropped as untestable, in the same terms M29a was dropped | applied; no tally effect |
| 5 | M25's mandatory statement printed | applied, above |

## Provenance, caveats and known limits

- The panel is not re-derived here. It is assembled by the loader the earlier
  adjudicated work used, `code/v2r2/r2common.py mlar_panel()`, and wrapped for the
  procedure by `code/meas/panels.py ew_panel()`. Every dated change the procedure
  may use is held in one object, `code/meas/panels.py EW_CHRONOLOGY`.
- The verdict binds one estimand on eight cells at a 0.20 width floor. It is not
  a verdict on the return, on the publisher, or on any other quantity the return
  carries, and it is not a clean bill of health either.
- The demonstration set is one real series returning one terminal state. The
  procedure's capability rests on synthetic controls, which are labelled
  synthetic everywhere they appear.
- MLAR is a regulatory census, so every standard error reported here is
  model-based quasi-Poisson and none is design-based. The variance model assumes
  independence of the annual counts, transfer of a quarterly-grain dispersion to
  annual totals, and arrears denominators as known constants.
- OI-1, recorded and not adjudicated: `code/meas/rereg.py m23_case()` builds its
  whole-span limb by the same construction as `m11()` and therefore carries the
  same 69-quarter window. The verdict is unaffected under either window, but the
  manuscript quotes two lower bounds for the same estimator and must disclose or
  reconcile that on the page.
- OI-2, recorded and not adjudicated: the adjudication's prose and
  `results/measurement_second.json` disagree on the readable document count. The
  on-disk figures are the ones to quote: 20 documents, 186 PDF pages, 16 release
  PDFs, one with no text layer, 19 searchable.
- OI-3, recorded and not adjudicated: the deletion of the second application is
  attributed to CONDITION A and to M30, never to M31.
- OPERATIONAL HAZARD. `results/measurement.json` and
  `results/measurement_reregistered.json` disagree on seven attack rows. Only
  `results/measurement_final.json` is authoritative, and
  `attacks/MEASUREMENT-RUN.md` transcribes the primary object only and does not
  carry the re-registered results at all.
- REACHABILITY. The Journal of Official Statistics ladder is reachable in one
  more round only by a second real application. CONDITION B in the register
  states exactly what would unlock it, a publisher statement dating the
  phase-in completion to a quarter, plus the B1 to B5 gates. Absent that
  statement no amount of further attack work moves the ladder, because the
  deficiency is a missing real series and not a missing test.
- RED TEAM, OPEN. `manuscript/RED-TEAM-CERTIFICATION.md` records
  submission_ready False on 2026-08-02, three referees at major revision, eleven
  blocking items and three Methods-against-code mismatches. That record governs
  the manuscript and nothing in this file closes it.
- PROCESS NOTE, recorded by the adjudicator: ANALYST A ran `git status` once,
  read-only, which breaches the letter of the no-git rule. Nothing was staged,
  committed or pushed.
- Reference verification for the current 32-reference list is
  `references/VERIFICATION.md`, rebuilt 2026-08-02 against
  `references/MEASUREMENT-LIT.md`. `references/verified.csv` documents the
  withdrawn 49-reference list and is retained as the record of that pass.

## What is withdrawn, and where the record lives

Nothing withdrawn is restated here, in any form. The drop register is
`SPEC-MEASUREMENT.md` section 7, claim by claim, with the sweep targets beside
each entry: D-Group 1 the four-jurisdiction comparison, D-Group 2 the United
States arm, D-Group 3 the within-country finance claim including the round-2
headline this file used to carry, D-Group 4 the method statements, and D-Group 5
the round-3 and round-4 strikes. The additions layer is
`attacks/CERTIFICATION-REPAIR-ROUND.md` under "Additions to the withdrawal target
list", and the machine-readable list is the `withdrawal_target_list` field of
`results/measurement_final.json`.

The three claim-bearing artefacts of the withdrawn framing are under
`superseded/` with a README stating what they were and why they are not the
submission. They are reported by the sweep in full and separately, and are never
counted towards a clean sweep.

The sweep itself is `code/13_withdrawal_sweep.py`. It reads its targets from the
certifications and the results objects and types none of them into the script,
scans every readable file in the workspace, and exits non-zero on any surviving
instance on a current surface. Its output is
`results/withdrawal_sweep_measurement.json`.
