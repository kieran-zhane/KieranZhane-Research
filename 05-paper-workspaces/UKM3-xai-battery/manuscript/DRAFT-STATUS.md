# UK-M3 manuscript — DRAFT-STATUS

Manuscript: `manuscript/MANUSCRIPT.md`
Target journal: Decision Support Systems (retargeted from EJOR at the 2026-08 repair; see SPEC.md target ladder).
Draft date: 2026-07-19 · Gate: G3 draft, empirical headline now RUN on real GSE data.

## One-line status

The empirical wedge is no longer a pre-registered hypothesis: it has been computed on the
Freddie Mac Single-Family Loan-Level dataset across a real pre-crisis (1999-2004) to
global-financial-crisis (2005-2008) retrain boundary, using the pre-specified battery
metrics unchanged. Section 5 is now a real DATA + RESULTS section (Findings 1-4) built
from `results/xai_temporal_gse.json`, with the recourse-robustness collapse (scorecard
0.943 bootstrap -> 0.514 regime) as the headline, isolated against a within-pre-crisis
bootstrap baseline. Section 6 retains the UCI Taiwan battery as the secondary in-sample
arm (it carries the monotone positive control the 3-model GSE zoo omits). Every number
traces to the two results JSONs. Abstract, Highlights, Intro scope, Table 1, Discussion,
Limitations, Conclusion, and Appendix D updated for internal consistency with the real
result. Two new Figures (regime recourse robustness; regime explanation overlap) added.

## Section-by-section state

| Section | State | Note |
|---|---|---|
| Title / author block | FINAL | Author block exact per PAPER-PROTOCOL. |
| Abstract | UPDATED (419 words) | Now states the real regime-arm findings (recourse collapse, reason destabilisation, driver flip, gbm/mlp per-instance-noise caveat, no protected attributes). Over target; trim candidate at G4. |
| Highlights | UPDATED | Six bullets; wedge now reports real GSE numbers; bootstrap-baseline isolation + honest per-instance-noise caveat stated; no "first" claim. |
| 1 Introduction | UPDATED | Empirical-scope paragraph rewritten: wedge is run on Freddie data, not pre-registered; roadmap and §2.3 delta wording updated. |
| 2 Related work | FINAL (§2.3 wording) | Delta vs Ye & Chen 2025 [5], Shivogo John 2025 [4], Krishna et al. 2022 [1] unchanged; §2.3 "pre-registered headline" -> "headline ... against a bootstrap baseline". |
| 3 Supervisory mapping | FINAL (Table 1 col updated) | Pinned verbatim EBA/ECB quotes unchanged. Table 1 final column now "computed in Section 5" not "pre-registered". |
| 4 The battery | FINAL (2 wording fixes) | Metric definitions unchanged. §4.4/§4.6 "pre-registered arm" -> "regime arm"; covariate-shift STUB reframed as in-sample precursor to the real Section 5 arm. |
| 5 Regime-boundary arm (Freddie) | RESULTS-REAL | Rewritten from pre-registered plan into DATA + RESULTS. §5.1 data/boundary, §5.2 design + bootstrap baseline, §5.3 Finding 1 recourse (Table 2, Fig 1), §5.4 Finding 2 stability (Table 3, Fig 2), §5.5 Finding 3 driver flip (Table 4), §5.6 Finding 4 T1 (Table 5), §5.7 confounds/limits. Every number traces to xai_temporal_gse.json; each finding mapped to pinned EBA/ECB clauses. |
| 6 Secondary in-sample battery (Taiwan) | RESULTS-REAL (Taiwan) | Retitled from "machinery demonstration"; positioned as complementary + carrier of the monotone positive control the 3-model GSE zoo omits. Tables renumbered 6-9; Fig 3 (battery panel) now referenced with caption. Numbers unchanged, trace to battery_report.json. |
| 7 Discussion | UPDATED | §7.2 recourse wedge cites the real GSE collapse; §7.3 monotone-constraint claim scoped (not in GSE zoo); §7.5 limitations reworked to five (one boundary; origination-mix not decomposed; recourse analogy; log-odds/prob; priors). |
| 8 Conclusion | UPDATED | States the real result and honest scope (one boundary, mix confound, recourse analogy). Hypothesis-not-finding language removed. |
| References | DRAFT — needs verification pass | 14 refs, first-appearance [n] order, Harvard, before appendix. See TODOs. |
| Appendix A–E | FINAL (App D updated) | App D covariate-shift-stub rationale now points to the REAL Section 5 regime arm with the 0.943->0.514 number. |

## Results honesty (load-bearing)

- The §5 regime-arm numbers (Tables 2-5, Figs 1-2) all trace to
  `results/xai_temporal_gse.json`; the §6 Taiwan numbers (Tables 6-9, Fig 3) all trace to
  `code/battery_report.json`. No number is invented or rounded beyond what the JSON supports.
