# audit/ -- the frozen record of the superseded run

Nothing in this directory was edited. It holds the machine artefacts of runs
whose claim set has since been cut, and it is audit trail rather than live
claim, which is why it sits here and not in `results/`.

| file | what it is |
|---|---|
| `g2_run.log` | the printed transcript of the G2 pipeline run that produced `results/*.json` |
| `stage0_run.log` | the printed transcript of the Stage 0 identification gate |
| `v2_results.json`, `v2_parts/` | the protocol v2 attack run, round 2, machine output, read by `attacks/V2-RUN.md` |
| `v2_results_run1.json`, `v2_results 2.json` | the earlier round, kept because nothing from it was destroyed |

These transcripts contain the withdrawn language of the earlier claim set as it
was computed and printed. That language is retired; the numbers it was printed
beside are the record of computations that were performed, and the register's
own instruction is that a computation may stand while the claim built on it is
withdrawn. `attacks/WITHDRAWN.txt` carries the list and the reasoning.

The estimation outputs the manuscript actually cites, and the envelope, remain
in `results/`.
