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
# The two v2 governance documents quote the withdrawn material on purpose, as
# the record of the withdrawal. They are counted separately, never as surviving
# instances needing removal.
GOVERNANCE = {"attacks/ATTACK-REGISTER-V2.md", "attacks/V2-RUN.md",
              "results/v2_results.json", "attacks/v2_withdrawal_sweep.json",
              "attacks/WITHDRAWN.txt"}
# macOS/iCloud sync duplicates ("name 2.md"). Not workspace content; they are
# stale byte copies of files already swept, and counting them double-counts.
DUP = re.compile(r" \d+\.[A-Za-z]+$")

TERMS = {
    "K1 overturned (name-level coverage)": [
        r"meets or exceeds the tally", r"191 dated and graded",
        r"complete[a-z]* census", r"exhaustive",
    ],
    "K3 weakened; D1 absence-of-evidence framing withdrawn": [
        r"0\.00139", r"regime-N honesty", r"is decisive",
        r"no cross-regime (incidence )?gradient",
    ],
    "K5 withdrawn (ES ordinal fact)": [
        r"lowest failure incidence", r"survives every harmonised cut",
        r"unambiguously lowest", r"0\.6 to 0\.8 per cent",  # withdrawn-claim fingerprints
        r"one ordinal fact",  # withdrawn-claim fingerprint, not an assertion
    ],
    "D3 imported UK-2 hazard ratios": [r"1\.665", r"1\.679"],
    "D4 least-favourable cut": [r"-0\.200", r"0\.765"],
    "D5 socialisation comparison": [r"10\.56", r"2\.12"],
    "D8 novelty superlative": [r"first harmonised", r"Nature Energy"],  # withdrawn-claim fingerprints
    "D10 byte-identical reproducibility": [r"byte-identical"],
}


def main() -> None:
    hits, gov = {}, {}
    for p in sorted(WS.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in EXTS:
            continue
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if DUP.search(p.name):
            continue
        try:
            txt = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        rel = str(p.relative_to(WS))
        sink = gov if rel in GOVERNANCE else hits
        for label, pats in TERMS.items():
            for pat in pats:
                for m in re.finditer(pat, txt, flags=re.I):
                    ln = txt[:m.start()].count("\n") + 1
                    sink.setdefault(label, []).append(
                        {"file": rel, "line": ln, "match": m.group(0)})
    by_file = {}
    for rows in hits.values():
        for r in rows:
            by_file[r["file"]] = by_file.get(r["file"], 0) + 1
    for label in TERMS:
        rows = hits.get(label, [])
        print(f"\n{label}: {len(rows)} surviving instance(s)")
        for r in rows[:40]:
            print(f"   {r['file']}:{r['line']}  {r['match']}")
    total = sum(len(v) for v in hits.values())
    # The machine record quotes withdrawn material on purpose (audit trail),
    # so it is written under attacks/, which the submission gate classifies
    # as audit. It was moved there from results/ on 2026-08-12.
    C.dump(C.ROOT / "attacks" / "v2_withdrawal_sweep.json",
           {"terms": {k: v for k, v in TERMS.items()},
            "hits": hits, "total": total,
            "by_file": dict(sorted(by_file.items(), key=lambda kv: -kv[1])),
            "in_v2_governance_documents_not_counted":
                {k: len(v) for k, v in gov.items()}})
    print("\nsurviving instances needing removal:", total)
    print("by file:", dict(sorted(by_file.items(), key=lambda kv: -kv[1])))


if __name__ == "__main__":
    main()
