"""UK-37: the repository-wide withdrawal sweep (measurement rebuild, round 4).

Protocol v2, second mechanical rule: "WITHDRAWAL IS A REPOSITORY-WIDE
OPERATION. When a claim is withdrawn, a script greps the entire workspace for
its distinctive numbers and phrases and reports every surviving instance."

Protocol v2, first mechanical rule, applied to this script: "CANDIDATE SETS
ARE DERIVED, NOT LISTED ... Hand-written candidate lists are the single most
frequent defect in this programme and are no longer admissible."

So NOTHING in the target list below is typed. Every target is READ:

  S1  results/measurement_final.json -> withdrawal_target_list.numbers
      and .phrases, the authoritative object's own operative list.
  S2  attacks/CERTIFICATION-REPAIR-ROUND.md, sections "Additions to the
      withdrawal target list" and "Untested or dropped" (round 4, governing).
  S3  attacks/CERTIFICATION-MEASUREMENT.md, section "Withdrawn claims"
      (round 3, superseded but its withdrawals stand; this is where the
      four-jurisdiction, United States and within-country framings are struck).
  S4  the round-1 and round-2 artefacts themselves, whose numbers are
      harvested from the JSON that computed them, so the register cannot
      drift from the thing it withdraws.

From S2 and S3 the script harvests, per bullet, (a) every single-quoted
string, and (b) every numeric literal with two or more decimal places or a
thousands separator. That numeric rule is what excludes claim identifiers
(C22, M4), years (2016), quarter labels and section numbers without a
hand-written stop list.

Collision control. Every harvested numeric token is checked against the
certified figures in the same object (certified_sentences_for_the_manuscript).
A token that is also a certified figure is NOT swept as a bare number: it is
recorded as a COLLISION, because the withdrawal is of a combination or an
attribution, not of the digits. 0.670966 is the worked case: withdrawn inside
M11's printed interval, certified as M23's bridge lower bound.

Substring control. Numeric matching is boundary aware. 661 inside 2.661 and
inside a DOI is not a hit; 246 is never swept bare, only as the withdrawn
strings the certification names. Every rejected raw occurrence is recorded
with its context and the reason it was rejected.

Surfaces. CURRENT, the surfaces of the paper being submitted, are where a
survival is REAL. SUPERSEDED are claim-bearing artefacts of framings that
were themselves withdrawn and were never regenerated. AUDIT is the record
that a claim was struck, and is expected to carry the strings. SOURCE is
published input data.

Output: results/withdrawal_sweep_measurement.json. Exit non-zero on any real
survival.
"""

import json
import re
import sys
import zipfile
from pathlib import Path

WS = Path(__file__).resolve().parent.parent
RESULTS = WS / "results"
ATTACKS = WS / "attacks"
FINAL = RESULTS / "measurement_final.json"
OUT = RESULTS / "withdrawal_sweep_measurement.json"

SELF = "code/13_withdrawal_sweep.py"
OUT_REL = "results/withdrawal_sweep_measurement.json"

# ----------------------------------------------------------------- surfaces
# Path rules, not content rules. A file is CURRENT if it is a surface of the
# paper now being submitted; the measurement rebuild's own artefacts.
CURRENT = {
    "RESULTS.md",
    "SPEC-MEASUREMENT.md",
    "manuscript/MANUSCRIPT.md",
    "manuscript/UK37.docx",
    "manuscript/sec1_intro.md",
    "manuscript/sec2_methods.md",
    "manuscript/sec3_results.md",
    "manuscript/sec4_discussion.md",
    "figures/visual_abstract_measurement.png",
    "figures/visual_abstract_measurement.pdf",
    "code/9v_visual_abstract_measurement.py",
    "references/MEASUREMENT-LIT.md",
    # rebuilt 2026-08-02 against the 32-reference measurement list, so it is a
    # surface of the submission rather than a record of the withdrawn one
    "references/VERIFICATION.md",
}
# Claim-bearing, but belonging to a framing that is itself withdrawn, and not
# regenerated. Reported in full and separately: these are not the submission,
# but they are assertions on disk that the withdrawal did not reach.
# 2026-08-02: the three claim-bearing artefacts of the withdrawn framing were
# moved under superseded/ with a README. Paths repointed, nothing else changed;
# without this they would fall through to AUDIT, which asserts that they are the
# record of a strike, and they are not. The target harvest is untouched.
SUPERSEDED = {
    "SPEC.md",
    "STAGE0.md",
    "superseded/README.md",
    "superseded/response-to-reviewers.md",
    "superseded/visual_abstract.png",
    "superseded/9v_visual_abstract.py",
    "references/verified.csv",
}

