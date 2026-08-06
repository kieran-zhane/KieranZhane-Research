# UK-M4 protocol-v2 run record

Role: ANALYST. Run 2026-08-06 against `attacks/ATTACK-REGISTER-V2.md` as registered.
Machine-readable output: `results/v2_results.json`. Code: `code/v2/`.
Shared venv only, SEED = 0, no installs, public data only.

---

## 0. The register's BLOCKER is withdrawn: the data are on this machine

The ADVERSARY recorded that the raw SFLLD files and the v3 panel are absent and that all
six attacks would return BLOCKED. That is wrong, and the correction is the precondition for
everything below.

The licensed download is at `02-datasets/Freddie Data/`: 107 quarterly zips, 1999Q1 to
2025Q3, 2,800,558,227 monthly performance rows, 233 GB uncompressed. It sits six levels
below the home directory, so a depth-four search misses it, and the Spotlight probe used
the adapter's module name (`gse-freddie`) rather than the directory name.

The v3 panel was rebuilt from it with the paper's own `01_extract_states.py` (five parallel
shards; the per-quarter seed is `quarter_index(key)`, so sharding does not change a single
sampled loan) and `02_build_panel.py`. The rebuild reproduces the shipped run exactly:
training rows 618,199, weighted N 5,107,902, class counts
`[422805, 74544, 18279, 284, 101500, 787]`, and identical per-regime transition matrices.
No attack returned BLOCKED. Six of six ran.

---

## 1. Gate results. Six attacks, six admissible

Every attack was gated BEFORE it saw a real cell, with the attack and verdict code
byte-identical between control and real run.

| attack | claim-false control | claim-true control | gate |
|---|---|---|---|
| A1 | OVERTURNED (n_pre 16,784 of 184,635 after injection) | SURVIVES (n_pre 0) | ADMISSIBLE |
| A2 | OVERTURNED (R_pop 3 after extension) | SURVIVES (R_pop 1 after run truncation) | ADMISSIBLE |
| A3 | OVERTURNED (m 0.6824, blended cell) | SURVIVES (m 0.7623, M 0.8141) | ADMISSIBLE |
| A4 | OVERTURNED (d_b 0.00275 after x1.5) | SURVIVES (variant b, see deviation D2) | ADMISSIBLE |
| A5 | OVERTURNED (5 of 5 cells worse) | SURVIVES (0 of 5) | ADMISSIBLE |
| A6 | OVERTURNED, both constructions (intersection 0.0000; permutation leg fires) | SURVIVES (intersection 1.0000, three target AUCs recovered to 1.3e-6) | ADMISSIBLE |

No claim is recorded UNTESTED on this paper.

---

## 2. Verdicts

| attack | claim | verdict |
|---|---|---|
| A1 | field availability: assistance code zero to 2013, deferral flag first 2016 | **SURVIVES** |
| A2 | every pre-2014 year has a maximum forbearance spell of exactly one month | **OVERTURNED** |
| A3 | 0->1 discriminates 0.745 to 0.843 for every family across every regime | **OVERTURNED** |
| A4 | 0->1 calibration index moves at most 0.0008 / 0.0020 / 0.0094 | **WEAKENED** |
| A5 | credit-event calibration improves out of regime | **WEAKENED** |
| A6 | identical rows, 0.491-0.498 / 0.573-0.626 / 0.627-0.757 | **OVERTURNED** (see 3.6) |

---

## 3. Attack by attack

### 3.1 A1 SURVIVES, and it survives on the whole population

Full scan of all 107 raw performance files, no model and no state rule.

- `borrower_assistance_status_code`: 9,336,014 non-blank loan-months. **Zero** before
  2014-01. Earliest month 2014-01, and separately 2014-01 for each of F, R and T.
- `payment_deferral_flag`: 15,137,229 non-blank loan-months. **Zero** before 2016-01.
  Earliest month 2016-11, for both P and Y.

`n_pre = 0` on both fields, so the registered SURVIVES condition is met exactly. The
abstract's leading constraint is correct as written, including both dates.

D5 is resolved, not confirmed. `STAGE0.md` counts loans by ORIGINATION VINTAGE; a
2003-vintage loan can carry an assistance code in 2014 or later. Its auto-flagged
"retro-populated across the full history window" is a statement about vintages and is
consistent with a calendar-month count of exactly zero before 2014. The workspace should
say so; nothing in it does.

### 3.2 A2 OVERTURNED

Population run lengths of the current-period modification flag, months before 2014-01,
315,681 flagged loan-months.

- `R_pop = 2`, not 1. Thirty-five loans carry a two-month run; 70 loan-months lie in runs
  of two. Run-length histogram: `{1: 315611, 2: 35}`.
- Maximum run by calendar year: 1 in 1999 through 2007, **2 in every year from 2008 to
  2013**.
- Population multi-run rate 0.000222. The panel's calm-era forbearance cell is 368
  person-months (measured from the rebuilt panel), so
  `q = (1 - 0.000222)^368 = 0.9216`.

