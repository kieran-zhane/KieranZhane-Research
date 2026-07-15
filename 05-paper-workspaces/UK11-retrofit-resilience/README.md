# UK-11 — Do Retrofits Pay Their Way?

**Working title:** *"Do Retrofits Pay Their Way? Energy-Efficiency Upgrades and Household Financial Resilience"*

**Pillar:** P3 (distributional/policy) · **Phase:** 2 · **Primary target:** Ecological Economics

**Stage gate:** G3 in progress — G2 confirmed (audit: CONFIRM G2 WITH CORRECTIONS, Rev 2 applied), manuscript done, reference verification running

## Gap

The efficiency-arrears correlation (Guin–Korhonen, BoE) is correlational; no causal evidence links retrofit subsidies to credit outcomes anywhere. ECO scheme waves and eligibility rules (benefits-receipt × EPC D–G bands) create fuzzy discontinuities; delivery statistics are published sub-regionally, and retrofits are visible in the EPC register via certificate updates.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| ECO / Boiler Upgrade Scheme delivery statistics | Open, sub-regional |
| EPC certificate-update panel (treatment observation) | Open |
| DESNZ fuel poverty statistics (LSOA) | Open |
| Understanding Society panel | Open — access via UKDS registration |
| MoJ Mortgage & Landlord Possession Statistics | Open, quarterly |

## Target journal ladder

Ecological Economics → Energy Economics → Energy Policy

## Folder structure

```
UK11-retrofit-resilience/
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

- Portfolio entry: [`UK-FIRST-PORTFOLIO.md`](../../04-research-proposals/UK-FIRST-PORTFOLIO.md) §6, UK-11
- Production protocol: [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md)
- Orchestration / dispatch board: [`ORCHESTRATION.md`](../ORCHESTRATION.md)
