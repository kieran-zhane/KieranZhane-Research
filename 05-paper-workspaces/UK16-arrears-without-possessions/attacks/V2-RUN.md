# UK-16 protocol v2 run record (ANALYST)

Run 2026-08-06 against `attacks/ATTACK-REGISTER-V2.md`. Code in `code/v2/`
(`uk16v2.py`, `attacks_v2.py`, `controls_v2.py`, `run_v2.py`), machine output in
`results/v2_results.json`. Shared venv Python, SEED=0, no pip installs, public
data only. The JSON was byte identical on a second run (sha256 prefix
58f2a24493001283, 24,654 bytes).

The paper's own machinery is reused: `code/mlar.py` reads table 1.7, and the
estimators reproduce `code/04_attack.py` and `code/9x_redteam_fixes.py`
algebra exactly (flow-matched factor, inflow-mix standardised aggregate as the
least favourable of the two mix bases).

---

## Step 0. Documentation-first date discovery, no hand list

Every note row of both MLAR workbooks was parsed for a date token plus a change
token from the register's derived vocabulary. Discovered change quarters:

    all note rows      2015Q1 2015Q4 2016Q1 2019Q4 2020Q1 2020Q2 2024Q3 2025Q2
    count-item rows    2015Q4 2016Q1 2025Q2

Both required members are present, so the register's stop condition did not
fire. The publisher states the perimeter move three times, once under loan
counts, once under arrears accounts and once under possession cases:
"most 2nd charge loans go into a separate reporting category (non-regulated) up
to Q4 2015" and "From Q1 2016 2nd charge lending is included in the regulated
section." The 2025Q2 note is a footnote on sheet 1.7 itself: "Due to
improvements in reporting, some arrears cases have been reclassified as
possessions in 2025 Q2, resulting in an increase in the stock."

---

## Step 1 (MANDATORY, FIRST). Positive controls, run before any real data

| attack | CONTROL-FALSE (need OVERTURNED) | CONTROL-TRUE (need SURVIVES) | status |
|---|---|---|---|
| V2-A1 | OVERTURNED | SURVIVES | ADMISSIBLE |
| V2-A2 | OVERTURNED | SURVIVES | ADMISSIBLE |
| V2-A3 | OVERTURNED | SURVIVES | ADMISSIBLE |
| V2-A4 | OVERTURNED | SURVIVES | ADMISSIBLE |
| V2-A5 | OVERTURNED | SURVIVES | ADMISSIBLE |

No control was adjusted after construction. Five of five attacks are
admissible, so every registered claim in this run is TESTED.

Control constructions, as registered:
A1 false, identical propensity paths in both sections with a sub-book at 13.7
per cent of the section A arrears stock moved from B to A at 2016Q1 at 3x the
arrears rate and 2x the possession rate; A1 true, the same panel unrelabelled
with a genuine regulated-only compression of 3.90 from 2020Q1.
A2 false, section A inflow troughed so the true minimum of C_A(2025) is planted
at 1.10 in a cell the paper never evaluates while the paper's six cuts return
2.55; A2 true, exactly constant inflow with a planted 3.00.
A3 false, both segments given the aggregate propensity path (rho = 1.00) with
gamma-Poisson overdispersion at the observed phi; A3 true, rho = 3.90 at phi 1.
A4 false, no true segment difference plus a 2025Q2 reclassification in section B
sized to generate the whole published gap; A4 true, a genuine 3.90 gap from 2020
with no reclassification.
A5 false, flat g(t) with a 0.60 log step at 2016Q1; A5 true, the same step at
2023Q3.

---

## Step 2. Registered attacks on the real MLAR table 1.7

### V2-A1 perimeter move. UNDERPOWERED (terminal); substantive conditions OVERTURNED

Label-stable windows from the count-item change quarters:

    2007Q1 to 2015Q3   complete clean years 2007 to 2014
    2015Q4 to 2015Q4   no complete clean year
    2016Q1 to 2025Q1   complete clean years 2017 to 2024
    2025Q2 to 2026Q1   no complete clean year

Identical estimator throughout (flow-matched, the published convention):

    rho straddling, pooled 2023 to 2025 against 2009      3.8829
    rho straddling, 2025 against 2009                     3.7517
    rho_pre,  2007 against 2014                           1.4841   winning cut w4l0
    rho_post, 2017 against 2024                           1.9065   winning cut w4l4, 1.7760

    straddle / max(rho_pre, rho_post)                     2.0367

The move in the series the claim actually uses, section A share of the section C
total, first differences, noise floor m the median absolute quarterly move over
quarters not in D and not in 2007 or 2008:

| item | 2016Q1 step | ratio to m | 2025Q2 step | ratio to m |
|---|---:|---:|---:|---:|
| loan accounts | +0.00848 | 2.44 | +0.00283 | 0.81 |
| arrears cases | +0.08737 | 25.55 | +0.00184 | 0.54 |
| new possessions | +0.02731 | 1.67 | +0.02308 | 1.41 |

