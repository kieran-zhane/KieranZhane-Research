# UK-26 envelope check (protocol v2, shared tool)

Stage 1 (the probe) run 8 August 2026; stage 2 (the evaluation) run 12 August
2026 by the ANALYST and re-run 13 August 2026 under the enumerator's new
inert-dimension guard, whose refusal is adjudicated in Section 4a and which
changed no reported number. Tool: `_shared-tools/candidate_space.py` v1.0. Code:
`code/v2/envelope_probe.py` (stage 1), `code/v2/envelope_check.py` (stage 2).
Machine output: `code/v2/_envelope.json`. Log: `code/v2/envelope.log`.
Deterministic throughout: the only stochastic element is the silence
simulation, which draws from the pipeline's own seeded generator (SEED=0)
inside every cell.

## 1 The claim under measurement

The abstract's surviving statistic is the group-level silence comparison: 28
of 55 failed groups (0.509) filed nothing in the year before their first
event, against a pooled matched-control silence rate of 0.273, a pooled risk
ratio of 1.87. This check measures that statistic over the specification
space the paper's own pipeline varies, and records what that space can and
cannot bound.

## 2 The space, derived from the paper's own code

The audit of `code/common.py` (sha256 120a431a993ad268) and
`code/03_attack_cessation.py` (sha256 52c1d12cd167d85b) found FOUR varying
constructs, of which two are specification choices; the other two are
dismissed with recorded reasons (a fixed SIC 2007 division-to-section
concordance at common.py:76, and the 200-iteration fixed-point solver inside
`sign_mde` at common.py:136). Hand-written level lists are refused by the
tool; every level below is read off the pipeline source.

| dimension | levels | provenance |
|---|---|---|
| D_metric | avg_days, pct_late | common.py:64 `METRICS` (module_literal) + 03_attack_cessation.py:76 loop (for_loop_levels) |
| D_cutoff | event, last_filing | 03_attack_cessation.py:74 and :89 `cutoff_mode=` (keyword_literals) + common.py:186 default (arg_default) |

Product 2 x 2 = 4 cells. No exclusion rule fired: all 4 admissible, all 4
evaluated (coverage 100 per cent). A one-at-a-time star through the frozen
base cell reaches 3 of the 4 cells.

## 3 Validation gate, passed before enumeration

The evaluation machinery is `code/v2/silence.py`, whose reproduction of the
paper's published silence cells is proven by `code/v2/01_verify_silence.py`
(6 of 6 cells exact against `results/redteam_fixes.json`). The published
carrier cell was re-proven inside this run before enumeration: k 28, n 55,
share 0.509091, pooled control rate 0.272898, pooled risk ratio 1.865501,
Newcombe difference lo +0.107838 and hi +0.363361, simulation p 0.0000, each
equal to the published value to 6 decimal places (`_envelope.json`,
`validation_gate`).

## 4 RESULT: extremes over the full derived space (gate harvest)

MACHINE-READABLE EXTREMES:

| quantity | statistic | published bound | true extreme | winning cell | cells | coverage |
|---|---|---|---|---|---|---|
| silent-at-first-event share, minimum | group-level failed silent share k/n | 0.509 | 0.509 | D_metric=avg_days, D_cutoff=event; identical in all four cells | 4 | 1.000 |
| silent-at-first-event share, maximum | group-level failed silent share k/n | 0.509 | 0.509 | D_metric=avg_days, D_cutoff=event; identical in all four cells | 4 | 1.000 |
| pooled control silence rate, minimum | pooled matched-control silence rate | 0.273 | 0.273 | D_metric=avg_days, D_cutoff=event; identical in all four cells | 4 | 1.000 |
| pooled control silence rate, maximum | pooled matched-control silence rate | 0.273 | 0.273 | D_metric=avg_days, D_cutoff=event; identical in all four cells | 4 | 1.000 |
| pooled risk ratio, minimum | failed share over pooled control rate | 1.87 | 1.87 | D_metric=avg_days, D_cutoff=event; identical in all four cells | 4 | 1.000 |
| pooled risk ratio, maximum | failed share over pooled control rate | 1.87 | 1.87 | D_metric=avg_days, D_cutoff=event; identical in all four cells | 4 | 1.000 |

Per-cell values (full precision in `_envelope.json`):

| cell | share | pooled control rate | pooled risk ratio |
|---|---|---|---|
| D_metric=avg_days, D_cutoff=event | 0.509091 | 0.272898 | 1.865501 |
| D_metric=avg_days, D_cutoff=last_filing | 0.509091 | 0.272898 | 1.865501 |
| D_metric=pct_late, D_cutoff=event | 0.509091 | 0.272898 | 1.865501 |
| D_metric=pct_late, D_cutoff=last_filing | 0.509091 | 0.272898 | 1.865501 |

The envelope over the derived space is DEGENERATE: every quantity takes the
same value in every cell, so minimum equals maximum equals the published
value, and the winning cell is every cell (the table names the first). The
reason is structural and was verified two ways: by AST, neither `METRICS`
nor `cutoff_mode` reaches the silence leg (the metric selects the D_ column
of the deterioration legs; the cutoff mode selects the control cutoff inside
`build_matched_sets`; the silence leg consumes the filing calendar, the
event dates, the cohort window and the sector map); and by measurement, one
fresh recomputation per cell returned identical values to 12 decimal places.

