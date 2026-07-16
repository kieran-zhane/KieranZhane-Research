#!/usr/bin/env python3
"""
md_to_docx.py — shared manuscript converter for the UK-first paper programme.

Converts a MANUSCRIPT.md working draft into the submission deliverable: a
Microsoft Word .docx that satisfies the mandatory formatting standard in
05-paper-workspaces/PAPER-PROTOCOL.md:

  1. Equations   -> native Microsoft Word equations (OMML), produced by pandoc
                    from LaTeX math ($...$ inline, $$...$$ display) in the .md
                    source. Never images, never plain-text/Unicode.
  2. Title       -> centred, indented 2 cm left AND 2 cm right.
  3. Abstract    -> indented 1 cm left AND 1 cm right.
  4. Figures     -> embedded PNGs; Tables -> native Word tables.

The converter self-checks the output it produced and exits non-zero if any
requirement is unmet, so a non-compliant .docx can never pass gate G4 silently.

Usage
-----
    python3 md_to_docx.py <path/to/MANUSCRIPT.md> [output.docx] [--allow-no-math]

If output.docx is omitted, writes alongside the source as <PaperID>.docx.
--allow-no-math suppresses the hard failure when the source contains no LaTeX
math (only legitimate for a paper that genuinely has no equations).

Requires: pandoc (>=3), python-docx.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm

# --- The formatting standard (PAPER-PROTOCOL.md G4) ---------------------------
TITLE_INDENT_CM = 2.0
ABSTRACT_INDENT_CM = 1.0
INDENT_TOLERANCE_CM = 0.02  # rounding slack when reading values back

# $x$ / $$x$$  (ignoring escaped \$), or \(x\) / \[x\] single-backslash TeX
MATH_PATTERN = re.compile(r"(?<!\\)\$\$?[^$\n]|\\\(|\\\[")


# --- helpers ------------------------------------------------------------------
def _fail(msg: str) -> None:
    print(f"  FAIL: {msg}")


def _ok(msg: str) -> None:
    print(f"  ok:   {msg}")


def source_has_math(md_path: Path) -> bool:
    """True if the markdown source contains LaTeX math delimiters."""
    text = md_path.read_text(encoding="utf-8")
    # strip fenced code blocks so ``` $ ``` shell snippets don't count
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return bool(MATH_PATTERN.search(text))


def is_heading(par) -> bool:
    name = (par.style.name or "").lower()
    return name.startswith("heading") or name == "title"


def find_title(doc) -> "object | None":
    """The title is the first Title/Heading-1 paragraph with text."""
    for par in doc.paragraphs:
        name = (par.style.name or "").lower()
        if name in ("title", "heading 1") and par.text.strip():
            return par
    return None


# Labels that begin a new front-matter block and therefore END the abstract.
# The manuscripts are inconsistent: some use '## Highlights' (a real heading),
# others a bold '**Highlights**' paragraph. Only the abstract prose itself may
# receive the 1 cm indent — highlights/JEL/keywords must not.
_SECTION_LABELS = ("highlights", "jel", "keywords", "visual abstract", "graphical abstract")


def _ends_abstract(par) -> bool:
    if is_heading(par) and par.text.strip():
        return True
    if "list" in (par.style.name or "").lower():
        return True
    text = par.text.strip()
    if not text:
        return False
    low = text.lower()
    if any(low.startswith(lbl) for lbl in _SECTION_LABELS):
        return True
    # a short, fully-bold line acts as a section label
    runs = [r for r in par.runs if r.text.strip()]
    if runs and all(r.bold for r in runs) and len(text) < 60:
        return True
    return False


def find_abstract_block(doc) -> list:
    """
    The 'Abstract' heading plus the abstract prose only.

    Stops at the next heading OR the next front-matter label (Highlights, JEL,
    Keywords, ...), whichever comes first. The heading is indented with its body
    so the block reads as one unit; indenting only the body leaves the label
    hanging flush-left.
    """
    paragraphs = doc.paragraphs
    start = None
    for i, par in enumerate(paragraphs):
        txt = par.text.strip().lower().rstrip(":")
        if txt == "abstract" and (is_heading(par) or (par.runs and par.runs[0].bold)):
            start = i
            break
    if start is None:
        return []

    block = [paragraphs[start]]
    for par in paragraphs[start + 1:]:
        if _ends_abstract(par):
            break
        block.append(par)
    # trim trailing empties
    while block and not block[-1].text.strip():
        block.pop()
    return block


def apply_indent(par, cm: float, centre: bool = False) -> None:
    pf = par.paragraph_format
    pf.left_indent = Cm(cm)
    pf.right_indent = Cm(cm)
    if centre:
        pf.alignment = WD_ALIGN_PARAGRAPH.CENTER


def close_to(value, target_cm: float) -> bool:
    if value is None:
        return False
    return abs(value.cm - target_cm) <= INDENT_TOLERANCE_CM


def count_omml(docx_path: Path) -> int:
    """Count native Word equation objects (OMML) in the generated document."""
    with zipfile.ZipFile(docx_path) as z:
        xml = z.read("word/document.xml").decode("utf-8", "ignore")
    # <m:oMath> = an equation; <m:oMathPara> wraps display equations
    return xml.count("<m:oMath>") + xml.count("<m:oMath ")


def count_media(docx_path: Path) -> int:
    with zipfile.ZipFile(docx_path) as z:
        return sum(1 for n in z.namelist() if n.startswith("word/media/"))


# --- conversion ---------------------------------------------------------------
def run_pandoc(md_path: Path, out_path: Path) -> None:
    if shutil.which("pandoc") is None:
        sys.exit("pandoc not found on PATH — install it (brew install pandoc).")

    manuscript_dir = md_path.parent
    paper_dir = manuscript_dir.parent
    resource_path = ":".join(str(p) for p in (manuscript_dir, paper_dir))

    cmd = [
        "pandoc",
        str(md_path),
        "-o", str(out_path),
        # tex_math_dollars: $x$ / $$x$$ ; tex_math_single_backslash: \(x\) / \[x\]
        # Both are converted by pandoc into native OMML equation objects.
        "--from", "markdown+tex_math_dollars+tex_math_single_backslash+pipe_tables+raw_tex",
        "--to", "docx",
        "--resource-path", resource_path,
        "--standalone",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        sys.exit(f"pandoc failed:\n{proc.stderr}")
    if proc.stderr.strip():
        for line in proc.stderr.strip().splitlines():
            print(f"  pandoc: {line}")


def postprocess(out_path: Path) -> dict:
    doc = Document(str(out_path))

    title = find_title(doc)
    if title is None:
        sys.exit("Could not locate a title paragraph (expected a level-1 heading).")
    apply_indent(title, TITLE_INDENT_CM, centre=True)

    abstract = find_abstract_block(doc)
    for par in abstract:
        apply_indent(par, ABSTRACT_INDENT_CM)

    doc.save(str(out_path))
    return {"title_text": title.text.strip(), "abstract_paragraphs": len(abstract)}


def selfcheck(out_path: Path, expect_math: bool) -> bool:
    print("\nSelf-check:")
    doc = Document(str(out_path))
    passed = True

    # 1. Title
    title = find_title(doc)
    if title is None:
        _fail("no title paragraph found")
        passed = False
    else:
        pf = title.paragraph_format
        if pf.alignment == WD_ALIGN_PARAGRAPH.CENTER:
            _ok("title is centred")
        else:
            _fail(f"title not centred (alignment={pf.alignment})")
            passed = False
        if close_to(pf.left_indent, TITLE_INDENT_CM) and close_to(pf.right_indent, TITLE_INDENT_CM):
            _ok(f"title indents = {pf.left_indent.cm:.2f} cm L / {pf.right_indent.cm:.2f} cm R "
                f"({pf.left_indent.twips} twips each)")
        else:
            _fail(f"title indents wrong: L={pf.left_indent} R={pf.right_indent} (want {TITLE_INDENT_CM} cm)")
            passed = False

    # 2. Abstract
    abstract = find_abstract_block(doc)
    if not abstract:
        _fail("no Abstract block found")
        passed = False
    else:
        bad = [p for p in abstract
               if not (close_to(p.paragraph_format.left_indent, ABSTRACT_INDENT_CM)
                       and close_to(p.paragraph_format.right_indent, ABSTRACT_INDENT_CM))]
        if bad:
            _fail(f"{len(bad)}/{len(abstract)} abstract paragraphs lack {ABSTRACT_INDENT_CM} cm indents")
            passed = False
        else:
            tw = abstract[0].paragraph_format.left_indent.twips
            _ok(f"abstract: {len(abstract)} paragraph(s) at {ABSTRACT_INDENT_CM:.2f} cm L/R ({tw} twips each)")

    # 3. Native equations
    n_math = count_omml(out_path)
    if expect_math and n_math == 0:
        _fail("source contains LaTeX math but the .docx has 0 native (OMML) equations")
        passed = False
    elif n_math:
        _ok(f"{n_math} native Word equation object(s) (OMML) — editable in Word's equation editor")
    else:
        _ok("no equations expected and none present")

    # 4. Figures / tables
    n_media = count_media(out_path)
    n_tables = len(doc.tables)
    _ok(f"{n_media} embedded image(s); {n_tables} native Word table(s)")

    return passed


def main() -> None:
    ap = argparse.ArgumentParser(description="Convert MANUSCRIPT.md to the standard-compliant .docx.")
    ap.add_argument("source", type=Path)
    ap.add_argument("output", type=Path, nargs="?")
    ap.add_argument("--allow-no-math", action="store_true",
                    help="permit a source with no LaTeX math (paper genuinely has no equations)")
    args = ap.parse_args()

    md_path: Path = args.source.resolve()
    if not md_path.is_file():
        sys.exit(f"No such manuscript: {md_path}")

    if args.output:
        out_path = args.output.resolve()
    else:
        paper_id = md_path.parent.parent.name.split("-")[0]  # e.g. UK11
        out_path = md_path.parent / f"{paper_id}.docx"

    has_math = source_has_math(md_path)
    if not has_math and not args.allow_no_math:
        sys.exit(
            f"{md_path.name} contains no LaTeX math delimiters.\n"
            "Equations must be authored as LaTeX ($...$ / $$...$$) so pandoc can emit native\n"
            "Word equations (OMML). Convert the plain-text/Unicode equations first, or pass\n"
            "--allow-no-math if this paper genuinely has no equations."
        )

    print(f"Converting: {md_path}")
    print(f"Output:     {out_path}")
    run_pandoc(md_path, out_path)
    info = postprocess(out_path)
    print(f"\nTitle: {info['title_text'][:70]}...")

    if not selfcheck(out_path, expect_math=has_math):
        sys.exit("\nSELF-CHECK FAILED — .docx does not meet the G4 formatting standard.")
    print(f"\nPASS — {out_path.name} meets the G4 Word-formatting standard.")


if __name__ == "__main__":
    main()
