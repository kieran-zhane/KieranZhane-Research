# UK-2, backward-priced revenue rigidity and energy-supplier failure

**Title:** Backward-Priced Revenue Rigidity and Energy-Supplier Failure in Great Britain: Evidence from a Verified Census of 56 Failures, 2016 to 2025

**Pillar:** P1/P2 (climate/transition to credit; methods) · **Phase:** 1 · **Primary target:** Energy Policy

**Stage gate:** revised against the adversarial-protocol-v2 adjudication (`attacks/V2-ADJUDICATION.md`); the eight required changes are applied.

Note on the earlier framing. This paper was previously carried under a causal working title and an early-warning, predictive framing, and targeted at Energy Economics. All three were withdrawn: the design is an observational population-hazard association, the only lagged content is within-episode (Section 6.5 of the manuscript), and the target is Energy Policy.

## Gap

The ~30 GB supplier failures of 2021 to 2022 exist only as case studies. There is no peer-reviewed estimate of the failure-hazard gradient in the cap's wholesale-allowance shortfall, no formal test of whether the margin or the price level is the state variable, and no citable verified event census with a defensible at-risk denominator.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| Ofgem licensed-supplier register (2015 to 2025 census) | Open |
| Elexon settlement data (spark-spread / cap-vs-wholesale features) | Open (API key required for some endpoints, see protocol) |
| Companies House supplier accounts (iXBRL) | Open |

## Target journal ladder

Energy Policy, then Utilities Policy, then The Energy Journal

## Folder structure

```
UK02-supplier-failure/
├── manuscript/     # MANUSCRIPT.md (working draft) → .docx (journal-formatted, produced at submission-readiness)
│                   # visual-abstract.(py|png)
├── code/           # numbered pipeline: 01_download.py, 02_clean.py, 03_analysis.py, 04_figures.py
│                   # every figure in the paper is reproducible by: python code/04_figures.py
├── data/
│   ├── raw/        # download manifests + small licence-permitting files only
│   └── processed/  # intermediate parquet/csv (gitignored if large)
├── figures/        # Figure_1.png … numbered, captioned in manuscript; 300 dpi; SI units
├── references/     # verified.csv (the citation audit log)
└── RESULTS.md      # every computed result with the command that produced it
```

Note: this workspace also carries its own `requirements.txt` (pinned venv) and `.venv/` per the pipeline agent's build, see the shared stack note at the workspace root [`requirements.txt`](../requirements.txt).

## Governing documents

- Portfolio entry: [`UK-FIRST-PORTFOLIO.md`](../../04-research-proposals/UK-FIRST-PORTFOLIO.md) §5, UK-2
- Production protocol: [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md)
- Orchestration / dispatch board: [`ORCHESTRATION.md`](../ORCHESTRATION.md)
