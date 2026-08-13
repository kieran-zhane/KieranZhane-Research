# UK-11 envelope check: the clean-controls coefficient and its interval

**Date** 2026-08-07, re-derived against the current sources 2026-08-13 ·
**Tool** `_shared-tools/candidate_space.py` v1.0 ·
**Working** `attacks/envelope_check.py`, `attacks/envelope_null.py` ·
**Outputs** `attacks/envelope_check.json`, `attacks/envelope_check.log`,
`attacks/envelope_null.json`

This pass **measures**. It does not edit the manuscript.

---

## 0. Re-derivation, 2026-08-13: what went stale and what did not

`attacks/envelope_check.py` stopped running. It raised `UnderEnumerationError`
on **eleven** varying constructs that no dimension claimed and no dismissal
covered. Eleven unclaimed constructs would ordinarily mean the pipeline had been
replaced under the envelope. It had not. Every one of the eleven is a construct
this check had already judged, in text that still describes it exactly; what
moved was the line each judgement was pinned to.

Two later repair rounds edited the audited sources without touching the
statistic:

| File | Then | Now | Change |
|---|---|---|---|
| `code/v2/a2_interval.py` | `12d474f4187f8433`, 291 lines | `d40123d9c02f0950`, 296 lines | a five-line docstring paragraph recording the Rev 5 withdrawal of "precise null"; every construct below the head moved **+5** |
| `code/06_round2.py` | `595223c55c55b792`, 1216 lines | `42388f023e1aa814`, 1219 lines | a three-line comment block; every construct from line 737 down moved **+3** |
| `code/v2/_common.py`, `code/v2/_sweep.py`, `code/03_analysis.py`, `code/05_redteam.py` | — | — | unchanged, byte for byte |

Line pins do not survive that. Worse, they do not fail cleanly when they slide:
a pin that lands on **some other** construct dismisses it, with the wrong reason,
in silence. That happened here. The pin `06_round2.py:953`, written for
`STATIC_PREDICTORS`, came to rest on `WORD_NUM` and dismissed it as "the
small-area model's own predictor list". `WORD_NUM` is a spelt-number parsing
table. The judgement was wrong about what it was judging, and nothing said so.

**Every dismissal in `envelope_check.py` is now keyed by the construct's own
key** — its binding name (`name:CODE_MAP`), its keyword argument
(`kw:sheet_name`), or the sha of its literal level set (`levels:1b63322f7f`) —
and by no line number anywhere. Keys move with the code. A key naming a level set
also expires *correctly*: change the levels and the sha changes, so the
judgement has to be made again rather than silently carrying over. The one
construct with no stable key, `a2_interval.py`'s `itertools.product` call, has
its line read out of that file's own AST at run time by `_product_call_line()`,
which refuses if the file ever grows a second product call.

**The eleven, decided one by one.** None is a specification choice; all eleven
are dismissed, and the reasons are the same ones already recorded here because
the constructs are the same constructs. Four are in `a2_interval.py`: three
literal lists of **JSON result-field names** comprehended over to serialise a
record (`levels:9d0f3ab8fc`, `levels:463031be8d`, `levels:7302124f06`), and the
`itertools.product` that **forms this very space**, whose four arguments are
`D_controls`, `D_treatment`, `D_window` and `D_weight`. Seven are in
`06_round2.py`, a file that computes possession claims, PDF-mined methodology
evidence and levy incidence and never touches this coefficient: the two-entry LA
boundary concordance `CODE_MAP`, the six publication editions `EDITIONS`, the
small-area model's own predictor list `STATIC_PREDICTORS` (read out of the
methodology PDFs as evidence, never entered as controls), the ten published
income deciles, the five dilution feasibility multiples, the three phrasings of
the regional-constraint sentence, and the `sheet_name` workbook tabs. A twelfth
judgement was added for `WORD_NUM`, which had never had one of its own.

**Nothing moved.** The published base cell reproduces bit-identically against
`results/v2_a2.json` — b = 0.07547883986040001, se = 0.19134397274284973,
p = 0.69352147469584, L = −0.2995553467155855, U = +0.45051302643638547, all
agreeing to the last stored digit rather than merely to six places. Every
extreme, every winning cell, every count and every star comparison recorded in
sections 4, 5 and 6 below re-computes unchanged, including the 72-cell max U of
+1.9885 and the four §6.4 lower limits. The space is still 7 × 3 × 6 × 2 = 252.
**No published number changes.** What changed is that the check runs again, and
that it will not slide off its own judgements the next time a comment is added.

