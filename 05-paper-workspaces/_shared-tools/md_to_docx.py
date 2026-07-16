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
import copy
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

# --- The house style (PAPER-PROTOCOL.md G4) -----------------------------------
FONT_NAME = "Times New Roman"
FONT_COLOUR = RGBColor(0x00, 0x00, 0x00)  # black
TITLE_PT = 16
BODY_PT = 12

TITLE_INDENT_CM = 2.0
ABSTRACT_INDENT_CM = 1.0
INDENT_TOLERANCE_CM = 0.02  # rounding slack when reading values back

# Author block, inserted immediately below the title (centred, 12 pt).
AUTHOR_BLOCK = ["Kieran Zhane", "Independent Author", "kieranzhane@gmail.com"]

# Drafting metadata that must not appear in the submission deliverable.
DRAFT_META_PREFIXES = (
    "target journal", "manuscript type", "manuscript stage", "status:", "status ",
)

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


def style_run(run, size_pt: int, bold: "bool | None" = None) -> None:
    """Force Times New Roman / black / size on a run (all script ranges)."""
    run.font.name = FONT_NAME
    run.font.size = Pt(size_pt)
    run.font.color.rgb = FONT_COLOUR
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = rpr.makeelement(qn("w:rFonts"), {})
        rpr.insert(0, rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), FONT_NAME)
    if bold is not None:
        run.font.bold = bold


def style_paragraph(par, size_pt: int, bold: "bool | None" = None) -> None:
    for run in par.runs:
        style_run(run, size_pt, bold)


def set_document_defaults(doc) -> None:
    """Times New Roman / 12 pt / black as the document-wide default."""
    for style_name in ("Normal", "Body Text"):
        try:
            st = doc.styles[style_name]
        except KeyError:
            continue
        st.font.name = FONT_NAME
        st.font.size = Pt(BODY_PT)
        st.font.color.rgb = FONT_COLOUR
        rpr = st.element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = rpr.makeelement(qn("w:rFonts"), {})
            rpr.insert(0, rfonts)
        for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            rfonts.set(qn(attr), FONT_NAME)


def delete_paragraph(par) -> None:
    par._element.getparent().remove(par._element)


def drop_draft_metadata(doc, stop_at) -> int:
    """Remove drafting-only front matter (Target journal / Status / ...)."""
    removed = 0
    for par in list(doc.paragraphs):
        if par is stop_at:
            break
        low = par.text.strip().lower()
        if low and any(low.startswith(p) for p in DRAFT_META_PREFIXES):
            delete_paragraph(par)
            removed += 1
    return removed


def insert_author_block(doc, title_par) -> list:
    """
    Insert the centred 12 pt author block directly beneath the title.

    Note: doc.paragraphs builds new wrapper objects on every access, so identity
    must be tracked through the underlying lxml elements (par._p), never through
    the Python objects.
    """
    from docx.text.paragraph import Paragraph

    created = []
    anchor = title_par._p  # insert each new <w:p> after the title element
    for line in AUTHOR_BLOCK:
        new_p = copy.deepcopy(title_par._p)
        # strip the title's runs/properties, keep a clean paragraph shell
        for child in list(new_p):
            new_p.remove(child)
        anchor.addnext(new_p)
        anchor = new_p
        par = Paragraph(new_p, title_par._parent)
        par.style = doc.styles["Normal"]
        par.add_run(line)
        par.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.paragraph_format.left_indent = Cm(0)
        par.paragraph_format.right_indent = Cm(0)
        style_paragraph(par, BODY_PT, bold=False)
        created.append(par)
    return created


def author_block_present(doc) -> bool:
    texts = [p.text.strip() for p in doc.paragraphs[:8]]
    return AUTHOR_BLOCK[0] in texts and AUTHOR_BLOCK[2] in texts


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
URL_RE = re.compile(r"https?://[^\s<>()\[\]`\"']+")