The regulated share of arrears cases steps from 0.6235 at 2015Q4 to 0.7109 at
2016Q1, so 12.3 per cent of the post-move regulated arrears denominator arrives
in the move quarter. This corroborates UK-37's certified 13.7 per cent on the
same table, and it confirms the register's second audit point: the paper ran its
break test on loan counts, where the same move is 2.44 times the noise floor and
invisible, not on arrears cases, where it is 25.55 times the noise floor.

Both registered OVERTURNED routes fire independently:
(i) the 2016Q1 arrears-share step exceeds 5.0 x m (25.55 > 5.00) AND rho_post
< 2.00 (1.9065);
(ii) rho straddle over max(rho_pre, rho_post) is 2.0367, at or above 2.00.

Power floors on the adjudicating cells of rho_post. Event and denominator floors
pass (P_A 5,156 and 3,758; P_B 3,297 and 4,451; F_A 53,000 and 49,729; F_B
16,715 and 15,237). The width floor FAILS: quarterly quasi-Poisson dispersion on
the label-stable post-2016 window is phi_A 80.62 and phi_B 33.57, giving
SE(log rho_post) = 0.2341 against the allowance of 0.20, and a governing bound
ratio of 2.51 against 2.20. The Poisson-only standard error is 0.0314, so the
paper's own intervals are about 7.5 times too narrow.

The register makes UNDERPOWERED terminal, so the recorded verdict is
UNDERPOWERED. It may not be read as SURVIVES. Both substantive conditions
returned OVERTURNED and are recorded beside it.

### V2-A2 truncated factorial. OVERTURNED

Candidate space enumerated in code from the MLAR span plus the derived floors
(inflow 500, events 25, both segments, all adjudicating years). The 2009
baseline binds: w + l <= 12. Grid size 78 cells, and it contains all five
published flow cuts; the absent (12,4) cell is absent because the derived floor
excludes it, which the register anticipated.

| quantity | published | grid minimum | argmin (w,l) |
|---|---:|---:|---|
| regulated 2025 | 2.554 | 2.179 | (1,3) |
| regulated, any adjudicating year and cut | 2.554 | 2.179 | (1,3) |
| fully attacked aggregate, any year and cut | 1.220 | 0.686 | (1,11), 2024 |
| fully attacked aggregate 2025 | 1.220 | 0.974 | (1,4) |

OVERTURNED on the third registered clause: the grid minimum of the fully
attacked aggregate factor is 0.686, at or below 1.00, which contradicts the
abstract's "every computed cut lies above 1". The regulated 2025 minimum of
2.179 also lies in the WEAKENED band [1.50, 2.50), so the abstract's 2.55 floor
is not the minimum of the derived space either.

Supplementary, not adjudicating, so the adjudicator can see this is not an
artefact of one-quarter windows: restricting to w >= 4 (45 cells) the regulated
2025 minimum is 2.354 and the fully attacked aggregate minimum is 0.940. Both
registered breaches survive the restriction.

### V2-A3 intervals cannot separate. SURVIVES

Quarterly quasi-Poisson dispersion, possession counts on year effects with
offset log(arrears stock):

    full span                 phi_A 59.14   phi_B 25.52
    label-stable post 2016    phi_A 80.62   phi_B 33.57
    excluding the five COVID quarters   phi_A 29.26   phi_B 13.81

Pooled 2023 to 2025 against 2009: C_A 3.818, C_B 0.983, rho 3.883.

| interval | quasi-Poisson at full-span phi | seeded block bootstrap (block 4, 5000 draws) |
|---|---|---|
| C_A | 3.253 to 4.481 | 2.793 to 5.531 |
| C_B | 0.872 to 1.109 (bound ratio 1.27) | 0.699 to 1.427 (bound ratio 2.04) |
| rho | 3.178 to 4.744 | 2.383 to 6.622 |

Under both methods the rho interval excludes 1.00, the C_A interval lies wholly
at or above 2.55, the C_B interval excludes the C_A point estimate and the C_B
bound ratio is at or below 2.20. SURVIVES on the registered condition. The
separation claim is the one part of the paper that holds at the current
standard, and it holds with intervals seventeen times wider than the ones the
paper prints.

### V2-A4 2025Q2 reclassification at segment level. OVERTURNED

Estimated 2025Q2 excess in new possessions, larger of the two derived
baselines: section A 272 cases, section B 150 cases.

| statistic | as published | excess reversed | 2025 dropped |
|---|---:|---:|---:|
| regulated terminal factor | 2.554 | 2.703 | 3.855 (2024) |
| non-regulated terminal factor | 0.681 | 0.705 | 0.793 (2024) |
| C_A pooled | 3.818 | 3.909 | 4.749 |
| C_B pooled | 0.983 | 0.996 | 1.167 |
| rho pooled | 3.883 | 3.925 | 4.069 |

Reversing the estimated excess moves everything by 1.1 to 5.8 per cent, so the
reclassification itself is small. The exclusion is what fires: dropping 2025
moves pooled C_B to 1.167, outside the registered [0.85, 1.10], and moves C_A
pooled by 24.4 per cent, C_B pooled by 18.7 per cent and the regulated terminal
factor by 50.9 per cent. OVERTURNED on the first registered clause. The
"parity at 0.98" figure is not stable to dropping the single endpoint year that
carries the documented reporting change.

