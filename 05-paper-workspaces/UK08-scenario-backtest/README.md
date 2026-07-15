# UK-8 — The First Backtest, UK Edition

**Working title:** *"The First Backtest, UK Edition: Did Climate Scenarios Predict the Energy Crisis's Credit Toll?"*

**Pillar:** P1 (climate/transition → credit) · **Phase:** 2 · **Primary target:** Journal of Financial Stability

**Stage gate:** G3 in progress — G2 confirmed (audit: CONFIRM WITH CORRECTIONS, Rev 2 applied), manuscript done, reference verification running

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

Journal of Financial Stability → Energy Economics → Climate Policy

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
