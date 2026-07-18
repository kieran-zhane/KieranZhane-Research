# UK-M1 manuscript — draft status

Date: 2026-07-18 · Gate: G3 draft (data-independent sections final; empirical headline pre-registered, not run) · Target journal: European Journal of Operational Research (EJOR)

File: `manuscript/MANUSCRIPT.md` (~9,500 words). House style enforced: no em dashes, no bold/italic for emphasis, British spelling, superscript-style numeric citations [n] in order of first appearance, references before appendix, numbered tables/figures with self-contained captions, SI-style presentation.

## What is FINAL (data-independent, written to submission quality)

- Title, author block, Abstract, Highlights.
- Section 1 Introduction (gap, coverage-not-AUC framing, regime-conditional coverage gap named as the abstract-carrying statistic, four-part contribution, explicit honesty statement).
- Section 2 Related work (the load-bearing differentiation from Lee 2026 [13] on domain + regime taxonomy + estimator-comparison object; CP-under-shift lineage: Vovk/Gammerman/Shafer [1], Angelopoulos/Bates [2], Sadinle/Lei/Wasserman LAC [7], Romano/Sesia/Candes APS [8], Tibshirani et al weighted [11], Gibbs/Candes ACI [12]; nearest credit-specific antecedent Cox+conformal [14]; TableShift [15]; VaR-conformal [16]; discrete-time survival [17,18]).

NOTE ON REFERENCE NUMBERS: markers were renumbered to strict first-appearance order (protocol requirement), so numbers differ from an intuitive thematic order. Current key mapping: [1] Vovk/Gammerman/Shafer, [2] Angelopoulos/Bates, [3] SR 11-7, [4] ECB Guide 2025, [5] EBA 2023/28, [6] IFRS 9, [7] Sadinle LAC, [8] Romano APS, [9] Vovk 2012 Mondrian, [10] Barber et al 2021, [11] Tibshirani weighted-CP, [12] Gibbs/Candes ACI, [13] Lee 2026, [14] Cox+conformal, [15] TableShift, [16] VaR-conformal, [17] Allison, [18] Singer/Willett, [19] Yeh/Lien.
- Section 3 Problem setup and notation (splits, finite-sample quantile, marginal coverage guarantee, the four reported quantities). Matches the shared code exactly (k=ceil((n+1)(1-alpha)); LAC/APS; regime-ordered split with no cross-boundary leakage).
- Section 4 Methods (split/Mondrian/weighted/ACI, ACI update rule, conformalised discrete-time survival band, the regime taxonomy GFC/COVID/2022-24, evaluation metrics). Method descriptions match conformal.py + survival.py + metrics.py + splits.py implementations.
- Section 5 Analysis plan (pre-registered): data, splits, hypotheses H1-H5, the two confound attacks (delayed-default label timing; origination-mix vs true covariate shift, with the weighted-vs-adaptive gap decomposition as a pre-specified primary output), capital-impact translation, reproducibility.
- Section 6 Machinery validation — REAL computed numbers, all labelled as method validation with known ground truth (synthetic panel + UCI Taiwan/German), NOT empirical findings. Tables 1-4, Figures 1-2.
- Sections 7 Discussion and 8 Conclusion; References; Appendices A-E.

## What is RESULTS-PENDING (GSE-gated; held as hypothesis/plan)

- Every RQ1/RQ2/RQ3 empirical headline. The 2008/COVID/2022 regime coverage results, the lifetime-PD coverage across a real crisis vintage, and the HMDA-linked group fairness result all require the Freddie Mac / Fannie Mae Single-Family Loan Performance panel (1999-2025), which is user-registration-walled (see `_shared-credit-data/docs/DATA-ACCESS.md`). Blocked on the user clearing registration.
- Abstract states the central claim as a pre-specified HYPOTHESIS. Section 5 is fully pre-registered. No GSE number appears anywhere. The only real numbers (Section 6) are synthetic + UCI, labelled as machinery validation with known ground truth in every table caption and in the section preamble and closing subsection 6.5.
- Capital-impact translation (Section 5.5): specified as a plan with fixed, disclosed LGD/exposure assumptions; not yet computed (needs GSE PD sets).

