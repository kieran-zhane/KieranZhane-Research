"""Repository-wide withdrawal sweep (register Part 4, rule 4).

On any withdrawal, grep the entire workspace for the withdrawn claim's
distinctive numbers and phrases and report every surviving instance.
"""
from __future__ import annotations

import json
import re

import common as C

WS = C.ROOT
SKIP_DIRS = {".git", "__pycache__", ".venv", "v2"}
EXTS = {".md", ".py", ".json", ".txt", ".tex", ".csv"}

TERMS = {
    "K1 overturned (name-level coverage)": [
        r"meets or exceeds the tally", r"191 dated and graded",
        r"complete[a-z]* census", r"exhaustive",
    ],
    "K3 untestable (attack A3 deleted)": [
        r"0\.00139", r"regime-N honesty", r"is decisive",
        r"no cross-regime (incidence )?gradient",
    ],
    "K5 withdrawn (ES ordinal fact)": [
        r"lowest failure incidence", r"survives every harmonised cut",
        r"unambiguously lowest", r"0\.6 to 0\.8 per cent",
        r"one ordinal fact",
    ],
    "D3 imported UK-2 hazard ratios": [r"1\.665", r"1\.679"],
    "D4 least-favourable cut": [r"-0\.200", r"0\.765"],
    "D5 socialisation comparison": [r"10\.56", r"2\.12"],
    "D8 novelty superlative": [r"first harmonised", r"Nature Energy"],
    "D10 byte-identical reproducibility": [r"byte-identical"],
}


def main() -> None:
    hits = {}
    for p in sorted(WS.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in EXTS:
            continue
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        try:
            txt = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for label, pats in TERMS.items():
            for pat in pats:
                for m in re.finditer(pat, txt, flags=re.I):
                    ln = txt[:m.start()].count("\n") + 1
                    hits.setdefault(label, []).append(
                        {"file": str(p.relative_to(WS)), "line": ln,
                         "match": m.group(0)})
    for label in TERMS:
        rows = hits.get(label, [])
        print(f"\n{label}: {len(rows)} surviving instance(s)")
        for r in rows[:40]:
            print(f"   {r['file']}:{r['line']}  {r['match']}")
    C.dump(C.RESULTS / "v2_withdrawal_sweep.json",
           {"terms": {k: v for k, v in TERMS.items()},
            "hits": hits,
            "total": sum(len(v) for v in hits.values())})
    print("\ntotal surviving instances:", sum(len(v) for v in hits.values()))


if __name__ == "__main__":
    main()
