# UK-2 — When the Spark Spread Kills

**Working title:** *"When the Spark Spread Kills: Predicting Energy-Supplier Failure from Public Market Data"*

**Pillar:** P1/P2 (climate/transition → credit; methods) · **Phase:** 1 · **Primary target:** Energy Economics

**Stage gate:** G3 in progress — G2 confirmed (audit: CONFIRM WITH CORRECTIONS, Rev 2 applied), manuscript agent running

## Gap

The ~30 GB supplier failures of 2021–22 exist only as case studies; no predictive early-warning literature links public market data to supplier distress — price forecasters and credit economists don't co-author.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| Ofgem licensed-supplier register (2015–2025 census) | Open |
| Elexon settlement data (spark-spread / cap-vs-wholesale features) | Open (API key required for some endpoints — see protocol) |
| Companies House supplier accounts (iXBRL) | Open |

## Target journal ladder

Energy Economics → International Journal of Forecasting → IRFA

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

Note: this workspace also carries its own `requirements.txt` (pinned venv) and `.venv/` per the pipeline agent's build — see the shared stack note at the workspace root [`requirements.txt`](../requirements.txt).

## Governing documents

- Portfolio entry: [`UK-FIRST-PORTFOLIO.md`](../../04-research-proposals/UK-FIRST-PORTFOLIO.md) §5, UK-2
- Production protocol: [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md)
- Orchestration / dispatch board: [`ORCHESTRATION.md`](../ORCHESTRATION.md)