def extract_source_urls(md_path: Path) -> set:
    """
    URLs as they should appear in the rendered document.

    Markdown escapes (\\_ , \\* ...) are authoring artefacts, not part of the URL:
    a source may already carry `Handbook\\_\\_2026` to defend against pandoc's
    emphasis parsing, while the .docx correctly renders `Handbook__2026`. Strip
    the escapes before comparing, or the guard reports a false corruption.
    """
    text = md_path.read_text(encoding="utf-8")
    urls = set()
    for u in URL_RE.findall(text):
        u = re.sub(r"\\([_*~])", r"\1", u)  # unescape
        urls.add(u.rstrip(".,;:"))
    return urls


def protect_urls(text: str) -> "tuple[str, int]":
    """
    Escape underscores inside bare URLs.

    Pandoc can parse underscores in an unlinked URL as emphasis markup, which
    silently corrupts the URL in the .docx (observed in a gov.uk filename:
    'Handbook__2026_Fuel_Poverty_Statistics_Publication_.pdf' rendered as
    'Handbook_2026...Publication.pdf' — a dead link in the deliverable).
    URLs already inside markdown link syntax — ](...) or <...> — are left alone.
    """
    fixed = 0

    def repl(m: "re.Match") -> str:
        nonlocal fixed
        url = m.group(0)
        start = m.start()
        prev = text[max(0, start - 2):start]
        if prev.endswith("](") or prev.endswith("<"):
            return url  # already a proper link/autolink
        if "_" not in url or "\\_" in url:
            return url
        fixed += 1
        return url.replace("_", r"\_")

    return URL_RE.sub(repl, text), fixed


