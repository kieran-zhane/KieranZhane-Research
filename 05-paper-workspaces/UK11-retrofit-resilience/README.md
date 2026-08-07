# UK-11 — Do Retrofits Pay Their Way?

**Working title:** *"Do Retrofits Pay Their Way? Energy-Efficiency Upgrades and Household Financial Resilience"*

**Pillar:** P3 (distributional/policy) · **Phase:** 2 · **Primary target:** Ecological Economics

**Stage gate:** G3 in progress — G2 confirmed (audit: CONFIRM G2 WITH CORRECTIONS, Rev 2 applied), manuscript done, reference verification running

**Envelope check, 2026-08-07 (`attacks/ENVELOPE-CHECK.md`): OVERTURNED, and repaired the same day.** The paper's band-exclusion result and the "precise null" description carrying it are **withdrawn**. Deriving the specification family from `code/v2/a2_interval.py` by AST inspection gives 252 admissible cells, all computed. Over the 72 satisfying §5.2's own definition of clean controls the coefficient runs −1.3814 (se 0.4658, p 0.0033; deprivation+region · contemporaneous cumulative stock · 2021–2024 · hh-weighted) to +1.0807, and the deepest admissible lower limit is −2.2944, so the 0.87–3.88 pp reclassification band lies inside what the family admits. The published cell reproduces exactly (+0.0755, se 0.1913, p 0.6935). The replacement claim is that **this design cannot bound the metric effect**, not that the effect is small. The measurement argument, that the LILEE indicator cannot separate welfare improvement from definitional reclassification, is untouched and now carries the paper. Manuscript §§1, 5.6, 6.2, 6.4, 7.1, 7.2, 8, 9, Appendix Table A8, both letters, RESULTS.md, Figures 4 and 5 and the visual abstract are rebuilt accordingly.

**Adversarial protocol v2 (adjudicated 2026-08-06, `attacks/V2-ADJUDICATION.md`):** every load-bearing number reproduced exactly against an independent rebuild. Of seven registered attacks, one is certified (A7, the tenure refutation), one is admissible and overturned (A4, the feasibility disposal: withdrawn for the pooled landlord and mortgage margins, retained for s.21), and five failed a positive control, so their claims are UNTESTED rather than true. Two abstract clauses failed on the workspace's own record with no attack. Required changes 1 to 9 were applied on 2026-08-07: the conventional-magnitude simulation is now run at −1.759, the unpublished pre-treatment share is disclosed in the abstract and introduction, and the tenure refutation carries its power demonstration. The change that restated the band on the interval (0.300 pp) rather than on a bootstrap draw count is **superseded by the envelope check above**: A2's gate, which filed the 252-cell sweep as inadmissible, applied a single-interval threshold to a max-over-cells statistic, and the sweep it retired was correct.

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
