# UK-10 — BritCredit

**Working title:** *"BritCredit: An Open Benchmark for SME Default Prediction from National Registers"*

**Pillar:** P2 (methods) · **Phase:** 2 · **Primary target:** EJOR

**Stage gate:** G0 — queued on shared infrastructure

## Gap

There is no open, large-scale SME default benchmark anywhere — credit ML papers recycle stale Kaggle sets, and the reproducibility critique is now referee-standard. The UK is the only G7 economy whose full company-accounts filing set (iXBRL) and event-dated insolvency record (Gazette) are both open — the ingredients for the first national-universe benchmark.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| Companies House iXBRL bulk accounts (~2M SMEs) | Open |
| The Gazette insolvency notices / API (default labels) | Open |

Queued behind the shared Companies House + Gazette insolvency-event infrastructure (feeds UK-6, UK-9, UK-10) — see [`ORCHESTRATION.md`](../ORCHESTRATION.md).

## Target journal ladder

EJOR → International Journal of Forecasting → Decision Support Systems. Why it wins: infrastructure the field then cites; feeds UK-1, UK-6, UK-9, UK-M1–M3.

## Folder structure

```
UK10-britcredit-benchmark/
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

## Governing documents

- Portfolio entry: [`UK-FIRST-PORTFOLIO.md`](../../04-research-proposals/UK-FIRST-PORTFOLIO.md) §6, UK-10
- Production protocol: [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md)
- Orchestration / dispatch board: [`ORCHESTRATION.md`](../ORCHESTRATION.md)
