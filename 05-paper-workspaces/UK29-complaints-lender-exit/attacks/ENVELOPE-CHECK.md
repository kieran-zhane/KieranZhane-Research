# UK-29 envelope check, stage 1: what the pipeline actually varies

Probe run 8 August 2026 with `_shared-tools/candidate_space.py`, script
`code/v2/envelope_probe.py`. This stage enumerates; it does not evaluate, and nothing here
may be quoted as an extreme.

## Why this paper needed the probe most

The abstract carries an odds ratio of 6.50 weakened to 3.12 "under the least favourable
pre-specified cut", and that phrase is a claim about a space. A least-favourable cut is
only meaningful relative to an enumerated family, so the family has to exist in the code
before the claim can stand.

## What the audit found

Seventeen varying constructs across `uk29lib.py`, `02_headline.py` and `03_attack.py`.
Almost none is a specification choice for the headline:

| construct | levels | reading |
| --- | --- | --- |
| horizon `h` (03_attack.py:162, 192, 197) | 0 to 5 | the one genuine specification dimension |
| `FAILED_LENDERS` (uk29lib.py:363) | 13 | the event set, an input rather than a choice |
| `PERIOD_ORDER` (uk29lib.py:31) | 18 years, 2 halves | the panel's time index |
| `NPERM` loop (02_headline.py:130) | 2000 | permutation draws, resampling not specification |
| `method`, `maxiter` (02_headline.py:96) | 2, 3 | optimiser settings for the logit fit |
| `sheet_name`, `header` (uk29lib.py:153) | 3, 2 | spreadsheet parsing arguments |
| `FOS_STOP`, `out` dicts | 6, 14, 2 | a stop-word set and two results-object schemas |

## The finding of this stage

The pipeline varies ONE dimension that bears on the headline: the horizon. The
least-favourable cut the abstract invokes is therefore a minimum over a horizon sweep, not
over a product space of specification choices, and the manuscript must say which it means.
Every other lever that a reader would expect to matter, the exit definition, the intensity
normalisation, the risk-set construction, is fixed in code rather than swept.

That is the same shape as UK-26: a paper whose robustness language implies a family, and a
pipeline that enumerates a line.

## Not done at this stage

The odds ratio has NOT been evaluated across the horizon sweep here, so no minimum,
maximum or winning cell is recorded and the gate will report this check as having
established nothing. It skips rather than passes, which is correct: a file with no
extremes clears nothing.
