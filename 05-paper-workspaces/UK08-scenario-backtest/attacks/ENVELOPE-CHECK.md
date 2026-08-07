# UK-8 envelope check and digitisation-precision invariance

Role: ANALYST, measurement stage before repair. Run 2026-08-07 against the
adjudicated state of the paper (attacks/V2-ADJUDICATION.md, 2026-08-06). No
manuscript file was edited. Scripts: `code/v2/envelope_check.py`,
`code/v2/envelope_followup.py`, `code/v2/raster_resolution.py`; machine
outputs `code/v2/_envelope_check_out.json`, `code/v2/_raster_resolution_out.json`,
log `code/v2/_envelope_check.log`. Interpreter: the shared venv throughout,
except `raster_resolution.py` (pypdfium2, workspace `.venv`, as the v2 run
already documented in its deviation 7).

Three questions were put, in this order.

1. Is the paper's headline, in the form the adjudication left it, invariant
   to the paper's own stated digitisation precision of the Chart 4.4 values?
2. What are the true extremes of the statistic the abstract carries, over
   the paper's full derived product space of specifications, computed with
   the validated shared tool `_shared-tools/candidate_space.py`?
3. What is the ranking actually read off, and does the comparison the
   current headline makes exist in the published document at the resolution
   claimed?

One defect in the batch-B attack machinery itself was found on the way and
fixed before any envelope number was accepted; section 4.

---

## 1. Digitisation precision: what survives of the headline

**The precision the paper claims.** MANUSCRIPT.md sections 4.3, 5.3 and 8
and RESULTS.md section 0 state the seven Chart 4.4 bar values are digitised
to a precision of plus or minus 0.5 pp, verified against an independent
re-digitisation agreeing to 0.2 pp or better. Section 5.3 asserts "ranks
are invariant to the plus or minus 0.5 pp digitisation error". That
assertion was proved, and is only ever quoted, for the Late Action arm.

**The full-precision values** (`data/processed/cbes_chart44_sectoral.csv`)
give sorted adjacent gaps per arm:

| arm | sorted adjacent gaps (pp) | min gap |
|---|---|---|
| Late Action | 2.01, 3.80, 4.42, 6.74, 9.69, 10.54 | **2.01** |
| Early Action | **0.77**, **0.93**, 5.43, 6.59, 8.53, 9.53 | 0.77 |
| No Additional Action | **0.23**, **0.31**, 1.09, 1.32, 2.56, 7.28 | 0.23 |

Two digitised values can swap rank when their gap is below twice the error
bound. At the stated plus or minus 0.5 pp the Late Action ordering is the
only one of the three that is fully determined. Enumerating every strict
ordering achievable inside the error intervals and recomputing the
headline-specification statistics under each (`envelope_check.py` part 1):

| arm, at e = 0.5 pp | achievable orderings | pooled rho (headline spec) | rho on rates | within-class (T / T+P / P) |
|---|---|---|---|---|
| Late Action | 1 | **-0.3214 only** | +0.0357 only | +1 / +1 / +1 |
| Early Action | 4 | -0.5000, -0.4286, -0.3929, -0.3214 | **-0.1429 to +0.0357 (sign not fixed)** | +1 / **-1 or +1** / +0.5 or +1 |
| No Additional Action | 4 | **+0.0714, +0.1786, +0.2143, +0.3214** | +0.4286, +0.4643, +0.5714, +0.6071 | +1 / **-1 or +1** / +1 |

At e = 0.2 pp (the cross-digitisation agreement itself) the No Additional
Action arm STILL admits the same four orderings, because its two smallest
gaps, 0.23 and 0.31 pp, sit below 0.4 pp. At e = 1.0 pp the NAA pooled set
widens to twelve orderings spanning -0.0357 to +0.3214: the sign itself is
no longer determined.

**Grid-level consequence.** Under every achievable NAA ordering at e = 0.5,
recomputed over all 24,840 defined cells (corrected machinery, section 4):
headline rho in {+0.0714 .. +0.3214}, median rho in {+0.1429 .. +0.2585},
share positive in {0.637 .. 0.773}. A1's registered falsification condition
(calendar-matched headline rho > 0 AND median > 0) fires under all four
orderings, so the A1 OVERTURNED verdict is robust to the stated precision.
The same check on Early Action: pooled rho stays negative under all four
its orderings. Reported in both directions: no adjudicated verdict moves.

