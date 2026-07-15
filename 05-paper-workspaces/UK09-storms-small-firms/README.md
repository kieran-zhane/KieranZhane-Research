# UK-9 — Storms, Floods, and Small-Firm Survival

**Working title:** *"Storms, Floods, and Small-Firm Survival"*

**Pillar:** P1 (climate/transition → credit) · **Phase:** 2 · **Primary target:** Journal of Financial Stability

**Stage gate:** G0 — queued on shared infrastructure

## Gap

SME physical-climate-credit evidence is nearly absent outside a handful of EU papers, and UK commercial property sits outside Flood Re (residential-only) — an insurance-gap amplifier no one has studied. Both exposure (EA open flood data) and outcomes (Gazette/Companies House) are open and UK-complete.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| Companies House (firm register / iXBRL accounts) | Open |
| VOA non-domestic rating lists | Open |
| Environment Agency open flood data (RoFRS, historic flood outlines) | Open |
| The Gazette insolvency notices | Open |

Depends on the shared Companies House + Gazette insolvency-event infrastructure (feeds UK-6, UK-9, UK-10); also reuses UK-1's address-matching infrastructure — see [`ORCHESTRATION.md`](../ORCHESTRATION.md).

## Target journal ladder

Journal of Financial Stability → BSE → Energy Economics

## Folder structure

```
UK09-storms-small-firms/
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

- Portfolio entry: [`UK-FIRST-PORTFOLIO.md`](../../04-research-proposals/UK-FIRST-PORTFOLIO.md) §6, UK-9
- Production protocol: [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md)
- Orchestration / dispatch board: [`ORCHESTRATION.md`](../ORCHESTRATION.md)
