# UK-7 — Cannibalisation and Credit

**Working title:** *"Cannibalisation and Credit: Revenue Risk in the UK Renewables Fleet"*

**Pillar:** P1 (climate/transition → credit) · **Phase:** 2 · **Primary target:** Energy Economics

**Stage gate:** G3 in progress — G2 confirmed (audit: CONFIRM WITH CORRECTIONS, applied), manuscript done, reference verification running

## Gap

PPA/merchant revenue risk is flagged as unexplored for counterparty credit (2026 arXiv CVA work), and UK project SPVs file public accounts — an unexploited census of renewable-project leverage and distress. LCCC publishes contract-level CfD generation, payments, and capture prices openly.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| LCCC Data Portal (CfD register, actual generation & payments, capture prices) | Open (CSV/JSON/API, weekly) |
| Elexon settlement prices (negative-price hours) | Open (API key required for some endpoints — see protocol) |
| REPD (Renewable Energy Planning Database) | Open |
| Companies House SPV accounts (matched by name/address/PSC) | Open |

## Target journal ladder

Energy Economics → Energy Policy → Quantitative Finance (CVA variant)

## Folder structure

```
UK07-renewables-spv-credit/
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

- Portfolio entry: [`UK-FIRST-PORTFOLIO.md`](../../04-research-proposals/UK-FIRST-PORTFOLIO.md) §6, UK-7
- Production protocol: [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md)
- Orchestration / dispatch board: [`ORCHESTRATION.md`](../ORCHESTRATION.md)
