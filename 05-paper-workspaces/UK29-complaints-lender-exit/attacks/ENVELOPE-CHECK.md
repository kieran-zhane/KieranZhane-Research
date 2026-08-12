# UK-29 envelope check: the abstract's weakened figure against the space the code varies

Stage 1 (probe) run 8 August 2026; stage 2 (evaluation) run 12 August 2026, both with
`_shared-tools/candidate_space.py` v1.0. Stage-2 script `code/v2/10_envelope.py`, console
log `code/v2/envelope.log`, machine output `code/v2/envelope.json`. Deterministic: the
statistic is a maximum-likelihood refit per cell with no random draws. Reproduction guard:
the five cells the pipeline itself computed (h = 0 to 4) reproduce `results/attack.json`
to 1e-6 before any extreme is reported (observed differences 0.0).

CLAIM UNDER TEST. The abstract carried an odds ratio of 6.50 weakened to 3.12 "under the
least favourable pre-specified robustness cut". A least-favourable cut is a claim about a
space, so the space has to be derived from the code before the claim can stand.

## Stage 1: what the pipeline actually varies

Seventeen varying constructs across `uk29lib.py`, `02_headline.py` and `03_attack.py`.
Exactly ONE bears on the headline: the horizon `h`, swept by literal loops in
`03_attack.py` (the odds-ratio ladder at line 162, `range(0, 5)`; the event-time
trajectory at line 197, `range(0, 6)`; the uphold companion at line 212, `range(0, 4)`;
the line-192 loop bounds itself at runtime and does not resolve statically). Every other
construct was dismissed with a recorded reason, each judged an input, an index, a
resampling count, an optimiser or parser setting, or a results-object schema rather than
a specification choice: `FAILED_LENDERS` (the Stage-0 event roster, an input to the
estimand), `PERIOD_ORDER` and its comprehension iterables (the panel's time index),
`NPERM` and `ndraw` (permutation draw counts), `method` and `maxiter` (optimiser
settings), `sheet_name` and `header` (spreadsheet parsing), `FOS_STOP` and `MONTHS`
(parser vocabularies), `ctrl` and `value_col` (attack 2's sub-analyses of different
statistics), `out`, `ppi`, `order`, `ignore_index` (results-object schemas and frame
plumbing). All eighteen recorded judgements are printed in `envelope.json`.

The consequence, recorded before evaluation: the least-favourable cut the abstract
invoked is a minimum over a HORIZON LINE, not over a product space of specification
choices. The exit definition, the intensity normalisation and the risk-set construction
are fixed in code and never swept, so no product-space envelope exists for this paper and
none can be claimed. The derived space is the union of the code's own `h` loops:
D_horizon = 0, 1, 2, 3, 4, 5, six cells, all admissible, all six computable (the
pipeline's own ladder floor of 4 events binds nowhere: the sixth cell keeps 7 events).

## Stage 2: true extremes over the derived space

The statistic is the pipeline's own ladder cell, replicated exactly: the case-control
odds ratio for verified exit per one within-period standard deviation of log
window-adjusted complaints intensity, cases the exiter rows at horizon h, controls all
rows of never-exiting firms, firm-clustered logit.

| quantity | statistic | published bound | true extreme | winning cell | cells | coverage |
| --- | --- | --- | --- | --- | --- | --- |
| verified-exit odds ratio per sd of log intensity | minimum over the derived space | 3.12 quoted as the weakest figure (abstract; ladder rung h = 4) | 1.71 | D_horizon=5 (7 events, 2,558 rows) | 6 | 6 of 6 |
| verified-exit odds ratio per sd of log intensity | maximum over the derived space | 7.91 (Table 2, rung h = 1) | 7.91 | D_horizon=1 (12 events, 2,563 rows) | 6 | 6 of 6 |

Full precision: minimum 1.705957 at D_horizon=5 (beta 0.5341, firm-clustered SE 0.2872,
Wald p = 0.063, 95 per cent interval 0.97 to 3.00, 7 events on 2,558 rows); maximum
7.914650 at D_horizon=1 (12 events on 2,563 rows). True range 1.71 to 7.91 over the six
cells. Cells evaluated 6 of 6; skipped 0. Per-cell values: 6.61, 7.91, 5.43, 4.94, 3.12,
1.71 at D_horizon = 0 to 5.

## Comparison with the published bound

The published 3.12 is the minimum over the pre-specified ladder rungs h = 0 to 4 only, a
sub-line of the line the code itself sweeps: the trajectory loops reach a sixth cell that
the odds-ratio ladder never evaluates, and at that cell the odds ratio is 1.71 on the 7
events whose histories reach six returns back, below the published minimum by 1.41, below
that cell's own 7-event detectability floor of 2.88, and with an interval spanning one.
The 3.12 therefore cannot be described as the least favourable figure the pipeline's own
sweep produces; it is the strictest PRE-SPECIFIED rung. The manuscript now says which it
means everywhere the number appears: 3.12 is scoped to the pre-specified timing ladder,
and the envelope minimum 1.71 is printed beside it with its winning cell.

Composition caveat, stated in both directions: the sixth cell keeps only the 7
longest-history events (the ladder's h = 3 and h = 4 rungs already drop Wonga at 11), so
part of the fall from 3.12 to 1.71 may be composition rather than decay; the design
cannot separate the two at 7 events, and the cell is underpowered (floor 2.88). Neither
reading rescues a least-favourable description of 3.12.

## What survives, reported with equal prominence

Every pre-specified ladder rung (h = 0 to 4) keeps a point estimate above its own
detectability floor with coefficient permutation p at or below 0.0015. The envelope does
not overturn the ladder; it bounds the claim the ladder can carry: the demonstrated lead
is the pre-specified sweep's, at least two years before the exit year on 11 events, and
the code's own sweep shows the signal is no longer distinguishable from noise six returns
back at this design's resolution.

## Limitations

The space is derived from the three sources named in `envelope.json` with sha256
fingerprints; dimensions varied in other files, edited between runs, or realised through
global state are invisible (L1, L2, L6). Continuous parameters are enumerated only at the
values the code names (L4). The space is a lower bound on the true specification space;
in particular the fixed exit definition, intensity normalisation and risk-set
construction are single points, not tested dimensions, and the paper must not claim
robustness over them. Levels, provenance, the eighteen dismissals and the full tool
report are in `code/v2/envelope.json`.
