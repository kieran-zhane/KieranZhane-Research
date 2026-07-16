# Paper Production Protocol — applies to all 12 papers

**Status:** governing document for `05-paper-workspaces/` · July 2026

## Research integrity (non-negotiable)

1. **Every reported number is computed.** No statistic, coefficient, count, or figure may appear in any manuscript unless it was produced by code in `code/` running on data in `data/` whose provenance is documented. Sections awaiting execution carry the explicit marker **[PENDING — pipeline not yet run]**.
2. **No simulated stand-ins for real data.** Synthetic data may be used only for method illustration, and must be labelled as synthetic in the figure caption and text.
3. **References are real and checked.** Every citation must be verified against the actual source (DOI resolving, or stable URL for datasets/regulatory documents) and must support the specific claim it is attached to. A `references/verified.csv` per paper logs: citation → DOI/URL → claim supported → date checked. **A dedicated reference-verification agent pass is mandatory before any manuscript advances to G3/G4**, and citations must prefer the highest-impact peer-reviewed journal sources over websites wherever a peer-reviewed source for the claim exists (websites/reports reserved for datasets, regulation, and market facts with no academic equivalent).
4. **Data licences respected.** Raw bulk data is never committed to git (see `.gitignore`); `data/raw/` holds download scripts and manifests (URL, date, checksum), not the payload, unless the file is small and its licence permits redistribution.

## Per-paper folder structure

```
UKxx-slug/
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

## Manuscript standard

- **Structure:** Title (catchy but truthful) · Abstract (≤250 words) · Visual abstract · 1 Introduction (gap, contribution, preview) · 2 Literature · 3 Data (provenance table) · 4 Methods (full specification) · 5 Results · 6 Robustness · 7 Discussion & policy implications · 8 Conclusion · References · Appendix (supplementary tables/figures).
- **Referencing:** superscript numeric markers [1] in order of appearance; full list before appendix; every entry with DOI where one exists (user-specified style; re-check target journal's house style at submission and convert then).
- **Figures:** numbered (`Figure 1: …`) with self-contained captions; axis labels with SI units where applicable; colour-blind-safe palette; readable at single-column width.
- **Tables:** numbered (`Table 1: …`); main body holds only tables essential to the argument; the rest go to the appendix.
- **Python** for all analysis (pinned `requirements.txt` at workspace root).
- **The manuscript deliverable is a Microsoft Word document (`.docx`), not the `.md` working draft.** The `.md` is only the drafting/version-control source; every paper must produce `manuscript/<UKxx>.docx` at G4. Mandatory Word-formatting standard (applies to current AND all future manuscripts):
  - **Equations** are authored in LaTeX math (`$…$` inline, `$$…$$` display) in the `.md` source and converted to **native Microsoft Word equations (OMML)** via pandoc — never images, never plain-text/Unicode fallbacks. Manuscript agents must write all mathematics as LaTeX from the outset so the converter produces editable, readable Word equations.
  - **Title:** centred, and indented 2 cm on the left and 2 cm on the right.
  - **Abstract:** indented 1 cm on the left and 1 cm on the right.
  - Figures embedded (300 dpi PNGs), tables as native Word tables, superscript `[n]` references preserved.
  - Produced by the shared converter `05-paper-workspaces/_shared-tools/md_to_docx.py` (pandoc → OMML, then python-docx post-processing for the title/abstract indents) so formatting is identical across all papers.

## Stage gates per paper

| Gate | Meaning |
|---|---|
| G0 scaffold | Folder + protocol in place |
| G1 data-real | All lead datasets downloaded/verified; manifest written; blockers documented |
| G2 results-real | Core analysis executed; RESULTS.md populated; figures generated |
| G3 draft | Full manuscript with computed results; dedicated reference-verification agent pass complete |
| G4 formatted | Journal-formatted **`.docx`** (native OMML equations; title centred + 2 cm L/R indent; abstract 1 cm L/R indent; embedded figures/tables) via the shared converter + visual abstract + repo cleaned |
| **G5 red-teamed** | **Three independent red-team agents review the complete paper explicitly from the viewpoint of the primary target journal's reviewers** (full referee reports: contribution, identification, robustness, framing, presentation, desk-rejection risks). All suggested changes are implemented; where reviewers contradict each other, the supervisor adjudicates and records the resolution. A `manuscript/response-to-reviewers.md` documents every point → change made. Reference re-verification re-runs if citations changed. Only after G5 is a paper submission-ready. |

## Agent assignment policy (standing instruction, 15 Jul 2026)

- **Fable 5** agents: all deep research, empirical pipelines, and coding.
- **Sonnet 5** agents: documentation, file organisation, GitHub uploading.
- **Reference verification:** dedicated per-paper agents (accuracy-critical → Fable 5); prefer highest-impact peer-reviewed sources over websites.
- **Red team (G5):** three Fable 5 agents per completed paper, each briefed as a distinct referee persona for the primary target journal (e.g., for Energy Economics: an energy economist on identification, an econometrician on methods/robustness, an editor-adjacent generalist on contribution/framing/desk-rejection risk). Reports are independent (agents do not see each other's reviews). All suggestions implemented per the standing instruction; contradictions adjudicated by the supervisor and documented.

**Registration blockers requiring the user (documented, not worked around):** UKDS/Understanding Society access (UK-3); EPC bulk register GOV.UK One Login (UK-1, UK-5, UK-12 property-level tier); ENTSO-E/Elexon API keys where endpoints require them.
