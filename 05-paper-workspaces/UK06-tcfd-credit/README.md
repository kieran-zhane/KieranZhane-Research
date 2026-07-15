# UK-6 — Does Mandatory Climate Disclosure Move Credit?

**Working title:** *"Does Mandatory Climate Disclosure Move Credit? The UK's Staggered TCFD Experiment"*

**Pillar:** P1 (climate/transition → credit) · **Phase:** 2 · **Primary target:** IRFA

**Stage gate:** G0 — queued on shared infrastructure

## Gap

The disclosure→debt literature is pricing-focused and dominated by China A-share and lender-side designs; the UK ran the world's first mandatory TCFD regime with a staggered rollout (premium-listed FY ≥ Jan 2021; standard-listed 2022; large private companies/LLPs FY ≥ Apr 2022) — and its effects on real credit outcomes (rating actions, insolvency, distress), especially for the never-before-treated private-company tier, are unstudied.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| Companies House bulk filings + FCA National Storage Mechanism (annual-report text) | Open |
| The Gazette insolvency notices | Open |
| Payment practices reporting (gov.uk) | Open |
| Rating actions (17g-7, UK issuers) | External source; access to be confirmed at pipeline build |

Depends on the shared Companies House + Gazette insolvency-event infrastructure (feeds UK-6, UK-9, UK-10) — see [`ORCHESTRATION.md`](../ORCHESTRATION.md).

## Target journal ladder

IRFA → JBF → BSE. Why it wins: the private-firm arm exists nowhere else in the world — only UK data can answer it.

## Folder structure

```
UK06-tcfd-credit/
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

- Portfolio entry: [`UK-FIRST-PORTFOLIO.md`](../../04-research-proposals/UK-FIRST-PORTFOLIO.md) §6, UK-6
- Production protocol: [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md)
- Orchestration / dispatch board: [`ORCHESTRATION.md`](../ORCHESTRATION.md)
