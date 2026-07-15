# UK-1 — Efficient Premises, Resilient Firms?

**Working title:** *"Efficient Premises, Resilient Firms? Energy Performance and SME Distress in the Universe of UK Companies"*

**Pillar:** P1 (climate/transition → credit) · **Phase:** 1 (flagship) · **Primary target:** Energy Economics

**Stage gate:** G0 — blocked on user registration (see [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md))

## Gap

No one has publicly built the panel joining the non-domestic EPC register to Companies House accounts and insolvency events — both open, both UK-complete, covering private SMEs invisible to Compustat/Orbis. Guin–Korhonen (BoE) showed the household analogue; the firm side is untouched.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| Non-domestic EPC register (address-level) | **Blocked** — bulk register requires GOV.UK One Login registration (user action; see protocol §"Agent assignment policy") |
| Companies House accounts (iXBRL) | Open |
| The Gazette insolvency notices / Insolvency Service statistics | Open |
| VOA non-domestic rating lists (address matching) | Open |
| DESNZ postcode-level electricity & gas consumption | Open, annual |

## Target journal ladder

Energy Economics → Business Strategy & the Environment → IRFA

## Folder structure

```
UK01-epc-firm-distress/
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

- Portfolio entry: [`UK-FIRST-PORTFOLIO.md`](../../04-research-proposals/UK-FIRST-PORTFOLIO.md) §5, UK-1
- Production protocol: [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md)
- Orchestration / dispatch board: [`ORCHESTRATION.md`](../ORCHESTRATION.md)
