#!/usr/bin/env python3
"""submission_gate.py -- the mechanical gate a paper must pass before it is submitted.

Usage
    python submission_gate.py <workspace>                  # every check
    python submission_gate.py <workspace> --check abstract # one check
    python submission_gate.py <workspace> --json out.json  # machine-readable
    python submission_gate.py --list                       # ids, conventions, blind spots

Exit status is 1 if any check FAILs, 0 otherwise.

WHAT THIS FILE IS FOR
Papers in this programme go through repair passes.  Each pass closes several
defects and opens two or three more, and each verifier rediscovers the check
list by hand, imperfectly.  A property that held on one pass silently breaks on
the next: UK-11's abstract word count was verified exactly right on one pass and
was off by one on the next.  Every check below is scripted, repeatable, and
reports the offending file and line.

WHAT THIS FILE IS NOT
A green run is NOT a clearance to submit.  Print `--list` (or read the tail of
any run) for the checks this gate does NOT perform.  Several of the properties
that matter most about a paper are not mechanical and are deliberately absent
rather than present in a weak form.

Dependencies: stdlib + python-docx.  No network, no installs.
"""

from __future__ import annotations

import argparse
import bisect
import json
import os
import re
import sys
import unicodedata
import zipfile
from bisect import bisect_left
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from pathlib import Path

try:
    from docx import Document
    from docx.oxml.ns import qn
    from docx.text.paragraph import Paragraph
    HAVE_DOCX = True
except ImportError:                                             # pragma: no cover
    HAVE_DOCX = False


# =============================================================================
# House conventions.  Every one of these is a decision the gate makes on the
# reader's behalf, so every one of them is printed with the results.
# =============================================================================

CONVENTIONS = [
    "WORD COUNT.  Three conventions are computed and all three are reported: "
    "(ws) whitespace-separated tokens, every symbol inside an inline equation "
    "counted separately; (hyphen-split) the same after splitting hyphenated "
    "compounds at each hyphen; (eq-as-one) the same as (ws) but each inline "
    "equation counted as a single word, which is how Word counts it.  A count "
    "stated to an editor passes if it equals ANY of the three, and the run "
    "names which one it matched.",

    "NUMBER TRACING.  A number traces if its magnitude matches a number in "
    "MANUSCRIPT.md or RESULTS.md, exactly or after rounding either value to the "
    "other's printed precision.  Sign is ignored (a letter writes 1.38 for a "
    "manuscript's -1.38).  Percent and proportion are NOT equated: 0.70 does "
    "not satisfy 70%.  Thousands separators are stripped.",

    "STRUCTURAL NUMBERS are exempt from tracing: section, table, figure, "
    "equation, appendix and page numbers; bracketed reference markers; referee "
    "labels (MAJOR n, MINOR n, Rn, Round n, Rev n); source-line references "
    "(L198, line 198); list enumerations at line start; bare calendar years "
    "1900-2100.",

    "REFEREE QUOTATION.  A number inside a quoted span in response-to-reviewers.md "
    "is exempt from tracing, but the block containing the quote must then carry "
    "at least one number that DOES trace.  A quote with no current figure beside "
    "it is a failure, not an exemption.",

    "WITHDRAWAL SWEEP.  Withdrawn strings are read from the paper's own attacks/ "
    "files: an explicit list file (attacks/WITHDRAWN.txt or a fenced block under "
    "a withdrawal heading) if one exists, otherwise quoted and backticked spans "
    "on lines carrying a withdrawal keyword.  The derived pattern list is printed "
    "so it can be audited.  attacks/, manuscript/red-team/ and audit/ are audit "
    "trail and pass.  Everything else -- code/, data/processed/, figures/, "
    "results/, RESULTS.md, README.md, BLOCKERS.md, the manuscript, both letters "
    "and the extracted .docx body -- is live and fails, UNLESS the hit line or "
    "either neighbouring line carries an explicit withdrawal marker (withdrawn, "
    "retired, superseded, no longer, earlier draft, do not reinstate, not "
    "licensed, OVERTURNED).",

    "SUB-SPACE TRACING.  A manuscript number is read as citing an envelope "
    "extreme only if it carries at least two decimal places.  A one-decimal "
    "number in prose cannot identify a four-decimal extreme, and matching them "
    "would put a false statement in the finding rather than a defect in the "
    "paper.  This is a floor on what the check will claim, and it means "
    "coarsely rounded sub-space figures are not traced.",

    "CROSS-REFERENCE SUPPORT.  A reference resolves if the named target exists. "
    "It is supported if (a) at least one number in the citing sentence appears "
    "in the target's text, and (b) at least two distinctive content words "
    "(>= 6 letters, not a stopword) from the citing sentence appear in the "
    "target's text.  This is lexical support, not comprehension: see the blind "
    "spots.",
]

NOT_PERFORMED = [
    "Whether any claim is TRUE of the data.  Nothing here re-runs an estimator, "
    "re-reads a source, or checks a number against anything but another document.",

    "Whether a reference exists, is correctly attributed, or says what it is "
    "cited for.  references/VERIFICATION-REPORT.md is a separate instrument.",

    "Whether the prose in a cited section MEANS what the citing sentence says it "
    "means.  Check 3 tests numeric and lexical support only.  A section that "
    "shares numbers and vocabulary with the citing sentence but makes the "
    "opposite point passes here.",

    "Text baked into figure PNG pixels.  The sweep reads figure-generating code "
    "and figure captions; it cannot read a raster.  A withdrawn label rendered "
    "into a PNG by code that has since been fixed will not be caught -- this has "
    "already happened once in this programme (UK-11 Figure 4).  Rebuild figures "
    "from source and diff the bytes.",

    "Paraphrase.  The withdrawal sweep is literal-string.  A withdrawn claim "
    "restated in different words survives it.",

    "Whether an asserted word cap is CORRECT.  Check 1 requires only that a "
    "source for it exists in 03-journals/SUBMISSION-FACTS.md.",

    "Whether the derived specification space in ENVELOPE-CHECK.md is complete. "
    "That is candidate_space.py's job, and it is the check on which the "
    "envelope's own authority rests.",

    "Sub-space attribution stated in words with no number attached "
    "('robust throughout', 'holds across the board').  Check 6 traces numbers.",

    "Whether every referee point was answered, and whether the answer is "
    "responsive.",

    "Data provenance, licences, checksums, and reproducibility of the pipeline.",

    "Journal-specific formatting beyond the house style: line numbering, "
    "anonymisation, title-page separation, figure resolution and placement, "
    "declarations, ORCID, CRediT.",

    "Equation fidelity in the .docx.  OMML objects are counted, not read.",
    "Whether a sentence citing a TABLE or FIGURE means what that table shows.  Lexical "
    "support is a prose test and is not run against a numeric grid, because a table body "
    "is cells and short column labels: run against tables it produced 15 findings on "
    "UK-15 and every one was correct prose.  Numeric support IS run against tables and is "
    "the meaningful test there.  A sentence citing the right table for the wrong reason "
    "passes here.",
]


# =============================================================================
# Result plumbing
# =============================================================================

PASS, FAIL, SKIP = "PASS", "FAIL", "SKIP"


@dataclass
class Finding:
    file: str
    line: int
    message: str
    evidence: str = ""

    def as_dict(self) -> dict:
        return {"file": self.file, "line": self.line,
                "message": self.message, "evidence": self.evidence}


@dataclass
class CheckResult:
    id: str
    title: str
    status: str = PASS
    findings: list = field(default_factory=list)
    notes: list = field(default_factory=list)
    stats: dict = field(default_factory=dict)
    _repeats: dict = field(default_factory=dict, repr=False)

    # findings repeated verbatim in one file (the same unresolved reference on
    # eighteen lines) are collapsed: the first carries the line, the rest are
    # counted.  Nothing is suppressed -- the count is printed.
    _repeat_cap: int = 3

    def fail(self, file: str, line: int, message: str, evidence: str = "") -> None:
        self.status = FAIL
        key = (file, message)
        n = sum(1 for f in self.findings if (f.file, f.message) == key)
        if n >= self._repeat_cap:
            self._repeats[key] = self._repeats.get(key, self._repeat_cap) + 1
            return
        self.findings.append(Finding(file, line, message, evidence))

    def finish(self) -> None:
        for (file, message), n in sorted(self._repeats.items()):
            for f in self.findings:
                if (f.file, f.message) == (file, message):
                    f.message += f"   [and {n - self._repeat_cap} further " \
                                 f"occurrence(s) of this same finding in this file]"
                    break

    def note(self, text: str) -> None:
        self.notes.append(text)

    def skip(self, reason: str) -> None:
        self.status = SKIP
        self.notes.append(reason)

    def as_dict(self) -> dict:
        return {"id": self.id, "title": self.title, "status": self.status,
                "findings": [f.as_dict() for f in self.findings],
                "notes": self.notes, "stats": self.stats}


# =============================================================================
# Text utilities
# =============================================================================

DASHES = {"−": "-", "–": "-", "—": "-", "‐": "-", "‑": "-"}
QUOTES = {"“": '"', "”": '"', "‘": "'", "’": "'"}

EM_DASH, EN_DASH = "—", "–"

FENCE_RE = re.compile(r"^\s*```")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
URL_RE = re.compile(r"https?://\S+|doi\.org/\S+|www\.\S+")
MATH_RE = re.compile(r"\$\$?[^$\n]*\$\$?")
MD_LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)]*)\)")


def normalise_dashes(s: str) -> str:
    for k, v in DASHES.items():
        s = s.replace(k, v)
    return s


def normalise_quotes(s: str) -> str:
    for k, v in QUOTES.items():
        s = s.replace(k, v)
    return s


def strip_noise(line: str) -> str:
    """Blank out URLs, inline code and math so they do not feed word checks."""
    line = URL_RE.sub(" ", line)
    line = INLINE_CODE_RE.sub(" ", line)
    line = MATH_RE.sub(" ", line)
    return line


_ABBREV = ("et al", "e.g", "i.e", "cf", "vs", "Fig", "Figs", "Eq", "Eqs", "No",
           "Dr", "Prof", "Mr", "Ms", "Mrs", "St", "approx", "Sect", "ch", "pp",
           "Inc", "Ltd", "Co", "Jr", "Sr", "viz", "resp")
_ABBREV_RE = re.compile(r"(?:" + "|".join(re.escape(a) for a in _ABBREV) + r")\.$")

# A sentence boundary: . ! ? then whitespace then something that starts a sentence.
_SENT_SPLIT_RE = re.compile(r"(?<=[.!?])[\"'”’)\]]*\s+")


def split_sentences(text: str) -> list:
    """Split into sentences, returning (sentence, char_offset) pairs."""
    out, start = [], 0
    for m in _SENT_SPLIT_RE.finditer(text):
        end = m.start()
        candidate = text[start:end]
        head = candidate.rstrip()
        # do not split on a decimal point, an initial, or a known abbreviation
        if re.search(r"\d\.$", head) or re.search(r"\b[A-Z]\.$", head) \
                or _ABBREV_RE.search(head):
            continue
        if candidate.strip():
            out.append((candidate.strip(), start))
        start = m.end()
    tail = text[start:]
    if tail.strip():
        out.append((tail.strip(), start))
    return out


@dataclass
class Sentence:
    text: str
    file: str
    line: int