Registered condition: OVERTURNED if `R_pop >= 3`, or `R_pop = 2` and `q >= 0.20`. Both
halves of the second clause hold, and by a wide margin.

Two manuscript sentences are false as written. Section 5.2's "A current-period event flag
cannot generate consecutive months by construction" is refuted 35 times over. The
abstract's "every calendar year before 2014 has a maximum forbearance spell of exactly one
month" is false for six of the fifteen years. Separately, the panel's observation of no
multi-month spell is uninformative: a cell of this size would have shown none 92 per cent
of the time even at the measured population rate, so the degeneracy the paper reports is a
property of a 368-row sample, not evidence about the field design.

D6 is resolved in the red team's favour: the calm-era cell is **368**, so the manuscript's
87 + 280 = 367 in Tables 2 and 3 is one row short.

### 3.3 A3 OVERTURNED. The paper's only positive result

Full derived grid, three families by six regimes, eighteen cells, AUC on every row the
pipeline scores (not on the reservoir subsample), with 200-draw bootstrap intervals.

- `m = 0.7434` at `gbm | covid` (n 4,149,752; 17,612 events; 95 per cent 0.7392 to 0.7476)
- `M = 0.8721` at `mlp_hazard | post_gfc` (n 18,828,908; 111,154 events; 0.8710 to 0.8733)

`M > 0.850` fires the registered OVERTURNED condition, and `m < 0.745` independently fires
the WEAKENED condition. The abstract's range is 0.745 to 0.843. The recomputed range over
the cells the abstract quantifies over is **0.743 to 0.872**. Both ends are outside.

The event-floor sweep at 10, 20, 30 and 40 leaves both extremes unchanged: no floor rescues
the claim. Intervals are 0.002 to 0.008 wide, so this is not sampling noise.

The failure is exactly the truncation the ADVERSARY registered. The maximum sits in the
neural row that Table 4 does not print, in a regime column Table 4 also does not print. The
abstract's 0.843 is the maximum over the ten printed cells; 0.8721 is the maximum over the
eighteen asserted ones.

### 3.4 A4 WEAKENED

Same derived grid, calibration index against the held-out control.

- `d_b = 0.00076`, winning cut **post**, the regime Table 5 omits. Table 5's four printed
  out-of-regime cells max at 0.0003. The abstract's 0.0008 is the omitted column, printed
  in no table, exactly as D3 anticipated.
- `d_n = 0.00203`, cut gfc. `d_m = 0.00941`, cut covid.
- Ordering `d_b < d_n < d_m` holds.

`d_m = 0.00941 > 0.0094` fires the registered WEAKENED band. The three stated bounds are
otherwise reproduced to within 0.00004, 0.00003 and 0.00001. So the claim is right in
substance and its multinomial bound is quoted one unit in the last place too tight, on a
grid one column wider than the paper prints.

### 3.5 A5 WEAKENED

Serious-to-credit-event cell, boosted family, printed index beside four scale-free
companions on identical rows.

`s = |log(mean predicted / realised)|`: control 1.211; gfc 1.102, covid 1.167,
rate shock 0.732, post 0.514 all improve; **post-gfc 1.319 deteriorates**. One of five, so
the registered WEAKENED band (one or two cells), not the OVERTURNED band (three or more).
Rank correlation between the change in the printed index and the change in the cell's
realised frequency, over 165 programmatically selected family-regime-transition companions,
is -0.325, inside the 0.7 bound.

The confound is real but smaller than registered: the mean predicted to realised ratio does
swing from 0.298 in the control to 3.213 in the pandemic, an under-prediction becoming an
over-prediction, and the calibration slope is negative in all six cells (-0.088 to -0.014),
which is what a score with an AUC of 0.49 looks like. The sign reversal survives on the
scale-free reading in four cells of five; the paper should report the slope beside it.

### 3.6 A6 OVERTURNED as registered, SURVIVES at the paper's own event floor

This one needs both numbers, and the ADJUDICATOR should have both.

What the attack confirms:
- **Row identity is real.** The pairwise evaluation-index intersection is exactly 1.0000 in
  every family by regime cell of both transitions. The reservoir rate is 1.0 on these
  cells, so all three families see identical rows. The Table 4 caption is true here.
- Neural AUC on the explicit intersection is identical to its unrestricted value (drop
  0.000).
- The prior correction moves the neural AUC by exactly 0.000 in all twelve cells; it
  touches only `from_state = 0` rows, and these cells are `from_state = 2`.
- The three abstract ranges reproduce on a common six-regime support: boosted 0.4907 to
  0.4976, multinomial 0.5735 to 0.6262, neural 0.6269 to 0.7573, each within 0.0004 of the
  printed figures.

