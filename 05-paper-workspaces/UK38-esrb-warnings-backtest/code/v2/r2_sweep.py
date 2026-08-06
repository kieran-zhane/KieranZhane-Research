"""Repository-wide withdrawal sweep, protocol v2 section 3.

For every claim the register drops, grep the whole workspace for its distinctive
numbers and phrases and report every surviving instance with file and line.
"""

import json
import os
import re

from r2common import BASE, write_part

TARGETS = {
    "MDE_as_informativeness": r"MDE|2\.802|2\.8016|minimum detectable",
    "MDE_0_58_vs_1_12": r"0\.58 pp|0\.58pp|1\.12 pp|1\.117|realised (?:cross-country )?spread",
    "firstness": r"\bfirst(?:-| )(?:paper|study|confrontation|backtest)|defensible as first|\bthe first\b",
    "finding6_binary": r"Finding 6|Fisher p|0\.46 and 0\.34|any-rise",
    "finding7_prophecy": r"Finding 7|self-defeating|prophecy|borrower-based measure in force",
    "finding4_intensity": r"Finding 4|0\.544|warning-intensity|intensity gradient",
    "flagged_not_claimed": r"flagged, not claimed|unstable across cuts",
    "berger_transfer": r"Berger|Davies and Flannery|official assessments add",
    "rose_spiegel_frankel": r"Rose and Spiegel|Frankel and Saravelos",
    "practice_implications": r"6\.7|implications for macroprudential practice",
    "dsr_and_mir_horse_race_rows": r"BIS household DSR|debt service ratio row",
    "appendixB_strata": r"[Ss]tarting-level strat|Appendix B",
}
# Prose documents only. The attack register and this run log legitimately record
# the drops, so they are excluded; data files and code carry no claims.
SKIP_DIRS = {".git", "__pycache__", ".venv", "v2_parts", "data", "code",
             "figures", "references"}
EXTS = {".md"}
SKIP_FILES = re.compile(r"^attacks/(ATTACK-REGISTER|V2-RUN)")


if __name__ == "__main__":
    hits = {k: [] for k in TARGETS}
    for root, dirs, files in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fn in files:
            if os.path.splitext(fn)[1] not in EXTS:
                continue
            path = os.path.join(root, fn)
            rel = os.path.relpath(path, BASE)
            if SKIP_FILES.match(rel.replace(os.sep, "/")):
                continue
            try:
                lines = open(path, encoding="utf-8",
                             errors="replace").read().splitlines()
            except OSError:
                continue
            for k, pat in TARGETS.items():
                rx = re.compile(pat)
                for i, ln in enumerate(lines, 1):
                    if rx.search(ln):
                        hits[k].append({"file": rel, "line": i,
                                        "text": ln.strip()[:160]})
    summary = {}
    for k, v in hits.items():
        byfile = {}
        for h in v:
            byfile[h["file"]] = byfile.get(h["file"], 0) + 1
        summary[k] = {"total": len(v), "by_file": byfile}
        print(f"{k}: {len(v)} surviving instances")
        for f, n in sorted(byfile.items(), key=lambda x: -x[1]):
            print(f"    {n:>4}  {f}")
    write_part("r2_sweep", {"summary": summary, "hits": hits})