Figures were checked against `attacks/WITHDRAWN.txt` **by eye**, not only by
grep, because this paper is the programme's precedent for a withdrawn label
surviving into rendered pixels. Figure 4's five x-axis labels are "LA + year FE
(conventional estimate)", "+ region x year FE", "+ IMD x year", "+ baseline FP x
year" and "Full battery (all of the above)": the withdrawn "published headline"
label is gone from the raster, not merely from the code. Figures 1, 2, 3 and 5
and the visual abstract carry no withdrawn string either, and Figure 5 and panel
3 of the visual abstract both draw the current family range, −1.38 to +1.08 over
72 cells with interval limits reaching −2.29.

---

## 1. The claim under test

The abstract publishes, as the paper's headline:

> A within-authority estimate of −1.76 pp per 100 measures per 1,000 households
> halves under region-by-year fixed effects and, on controls fixed before
> delivery, is a precise null (+0.08 pp, p = 0.69, 95% CI [−0.30, +0.45]). …
> **The deepest effect its interval admits is 0.300 pp, below the 0.87 pp floor
> of the band pure definitional reclassification would produce** … on the
> cumulative-stock treatment definition the published rate registers less than
> the minimum mechanical reclassification local delivery implies.

Two numbers are load-bearing. The coefficient **+0.075** (se 0.191, p 0.694) and
the interval's lower limit **−0.300**, which Section 6.4 turns into the paper's
central falsification: *every reclassification floor above 0.300 pp lies outside
the interval, which includes the 0.87 pp floor.* The same bound is carried at
Highlights line 3, §6.2 (twice), §6.4 (three times), the Figure 5 caption, §7.1
and §9.

**The published number is a bound claim.** A bound must hold over the
specification family it names.

---

## 2. The derived candidate space

Levels were **not** supplied. They were obtained by executing UK-11's own
derivation: `attacks/envelope_check.py` parses `code/v2/a2_interval.py`, keeps
its module body up to and including `build_cell()`, and executes that prefix.
The four dimensions are therefore the paper's own, computed by the paper's own
code from the paper's own panel. `candidate_space.py` then formed the product,
audited the sources, and evaluated the statistic.

### Sources inspected

| File | sha256 (16) | Lines | Audit |
|---|---|---|---|
| `code/v2/a2_interval.py` | `d40123d9c02f0950` | 296 | audited |
| `code/v2/_common.py` | `d6f1e8232820e8b3` | 255 | audited |
| `code/v2/_sweep.py` | `13a4cf7c0b0a720f` | 118 | audited |
| `code/06_round2.py` | `42388f023e1aa814` | 1219 | audited |
| `code/03_analysis.py` | `08688701635f196b` | 334 | audited |
| `code/05_redteam.py` | `9ee64901a98905f9` | 994 | **not audited (L5)** — see §8 |

Fingerprints are as of the 2026-08-13 re-derivation. Two differ from the
2026-08-07 pass, for the reason set out in §0; the other four are unchanged.

### Dimensions

| Dimension | Levels | How derived |
|---|---|---|
| `D_controls` | 7 | every non-empty subset of the panel columns `a2_interval.py`'s `PRE_DETERMINED` rule selects: `region`, `imd_avg_score`, `hh_census2021`. A set containing `region` also switches the fixed effects from LA+year to LA+region×year, exactly as `build_cell()` does |
| `D_treatment` | 3 | panel columns beginning `cum_eco` or `eco_flow`, harmonised to 100 measures per 1,000 households and de-duplicated at 1e-10 by the code's own numerical test: `eco_flow`, `cum_eco_dec`, `cum_eco_per1000_lag` |
| `D_window` | 6 | every (a, b) pair of LILEE data years in the panel with b − a ≥ 3 |
| `D_weight` | 2 | `module_literal` on `WEIGHTS = [None, "hh_census2021"]` |

**Product = 7 × 3 × 6 × 2 = 252 cells. No exclusion rule was written for the
primary space; all 252 are admissible and all 252 were computable.**

The audit scanned all five audited sources for varying constructs no dimension
claims. **29 dismissal judgements** clear it, every one with a written reason
printed in `envelope_check.log`, and **zero constructs are left unclaimed**. The
count fell from the 34 of the 2026-08-07 pass because keying by construct rather
than by line collapses the judgements that had been written once per site of a
single level set, and drops the pins that had gone nowhere; the set of
constructs judged is unchanged apart from `WORD_NUM`, which gained a judgement
of its own. The dismissed material is the
possession-claim outcomes, the Monte Carlo and bootstrap replication loops, the
PDF-mining term lists, the LA boundary concordance, the dilution multiples, the
JSON field-name lists. Two dismissals are substantive and worth a reader's eye:
`06_round2.py:258` and `:558`, whose *full battery* arm adds the baseline
fuel-poverty term that §5.2 itself designates treatment-exposed, and which is
therefore outside an estimand defined as *controls fixed before delivery*.