def iter_sentences(path: Path, rel: str, skip_sections=(), skip_tables=True):
    """Sentences of a markdown file, each carrying its 1-based line number.

    Paragraphs are blocks of consecutive non-blank lines.  Fenced code, table
    rows and any section named in ``skip_sections`` are dropped.
    """
    skip_lc = tuple(s.lower() for s in skip_sections)
    block, block_start, in_fence, suppressed = [], 0, False, False

    def flush():
        if not block:
            return []
        joined = " ".join(t for _, t in block)
        out = []
        # map char offset back to a line number
        offsets, acc = [], 0
        for ln, t in block:
            offsets.append((acc, ln))
            acc += len(t) + 1
        starts = [o for o, _ in offsets]
        for sent, off in split_sentences(joined):
            i = bisect_right_list(starts, off)
            out.append(Sentence(sent, rel, offsets[i][1]))
        return out

    results = []
    with path.open(encoding="utf-8", errors="replace") as fh:
        for ln, raw in enumerate(fh, 1):
            line = raw.rstrip("\n")
            if FENCE_RE.match(line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            if line.startswith("#"):
                results.extend(flush())
                block = []
                heading = line.lstrip("#").strip().lower()
                suppressed = any(h in heading for h in skip_lc)
                continue
            if not line.strip():
                results.extend(flush())
                block = []
                continue
            if suppressed:
                continue
            if skip_tables and line.lstrip().startswith("|"):
                continue
            if not block:
                block_start = ln
            block.append((ln, line))
    results.extend(flush())
    return results


def bisect_right_list(starts, off):
    i = bisect.bisect_right(starts, off) - 1
    return max(0, i)


# =============================================================================
# Numbers
# =============================================================================

NUM_RE = re.compile(r"""
    (?<![A-Za-z0-9_.])
    (?P<sign>[−–—+-]?)
    (?P<int>\d{1,3}(?:,\d{3})+|\d+)
    (?P<frac>\.\d+)?
    (?![0-9])
""", re.X)


def token_decimal(m: re.Match) -> "Decimal | None":
    raw = m.group("int").replace(",", "") + (m.group("frac") or "")
    try:
        return Decimal(raw)
    except InvalidOperation:
        return None


def decimals_of(m: re.Match) -> int:
    frac = m.group("frac")
    return len(frac) - 1 if frac else 0


class NumberIndex:
    """Magnitudes drawn from a corpus, queryable with precision-aware tolerance."""

    def __init__(self):
        self._vals = []          # sorted list of floats
        self._src = {}           # float -> (rel_path, line, raw)

    def add_file(self, path: Path, rel: str) -> None:
        if not path.exists():
            return
        with path.open(encoding="utf-8", errors="replace") as fh:
            for ln, raw in enumerate(fh, 1):
                for m in NUM_RE.finditer(raw):
                    d = token_decimal(m)
                    if d is None:
                        continue
                    f = float(abs(d))
                    if f not in self._src:
                        self._src[f] = (rel, ln, m.group(0))
                    self._vals.append(f)
        self._vals = sorted(set(self._vals))

    def add_text(self, text: str, rel: str) -> None:
        for ln, raw in enumerate(text.splitlines(), 1):
            for m in NUM_RE.finditer(raw):
                d = token_decimal(m)
                if d is None:
                    continue
                f = float(abs(d))
                if f not in self._src:
                    self._src[f] = (rel, ln, m.group(0))
                self._vals.append(f)
        self._vals = sorted(set(self._vals))

    def lookup(self, value: Decimal, decimals: int):
        """Return (rel, line, raw) of a corpus number matching, else None."""
        target = float(abs(value))
        tol = 0.5 * (10 ** -decimals) if decimals else 0.5
        # exact first
        i = bisect_left(self._vals, target)
        if i < len(self._vals) and abs(self._vals[i] - target) < 1e-12:
            return self._src[self._vals[i]]
        lo, hi = target - tol, target + tol
        j = bisect_left(self._vals, lo)
        while j < len(self._vals) and self._vals[j] <= hi:
            cand = self._vals[j]
            # match if either side rounds onto the other
            if _rounds_onto(cand, target, decimals) or _rounds_onto(target, cand, None):
                return self._src[cand]
            j += 1
        return None

    def __len__(self):
        return len(self._vals)


def _rounds_onto(source: float, target: float, decimals) -> bool:
    if decimals is None:
        # target printed to some precision; try every precision 0..6
        for d in range(7):
            if abs(round(source, d) - target) < 1e-9:
                return True
        return False
    return abs(round(source, decimals) - target) < 1e-9


# Contexts in which a number is structural rather than a result.
STRUCTURAL_PATTERNS = [
    re.compile(r"(?:Sections?|Subsections?|§+)\s*[A-Z]?\d+(?:\.\d+)*"
               r"(?:\s*(?:,|and|to|-|–)\s*[A-Z]?\d+(?:\.\d+)*)*", re.I),
    re.compile(r"(?:Tables?|Figs?\.?|Figures?|Panels?|Boxe?s?|Equations?|Eqs?\.?|"
               r"Appendix|Appendices|Items?|Steps?|Rows?|Columns?)\s*"
               r"[A-Z]?\d+[a-z]?(?:\s*(?:,|and|to|-|–)\s*[A-Z]?\d+[a-z]?)*", re.I),
    # reference markers in both source spellings: [12], [12,13], ^\[38,40,48\]^
    re.compile(r"\^?\\?\[\d+(?:\s*[,–-]\s*\d+)*\\?\]\^?"),
    # a number welded into an identifier is not a result: SHA-256, HC0, ECO4,
    # LSOA-2011, ISO-8601
    re.compile(r"\b[A-Za-z]{2,}-\d+[A-Za-z0-9]*"),
    re.compile(r"\b(?:MAJOR|MINOR|GENERAL|POINT)\s*\d+", re.I),
    re.compile(r"\bR\d\b"),
    re.compile(r"\b(?:Referee|Reviewer|Round|Rev|Revision|Version|v|Wave|Phase|Item)"
               r"[\s.-]*\d+", re.I),
    re.compile(r"\bL\d{1,4}\b"),                                    # code line ref
    re.compile(r"\blines?\s*\d+(?:\s*(?:to|-|–)\s*\d+)?", re.I),
    re.compile(r":\d{1,4}\b"),                                      # file:line
    re.compile(r"^\s*\(?\d{1,2}[.)]\s"),                            # list enumeration
    re.compile(r"\bp{1,2}\.\s*\d+", re.I),                          # page
    re.compile(r"\bISBN|\bHC\s*\d+", re.I),
]
YEAR_RE = re.compile(r"(?<![\d.,])(19|20)\d{2}(?![\d.,])")


def structural_spans(line: str) -> list:
    spans = []
    for pat in STRUCTURAL_PATTERNS:
        for m in pat.finditer(line):
            spans.append((m.start(), m.end()))
    for m in YEAR_RE.finditer(line):
        spans.append((m.start(), m.end()))
    for m in URL_RE.finditer(line):
        spans.append((m.start(), m.end()))
    for m in INLINE_CODE_RE.finditer(line):
        spans.append((m.start(), m.end()))
    return spans


QUOTE_SPAN_RE = re.compile(r"“[^”\n]{3,}”|\"[^\"\n]{3,}\"")


def quoted_spans(line: str) -> list:
    return [(m.start(), m.end()) for m in QUOTE_SPAN_RE.finditer(line)]


def in_spans(pos: int, spans: list) -> bool:
    return any(a <= pos < b for a, b in spans)


# =============================================================================
# Workspace
# =============================================================================

class Workspace:
    def __init__(self, root: Path):
        self.root = root.resolve()
        self.name = self.root.name
        self.manuscript = self._first("manuscript/MANUSCRIPT.md", "MANUSCRIPT.md")
        self.results = self._first("RESULTS.md", "results/RESULTS.md")
        self.r2r = self._first("manuscript/response-to-reviewers.md",
                               "response-to-reviewers.md")
        self.cover = self._first("manuscript/cover-letter.md", "cover-letter.md")
        self.attacks = self.root / "attacks"
        self.envelope = self.attacks / "ENVELOPE-CHECK.md"
        self.docx = self._find_docx()
        self.facts = self._find_facts()
        self._cache = {}

    def _first(self, *cands):
        for c in cands:
            p = self.root / c
            if p.exists():
                return p
        return self.root / cands[0]

    def _find_docx(self):
        mdir = self.root / "manuscript"
        if mdir.is_dir():
            cands = sorted(p for p in mdir.glob("*.docx") if not p.name.startswith("~$"))
            if cands:
                return cands[0]
        cands = sorted(p for p in self.root.glob("*.docx") if not p.name.startswith("~$"))
        return cands[0] if cands else None

    def _find_facts(self):
        cur = self.root
        for _ in range(6):
            cand = cur / "03-journals" / "SUBMISSION-FACTS.md"
            if cand.exists():
                return cand
            cur = cur.parent
        return None

    def rel(self, p: Path) -> str:
        try:
            return str(Path(p).resolve().relative_to(self.root))
        except ValueError:
            return str(p)

    def text(self, path: Path) -> str:
        key = str(path)
        if key not in self._cache:
            self._cache[key] = path.read_text(encoding="utf-8", errors="replace") \
                if path and path.exists() else ""
        return self._cache[key]

    # --- markdown structure -------------------------------------------------
    def manuscript_lines(self) -> list:
        return self.text(self.manuscript).splitlines()

    def abstract_md(self) -> "tuple[str, int]":
        """Abstract body text of MANUSCRIPT.md and the line it starts on."""
        lines = self.manuscript_lines()
        start = None
        for i, l in enumerate(lines):
            if re.match(r"^#{1,6}\s*Abstract\s*$", l.strip(), re.I):
                start = i + 1
                break
        if start is None:
            return "", 0
        buf, first = [], 0
        for i in range(start, len(lines)):
            l = lines[i]
            if l.startswith("#"):
                break
            if re.match(r"^\s*(Visual abstract|Keywords|JEL codes|Highlights)\s*:",
                        l, re.I):
                break
            if l.strip():
                if not first:
                    first = i + 1
                buf.append(l.strip())
        return " ".join(buf), first

    def sections(self) -> dict:
        """number -> (heading_line, start_line, end_line, text)."""
        lines = self.manuscript_lines()
        heads = []
        for i, l in enumerate(lines):
            m = re.match(r"^(#{2,6})\s*([A-Z]?\d+(?:\.\d+)*)\.?\s+(.*)$", l)
            if m:
                heads.append((i, len(m.group(1)), m.group(2), m.group(3)))
        out = {}
        for k, (i, lvl, num, title) in enumerate(heads):
            end = len(lines)
            for j in range(k + 1, len(heads)):
                if heads[j][1] <= lvl:
                    end = heads[j][0]
                    break
            out[num] = (i + 1, i + 1, end, "\n".join(lines[i:end]))
        return out

    def captions(self) -> dict:
        """('Table','3') / ('Figure','A1') -> (line, caption + the table body).

        Three spellings are read, because all three are in use in this
        programme: a bare caption line ``Table 3: ...``, a bolded one, and the
        appendix's heading form ``### Table A1. ...``.  The body is the caption
        plus the next contiguous run of pipe-table rows, which may be separated
        from the caption by a blank line -- missing those rows was what made an
        early version of this check report that Table 3 did not contain the
        number the citing sentence read straight out of it.
        """
        lines = self.manuscript_lines()
        out = {}
        for i, l in enumerate(lines):
            m = re.match(r"^(?:#{1,6}\s*)?\**\s*(Table|Figure)\s+"
                         r"([A-Z]?\d+[a-z]?)\s*[.:]\s*(.*)$", l.strip())
            if not m:
                continue
            kind, num = m.group(1), m.group(2)
            body = [l]
            j, seen_rows, blanks = i + 1, False, 0
            while j < len(lines) and (j - i) <= 80:
                s = lines[j]
                if s.lstrip().startswith("|"):
                    seen_rows = True
                    blanks = 0
                    body.append(s)
                elif not s.strip():
                    blanks += 1
                    if seen_rows or blanks > 1:
                        break
                elif re.match(r"^(?:#{1,6}\s*)?\**\s*(Table|Figure)\s+[A-Z]?\d",
                              s.strip()):
                    break
                else:
                    if seen_rows:
                        break
                    body.append(s)
                j += 1
            key = (kind, num)
            if key not in out:
                out[key] = (i + 1, "\n".join(body))
        return out

    def appendices(self) -> dict:
        out = {}
        for i, l in enumerate(self.manuscript_lines()):
            m = re.match(r"^#{1,6}\s*Appendix\s*([A-Z])?\b", l.strip(), re.I)
            if m:
                out[(m.group(1) or "").upper() or "_"] = i + 1
        return out


# =============================================================================
# docx access
# =============================================================================

class Docx:
    """Everything the gate needs from the .docx, read once."""

    def __init__(self, path: Path):
        self.path = path
        self.doc = Document(str(path))
        with zipfile.ZipFile(path) as z:
            self.names = set(z.namelist())
            self.document_xml = z.read("word/document.xml").decode("utf-8", "ignore")
            self.footnotes_xml = (z.read("word/footnotes.xml").decode("utf-8", "ignore")
                                  if "word/footnotes.xml" in self.names else "")
            self.styles_xml = (z.read("word/styles.xml").decode("utf-8", "ignore")
                               if "word/styles.xml" in self.names else "")
        self.paragraphs = self._body_paragraphs()
        self.texts = [p.text for p in self.paragraphs]

    def _body_paragraphs(self):
        out, seen = [], set()
        for el in self.doc.element.body.iter(qn("w:p")):
            if id(el) in seen:
                continue
            seen.add(id(el))
            out.append(Paragraph(el, self.doc))
        return out

    def body_text(self) -> str:
        return "\n".join(self.texts)

    def heading_index(self, pattern: str) -> int:
        rx = re.compile(pattern, re.I)
        for i, t in enumerate(self.texts):
            style = self.paragraphs[i].style.name or ""
            if style.startswith(("Heading", "Title")) and rx.match(t.strip()):
                return i
        for i, t in enumerate(self.texts):
            if rx.match(t.strip()):
                return i
        return -1

    def paragraph_text_with_math(self, i: int, placeholder: str = "EQ") -> str:
        """Paragraph text with each inline equation put back IN PLACE.

        python-docx drops OMML from ``Paragraph.text``, so an equation inside
        brackets -- "($r = 0.70$)" -- collapses to "()" and the abstract loses a
        word that Word itself counts.  Adding the equation count back at the end
        over-counts instead, because the brackets already carry a token.  The
        placeholder therefore goes exactly where the equation was.
        """
        out = []

        def walk(el):
            for child in el:
                tag = child.tag
                if tag in (qn("m:oMath"), qn("m:oMathPara")):
                    out.append(placeholder)
                    continue
                if tag == qn("w:t"):
                    out.append(child.text or "")
                    continue
                if tag in (qn("w:tab"), qn("w:br"), qn("w:cr")):
                    out.append(" ")
                    continue
                walk(child)

        walk(self.paragraphs[i]._p)
        return "".join(out)

    def abstract_block(self):
        """(paragraph indices, omml_count) for the abstract."""
        h = self.heading_index(r"abstract\s*$")
        if h < 0:
            return [], 0
        idx = []
        for i in range(h + 1, len(self.paragraphs)):
            style = self.paragraphs[i].style.name or ""
            t = self.texts[i].strip()
            if style.startswith(("Heading", "Title")):
                break
            if re.match(r"^(Visual abstract|Keywords|JEL codes|Highlights)\s*:", t, re.I):
                break
            if t:
                idx.append(i)
        omml = sum(len(self.paragraphs[i]._p.findall(".//" + qn("m:oMath")))
                   for i in idx)
        return idx, omml

    def superscript_runs(self) -> list:
        """(paragraph_index, text) for every run marked superscript."""
        out = []
        for i, p in enumerate(self.paragraphs):
            for r in p.runs:
                rpr = r._element.rPr
                if rpr is None:
                    continue
                va = rpr.find(qn("w:vertAlign"))
                if va is not None and va.get(qn("w:val")) == "superscript":
                    out.append((i, r.text))
        return out


# =============================================================================
# CHECK 1 -- abstract word count and the sourcing of any asserted cap
# =============================================================================

def count_ws(text: str) -> int:
    return len([t for t in text.split() if t.strip()])


def count_hyphen_split(text: str) -> int:
    tokens = []
    for t in text.split():
        tokens.extend([x for x in re.split(r"[-‐‑–]", t) if x])
    return len(tokens)


def count_eq_as_one(text: str) -> int:
    collapsed = re.sub(r"\$\$?[^$\n]*\$\$?", "EQ", text)
    return count_ws(collapsed)


STATED_COUNT_RES = [
    re.compile(r"(?:abstract[^.\n]{0,80}?)\b\*{0,2}(\d{2,4})\*{0,2}\s*words\b", re.I),
    re.compile(r"\b(?:is|now|runs|stands at|comes to|takes[^.\n]{0,25}to)\s*"
               r"\*{0,2}(\d{2,4})\*{0,2}\s*words\b", re.I),
    re.compile(r"\babstract\b[^.\n]{0,60}?\bis\s*\*{0,2}(\d{2,4})\*{0,2}\b", re.I),
    re.compile(r"\b(\d{2,4})\s*words\b", re.I),
]

CAP_RES = [
    re.compile(r"\b(\d{2,4})[\s-]word\s*(?:limit|cap|maximum|max|ceiling)", re.I),
    re.compile(r"\b(?:limit|cap|maximum|ceiling)\s*(?:of|is|at|set at)?\s*"
               r"\*{0,2}(\d{2,4})\*{0,2}\s*words?", re.I),
    re.compile(r"\bwithin the\s*\*{0,2}(\d{2,4})\*{0,2}\s*(?:word\s*)?cap", re.I),
    re.compile(r"\bat the\s*\*{0,2}(\d{2,4})\*{0,2}[\s-]word\s*limit", re.I),
    re.compile(r"\bthe\s*(\d{2,4})\s*cap\b", re.I),
    re.compile(r"\bcap\s*(?:referee|reviewer|R\d)[^.\n]{0,20}\bset\b", re.I),
]

CAP_DISCLAIM = ("not sourced", "cannot source", "can no longer source", "no publisher",
                "unsourced", "stopped asserting", "could not be retrieved",
                "not a publisher", "appears to have come from", "we would rather be told",
                "should be confirmed", "commonly cited", "not sourced to a publisher")


def check_abstract(ws: Workspace) -> CheckResult:
    r = CheckResult("abstract", "Abstract word count, and the source of any asserted cap")
    if not ws.manuscript.exists():
        r.skip(f"no manuscript at {ws.rel(ws.manuscript)}")
        return r

    abstract, abs_line = ws.abstract_md()
    if not abstract:
        r.fail(ws.rel(ws.manuscript), 0, "no '## Abstract' section found")
        return r

    n_ws = count_ws(abstract)
    n_hy = count_hyphen_split(abstract)
    n_eq = count_eq_as_one(abstract)
    n_eqs = len(re.findall(r"\$\$?[^$\n]*\$\$?", abstract))
    r.stats.update({"md_whitespace": n_ws, "md_hyphen_split": n_hy,
                    "md_eq_as_one": n_eq, "md_inline_equations": n_eqs})
    r.note(f"MANUSCRIPT.md abstract (line {abs_line}): "
           f"whitespace {n_ws}; hyphen-split {n_hy}; eq-as-one {n_eq} "
           f"({n_eqs} inline equation(s))")

    # --- the .docx -----------------------------------------------------------
    docx_counts = {}
    if ws.docx and HAVE_DOCX:
        try:
            dx = Docx(ws.docx)
            idx, omml = dx.abstract_block()
            dtext = " ".join(dx.paragraph_text_with_math(i) for i in idx)
            d_ws = count_ws(dtext)
            d_hy = count_hyphen_split(dtext)
            docx_counts = {"docx_whitespace_plus_equations": d_ws,
                           "docx_hyphen_split_plus_equations": d_hy,
                           "docx_omml_equations": omml}
            r.stats.update(docx_counts)
            r.note(f"{ws.rel(ws.docx)} abstract: whitespace {d_ws}; "
                   f"hyphen-split {d_hy} ({omml} OMML equation object(s), each "
                   f"restored in place as one word, which is how Word counts it)")
            if d_ws != n_eq:
                r.fail(ws.rel(ws.docx), 0,
                       f"docx abstract count {d_ws} does not equal the manuscript's "
                       f"eq-as-one count {n_eq}: the two artefacts disagree about the "
                       f"abstract",
                       f"md eq-as-one={n_eq}  md whitespace={n_ws}  docx={d_ws}")
        except Exception as exc:                                # pragma: no cover
            r.note(f"could not read {ws.rel(ws.docx)}: {exc}")
    elif not HAVE_DOCX:
        r.note("python-docx unavailable: .docx count not computed")
    else:
        r.note("no .docx found: docx count not computed")

    accepted = {n_ws, n_hy, n_eq} | set(v for k, v in docx_counts.items()
                                        if k != "docx_omml_equations")
    name_of = {n_ws: "md whitespace", n_hy: "md hyphen-split", n_eq: "md eq-as-one"}
    for k, v in docx_counts.items():
        if k != "docx_omml_equations":
            name_of.setdefault(v, k)

    # --- counts stated to the editor ----------------------------------------
    stated_any = False
    for path in (ws.r2r, ws.cover):
        if not path or not path.exists():
            continue
        rel = ws.rel(path)
        for ln, raw in enumerate(path.read_text(encoding="utf-8",
                                                errors="replace").splitlines(), 1):
            if "abstract" not in raw.lower():
                continue
            seen = set()
            for rx in STATED_COUNT_RES:
                for m in rx.finditer(raw):
                    val = int(m.group(1))
                    if val in seen or not (60 <= val <= 2000):
                        continue
                    seen.add(val)
                    stated_any = True
                    if val in accepted:
                        r.note(f"{rel}:{ln} states {val} words -> matches "
                               f"{name_of.get(val, 'a computed convention')}")
                    else:
                        r.fail(rel, ln,
                               f"stated abstract count {val} matches no computed "
                               f"convention (md ws {n_ws}, md hyphen-split {n_hy}, "
                               f"md eq-as-one {n_eq}"
                               + (f", docx {docx_counts.get('docx_whitespace_plus_equations')}"
                                  if docx_counts else "") + ")",
                               raw.strip()[:260])
    if not stated_any:
        r.note("no abstract word count is stated in either letter")

    # --- an asserted cap needs a publisher source ---------------------------
    journal = _target_journal(ws)
    if journal:
        r.note(f"target journal read from the cover letter: {journal}")
    facts_text = ws.text(ws.facts) if ws.facts else ""
    if ws.facts:
        r.note(f"submission facts: {ws.facts}")
    else:
        r.note("03-journals/SUBMISSION-FACTS.md not found above this workspace")

    for path in (ws.cover, ws.r2r):
        if not path or not path.exists():
            continue
        rel = ws.rel(path)
        for ln, raw in enumerate(path.read_text(encoding="utf-8",
                                                errors="replace").splitlines(), 1):
            low = raw.lower()
            for rx in CAP_RES:
                for m in rx.finditer(raw):
                    if not m.groups():
                        continue
                    cap = m.group(1)
                    if not cap or not cap.isdigit():
                        continue
                    capv = int(cap)
                    if not (50 <= capv <= 900):
                        continue
                    if any(d in low for d in CAP_DISCLAIM):
                        r.note(f"{rel}:{ln} mentions a {capv}-word cap but the same "
                               f"line disclaims it as unsourced -- not treated as an "
                               f"assertion")
                        continue
                    if _cap_sourced(facts_text, journal, capv):
                        r.note(f"{rel}:{ln} asserts a {capv}-word cap, sourced in "
                               f"SUBMISSION-FACTS.md")
                    else:
                        r.fail(rel, ln,
                               f"asserts a {capv}-word abstract cap to the editor with "
                               f"no source in 03-journals/SUBMISSION-FACTS.md"
                               + (f" (journal section: {journal})" if journal else ""),
                               raw.strip()[:260])
    return r


def _target_journal(ws: Workspace) -> str:
    if not ws.facts or not ws.cover or not ws.cover.exists():
        return ""
    facts = ws.text(ws.facts)
    cover = ws.text(ws.cover).lower()
    best = ""
    for m in re.finditer(r"^###\s+(.+?)\s*$", facts, re.M):
        name = m.group(1).strip()
        if name.lower() in cover and len(name) > len(best):
            best = name
    return best


def _cap_sourced(facts: str, journal: str, cap: int) -> bool:
    if not facts:
        return False
    blocks = []
    if journal:
        m = re.search(r"^###\s+" + re.escape(journal) + r"\s*$(.*?)(?=^###\s|\Z)",
                      facts, re.M | re.S)
        if m:
            blocks.append(m.group(1))
    blocks.append(facts)
    for i, blk in enumerate(blocks):
        for line in blk.splitlines():
            low = line.lower()
            if "abstract" not in low:
                continue
            if re.search(r"\b(word|limit|cap|maximum|max)\b", low) and str(cap) in line:
                return True
        if i == 0 and blocks[0]:
            # journal section exists and says nothing about a cap -> not sourced
            return False
    return False


# =============================================================================
# CHECK 2 -- every number in the letters traces to the manuscript or RESULTS
# =============================================================================

def check_numbers(ws: Workspace) -> CheckResult:
    r = CheckResult("numbers", "Every number in the letters traces to MANUSCRIPT.md or RESULTS.md")
    targets = [p for p in (ws.r2r, ws.cover) if p and p.exists()]
    if not targets:
        r.skip("neither response-to-reviewers.md nor cover-letter.md found")
        return r

    idx = NumberIndex()
    idx.add_file(ws.manuscript, ws.rel(ws.manuscript))
    idx.add_file(ws.results, ws.rel(ws.results))
    r.stats["corpus_distinct_numbers"] = len(idx)
    r.note(f"corpus: {ws.rel(ws.manuscript)} + {ws.rel(ws.results)} "
           f"({len(idx)} distinct magnitudes)")

    total, untraced, quoted_ok, quoted_bare = 0, 0, 0, 0
    for path in targets:
        rel = ws.rel(path)
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        blocks = _paragraph_blocks(lines)
        for ln, raw in enumerate(lines, 1):
            if FENCE_RE.match(raw):
                continue
            struct = structural_spans(raw)
            quotes = quoted_spans(raw)
            for m in NUM_RE.finditer(raw):
                if in_spans(m.start("int"), struct):
                    continue
                d = token_decimal(m)
                if d is None:
                    continue
                total += 1
                hit = idx.lookup(d, decimals_of(m))
                if hit:
                    continue
                if in_spans(m.start("int"), quotes):
                    # a referee's own figure: allowed, but the reply must give
                    # the current one
                    blk = _block_of(blocks, ln)
                    if _block_has_traceable(lines, blk, idx):
                        quoted_ok += 1
                    else:
                        quoted_bare += 1
                        r.fail(rel, ln,
                               f"quoted figure {m.group(0).strip()} does not trace, and "
                               f"the reply block (lines {blk[0]}-{blk[1]}) gives no "
                               f"current figure that does",
                               raw.strip()[:260])
                    continue
                untraced += 1
                r.fail(rel, ln,
                       f"number {m.group(0).strip()} traces to neither "
                       f"{ws.rel(ws.manuscript)} nor {ws.rel(ws.results)}",
                       _context(raw, m.start("int")))
    r.stats.update({"numbers_tested": total, "untraced": untraced,
                    "quoted_with_current_figure": quoted_ok,
                    "quoted_without_current_figure": quoted_bare})
    r.note(f"{total} numeric tokens tested; {untraced} untraced; "
           f"{quoted_ok} referee quotations accompanied by a traceable current figure")
    return r


def _paragraph_blocks(lines: list) -> list:
    blocks, start = [], None
    for i, l in enumerate(lines, 1):
        if l.strip():
            if start is None:
                start = i
        else:
            if start is not None:
                blocks.append((start, i - 1))
                start = None
    if start is not None:
        blocks.append((start, len(lines)))
    return blocks


def _block_of(blocks: list, ln: int):
    for a, b in blocks:
        if a <= ln <= b:
            return (a, b)
    return (ln, ln)


def _block_has_traceable(lines: list, blk, idx: NumberIndex) -> bool:
    a, b = blk
    for ln in range(a, min(b, len(lines)) + 1):
        raw = lines[ln - 1]
        struct = structural_spans(raw)
        quotes = quoted_spans(raw)
        for m in NUM_RE.finditer(raw):
            p = m.start("int")
            if in_spans(p, struct) or in_spans(p, quotes):
                continue
            d = token_decimal(m)
            if d is not None and idx.lookup(d, decimals_of(m)):
                return True
    return False


def _context(line: str, pos: int, width: int = 90) -> str:
    a = max(0, pos - width // 2)
    return ("..." if a else "") + line[a:a + width].strip() + "..."


# =============================================================================
# CHECK 3 -- cross-references resolve, and the target says what is claimed
# =============================================================================

STOP = set("""about above across after again against all also although among and another any
are around because been before being below between both but came come could does doing done
during each either else every from further had has have having here hers herself him himself
his how however into itself just like made make many might more most much must never next
none nonetheless only other others ought over same should since some such than that their
theirs them themselves then there these they this those though three through thus together
too under until upon using very were what when where which while with within without would
your yours paper section table figure appendix report letter which whose there where""".split())

REF_RE = re.compile(
    r"\b(?P<kind>Sections?|Subsections?|Tables?|Figures?|Appendix|Appendices)\s+"
    r"(?P<num>[A-Z]?\d+(?:\.\d+)*[a-z]?)"
    r"|§\s*(?P<snum>[A-Z]?\d+(?:\.\d+)*)")

SELF_REF_RE = re.compile(r"(?:of|in)\s+(?:the\s+)?(?:accompanying\s+)?"
                         r"(?:this\s+)?(?:response|cover)\s+letter", re.I)
REFEREE_CTX_RE = re.compile(r"(?:R\d|referee|reviewer|report|round)\s*[^.\n]{0,25}$", re.I)
# "`ADJUDICATIONS.md` §A6", "RESULTS.md Section T": a section of another document
OTHER_DOC_RE = re.compile(r"[`\w-]+\.(?:md|py|json|csv|txt|pdf)`?\s*(?:and\s*)?$", re.I)


def own_headings(path: Path) -> dict:
    """Heading numbers of a document, for resolving its references to itself."""
    out = {}
    if not path or not path.exists():
        return out
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    heads = []
    for i, l in enumerate(lines):
        m = re.match(r"^(#{1,6})\s*([A-Z]?\d+(?:\.\d+)*[a-z]?)\.?\s+(.*)$", l)
        if m:
            heads.append((i, len(m.group(1)), m.group(2)))
    for k, (i, lvl, num) in enumerate(heads):
        end = len(lines)
        for j in range(k + 1, len(heads)):
            if heads[j][1] <= lvl:
                end = heads[j][0]
                break
        out.setdefault(num, (i + 1, "\n".join(lines[i:end])))
    return out


def check_xrefs(ws: Workspace) -> CheckResult:
    r = CheckResult("xrefs", "Cross-references resolve and their targets carry what is claimed")
    if not ws.manuscript.exists():
        r.skip("no manuscript")
        return r

    sections = ws.sections()
    caps = ws.captions()
    apps = ws.appendices()
    r.stats.update({"sections_indexed": len(sections), "captions_indexed": len(caps),
                    "appendices_indexed": len(apps)})

    docs = [(ws.manuscript, ("references",)), (ws.r2r, ()), (ws.cover, ())]
    tested = unresolved = unsupported_num = unsupported_lex = 0
    lexical_skipped = 0

    for path, skip_sections in docs:
        if not path or not path.exists():
            continue
        rel = ws.rel(path)
        own = own_headings(path) if path is not ws.manuscript else {}
        for sent in iter_sentences(path, rel, skip_sections=skip_sections):
            resolved = []                 # every target this sentence cites
            pending = []
            for m in REF_RE.finditer(sent.text):
                num = m.group("num") or m.group("snum")
                kind = (m.group("kind") or "Section").rstrip("s").title()
                before = sent.text[max(0, m.start() - 45):m.start()]
                if m.group("snum"):
                    kind = "Section"
                    if REFEREE_CTX_RE.search(before):
                        continue            # "round-2 R3 §5" is a referee report
                if OTHER_DOC_RE.search(before.rstrip()):
                    continue                # "`ADJUDICATIONS.md` §A6"
                if SELF_REF_RE.search(sent.text[m.end():m.end() + 60]):
                    continue                # "Section 0a of the response letter"
                if kind in ("Subsection",):
                    kind = "Section"
                if kind == "Section" and own:
                    suffix = sent.text[m.end():m.end() + 1]
                    lookup = num + (suffix if suffix.islower() and
                                    suffix.isalpha() else "")
                    if lookup in own or num in own:
                        continue            # a section of this same document
                tested += 1
                target = _resolve(kind, num, sections, caps, apps)
                if target is None:
                    unresolved += 1
                    r.fail(rel, sent.line,
                           f"{kind} {num} does not resolve in "
                           f"{ws.rel(ws.manuscript)}",
                           sent.text[:240])
                    continue
                resolved.append(target[1])
                pending.append((kind, num, m, target))

            # A number the sentence attributes to its references is supported if
            # it appears in ANY of the targets that sentence cites: a sentence
            # saying "in Appendix Table A3 and Figure 3" is entitled to spread
            # its figures over both.  With a single reference this reduces to
            # the strict rule, which is where the UK-2 defect lived.
            union = "\n".join(resolved)
            for kind, num, m, (tline, ttext) in pending:
                ok_num, missing_nums = _numeric_support(sent.text, m, union)
                if not ok_num:
                    unsupported_num += 1
                    r.fail(rel, sent.line,
                           f"{kind} {num} (target at {ws.rel(ws.manuscript)}:{tline}) "
                           f"contains none of the numbers the citing sentence attributes "
                           f"to it: {', '.join(missing_nums[:6])}",
                           sent.text[:240])
                # Lexical support is a PROSE test and is only meaningful against a
                # prose target.  A table or figure body is a grid of numbers and
                # short column labels, so a correct sentence citing a table will
                # almost never share its "distinctive words" with it: run against
                # UK-15 this arm produced 15 findings and every one was correct
                # prose.  Numeric support is the meaningful test for a table and
                # still runs above.  The narrowing is declared in NOT_CHECKED.
                if kind.lower() in ("table", "figure"):
                    lexical_skipped += 1
                    continue
                ok_lex, tokens = _lexical_support(sent.text, m, ttext)
                if not ok_lex:
                    unsupported_lex += 1
                    r.fail(rel, sent.line,
                           f"{kind} {num} (target at {ws.rel(ws.manuscript)}:{tline}) "
                           f"shares too little vocabulary with the citing sentence "
                           f"(matched {tokens[0]} of the {tokens[1]} distinctive words)",
                           sent.text[:240])
    r.stats.update({"references_tested": tested, "unresolved": unresolved,
                    "numeric_unsupported": unsupported_num,
                    "lexical_unsupported": unsupported_lex,
                    "lexical_skipped_table_or_figure": lexical_skipped})
    r.note(f"{tested} references tested across manuscript and both letters")
    return r


def _resolve(kind: str, num: str, sections, caps, apps):
    if kind == "Section":
        if num in sections:
            _, s, _, text = sections[num]
            return s, text
        return None
    if kind in ("Table", "Figure"):
        key = (kind, num)
        if key in caps:
            return caps[key]
        # tolerate 'Figure 4c' pointing at 'Figure 4'; do NOT let 'Table 5.1',
        # which in this programme is always an external publication's table,
        # collapse onto the paper's own Table 5
        base = re.match(r"^([A-Z]?\d+)[a-z]$", num)
        if base and (kind, base.group(1)) in caps:
            return caps[(kind, base.group(1))]
        return None
    if kind in ("Appendix", "Appendice"):
        k = num.upper()
        if k in apps:
            return apps[k], ""
        if "_" in apps:
            return apps["_"], ""
        return None
    return None


def _numeric_support(sentence: str, ref_match, target_text: str):
    struct = structural_spans(sentence)
    nums, missing = [], []
    for m in NUM_RE.finditer(sentence):
        if in_spans(m.start("int"), struct):
            continue
        if ref_match.start() <= m.start() < ref_match.end():
            continue
        nums.append(m)
    if not nums:
        return True, []
    tindex = NumberIndex()
    tindex.add_text(target_text, "target")

    # A sentence may legitimately quote a TOTAL that the target table breaks down
    # rather than prints: "Table 10 gives all 378,981 lodgements" where the table
    # holds eight cells summing to exactly that.  A literal-substring check can
    # never see it, and rewording correct prose to satisfy the check would be the
    # wrong repair.  Verified on UK-15 Table 10: 11,458 + 12,440 + 60,028 + 94,889
    # + 97,428 + 82,691 + 12,256 + 7,791 = 378,981 exactly.
    cell_total = None
    if "|" in target_text:
        cells = []
        for row in target_text.splitlines():
            if row.count("|") < 2:
                continue
            for cell in row.split("|"):
                cm = NUM_RE.fullmatch(cell.strip())
                if cm:
                    cd = token_decimal(cm)
                    if cd is not None:
                        cells.append(cd)
        if cells:
            cell_total = sum(cells)

    for m in nums:
        d = token_decimal(m)
        if d is None:
            continue
        if tindex.lookup(d, decimals_of(m)):
            return True, []
        if cell_total is not None and d == cell_total:
            return True, []
        missing.append(m.group(0).strip())
    return (not missing), missing


LEXICAL_MIN_WORDS = 4        # below this the test has no discriminating power


def _lexical_support(sentence: str, ref_match, target_text: str):
    """Gross topical mismatch between a citing sentence and its target.

    Applied only where the citing sentence carries at least
    ``LEXICAL_MIN_WORDS`` distinctive content words.  A roadmap sentence --
    "Section 5.1 develops the consequence and Section 6.2 tests it" -- says
    nothing testable about its targets, and testing it anyway produces noise
    rather than signal.  This arm detects a reference pointed at the wrong part
    of the paper; it does not detect a target that contradicts the sentence.
    """
    s = normalise_quotes(normalise_dashes(strip_noise(sentence))).lower()
    if ref_match.end() <= len(s):
        s = s[:ref_match.start()] + " " + s[ref_match.end():]
    words = [w for w in re.findall(r"[a-z][a-z-]{5,}", s) if w not in STOP]
    words = list(dict.fromkeys(words))
    if len(words) < LEXICAL_MIN_WORDS:
        return True, (0, len(words))
    t = normalise_dashes(target_text).lower()
    hits = sum(1 for w in words if w in t or w.rstrip("s") in t)
    return hits >= 2, (hits, len(words))


# =============================================================================
# CHECK 4 -- withdrawal sweep over the entire workspace
# =============================================================================

WITHDRAW_KEYWORDS = ("withdraw", "withdrawn", "overturned", "do not reinstate",
                     "retired", "superseded", "no longer claim", "rescind")

WITHDRAWAL_MARKERS = ("withdraw", "withdrawn", "retire", "retired", "superseded",
                      "no longer", "earlier draft", "do not reinstate", "not licensed",
                      "overturned", "rescinded", "previous draft", "an earlier version",
                      "we stopped", "replaced", "forbidden", "must not", "removed")

AUDIT_DIR_PARTS = ("attacks", "red-team", "redteam", "audit", "references")
AUDIT_FILE_RES = [re.compile(p, re.I) for p in (
    r"^V2-.*\.md$", r"ATTACK-REGISTER.*\.md$", r".*ADJUDICATION.*\.md$",
    r".*REPAIR-VERIFICATION.*\.md$", r"^ENVELOPE-CHECK\.md$", r"^AUDIT\.md$",
    r"^VERIFICATION-REPORT\.md$")]

SWEEP_SUFFIXES = {".md", ".py", ".txt", ".csv", ".tsv", ".json", ".yaml", ".yml",
                  ".r", ".do", ".sql", ".ipynb", ".tex", ".log"}
SWEEP_SKIP_DIRS = {".venv", "venv", ".git", "__pycache__", "node_modules",
                   ".ipynb_checkpoints", ".mypy_cache", ".pytest_cache", "site-packages"}


def derive_withdrawn_patterns(ws: Workspace) -> "tuple[list, str]":
    """Read the withdrawn list out of the paper's own attacks/ files."""
    explicit = ws.attacks / "WITHDRAWN.txt"
    if explicit.exists():
        pats = [l.strip() for l in explicit.read_text(encoding="utf-8").splitlines()
                if l.strip() and not l.strip().startswith("#")]
        return pats, f"explicit list {ws.rel(explicit)}"

    if not ws.attacks.is_dir():
        return [], "no attacks/ directory"

    # a fenced block under a heading that mentions withdrawal
    for f in sorted(ws.attacks.glob("*.md")):
        lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
        in_sec = False
        for i, l in enumerate(lines):
            if l.startswith("#"):
                in_sec = "withdraw" in l.lower()
                continue
            if in_sec and FENCE_RE.match(l):
                block = []
                for j in range(i + 1, len(lines)):
                    if FENCE_RE.match(lines[j]):
                        break
                    if lines[j].strip():
                        block.append(lines[j].strip())
                if len(block) >= 2:
                    return block, f"fenced list in {ws.rel(f)}:{i+1}"

    # fallback: prose quoted on a line that carries a withdrawal keyword.
    # Backticked spans are deliberately NOT harvested: on these lines they are
    # column names and file paths (imd_avg_score, cum_eco_per1000), which occur
    # thousands of times in live code and would drown the sweep.
    found = {}
    span_re = re.compile(r"“([^”\n]{10,140})”|\"([^\"\n]{10,140})\"")
    for f in sorted(ws.attacks.glob("*.md")):
        for ln, raw in enumerate(f.read_text(encoding="utf-8",
                                             errors="replace").splitlines(), 1):
            low = raw.lower()
            if not any(k in low for k in WITHDRAW_KEYWORDS):
                continue
            for m in span_re.finditer(raw):
                s = (m.group(1) or m.group(2) or "").strip()
                s = normalise_quotes(s).strip(" .,;:")
                if not _plausible_pattern(s):
                    continue
                found.setdefault(s.lower(), (s, ws.rel(f), ln))
    # drop patterns contained in longer ones
    keys = sorted(found, key=len)
    keep = []
    for i, k in enumerate(keys):
        if any(k in other for other in keys[i + 1:]):
            continue
        keep.append(found[k])
    return keep, f"harvested from {len(list(ws.attacks.glob('*.md')))} attacks/*.md files"


GENERIC_VERIFICATION_WORDS = set("""withdrawn withdraw withdraws withdrawal overturned
retired superseded rescinded unexplained untested certified pass fail failure earlier
draft previous version claim claims statement sentence wording label paragraph section
audit trail live pipeline made not yes no same above below outstanding flagged fixed
""".split())


def _plausible_pattern(s: str) -> bool:
    """A withdrawn-claim pattern is a phrase of prose, not an identifier."""
    if len(s) < 12 or len(s) > 140:
        return False
    if re.search(r"[_=<>|{}\[\]()\\/]|::|->", s):
        return False              # code, paths, comparisons, register conditions
    if s.endswith((".py", ".md", ".json", ".csv", ".png")):
        return False
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", s)
    if len(words) < 2:
        return False
    if all(w.lower() in GENERIC_VERIFICATION_WORDS for w in words):
        return False              # "earlier draft", "not licensed": marker vocabulary
    return True


def classify_path(ws: Workspace, path: Path) -> str:
    rel = ws.rel(path)
    parts = {p.lower() for p in Path(rel).parts[:-1]}
    if parts & set(AUDIT_DIR_PARTS):
        return "audit"
    name = Path(rel).name
    if any(rx.match(name) for rx in AUDIT_FILE_RES):
        return "audit"
    return "live"


def check_withdrawal(ws: Workspace) -> CheckResult:
    r = CheckResult("withdrawal", "Withdrawn claims survive nowhere in the live workspace")
    patterns, source = derive_withdrawn_patterns(ws)
    r.note(f"withdrawn-string source: {source}")
    if not patterns:
        r.skip("no withdrawn strings could be derived from attacks/ -- this check "
               "did not run, and a green gate does not mean the sweep passed")
        return r

    if isinstance(patterns[0], tuple):
        pat_list = [(p, f"{f}:{l}") for p, f, l in patterns]
    else:
        pat_list = [(p, source) for p in patterns]
    r.stats["patterns"] = len(pat_list)
    for p, origin in pat_list:
        r.note(f"  pattern: {p!r}   [{origin}]")

    compiled = [(re.compile(re.escape(normalise_quotes(p)), re.I), p) for p, _ in pat_list]

    live_hits = marker_exempt = audit_hits = 0
    per_pattern = {p: 0 for p, _ in pat_list}
    shown = {p: 0 for p, _ in pat_list}
    MAX_PER_PATTERN = 6
    for path in _walk(ws.root):
        kind = classify_path(ws, path)
        rel = ws.rel(path)
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except Exception:
            continue
        for i, raw in enumerate(lines):
            hay = normalise_quotes(normalise_dashes(raw))
            for rx, pat in compiled:
                if not rx.search(hay):
                    continue
                if kind == "audit":
                    audit_hits += 1
                    continue
                window = " ".join(lines[max(0, i - 1):i + 2]).lower()
                if any(mk in window for mk in WITHDRAWAL_MARKERS):
                    marker_exempt += 1
                    continue
                live_hits += 1
                per_pattern[pat] += 1
                if shown[pat] >= MAX_PER_PATTERN:
                    r.status = FAIL
                    continue
                shown[pat] += 1
                r.fail(rel, i + 1,
                       f"withdrawn claim {pat!r} survives in a live file with no "
                       f"withdrawal marker on it or either neighbouring line",
                       raw.strip()[:240])

    # the .docx body is a submission deliverable and is inside the sweep
    if ws.docx and HAVE_DOCX:
        try:
            dx = Docx(ws.docx)
            for i, t in enumerate(dx.texts):
                hay = normalise_quotes(normalise_dashes(t))
                for rx, pat in compiled:
                    if rx.search(hay):
                        window = " ".join(dx.texts[max(0, i - 1):i + 2]).lower()
                        if any(mk in window for mk in WITHDRAWAL_MARKERS):
                            marker_exempt += 1
                            continue
                        live_hits += 1
                        per_pattern[pat] = per_pattern.get(pat, 0) + 1
                        r.fail(ws.rel(ws.docx), i + 1,
                               f"withdrawn claim {pat!r} survives in the submission "
                               f".docx (paragraph {i+1})", t.strip()[:240])
        except Exception as exc:                                # pragma: no cover
            r.note(f"could not sweep {ws.rel(ws.docx)}: {exc}")

    r.stats.update({"live_hits": live_hits, "marker_exempt": marker_exempt,
                    "audit_trail_hits": audit_hits,
                    "live_hits_per_pattern": {k: v for k, v in per_pattern.items() if v}})
    r.note(f"live survivors {live_hits}; exempted by an adjacent withdrawal marker "
           f"{marker_exempt}; audit-trail hits (pass by rule) {audit_hits}")
    if live_hits > sum(min(v, MAX_PER_PATTERN) for v in per_pattern.values()):
        r.note(f"detail blocks are capped at {MAX_PER_PATTERN} per pattern; "
               f"live_hits_per_pattern in the stats line carries the true totals")
    return r


def _walk(root: Path):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SWEEP_SKIP_DIRS]
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix.lower() in SWEEP_SUFFIXES:
                try:
                    if p.stat().st_size > 12_000_000:
                        continue
                except OSError:
                    continue
                yield p


# =============================================================================
# CHECK 5 -- the envelope's extremes appear with their winning cells
# =============================================================================

EXTREME_LABEL_RE = re.compile(
    r"\b(min|max|minimum|maximum|least[- ]favourable|least[- ]favorable|deepest|"
    r"widest|extreme|worst)\b", re.I)
CELL_HEADER_RE = re.compile(r"winning\s*cell|\bcell\b|specification", re.I)

BOUND_WORDS = ("bounds", "bound", "excludes", "exclude", "rules out", "ruled out",
               "lies clear", "clear of", "robust to", "cannot exceed", "at most",
               "no specification", "least-favourable", "worst case", "envelope",
               "outside the interval", "above the floor", "below the floor")
FAMILY_WORDS = ("specification", "specifications", "family", "cells", "every ",
                "all ", "any ", "across ", "throughout")
SINGLE_CELL_DISCLAIMERS = ("this cell", "one cell", "its own cell", "a single cell",
                           "at this specification", "not the family", "one point in",
                           "that interval bounds one cell", "single specification")

INTERVAL_RE = re.compile(
    r"\[\s*[−–+-]?\d[\d,]*(?:\.\d+)?\s*(?:,|to|–|-)\s*"
    r"[−–+-]?\d[\d,]*(?:\.\d+)?\s*\]"
    r"|\(\s*[−–+-]?\d[\d,]*(?:\.\d+)?\s*(?:to|–)\s*"
    r"[−–+-]?\d[\d,]*(?:\.\d+)?\s*\)")


def _norm_interval(s: str) -> str:
    """'[−0.30, +0.45]' and '(0.30 to 0.45)' onto one comparable form."""
    s = normalise_dashes(s)
    s = re.sub(r"\s*to\s*", ",", s)
    s = re.sub(r"[\[\]()+\s,]", "|", s)
    s = re.sub(r"\|+", "|", s).strip("|")
    return s


def parse_md_tables(path: Path, with_heading: bool = False):
    """Yield (header_cells, row_cells, line_number[, nearest_heading]).

    The nearest preceding heading matters: in ENVELOPE-CHECK.md the sub-space a
    table describes is named in the heading above it -- "(b) 5.2's own
    definition of clean controls, 72 cells" -- while the rows are labelled only
    "min b" and "max b".  Classifying on the row alone misses the restriction.
    """
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    header, i, heading = None, 0, ""
    while i < len(lines):
        l = lines[i]
        if l.startswith("#"):
            heading = l.lstrip("#").strip()
        if l.lstrip().startswith("|") and i + 1 < len(lines) and \
                re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            header = [c.strip() for c in l.strip().strip("|").split("|")]
            i += 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                row = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                yield (header, row, i + 1, heading) if with_heading \
                    else (header, row, i + 1)
                i += 1
            header = None
            continue
        i += 1


def _cell_tokens(cell: str) -> list:
    s = re.sub(r"[*`]", " ", cell)
    s = re.sub(r"[·,;()\[\]]", " ", s)
    toks = re.findall(r"[A-Za-z_][A-Za-z0-9_]{3,}|\d{4}", s)
    out, seen = [], set()
    for t in toks:
        tl = t.lower()
        if tl in STOP or tl in ("same", "cell", "above", "below", "value"):
            continue
        if tl in seen:
            continue
        seen.add(tl)
        out.append(t)
    return out


def harvest_envelope(ws: Workspace):
    """[(label, value_decimal, decimals, cell_tokens, line, raw_value)]

    Only rows that actually CARRY a winning cell are harvested.  A sensitivity
    profile -- ``| dimension | level | min | median | max |`` -- has extreme
    words in its header and no winning-cell column at all; harvesting it turns
    every number in the table into a demand on the manuscript, which is noise
    rather than a check.  The rule is therefore: a winning-cell column is one
    the header names, or, failing that, a last column holding descriptive prose
    rather than a number.
    """
    out = []
    if not ws.envelope.exists():
        return out
    for header, row, ln, heading in parse_md_tables(ws.envelope, with_heading=True):
        if not row or len(row) < 3:
            continue
        label = re.sub(r"[*`]", "", row[0]).strip()
        cell_col, named = None, False
        for j, h in enumerate(header):
            if CELL_HEADER_RE.search(h):
                cell_col, named = j, True
        if cell_col is None:
            cell_col = len(row) - 1
        cell_txt = row[cell_col] if cell_col < len(row) else ""
        tokens = _cell_tokens(cell_txt)
        if not named and len(tokens) < 2:
            continue                       # no winning cell -> out of scope
        is_extreme = bool(EXTREME_LABEL_RE.search(label)) or \
            (named and any(EXTREME_LABEL_RE.search(h) for h in header[1:cell_col]))
        if not is_extreme:
            continue
        value_cols = range(1, min(cell_col, len(row)))
        for j in value_cols:
            cellv = row[j]
            bold = re.findall(r"\*\*([^*]+)\*\*", cellv)
            search_in = " ".join(bold) if bold else cellv
            for m in NUM_RE.finditer(search_in):
                d = token_decimal(m)
                if d is None or decimals_of(m) == 0:
                    continue          # extremes here are always decimals
                out.append((f"{label} | {header[j] if j < len(header) else ''}".strip(" |"),
                            d, decimals_of(m), tokens, ln, m.group(0), heading))
    return out


def check_envelope(ws: Workspace) -> CheckResult:
    r = CheckResult("envelope", "Envelope extremes appear in the manuscript with their winning cells")
    if not ws.envelope.exists():
        r.skip(f"no {ws.rel(ws.envelope)} -- this check did not run")
        return r
    rows = harvest_envelope(ws)
    r.stats["extreme_values_harvested"] = len(rows)
    if not rows:
        # An ENVELOPE-CHECK.md with no parseable extremes established nothing, and
        # letting it PASS is a vacuous green: the file's presence, not its content,
        # would be clearing the check.  Found on UK-26, whose stage-1 probe records
        # the derived space and says in terms that the statistic was NOT evaluated
        # over it, and which the check nonetheless passed.
        r.skip("ENVELOPE-CHECK.md exists but no extremes could be parsed from it, so "
               "this check has established nothing about the envelope. Either the "
               "extremes have not been computed yet, or the table is not in the "
               "machine-readable form the harvest reads.")
        return r

    man_lines = ws.manuscript_lines()
    man_rel = ws.rel(ws.manuscript)
    # the bound-sentence arm reads prose only: a pipe-table row is not a sentence
    man_sents = iter_sentences(ws.manuscript, man_rel, skip_sections=("references",),
                               skip_tables=True)

    missing = uncelled = 0
    for label, value, dec, tokens, ln, raw, _heading in rows:
        occurrences = _find_value_lines(man_lines, value, dec)
        if not occurrences:
            missing += 1
            r.fail(ws.rel(ws.envelope), ln,
                   f"envelope extreme {raw} ({label}) appears nowhere in "
                   f"{man_rel}", f"winning cell: {' '.join(tokens[:8])}")
            continue
        if not tokens:
            continue
        need = min(2, len(tokens))
        best, best_line = 0, occurrences[0]
        for oln in occurrences:
            ctx = " ".join(man_lines[max(0, oln - 2):oln + 1]).lower()
            hits = sum(1 for t in tokens if t.lower() in ctx)
            if hits > best:
                best, best_line = hits, oln
        if best < need:
            uncelled += 1
            r.fail(man_rel, best_line,
                   f"envelope extreme {raw} ({label}) is printed without its winning "
                   f"cell: matched {best} of the {need} descriptors required from "
                   f"{tokens[:6]}",
                   man_lines[best_line - 1].strip()[:240])

    # (c) a single cell's interval offered as a bound over specifications.
    # An interval the envelope itself certifies as an extreme IS a family bound
    # and may be written as one; an interval the envelope does not carry is a
    # single cell's, and a family-scope word beside it is the defect.
    single_cell = 0
    envelope_intervals = {_norm_interval(x)
                          for x in INTERVAL_RE.findall(ws.text(ws.envelope))}
    r.stats["envelope_certified_intervals"] = len(envelope_intervals)
    for s in man_sents:
        low = s.text.lower()
        iv = INTERVAL_RE.search(s.text)
        if not iv:
            continue
        if _norm_interval(iv.group(0)) in envelope_intervals:
            continue
        if not any(b in low for b in BOUND_WORDS):
            continue
        if not any(f in low for f in FAMILY_WORDS):
            continue
        if any(d in low for d in SINGLE_CELL_DISCLAIMERS):
            continue
        single_cell += 1
        r.fail(man_rel, s.line,
               f"the interval {iv.group(0).strip()} is not one ENVELOPE-CHECK.md "
               f"certifies over the family, yet it is offered as a bound with a "
               f"family-scope word in the same sentence and no single-cell disclaimer",
               s.text[:300])

    r.stats.update({"extremes_missing_from_manuscript": missing,
                    "extremes_without_winning_cell": uncelled,
                    "interval_as_family_bound": single_cell})
    return r


def _find_value_lines(lines: list, value: Decimal, decimals: int) -> list:
    out = []
    target = float(abs(value))
    tol = 0.5 * (10 ** -decimals) if decimals else 0.5
    for i, raw in enumerate(lines, 1):
        for m in NUM_RE.finditer(raw):
            d = token_decimal(m)
            if d is None:
                continue
            v = float(abs(d))
            if abs(v - target) < 1e-12 or \
               (abs(v - target) <= tol and
                    (_rounds_onto(v, target, decimals) or _rounds_onto(target, v, None))):
                out.append(i)
                break
    return out


# =============================================================================
# CHECK 6 -- a sub-space statistic attached to the whole space
# =============================================================================

# Narrow on purpose.  A loose vocabulary classifies ordinary headings ("What was
# measured", "Comparison against the published bound") as restricted cuts, and
# then reports a significance level as a sub-space extreme.  A sub-space row
# must SAY it is one.
SUBSPACE_LABEL_RE = re.compile(
    r"\brestricted\b|\bclean[- ]controls?\b|\bsubfamily\b|\bsub-?space\b|"
    r"\bown scope\b|\btightest\b|\bdummy (?:in|out)\b|\bband [A-G]\b|\bsubset\b|"
    r"\bnested\b|\bconditional on\b|\bwithin the\b|\bexcluding\b|\bonly\b|"
    r"\b\d+[- ](?:cell|window|point)\b|\binside\b", re.I)
FULLSPACE_LABEL_RE = re.compile(
    r"\bfull\b|\bwhole\b|\bentire\b|\bderived space\b|\ball cells\b|\bevery cell\b|"
    r"\bproduct\b|abstract'?s reading|\bno deletion\b|\bunrestricted\b", re.I)

WHOLE_SPACE_QUANTIFIERS = (
    "across all", "over all", "across every", "in every", "every specification",
    "any specification", "all specifications", "no specification", "the whole space",
    "the entire space", "all cells", "every cell", "throughout the", "in all",
    "across specifications", "across the specification family", "the full space",
    "under every", "on every", "whatever the specification", "regardless of specification",
    "robust across", "holds across", "in each of the")


def check_subspace(ws: Workspace) -> CheckResult:
    r = CheckResult("subspace", "No sub-space statistic is attached to the whole space")
    if not ws.envelope.exists():
        r.skip(f"no {ws.rel(ws.envelope)}: sub-space labels come from the envelope "
               "tables, so this check did not run")
        return r

    # Only genuine extremes rows -- the ones that carry a winning cell -- are
    # classified.  Everything else in the envelope is working, not a claim.
    sub, full, untestable = {}, set(), 0
    for label, value, dec, tokens, ln, raw, heading in harvest_envelope(ws):
        joined = f"{label} || {heading}"
        v = round(float(abs(value)), 6)
        if FULLSPACE_LABEL_RE.search(joined):
            full.add(v)
        elif SUBSPACE_LABEL_RE.search(joined):
            ev = _restriction_evidence(f"{label} {heading}")
            if not ev[0] and not ev[1]:
                untestable += 1
                continue
            sub.setdefault(v, (f"{label} @ {heading}".strip(" @"), ev, dec, raw, ln))

    subspace_only = {k: v for k, v in sub.items() if k not in full}
    r.stats.update({"subspace_only_values": len(subspace_only),
                    "fullspace_values": len(full),
                    "subspace_rows_with_no_nameable_restriction": untestable})
    r.note(f"{len(sub)} extremes on rows the envelope labels as a restricted cut, "
           f"{len(full)} on rows it labels as the full space, "
           f"{len(subspace_only)} sub-space-only")
    if untestable:
        r.note(f"{untestable} restricted-cut extreme(s) carry neither a cell count nor "
               f"a nameable restriction, so no sentence about them can be tested")
    if not subspace_only:
        r.note("no sub-space-only values to trace")
        return r

    man_rel = ws.rel(ws.manuscript)
    hits = 0
    for s in iter_sentences(ws.manuscript, man_rel, skip_sections=("references",),
                            skip_tables=True):
        low = s.text.lower()
        if not any(q in low for q in WHOLE_SPACE_QUANTIFIERS):
            continue
        for m in NUM_RE.finditer(s.text):
            d = token_decimal(m)
            # Two decimals is the floor for identifying a specific extreme.  A
            # one-decimal "1.6" in prose is not evidence that the sentence is
            # citing an envelope's 1.6062, and saying so would be a false
            # statement about the manuscript rather than a finding.
            if d is None or decimals_of(m) < 2:
                continue
            # the manuscript rounds: the abstract prints -1.38 for the
            # envelope's -1.3814, and that is the same claim
            key = _match_key(subspace_only, float(abs(d)), decimals_of(m))
            if key is None:
                continue
            label, ev, dec, raw, ln = subspace_only[key]
            if _names_restriction(low, ev):
                continue                    # the sub-space is named in the sentence
            hits += 1
            r.fail(man_rel, s.line,
                   f"{m.group(0).strip()} is an extreme of the sub-space "
                   f"'{label}' ({ws.rel(ws.envelope)}:{ln}) but the sentence "
                   f"quantifies over the whole space without naming that restriction "
                   f"(neither its size {sorted(ev[0]) or 'n/a'} nor its name "
                   f"{sorted(ev[1])[:3]} appears)",
                   s.text[:300])
            break
    r.stats["sentences_flagged"] = hits
    return r


def _match_key(table: dict, value: float, decimals: int):
    """The table key the printed value refers to, allowing either to be a
    rounding of the other."""
    best = None
    for k in table:
        if abs(k - value) < 1e-12:
            return k
        if _rounds_onto(k, value, decimals) or _rounds_onto(value, k, None):
            if best is None or abs(k - value) < abs(best - value):
                best = k
    return best


def _restriction_evidence(heading: str):
    """(cell counts, distinctive phrases) that would name a sub-space."""
    h = re.sub(r"[*`]", " ", heading or "")
    counts = {int(x) for x in re.findall(r"(?<![\d.])(\d{2,6})(?![\d.])", h)
              if 1 < int(x) < 10 ** 6}
    words = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z-]{2,}", h)
             if w.lower() not in STOP]
    phrases = set()
    for a, b in zip(words, words[1:]):
        p = f"{a} {b}"
        if len(p) >= 12:
            phrases.add(p)
            phrases.add(p.replace(" ", "-"))
    return counts, phrases


