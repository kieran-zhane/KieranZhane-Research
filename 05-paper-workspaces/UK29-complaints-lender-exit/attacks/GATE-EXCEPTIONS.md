# UK-29 verified gate exceptions

One entry per line, format `- check | file:line | evidence`. Each is printed on
every gate run and reported stale if its finding stops firing.

- withdrawal | results/v2_results.json:481 | This line is the v2 attack run's own record OF the withdrawn description, not a live restatement of it: the JSON path is documentation_contradictions.least_favourable_description.fact (needs_no_attack: true, two lines below), machine-written by code/v2/99_assemble.py on 2026-08-07 as the finding that forced the withdrawal now listed in attacks/WITHDRAWN.txt. Rewriting the stored adversarial record would corrupt the audit trail the adjudication (attacks/V2-ADJUDICATION.md section 4.1) cites by these words. The abstract itself no longer carries the phrase (manuscript/MANUSCRIPT.md:13 now reads "On the strictest rung of the pre-specified timing ladder").