- Honest caveats preserved in-text: (i) ONE boundary (pre-GFC -> GFC) only; COVID/rate-shock
  extension + COVID forbearance-label confound flagged as future work (§5.7, §7.5). (ii) the
  gbm/mlp per-instance top-3 reasons are already noise-dominated under a mere bootstrap, so
  their additional regime drop is small (and mlp-gradient ~0); reported, not overstated
  (§5.4). (iii) origination-mix vs conditional-shift NOT decomposed; only estimation variance
  is isolated (bootstrap baseline) — mix decomposition is future work (§5.7). (iv) recourse
  actionability is an analogy to ECB "actionable" (overseer, not consumer) (§3.4, §5.3).
  (v) SFLLD has no protected attributes; adverse-action reasons are observable features by
  construction — no protected-basis fairness claim (§5 preamble).
- The scorecard GFC-retrained AUC is cited as 0.815 (JSON 0.81548); RESULTS.md prose rounds
  it 0.816. Manuscript follows the JSON. Flag for the G4 mechanical re-verify.
- Monotone-constrained model is NOT in the 3-model GSE zoo, so H3 (monotone mitigation) is
  untested on the real boundary and is scoped as future work (§7.3), not claimed.
- G4: re-verify each table cell against the two JSONs mechanically.

## Reference-verification TODOs (dedicated agent pass, mandatory before G4)

Per PAPER-PROTOCOL §3 a dedicated reference-verification agent must confirm each citation
against its source (DOI resolving or stable URL) and log to `references/verified.csv`
(currently empty). Specific items:

1. [5] Ye & Chen 2025 (arXiv:2511.04980): confirm the full author names (given names were
   not in NOVELTY-GATE.md; placeholder initials omitted in the reference), exact title, and
   that it is a five-dimensional credit-XAI framework anchored to US regimes. The §2.2 delta
   depends on this being accurate.
2. [4] Shivogo John 2025 (arXiv:2511.03807): confirm author name form (given/family order),
   exact title, and that it measures explanation stability under retraining + counterfactual
   robustness under concept drift. The §2.3 delta depends on this.
3. [1] Krishna et al. 2022 (arXiv:2202.01602): confirm author list and that feature
   agreement@k / sign agreement / rank correlation are its definitions (the metric source).
4. [10] Lin & Wang 2025, Risks: pin the exact volume/article number, full author names, and
   confirm it is SHAP stability for credit-card default. Given names/volume are placeholders.
5. [2] EBA/REP/2023/28 and [3] ECB Guide (July 2025): the verbatim quotes and page anchors in
   §3 are carried over from the battery_spec.md G3 pin (done 2026-07-18, PyMuPDF, PDF-viewer
   pages). Re-confirm each quoted clause and page number against the source PDFs one more time
   at G4, because these are the load-bearing regulatory quotations. Publisher place for EBA is
   given as Paris; confirm (EBA relocated; verify current imprint convention).
6. [11] Lundberg & Lee 2017, [12] Sundararajan et al. 2017, [13] Breiman 2001, [6] Wachter
   et al. 2017, [7] Ustun et al. 2019, [8] Upadhyay et al. 2021, [9] Yeh & Lien 2009,
   [14] Mougan et al. 2021: standard citations; verify page ranges and venue strings. Note
   [12] is cited as the gradient-attribution lineage though the code uses gradient x input
   (a central finite-difference saliency), not integrated gradients; confirm the citation is
   an acceptable lineage anchor or add a gradient x input primary (e.g. Shrikumar et al. 2017)
   at verification.
7. Add DOIs where they exist at the verification pass; convert to EJOR house reference style
   only at G4 (currently Harvard, matching the M1 precedent).

## Novelty-gate compliance (G3 nearest-neighbour gate)

§2 names the three closest works and states the delta by data source and task, not title
(Ye & Chen = US anchor vs our EU anchor + no disagreement/recourse-robustness; Shivogo John
= explanation stability vs our recourse robustness across a real regime boundary; Krishna
et al. = metric source, cited as such). No "first XAI evaluation for credit" claim is made;
the contribution is explicitly the combination + EU mapping + recourse-robustness-under-
retraining as the wedge axis, per NOVELTY-GATE.md (the least-covered superlative is withdrawn).

## Deferred

- `.docx` conversion (native OMML equations, centred title, indented abstract, embedded
  figure/tables) deferred to G4 via `_shared-tools/md_to_docx.py`.
- Visual abstract deferred to G4.
- Figures (all 300 dpi, colour-blind-safe blue/orange, self-contained captions in-text):
  - `figures/Figure_1_recourse_robustness_regime.png` (§5.3) — regime recourse robustness
    vs bootstrap by model. From `results/xai_temporal_gse.json` via `code/make_temporal_figures.py`.
  - `figures/Figure_2_explanation_overlap_regime.png` (§5.4) — top-3 reason overlap regime
    vs bootstrap, by model and method. Same script/source.
  - `figures/Figure_3_battery.png` (§6) — the four-test in-sample battery panel (Taiwan).
    Renamed from Figure_1_battery.png; regenerated by `code/battery.py` at that path.
  - G4: embed the three PNGs in the `.docx`; captions already numbered in-text.
- `references/verified.csv` to be populated by the verification pass (currently empty).
- The equations in §4 are authored in LaTeX (`$$…$$`) for OMML conversion at G4.
