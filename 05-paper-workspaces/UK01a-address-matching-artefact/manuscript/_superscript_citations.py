"""Post-build pass: superscript the in-text [n] citation markers in the .docx.

SUPERSEDED. This behaviour now lives in _shared-tools/md_to_docx.py, which runs
it on every paper as part of the build and adds two guards this script lacks: a
group is raised only if its numbers are entry numbers of the paper's own
reference list (so an integer interval such as "[0, 1]" is not raised), and runs
pandoc already raised are left alone. A normal build needs nothing from here.
This file is kept as the record of the original UK-1a repair; run against a
current build it will refuse, because the build already carries the markers.


House style requires "superscript [n] in first-appearance order". The shared
converter (_shared-tools/md_to_docx.py) emits the bracket groups as ordinary
body text, and pandoc cannot be asked for them in markdown: the obvious source
spelling ^[n]^ is parsed as an INLINE FOOTNOTE, not a superscript. So the
markers are written as plain [n] in MANUSCRIPT.md and raised here.

Rule: every [n] or [n,m,...] group in the document body is raised, EXCEPT a
group at character offset 0 of its paragraph, which is a reference-list entry
number and stays on the baseline.

Usage:
    python _superscript_citations.py UK01a.docx
"""

from __future__ import annotations

import re
import shutil
import sys
import zipfile
from pathlib import Path

CITE = re.compile(r"\[\d+(?:\s*,\s*\d+)*\]")
RUN = re.compile(r"<w:r(?:\s[^>]*)?>.*?</w:r>", re.S)
RPR = re.compile(r"<w:rPr>.*?</w:rPr>", re.S)
WT = re.compile(r"<w:t(?P<attrs>[^>]*)>(?P<text>.*?)</w:t>", re.S)
PARA = re.compile(r"<w:p(?:\s[^>]*)?>.*?</w:p>", re.S)
SUPER = "<w:vertAlign w:val=\"superscript\"/>"


def _run(rpr: str, text: str, superscript: bool) -> str:
    if superscript:
        rpr = (rpr[: -len("</w:rPr>")] + SUPER + "</w:rPr>") if rpr \
            else "<w:rPr>" + SUPER + "</w:rPr>"
    return f"<w:r>{rpr}<w:t xml:space=\"preserve\">{text}</w:t></w:r>"


def _rewrite_paragraph(para: str) -> tuple[str, int]:
    """Return (rewritten paragraph, number of markers raised)."""
    raised = 0
    offset = 0  # running offset into the paragraph's concatenated w:t text

    def do_run(rm: re.Match[str]) -> str:
        nonlocal raised, offset
        run = rm.group(0)
        tm = WT.search(run)
        if tm is None:
            return run
        text = tm.group("text")
        start = offset
        offset += len(text)
        hits = [m for m in CITE.finditer(text) if not (start == 0 and m.start() == 0)]
        if not hits:
            return run
        pm = RPR.search(run)
        rpr = pm.group(0) if pm else ""
        out, cursor = [], 0
        for m in hits:
            if m.start() > cursor:
                out.append(_run(rpr, text[cursor:m.start()], False))
            out.append(_run(rpr, m.group(0), True))
            raised += 1
            cursor = m.end()
        if cursor < len(text):
            out.append(_run(rpr, text[cursor:], False))
        return "".join(out)

    return RUN.sub(do_run, para), raised


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    docx = Path(sys.argv[1]).resolve()
    if not docx.is_file():
        sys.exit(f"No such file: {docx}")

    with zipfile.ZipFile(docx) as zf:
        parts = {n: zf.read(n) for n in zf.namelist()}
        order = list(zf.namelist())

    xml = parts["word/document.xml"].decode("utf-8")
    if SUPER in xml:
        sys.exit("document.xml already carries superscript runs; refusing to run twice.")

    total = 0

    def do_para(pm: re.Match[str]) -> str:
        nonlocal total
        new, n = _rewrite_paragraph(pm.group(0))
        total += n
        return new

    xml = PARA.sub(do_para, xml)
    parts["word/document.xml"] = xml.encode("utf-8")

    backup = docx.with_suffix(".docx.prepass")
    shutil.copy2(docx, backup)
    with zipfile.ZipFile(docx, "w", zipfile.ZIP_DEFLATED) as zf:
        for name in order:
            zf.writestr(name, parts[name])
    backup.unlink()

    groups = xml.count(SUPER)
    print(f"raised {total} citation group(s); {groups} superscript run(s) in document.xml")


if __name__ == "__main__":
    main()
