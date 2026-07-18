# UK-M3 manuscript — DRAFT-STATUS

Manuscript: `manuscript/MANUSCRIPT.md`
Target journal: European Journal of Operational Research (EJOR); secondary Decision Support Systems.
Draft date: 2026-07-18 · Gate: G3 draft (data-independent parts to final quality; empirical headline pre-registered).

## One-line status

The battery, its supervisory mapping, the formal metric definitions, the pre-registered
regime-boundary analysis plan, and the machinery demonstration are written to final
quality. The empirical headline (recourse robustness across a real macroeconomic regime
boundary) is stated throughout as a pre-registered hypothesis, because the Freddie
Mac / Fannie Mae loan-performance base is registration-gated and has not been run. The
only real numbers in the paper are the UCI Taiwan machinery demo, labelled as such
everywhere.

## Section-by-section state

| Section | State | Note |
|---|---|---|
| Title / author block | FINAL | Author block exact per PAPER-PROTOCOL. |
| Abstract | FINAL (348 words) | Over the 250-word protocol target, matching the M1 G3 precedent (~350). Trim candidate at G4 if EJOR house limit is stricter. Results handling honest: no GSE result. |
| Highlights | FINAL | Five bullets; contribution = battery + EU-supervisory mapping; wedge named; no "first" claim. |
| 1 Introduction | FINAL | Gap, contribution, honest results-scope, preview. |
| 2 Related work | FINAL | Explicit delta vs Ye & Chen 2025 [5], Shivogo John 2025 [4], Krishna et al. 2022 [1] (metric source, not competitor). Satisfies the G3 nearest-neighbour gate. |
| 3 Supervisory mapping | FINAL | Pinned verbatim EBA/ECB quotes with page anchors, one short sentence per criterion. Honest disclaimer + the two "actionable" / "no recourse clause" caveats retained from battery_spec.md. |
| 4 The battery | FINAL | Formal, pre-specified metric definitions; matches battery.py / explainers.py / models.py exactly. |
| 5 Analysis plan | FINAL (pre-registered) | GSE regime taxonomy, splits, wedge hypothesis H1–H3, confound attacks, reproducibility. No number is a result. |
| 6 Machinery demonstration | RESULTS-REAL (Taiwan only) | All numbers trace to battery_report.json; labelled machinery demo on a single 2005 cross-section throughout. Positive controls (linear identity, monotone) documented as firing. |
| 7 Discussion | FINAL | Disagreement-as-adverse-action, recourse wedge, monotone constraint, regulatory relevance, four limitations. |
| 8 Conclusion | FINAL | Honest: hypothesis not finding. |
| References | DRAFT — needs verification pass | 14 refs, first-appearance [n] order, Harvard, before appendix. See TODOs. |
| Appendix A–E | FINAL | Zoo, features/priors, good-standing reference, covariate-shift stub rationale, reproduction. |

## Results honesty (load-bearing)

- No GSE / temporal / regime-boundary result exists. Every such statement in §5 and §7.2
  is a pre-registered hypothesis or plan, explicitly marked.
- The only real numbers are the UCI Taiwan machinery demo (§6), sourced from
  `code/battery_report.json`, and are labelled "machinery demonstration on a single 2005
  cross-section, not an empirical finding" in every table caption and in the section text.
- The covariate-shift retrain (Table 5, final column) is a labelled stub for the GSE
  regime arm, not the headline; Appendix D states why it is not a regime boundary.
- Numbers were transcribed from the JSON to two or three significant figures; a G4 pass
  should re-verify each table cell against `battery_report.json` mechanically.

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
retraining as the least-covered axis, per NOVELTY-GATE.md.

## Deferred

- `.docx` conversion (native OMML equations, centred title, indented abstract, embedded
  figure/tables) deferred to G4 via `_shared-tools/md_to_docx.py`.
- Visual abstract deferred to G4.
- Figure: §6 references the battery figure (`figures/Figure_1_battery.png`, already
  generated). A G4 pass should give it a numbered, self-contained caption in the manuscript
  and confirm 300 dpi / colour-blind-safe palette; the manuscript currently reports the §6
  results in tables and does not yet embed the figure.
- `references/verified.csv` to be populated by the verification pass (currently empty).
- The equations in §4 are authored in LaTeX (`$$…$$`) for OMML conversion at G4.
