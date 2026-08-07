# Shared tooling

| Tool | Job |
|---|---|
| [`candidate_space.py`](#candidate_spacepy--derive-the-candidate-space-never-accept-one) | Derives the specification space from a paper's own code and returns true extremes with their winning cells |
| `embed_figures.py` + `md_to_docx.py` | Turn `MANUSCRIPT.md` into the submission `.docx` |

---

# `candidate_space.py` — derive the candidate space, never accept one

## The defect it removes

Seventeen of eighteen papers in this programme carry the same defect. Robustness
is explored **one dimension at a time from a chosen base cell** — vary the
clustering level holding everything else fixed, then vary the window holding
everything else fixed — and the extremes of that **star** are published as if
they bounded the whole **product** space of specifications. They do not.

A star through a base cell touches `1 + Σ_d (|D_d| − 1)` cells out of
`Π_d |D_d|`. For UK-37 that is **21 of 6,720**: three tenths of one per cent.
Every time the product space was derived programmatically in this programme, the
true extreme sat **outside** the published range, and in the unfavourable
direction. The same root produces the second signature — thresholds registered
before the cut space is derived — which is why 82 of 266 claims have no
admissible test.

## The authoring rule

> **A least-favourable cut may only be reported through this module.**
>
> No number described as a bound, a range, a worst case, a least-favourable cut,
> or "robust to" may enter a `RESULTS.md`, a manuscript, or a response to
> reviewers unless it came from `CandidateSpace.extremes(...)`, and it must be
> reported **beside its winning cell** — protocol v2's first mechanical rule. Use
> `ExtremeResult.report()` or `.claims()`, which cannot emit a bare extreme:
> every claim they produce carries the cell that produced it.
>
> A hand-written candidate list is inadmissible. The module refuses one and says
> why.

## What it does

1. **Discovers** the dimensions the pipeline varies by inspecting its source with
   `ast` — module literals, config dicts, dict keys and filtered items, argument
   defaults, loop and comprehension iterables, keyword-argument literals,
   comparison switches, subscript-assigned column keys. **Levels are read off the
   code; they are never passed in.**
2. **Forms the full product** and marks cells inadmissible only where a
   combination is *impossible*, never where it is merely unfavourable. Each
   exclusion carries a closed-vocabulary `kind` and a written reason, and every
   excluded cell is retained with the rule that excluded it.
3. **Evaluates** a caller-supplied statistic over the admissible cells and
   returns the true minimum and maximum, the **winning cell** for each, and the
   count of cells evaluated.
4. **Prints the winning cell beside every reported extreme.**
5. **Refuses a hand-written list** and explains that this is the defect.

It also measures the defect directly: `ExtremeResult.star_comparison(base_cell)`
reports what a one-at-a-time star through your base cell *would* have published,
and whether the true extreme lies outside it.

## Usage

```python
import sys; sys.path.insert(0, ".../_shared-tools")
from candidate_space import CandidateSpace, module_literal, for_loop_levels

space = CandidateSpace(paper="UK-2", claim="A1 dAIC price-level race")
a1 = space.add_source(".../code/v2/a1_price_level_race.py", alias="a1")

space.add_dimension("D_offset",    for_loop_levels(a1, target="off"))
space.add_dimension("D_sample",    for_loop_levels(a1, target="samp"))
space.add_dimension("D_covariate", module_literal(a1, "LEVEL"))
space.add_dimension("D_dummy",     for_loop_levels(a1, target="wd"))

space.exclude_when(
    "cap_era_dummy_is_singular",
    lambda c: c["D_sample"] == "cap_era" and c["D_dummy"] is True,
    kind="degenerate",
    reason="on the cap-era subsample cap_in_force is identically 1, so the "
           "dummy column duplicates the intercept and the design is singular.")

space.build()                       # audits, then forms the product
res = space.extremes(dAIC)          # your statistic, one float per cell
print(res.report(direction="min", base_cell=my_base))
```

### Extractors

Levels come only from these. Each raises `DiscoveryError` if it matches nothing.

| Extractor | Reads |
|---|---|
| `module_literal(src, NAME)` | `NAME = [...]`, resolving names and `+` concatenation |
| `subscript_assign(src, container, key)` | `cfg["key"] = [...]` |
| `dict_keys(src, NAME)` | keys of a module dict, values left unevaluated |
| `dict_values(src, NAME, keys=…)` | values of a module dict |
| `dict_items_where(src, NAME, pred, why=…)` | keys whose `(key, value)` satisfies a rule over the code's own vocabulary |
| `for_loop_levels(src, target=…, select=…, why=…)` | literal loop and comprehension iterables, selected by the pipeline's own loop-variable name |
| `keyword_literals(src, argname)` | every literal passed as `argname=` |
| `keyword_names(src, argname)` | every symbol passed as `argname=` |
| `arg_default(src, func, argname)` | a function argument's default |
| `off_level(label, anchor)` | the "switch off" level of an optional knob; **refuses** unless the anchor really resolves to `None`/`False`/`0`/`""` |
| `function_level(label, src, funcname)` | a level naming an estimator the pipeline *defines* |
| `assigned_subscript_keys(src, within=…)` | string keys assigned as `frame["key"] = …` |
| `comparison_literals(src, varname)` | the arms of an equality switch |
| `data_derived(fn, anchor, note)` | the one escape hatch: levels **computed** by `fn()` at build time, flagged runtime-derived. Takes a *callable*; a list is refused |

`LevelSet` supports `+` (union, both provenances kept), `.map(fn)` (injective
relabelling), `.select(pred, why)` and `.as_single_level()`.

### Admissibility

`exclude_when(name, predicate, kind, reason)`. `kind` must come from the closed
vocabulary — `structural`, `undefined`, `degenerate`, `not_published`,
`out_of_universe` — all of which mean *cannot exist*. The module **refuses** a
reason that reads as a preference ("unfavourable", "conservative",
"implausible", "adverse", …), because dropping the unfavourable corner is the
defect. It also refuses when the rules together remove more than 90 % of the
product, which is how a base cell gets dressed up as a space.

## How it fails loudly

A tool that silently enumerates the wrong space is worse than the defect it
replaces, because it carries authority. So:

- every extractor **raises** when it matches nothing, rather than yielding an
  empty or partial dimension;
- `build()` scans each audited source for **varying constructs** — literal loop
  iterables, module sequences and dicts, keyword grids, equality switches,
  `itertools.product` calls — and raises `UnderEnumerationError` listing any that
  **no dimension claims and no reason dismisses**. Constructs are grouped by
  their *level set*, so one judgement covers every site with the same levels;
- `dismiss(key, reason)` requires a written reason, and every dismissal is
  printed in the report so a reader can check the judgements one by one;
- `add_source(..., audit=False)` requires an `audit_off_reason`;
- a statistic computable on less than half the admissible cells raises
  `CoverageError`; on none, it raises regardless;
- a product above 200,000 cells raises `SpaceTooLargeError` rather than risk
  memory — move a dimension to `role="stratum"` and evaluate per stratum;
- names that resolve differently in two sources raise rather than one being
  picked.

## What it cannot discover

**The count is a lower bound on the true space.** `limitations()` restates this
in every report.

| | |
|---|---|
| **L1** | Dimensions varied **outside the files you point it at** — a notebook, a shell wrapper, a Makefile, an un-added module. Every file parsed is named with its sha256. |
| **L2** | Dimensions varied by **editing a file between runs**. If a threshold was changed by hand, the run repeated, and the number written down, the code carries one level and the paper carries two. No parser can see this. Fingerprints are recorded so a later reader can tell which text was read. |
| **L3** | Levels **built at runtime from data** do not resolve statically. `data_derived()` is the honest escape hatch and flags the dimension. |
| **L4** | **Continuous parameters** are enumerated only at the values the code names. |
| **L5** | Sources added with `audit=False` are read for levels but not scanned for missed dimensions. |
| **L6** | Dimensions realised by **mutating global state** between calls rather than by a parameter. (UK-37's `global COMPARE_YEARS` reassignment is a live example.) |

## Tests

```bash
_shared-credit-data/.venv/bin/python _shared-tools/candidate_space.py --selftest
_shared-credit-data/.venv/bin/python _shared-tools/tests/test_uk37_space.py
_shared-credit-data/.venv/bin/python _shared-tools/tests/test_uk02_a1_space.py
```

**UK-37 — reproduces a certified answer.** UK-37's bespoke
`discover_candidate_space()` certified **6,720** admissible non-year cells in
`results/within_perimeter.json`. The shared module rebuilds that space from the
same pipeline sources and matches **dimension by dimension** (3 · 1 · 4 · 2 · 4 ·
3 · 6 · 2 · 4 = 13,824 product; two rules remove 6,144 and 960; 6,720
admissible; × 16 year strata = 107,520), against a closed-form check
`5 × 7 × 192 = 6,720` that does not re-run the same loop. The audit surfaced 23
further varying constructs, each of which had to be claimed or dismissed with a
reason — including `PAIRINGS`, which carries a *pooled* perimeter the space
deliberately does not range over.

**UK-2 A1 — checked against an independent hand count.** 2 offsets × 2 samples ×
5 covariates × 2 dummy = **40** product cells, less the 10 cap-era cells carrying
a dummy that duplicates the intercept, = **30** admissible. The module agrees.
Run on the paper's real ΔAIC statistic, the true least-favourable cut is
**18.16** at *(SOQ offset, full sample, elec price, no dummy)*, while the
one-at-a-time star through the base cell — touching 7 of 30 cells — would have
reported **20.90**. The star understates the adverse direction by 2.74 and misses
the true maximum by 26.35. Both readings clear the registered 2.0 threshold here,
so A1's verdict is unchanged; the star was right by luck, not by construction.

---

# Manuscript tooling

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
