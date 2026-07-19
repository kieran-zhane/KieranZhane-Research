# UK-M1 manuscript — draft status

Date: 2026-07-19 · Gate: G2-real (empirical results computed on real Freddie SFLLD and integrated; reframed) · Target journal: European Journal of Operational Research (EJOR)

File: `manuscript/MANUSCRIPT.md` (~8,500 words). House style enforced: no em dashes, no bold/italic for emphasis, British spelling, superscript-style numeric citations [n] in order of first appearance, references before appendix, numbered tables/figures with self-contained captions, SI-style presentation. Verified: zero em/en dashes, zero bold/italic markers, citation markers [1]-[18] contiguous.

## The reframe (this revision)

The draft previously stated a MARGINAL-coverage story as a pre-registered hypothesis, with only synthetic + UCI machinery-validation numbers. It has been rewritten around the REAL Freddie SFLLD result:

- Headline is now that MARGINAL conformal coverage is MET (and often over-covers, 0.90-0.99) across every regime boundary but CONCEALS a near-total collapse of DEFAULT-CLASS (label-conditional) coverage, because a 1-7% base rate lets the sets attain marginal coverage on the non-default majority.
- Default-class coverage holds at nominal in the calibration era (0.908 @0.90) and collapses by 14-45pp across EVERY boundary in BOTH macro directions (crisis 0.779/0.762, post-crisis 0.640/0.550, COVID 0.452, rate-shock 0.646).
- Mechanism: CONCEPT (conditional) shift, not covariate shift. Weighted-CP fails to repair (0.852); re-estimating the per-class threshold on ~2,000 in-regime labels restores default-class coverage to nominal (0.901).
- Equal reliability: pooled default-class coverage spread 0.617 across credit-score bands; group-conditional (Mondrian) shrinks it to 0.064 (~10x).
- Survival arm inherits the imbalance pathology (band brackets 0; D=1 essentially never inside) — reported as an honest limitation, not a contribution.

## Sections changed

- Title -> "Marginal Coverage Is Not Reliability: Class-Conditional Conformal Default Prediction Across Macroeconomic Regimes".
- Abstract + Highlights: rewritten to the real findings (no longer a hypothesis).
- Section 1 Intro: reframed around marginal-conceals-class-conditional; four-part contribution restated; honesty/regulatory paragraph kept; Lee-2026 positioning preserved.
- Section 2 Related work: §2.2 delta vs Lee [13] now leads with the marginal-vs-default-class distinction (plus multi-regime, mechanism, survival); §2.3/2.4 adjusted.
- Section 3 Notation: added label-conditional and default-class coverage definitions; default-class coverage gap named as the carrying statistic.
- Section 4 Methods: added §4.3 label-conditional (class-conditional) conformal; §4.6 in-regime recalibration + ACI; taxonomy §4.8 updated to the real 6-regime foundation (pre_gfc/gfc/post_gfc_calm/covid_forbearance/rate_shock/post_rate_shock, vintage-assigned).
- Section 5 (was "pre-registered analysis plan") -> REAL Data and experimental design: Freddie SFLLD (48.6M loans, 107 quarters, 1.47M defaults), D180/credit-event default definition, fixed-horizon label (60m primary, 36m for COVID/rate observability), out-of-time regime design, sample sizes, licence note (aggregate only), COVID forbearance confound, no protected attributes.
- Section 6 (was "machinery validation") -> REAL Results: 6.1 base model (Table 1); 6.2 marginal met but default-class ~0; 6.3 default-class collapse (Tables 2-3, Figure 1); 6.4 concept-not-covariate + in-regime repair (Tables 4-5, Figure 2); 6.5 equal reliability (Table 6, Figure 3); 6.6 survival limitation.
- Sections 7-8 Discussion/Conclusion: reframed end-to-end around the class-conditional finding.
- Appendices A-E: kept quantile/weighted/ACI appendices; replaced synthetic-panel appendix with a default-label/horizon appendix (D); reproduction appendix (E) now points to the four real results JSON + make_figures.py.
- References: dropped [19] Yeh/Lien (UCI Taiwan no longer used); list is now [1]-[18], all cited.

## Figures (all regenerated from results JSON via code/make_figures.py; ~300 dpi, Okabe-Ito colour-blind-safe)

- Figure 1 = `figures/coverage_by_regime.png` — default-class vs marginal coverage by regime (36m, alpha 0.1). From multiregime_coverage.json.
- Figure 2 = `figures/repair_curve.png` — default-class coverage vs number of in-regime labels (alpha 0.1 and 0.2). From repair_fairness.json.
- Figure 3 = `figures/fairness_spread.png` — per-credit-score-band default-class coverage, pooled vs Mondrian. From repair_fairness.json.
- Old validation figures removed: `fairness_group_coverage.png` (Taiwan) deleted; the shared synthetic `validation_figure.png` is no longer referenced.

## Provenance / honesty

Every numeric claim traces to results/gse_coverage.json, results/multiregime_coverage.json, results/repair_fairness.json, or results/survival_gse.json (all seed 0, seeded stratified sample). Aggregate visualisations only; no loan-level rows written. Honest caveats preserved: COVID forbearance confound, survival-arm imbalance limitation, no protected attributes (fairness uses observable credit-score bands).

## Reference-verification TODOs (still mandatory before G3/submission)

Unchanged from prior status — the citation pins are independent of the data reframe:

1. [13] Lee (2026), arXiv:2601.00908 — pin full author list, exact title, venue/status. §2.2 differentiation is load-bearing.
2. [14] Wang (2025) Cox-PH + conformal credit antecedent — pin exact citation and any reported Brier figure; §2.3 differentiation depends on it.
3. [16] Schmitt (2026) VaR conformal, arXiv:2602.03903 — pin author list and exact title.
4. Verify page ranges: [7] Sadinle/Lei/Wasserman 2019 JASA; [8] Romano/Sesia/Candes 2020 NeurIPS; [11] Tibshirani et al 2019 NeurIPS; [12] Gibbs/Candes 2021 NeurIPS; [9] Vovk 2012 ACML PMLR 25; [10] Barber et al 2021 Information and Inference.
5. Confirm [4] ECB Guide (July 2025) and [5] EBA/REP/2023/28 URLs resolve.
6. Create `references/verified.csv` logging citation -> DOI/URL -> claim supported -> date checked.

## .docx conversion

Now unblocked in principle (real Results section exists). Per PAPER-PROTOCOL the deliverable is `manuscript/UKM1.docx` via `_shared-tools/md_to_docx.py` (native OMML equations; centred title; embedded 300 dpi figures; drafting-metadata lines stripped). Defer until the reference-verification pass (above) is complete, since a submission-ready .docx should not ship with unpinned load-bearing citations.

## Honest one-line status

Manuscript reframed and fully integrated on real Freddie SFLLD: marginal coverage is met but conceals a default-class collapse across every regime boundary, repaired by in-regime recalibration and equalised by group-conditional calibration; survival arm honestly bounded. Three citation pins (Lee, Wang, Schmitt) remain the critical open items before G3/submission and .docx.
