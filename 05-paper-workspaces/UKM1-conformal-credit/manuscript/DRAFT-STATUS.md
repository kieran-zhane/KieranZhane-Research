# UK-M1 manuscript — draft status

Date: 2026-08-07 · Gate: protocol-v2 repair (reframe applied; submission gate is the
arbiter of readiness) · Target journal: Journal of the Operational Research Society
(JORS). The earlier EJOR targeting is retired.

File: `manuscript/MANUSCRIPT.md`. House style enforced: no em or en dashes, no
bold/italic emphasis in body prose, British spelling, superscript-style numeric
citations [n] in first-appearance order, references before appendix, numbered tables
and figures with self-contained captions.

## The v2 reframe (this revision)

Applied from `attacks/V2-RUN.md` (batch A: A2 OVERTURNED, A5 SURVIVES, five attacks
inadmissible so their claims are UNTESTED) and `attacks/ENVELOPE-CHECK.md` (within-
regime placebo; specification envelope). The paper's estimand changed:

- Title is now "Marginal Coverage Is Not Reliability: Default-Class Conformal
  Coverage Under Vintage Displacement and Regime Shift".
- The regime-boundary causal framing and the directional clause are withdrawn; the
  headline is an out-of-time decay of default-class coverage that grows with vintage
  displacement (placebo: 10.6pp fall inside calm pre_gfc with flat AUC) and is
  deepened by regime shifts (crisis cohorts sit deeper than any displaced calm
  vintage). New Sections 5.3 and 6.4 carry the placebo; Table 4 carries the envelope.
- The published collapse range was OVERTURNED and is withdrawn; the abstract and
  Section 6.3 now print the envelope over the derived 112-cell-per-stratum space with
  each extreme's winning cell (per-cell 5.68 to 74.02pp, seed-mean 11.6 to 50.9pp at
  the 0.90 anchor; all 224 cell-strata positive).
- The mechanism identification is withdrawn (A4's controls invert, so the design
  cannot separate the hypotheses); Sections 6.5 and 7.2 report the two repairs
  strictly as repairs and keep only the prior-shift elimination.
- The COVID cell is flagged as confounded and least seed-stable (covD 0.160 to 0.638
  across 8 seeds); no conclusion rests on it.
- The equal-reliability result survived attack and now carries its permutation
  certification (Section 6.6).
- D1 to D5 documentation defects fixed (panel size 5,350,000; abstract marginal
  attribution; single-seed sentence; letter staleness; random_state = 1 disclosure).
- Highlights section removed (JORS does not use one); table numbering now runs
  Table 1 to Table 9 with the placebo and envelope tables inserted.

## Figures

- Figure 1 = `figures/coverage_by_regime.png`, Figure 2 = `figures/repair_curve.png`,
  Figure 3 = `figures/fairness_spread.png`, regenerated from the results JSONs via
  `code/make_figures.py`; no withdrawn text appears in their labels.
- `figures/visual_abstract.png` rebuilt at repair (generator
  `manuscript/visual-abstract.py`) because the earlier raster carried the withdrawn
  range and framing in pixels.

## Provenance / honesty

Every numeric claim traces to a file under results/ (gse_coverage.json,
multiregime_coverage.json, repair_fairness.json, survival_gse.json,
referee_response.json, placebo_within_regime.json, envelope_cov_table.json,
envelope_check.json, v2_results.json), all seed 0 except where a seed dimension is the
point. Aggregate visualisations only; no loan-level rows written. Withdrawn strings
are listed in `attacks/WITHDRAWN.txt` for the mechanical sweep.

## .docx

Deliverable `manuscript/UKM1.docx` rebuilt from the reframed MANUSCRIPT.md via
`_shared-tools/md_to_docx.py` (native OMML equations; centred title; embedded
figures). The submission gate is run against the built file; readiness is set only
from a green gate.
