# UK-8 — The First Backtest, UK Edition

**Working title:** *"The First Backtest, UK Edition: Did Climate Scenarios Predict the Energy Crisis's Credit Toll?"*

**Pillar:** P1 (climate/transition → credit) · **Phase:** 2 · **Primary target:** Journal of Banking Regulation (set by the v2 adjudication ladder, 2026-08-06; formerly Journal of Financial Stability)

**Stage gate:** Rev 5 repair applied 2026-08-07 — the v2 adjudication OVERTURNED the Rev 4 headline (pooling artefact; see `attacks/V2-ADJUDICATION.md` and `RESULTS.md` §13); manuscript reframed around the within-class result, the pre-shock placebo and the derived specification space

## Gap

Climate stress tests are never validated; the 2021–23 crisis is a realized disorderly-transition mini-scenario. The Bank of England's CBES (2022) published sectoral loss projections that have never been confronted with outcomes.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| Bank of England CBES (2022) sectoral loss projections | Open |
| NGFS scenario data | Open |
| Insolvency Service quarterly insolvencies by SIC industry/region | Open |
| ONS input-output tables (energy-intensity mapping) | Open |

## Target journal ladder

Journal of Banking Regulation → International Review of Financial Analysis → Journal of Financial Regulation and Compliance (per the v2 adjudication section 7; the pre-adjudication ladder was Journal of Financial Stability → Energy Economics → Climate Policy)

## Folder structure

```
UK08-scenario-backtest/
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

Note: this workspace also carries its own `requirements.txt` (pinned venv) and `.venv/` per the pipeline agent's build — see the shared stack note at the workspace root [`requirements.txt`](../requirements.txt).

## Governing documents

- Portfolio entry: [`UK-FIRST-PORTFOLIO.md`](../../04-research-proposals/UK-FIRST-PORTFOLIO.md) §6, UK-8
- Production protocol: [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md)
- Orchestration / dispatch board: [`ORCHESTRATION.md`](../ORCHESTRATION.md)