def _names_restriction(sentence_lower: str, ev) -> bool:
    counts, phrases = ev
    for c in counts:
        if re.search(rf"(?<![\d.]){c}(?![\d.])", sentence_lower):
            return True
    return any(p in sentence_lower for p in phrases)


# =============================================================================
# CHECK 7 -- the .docx invariants
# =============================================================================

# Both source spellings are in use: plain "[12]" raised by md_to_docx after the
# build, and pandoc's own superscript form "^\[38,40,48\]^" (UK-2, UK-37).
# Ranges "[43-47]" are citations too, and reading them as one marker rather
# than five is what made an early version of this check report that UK-2's
# references were out of first-appearance order when they are not.
CIT_GROUP_RE = re.compile(
    r"\^?\\?\[\d+(?:\s*[-–]\s*\d+)?(?:\s*,\s*\d+(?:\s*[-–]\s*\d+)?)*\\?\]\^?")


def citation_numbers(group: str) -> list:
    """The reference numbers a marker group names, ranges expanded."""
    out = []
    inner = re.sub(r"[\^\\\[\]]", "", group)
    for part in inner.split(","):
        part = part.strip()
        m = re.fullmatch(r"(\d+)\s*[-–]\s*(\d+)", part)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            if 0 < b - a < 40:
                out.extend(range(a, b + 1))
                continue
        if part.isdigit():
            out.append(int(part))
    return out


