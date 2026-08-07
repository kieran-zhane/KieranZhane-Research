# Shared manuscript tooling

Two small tools that turn a `MANUSCRIPT.md` working draft into the **submission
deliverable**: a Microsoft Word `.docx` meeting the mandatory formatting standard
in [`../PAPER-PROTOCOL.md`](../PAPER-PROTOCOL.md) (gate G4).

## Why the `.md` still exists

The **deliverable is the `.docx`** — that is what gets read, reviewed and submitted.
The `.md` is retained only as the *version-controlled generation source*: it diffs
cleanly in git, it is what agents edit, and it lets any paper be regenerated
byte-for-byte after a correction. Nothing is authored directly in the `.docx`; if
the two ever disagree, regenerate.

## Usage

```bash
# 1. embed the figures referenced by each caption (idempotent)
python3 _shared-tools/embed_figures.py UK11-retrofit-resilience/manuscript/MANUSCRIPT.md

# 2. build the Word deliverable (writes manuscript/UK11.docx) and self-check it
python3 _shared-tools/md_to_docx.py UK11-retrofit-resilience/manuscript/MANUSCRIPT.md
```

`md_to_docx.py` exits **non-zero** if any requirement is unmet, so a
non-compliant `.docx` cannot pass G4 silently.

## The standard it enforces

| Requirement | Implementation | Verified as |
|---|---|---|
| **Native Word equations** | pandoc converts LaTeX (`$…$`, `$$…$$`, `\(…\)`, `\[…\]`) → OMML | `<m:oMath>` elements present; **not** `<w:drawing>` images. Editable in Word's equation editor |
| **Title** centred, indented 2 cm L/R | python-docx post-processing | `alignment=CENTER`, `left/right_indent = 1134 twips` |
| **Abstract** indented 1 cm L/R | python-docx post-processing | `left/right_indent = 567 twips` |
| Figures embedded | `embed_figures.py` + pandoc `--resource-path` | count of `word/media/*` entries |
| Native Word tables | pandoc pipe-table conversion | `len(doc.tables)` |
| **URL integrity** | underscores escaped in bare URLs before conversion | every source URL located in the output; build **fails** if any is corrupted |
| **Superscript `[n]` citations** | post-conversion pass over the built document | every in-text citation group raised; build **fails** if one is left on the baseline |

The abstract block deliberately stops at the first heading **or** front-matter
label (`Highlights`, `JEL`, `Keywords`, `Visual abstract`), because the
manuscripts are inconsistent — some use `## Highlights`, others a bold
`**Highlights**` paragraph. Only the abstract prose is indented.

## Authoring rule for manuscript agents

**Write all mathematics as LaTeX from the outset.** Plain-text/Unicode equations
(e.g. `fp_it = β · ECOstock_i,t−1 + α_i`) convert to unreadable Word text.
`md_to_docx.py` refuses to run on a source with no LaTeX math unless
`--allow-no-math` is passed, so this failure mode is caught at build time.

## Requirements

- pandoc ≥ 3 (`brew install pandoc`)
- `python-docx` (`pip install python-docx`)


## The citation superscript pass

House style is *superscript `[n]` in first-appearance order*. **Write the markers as
plain `[n]` or `[n,m]` in the markdown.** Do not write `^[n]^`: that is pandoc's
inline-footnote syntax and produces a footnote, not a raised marker. `md_to_docx.py`
raises the markers itself, after conversion.

Because about forty papers build from this file, the pass is guarded twice, and a
marker raised in error is treated as worse than the bug it fixes:

1. A group is raised only if **every number in it is an entry number of that
   manuscript's own reference list** (read from the markdown, in either the
   `[12] Author ...` or the ordered-list `12. Author ...` form). This is what keeps
   integer intervals on the baseline: UK-M3's probability range `[0, 1]` and UK-17's
   count intervals `[1,892, 3,438]` both match the bracket pattern and neither is a
   citation. It is also the guard for papers that do not use numeric citations: no
   numbered reference list means nothing is raised at all.
2. A group at character offset 0 of its paragraph is a reference-list entry number,
   and stays on the baseline.

Runs pandoc already raised are left alone, so the pass is idempotent and safe on the
papers that use the escaped `^\[n\]^` source convention instead (UK-2, UK-37).

The self-check re-opens the saved `.docx` and fails the build if any group that
passed both guards is still on the baseline. The one way to trigger that is markup
inside the brackets, which splits the group across runs; write the group plain.

## The URL guard

Pandoc can parse underscores in an *unlinked* URL as emphasis markup, silently
corrupting the link in the `.docx`. This was found in the wild: a gov.uk filename
`Handbook__2026_Fuel_Poverty_Statistics_Publication_.pdf` rendered as
`Handbook_2026...Publication.pdf` — a dead link in the deliverable, invisible unless
someone clicked it.

`md_to_docx.py` therefore escapes underscores in bare URLs before calling pandoc
(converting from a temporary copy; the author's source is never mutated), and the
self-check then extracts every URL from the source and asserts it is present in the
output. A corrupted URL fails the build rather than shipping.