### V2-A5 incidence timing. WEAKENED

g(t) = log(R_A(t)/R_B(t)) on possessions per arrears case, 2007Q1 to 2026Q1.
Detection floor established first: robust null step scale 0.1199, and the
smallest planted shift recovered at the correct quarter in at least 80 per cent
of 1000 seeded replications is 0.5 log points (mean recovery 0.919 at 0.5, 0.739
at 0.4). The observed maximum absolute step is 0.6078, which exceeds the floor,
so the scan is usable and the terminal UNDERPOWERED condition does not fire.

Three largest steps: 2021Q1 (+0.608), 2020Q2 (-0.545), 2020Q4 (-0.428). The
largest step at any manuscript-derived conduct-instrument quarter is 0.427, and
the largest step overall does not fall at 2016Q1 or 2016Q2, so the perimeter
route does not fire either. SURVIVES fails on its first limb: 2020Q2 is a
documented reporting quarter and ranks second. Verdict WEAKENED. The divergence
does not date to the perimeter move, but it does not date to a conduct
instrument either; it dates to the moratorium unwind, which is a universal
instrument the abstract says "cannot explain the difference".

---

## Step 3. Manuscript against evidence

The published regulated grid spans 2.554 to 7.513 across the six cuts and three
adjudicating years. Any paraphrase of the abstract as "2.55 to 3.82 across cuts"
is wrong: 3.82 is the pooled figure, not a cut maximum. The manuscript abstract
itself is worded correctly ("2.55 flow-matched at its least favourable; 3.82
pooled over 2023-25"); the defective paraphrase is in the recorded headline.

Manuscript sentences the run contradicts:
1. Abstract and 5.2: "every computed cut lies above 1" for the fully attacked
   factor. The derived grid minimum is 0.686.
2. Abstract: the regulated floor of 2.55. The derived grid minimum is 2.179,
   and 2.354 with short windows excluded.
3. 4.3 and 5.3: "No definitional break is visible." The break is 25.55 times the
   derived noise floor in the arrears series the claim uses, and the
   perimeter-constant contrast is 1.91 against the 3.88 the paper asserts.
4. 3.6 and the provenance note: "the reclassification is not detectable at
   section-C level and no adjustment was made". Detectability at section C is
   not the question; the pooled non-regulated figure is not stable to dropping
   the year that carries the change.
5. Abstract and 6.2: incidence "sits where MCOB conduct rules and the Mortgage
   Charter bind" and the universal instruments "cannot explain the difference".
   The largest step in the segment log ratio is at 2021Q1, the moratorium
   unwind, larger than any conduct-instrument step.

---

## Deviations from the register, with reasons

1. A1 step 1 requires 2025Q2 to be a member of D from the `Notes` sheet parse
   and to stop otherwise. It is not on the `Notes` sheet; it is a footnote row on
   sheets 1.7 and 1.6, the count tables themselves. There is no ADVERSARY to
   return to in this run, so the closest faithful version was used: the note-row
   parse was widened from the `Notes` sheet to every text row of both workbooks,
   still documentation-first and still with no hand-written date list. Both
   required members are then present.
2. A1 partitions at the count-item change quarters (2015Q4, 2016Q1, 2025Q2)
   rather than at all eight discovered quarters. Reason: the other five document
   moves in balances, commitments and drawing facilities on sheets 1.11, 1.32 and
   1.33, not in the count items table 1.7 carries. Partitioning at all eight
   fragments the post window into 2016Q1 to 2019Q3 and 2020Q2 to 2024Q2, neither
   of which spans the 2020Q1 date at which the register's own CONTROL-TRUE
   imposes its compression, so the fragmented partition fails the control gate.
   The full set is still used as D for the noise floor and for A5's ranking test.
3. A1's width floor needs a dispersion for SE(log rho). Quasi-Poisson phi
   estimated on the label-stable post-2016 window was used, this being "the
   dispersion actually present" the register cites from UK-37. The Poisson-only
   figure is reported beside it.
4. A4's "regulated 2025 factor" has no counterpart under the 2025-dropped
   variant. The regulated terminal-year factor was used in that column, dated
   2024, and both are printed.
5. A4's excess bound is floored at zero. A negative excess would otherwise add
   possessions, which is the opposite of the documented change.
6. A5's replication noise model is not specified in the register. A seeded
   Gaussian on the first differences with a robust MAD scale was used, chosen so
   that the scale is not inflated by the very break being planted; ties in the
   step ranking are broken by the earlier quarter.
7. A5's conduct-instrument set excludes the documented reporting quarters and
   2016Q1 and 2016Q2. Without that exclusion the March 2016 Mortgage Credit
   Directive would be its own comparator at the perimeter date and the
   CONTROL-FALSE gate could not fire.

## Declared untestable, carried forward unchanged

The within-buy-to-let composition of the non-regulated book. No public source
splits arrears cases and possessions jointly by product and by regulatory
section, so no attack on it can fail. Recorded as an untested confound, which is
not the same as an absent one.
