# UK-M4 measurement stage: envelope check on the paper's only positive result

ANALYST run 2026-08-07, after the protocol-v2 pass (`attacks/V2-RUN.md`). The
manuscript was not edited. Nothing here re-adjudicates a registered attack; the
six verdicts of V2-RUN stand as recorded. This stage measures the true envelope
of the abstract's published range over the full product space derived from the
paper's own code, as mandated. Shared venv, sequential execution, read-only on
the paper's stored results; no model was refitted.

Code: `code/v2/envelope_check.py` (log `code/v2/envelope_check.log`).
Machine output: `results/envelope_check.json` (13 KB).
Also written this run: `attacks/WITHDRAWN.txt`, the withdrawn-string list the
gate's repository-wide sweep requires; without it the sweep is heuristic.

---

## 1. The programme-level finding, applied to this paper first

The finding: in `_shared-credit-data/code/gse_freddie.py`, `assign_regime` maps
ORIGINATION YEAR to the regime label, so the regime boundaries of UK-M1 to
UK-M3 are also out-of-time vintage displacements, confirmed by placebo on all
three siblings.

Checked against this paper's own build code before anything else: UK-M4 does
NOT use the shared adapter's mapping. `code/02_build_panel.py` assigns regime
from the CALENDAR MONTH of the destination state (`regime_of(to_month)`, line
212; gap-free YYYYMM edges at lines 105-113), so the UK-M1 mechanical identity
(regime label = origination vintage bucket) does not hold here.

What does carry over, and must discipline the wording of the positive result:
the design trains on destination months at or before 2006-12 and scores each
later calendar regime, so a later regime column differs from training jointly
in (a) the calendar environment, (b) the origination-vintage composition of the
at-risk stock (post-2007 vintages dominate the modern columns and were never
seen in training), and (c) loan-age/seasoning support. A claim that the 0->1
transition "remains discriminating and well calibrated through two crises and a
rate shock" is therefore a claim about stability under that JOINT displacement,
not about regime-robustness on a fixed population. Unlike the siblings, this
does not demolish anything: UK-M4's surviving constraints (field availability
A1; the estimator-artefact spread A6 at the paper's own event floor) are
panel-property claims that do not depend on separating regime from vintage. The
constraint the separation DOES touch, the pre-2014 one-month spell degeneracy,
is already OVERTURNED as written (A2) and is a calendar field-availability
artefact of exactly the class UK-39 documents: the only trigger populated
before 2014 is the current-period modification flag, and the borrower
assistance and deferral fields begin in 2014 and 2016.

---

## 2. The envelope check

CLAIM MEASURED. The abstract's sole positive result, repeated in Sections 5.3
and 5.5 and the Conclusion: the current-to-early-delinquency transition
discriminates within a published range of [0.745, 0.843] "for every family
across every regime". The quantifier spans 3 families x 6 regimes = 18 cells.
Table 4 prints, for this transition, 2 families (multinomial, boosted) by 5
regimes (post omitted): a 10-cell rectangle, with the entire neural row and the
post column absent.

SPACE, derived by `_shared-tools/candidate_space.py` v1.0 from the paper's own
pipeline source `code/03_calibration_gse.py` (sha256 85bba531a43f567f, 269
lines, audited; full provenance in `results/envelope_check.json`). Levels read
off the code, none typed:

- D_family, 3 levels {mnl_hazard, gbm, mlp_hazard}, from the pipeline's own
  fitted-model container assignments (`models["..."] = ...`, lines 100/104/108)
- D_regime, 6 levels {calm_control, gfc, post_gfc, covid, rate_shock, post},
  from the REGIMES module literal (line 46)
- D_transition, restricted by recorded select to (0, 1), from the TRANSITIONS
  module literal (line 44); the other nine transitions carry separate claims
  adjudicated by A5 and A6 and are not part of this claim's quantifier

Product 18, exclusion rules none, admissible 18. Six audited constructs
dismissed with recorded reasons (covariate list, IO schema, indicator-column
loop, per-family fit budgets, numpy mechanics, output container). A
one-at-a-time star reaches 8 of 18 cells (44.4 per cent); the paper's actual
published subset is the 10-cell rectangle above, and the 8 omitted cells
include the whole row of the family the paper itself singles out as behaving
differently on every rare transition.