### Three nested readings

The abstract says "controls fixed before delivery" (all 7 subsets); §5.2 says
the clean-controls specification *is* region×year plus IMD×year. Both were
evaluated, the second through a second space carrying one `out_of_universe`
rule. A third, tightest reading additionally fixes the treatment to the paper's
own headline lagged cumulative stock.

---

## 3. Validation: this is the paper's estimator on the paper's data

Two independent checks, both exact.

- **The published cell reproduces.** `D_controls=(imd_avg_score, region)`,
  `D_treatment=cum_eco_per1000_lag`, `D_window=(2019, 2024)`, `D_weight=None`
  → **b = +0.0755, se = 0.1913, p = 0.6935, 95% CI [−0.2996, +0.4505],
  N = 1,776, 296 clusters**. The manuscript publishes +0.075, 0.191, 0.694,
  [−0.300, +0.451].
- **The manuscript's own §6.4 concession reproduces.** §6.4 states that on the
  annual flow, inside the same control space over 2019–2024, the four lower
  limits are −1.012, −0.979, −0.928, −0.899. This harness returns **−1.0123,
  −0.9790, −0.9282, −0.8990** at those four cells.

---

## 4. True extremes over the derived space

### (a) Abstract's reading — all pre-determined control sets, 252 cells

| | Value | Winning cell |
|---|---|---|
| **min b** | **−4.9987** (se 1.1325, p 1.4e−05) | `hh_census2021` · `cum_eco_dec` · 2021–2024 · hh-weighted |
| max b | +2.7123 | `imd_avg_score` · `cum_eco_per1000_lag` · 2019–2022 · hh-weighted |
| **min L** (deepest effect admitted) | **−7.2185** | `hh_census2021` · `cum_eco_dec` · 2021–2024 · hh-weighted |
| max U | +4.2451 | `imd_avg_score` · `cum_eco_per1000_lag` · 2019–2022 · hh-weighted (the same cell as max b) |

Cells evaluated **252 of 252** admissible (252 in the product, 0 not computable).
97 of 252 are significantly negative at 5%; 92 have b ≤ −0.87.

The run also computes the far end of each interval statistic, and those ends are
recorded here for completeness rather than tabulated: min U = −2.7790 over this
family. Only one end of an interval bound carries a claim, the deepest effect
the data admit and the most positive they admit, so max L and min U are printed
nowhere in the paper and are not tabulated above. They are stated here because
someone re-running the code finds them, and a record that silently omits a
number the code produces is indistinguishable from one that is out of date.

Correction, this pass. The max-U row previously named
`hh_census2021`+`imd_avg_score` as the winning control set. That cell returns
U = +4.0853, not +4.2451. The value was right and the cell was not; the winning
cell is `imd_avg_score` alone, read from `wide/U/max/winning_cell` in
`envelope_check.json`. Appendix Table A8 of the manuscript already carried the
correct cell, so the manuscript needed no change.

### (b) §5.2's own definition of clean controls — region and IMD both present, 72 cells

| | Value | Winning cell |
|---|---|---|
| **min b** | **−1.3814** (se 0.4658, **p = 0.0033**) | `imd_avg_score`+`region` · `cum_eco_dec` · **2021–2024** · hh-weighted |
| max b | +1.0807 | `hh_census2021`+`imd_avg_score`+`region` · `cum_eco_per1000_lag` · 2019–2022 · hh-weighted |
| **min L** | **−2.2944** | `imd_avg_score`+`region` · `cum_eco_dec` · 2021–2024 · hh-weighted |
| max U | +1.9885 | `hh_census2021`+`imd_avg_score`+`region` · `cum_eco_dec` · 2019–2022 · hh-weighted |

Cells evaluated **72 of 72**. 8 of 72 significantly negative; 8 with b ≤ −0.87;
19 with L ≤ −0.87. The unclaimed far end of this family, on the same reasoning as
above, is max L = +0.2437.

Correction, this pass. The max-U row previously read "as max b". It is not the
max-b cell: max b sits at `cum_eco_per1000_lag` and returns U = +1.9177, while
+1.9885 is reached at the same control set with `cum_eco_dec`, whose point
estimate is the slightly smaller +1.0502 with the wider standard error 0.4787.
The value was right and the cell was not. Appendix Table A8 of the manuscript
already carried the correct cell, so the manuscript needed no change.