What fires the registered OVERTURNED: the label-permutation leg, in two cells of the
serious-to-forbearance transition, `mlp_hazard | calm_control` (percentile 0.19) and
`mlp_hazard | gfc` (0.14). Both are cells Table 4 marks `n.a.` as below its twenty-event
floor. The register sets no floor on that leg, so as written the verdict is OVERTURNED.

Event-floor sweep, derived from the observed event counts: floor 10 OVERTURNED (one cell
remains), floor 20, 30 and 40 all **SURVIVES**. At the paper's own floor the constraint
stands.

---

## 4. Deviations

- **D1. Controls for A1 and A2 ran on a declared three-quarter subset** (2005Q1, 2007Q1,
  2010Q1), fixed before running. The register does not fix the control's support and each
  control is a full pass; the real runs used all 107 quarters.
- **D2. A4's registered claim-true control cannot return SURVIVES under A4's own
  falsification ladder.** The control requires every cell's index change below 0.0004; the
  ladder's WEAKENED clause fires when a recomputed bound differs from its stated value by
  more than 0.0002, and the stated multinomial bound is 0.0094. The two clauses are
  mutually exclusive. Both were run through the unmodified ladder: the registered
  construction returns WEAKENED (d = 0.00008, 0.00016, 0.00024), and a second construction
  targeting 0.99 of each stated bound returns SURVIVES (0.00079, 0.00198, 0.00931). The
  gate is passed on the second. Reported here rather than silently repaired.
- **D3. A4's claim-true anchor is the in-cell isotonic fit, not the in-control one.**
  Applying the control cell's isotonic map to out-of-regime predictions does not move the
  out-of-regime index towards the control's, so the registered wording cannot make the
  claim true by construction. The in-cell anchor with a bisected perturbation does, which
  is the register's stated purpose.
- **D4. A3's claim-true control blends towards an oracle score, not a uniform one, in cells
  already below the target band.** A uniform partner can only drive AUC towards 0.5, and
  two real cells sit below 0.760, so the registered construction is unreachable there. Both
  partners are convex blends with a random score.
- **D5. AUC, ICI and the bootstrap are computed from a binned sufficient statistic** on a
  logit grid of 0.0017, which is exact for AUC up to tie-breaking and accurate to about
  1e-5 for the index, well inside the register's 0.0002 tolerances. This is what makes
  full-cell computation on 18.8 million-row cells feasible.
- **D6. "Within 0.010 of the abstract's figures" (A6) is read as distance from the
  abstract's interval**, which is the only reading under which the register's own
  claim-true targets of 0.495, 0.600 and 0.700 can return SURVIVES.
- **D7. "Its printed value" (A6) is read as the family's own unrestricted AUC on that
  cell**, not the .docx literal, so the leg measures what restricting to the intersection
  does. Under any other reading the leg is undefined on a synthetic control.
- **D8. The evaluation grid is the pipeline's six groups.** `calm_train` was accumulated
  and is in the output, but adjudicating on in-sample training rows would inflate every
  discrimination figure.

---

## 5. Found without computation, and confirmed

- **D9 of the register is upheld in full.** `RESULTS.md`, the declared single source of
  truth, still carries the retired headline verbatim and unmarked: "The contrast is the
  paper" with the factor of sixteen at line 43, "denotes a different economic object in
  2021 than in 2005" at line 81, and at line 115 "All three families show the same pattern,
  so the failure is a property of the regime, not of an estimator", which
  `RED-TEAM-VERIFICATION.md` item 6 records as CONFIRMED false. Protocol v2's
  repository-wide withdrawal sweep has still not been run on this paper.
- **The shipped Table 4 AUCs are reservoir-draw dependent.** Cells evaluated at rate 1.0
  (every `calm_control` cell) reproduce to 0.0000 on the rebuilt panel. Subsampled cells
  move by up to 0.0091 (`gbm | post_gfc | 0->1`: 0.8075 shipped, 0.8165 on this draw,
  0.8133 on the full cell). Several differences the manuscript interprets are smaller than
  that. Reporting AUC on the reservoir rather than the full cell is a choice the paper does
  not disclose.

---

## 6. What this run establishes

One constraint is confirmed on the whole population and is stronger than the paper claims
for it (A1). One is false as written and rests on a 368-row cell that would have looked the
same by chance (A2). The paper's only positive result does not hold over the range it is
asserted on, because the grid under the abstract is truncated to ten of eighteen cells and
the maximum lies in the omitted eight (A3). Its calibration half is right to within one
unit in the last place, on a column the tables do not print (A4). The sign reversal is
smaller than the register feared but is not clean (A5). The estimator-artefact constraint,
which the paper says it would most emphasise, is confirmed in every substantive respect and
is overturned as registered only by two cells the paper itself declines to report (A6).

Files: `code/v2/raw_scan.py`, `a1_a2_controls.py`, `a1_a2_run.py`, `grid_core.py`,
`grid_pass.py`, `attacks_a3_a6.py`, `run_a3_a6.py`, `shard_extract.py`, `chain.py`.
