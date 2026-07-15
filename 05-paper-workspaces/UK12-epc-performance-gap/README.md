# UK-12 — Does the Label Lie?

**Working title:** *"Does the Label Lie? The EPC Performance Gap and the Pricing of Green Credit"*

**Pillar:** P3/P1 (distributional/policy; climate/transition → credit) · **Phase:** 2 · **Primary target:** Energy Economics

**Stage gate:** G3 in progress — G2 confirmed (audit: CONFIRM G2 WITH CORRECTIONS, Rev 2 applied), manuscript agent running

## Gap

Green-mortgage advocacy (and the EBA/PRA "green supporting factor" debate) assumes EPC ratings proxy actual energy costs. The measured performance gap (rated vs realized consumption) is documented by building scientists but has never been carried into the credit argument: if labels mismeasure bills, the efficiency-default correlation may be selection, not cash flow.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| EPC register (modelled kWh, property-level tier) | **Blocked** — bulk register requires GOV.UK One Login registration (user action; see protocol) |
| DESNZ postcode-level actual electricity & gas consumption | Open, annual |
| English IMD | Open, LSOA |
| MoJ possessions / DESNZ fuel-poverty transitions (re-estimated distress gradients) | Open |

## Target journal ladder

Energy Economics → Energy Policy → Ecological Economics. Why it wins: flips a policy consensus with two open datasets nobody has joined.

## Folder structure

```
UK12-epc-performance-gap/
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

- Portfolio entry: [`UK-FIRST-PORTFOLIO.md`](../../04-research-proposals/UK-FIRST-PORTFOLIO.md) §6, UK-12
- Production protocol: [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md)
- Orchestration / dispatch board: [`ORCHESTRATION.md`](../ORCHESTRATION.md)
