# UK-34 attack register, version two

Registered 2026-08-06 by the ADVERSARY under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`.
Append only. Amendments are appended with reasons and never overwrite what is above.

## Blindness declaration and one declared leakage

Opened in preparing this register, and nothing else: `ADVERSARIAL-PROTOCOL-V2.md`,
`WAVE3-VERIFICATION-FINDING.md`, UK-34 `SPEC.md`, `STAGE0.md`, `RESULTS.md`,
`data/raw/MANIFEST.md`, the head of `05-paper-workspaces/ADJUDICATIONS.md`, the head of
UK-37 `attacks/ATTACK-REGISTER-R2.md` for format, and directory listings (names only) of
the workspace. Not opened: `code/*.py` including `06_attack.py`, every file in
`results/`, `manuscript/`, `figures/`, `data/processed/`.

LEAKAGE, declared because it weakens the guarantee. The task permitted `RESULTS.md`, so
this ADVERSARY has seen the G2 headline numbers, including the index table, the
certificate stability figures, the exact permutation criticals and the confrontation
grid. Under the strict v2 reading the ADVERSARY sees no results. Thresholds below were
therefore set with knowledge of the answers, which is the exact condition that produces
comfortable attacks. Two compensations are applied and are themselves part of the
registration. First, every falsification condition below is placed where the existing
G2 numbers are close to it or on the wrong side of it, not comfortably clear of it.
Second, three of the seven attacks are registered in the expectation that they will fire
(A2, A3, A5), and the fallback claim that survives each firing is pre-committed here so
that the paper cannot be rewritten around the result afterwards.

---

# TASK ONE. The five attacks that could not fail

Reconstructed from `RESULTS.md`, which describes attack 1 as five sub-tests T1 to T5 and
attack 2 as a certificate plus an MDE comparison. The attack code was not opened, so
each diagnosis is stated as a property of the test as described, and the ANALYST should
confirm the mechanism against `06_attack.py` when the code is next touched.

The framing defect first, because it dominates the five. The headline claim was "3 of 5
exercises score zero on a product index G x H x C x R". The registered attack lattice
contains only variants that hold the count fixed or raise it. No registered variant could
return fewer than three zeros. A claim of the form "at least k fail" tested only against
stricter readings has no reachable OVERTURNED state, and indeed both attacks returned
WEAKENED, which was the only non-SURVIVES verdict the design could reach.

U1. T1, leave one criterion out. ALGEBRAIC IDENTITY. The index is a product of four
factors each in {0, 0.5, 1.0}. An exercise scores zero if and only if at least one factor
is zero. Deleting a factor is therefore weakly monotone upward: it can turn a zero into a
nonzero and can never do the reverse. CBES and the ECB have no zero factor, so every one
of the four leave-one-out sub-products for those two exercises is positive by arithmetic,
whatever the data. The test was posed as "is the index built so the two scoreable legs
win by definition", and the answer "they still win" was guaranteed by the product form
before any PDF was read.

U2. T3, the strictness lattice. TRUNCATED DIMENSION, THE UK-35 DEFECT, PLUS A HAND
WRITTEN CANDIDATE LIST. The three registered variants are strict H, a machine readable
requirement, and chart-only credit at 0.25 or 0.75. The first two can only add zeros. The
third cannot change any zero at all, because 0.25 and 0.75 are both positive and zero-ness
depends only on which factors are zero, so that variant is guaranteed inert by
construction. The lattice omits the entire lenient direction, which is the only direction
that could lower the count: crediting H when any published node lies inside the elapsed
record at any resolution, crediting C for counterfactual-relative outputs, or crediting a
one-year physical module. The reported range [3, 4, 5] is the range of a one-sided
lattice. The variants were also listed by hand rather than enumerated from the parameters
the pipeline varies, which protocol section "candidate sets are derived, not listed"
forbids.

U3. T4, the out-of-sample application to the ACPR pilot. NO LINK BETWEEN THE TEST AND THE
CLAIM, WITH A PRE-KNOWN ANSWER. `STAGE0.md` already recorded, before the attack existed,
that the ACPR pilot's first projection interval ends 2035, which forces H = 0 and hence
index 0. The test could only return the fact that had been written down. More seriously,
no possible ACPR result contradicts the headline: the ACPR pilot is not one of the five,
so whether it scores 0 or 1.0 leaves "3 of 5 score zero" untouched. There is no
falsification condition connecting this test to the claim, because none exists.

U4. T5 first leg, 19 of 19 quoted passages verified present in the PDF text. IDENTITY OF
EXTRACTION AND VERIFICATION. The passages are strings that the scoring step lifted out of
the extracted PDF text. Checking that a substring taken from a string is present in that
string returns true by construction unless the two steps use different extraction
pipelines, different page ranges, or different normalisation. A 19 of 19 result is
therefore evidence about the text extractor, not about the scoring. The check becomes
real only if the verification re-extracts from the PDF bytes with an independent extractor
and independent normalisation, which the description does not claim.

U5. T5 second leg, the graded nonzero set {CBES, ECB} equals the set of exercises whose
confrontation computes in `05_confront.py`. CIRCULAR VALIDATION AGAINST A HAND BUILT
CANDIDATE SET. The only two confrontations that exist in the pipeline are CBES and ECB,
because `STAGE0.md` declared the other three unscoreable and no confrontation was ever
coded for them. The comparison set is not discovered, it is the same scoreability
judgement expressed twice. It cannot disagree with itself. `RESULTS.md` calls this "the
only external check the index can be put to", which is precisely the claim it cannot
support.

Runner up, recorded because it may be the fifth in the verifier's own count. Attack 2's
"zero of 20,000 stress draws reach 0.700" is a test of a claim written to be compatible
with every outcome: `RESULTS.md` frames Finding 2 as "capacity demonstration, verdict
withheld", so a small rho confirms the framing and a large rho would have been reported as
informativeness. The certificate leg of attack 2, by contrast, genuinely failed at 0.358
against 0.95 and is the one test in the paper demonstrably capable of failing. T2, the
degeneracy test, also fired, and its finding is promoted to a claim below.

---

# TASK TWO. Pruning, from 32 claims to 7

Decision rule applied: keep a claim only if it is (a) a property of the published
documents or of the measurement, not of a rubric this paper invented, and (b) attackable
with a computation whose adverse outcome is reachable on the real data.

## The single largest deletion: the scoreability index

The graded product index G x H x C x R is withdrawn as a claim object, along with every
number that only exists inside it. Reasons, all already on the record in `RESULTS.md`:
its own attack showed the gate collapses to one criterion (T2), so the four-factor
structure adds no separation; the grading levels 1.0 / 0.5 / 0 are unforced choices with
no external calibration; the product form makes zeros algebraically dominant and drives
U1 and U2; and a referee at Journal of Financial Stability will read a five-observation
index built by the authors and scored by the authors as an instrument in search of a
result. What the index was measuring survives without it, as a census of publication
form. The paper loses its most quotable sentence and keeps everything it can defend.

## KEPT, 7

K1. Of the five first-generation exercises, exactly two, CBES and the ECB 2022 CST,
published a numeric sectoral projection whose evaluation window had elapsed by
2026-07-31; three published none, and the property that blocks each of the three is
horizon.

K2. On these five documents the scoreable / not-scoreable partition is reproduced by the
horizon property, and horizon is the only one of the enumerated published properties that
reproduces it. PRE-COMMITTED FALLBACK if A2 fires: "horizon is sufficient to reproduce the
partition, and at n = 5 no property can be identified as uniquely responsible", with the
count of rival separators reported.

K3. No exercise in the first generation published its sectoral projections in
machine-readable form. Every sectoral projection object across the five is chart-only, so
5 of 5 fail the weakest reproducibility requirement in the forecast-evaluation literature.

K4. Even at chart precision the best published exercise does not resolve its own sectoral
ordering. On ECB Chart 14 the pre-registered digitisation certificate returns ranking
stability 0.358 against a 0.95 threshold at the registered stress jitter, with four
adjacent NACE-section pairs separated by 2.0 to 6.3 bp.

K5. Neither scoreable leg can return a validation verdict at the granularity published.
The exact two-sided alpha 0.05 critical absolute Spearman rho is 0.700 at n = 9 and 0.786
at n = 7, and the whole registered convention lattice of both legs lies inside those
bounds. The first generation is untested, which is not the same as wrong.

K6. The CBES leg recomputed in this workspace from UK-8's primitive inputs reproduces
UK-8's published levels rho of -0.321, so the imported leg is a replication and not a
carried-over number.

K7. Forward register. On their own published nodes, the three unscoreable exercises cannot
be scored before 2031 (BoC/OSFI, first node 2030), 2031 (APRA, changes measured from 2030)
and 2033 (Fed pilot, transition window ends 2032), and the APRA SA4 regional arm is
blocked permanently on currently published registers because no open bank-loss register
exists at SA4.

## DROPPED, 25, with the reason class

Index-dependent and withdrawn with the index (8): the count "3 of 5 score zero"; the
maximum index 0.25 of 1.0; the Wilson interval [0.231, 0.882]; the per-exercise binding
zero attribution as index cells; the grading-insensitivity result at 0.25 and 0.75; the
ACPR out-of-sample index score; the equality of the nonzero set with the computable
confrontation set; "every criterion is satisfied by at least one exercise, so the standard
is demonstrably feasible piecewise".

Unsupported below the MDE floor (4): the primary rho -0.367 and its p of 0.336 as a
finding; the four secondary cuts as findings; "point estimates lean negative"; the
narrative that mining and other projected losers improved most. These become a reported
grid with the floor beside them, never a direction.

Not a claim, a deliverable or a caveat (7): the EBA panel descriptive changes (R -3.90 pp
and the rest); the Eurostat BKRT grouping changes; the digitisation recovery counts; the
Stage-0 versus exact critical correction; the Chart 7 weighting variant dropped by its own
guard; the concordance objects; determinism and re-run reproducibility.

Untestable, dropped under protocol section 2 as honest limitations (3): the first-mover
and novelty claim, which no computation with a numeric falsification condition can
establish and which the G3 sweep has not yet been run against; the activation question,
whether 2022-24 resembled a disorderly transition, which cannot be scored because the
required counterfactual is unpublished; any causal claim about why supervisors chose these
publication forms.

Normative, moved to discussion and not defended as findings (3): "the universal minimal
fix is an elapsed-horizon numeric node"; the four-part publication standard as a
prescription; the RQ4 recommendation to the NGFS and FSB redesign window.

## Ladder consequence

With the index withdrawn and every informativeness verdict withheld, the paper is a
document census plus a measurement result plus a power result. That is Climate Policy,
with Journal of Financial Stability as a stretch only if A1 and A3 both survive cleanly.
Recorded here so the target is not quietly restored after the results are in.

---

# TASK THREE. Registered attacks

Global rules binding on the ANALYST. Run each attack exactly as written. Run both
positive controls for each attack BEFORE reporting its verdict on the real data. If the
claim-false control does not return OVERTURNED, or the claim-true control does not return
SURVIVES, the attack is deleted from the register and its claim is dropped from the paper;
no substitute attack may be written by the ANALYST. Every candidate set below is
enumerated programmatically with `itertools.product` or an equivalent over parameter
dictionaries; no list of cuts may be typed out. Every reported extremum prints the winning
cell beside it. Shared venv python, SEED = 0.

## Shared object: the arm table

Attacks A1, A2, A3 and A7 all read one object, built once by the ANALYST and written to
`data/processed/arm_table.csv`, one row per published projection arm across the six PDFs
on disk (five named exercises plus ACPR):

  exercise_id, arm_id, resolution_level in {bank, sector, portfolio, region, aggregate},
  earliest_numeric_node_year (integer, the earliest calendar year at which the arm
  publishes a number, taken from axis labels or interval endpoints), window_end_year,
  level_anchored (bool: False if the published quantity is a change against an unpublished
  counterfactual baseline), machine_readable (bool), conditional_on_hypothetical_event
  (bool), source_page, verbatim_anchor_string.

Every row carries an anchor string re-extracted from the PDF bytes by an extractor
independent of the one used to build the row (see A3 control note). The arm table is data,
not a claim, and no attack verdict may depend on a row the anchor check did not confirm.

---

## A1. Attacks K1 (the two-of-five census)

CONFOUND. "Numeric sectoral projection with an elapsed window" is an analyst reading. A
more permissive but still defensible reading could admit a third exercise, in which case
the census claim is false and the paper's central fact dissolves. This attack replaces the
one-sided strictness lattice of U2 with a two-sided one.

COMPUTATION. Enumerate the full parameter grid with `itertools.product` over:
  r_min in {sector_or_finer, portfolio_or_finer, aggregate_or_finer}   (3)
  y_max in {2024, 2025, 2026}                                          (3)
  b     in {require_level_anchored, allow_counterfactual_relative}     (2)
giving 18 cells. In cell (r_min, y_max, b) an arm is ADMITTED if
resolution_level is at or finer than r_min, AND earliest_numeric_node_year <= y_max, AND
(b is allow_counterfactual_relative OR level_anchored is True). Arms with
conditional_on_hypothetical_event True are admitted in all cells, deliberately, because
excluding them is the strict direction and this attack tests the lenient direction. For
each cell, count the exercises with at least one admitted arm among the five named ones.
Print count, the admitted arm ids, and the cell parameters, for all 18 cells.

FALSIFICATION CONDITION.
  OVERTURNED if max count over the 18 cells >= 3.
  WEAKENED  if max count == 2 and min count < 2.
  SURVIVES  if count == 2 in all 18 of 18 cells.

POSITIVE CONTROL, CLAIM FALSE. Take the real arm table and change BoC/OSFI's earliest
numeric node year from its published value to 2023, leaving every other field untouched.
The claim is now false by construction, since three exercises have an elapsed
sector-level node. Run A1 unchanged. It must return OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE. Take the real arm table and set earliest_numeric_node_year
to 2040 and level_anchored to False and resolution_level to aggregate for every arm of the
Fed, BoC/OSFI and APRA. The claim is now true by construction with a wide margin. Run A1
unchanged. It must return SURVIVES with count == 2 in 18 of 18 cells.

## A2. Attacks K2 (horizon is the unique separator)

CONFOUND. With five exercises and a two-versus-three split there are only ten possible
partitions, so a property that happens to split 2 / 3 reproduces this one with probability
0.1 by chance. "Carried entirely by horizon" may be an artefact of only horizon having
been looked at.

COMPUTATION. Build a property table with at least nine non-horizon properties, all read
from the documents or `MANIFEST.md` and none invented for the purpose:
report publication year; page count; number of participating institutions; bottom-up
participant submission present (bool); finest published resolution level; outputs
level-anchored (bool); scenario family or NGFS vintage; jurisdiction is European (bool);
report file size in bytes (included deliberately as a meaningless calibrator). For each
property p, test every threshold or every binary split of its observed values and record
whether any reproduces the partition {CBES, ECB} against {Fed, BoC/OSFI, APRA} exactly.
Let N_rival be the number of non-horizon properties for which some split reproduces it.
Report N_rival, the names, and the splitting values. Also report the analytic chance rate
1 / C(5,2) = 0.100 and the expected number of chance separators, 0.100 x number of
properties tested.

FALSIFICATION CONDITION.
  OVERTURNED if N_rival >= 1.
  SURVIVES  if N_rival == 0 and at least 9 non-horizon properties were tested.
There is no WEAKENED state; the claim is an exclusivity claim and it is binary. The
ADVERSARY expects this to fire. The fallback recorded under K2 is then adopted verbatim
and the exclusivity wording is removed from the abstract.

POSITIVE CONTROL, CLAIM FALSE. Add the property "jurisdiction is UK or euro area", which
separates the two from the three by construction. A2 must return OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE. Replace the nine property values with, for each property, a
seed-0 random permutation of its own values across the five exercises, rejecting any draw
that reproduces the partition, then run A2 on the resulting table with horizon left
intact. A2 must return SURVIVES.

## A3. Attacks K3 (5 of 5 chart-only)

CONFOUND. The census was taken over PDFs on disk. A data annex, an appendix table inside
the PDF, or a companion spreadsheet on the publication landing page would falsify "no
exercise published machine-readable sectoral projections", and would be the single easiest
referee kill in the paper.

COMPUTATION. Two arms, both required.
(i) In-document. For each of the six PDFs, run a deterministic table extractor over every
page and count TABLES QUALIFYING as sector-keyed numeric, defined as: at least 3 rows,
each row containing at least one token matching a sector label from that exercise's own
verified label vocabulary (22 ECB labels, 9 BoC labels, 7 CBES labels, the ANZSIC
divisions for APRA, the asset-class names for the Fed, all already verified present at
Stage-0), and at least one numeric cell per such row. Report the count per document and
the page numbers of any hit.
(ii) Landing pages. For each source URL in `data/raw/MANIFEST.md`, GET the URL's parent
landing page and enumerate every link within one hop whose path ends in .csv, .xlsx, .xls,
.zip or .json. Record HTTP status for each. For any that returns 200 and is under 5 MB,
download and test whether it contains a column whose values intersect that exercise's
sector label vocabulary in at least 3 rows alongside a numeric column. GET only, public
pages only, no accounts, no walls.

FALSIFICATION CONDITION.
  OVERTURNED if (qualifying in-document tables summed over the six PDFs) >= 1, or if any
    landing page yields a machine-readable file meeting the test in (ii).
  WEAKENED  if a machine-readable file exists for any exercise but contains scenario
    inputs only and no projection outputs.
  SURVIVES  if both counts are exactly 0.

POSITIVE CONTROL, CLAIM FALSE. Render `data/processed/ecb_chart14_sectoral.csv` (22 rows,
ECB sector labels, numeric bp values) into a one-page PDF with a real text layer, place it
in a scratch directory, and add it to the document list. A3 must return OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE. Render the same 22 values as a bar chart image only, with
the sector labels present as text but no numeric values anywhere in the text layer, and
add it to the document list in place of the control above. A3 must return SURVIVES.

NOTE ON THE U4 DEFECT. The anchor verification in arm A3(i) and in the arm table must
re-extract from the PDF bytes using an extractor and a normalisation different from the
one that produced the string. If the same pipeline does both, the check is the identity
diagnosed at U4 and its result is inadmissible. The ANALYST records both extractor names
in the output.

## A4. Attacks K4 (the chart does not resolve its own ordering)

CONFOUND. The certificate failure could be manufactured by choosing a jitter larger than
the chart's true precision. Symmetrically, the near-ties could be an artefact of
aggregating 22 sectors into 9 NACE sections rather than a property of what the ECB
published.

COMPUTATION. (a) Recompute ranking stability on a jitter grid derived from the chart's own
geometry rather than chosen: sigma in {0.5, 1, 2, 4, 8, 16} multiplied by the axis
calibration residual, plus one further point at half the smallest printed axis increment
g, where g is read from the fitted positions of the printed axis labels. 20,000 seeded
draws at each grid point. Report j_star, the smallest grid jitter at which stability falls
below 0.95, in bp and as a multiple of g. (b) Repeat the entire stability computation at
the 22-sector level, before any aggregation, and count adjacent pairs separated by less
than j_star at both the 22-sector and 9-section levels.

FALSIFICATION CONDITION.
  OVERTURNED if j_star > 0.5 x g, meaning the ordering survives perturbation at half the
    chart's own smallest printed increment and the reported failure was over-stressed; or
    if the count of adjacent 22-sector pairs separated by less than j_star is 0, meaning
    the near-ties are an artefact of aggregation.
  WEAKENED  if j_star lies in (0.25 x g, 0.5 x g].
  SURVIVES  if j_star <= 0.25 x g and the 22-sector near-tie count is >= 1.

POSITIVE CONTROL, CLAIM FALSE. Run the identical certificate on a synthetic 22-value
vector spanning the same range with uniform spacing, so the minimum gap is at least ten
times the calibration residual. It must return OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE. Run it on a synthetic 22-value vector containing four pairs
separated by 0.3 bp with the remaining values well spaced. It must return SURVIVES.

## A5. Attacks K5 (both legs sit below their exact MDE floors)

CONFOUND. The MDE floor is a function of n, and n is set by the analyst's concordance. A
finer but still defensible realisation resolution could raise n enough to clear the floor,
in which case what blocks validation is this paper's aggregation and not the supervisors'
publication. That is the difference between the paper's thesis and its refutation.

COMPUTATION. Enumerate every realisation resolution actually present in the registers,
read from the files rather than assumed: the distinct NACE codes present in each EBA
transparency vintage on disk in UK-19; the activity groupings present in the cached
Eurostat JSON; the SIC sections present in UK-8's panel. For each achievable n, compute
the exact two-sided alpha 0.05 critical absolute Spearman rho by full enumeration of n!
for n <= 10 and by 1,000,000 seeded permutations above. Then enumerate the full
cross-product with `itertools.product` over {aggregation rule} x {realisation variable} x
{window} x {realisation resolution}, taking the level sets from the pipeline's own
parameter dictionaries discovered by inspecting the code, not by typing them. For every
cell compute rho, its exact p, its exact critical, and the ratio |rho| / critical. Report
the maximum ratio and print its winning cell.

FALSIFICATION CONDITION.
  OVERTURNED if max over cells of |rho| / critical >= 1.000 in any cell.
  WEAKENED  if max over cells of |rho| / critical is in [0.850, 1.000).
  SURVIVES  if max over cells of |rho| / critical < 0.850.

POSITIVE CONTROL, CLAIM FALSE. At the primary cut n = 9, replace the realisation vector
with a rank vector whose squared rank differences against the projection ranks sum to
exactly 16, giving Spearman rho = 1 - 6(16) / (9 x 80) = 0.8667, above the 0.700 critical.
Run A5 unchanged on the grid with that substitution. It must return OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE. At the primary cut only, replace the realisation vector with
a seed-0 random permutation of itself, 200 times, and run the single-cut version of the
decision rule each time. A5 must return SURVIVES in at least 190 of the 200 draws, and the
exact share is reported. If the share falls below 190 of 200 the decision rule is
mis-calibrated and the attack is deleted.

## A6. Attacks K6 (the CBES leg is a replication, not a carried number)

CONFOUND. The agreement of -0.321 with UK-8's published -0.321 is worthless if the
recomputation read UK-8's stored output rather than rebuilding from UK-8's inputs. That is
the U4 identity defect in a different place, and it is the one an editor will ask about
when a paper imports a leg from a sibling paper by the same author.

COMPUTATION. Recompute the CBES levels rho entirely in process from two primitive inputs
only: the digitised Chart 4.4 sectoral CSV and the Insolvency Service section by quarter
panel. Install an audit hook that records the absolute path of every file opened during
the recomputation (wrap `builtins.open`, `pandas.read_csv` and `numpy.load`). Emit the
full read set with the result.

FALSIFICATION CONDITION.
  OVERTURNED if any path in the read set lies under UK-8's `results/` directory, or
    matches any of the patterns *rho*, *confront*, *verdict*, *output*, *attack*; or if
    the recomputed rho differs from UK-8's published -0.321 by more than 0.005 in absolute
    value.
  SURVIVES  if the read set contains exactly the two primitive inputs and their metadata
    and the recomputed rho is within 0.005 of -0.321.

POSITIVE CONTROL, CLAIM FALSE. Point the recomputation at UK-8's stored result file for
the rho value. A6 must return OVERTURNED on the read-set test, and must do so without
relying on the numeric test, since the number will agree exactly.

POSITIVE CONTROL, CLAIM TRUE. Recompute from the two primitive CSVs only. A6 must return
SURVIVES.

## A7. Attacks K7 (the forward register dates)

CONFOUND. The earliest scoreable date is the minimum over published nodes. If the census
recorded only the headline chart of each exercise, an earlier numeric node published
elsewhere in the same report, in an annex, a box or a footnote, would make the forward
dates wrong and would also weaken K1.

COMPUTATION. For each of the six PDFs, extract every four-digit year token in the range
2019 to 2060 from the full text layer together with a 200-character window either side.
Programmatically classify each hit as a PROJECTION NODE if its window contains at least
one numeric token with a projection unit from the exercise's own vocabulary (bp, per cent,
percentage points, loss rate, PD, cost of risk, impairment) and does not contain a
publication or citation marker (an ISBN, a DOI, "published", "et al", "Working Paper").
For each exercise take the minimum projection node year at sector-or-finer resolution and
compare it with the value recorded in the arm table. Report every disagreement with page
and quoted window.

FALSIFICATION CONDITION.
  OVERTURNED if, for any of Fed, BoC/OSFI or APRA, the minimum classified projection node
    year at sector-or-finer resolution is <= 2026, that is, at least three years earlier
    than the arm table records for BoC/OSFI and APRA and at least six for the Fed.
  WEAKENED  if the minimum classified node year for any of the three is earlier than the
    arm table value by 1 or 2 years, moving the forward date but not opening a window.
  SURVIVES  if the arm table minimum equals the classified minimum for all three, within 0
    years.

POSITIVE CONTROL, CLAIM FALSE. Append to the APRA text a synthetic sentence of the form
"Figure 12a reports annualised loss rates by ANZSIC division for 2024 of 0.42 per cent",
using APRA's own division vocabulary, and re-run. A7 must return OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE. Append instead a sentence containing a year in range but no
projection unit, for example "the 2024 review of the assessment methodology", and re-run.
A7 must return SURVIVES, demonstrating the classifier does not fire on bare year tokens.

---

## Claims for which no failable attack exists, recorded as limitations

Under protocol section 2 these are withdrawn rather than given decorative attacks, and the
manuscript states each as a limitation in these terms.

L1. Priority and novelty. No computation with a numeric falsification condition can
establish that no prior ex-post evaluation exists. The G3 sweep is a search, not a test.
The paper claims no first-mover status; it states what it found and what it searched.

L2. Activation. Whether realisations 2022-24 resembled the disorderly-transition shock
requires the supervisors' own scenario variable paths at the resolution used in the
exercise, which are not published for any of the five. The confound is real and untestable
on public data, which is itself a registry finding: an exercise that does not publish its
scenario variable paths cannot be excused by activation either.

L3. Why supervisors chose these publication forms. No design in this workspace identifies
it, and n = 5 forecloses inference in principle.

---

## Amendment log

None. Amendments are appended below this line with date, reason and author role.
