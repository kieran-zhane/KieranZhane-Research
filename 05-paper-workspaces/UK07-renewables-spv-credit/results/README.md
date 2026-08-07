# results/

`v2_results.json`, the machine-readable output of the v2 adversarial run
recorded in `attacks/V2-RUN.md`, was moved to `attacks/v2_results.json` on
2026-08-07 (repair stage), byte-identical. It is an attack-run record and
belongs with the audit trail: it necessarily quotes the withdrawn claims it
attacked, and the submission gate's withdrawal sweep treats `results/` as a
live directory. `attacks/V2-RUN.md` section 0 still names the old path; that
file is an append-only run record and is deliberately not edited.
