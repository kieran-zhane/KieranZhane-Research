"""A10 against C10. Confound: chronology rows are inferred from population.

Registered condition: q = chronology rows failing any of the four documentary
checks; d = registers with contradictory event dates anywhere in the
workspace. OVERTURNED if q >= 3 or d >= 1; WEAKENED if q in {1,2} and d = 0;
SURVIVES if q = 0 and d = 0.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

MONTHS = {m: i + 1 for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july",
     "august", "september", "october", "november", "december"])}
ABBR = {m[:3]: i for m, i in MONTHS.items()}
NAME_RE = re.compile(r"\b([a-z]{3,9})\.?\s+((?:19|20)\d{2})\b", re.I)
ISO_RE = re.compile(r"\b((?:19|20)\d{2})-(0[1-9]|1[0-2])\b")
CMP_RE = re.compile(r"\b((?:19|20)\d{2})(0[1-9]|1[0-2])\b")
SWEEP_SUFFIX = (".md", ".py", ".json", ".csv")
EXCLUDE_DIRS = ("attacks", "code/v2")
EXCLUDE_FILES = ("v2_results.json", "v2_prep_freddie.json", "v2_prep_nl.json",
                 "v2_prep_epc.json", "v2_prep_dpe.json")


def month_tokens(line: str):
    out = set()
    for w, y in NAME_RE.findall(line):
        wl = w.lower()
        mi = MONTHS.get(wl) or ABBR.get(wl[:3]) if wl[:3] in ABBR or wl in MONTHS else None
        if mi:
            out.add(f"{int(y):04d}-{mi:02d}")
    for y, m in ISO_RE.findall(line):
        out.add(f"{y}-{m}")
    for y, m in CMP_RE.findall(line):
        out.add(f"{y}-{m}")
    return out


def parse_event_date(text: str):
    t = month_tokens(text)
    if len(t) == 1:
        return next(iter(t))
    if len(t) > 1:
        return sorted(t)[0]
    y = re.search(r"\b((?:19|20)\d{2})\b", text)
    return y.group(1) if y else None


def audit(rows, doc_texts, files):
    """The attack. rows: chronology rows. doc_texts: url -> stored text.
    files: list of (label, text) swept for contradictory dates."""
    q = 0
    row_fail = []
    for r in rows:
        fails = []
        if not r.get("source_url"):
            fails.append("no_source_url")
        quote = (r.get("quote") or "").strip()
        if not quote:
            fails.append("no_quote")
        if not r.get("document_date"):
            fails.append("no_document_date")
        if quote:
            doc = doc_texts.get(r.get("source_url", ""), "")
            norm = lambda s: re.sub(r"\s+", " ", s).strip().lower()
            if norm(quote) not in norm(doc):
                fails.append("quote_not_in_document")
        if fails:
            q += 1
            row_fail.append({"register": r["register"], "event": r["event_text"][:70],
                             "fails": fails})
    contra = {}
    for r in rows:
        keys = [k.lower() for k in r.get("fields") or []]
        cd = r.get("event_date")
        if not keys or not cd or len(cd) != 7:
            continue
        hits = []
        for label, text in files:
            for ln, line in enumerate(text.splitlines(), 1):
                low = line.lower()
                if not any(k in low for k in keys):
                    continue
                for tok in month_tokens(line):
                    if tok != cd:
                        hits.append({"file": label, "line": ln, "found": tok,
                                     "chronology": cd, "text": line.strip()[:120]})
        if hits:
            contra.setdefault(r["register"], []).extend(hits)
    d = len(contra)
    if q >= 3 or d >= 1:
        v = lib.OVERTURNED
    elif q >= 1:
        v = lib.WEAKENED
    else:
        v = lib.SURVIVES
    return v, {"q": q, "d": d, "row_failures": row_fail[:20],
               "n_rows": len(rows),
               "contradiction_registers": sorted(contra),
               "contradiction_examples": {k: v2[:6] for k, v2 in contra.items()}}


# ---------------------------------------------------------------- controls
def clean_fixture():
    rows, docs, files = [], {}, []
    for i in range(5):
        url = f"https://example.invalid/doc{i}"
        quote = f"Release note {i}: the field fld{i} is added with effect from March 20{15+i}."
        docs[url] = f"PREAMBLE\n{quote}\nTRAILER"
        rows.append({"register": f"reg{i}", "event_text": f"event {i} March 20{15+i}",
                     "event_date": f"20{15+i}-03", "source_url": url,
                     "quote": quote, "document_date": f"20{15+i}-03-01",
                     "fields": [f"fld{i}"]})
        files.append((f"file{i}.md", f"The field fld{i} arrived in March 20{15+i}.\n"))
    return rows, docs, files


ct_rows, ct_docs, ct_files = clean_fixture()
ct_v, ct_d = audit(ct_rows, ct_docs, ct_files)

cf_rows, cf_docs, cf_files = clean_fixture()
for r in cf_rows[:4]:
    r["quote"] = ""
cf_files[4] = ("file4.md", "The field fld4 arrived in November 2020.\n")
cf_v, cf_d = audit(cf_rows, cf_docs, cf_files)

# ---------------------------------------------------------------- real run
chron = json.loads((lib.RES / "schema_chronology.json").read_text())["chronology"]
rows = []
for reg, blk in chron.items():
    docs = blk.get("documentation", [])
    for ev in blk.get("events", []):
        url = ev.get("source_url") or (docs[0].get("url") if docs else "")
        quote = ev.get("quote") or next(
            (d.get("quote") for d in docs if d.get("quote")), "")
        ddate = ev.get("document_date") or next(
            (d.get("document_date") for d in docs if d.get("document_date")), "")
        rows.append({"register": reg, "event_text": ev.get("event", ""),
                     "event_date": parse_event_date(ev.get("event", "")),
                     "source_url": url, "quote": quote, "document_date": ddate,
                     "fields": ev.get("fields") or []})

files = []
for p in sorted(lib.WS.rglob("*")):
    if not p.is_file() or p.suffix.lower() not in SWEEP_SUFFIX:
        continue
    rel = str(p.relative_to(lib.WS))
    if any(rel.startswith(x) for x in EXCLUDE_DIRS) or p.name in EXCLUDE_FILES:
        continue
    try:
        files.append((rel, p.read_text(errors="replace")))
    except Exception:
        continue

real_v, real_d = audit(rows, {}, files)
real_d["rows_with_any_quote_field"] = sum(1 for r in rows if r["quote"])
real_d["files_swept"] = len(files)
real_d["event_dates_parsed"] = {r["register"] + "|" + r["event_text"][:40]: r["event_date"]
                                for r in rows}
lib.report("A10", "C10", cf_v, ct_v, real_d, real_v,
           {"control_false": cf_d, "control_true": ct_d,
            "sweep_exclusions": list(EXCLUDE_DIRS) + list(EXCLUDE_FILES)})
