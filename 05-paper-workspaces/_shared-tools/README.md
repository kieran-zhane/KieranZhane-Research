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