def md_citation_groups(md_path: Path, refnums: set) -> list:
    """[(line, group_text, numbers)] over the whole manuscript.

    The reference LIST entries are skipped; everything else counts, including
    citations in an appendix that sits after the reference list, because the
    .docx carries those too and the two counts must be comparable.
    """
    out, in_refs, in_fence = [], False, False
    for ln, raw in enumerate(md_path.read_text(encoding="utf-8",
                                               errors="replace").splitlines(), 1):
        if raw.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or DRAFT_META_RE.match(raw):
            continue
        if re.match(r"^\s{0,3}#{1,6}\s", raw):
            in_refs = bool(re.match(r"^\s{0,3}#{1,6}\s*(references|bibliography)\s*$",
                                    raw.strip(), re.I))
            continue
        if in_refs and re.match(r"^\s{0,3}(?:\[\d{1,3}\]|\d{1,3}[.)])\s+\S", raw):
            continue                      # a reference-list entry, not a citation
        for m in CIT_GROUP_RE.finditer(raw):
            nums = citation_numbers(m.group(0))
            if nums and refnums and all(n in refnums for n in nums):
                out.append((ln, m.group(0), nums))
    return out

# Drafting metadata that md_to_docx strips from the deliverable, and that must
# therefore not be compared against the .docx body.
DRAFT_META_RE = re.compile(
    r"^\s*(target journal|manuscript type|manuscript stage|status)\b\s*[:.]", re.I)


