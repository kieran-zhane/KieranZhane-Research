# UK-26 envelope check, stage 1: what the pipeline actually varies

Probe run 8 August 2026 with `_shared-tools/candidate_space.py`, script
`code/v2/envelope_probe.py`. This stage enumerates the specification space; it does not
yet evaluate the statistic over it, and nothing here may be quoted as an extreme.

## The finding of this stage

The audit found FOUR varying constructs across `common.py` and `03_attack_cessation.py`,
and only two of them are specification choices:

| construct | levels | status |
| --- | --- | --- |
| `METRICS` (common.py:64) | avg_days, pct_late | a specification choice |
| `cutoff_mode` (03_attack_cessation.py:74) | event, and its alternative | a specification choice |
| `_SECTIONS` (common.py:76) | 21 | a SIC division-to-section map, not a choice |
| 200-draw loop (common.py:136) | 200 | resampling, not specification |

So the derived space is two dimensions and four cells.

## What this paper fixes rather than varies, which is the substantive point

Four thresholds govern the surviving finding, that failed reporters go silent rather than
file a deteriorating return, and every one is a single constant the pipeline never sweeps:

    SILENCE_DAYS           = 365   common.py:58
    DUTY_ESTABLISHED_DAYS  = 550   common.py:59
    COHORT_DAYS            = 366   common.py:57
    MIN_CONTROLS           = 5     common.py:56

Each is consumed directly by `03_attack_cessation.py` at lines 123, 127, 130, 132 and 136.
None appears in any loop, grid or configuration list.

This is the defect UK-22's register named as "a threshold chosen rather than derived": one
point on a continuum the pipeline could sweep and does not. It means the paper has no
robustness envelope over its own decisive thresholds, and therefore may not claim one. The
28-of-55 silence count and the 0.273 control rate are single-cell results, and the
manuscript must say so rather than implying they survive a family of choices.

## Not done at this stage

The statistic has NOT been evaluated over the four cells, so no minimum, maximum or
winning cell is recorded here and the gate will correctly report the envelope check as
having established nothing about extremes. Completing it requires re-running the matched-set
construction under each cell, which is the next step and is not a repair to prose.