**What survives, stated plainly.**

- SURVIVES at the stated precision: every Late-Action-side number of the
  adjudication's replacement headline sentence. The pooled -0.321, the
  within-class +1.000 in all three printed classes (on official counts, on
  broad, and on corrected rates), and the A4 placebo median -0.368 all read
  only the Late Action ranking, whose minimum gap 2.01 pp is resolvable.
  The manuscript's section 4.3 rank-invariance argument is correct for this
  arm (as a proof, not as Monte Carlo evidence, per the register).
- SURVIVES as a sign only: the calendar-matched No Additional Action arm is
  positive under every admissible reading (counts +0.07 to +0.32; rates
  +0.43 to +0.61; medians +0.14 to +0.26).
- DOES NOT SURVIVE: any point value read off the NAA arm. "+0.214",
  "+0.571 on rates", "median +0.21" are one of four admissible readings
  each; the adjudication's required change 6 ("report that the
  calendar-matched No Additional Action arm returns +0.214") must not be
  adopted verbatim. Nor does any statement about the NAA rank order of
  food versus coke and petroleum (0.23 pp) or other manufacturing versus
  extraction (0.31 pp), nor the NAA within-class ordering of the
  transition-and-physical pair.
- DOES NOT SURVIVE: section 6.2's and RESULTS 3.8's "Early Action ranks the
  seven sectors identically to Late Action, so its correlations coincide
  throughout". At the stated precision Early Action admits four orderings
  (gaps 0.77 and 0.93 pp); its pooled rho ranges -0.50 to -0.32 and its
  rates rho crosses zero. The identity holds only at the point read.

## 2. The envelope: true extremes of the abstract's statistic

**Space derivation.** Built by `_shared-tools/candidate_space.py` v1.0 by
AST inspection of the paper's own code: dimensions extracted from
`code/v2/v2_common.py` (the batch-B grid module, which mirrors the pipeline
and was validated against it) and co-anchored in `code/03_analysis.py`
(count definition and scenario arm are claimed from the pipeline's own
loops); `code/03b_redteam.py` audited alongside. All three sources audited;
55 varying constructs flagged by the tool's under-enumeration audit were
individually claimed or dismissed with recorded reasons; zero remain.

Twelve dimensions. Scenario arm is the stratum (3); the grid is count
definition (2) x margin (4) x baseline (7) x window start (3) x window end
(3) x weighting (2) x denominator (2) x food (3) x extraction (3) x other
manufacturing (2) x crop (2): 72,576 product cells per stratum. Three
admissibility rules, each an impossibility, none a preference: margin
sub-counts are definition-free (structural, 27,216), rates defined only for
the flat-2019 baseline (undefined, 19,440), rates denominator unpublished
for 2025 (not published, 1,080). **24,840 admissible cells per arm, 74,520
cell-strata, matching the v2 run's defined count exactly. All 24,840
evaluated per stratum, zero skipped.** Statistic values come from the
paper's own machinery (`v2_common.build_grid`), revalidated cell-by-cell
against an independently cached outcome build (max abs diff 0.00e+00).

**Late Action stratum (the statistic the abstract carries):**

| quantity | value | winning cell |
|---|---|---|
| TRUE MIN | **-1.0000** (n=5, exact p 0.017) | official, cvl_only, lin_trend_drop, 2021Q3-2023Q4, unweighted, counts, C10-12, B05-09, C13-32 ex19, A01 |
| TRUE MAX | **+0.9429** (n=6, exact p 0.017) | official, compulsory_only, lin_trend_drop, 2021Q3-2025Q4, unweighted, counts, C10-11, B05-08, C13-33 ex19, A01 |
| median | -0.2000 | |
| positive cells | 8,280 of 24,840 (33.3 per cent) | |

Restricted to full seven-sector cells only (n = 7, no degenerate or
reduced-n margin), 16,704 cells: range **[-0.9484, +0.7559]**, median
-0.1429, 37.9 per cent positive. The maximum, rho = +0.7559 at broad,
poisson_trend, 2022Q2-2025Q4, exposure-weighted, food = C10, carries exact
p = 0.048: the paper's own specification space contains a nominally
significant POSITIVE seven-sector cell, and also a nominally significant
negative one (-0.9484, exact p = 0.0028, official, cvl_only, avg2018_19,
2022Q2-2024Q4, exposure-weighted). Both directions of the backtest reach
conventional significance inside the space. "The sign is not identified"
is, if anything, an understatement.