def md_reference_numbers(path: Path) -> set:
    nums, in_refs, in_fence = set(), False, False
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.rstrip()
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if not in_refs:
            if re.match(r"^\s{0,3}#{1,6}\s*(references|bibliography)\s*$", line, re.I):
                in_refs = True
            continue
        if re.match(r"^\s{0,3}#{1,6}\s", line):
            break
        m = re.match(r"^\s{0,3}(?:\[(\d{1,3})\]|(\d{1,3})[.)])\s+\S", line)
        if m:
            nums.add(int(m.group(1) or m.group(2)))
    return nums


def check_docx(ws: Workspace) -> CheckResult:
    r = CheckResult("docx", "Submission .docx invariants")
    if not ws.docx:
        r.skip("no .docx found")
        return r
    if not HAVE_DOCX:
        r.skip("python-docx unavailable")
        return r
    rel = ws.rel(ws.docx)
    dx = Docx(ws.docx)
    body = dx.body_text()

    # --- 7a superscript citation runs match the marker count ----------------
    refnums = md_reference_numbers(ws.manuscript)
    md_text = ws.text(ws.manuscript)
    refs_pos = re.search(r"^#{1,6}\s*References\s*$", md_text, re.M | re.I)
    md_body = "\n".join(l for l in (md_text[:refs_pos.start()] if refs_pos
                                    else md_text).splitlines()
                        if not DRAFT_META_RE.match(l))
    groups = md_citation_groups(ws.manuscript, refnums)
    md_groups = len(groups)
    sup = dx.superscript_runs()
    sup_cit = [t for _, t in sup
               if re.fullmatch(r"\s*\[?\s*\d+(?:\s*[-–]\s*\d+)?"
                               r"(?:\s*,\s*\d+(?:\s*[-–]\s*\d+)?)*\s*\]?\s*", t or "")]
    r.stats.update({"md_citation_groups": md_groups,
                    "docx_superscript_runs": len(sup),
                    "docx_superscript_citation_runs": len(sup_cit)})
    if not sup_cit:
        r.fail(rel, 0, "no superscript citation runs found in the .docx",
               f"manuscript carries {md_groups} citation marker groups")
    elif len(sup_cit) != md_groups:
        r.fail(rel, 0,
               f"superscript citation runs ({len(sup_cit)}) do not match the "
               f"manuscript's citation marker groups ({md_groups})",
               f"{len(sup)} superscript runs total; "
               f"{len(refnums)} numbered reference entries")

    # --- 7b zero content footnotes ------------------------------------------
    fn_refs = dx.document_xml.count("footnoteReference")
    fn_ids = re.findall(r'<w:footnote\b[^>]*w:type="(\w+)"', dx.footnotes_xml)
    fn_all = re.findall(r"<w:footnote\b[^>]*>", dx.footnotes_xml)
    content_fn = max(0, len(fn_all) - len(fn_ids))
    r.stats.update({"footnote_references": fn_refs, "content_footnotes": content_fn})
    if fn_refs or content_fn:
        r.fail(rel, 0, f"content footnotes present: {fn_refs} reference(s) in the body, "
                       f"{content_fn} non-separator footnote(s)")

    # --- 7c exactly one author block ----------------------------------------
    AUTHOR = ["Kieran Zhane", "Independent Author", "kieranzhane@gmail.com"]
    starts = [i for i, t in enumerate(dx.texts) if t.strip() == AUTHOR[0]]
    blocks = 0
    for i in starts:
        seq = [dx.texts[j].strip() for j in range(i, min(i + 3, len(dx.texts)))]
        if seq == AUTHOR:
            blocks += 1
    r.stats["author_blocks"] = blocks
    if blocks != 1:
        r.fail(rel, (starts[0] + 1) if starts else 0,
               f"expected exactly one author block, found {blocks}",
               f"'{AUTHOR[0]}' appears at paragraph(s) {[s+1 for s in starts]}")
    elif starts and starts[0] > 2:
        r.fail(rel, starts[0] + 1,
               f"author block is at paragraph {starts[0]+1}, not directly under the title")

    # --- 7d references in first-appearance order ----------------------------
    ref_i = dx.heading_index(r"references\s*$")
    if ref_i < 0:
        r.fail(rel, 0, "no References heading in the .docx")
    else:
        # First-appearance order is read from the manuscript, where markers keep
        # their brackets: python-docx returns superscript runs individually and
        # a raised "[43-47]" arrives as bare text, so the .docx is the wrong
        # place to reconstruct reading order from.
        order, seen, where = [], set(), {}
        for ln, _grp, nums in groups:
            for n in nums:
                if n not in seen:
                    seen.add(n)
                    order.append(n)
                    where[n] = ln
        r.stats["citation_first_appearance"] = order[:30]
        bad = [(k, order[k]) for k in range(len(order)) if order[k] != k + 1]
        if bad:
            k, got = bad[0]
            r.fail(ws.rel(ws.manuscript), where.get(got, 0),
                   f"references are not in first-appearance order: the {k+1}th distinct "
                   f"marker encountered is [{got}], expected [{k+1}]",
                   f"first 20 in order of appearance: {order[:20]}")
        missing = sorted(refnums - seen)
        if missing:
            r.fail(ws.rel(ws.manuscript), 0,
                   f"{len(missing)} reference entry/entries are never cited in the body",
                   f"uncited: {missing[:20]}")
        # entry numbering inside the section
        entries = []
        for t in dx.texts[ref_i + 1:]:
            m = re.match(r"^\s*(?:\[(\d{1,3})\]|(\d{1,3})[.)])\s+\S", t)
            if m:
                entries.append(int(m.group(1) or m.group(2)))
        r.stats["docx_reference_entries"] = len(entries)
        if entries and entries != list(range(1, len(entries) + 1)):
            r.fail(rel, 0, "reference entry numbers in the .docx are not 1..N ascending",
                   f"first 20: {entries[:20]}")

        # --- 7e references before any appendix ------------------------------
        app_i = -1
        for i, t in enumerate(dx.texts):
            if re.match(r"^\s*Appendix\b", t.strip(), re.I) and \
                    (dx.paragraphs[i].style.name or "").startswith(("Heading", "Title")):
                app_i = i
                break
        r.stats["references_paragraph"] = ref_i
        r.stats["first_appendix_paragraph"] = app_i
        if app_i >= 0 and app_i < ref_i:
            r.fail(rel, app_i + 1,
                   f"an Appendix heading (paragraph {app_i+1}) precedes the References "
                   f"heading (paragraph {ref_i+1})", dx.texts[app_i][:120])

    # --- 7f Times New Roman, black ------------------------------------------
    default_font = re.search(r'<w:rFonts[^>]*w:ascii="([^"]+)"', dx.styles_xml)
    r.stats["default_font"] = default_font.group(1) if default_font else None
    bad_font, bad_colour = [], []
    for i, p in enumerate(dx.paragraphs):
        for run in p.runs:
            name = run.font.name
            if name and name != "Times New Roman":
                bad_font.append((i + 1, name, run.text[:40]))
            col = run.font.color
            if col is not None and col.rgb is not None and str(col.rgb) != "000000":
                bad_colour.append((i + 1, str(col.rgb), run.text[:40]))
    if default_font and default_font.group(1) != "Times New Roman":
        r.fail(rel, 0, f"document default font is {default_font.group(1)}, "
                       f"not Times New Roman")
    for i, name, txt in bad_font[:10]:
        r.fail(rel, i, f"run in a non-Times-New-Roman font ({name})", txt)
    for i, col, txt in bad_colour[:10]:
        r.fail(rel, i, f"run in a non-black colour (#{col})", txt)
    r.stats.update({"non_tnr_runs": len(bad_font), "non_black_runs": len(bad_colour)})

    # --- 7g title and abstract indents --------------------------------------
    title_i = 0
    for i, p in enumerate(dx.paragraphs[:6]):
        if (p.style.name or "").startswith(("Title", "Heading 1")):
            title_i = i
            break
    ti = dx.paragraphs[title_i].paragraph_format.left_indent
    ok_title = ti is not None and abs(ti.cm - 2.0) <= 0.02
    r.stats["title_indent_cm"] = round(ti.cm, 3) if ti is not None else None
    if not ok_title:
        r.fail(rel, title_i + 1,
               f"title left indent is {('%.2f cm' % ti.cm) if ti is not None else 'unset'}, "
               f"house style is 2.00 cm", dx.texts[title_i][:100])
    aidx, _ = dx.abstract_block()
    bad_abs = []
    for i in aidx:
        ai = dx.paragraphs[i].paragraph_format.left_indent
        if ai is None or abs(ai.cm - 1.0) > 0.02:
            bad_abs.append((i + 1, None if ai is None else round(ai.cm, 3)))
    r.stats["abstract_indents_cm"] = [v for _, v in bad_abs] or "all 1.00"
    for i, v in bad_abs[:5]:
        r.fail(rel, i, f"abstract paragraph left indent is "
                       f"{'unset' if v is None else ('%.2f cm' % v)}, house style is 1.00 cm")

    # --- 7h zero em and en dashes, hyphens preserved ------------------------
    em = body.count(EM_DASH)
    en = body.count(EN_DASH)
    r.stats.update({"em_dashes": em, "en_dashes": en})
    if em:
        r.fail(rel, _first_para_with(dx.texts, EM_DASH),
               f"{em} em dash(es) in the .docx body",
               _snippet_with(dx.texts, EM_DASH))
    if en:
        r.fail(rel, _first_para_with(dx.texts, EN_DASH),
               f"{en} en dash(es) in the .docx body",
               _snippet_with(dx.texts, EN_DASH))

    md_hyphens = set(re.findall(r"[A-Za-z]{2,}-[A-Za-z]{2,}", md_body))
    docx_low = body
    lost = sorted(t for t in md_hyphens if t not in docx_low)[:200]
    r.stats["hyphenated_compounds_md"] = len(md_hyphens)
    r.stats["hyphenated_compounds_lost"] = len(lost)
    if lost:
        r.fail(rel, 0,
               f"{len(lost)} hyphenated compound(s) present in MANUSCRIPT.md are absent "
               f"from the .docx body -- hyphens may not have been preserved",
               ", ".join(lost[:12]))
    return r


