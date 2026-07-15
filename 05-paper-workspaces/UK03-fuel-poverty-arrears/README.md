# UK-3 — Heat or Repay

**Working title:** *"Heat or Repay: Energy Distress and Household Arrears in Britain"*

**Pillar:** P3 (distributional/policy) · **Phase:** 1 · **Primary target:** Ecological Economics

**Stage gate:** G0 — blocked on user registration (see [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md))

## Gap

Energy-poverty and household-finance literatures don't communicate; GB utility arrears (record £3.85bn) are unmodelled "shadow debt" preceding formal credit distress.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| Understanding Society panel (arrears items, energy burden) | **Blocked** — requires UKDS registration (user action) |
| DESNZ fuel poverty statistics (LSOA) | Open |
| Ofgem supplier-level debt / prepayment-meter (PPM) series | Open |
| MoJ Mortgage & Landlord Possession Statistics | Open, quarterly |

## Target journal ladder

Ecological Economics → Energy Economics → Energy Policy

## Folder structure

```
UK03-fuel-poverty-arrears/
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

- Portfolio entry: [`UK-FIRST-PORTFOLIO.md`](../../04-research-proposals/UK-FIRST-PORTFOLIO.md) §5, UK-3
- Production protocol: [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md)
- Orchestration / dispatch board: [`ORCHESTRATION.md`](../ORCHESTRATION.md)
