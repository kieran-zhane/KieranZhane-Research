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
- **The manuscript deliverable is a Microsoft Word document (`.docx`), not the `.md` working draft.** The `.md` is only the drafting/version-control source; every paper must produce `manuscript/<UKxx>.docx` at G4.

### House style (mandatory — current AND all future manuscripts)

Enforced automatically by `05-paper-workspaces/_shared-tools/md_to_docx.py`, which
self-checks its own output and exits non-zero on any violation.

| Element | Requirement |
|---|---|
| **Font** | Times New Roman, black, throughout |
| **Title** | centred, 2 cm indent each side, **16 pt** |
| **Author info** | centred, 12 pt — `Kieran Zhane` / `Independent Author` / `kieranzhane@gmail.com` |
| **Abstract heading** | centred, 12 pt **bold** |
| **Abstract body** | justified, 1 cm indent left and right, 12 pt |
| **All other headings** | 12 pt **bold**, left aligned |
| **Body text** | 12 pt, justified |
| **Equations** | authored as LaTeX (`$…$`, `$$…$$`) in the `.md`; converted to **native Word equations (OMML)** by pandoc — never images, never plain-text/Unicode |
| **Figures / tables** | figures embedded (300 dpi PNG); tables as native Word tables; superscript `[n]` references preserved |
| Drafting metadata | `Target journal:` / `Manuscript type:` / `Status:` lines are stripped from the `.docx` (they remain in the `.md` for internal tracking) |

### Language standard (mandatory)

- **Scientific register only.** No rhetorical flourishes, editorialising, or literary phrasing.
- **No em dashes (—).** Restructure the sentence, or use a comma, semicolon, colon, or parentheses as the grammar requires. Do not simply substitute one punctuation mark for another where the sentence needs rewriting.
- **No bold or italics for emphasis or for structuring text.** Bold is reserved for headings (per the table above); italics only where convention dictates (`et al.`, `in silico`, species names, and similar).
- Manuscript agents must write to this standard from the outset; `md_to_docx.py` reports residual bold/italic runs in body text so cleanup gaps are visible rather than silent.

## Stage gates per paper

| Gate | Meaning |
|---|---|
| G0 scaffold | Folder + protocol in place |
| G1 data-real | All lead datasets downloaded/verified; manifest written; blockers documented |
| G2 results-real | Core analysis executed; RESULTS.md populated; figures generated. **The audit must name the single statistic that carries the abstract and attack that first**, against at least the two most obvious confounds in the paper's own data — before any construction defence or robustness appendix is reviewed. Where a subgroup/restriction check is run, it must report the statistic the restriction exists to inform, not a neighbouring one. (Added after UK-12: its headline was an off-gas artefact; the restriction that would have caught it was run, and only the statistic it did not damage was reported. See ADJUDICATIONS §A9.) A reproducibility claim is itself a claim: "every number reproduces by running the scripts" must be true of every number, including appendix bounding exercises. |
| G3 draft | Full manuscript with computed results; dedicated reference-verification agent pass complete. **Plus a mandatory nearest-neighbour search**: the manuscript must name the three closest existing works and state the delta explicitly in §2. Search by *topic and data source*, not title — and specifically ask "who else has already done this with this data?" (Added after three papers in a row shipped false or unexamined novelty claims: UK-12 claimed to combine "two open national datasets that had never been combined" when DESNZ's NEED has linked them for years; UK-2 claimed a gap while Littlechild (2021, *Economic Affairs*) had made its thesis in a peer-reviewed venue, uncited; UK-11 missed two nearest neighbours, one of which falsified its "closest antecedent" claim. Reference verification checks whether a citation supports its claim — it does **not** check whether the paper's novelty claim is true. That is a separate job and it is now this one.) A "first" claim is a claim, and is checked. |
| G4 formatted | Journal-formatted **`.docx`** (native OMML equations; title centred + 2 cm L/R indent; abstract 1 cm L/R indent; embedded figures/tables) via the shared converter + visual abstract + repo cleaned |
| **G5 red-teamed** | **Three independent red-team agents review the complete paper explicitly from the viewpoint of the primary target journal's reviewers** (full referee reports: contribution, identification, robustness, framing, presentation, desk-rejection risks). All suggested changes are implemented; where reviewers contradict each other, the supervisor adjudicates and records the resolution. A `manuscript/response-to-reviewers.md` documents every point → change made. Reference re-verification re-runs if citations changed. Only after G5 is a paper submission-ready. |

## Agent assignment policy (standing instruction, 15 Jul 2026)

- **Fable 5** agents: all deep research, empirical pipelines, and coding.
- **Sonnet 5** agents: documentation, file organisation, GitHub uploading.
- **Reference verification:** dedicated per-paper agents (accuracy-critical → Fable 5); prefer highest-impact peer-reviewed sources over websites.
- **Red team (G5):** three Fable 5 agents per completed paper, each briefed as a distinct referee persona for the primary target journal (e.g., for Energy Economics: an energy economist on identification, an econometrician on methods/robustness, an editor-adjacent generalist on contribution/framing/desk-rejection risk). Reports are independent (agents do not see each other's reviews). All suggestions implemented per the standing instruction; contradictions adjudicated by the supervisor and documented.

**Registration blockers requiring the user (documented, not worked around):** UKDS/Understanding Society access (UK-3); EPC bulk register GOV.UK One Login (UK-1, UK-5, UK-12 property-level tier); ENTSO-E/Elexon API keys where endpoints require them.
