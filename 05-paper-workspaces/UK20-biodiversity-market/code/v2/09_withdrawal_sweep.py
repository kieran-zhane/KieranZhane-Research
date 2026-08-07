"""UK-20 v2: repository-wide withdrawal sweep.

Protocol v2 standing rule: withdrawal is a repository-wide operation.  This
greps every file the register names for every distinctive string it lists, and
reports each surviving instance with its file and line.  It does not decide what
is withdrawn; it tells the ADJUDICATOR what would have to move if a string is.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_ladder as L  # noqa: E402

STRINGS = ["0.887", "0.8872", "0.906", "0.9062", "0.834", "0.8343",
           "14.2 per cent", "19.2 per cent", "9.3 per cent", "1.19", "1.1918",
           "254.32", "99.2 per cent", "99.18", "53 candidate", "kappa 0.55",
           "0.5451", "1,687", "158 gain sites", "0.838 to 0.931"]

TARGETS = ["SPEC.md", "STAGE0.md", "RESULTS.md",
           "manuscript/MANUSCRIPT.md", "manuscript/UK20.docx",
           "manuscript/response-to-reviewers.md"]
TARGET_DIRS = ["figures", "results"]


def text_of(p: Path):
    if p.suffix == ".docx":
        try:
            with zipfile.ZipFile(p) as z:
                xml = z.read("word/document.xml").decode("utf-8", "ignore")
            return re.sub(r"<[^>]+>", "", xml)
        except Exception:                                   # noqa: BLE001
            return ""
    if p.suffix in (".png", ".jpg", ".pdf", ".parquet", ".xlsx"):
        return ""
    try:
        return p.read_text(errors="ignore")
    except Exception:                                       # noqa: BLE001
        return ""


files = [L.ROOT / t for t in TARGETS]
for d in TARGET_DIRS:
    files += sorted((L.ROOT / d).glob("**/*"))
files = [f for f in files if f.is_file()]

counts = {s: 0 for s in STRINGS}
detail = {s: [] for s in STRINGS}
for f in files:
    txt = text_of(f)
    if not txt:
        continue
    lines = txt.splitlines() or [txt]
    for s in STRINGS:
        for i, ln in enumerate(lines, 1):
            n = ln.count(s)
            if n:
                counts[s] += n
                if len(detail[s]) < 6:
                    detail[s].append(f"{f.relative_to(L.ROOT)}:{i}")

print(f"withdrawal sweep over {len(files)} files")
print(f"{'string':>20}  {'hits':>5}  first locations")
for s in STRINGS:
    print(f"{s:>20}  {counts[s]:>5}  {', '.join(detail[s][:4])}")
print(f"\ntotal surviving instances: {sum(counts.values())}")

json.dump({"files_scanned": len(files), "counts": counts, "locations": detail},
          open(L.V2 / "_sweep.json", "w"), indent=1)