def _first_para_with(texts, ch):
    for i, t in enumerate(texts):
        if ch in t:
            return i + 1
    return 0


def _snippet_with(texts, ch):
    for t in texts:
        if ch in t:
            i = t.index(ch)
            return t[max(0, i - 50):i + 50]
    return ""


# =============================================================================
# CHECK 8 -- British spelling, no emphasis in the body
# =============================================================================

AMERICANISMS = {
    r"analyz(e|es|ed|ing)": "analys-", r"\bbehavior(s|al|ally)?\b": "behaviour",
    r"\bcenter(s|ed|ing)?\b": "centre", r"\bcolor(s|ed|ing|ful)?\b": "colour",
    r"\bdefense(s)?\b": "defence", r"\bfavor(s|ed|ing|able|ably)?\b": "favour",
    r"\bhonor(s|ed|ing)?\b": "honour", r"\blabor(s|ed|ing)?\b": "labour",
    r"\bmodel(ing|ed)\b": "modelling/modelled", r"\blabel(ing|ed)\b": "labelling/labelled",
    r"\bfuel(ing|ed)\b": "fuelling/fuelled", r"\btravel(ing|ed)\b": "travelling/travelled",
    r"\bcancel(ing|ed)\b": "cancelling/cancelled",
    r"\bartifact(s)?\b": "artefact",
    # NOT "meter": in British English the unit of length is a metre but the
    # measuring device is a meter, and these are energy papers full of
    # prepayment meters and smart meters.
    r"\bliter(s)?\b": "litre", r"\bsulfur\b": "sulphur",
    r"\baluminum\b": "aluminium", r"\bneighbor(s|hood|ing)?\b": "neighbour",
    r"\bfulfill(s|ed|ing|ment)?\b": "fulfil", r"\benroll(ment)\b": "enrolment",
    r"\boffense(s)?\b": "offence", r"\bpract(ice)d\b": "practised",
    r"organiz(e|es|ed|ing|ation|ations|ational)": "organis-",
    r"recogniz(e|es|ed|ing|able)": "recognis-",
    r"emphasiz(e|es|ed|ing)": "emphasis-", r"minimiz(e|es|ed|ing|ation)": "minimis-",
    r"maximiz(e|es|ed|ing|ation)": "maximis-", r"summariz(e|es|ed|ing)": "summaris-",
    r"characteriz(e|es|ed|ing|ation)": "characteris-",
    r"generaliz(e|es|ed|ing|ation)": "generalis-",
    r"normaliz(e|es|ed|ing|ation)": "normalis-", r"utiliz(e|es|ed|ing|ation)": "utilis-",
    r"prioritiz(e|es|ed|ing)": "prioritis-", r"criticiz(e|es|ed|ing)": "criticis-",
    r"hypothesiz(e|es|ed|ing)": "hypothesis-", r"formaliz(e|es|ed|ing)": "formalis-",
    r"penaliz(e|es|ed|ing)": "penalis-", r"standardiz(e|es|ed|ing|ation)": "standardis-",
    r"realiz(e|es|ed|ing)": "realis-", r"stabiliz(e|es|ed|ing|ation)": "stabilis-",
}
AMERICANISM_RES = [(re.compile(p, re.I), b) for p, b in AMERICANISMS.items()]