**Against the bound the manuscript publishes.** Section 7.1 and RESULTS
section 12 print "-0.04 to -0.71 across four level baselines, nine windows,
36 sector mappings, seven leave-one-out deletions and four procedure
margins", and the abstract prints "every point estimate is negative".
Enumerating the sentence's own named dimensions jointly (four level
baselines, counts, unweighted; margins and both count definitions crossed;
6,480 cells): true range **[-0.9429, +0.5429] with 944 positive cells, of
which 914 are under the OFFICIAL definition** (they concentrate in the
compulsory-only margin). The published range is broken on both ends and in
the unfavourable direction; the true extreme sits outside the published
bound, as it has in every paper of this programme so far checked. The
adjudicator's stricter continuity slice (margin = all only, 2,592 cells)
reproduces here exactly: [-0.8571, +0.2500], 30 positive, all broad.

**The star, measured.** A one-at-a-time star through the paper's own
headline base cell reaches 23 of 24,840 admissible cells (0.09 per cent)
and reads [-0.7143, +0.1429]. The paper's published "-0.71 to -0.04" is
recognisably that star's readout (its minimum IS the star minimum; its
maximum is the star's compulsory-only arm). True range [-1.0000, +0.9429]:
the true minimum is below the star by 0.29, the true maximum above it by
0.80. This is the portfolio's dominant defect, exhibited numerically on
this paper.

**Other strata, for the record.** Early Action is cell-identical to Late
Action at the point read (rank-identical predictor). No Additional Action:
range [-0.8630, +0.9783], median +0.1786, 72.7 per cent positive; its
extremes sit in administration-only exposure-weighted corners.

**Within-class, over the space.** The three printed classes' orderings are
exactly right at the headline specification (+1.000 in all three, all
outcome measures). Over the whole Late Action space the transition-exposed
union is positive in 82.0 per cent of cells (exactly +1 in 18.7 per cent)
and the physical class in 67.7 per cent (+1 in 35.1 per cent). The repaired
paper may quote +1.000 only as a headline-specification fact with the
distribution beside it, or it repeats the one-cell-as-space defect in the
favourable direction.

## 3. What the ranking is read off, and at what resolution it exists

The CBES publishes the sectoral projections solely as Chart 4.4, an
embedded 712 x 567 raster on page 43. The page's text layer contains no
numeric bar values (its only digit tokens are "4.2", "4.4:" and the axis
"0"); there is no data annex; UK-34's retirement finding stands (no
calendar node on any projection arm, no year axis on any of 78 pages). The
ranking is therefore read off anti-aliased bar-top pixel rows at a measured
**4.99 native pixels per percentage point** (least-squares over all 21
bars, intercept -1.2 px).

The pixel size of every gap the contested orderings rest on
(`raster_resolution.py`):