## Reference-verification TODOs (mandatory before G3 sign-off / G4)

A dedicated reference-verification agent pass is required by PAPER-PROTOCOL before advancing. Priorities:

1. [13] Lee (2026), arXiv:2601.00908 — PIN full author list, exact title, and venue/status. This is the nearest neighbour; the §2.2 differentiation is load-bearing, so the citation must be exact. Currently placeholder initials.
2. [14] Cox-PH + conformal default-probability intervals (~2024-25, reported Brier ~0.158 per NOVELTY-GATE.md) — PIN THE EXACT CITATION (author, title, venue, DOI/arXiv id, and the Brier figure). NOVELTY-GATE flags this as the closest credit-specific conformal antecedent and explicitly says pin before drafting. Still unpinned; §2.3 differentiation depends on it.
3. [16] VaR conformal recalibration under regime shift, arXiv:2603.22569 (2026) — PIN author list and exact title.
4. Verify [7] Sadinle/Lei/Wasserman 2019 JASA vol/pages; [8] Romano/Sesia/Candes 2020 NeurIPS pages; [11] Tibshirani et al 2019 NeurIPS pages; [12] Gibbs & Candes 2021 NeurIPS pages; [9] Vovk 2012 ACML PMLR 25 pages; [10] Barber et al 2021 Information and Inference vol/pages. Page ranges entered from memory and must be checked against the source.
5. Confirm [4] ECB Guide to Internal Models July 2025 revision and [5] EBA/REP/2023/28 (4 Aug 2023) — both confirmed real in NOVELTY-GATE.md with URLs; re-confirm URLs resolve.
6. [19] Yeh & Lien 2009 Expert Systems with Applications 36(2):2473-2480 — verify (this is the canonical UCI Taiwan source citation).
7. Create `references/verified.csv` (currently absent) logging citation -> DOI/URL -> claim supported -> date checked, per protocol. Prefer highest-impact peer-reviewed journal sources over websites where one exists.

Novelty gate (G3): the three closest works are named in §2 (Lee 2026 [13]; Tibshirani et al 2019 [11]; the Cox+conformal credit antecedent [14]) with the delta stated explicitly. The "first coverage evaluation of split vs weighted/ACI/Mondrian across defined macro-regime boundaries in GSE data" claim is scoped to this data + this estimator comparison and must be re-checked at G3 against any 2026 arrivals.

## Figures

- Figure 1 = `_shared-credit-data/code/validation_figure.png` (regime-shift loss+repair + Mondrian panels). Exists.
- Figure 2 = `figures/fairness_group_coverage.png` (equal-reliability per-group coverage). Exists.
- Both are validation figures (synthetic/UCI). GSE result figures do not exist and will be added at G2-real once data lands. A visual abstract is deferred to G4.

## .docx conversion (deferred)

Per PAPER-PROTOCOL the deliverable is `manuscript/UKM1.docx` via `_shared-tools/md_to_docx.py` (native OMML equations; centred title with 2 cm L/R indent; abstract 1 cm L/R indent; embedded 300 dpi figures; drafting-metadata lines stripped). DEFERRED to G4, which per the standing instruction should not be produced until the GSE empirical results exist, because a submission-ready .docx implies a complete Results section. Equations in the .md are authored as LaTeX ($...$, $$...$$) ready for pandoc/OMML conversion. The three drafting-metadata lines (Target journal / Manuscript type / Status) at the top of the .md are internal-tracking only and are stripped by the converter.

## Honest one-line status

Manuscript complete and submission-quality for every data-independent section; the entire empirical contribution is pre-registered as hypotheses and remains blocked on GSE registration; the only real numbers are synthetic + UCI machinery validation, labelled as such throughout; two reference pins (Lee 2026, Cox+conformal) are the critical open verification items.