def run_pandoc(md_path: Path, out_path: Path) -> None:
    if shutil.which("pandoc") is None:
        sys.exit("pandoc not found on PATH — install it (brew install pandoc).")

    manuscript_dir = md_path.parent
    paper_dir = manuscript_dir.parent
    resource_path = ":".join(str(p) for p in (manuscript_dir, paper_dir))

    # Convert from a URL-protected copy; never mutate the author's source.
    src_text = md_path.read_text(encoding="utf-8")
    safe_text, n_fixed = protect_urls(src_text)
    if n_fixed:
        print(f"  url-guard: escaped underscores in {n_fixed} bare URL(s) for conversion")
    tmp = manuscript_dir / ".md_to_docx_tmp.md"
    tmp.write_text(safe_text, encoding="utf-8")

    cmd = [
        "pandoc",
        str(tmp),
        "-o", str(out_path),
        # tex_math_dollars: $x$ / $$x$$ ; tex_math_single_backslash: \(x\) / \[x\]
        # Both are converted by pandoc into native OMML equation objects.
        "--from", "markdown+tex_math_dollars+tex_math_single_backslash+pipe_tables+raw_tex",
        "--to", "docx",
        "--resource-path", resource_path,
        "--standalone",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    tmp.unlink(missing_ok=True)
    if proc.returncode != 0:
        sys.exit(f"pandoc failed:\n{proc.stderr}")
    if proc.stderr.strip():
        for line in proc.stderr.strip().splitlines():
            print(f"  pandoc: {line}")


def postprocess(out_path: Path) -> dict:
    doc = Document(str(out_path))
    set_document_defaults(doc)

    title = find_title(doc)
    if title is None:
        sys.exit("Could not locate a title paragraph (expected a level-1 heading).")

    # --- drafting metadata is not part of a submission ---
    removed = 0
    for par in list(doc.paragraphs):
        low = par.text.strip().lower()
        if low and any(low.startswith(p) for p in DRAFT_META_PREFIXES):
            delete_paragraph(par)
            removed += 1

    # --- title: centred, 2 cm each side, 16 pt ---
    apply_indent(title, TITLE_INDENT_CM, centre=True)
    style_paragraph(title, TITLE_PT)

    # --- author block: centred, 12 pt, directly beneath the title ---
    if author_block_present(doc):
        authors = [p for p in doc.paragraphs[:8] if p.text.strip() in AUTHOR_BLOCK]
        for p in authors:
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            style_paragraph(p, BODY_PT, bold=False)
    else:
        authors = insert_author_block(doc, title)

    # --- abstract: heading centred 12 pt bold; body justified, 1 cm each side ---
    abstract = find_abstract_block(doc)
    for i, par in enumerate(abstract):
        apply_indent(par, ABSTRACT_INDENT_CM)
        if i == 0 and is_heading(par):
            par.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            style_paragraph(par, BODY_PT, bold=True)
        else:
            par.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            style_paragraph(par, BODY_PT)

    # Identity must be tracked via the lxml elements: doc.paragraphs returns new
    # wrapper objects on every access, so `is` / id() comparisons are unreliable.
    skip = {id(p._p) for p in abstract} | {id(p._p) for p in authors} | {id(title._p)}

    # --- every other paragraph ---
    for par in doc.paragraphs:
        if id(par._p) in skip:
            continue
        if is_heading(par) and par.text.strip():
            # all other headings: 12 pt bold, left aligned
            par.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            par.paragraph_format.left_indent = Cm(0)
            par.paragraph_format.right_indent = Cm(0)
            style_paragraph(par, BODY_PT, bold=True)
        else:
            # body: 12 pt, justified (lists keep their own indents)
            if par.text.strip():
                par.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            style_paragraph(par, BODY_PT)

    # --- tables inherit the body font ---
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for par in cell.paragraphs:
                    style_paragraph(par, BODY_PT)

    doc.save(str(out_path))
    return {
        "title_text": title.text.strip(),
        "abstract_paragraphs": len(abstract),
        "authors_inserted": len(authors),
        "draft_meta_removed": removed,
    }


def residual_emphasis(doc, abstract_ids, title) -> int:
    """
    Count bold/italic runs in body text.

    House style permits bold only in headings, and italics only where convention
    dictates (et al., in silico, ...). This does not strip them — judgement is
    required — it reports them so a cleanup gap is visible rather than silent.
    """
    n = 0
    title_id = id(title._p) if title is not None else None
    for par in doc.paragraphs:
        if id(par._p) == title_id or is_heading(par):
            continue
        for run in par.runs:
            if run.text.strip() and (run.bold or run.italic):
                n += 1
    return n


def selfcheck(out_path: Path, expect_math: bool, src_urls: set | None = None) -> bool:
    print("\nSelf-check:")
    doc = Document(str(out_path))
    passed = True
    src_urls = src_urls or set()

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
        sizes = {r.font.size.pt for r in title.runs if r.font.size}
        if sizes == {float(TITLE_PT)}:
            _ok(f"title is {TITLE_PT} pt")
        else:
            _fail(f"title size {sizes or 'unset'} (want {TITLE_PT} pt)")
            passed = False

    # 2. Author block
    authors = [p for p in doc.paragraphs[:8] if p.text.strip() in AUTHOR_BLOCK]
    if len(authors) != len(AUTHOR_BLOCK):
        _fail(f"author block incomplete: found {len(authors)}/{len(AUTHOR_BLOCK)} lines")
        passed = False
    else:
        bad = [p for p in authors
               if p.paragraph_format.alignment != WD_ALIGN_PARAGRAPH.CENTER
               or {r.font.size.pt for r in p.runs if r.font.size} != {float(BODY_PT)}]
        if bad:
            _fail(f"{len(bad)} author line(s) not centred/{BODY_PT} pt")
            passed = False
        else:
            _ok(f"author block: {' | '.join(p.text.strip() for p in authors)} (centred, {BODY_PT} pt)")

    # 3. Abstract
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
        head = abstract[0]
        if is_heading(head):
            centred = head.paragraph_format.alignment == WD_ALIGN_PARAGRAPH.CENTER
            bold = all(r.bold for r in head.runs if r.text.strip())
            if centred and bold:
                _ok(f"abstract heading centred, {BODY_PT} pt bold")
            else:
                _fail(f"abstract heading: centred={centred}, bold={bold}")
                passed = False
        body = [p for p in abstract[1:] if p.text.strip()]
        if body and all(p.paragraph_format.alignment == WD_ALIGN_PARAGRAPH.JUSTIFY for p in body):
            _ok("abstract body justified")
        elif body:
            _fail("abstract body not justified")
            passed = False

    # 4. Other headings: 12 pt bold, left
    # (identity via lxml elements — doc.paragraphs re-wraps on every access)
    exclude = {id(title._p)} if title is not None else set()
    if abstract:
        exclude.add(id(abstract[0]._p))
    other_heads = [p for p in doc.paragraphs
                   if is_heading(p) and p.text.strip() and id(p._p) not in exclude]
    bad = [p for p in other_heads
           if p.paragraph_format.alignment not in (WD_ALIGN_PARAGRAPH.LEFT, None)
           or not all(r.bold for r in p.runs if r.text.strip())
           or {r.font.size.pt for r in p.runs if r.font.size} != {float(BODY_PT)}]
    if bad:
        _fail(f"{len(bad)}/{len(other_heads)} headings not left-aligned {BODY_PT} pt bold "
              f"(e.g. '{bad[0].text.strip()[:40]}')")
        passed = False
    else:
        _ok(f"{len(other_heads)} heading(s) left-aligned, {BODY_PT} pt bold")

    # 5. Font / colour across the document
    wrong_font, wrong_colour = set(), set()
    for par in doc.paragraphs:
        for r in par.runs:
            if not r.text.strip():
                continue
            if r.font.name and r.font.name != FONT_NAME:
                wrong_font.add(r.font.name)
            col = r.font.color
            if col and col.rgb is not None and col.rgb != FONT_COLOUR:
                wrong_colour.add(str(col.rgb))
    if wrong_font:
        _fail(f"non-{FONT_NAME} runs present: {sorted(wrong_font)}")
        passed = False
    else:
        _ok(f"font: {FONT_NAME} throughout")
    if wrong_colour:
        _fail(f"non-black text present: {sorted(wrong_colour)}")
        passed = False
    else:
        _ok("font colour: black throughout")

    # 6. URL integrity: every source URL must survive into the .docx intact.
    #    (pandoc can silently eat underscores in unlinked URLs -> dead links.)
    if src_urls:
        with zipfile.ZipFile(out_path) as z:
            doc_xml = z.read("word/document.xml").decode("utf-8", "ignore")
        rels = ""
        try:
            with zipfile.ZipFile(out_path) as z:
                rels = z.read("word/_rels/document.xml.rels").decode("utf-8", "ignore")
        except KeyError:
            pass
        haystack = doc_xml + rels
        # strip XML tags so URLs split across runs still match
        flat = re.sub(r"<[^>]+>", "", doc_xml) + rels
        missing = [u for u in src_urls
                   if u not in haystack and u not in flat and u.replace("&", "&amp;") not in haystack]
        if missing:
            _fail(f"{len(missing)}/{len(src_urls)} source URL(s) corrupted or absent in the .docx, "
                  f"e.g. {missing[0][:80]}")
            passed = False
        else:
            _ok(f"{len(src_urls)} source URL(s) intact in the .docx")

    # 7. Residual emphasis (reported, not stripped — judgement required)
    abstract_ids = {id(p) for p in abstract}
    n_emph = residual_emphasis(doc, abstract_ids, title)
    if n_emph:
        print(f"  note: {n_emph} bold/italic run(s) remain in body text — permitted only "
              f"where convention dictates (et al., in silico). Review if unexpected.")
    else:
        _ok("no bold/italic emphasis in body text")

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

    if not selfcheck(out_path, expect_math=has_math, src_urls=extract_source_urls(md_path)):
        sys.exit("\nSELF-CHECK FAILED — .docx does not meet the G4 formatting standard.")
    print(f"\nPASS — {out_path.name} meets the G4 Word-formatting standard.")


if __name__ == "__main__":
    main()
