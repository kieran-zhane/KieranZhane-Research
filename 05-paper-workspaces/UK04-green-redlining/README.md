# UK-4 — Priced Out by the Meter

**Working title:** *"Priced Out by the Meter: Energy-Efficiency Mandates and the Allocation of Mortgage Credit in England and Wales"*

**Pillar:** P3 (distributional/policy) · **Phase:** 1 · **Primary target:** Energy Economics

**Stage gate:** G3 in progress — G2 confirmed (audit: CONFIRM G2 WITH CORRECTIONS, Rev 2 applied), manuscript done, reference verification running

## Gap

As underwriting absorbs EPC criteria, low-EPC housing — concentrated in deprived areas — faces an unquantified credit-access channel. The EPC-C-by-2030 government response (Jan 2026) makes announcement effects identifiable now.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| UK Finance postcode-sector lending data (mortgage stock, SME, personal) | Open |
| EPC stock composition (F/G-heavy area shares) | Open |
| English IMD (+ Welsh/Scottish equivalents) | Open, LSOA |
| Land Registry Price Paid (incl. new-build flag) | Open |
| MoJ Mortgage & Landlord Possession Statistics | Open, quarterly |
| Hand-collected lender EPC criteria layer | Open (manually compiled) |

## Target journal ladder

Energy Economics → JBF → Ecological Economics. Fast announcement-effect result targeted first at **Finance Research Letters** (planned first output of the programme).

## Folder structure

```
UK04-green-redlining/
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

- Portfolio entry: [`UK-FIRST-PORTFOLIO.md`](../../04-research-proposals/UK-FIRST-PORTFOLIO.md) §5, UK-4
- Production protocol: [`PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md)
- Orchestration / dispatch board: [`ORCHESTRATION.md`](../ORCHESTRATION.md)