### (c) Tightest reading — §5.2's controls *and* the paper's headline lagged cumulative stock, 24 cells

| | Value | Winning cell |
|---|---|---|
| **min b** | **−1.1884** (se 0.3803, **p = 0.0020**) | `imd_avg_score`+`region` · `cum_eco_per1000_lag` · **2021–2024** · hh-weighted |
| **min L** | **−1.9338** | same |

4 of 24 significantly negative, all four with b ≤ −0.87.

### The window profile that carries it

Holding the paper's own controls and its own headline treatment, and varying
only the window the code enumerates:

| Window | unweighted b (p) | hh-weighted b (p) |
|---|---|---|
| 2019–2022 | +0.806 (0.033) | +1.033 (0.012) |
| 2019–2023 | +0.318 (0.273) | +0.445 (0.157) |
| **2019–2024 (published)** | **+0.075 (0.694)** | +0.129 (0.526) |
| 2020–2023 | +0.091 (0.744) | +0.229 (0.468) |
| 2020–2024 | −0.147 (0.388) | −0.114 (0.544) |
| **2021–2024** | **−0.963 (0.005)** | **−1.188 (0.002)** |

The published "precise null" is the mid-point of a monotone window profile whose
two ends are significant at 5% with opposite signs.

---

## 5. The star, measured

`ExtremeResult.star_comparison()` through the published base cell:

| Space | Star reaches | Star range | True range | Verdict |
|---|---|---|---|---|
| 252 cells | 15 (5.95%) | [−1.4041, +0.8059] | [−4.9987, +2.7123] | true min outside by **3.595**, true max outside by **1.906** |
| 72 cells | 10 (13.9%) | [−0.9633, +0.8059] | [−1.3814, +1.0807] | true min outside by **0.418**, true max outside by **0.275** |

**The published bound is not even a star extreme.** 0.300 pp is the lower limit
*at the base cell itself* — 1 of 252 cells, 0.40% of the space. The one-at-a-time
star that the paper did not run already reaches −1.404 (wide) and −0.963
(narrow), both deeper than the 0.87 pp floor the paper claims to exclude.

---

## 6. Comparison against the published bound

| | Published | True, over the derived space |
|---|---|---|
| Deepest effect the interval admits | **0.300 pp** | **7.219 pp** (252 cells) · **2.294 pp** (72, §5.2's own definition) · **1.934 pp** (24, + headline treatment) |
| Deepest coefficient | (+0.075 is the only one reported) | −4.999 · −1.381 · −1.188 |
| Relation to the 0.87 pp reclassification floor | *below* it, so the floor is excluded | *above* it under all three readings, so the floor is **not** excluded |

**The true extreme sits outside the published range, in the unfavourable
direction, under every reading including the most conservative one the
manuscript's own text supports.** It is not a marginal breach. At an admissible
cell the estimate is −1.19 to −1.38 pp with p ≤ 0.003, and its interval reaches
−1.93 to −2.29, so the interval **contains** the reclassification band
[0.87, 3.88] rather than sitting clear of it. Section 6.4's conclusion — *the
published local rate registers less than the minimum mechanical reclassification
local delivery would generate* — reverses at that cell.

The manuscript already conceded this arm once, for the annual flow (§6.4:
"It does not hold for the annual flow"), and retreated to *"It holds for the
cumulative stock, the treatment used throughout."* **That retreat is also
false.** The concession varied the treatment while holding the window at
2019–2024; varying the window instead, on the cumulative stock, breaks it.

---

## 7. Is the deepest cell a real effect, or selection over cells?

Answered honestly, because it cuts both ways. `attacks/envelope_null.py` runs
the paper's own zero-effect construction (LA+year fitted values, σ = 1.0344,
seed 0, 200 replications, no treatment effect) over the same families.

| Family | Observed min b | Zero-effect min b, mean (worst of 200) | Reps at least that deep |
|---|---|---|---|
| 72 cells (§5.2 definition) | −1.381 | −0.784 (−2.062) | **9.5%** |
| 24 cells (+ headline treatment) | −1.188 | −0.377 (−1.260) | **0.5%** |

| Family | Observed min L | Zero-effect min L, mean | Reps at least that deep |
|---|---|---|---|
| 72 cells | −2.294 | −2.164 | **36.5%** |
| 24 cells | −1.934 | −1.187 | **3.5%** |

Read plainly:

1. **The bound claim fails regardless.** A bound must hold family-wide; no
   multiplicity correction can rescue a sentence that says *the deepest effect
   the interval admits is 0.300 pp* when an admissible cell's interval admits
   1.93 pp.
2. **Within the paper's own headline treatment the depth is not selection
   noise** — 0.5% of zero-effect replications reach it.
3. **Across the wider 72-cell family the deepest lower limit is close to what a
   zero effect produces anyway** (36.5%), which is exactly why a max-over-cells
   lower limit should never have been published as a bound in the first place,
   in either direction.
4. **Caveat against my own reading:** this null is the paper's own and uses
   independent normal noise. Real within-authority serial correlation would
   widen it, so the 0.5% and 3.5% figures are, if anything, optimistic. They do
   not touch points 1 and 2.

---

## 8. Why the paper did not catch this

The evidence was already in the workspace. `code/v2/a2_interval.py` enumerates
these same 252 cells and `results/v2_a2.json` records the deepest lower limit at
**−7.218**. It was never used, because A2's admissibility gate asked a
*max-over-252-cells* statistic to satisfy a threshold calibrated for a *single*
interval (`WEAK = 0.60`): under its own zero-effect control the max reached
2.31, the gate failed, and the attack was recorded as
`UNTESTED (attack inadmissible)`. A mis-specified gate retired a correct
finding. The gate, not the sweep, was wrong.

The published robustness is one-at-a-time from the base cell, and the window was
the dimension never varied.

---

## 9. What the manuscript must now carry

**Abstract** (replacing the third and fifth sentences of the current abstract):

> A within-authority estimate of −1.76 pp per 100 measures per 1,000 households
> halves under region-by-year fixed effects and, at the specification we
> designate the headline, is +0.08 pp (p = 0.69, 95% CI [−0.30, +0.45]); that
> interval is not a bound on the specification family, because over the 72
> admissible clean-controls cells our own registered space enumerates the
> coefficient runs from −1.38 pp (p = 0.003, at contemporaneous cumulative
> stock, 2021 to 2024, household-weighted) to +1.08 pp and the deepest effect
> any admissible interval admits is 2.29 pp, so we withdraw the claim that the
> interval lies clear of the 0.87 pp reclassification floor.

**Consequential edits, all in the same direction:**

- Highlights line 3 — delete; it states the withdrawn bound.
- §6.2 (two occurrences) — "rules out any reduction deeper than 0.300 pp" must
  become the family range with its winning cell.
- §6.4 — the exclusion result is withdrawn. The retreat sentence *"It holds for
  the cumulative stock, the treatment used throughout"* must go: it fails at
  window 2021–2024 on both cumulative-stock definitions.
- Figure 5 caption — "The clean-controls null lies entirely above the
  reclassification band" is false as drawn; the figure needs the family range.
- §7.1 and §9 — same bound, same withdrawal.
- "precise null" as a description of the specification family cannot stand: 8 of
  72 cells are significantly negative and the coefficient spans −1.38 to +1.08.
  It is accurate only of the single published cell, and must be qualified as
  such.

---

## 10. What this check cannot see

Restating the module's stated blind spots as they apply here.

- **L1** Only the six files above were parsed. `code/01_download.py`,
  `code/02_clean.py`, `code/04_figures.py` and the other `code/v2/a*.py` attacks
  were not.
- **L2** Dimensions varied by editing a file between runs are invisible.
- **L3** All three of `D_controls`, `D_treatment`, `D_window` are
  runtime-derived and flagged as such.
- **L4** Continuous parameters are enumerated only where the code names them.
- **L5** `code/05_redteam.py` could not be audited: **`candidate_space.py`
  raises `TypeError`, not `DiscoveryError`, on it.** Module-level `hdr = None`
  (line 914) is consumed as `range(hdr + 1, ...)` at lines 639 and 925, and
  `_resolve`'s `BinOp` branch does `a + b` unguarded. This is a bug in the
  shared tool and should be fixed there (wrap the arithmetic and raise
  `DiscoveryError`). The file was scanned by hand with the resolver patched: its
  28 constructs are possession outcomes, quantile grids, event-study leads, the
  dilution grid and PDF-mining lists — none is a specification of this
  coefficient.
- **L6** Dimensions realised by mutating global state are invisible.
- **One level known to be missing.** `code/03_analysis.py:104` constructs
  `eco_flow_per1000_lag`, a *lagged annual flow* treatment that is not a column
  of `analysis_panel.csv` and therefore never enters `D_treatment`. Adding it
  would widen the space, not narrow it.

**The count of 252 is a lower bound on the true specification space.**