| arm and pair | digitised gap | native pixels between bar tops |
|---|---|---|
| NAA: food vs coke and petroleum | 0.23 pp | **1 px** (rows 395 vs 396) |
| NAA: other manufacturing vs extraction | 0.31 pp | **2 px** (357 vs 359) |
| EA: crop vs forestry | 0.77 pp | 4 px |
| EA: extraction vs other manufacturing | 0.93 pp | 4 px |
| LA: crop vs forestry (the arm's minimum) | 2.01 pp | 10 px |

The conclusion for the promoted headline is direct: the seven-rank No
Additional Action ordering, the arm the adjudication designates
calendar-matched and whose +0.214 the required changes would print, is not
carried by the published document at the resolution the paper itself
claims. Two of its six adjacent orderings are one and two pixels of an
anti-aliased PNG, below the paper's stated 0.5 pp (about 2.5 px) and below
even the 0.2 pp cross-digitisation agreement. Only the Late Action arm's
full ordering exists in the document at the stated precision. Any
repaired text quoting NAA rank statistics must quote them as the interval
over admissible readings, and the machine-readable release
(`cbes_chart44_sectoral.csv`) should carry the precision statement beside
the values so UK-8's published dataset cannot seed the same error
downstream.

## 4. A defect found in the batch-B machinery, fixed before use

`v2_common.build_grid` passed the rate denominator to
`Panel.expected_vec` pre-summed over quarters. That function is written to
consume the quarter x sector exposure matrix; with the pre-summed vector,
`(rate * actw).sum(axis=0)` collapses to a scalar, so every sector's
expected count became the all-sector aggregate and the grid's rates cells
were garbage (all sectors near -100 per cent excess, LA rates headline
+0.1429 instead of the paper's +0.036). The paper's own pipeline
(`03b_redteam.py` section 6, Table 6) is and was correct; the defect lived
only in the v2 grid, in 2,160 rates cells per arm.

Fixed at the call site on 2026-08-07 (comment in `v2_common.py` points
here). Acceptance test now in `envelope_check.py`: the corrected rates
vector reproduces Table 6 to the decimal (food +59.5, crop +48.1,
extraction +33.3, forestry +9.3, other +15.3, coke +11.1, utilities +2.0)
and the LA rates rho equals the published +0.0357.

Ripples, reported both ways: the V2-RUN.md A1 grid aggregates move (LA and
EA median -0.1495 to -0.2000, share positive 0.387 to 0.333; NAA median
+0.2078 to +0.1786, share 0.750 to 0.727). No adjudicated verdict changes:
A1's conditions still fire on the corrected grid (and under every
admissible ordering, section 1); A2's within-class rates values were the
adjudicator's own independent rebuild, which was correct; A4, A3, A7 and A6
never touched the grid's rates cells. The corrected LA rates-only slice
runs [-0.7780, +0.5501], median -0.2000, 27.5 per cent positive. The
register should record this amendment in its append section.

## 5. Consequences for the repair

1. The adjudication's replacement headline sentence stands on its
   Late-Action side: pooled -0.321, within-class +1.000 x 3, placebo
   -0.368 are all precision-invariant and reproduce. Scope the
   within-class +1.000 to the headline specification, with the space
   distribution (82 and 68 per cent positive) beside it.
2. Required change 6 must be reworded: not "the calendar-matched arm
   returns +0.214" but "the calendar-matched arm is positive under every
   reading the digitisation precision admits (counts +0.07 to +0.32, rates
   +0.43 to +0.61, n = 7, no reading significant)". The two NAA pairwise
   orderings inside those statistics are 1 and 2 native pixels and must
   never be printed as facts about the Bank's projections.
3. Required change 3's replacement envelope must come from the derived
   space, not another star: over 24,840 admissible cells the Late Action
   statistic runs -1.00 to +0.94 (n >= 5 cells), -0.95 to +0.76 among
   n = 7 cells, median -0.20, one third positive, and both signs reach
   nominal significance. Any sentence of the form "negative in K of N"
   must name the slice it is computed on; on the section 7.1 sentence's
   own named dimensions the count is 944 positive of 6,480, 914 of them
   official.
4. Delete or precision-qualify "Early Action ranks the seven sectors
   identically": at the stated precision that identity is not a fact the
   chart can support (four orderings; rates rho crosses zero).
5. Section 4.3's invariance sentence should say what is true: the
   LATE ACTION ranking is provably rank-stable to plus or minus 1.0 pp
   (minimum gap 2.01); the other two arms are not stable even at 0.2 pp,
   and every cross-arm statistic inherits that.
6. UK-34's certified replication imported the Late Action pooled -0.321,
   which is precision-invariant; the replication is not contaminated by
   the precision finding (it remains exposed to A2's pooling finding as
   already recorded).

## 6. Reproduction

```bash
cd 05-paper-workspaces/UK08-scenario-backtest/code/v2
# parts 1 and 2 (shared venv)
"$SHARED_VENV/bin/python" envelope_check.py     # writes _envelope_check_out.json
"$SHARED_VENV/bin/python" envelope_followup.py  # winning-cell detail, slices
# part 3 (workspace venv, pypdfium2)
../../.venv/bin/python raster_resolution.py     # writes _raster_resolution_out.json
```

Gates not run at this stage (per the stage instruction): submission_gate.py
is left to the repair pass; this document is measurement only.