EVALUATION. The abstract's statistic, AUC of the 0->1 transition, per cell,
from two stored sources; nothing recomputed from the panel:

- S1: the paper's own released output `results/calibration_by_regime.json`
  (AUC on the pipeline's uniform-random reservoir subsample of each cell;
  per-cell sampling rate recorded in that file).
- S2: the v2 rebuild's full-cell AUC, `results/v2_results.json` A3 grid (every
  row the pipeline scores; binned sufficient statistic accurate to about 1e-5;
  200-draw bootstrap intervals).

Coverage 18 of 18 admissible cells on both statistics, 0 skipped.

TRUE EXTREMES AGAINST THE PUBLISHED BOUND (machine-readable):

| statistic | n_evaluated | n_admissible | n_product | true_min | min_cell | true_max | max_cell | published_min | published_max | outside_published |
|---|---:|---:|---:|---:|---|---:|---|---:|---:|---|
| S1_shipped_reservoir_auc | 18 | 18 | 18 | 0.74545 | D_family=gbm, D_regime=covid, D_transition=(0,1) | 0.87186 | D_family=mlp_hazard, D_regime=post_gfc, D_transition=(0,1) | 0.745 | 0.843 | above |
| S2_fullcell_auc | 18 | 18 | 18 | 0.74344 | D_family=gbm, D_regime=covid, D_transition=(0,1) | 0.87210 | D_family=mlp_hazard, D_regime=post_gfc, D_transition=(0,1) | 0.745 | 0.843 | both_ends |

CELLS OUTSIDE THE PUBLISHED RANGE at the paper's own 3 dp (machine-readable):

| statistic | cell | auc | rounded_3dp | side | in_table4 |
|---|---|---:|---:|---|---|
| S1_shipped_reservoir_auc | D_family=mlp_hazard, D_regime=gfc, D_transition=(0,1) | 0.85552 | 0.856 | above | omitted |
| S1_shipped_reservoir_auc | D_family=mlp_hazard, D_regime=post_gfc, D_transition=(0,1) | 0.87186 | 0.872 | above | omitted |
| S2_fullcell_auc | D_family=gbm, D_regime=covid, D_transition=(0,1) | 0.74344 | 0.743 | below | printed |
| S2_fullcell_auc | D_family=mlp_hazard, D_regime=gfc, D_transition=(0,1) | 0.85487 | 0.855 | above | omitted |
| S2_fullcell_auc | D_family=mlp_hazard, D_regime=post_gfc, D_transition=(0,1) | 0.87210 | 0.872 | above | omitted |

FULL GRID, both statistics (machine-readable; sorted by S2):

| D_family | D_regime | S1_shipped_auc | S2_fullcell_auc | in_table4 |
|---|---|---:|---:|---|
| gbm | covid | 0.74545 | 0.74344 | printed |
| gbm | rate_shock | 0.76175 | 0.76234 | printed |
| gbm | post | 0.76781 | 0.76873 | omitted |
| gbm | calm_control | 0.78020 | 0.78018 | printed |
| mnl_hazard | covid | 0.78652 | 0.78818 | printed |
| mlp_hazard | covid | 0.79758 | 0.79638 | omitted |
| gbm | gfc | 0.80392 | 0.80537 | printed |
| gbm | post_gfc | 0.80747 | 0.81330 | printed |
| mnl_hazard | rate_shock | 0.81343 | 0.81471 | printed |
| mnl_hazard | calm_control | 0.82060 | 0.82060 | printed |
| mlp_hazard | rate_shock | 0.82559 | 0.82593 | omitted |
| mnl_hazard | gfc | 0.82890 | 0.83058 | printed |
| mnl_hazard | post | 0.83462 | 0.83198 | omitted |
| mlp_hazard | post | 0.83459 | 0.83619 | omitted |
| mlp_hazard | calm_control | 0.83726 | 0.83726 | omitted |
| mnl_hazard | post_gfc | 0.84337 | 0.84348 | printed |
| mlp_hazard | gfc | 0.85552 | 0.85487 | omitted |
| mlp_hazard | post_gfc | 0.87186 | 0.87210 | omitted |

