# UK-1 — Efficient Premises, Resilient Firms?

**Working title:** *"Efficient Premises, Resilient Firms? Energy Performance and SME Distress in the Universe of UK Companies"*

**Pillar:** P1 (climate/transition → credit) · **Phase:** 1 (flagship) · **Primary target:** Energy Economics

**Stage gate:** G2 (results-real) — pipeline executed 2026-07-16 on the full register; see [`RESULTS.md`](RESULTS.md), [`BLOCKERS.md`](BLOCKERS.md), [`data/raw/MANIFEST.md`](data/raw/MANIFEST.md). Manuscript not yet drafted (G3).

## Gap

No one has publicly built the panel joining the non-domestic EPC register to Companies House accounts and insolvency events — both open, both UK-complete, covering private SMEs invisible to Compustat/Orbis. Guin–Korhonen (BoE) showed the household analogue; the firm side is untouched.

## State of play after the G2 run (2026-07-16)

The binding problem is **measurement, not data availability**. Companies House
publishes the *registered office*, which for a large share of firms is an
agent's address: 60.54% of companies share their registered address with at
least one other company, and one address hosts 75,522. Matching EPC premises to
registered offices *without* excluding those addresses **inverts** the
efficiency–distress gradient (band A odds ratio 2.62, band F 0.63); with them
excluded, the gradient is monotone A→F and band F carries 2.04× the odds of an
open insolvency process (95% CI 1.39–3.01, n=148,594).

Two specified designs are **reported as not identified**, with the reasons
measured rather than asserted (`BLOCKERS.md` §1, §4):
- **Survival/hazard**: the register carries 0 dissolved companies and is the only
  source of addresses, so risk set and events are both conditioned on survival
  to 2026-07-01.
- **2022–23 energy-shock diff-in-diff**: the Gazette sample starts 2022-01-01;
  the shock began 2021 Q4, so there is no pre-period.

## Lead datasets and access status

| Dataset | Access status |
|---|---|
| Non-domestic EPC register (address-level) | **Resolved** — delivered locally 2026-07-02; all 1,302,387 certificates (2012–2026) parsed. Read in place from `02-datasets/data/raw/epc-non-domestic-csv/`; never copied (licence terms in `data/raw/MANIFEST.md` §1) |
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