TEXT_SUFFIXES = {".md", ".py", ".txt", ".json", ".csv", ".log"}
BINARY_SUFFIXES = {".docx", ".xlsx", ".pdf", ".png"}
SKIP_PARTS = {"__pycache__", ".git"}


# ------------------------------------------------------------ target harvest
# A quote opens only where an apostrophe cannot be a possessive, and closes
# only where it is not followed by a letter. Without this, "C25's firing
# counts. Sweep targets: '9 of 45', '11 of 45'" pairs the possessive with the
# first real quote and harvests ", " as a target.
QUOTED = re.compile(r"(?<![A-Za-z0-9])'([^']{2,120}?)'(?![A-Za-z])")
# two or more decimals, or a thousands separator. Excludes C22/M4/2016/45.
NUMERIC = re.compile(r"(?<![\w.])(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+\.\d{2,})(?![\w])")
# Both certifications write their targets in a "Sweep target(s):" clause. Where
# one exists it is the operative clause, and it ends at the sentence boundary:
# C21 writes "Sweep targets 'a', 'b'. Control A's rho_full = 2.9767 may be
# retained", and 2.9767 is a permission, not a target.
SWEEPMARK = re.compile(r"sweep targets?\b[: ]", re.IGNORECASE)
SENT_END = re.compile(r"\.\s+(?=[A-Z])")
STOPWORDS = {
    "the", "and", "that", "with", "from", "into", "than", "then", "this",
    "those", "these", "which", "where", "what", "when", "over", "under",
    "about", "after", "before", "other", "their", "there", "would", "could",
    "shall", "must", "may", "any", "every", "each", "some", "more", "most",
    "only", "also", "been", "being", "have", "has", "had", "was", "were",
    "are", "its", "it", "of", "in", "to", "on", "as", "at", "by", "or",
    "for", "a", "an", "is", "not", "no",
}


def md_section(path, heading_startswith):
    """Return the bullet lines of the first '## ' section whose heading starts
    with the given text. Sections are delimited by the next '## '."""
    if not path.exists():
        return []
    lines = path.read_text(errors="replace").splitlines()
    out, inside = [], False
    for ln in lines:
        if ln.startswith("## "):
            if inside:
                break
            inside = ln[3:].strip().lower().startswith(
                heading_startswith.lower())
            continue
        if inside and ln.strip():
            out.append(ln.rstrip())
    return out


def operative_clause(body):
    """The part of a withdrawal bullet that names its targets."""
    m = SWEEPMARK.search(body)
    if not m:
        return body, "whole bullet, no sweep-target clause"
    tail = body[m.end():]
    e = SENT_END.search(tail)
    return (tail[:e.start()] if e else tail), "sweep-target clause"


def harvest_markdown(path, heading, source_tag):
    """Quoted strings and distinctive numerals from a withdrawn section."""
    phrases, numbers = [], []
    for ln in md_section(path, heading):
        body = ln.lstrip("- ").strip()
        clause, how = operative_clause(body)
        for q in QUOTED.findall(clause):
            q = q.strip()
            if len(q) >= 2 and re.search(r"[A-Za-z0-9]", q):
                phrases.append({"string": q, "source": source_tag,
                                "clause": how, "context": body[:200]})
        # numerals are read outside quoted spans, so a threshold quoted inside
        # a phrase target is not also swept as a bare number
        unquoted = QUOTED.sub(" ", clause)
        for n in NUMERIC.findall(unquoted):
            numbers.append({"string": n, "source": source_tag,
                            "clause": how, "context": body[:200]})
    return phrases, numbers


