#!/usr/bin/env python3
"""merge_results.py - assemble results/v2_results.json from the six attack runs
and run the repository-wide withdrawal sweep the register calls for."""
from __future__ import annotations

import json
import re

from v2common import RES, WS

ORDER = ["a1", "a2", "a3", "a4", "a5", "a6"]
NUMBERS = ["0.0255", "-0.024", "+0.115", "0.0318", "0.1596", "0.1235",
           "-0.1243", "0.0157", "0.0105"]


def sweep() -> dict:
    """Grep the whole workspace, including the .docx converted to text, for the
    distinctive numbers of every claim this run puts at risk."""
    hits = {}
    docx = WS / "manuscript" / "UK15.docx"
    txt = ""
    try:
        import zipfile
        with zipfile.ZipFile(docx) as z:
            xml = z.read("word/document.xml").decode("utf8", "ignore")
        txt = re.sub(r"<[^>]+>", " ", xml)
    except Exception as e:                                   # pragma: no cover
        txt = f"<docx unreadable: {e}>"
    targets = []
    for p in sorted(WS.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(WS).as_posix()
        if rel.startswith(("data/", "code/v2/")) or "/v2_" in "/" + rel:
            continue
        if p.suffix.lower() not in (".md", ".json", ".py", ".csv", ".log"):
            continue
        targets.append((rel, p.read_text("utf8", "ignore")))
    targets.append(("manuscript/UK15.docx (as text)", txt))
    for n in NUMBERS:
        hits[n] = {"files": sorted(r for r, t in targets if n in t),
                   "in_docx": bool(n in txt)}
    return hits


def main() -> None:
    out = {"paper": "UK-15", "protocol": "adversarial v2", "seed": 0,
           "bootstrap_B": 1000,
           "machinery_check": "v2 Poisson/bootstrap reproduce the paper's "
                              "published headline and all 7 standardised "
                              "indices to 4 dp (code/v2/v2_validate.py)",
           "attacks": {}}
    adm = 0
    for a in ORDER:
        p = RES / f"v2_{a}.json"
        if not p.exists():
            out["attacks"][a.upper()] = {"status": "NOT RUN"}
            continue
        d = json.loads(p.read_text())
        out["attacks"][a.upper()] = d
        if d.get("admissible"):
            adm += 1
    out["admissible_count"] = adm
    out["inadmissible"] = [a.upper() for a in ORDER
                           if not json.loads((RES / f"v2_{a}.json").read_text())
                           .get("admissible", False)]
    out["withdrawal_sweep"] = sweep()
    (RES / "v2_results.json").write_text(json.dumps(out, indent=2))
    print(f"wrote {RES / 'v2_results.json'}  admissible {adm}/6")
    for a in ORDER:
        d = out["attacks"][a.upper()]
        v = (d.get("real", {}) or {}).get("verdict", "-")
        print(f"  {a.upper()} admissible={d.get('admissible')} verdict={v}")


if __name__ == "__main__":
    main()
