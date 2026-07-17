# UK-5 — Insured by Birthday

**Working title:** *"Insured by Birthday: The Flood Re Cut-off and the Credit Consequences of Insurability"*

**Pillar:** P1 (climate/transition → credit) · **Phase:** 1 · **Primary target:** Journal of Financial Stability

**Stage gate:** Stage 0 identification check FAILED (17 Jul 2026) — the 1 Jan 2009 Flood Re cutoff is not resolvable in public data; the RDD is not identified and work stopped per protocol. See `BLOCKERS.md` (verdict and reasons) and `RESULTS.md` (all computed evidence). The earlier G0 registration blocker was resolved; the register was read in full (23,568,263 certificates).

## Gap

UK evidence stops at prices and repricing failures (Garbarino & Guin JFI 2021; Garbarino et al. J. Risk & Insurance 2024; 2025–26 "climate prisoners" work on values/mobility). The credit channel — lending volumes, terms, arrears, possessions — is open, and Flood Re's design gifts identification: homes built from 1 Jan 2009 are permanently ineligible, so otherwise-similar flood-zone properties face different insurance regimes, diverging as the 2039 exit approaches.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| Environment Agency open flood data (RoFRS, historic flood outlines) | Open |
| Land Registry Price Paid (new-build flag) | Open |
| EPC register (build dates, address-level) | **Blocked** — bulk register requires GOV.UK One Login registration (user action; see protocol) |
| UK Finance postcode-sector lending data | Open |
| MoJ Mortgage & Landlord Possession Statistics | Open, quarterly |

## Target journal ladder

Journal of Financial Stability → JBF → Energy Economics (JEEM long-shot — the design is clean enough to try)

## Folder structure

```
UK05-flood-re-discontinuity/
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

- Portfolio entry: [`UK-FIRST-PORTFOLIO.md`](../../04-research-proposals/UK-FIRST-PORTFOLIO.md) §5, UK-5
- Production protocol: [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md)
- Orchestration / dispatch board: [`ORCHESTRATION.md`](../ORCHESTRATION.md)