EMPH_BOLD_RE = re.compile(r"\*\*[^*\n]{1,200}\*\*")
EMPH_ITAL_RE = re.compile(r"(?<![\w*])\*[^*\s][^*\n]{0,200}\*(?![\w*])"
                          r"|(?<![\w_])_[^_\s][^_\n]{0,200}_(?![\w_])")


def check_style(ws: Workspace) -> CheckResult:
    r = CheckResult("style", "British spelling; no bold or italic emphasis in the body")
    files = [p for p in (ws.manuscript, ws.r2r, ws.cover) if p and p.exists()]
    if not files:
        r.skip("nothing to check")
        return r

    spell_hits = emph_hits = 0
    for path in files:
        rel = ws.rel(path)
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        in_fence, in_refs = False, False
        for ln, raw in enumerate(lines, 1):
            if FENCE_RE.match(raw):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            if raw.startswith("#"):
                in_refs = bool(re.match(r"^#{1,6}\s*(references|bibliography)\s*$",
                                        raw.strip(), re.I))
                continue
            if in_refs:
                continue
            clean = strip_noise(raw)
            quotes = quoted_spans(clean)
            for rx, brit in AMERICANISM_RES:
                for m in rx.finditer(clean):
                    if in_spans(m.start(), quotes):
                        continue
                    spell_hits += 1
                    r.fail(rel, ln,
                           f"American spelling {m.group(0)!r} (British: {brit})",
                           raw.strip()[:200])
            if raw.lstrip().startswith("|") or raw.lstrip().startswith(">"):
                continue
            if re.match(r"^\s*(Table|Figure|Box)\s+[A-Z]?\d", raw.strip()):
                continue
            body = MATH_RE.sub(" ", INLINE_CODE_RE.sub(" ", raw))
            for m in EMPH_BOLD_RE.finditer(body):
                emph_hits += 1
                r.fail(rel, ln, f"bold emphasis in body prose: {m.group(0)[:60]!r}",
                       raw.strip()[:200])
            for m in EMPH_ITAL_RE.finditer(body):
                emph_hits += 1
                r.fail(rel, ln, f"italic emphasis in body prose: {m.group(0)[:60]!r}",
                       raw.strip()[:200])

    # emphasis in the built .docx body
    if ws.docx and HAVE_DOCX:
        try:
            dx = Docx(ws.docx)
            ref_i = dx.heading_index(r"references\s*$")
            n = 0
            for i, p in enumerate(dx.paragraphs):
                if ref_i >= 0 and i >= ref_i:
                    break
                style = p.style.name or ""
                if style.startswith(("Heading", "Title", "Caption")):
                    continue
                t = p.text.strip()
                if re.match(r"^(Table|Figure|Box)\s+[A-Z]?\d", t) or \
                        re.match(r"^(Keywords|JEL codes|Highlights|Visual abstract)", t):
                    continue
                for run in p.runs:
                    if (run.bold or run.italic) and run.text.strip():
                        n += 1
                        if n <= 10:
                            r.fail(ws.rel(ws.docx), i + 1,
                                   f"{'bold' if run.bold else 'italic'} run in .docx body",
                                   run.text[:80])
            r.stats["docx_emphasis_runs"] = n
        except Exception as exc:                                # pragma: no cover
            r.note(f"could not read {ws.rel(ws.docx)}: {exc}")

    r.stats.update({"american_spellings": spell_hits, "markdown_emphasis": emph_hits})
    return r