def certified_text(final):
    """The certified sentences as one blob, plus every numeric literal in it.
    Used only to DEMOTE collisions, never to add a target."""
    blob = json.dumps(final.get("certified_sentences_for_the_manuscript", []))
    return blob, set(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", blob))


def legacy_artefact_numbers():
    """Round-1 and round-2 numbers, harvested from the JSON that computed
    them rather than typed. Kept from the previous sweep, which is itself a
    derived-not-listed mechanism: the JSON paths name where the withdrawn
    claim lives, the values come off disk."""
    paths = [
        ("perimeter_panel.json",
         [("part1_perimeter_crossing", "*", "*", "ew_over_ie"),
          ("part4_year_panel", "*", "#", "ew_over_ie"),
          ("part5_least_favourable", "all_candidates", "*")]),
        ("headline.json",
         [("named_gap_ew_over_ie", "*", "ew_over_ie_ratio")]),
        ("attack.json",
         [("attack1_severity_matching", "cells", "*", "*", "ew_over_ie")]),
        ("attack_composition_bound.json",
         [("*", "*", "*", "theta"), ("*", "*", "*", "theta_observed")]),
        ("support.json",
         [("s1_funnel_stage_matrix", "*", "ireland", "per_1000_gt90", "*")]),
    ]

    def walk(node, path):
        if not path:
            yield node
            return
        head, rest = path[0], path[1:]
        if head == "#":
            if isinstance(node, list):
                for v in node:
                    yield from walk(v, rest)
            return
        if not isinstance(node, dict):
            return
        if head == "*":
            for v in node.values():
                yield from walk(v, rest)
        elif head in node:
            yield from walk(node[head], rest)

    vals = set()
    for artefact, ps in paths:
        p = RESULTS / artefact
        if not p.exists():
            continue
        doc = json.loads(p.read_text())
        for path in ps:
            for v in walk(doc, list(path)):
                cand = [v] if isinstance(v, (int, float)) else (
                    list(v.values()) if isinstance(v, dict) else [])
                for x in cand:
                    if isinstance(x, (int, float)) and 2.0 <= abs(x) < 1e5:
                        vals.add(round(float(x), 2))
    out = []
    for v in sorted(vals):
        out.append({"string": f"{v:.2f}", "source": "S4 round-1/2 artefact",
                    "context": "harvested from results/*.json"})
    return out


def build_targets():
    final = json.loads(FINAL.read_text())
    wtl = final["withdrawal_target_list"]

    num_targets, phrase_targets, directives = [], [], []

    # S1 numbers, verbatim from the operative list.
    for row in wtl["numbers"]:
        s = row["string"].strip()
        rec = {"string": s, "source": "S1 measurement_final.withdrawal_"
               "target_list.numbers", "why": row.get("why", ""),
               "exception": row.get("exception")}
        if "," in s and re.search(r"\d,\s+\d", s):
            # a PAIR written as "a, b": the pair is the target, and the
            # components are handled by their own rows or by collision.
            rec["kind"] = "pair"
            rec["components"] = [c.strip() for c in s.split(",")]
        num_targets.append(rec)

    # S1 phrases. Mechanical form rules, applied to the text, not to meaning.
    for ph in wtl["phrases"]:
        p = ph.strip()
        rule = None
        if p.lower().startswith("any "):
            rule = "opens with 'any': a directive over a class of sentences, "
            "not a literal string"
        elif ", applied to" in p.lower():
            rule = "'X, applied to Y' names a use of a phrase, not a string"
        if rule:
            directives.append({"string": p, "source": "S1 ...phrases",
                               "why_not_literal": rule})
            continue
        lit = p
        if lit.lower().endswith(", the bare name"):
            head = lit[: -len(", the bare name")].strip()
            phrase_targets.append({
                "string": head, "source": "S1 ...phrases",
                "regex": r"(?<![\w])" + re.escape(head) + r"(?![\w])",
                "transform": "'X, the bare name' sweeps X not followed by a "
                             "name character, so H_screen_at_phi_screen is "
                             "not a hit"})
            continue
        lit = re.sub(r"\s*\(unqualified\)\s*$", "", lit).strip()
        phrase_targets.append({"string": lit, "source": "S1 ...phrases",
                               "transform": None if lit == p
                               else "trailing '(unqualified)' stripped"})

    # S2 round-4 governing certification.
    for heading, tag in [
            ("Additions to the withdrawal target list", "S2 repair-round "
             "additions"),
            ("Untested or dropped", "S2 repair-round untested/dropped")]:
        ph, nu = harvest_markdown(
            ATTACKS / "CERTIFICATION-REPAIR-ROUND.md", heading, tag)
        phrase_targets += ph
        num_targets += nu

    # S3 round-3 certification, where the earlier framings were struck.
    ph, nu = harvest_markdown(
        ATTACKS / "CERTIFICATION-MEASUREMENT.md", "Withdrawn claims",
        "S3 round-3 withdrawn claims")
    phrase_targets += ph
    num_targets += nu

    # S4 the round-1/2 artefacts.
    num_targets += legacy_artefact_numbers()

    # de-duplicate, first source wins, all sources recorded
    def dedup(rows):
        seen = {}
        for r in rows:
            k = r["string"].strip().lower()
            if not k:
                continue
            if k in seen:
                seen[k].setdefault("also_from", []).append(r["source"])
            else:
                seen[k] = dict(r)
        return list(seen.values())

    num_targets = dedup(num_targets)
    phrase_targets = dedup(phrase_targets)

    # ---- severity. HARD flips the verdict. CONDITIONAL is reported for
    # reading, because the certification withdraws a use, an attribution or a
    # combination and not the string. SOFT is too generic to carry a verdict.
    cert_blob, cert_nums = certified_text(final)
    collisions = []
    for r in num_targets:
        s = r["string"]
        if r.get("kind") == "pair":
            r["severity"] = "hard"
        elif r.get("exception"):
            r["severity"] = "conditional"
            r["conditional_because"] = "the operative list attaches an " \
                "exception to this number"
        elif s in cert_nums:
            r["severity"] = "conditional"
            r["conditional_because"] = ("also a certified figure in "
                                        "certified_sentences_for_the_"
                                        "manuscript; what is withdrawn is a "
                                        "combination or an attribution, not "
                                        "the digits")
            collisions.append(s)
        elif re.fullmatch(r"0\.\d{2}", s):
            # 0.04 identifies the withdrawn crosswalk cell (0.04, 20) and also
            # the square of the paper's own 0.20 width threshold. Two
            # significant digits below one cannot separate them.
            r["severity"] = "conditional"
            r["conditional_because"] = ("two significant digits below one; "
                                        "too little information to identify "
                                        "a claim on its own")
        else:
            r["severity"] = "hard"

    for r in phrase_targets:
        s = r["string"]
        if len(s) < 9 and " " not in s and not re.search(r"[\d_]", s):
            r["severity"] = "soft"
            r["conditional_because"] = ("one short common word; every "
                                        "occurrence is printed but it cannot "
                                        "flip the verdict on its own")
        elif re.search(r"(?<![\w])" + re.escape(s) + r"(?![\w])", cert_blob,
                       re.IGNORECASE):
            r["severity"] = "conditional"
            r["conditional_because"] = ("appears inside a certified sentence; "
                                        "the certification withdraws a use of "
                                        "this phrase, not the phrase")
            collisions.append(s)
        else:
            r["severity"] = "hard"

    return {"final": final, "numbers": num_targets,
            "phrases": phrase_targets, "collisions": sorted(set(collisions)),
            "directives": directives}


# ------------------------------------------------------------------ matching
DOI = re.compile(r"10\.\d{4,9}/\S+")


def numeric_hits(text, idx, tok):
    """Boundary-aware matches for a numeric token, plus what was rejected.
    `text` is the whitespace-normalised form, `idx` maps back to the file."""
    esc = r"\s+".join(re.escape(w) for w in tok.split())
    hits, rejects = [], []
    dois = [(m.start(), m.end()) for m in DOI.finditer(text)]
    for m in re.finditer(esc, text):
        a, b = m.start(), m.end()
        prev = text[a - 1] if a else ""
        nxt = text[b] if b < len(text) else ""
        nxt2 = text[b + 1] if b + 1 < len(text) else ""
        ctx = text[max(0, a - 34):b + 34].strip()
        if any(s <= a < e for s, e in dois):
            rejects.append((ctx, "inside a DOI"))
        elif prev.isdigit():
            rejects.append((ctx, "digit immediately before: part of a "
                                 "longer number"))
        elif prev in ".,":
            rejects.append((ctx, f"'{prev}' immediately before: a decimal or "
                                 f"thousands position, e.g. 2.{tok}"))
        elif prev == "/":
            rejects.append((ctx, "'/' immediately before: a path, a date or "
                                 "a DOI suffix"))
        elif nxt.isdigit():
            rejects.append((ctx, "digit immediately after: part of a longer "
                                 "number"))
        elif nxt in ".,/" and nxt2.isdigit():
            rejects.append((ctx, f"'{nxt}' then a digit after: part of a "
                                 f"longer number"))
        else:
            hits.append((idx[a], ctx, m.group(0)))
    return hits, rejects


def normalise(text):
    """Collapse whitespace runs to one space, and return the map from each
    normalised offset back to the original one. Every markdown file here is
    hard wrapped, so 'fires in 9 of\n45 candidate quarters' would otherwise
    hide '9 of 45' from a literal search. This is the difference between a
    sweep and the appearance of one."""
    buf, idx, ws = [], [], False
    for i, ch in enumerate(text):
        if ch.isspace():
            if not ws:
                buf.append(" ")
                idx.append(i)
                ws = True
        else:
            buf.append(ch)
            idx.append(i)
            ws = False
    return "".join(buf), idx


def phrase_hits(norm, idx, tok, regex=None):
    """Returns (original_offset, context, matched_text) per hit."""
    if regex:
        pat = re.compile(regex, re.IGNORECASE)
    else:
        lead = r"(?<![\w])" if tok[:1].isalnum() or tok[:1] == "_" else ""
        tail = r"(?![\w])" if tok[-1:].isalnum() or tok[-1:] == "_" else ""
        # a hard-wrap inside the phrase is already a single space in `norm`
        body = r"\s+".join(re.escape(w) for w in tok.split())
        pat = re.compile(lead + body + tail, re.IGNORECASE)
    out = []
    for m in pat.finditer(norm):
        out.append((idx[m.start()],
                    norm[max(0, m.start() - 34):m.end() + 34].strip(),
                    m.group(0)))
    return out


def line_of(text, offsets):
    starts = [0]
    for i, ch in enumerate(text):
        if ch == "\n":
            starts.append(i + 1)
    out = []
    for off in offsets:
        lo, hi = 0, len(starts) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if starts[mid] <= off:
                lo = mid
            else:
                hi = mid - 1
        out.append(lo + 1)
    return out


# ------------------------------------------------------------- text readers
def read_any(p):
    """(text, unit) where unit names what a 'line' is for this file type."""
    suf = p.suffix.lower()
    if suf in TEXT_SUFFIXES:
        try:
            return p.read_text(errors="replace"), "line"
        except OSError:
            return "", "line"
    if suf == ".docx":
        try:
            with zipfile.ZipFile(p) as z:
                xml = z.read("word/document.xml").decode("utf-8", "replace")
            xml = xml.replace("</w:p>", "\n").replace("</w:tr>", "\n")
            return re.sub(r"<[^>]+>", "", xml), "paragraph"
        except (OSError, KeyError, zipfile.BadZipFile):
            return "", "paragraph"
    if suf == ".xlsx":
        try:
            import openpyxl
            wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
            rows = []
            for ws in wb.worksheets:
                rows.append(f"### sheet {ws.title}")
                for r in ws.iter_rows(values_only=True):
                    rows.append("\t".join("" if c is None else str(c)
                                          for c in r))
            wb.close()
            return "\n".join(rows), "sheet row"
        except Exception:
            return "", "sheet row"
    if suf == ".pdf":
        try:
            import fitz
            with fitz.open(p) as doc:
                return "\n".join(pg.get_text() for pg in doc), "text line"
        except Exception:
            return "", "text line"
    return "", "line"


LOCAL_REGISTER = re.compile(
    r"drop|withdraw|not survive|sweep target|struck|superseded", re.I)


def register_spans(text):
    """Line ranges of a markdown file's OWN withdrawal register. A withdrawn
    number inside the section that records its withdrawal is the record, not a
    survival, and is labelled rather than counted against the file."""
    spans, lines = [], text.splitlines()
    open_at = None
    for i, ln in enumerate(lines, 1):
        m = re.match(r"^(#{1,3})\s+(.*)$", ln)
        if not m:
            continue
        head = m.group(2)
        if open_at is not None and len(m.group(1)) <= open_lvl:
            spans.append((open_at, i - 1))
            open_at = None
        if LOCAL_REGISTER.search(head):
            open_at, open_lvl = i, len(m.group(1))
    if open_at is not None:
        spans.append((open_at, len(lines)))
    return spans


def in_register(spans, line):
    return any(a <= line <= b for a, b in spans)


def identifier_like(tok):
    return bool(re.search(r"[A-Za-z]_[A-Za-z]", tok)) or (
        tok.isupper() and len(tok) > 3)


def classify(rel):
    if rel in CURRENT:
        return "CURRENT"
    if rel in SUPERSEDED:
        return "SUPERSEDED"
    if rel.startswith("data/"):
        return "SOURCE"
    return "AUDIT"


# ---------------------------------------------------------------------- main
def main():
    T = build_targets()
    numbers = T["numbers"]
    phrases = T["phrases"]
    wtl = T["final"]["withdrawal_target_list"]

    def n_sev(rows, s):
        return sum(1 for r in rows if r["severity"] == s)

    print("=" * 78)
    print("TARGET LIST, DERIVED. Nothing below is typed into this script.")
    print("=" * 78)
    print(f"  S1 measurement_final.json withdrawal_target_list: "
          f"{len(wtl['numbers'])} numbers, {len(wtl['phrases'])} phrases")
    print(f"  after harvest and de-duplication: {len(numbers)} numeric "
          f"tokens ({n_sev(numbers,'hard')} hard, "
          f"{n_sev(numbers,'conditional')} conditional), {len(phrases)} "
          f"phrases ({n_sev(phrases,'hard')} hard, "
          f"{n_sev(phrases,'conditional')} conditional, "
          f"{n_sev(phrases,'soft')} soft), {len(T['directives'])} non-literal "
          f"directives")
    print(f"  demoted to conditional by collision with a certified sentence: "
          f"{T['collisions']}")

    files = []
    for p in sorted(WS.rglob("*")):
        if not p.is_file():
            continue
        if any(part in SKIP_PARTS for part in p.parts):
            continue
        if p.name == ".DS_Store":
            continue
        suf = p.suffix.lower()
        if suf not in TEXT_SUFFIXES and suf not in BINARY_SUFFIXES:
            continue
        files.append(p)

    findings = {"CURRENT": {}, "SUPERSEDED": {}, "AUDIT": {}, "SOURCE": {}}
    unreadable, excluded_log, counted = [], {}, 0

    for p in files:
        rel = str(p.relative_to(WS))
        if rel in (SELF, OUT_REL):
            continue
        text, unit = read_any(p)
        if not text.strip():
            unreadable.append({"file": rel, "why": "no extractable text "
                               "layer" if p.suffix.lower() in BINARY_SUFFIXES
                               else "empty"})
            continue
        counted += 1
        bucket = classify(rel)
        detail = bucket in ("CURRENT", "SUPERSEDED")
        norm, idx = normalise(text)
        spans = register_spans(text) if p.suffix.lower() == ".md" else []
        rows = []

        def add(r, hs, kind):
            lines = line_of(text, [o for o, _, _ in hs])
            sev = r["severity"]
            note = r.get("conditional_because")
            # a symbol matched only in another case is a code reference, not
            # the withdrawn name: h_screen() is not the statistic H_screen
            if (sev == "hard" and identifier_like(r["string"])
                    and all(m != r["string"] for _, _, m in hs)):
                sev, note = "conditional", ("matched only in a different "
                                            "case, so it is a code symbol "
                                            "rather than the withdrawn name")
            reg = [ln for ln in lines if in_register(spans, ln)]
            if reg and len(reg) == len(lines) and sev == "hard":
                sev, note = "conditional", ("every occurrence falls inside "
                                            "this file's own withdrawal "
                                            "register section")
            rows.append({"token": r["string"], "kind": kind, "severity": sev,
                         "source": r["source"],
                         "why": r.get("why") or r.get("context", "")[:150],
                         "exception": r.get("exception"),
                         "conditional_because": note,
                         "n": len(hs), "lines": lines[:40],
                         "lines_in_local_register": reg[:40],
                         "contexts": [c for _, c, _ in hs[:4]]
                         if detail else []})

        for r in numbers:
            if r.get("kind") == "pair":
                comps = r["components"]
                pat = re.escape(comps[0]) + r"[,;]?\s*" + re.escape(comps[1])
                hs = [(idx[m.start()],
                       norm[max(0, m.start() - 34):m.end() + 34].strip(),
                       m.group(0)) for m in re.finditer(pat, norm)]
                rj = []
            else:
                hs, rj = numeric_hits(norm, idx, r["string"])
            if rj and detail:
                excluded_log.setdefault(r["string"], [])
                for ctx, why in rj[:3]:
                    if len(excluded_log[r["string"]]) < 6:
                        excluded_log[r["string"]].append(
                            {"file": rel, "context": ctx, "why": why})
            if hs:
                add(r, hs, "number")
        for r in phrases:
            hs = phrase_hits(norm, idx, r["string"], r.get("regex"))
            if hs:
                add(r, hs, "phrase")
        if rows:
            order = {"hard": 0, "conditional": 1, "soft": 2}
            rows.sort(key=lambda x: (order[x["severity"]], -x["n"]))
            findings[bucket][rel] = {
                "unit": unit, "n_tokens": len(rows),
                "n_instances": sum(x["n"] for x in rows),
                "n_hard": sum(1 for x in rows if x["severity"] == "hard"),
                "local_register_spans": spans,
                "hits": rows if detail else rows[:25]}

    # directive proximity: mechanical co-occurrence, for reading not verdict
    prox = {}
    for d in T["directives"]:
        keys = [w for w in re.findall(r"[a-z][a-z\-']{4,}", d["string"].lower())
                if w not in STOPWORDS]
        if len(keys) < 2:
            continue
        for rel in list(findings["CURRENT"]) + list(CURRENT):
            p = WS / rel
            if not p.exists():
                continue
            text, _ = read_any(p)
            if not text.strip():
                continue
            for i, ln in enumerate(text.splitlines(), 1):
                low = ln.lower()
                hit = sum(1 for k in keys if k in low)
                if hit >= max(2, int(0.75 * len(keys))):
                    prox.setdefault(d["string"], []).append(
                        {"file": rel, "line": i, "matched": hit,
                         "of": len(keys), "text": ln.strip()[:220]})

    real = {k: v for k, v in findings["CURRENT"].items() if v["n_hard"]}
    conditional = {k: [h for h in v["hits"] if h["severity"] == "conditional"]
                   for k, v in findings["CURRENT"].items()
                   if any(h["severity"] == "conditional" for h in v["hits"])}
    clean = not real

    print("\n" + "=" * 78)
    print("SWEEP")
    print("=" * 78)
    for bucket in ["CURRENT", "SUPERSEDED", "AUDIT", "SOURCE"]:
        f = findings[bucket]
        tot = sum(v["n_instances"] for v in f.values())
        print(f"\n[{bucket}] {len(f)} files, {tot} instances")
        for rel, v in sorted(f.items()):
            print(f"  {rel}  ({v['n_instances']} instances of "
                  f"{v['n_tokens']} tokens, {v['n_hard']} HARD)")
            if bucket in ("CURRENT", "SUPERSEDED"):
                for h in v["hits"][:70]:
                    print(f"      {h['severity']:11s} {h['kind']:7s} "
                          f"{h['token'][:52]!r} x{h['n']} at {v['unit']}s "
                          f"{h['lines'][:12]}")
    print(f"\nUNREADABLE (no text layer): "
          f"{[u['file'] for u in unreadable]}")
    print(f"\nREAL SURVIVALS (hard, CURRENT): {sorted(real)} -> "
          f"clean = {clean}")
    print(f"CONDITIONAL, needs reading: {sorted(conditional)}")

    out = {
        "script": "code/13_withdrawal_sweep.py",
        "protocol": "adversarial protocol v2, second mechanical rule",
        "target_sources": {
            "S1": "results/measurement_final.json withdrawal_target_list "
                  "(numbers and phrases, verbatim)",
            "S2": "attacks/CERTIFICATION-REPAIR-ROUND.md sections 'Additions "
                  "to the withdrawal target list' and 'Untested or dropped'",
            "S3": "attacks/CERTIFICATION-MEASUREMENT.md section 'Withdrawn "
                  "claims'",
            "S4": "round-1/2 numbers harvested from results/*.json",
            "rule": "quoted strings and numerals with two or more decimals or "
                    "a thousands separator; no target typed into the script",
        },
        "severity_rule": {
            "hard": "flips the verdict if it survives on a CURRENT surface",
            "conditional": "the certification withdraws a use, an attribution "
                           "or a combination and not the string, or attaches "
                           "an exception; reported with context for reading",
            "soft": "one short common word; printed, never decisive",
        },
        "targets": {"numbers": numbers, "phrases": phrases,
                    "directives_not_literally_sweepable": T["directives"],
                    "collisions_demoted_to_conditional": T["collisions"]},
        "surface_rules": {"CURRENT": sorted(CURRENT),
                          "SUPERSEDED": sorted(SUPERSEDED),
                          "AUDIT": "attacks/, results/, code/ pipeline",
                          "SOURCE": "data/"},
        "n_files_scanned": counted,
        "n_files_found": len(files),
        "unreadable": unreadable,
        "findings": findings,
        "boundary_exclusions": excluded_log,
        "directive_proximity_flags": prox,
        "real_survivals": sorted(real),
        "real_survival_detail": {
            rel: [{"token": h["token"], "lines": h["lines"], "why": h["why"],
                   "contexts": h["contexts"]}
                  for h in v["hits"] if h["severity"] == "hard"]
            for rel, v in sorted(real.items())},
        "conditional_needs_reading": conditional,
        "legitimate_by_rule": {
            "AUDIT": "attacks/ registers, run reports and certifications, "
                     "results/ objects and the pipeline that computed the "
                     "withdrawn claims: these ARE the record of the strike",
            "SOURCE": "data/, the publishers' own files",
            "local_register_sections": "a withdrawn number inside the "
                                       "section of its own file that records "
                                       "the withdrawal, demoted per file",
        },
        "figures_note": "the two PNGs carry no text layer. The current one is "
                        "generated by code/9v_visual_abstract_measurement.py "
                        "and has a PDF twin from the same call, both swept; "
                        "figures/visual_abstract.png is the round-1 figure "
                        "and its generator code/9v_visual_abstract.py is "
                        "swept in its place",
        "clean": clean,
    }
    OUT.write_text(json.dumps(out, indent=1))
    print(f"written: {OUT}")
    return 0 if clean else 1


if __name__ == "__main__":
    sys.exit(main())