MECHANISM, CONFIRMED EXACTLY. The extremes of the 10-cell printed rectangle on
the paper's own released output are 0.74545 (gbm, covid) and 0.84337
(mnl_hazard, post_gfc): rounded, 0.745 and 0.843, the published endpoints to
the digit. The published bound is the truncated-subset extreme, the programme's
truncated-factorial signature, and the true maximum lies in the omitted eight
cells. This is the same defect the register anticipated (A3) and the envelope
confirms it from the paper's own stored numbers with the space derived from the
paper's own source.

AGAINST THE PUBLISHED BOUND, honestly in both directions:

1. The upper endpoint fails on the paper's OWN released output: mlp_hazard
   carries 0.856 (gfc) and 0.872 (post_gfc), both in cells Table 4 omits, so
   "at most 0.843" understates the asserted space's maximum by 0.029. The
   bootstrap interval at the winning cell, [0.8710, 0.8733], excludes 0.843 by
   a wide margin: not sampling noise.
2. The lower endpoint holds on the shipped output (0.74545 rounds to the
   printed 0.745) but fails on the full-cell statistic: the SAME cell that
   produced the printed 0.745 (gbm, covid) evaluates to 0.74344 on every row
   the pipeline scores, i.e. 0.743 < 0.745. The printed floor is an artefact of
   the undisclosed reservoir subsample (V2-RUN section 5 measured shipped AUCs
   moving by up to 0.0091 across draws). Stated fairly: the full-cell
   bootstrap interval at that cell, [0.7392, 0.7476], brackets 0.745, so the
   lower-end violation is real as a point value but within resampling reach of
   the printed endpoint; the upper-end violation is not.
3. What survives, and should be said just as plainly: every one of the 18
   cells sits at or above 0.743 on both statistics. The qualitative claim, that
   the 0->1 transition discriminates usefully for every family in every regime
   including two crises and a rate shock, holds over the full derived space; it
   is the printed RANGE, published as a bound over that space, that is false.
   The defensible statement is 0.743 to 0.872 (full-cell) with winning cells
   named, or 0.745 to 0.872 on the shipped reservoir statistic.
4. One qualifier the rewrite must carry: Section 5.5 calls this transition
   "the one place where all three agree". The within-regime family spread on
   the full grid reaches 0.059 (post_gfc: gbm 0.813 against mlp 0.872), small
   beside the 0.26 disagreement on the rare cells but not agreement in the
   sense the sentence suggests, and the spread is what makes the printed
   range's truncation consequential.

LIMITATIONS. The tool's six limitations are printed in the report and apply;
in particular the space is a lower bound (L4: F_KEEP, RES_CAP, the fit budgets
and the network width are continuous or single-valued knobs enumerated only at
the coded values) and dimensions varied outside the one parsed source are
invisible (L1). The reservoir-versus-full-cell evaluation support is itself an
undisclosed reporting choice of the paper; it is measured here by carrying both
statistics rather than multiplied into the space.

---

## 3. What follows for the rewrite (measurement only; nothing edited here)

- The four range sites (abstract, 5.3, 5.5, conclusion) cannot keep [0.745,
  0.843]. The defensible envelope is [0.743, 0.872] full-cell with winning
  cells named (minimum gbm in covid, maximum mlp_hazard in post_gfc), and any
  printed range must state the evaluation support (full cell versus reservoir),
  since the lower endpoint differs between them at 3 dp.
- Table 4's 0->1 rows must either print all three families and all six regimes
  or stop being the visible warrant for an 18-cell sentence.
- The calibration half of the positive result was adjudicated by A4 (WEAKENED:
  the multinomial bound 0.0094 against a recomputed 0.00941, one unit in the
  last place too tight, on a grid one column wider than the tables print) and
  is not re-measured here.
- The stability wording should attribute the result to stability under joint
  calendar-and-vintage displacement (Section 1 above), not to regime-robustness
  as such.
- Housekeeping flagged for repair, not done here: `results/v2_grid.pkl` (232
  MB, written by `grid_pass.py`, read by `run_a3_a6.py`) is a regenerable
  intermediate of exactly the class that once blocked a push from this
  workspace and should be relocated out of `results/` with the two path
  references updated. `RESULTS.md` still carries the retired G4 headline
  strings unmarked (register D9); `attacks/WITHDRAWN.txt` now exists so the
  gate's sweep can adjudicate them mechanically.
