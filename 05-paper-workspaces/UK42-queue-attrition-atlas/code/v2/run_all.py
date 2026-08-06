"""UK-42 protocol v2: merge the five attack runs and execute the Part 4
withdrawal sweep for every claim that fell.

Writes results/v2_results.json. Attacks whose positive controls did not both
return the required verdict are marked INADMISSIBLE and their computed result
is moved out of the reporting slot.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2_lib import HERE, RES, V2, jdump  # noqa: E402

SWEEP_NUMBERS_C3 = ["3.31", "3.51", "8.20", "2.35", "1.66", "1.18", "0.56",
                    "0.98", "3.36"]
SWEEP_PHRASES_C3 = ["least favourable", "least-favourable", "not identified",
                    "overturn", "design gap"]
SWEEP_C1 = ["71.6", "0.716", "90.6", "0.906", "21.1", "0.211", "never committed",
            "never-committed", "pre-commitment", "precommitment"]
SKIP_DIRS = {".git", "__pycache__", ".venv"}
SKIP_FILES = {"ATTACK-REGISTER-V2.md", "V2-RUN.md", "v2_results.json"}


def sweep(terms, label):
    hits = {}
    for p in sorted(HERE.rglob("*")):
        if not p.is_file():
            continue
        if any(d in SKIP_DIRS for d in p.parts):
            continue
        if p.name in SKIP_FILES or p.suffix in {".parquet", ".xlsx", ".pdf",
                                                ".pyc", ".png", ".docx"}:
            continue
        if str(p).startswith(str(V2)) or "/code/v2/" in str(p):
            continue
        try:
            txt = p.read_text(errors="ignore")
        except OSError:
            continue
        low = txt.lower()
        found = {}
        for t in terms:
            n = len(re.findall(re.escape(t.lower()), low))
            if n:
                found[t] = n
        if found:
            hits[str(p.relative_to(HERE))] = found
    return {"label": label, "terms": terms, "files_with_hits": len(hits),
            "hits": hits}


if __name__ == "__main__":
    merged = {"paper": "UK-42", "protocol": "adversarial v2", "seed": 0,
              "register": "attacks/ATTACK-REGISTER-V2.md", "attacks": {}}
    for name in ["a1", "a2", "a3", "a4", "a5"]:
        d = json.loads((V2 / f"{name}.json").read_text())
        if not d.get("admissible", False) and "real" in d:
            d["real_withheld_inadmissible"] = d.pop("real")
        merged["attacks"][d["attack"]] = d
        print(f"{d['attack']} claim={d['claim']} admissible={d['admissible']} "
              f"reported={d['reported_verdict']}")

    fell = [a for a, d in merged["attacks"].items()
            if d["reported_verdict"] == "OVERTURNED"]
    merged["claims_overturned"] = fell
    merged["withdrawal_sweep"] = {}
    if "A3" in fell:
        merged["withdrawal_sweep"]["C3"] = sweep(
            SWEEP_NUMBERS_C3 + SWEEP_PHRASES_C3, "C3 withdrawn, register Part 4")
    if "A1" in fell:
        merged["withdrawal_sweep"]["C1"] = sweep(SWEEP_C1, "C1 overturned")
    for k, v in merged["withdrawal_sweep"].items():
        print(f"sweep {k}: {v['files_with_hits']} files carry withdrawn terms: "
              f"{sorted(v['hits'])}")

    jdump(merged, RES / "v2_results.json")