# =============================================================================
# Driver
# =============================================================================

CHECKS = [
    ("abstract", check_abstract),
    ("numbers", check_numbers),
    ("xrefs", check_xrefs),
    ("withdrawal", check_withdrawal),
    ("envelope", check_envelope),
    ("subspace", check_subspace),
    ("docx", check_docx),
    ("style", check_style),
]
CHECK_TITLES = {
    "abstract": "Abstract word count, and the source of any asserted cap",
    "numbers": "Cross-document numbers trace to MANUSCRIPT.md or RESULTS.md",
    "xrefs": "Cross-references resolve and their targets carry what is claimed",
    "withdrawal": "Withdrawal sweep over the entire workspace",
    "envelope": "Envelope extremes appear with their winning cells",
    "subspace": "No sub-space statistic attached to the whole space",
    "docx": "Submission .docx invariants",
    "style": "British spelling; no emphasis in the body",
}

RULE = "=" * 100


def run(ws: Workspace, only=None) -> list:
    results = []
    for cid, fn in CHECKS:
        if only and cid not in only:
            continue
        try:
            res = fn(ws)
            res.finish()
            results.append(res)
        except Exception as exc:                                # pragma: no cover
            import traceback
            res = CheckResult(cid, CHECK_TITLES[cid])
            res.status = FAIL
            res.findings.append(Finding("submission_gate.py", 0,
                                        f"check crashed: {exc.__class__.__name__}: {exc}",
                                        traceback.format_exc(limit=3)))
            results.append(res)
    apply_exceptions(ws, results)
    return results


# ---------------------------------------------------------------- exceptions
# A check can be right about its rule and wrong about a particular sentence:
# numeric support cannot see a number that is the PRODUCT of two of a table's
# own columns, and lexical support cannot judge a one-clause citation.  The
# answer is neither to reword correct prose nor to loosen the check, but to
# record a verified exception WITH ITS EVIDENCE.
#
# attacks/GATE-EXCEPTIONS.md, one per line:
#     - check | file:line | evidence that the flagged text is correct
#
# Exceptions are never silent.  They are printed on every run under their own
# heading, counted separately, and an exception whose finding no longer fires
# is reported as stale so the file cannot rot into a blanket suppression.
def load_exceptions(ws: Workspace) -> list:
    path = ws.root / "attacks" / "GATE-EXCEPTIONS.md"
    if not path.exists():
        return []
    out = []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line.startswith("-"):
            continue
        parts = [p.strip() for p in line.lstrip("-").split("|")]
        if len(parts) < 3 or not parts[2]:
            continue                      # an exception with no evidence is not one
        loc = parts[1].rsplit(":", 1)
        if len(loc) != 2 or not loc[1].isdigit():
            continue
        out.append({"check": parts[0], "file": loc[0], "line": int(loc[1]),
                    "evidence": " | ".join(parts[2:])})
    return out


def apply_exceptions(ws: Workspace, results: list) -> None:
    excs = load_exceptions(ws)
    if not excs:
        return
    matched = set()
    for res in results:
        keep, moved = [], []
        for f in res.findings:
            # one entry is consumed per finding, so a line carrying TWO distinct
            # findings needs two entries and gets them; without the `i not in
            # matched` guard the second finding re-matched the first entry and
            # the second was reported stale for ever.
            hit = next((i for i, e in enumerate(excs)
                        if i not in matched
                        and e["check"] == res.id and e["file"] == f.file
                        and e["line"] == f.line), None)
            if hit is None:
                keep.append(f)
            else:
                matched.add(hit)
                moved.append((f, excs[hit]))
        if moved:
            res.findings = keep
            res.exceptions = moved
            if not keep and res.status == FAIL:
                res.status = PASS
    stale = [e for i, e in enumerate(excs) if i not in matched]
    if stale:
        for res in results:
            res.stale_exceptions = getattr(res, "stale_exceptions", [])
        results[0].stale_exceptions = stale


def report(ws: Workspace, results: list, verbose: bool = True) -> int:
    print(RULE)
    print(f"SUBMISSION GATE  |  {ws.name}")
    print(f"  workspace   {ws.root}")
    print(f"  manuscript  {ws.rel(ws.manuscript)}")
    print(f"  docx        {ws.rel(ws.docx) if ws.docx else '(none)'}")
    print(RULE)

    print(f"\n{'CHECK':<12} {'STATUS':<7} {'FAILS':>5}  TITLE")
    print("-" * 100)
    for r in results:
        print(f"{r.id:<12} {r.status:<7} {len(r.findings):>5}  {r.title[:66]}")
    n_fail = sum(1 for r in results if r.status == FAIL)
    n_skip = sum(1 for r in results if r.status == SKIP)
    n_find = sum(len(r.findings) for r in results)
    print("-" * 100)
    verdict = FAIL if n_fail else ("PART" if n_skip else PASS)
    print(f"{'TOTAL':<12} {verdict:<7} {n_find:>5}  "
          f"{n_fail} check(s) failed, {n_skip} skipped, "
          f"{len(results) - n_fail - n_skip} passed")
    if n_skip:
        skipped = ", ".join(r.id for r in results if r.status == SKIP)
        print(f"\n  !! {n_skip} check(s) DID NOT RUN ({skipped}).  This run is not a "
              f"clearance even\n     where nothing failed: a skipped check has "
              f"established nothing.  The reason for\n     each skip is in its detail "
              f"block below.")

    for r in results:
        if r.status == PASS and not r.notes and not r.stats:
            continue
        print(f"\n{RULE}\n{r.id.upper()}  [{r.status}]  {r.title}\n{RULE}")
        for n in r.notes:
            print(f"  note: {n}")
        if r.stats and verbose:
            print(f"  stats: {json.dumps(r.stats, default=str)[:1200]}")
        for i, f in enumerate(r.findings, 1):
            print(f"\n  ({i}) {f.file}:{f.line}")
            print(f"      {f.message}")
            if f.evidence:
                for line in str(f.evidence).splitlines()[:4]:
                    print(f"      | {line[:170]}")

    print(f"\n{RULE}")
    shown_exc = [(r, e) for r in results for e in getattr(r, "exceptions", [])]
    if shown_exc:
        print(RULE)
        print("VERIFIED EXCEPTIONS -- findings a human checked and recorded as correct")
        print(RULE)
        for r, (f, e) in shown_exc:
            print(f"  [{r.id}] {f.file}:{f.line}")
            print(f"      finding : {f.message[:150]}")
            print(f"      evidence: {e['evidence'][:150]}")
        print("  These are NOT passes. Each is one person's verified judgement, recorded in")
        print("  attacks/GATE-EXCEPTIONS.md with its evidence, and re-checked on every run.")
    stale = [e for r in results for e in getattr(r, "stale_exceptions", [])]
    if stale:
        print(RULE)
        print("STALE EXCEPTIONS -- recorded but no longer firing; delete or re-verify")
        for e in stale:
            print(f"  [{e['check']}] {e['file']}:{e['line']}")
    print("CHECKS THIS GATE DOES NOT PERFORM -- a green run is not a clearance")
    print(RULE)
    for i, item in enumerate(NOT_PERFORMED, 1):
        print(f"  {i:>2}. {_wrap(item, 94, '      ')}")
    print()
    return 1 if n_fail else 0


def _wrap(text: str, width: int, indent: str) -> str:
    import textwrap
    lines = textwrap.wrap(text, width)
    return ("\n" + indent).join(lines)


def print_list() -> None:
    print("CHECKS")
    for cid, _ in CHECKS:
        print(f"  {cid:<12} {CHECK_TITLES[cid]}")
    print("\nCONVENTIONS")
    for c in CONVENTIONS:
        print(f"  - {_wrap(c, 94, '    ')}")
    print("\nCHECKS THIS GATE DOES NOT PERFORM")
    for c in NOT_PERFORMED:
        print(f"  - {_wrap(c, 94, '    ')}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("workspace", nargs="?", help="paper workspace directory")
    ap.add_argument("--check", action="append", default=None,
                    help="run only this check (repeatable)")
    ap.add_argument("--list", action="store_true", help="list checks and blind spots")
    ap.add_argument("--json", default=None, help="write results as JSON")
    ap.add_argument("--quiet", action="store_true", help="omit stats lines")
    args = ap.parse_args()

    if args.list or not args.workspace:
        print_list()
        return 0

    root = Path(args.workspace).expanduser()
    if not root.is_dir():
        print(f"not a directory: {root}", file=sys.stderr)
        return 2
    ws = Workspace(root)
    only = set(args.check) if args.check else None
    if only:
        unknown = only - {c for c, _ in CHECKS}
        if unknown:
            print(f"unknown check(s): {', '.join(sorted(unknown))}", file=sys.stderr)
            return 2
    results = run(ws, only)
    code = report(ws, results, verbose=not args.quiet)
    if args.json:
        Path(args.json).write_text(json.dumps(
            {"workspace": str(ws.root), "checks": [r.as_dict() for r in results],
             "not_performed": NOT_PERFORMED, "conventions": CONVENTIONS},
            indent=2), encoding="utf-8")
    return code


if __name__ == "__main__":
    sys.exit(main())