### 4a The inert-dimension guard, and why this degeneracy is genuine

Re-run on 13 August 2026 against the current shared enumerator, this check
raised `InertDimensionError` on both dimensions, as it should: the tool now
refuses any dimension that never moves the statistic, because it cannot tell
a DEAD BRANCH (the statistic compares against a level the dimension never
takes, and the space silently collapses, as UK-22's `tier_A_only` did) from a
GENUINE DEGENERACY (the levels are real and consumed, and this quantity does
not depend on them). The refusal was adjudicated, not silenced, and the
adjudication is a positive test rather than an assertion.

The discriminator is whether the pipeline itself moves under the levels. Each
of the four cells is a cell the pipeline actually ran and recorded, and each
wrote a deterioration statistic: the two `D_cutoff=last_filing` cells to
`results/headline.json` (`metrics[m].headline`), the two `D_cutoff=event`
cells to `results/attack_cessation.json` (`naive_event_cutoff[m]`). Those
four records are four distinct records, not one repeated:

| cell | share exceeding control median | mean placement |
|---|---:|---:|
| D_metric=avg_days, D_cutoff=event | 0.527273 | 0.522280 |
| D_metric=avg_days, D_cutoff=last_filing | 0.545455 | 0.516664 |
| D_metric=pct_late, D_cutoff=event | 0.527273 | 0.545136 |
| D_metric=pct_late, D_cutoff=last_filing | 0.490909 | 0.530590 |

Four distinct witnesses of four. Holding the other dimension fixed, moving
`D_metric` moves the pipeline (0.545455 against 0.490909 at `last_filing`)
and moving `D_cutoff` moves the pipeline (0.490909 against 0.527273 at
`pct_late`). Both levels of both dimensions are therefore consumed by real
code on real data, which is exactly what a dead branch is not. The run
aborts if this test fails, so the acknowledgement cannot be reached by a
space whose levels are dead.

What remains is the structural reason the silence leg cannot see them.
`silence.silence_cell`, whose reproduction of the published cells is proven
by `01_verify_silence.py`, takes no metric argument of any kind: a
per-filing-timeliness metric cannot enter a statistic computed from whether a
filing exists at all. And the silence leg never calls `build_matched_sets`:
it assembles controls directly from the control pool by duty, cohort and
sector and evaluates both sides at the event date, so there is no matched-set
cutoff for `cutoff_mode` to select. The acknowledgement passed to
`extremes(inert_ok=...)` records both reasons verbatim and they are stored in
`_envelope.json` under `inert_dimensions`.

The degeneracy is therefore the finding, and it is the finding that motivates
Section 5: the two choices the pipeline does vary cannot touch this
statistic, so the derived space certifies robustness against nothing that
matters to it, and the thresholds that do matter are outside every derivable
space.

## 5 What the derived space does NOT contain, which is the substantive point

Four thresholds govern the surviving statistic, and every one is a single
constant the pipeline never sweeps:

    SILENCE_DAYS           = 365   common.py:59
    DUTY_ESTABLISHED_DAYS  = 550   common.py:60
    COHORT_DAYS            = 366   common.py:57
    MIN_CONTROLS           = 5     common.py:56

Each is consumed directly by `03_attack_cessation.py` at lines 123, 127,
130, 132 and 136. None appears in any loop, grid or configuration list, so
under limitation L4 none is a dimension of any derivable space: the derived
envelope cannot bound variation over them, and the design as coded cannot
either. The 28-of-55 silence count and the 0.273 pooled control rate are
therefore single-cell results with respect to these thresholds, and the
manuscript says so rather than implying they survive a family of threshold
choices.

Two of the four were varied by the registered v2 attack A4, whose cut space
is the attack's own 648-cell grid (registered in ATTACK-REGISTER-V2.md, not
derived by this tool): silence window 183, 365 and 548 days and duty
threshold 550 and 730 days, crossed with five attack-defined dimensions
(de-duplication, control pool, matching rule, tenure floor, event-date
shift). Its adjudicated result (V2-ADJUDICATION.md): pooled risk ratio 1.55
to 2.94 over the 648 cells, with seven cells, all sector-matched-events
cells at the 548-day window with the 30-day shift, carrying difference
intervals that cover zero, so A4's registered condition fired and the
superlative "least favourable defensible cut" was withdrawn. COHORT_DAYS and
MIN_CONTROLS vary nowhere, in the pipeline or in any attack.

## 6 Reading, honest in both directions

The derived-space evaluation certifies exactly this: the published silence
numbers do not depend on the two specification choices the pipeline itself
varies. It certifies nothing about threshold robustness, because the
thresholds are outside every space this tool can derive from this code; the
A4 attack bounds two of them on its own grid and found the corner where the
difference interval reaches zero. The manuscript carries the degenerate
envelope with its winning cell, the single-cell status of the thresholds,
and the A4 range, and claims no envelope it does not have.
