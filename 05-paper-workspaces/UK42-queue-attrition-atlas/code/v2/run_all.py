"""UK-42 protocol v2: merge the five attack runs, apply the Amendment 1
admissibility gates, and execute the Part 4 withdrawal sweep for every claim
that fell.

Writes results/v2_results.json. An attack is reportable only when every control
that licenses it has returned the required verdict: the registered claim-false
control, the registered claim-true control, and where Amendment 1 adds one, the
additional claim-false control. Attacks that fail any gate are marked
INADMISSIBLE and their computed result is moved out of the reporting slot.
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
SWEEP_C5 = ["8.6 per cent", "8.6 pc", "0.086", "8.64", "snapshot artefact"]
SKIP_DIRS = {".git", "__pycache__", ".venv"}
SKIP_FILES = {"ATTACK-REGISTER-V2.md", "V2-RUN.md", "v2_results.json",
              # macOS duplicates of the two protocol documents above, present in
              # attacks/ from the prior pass; skipped as copies, not as content.
              "ATTACK-REGISTER-V2 2.md", "V2-RUN 2.md", "v2_results 2.json"}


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
    am = json.loads((V2 / "amend1.json").read_text())
    merged = {"paper": "UK-42", "protocol": "adversarial v2", "seed": 0,
              "register": "attacks/ATTACK-REGISTER-V2.md plus Amendment 1",
              "amendment1_added_controls": am, "attacks": {}}

    for name in ["a1", "a2", "a3", "a4", "a5"]:
        d = json.loads((V2 / f"{name}.json").read_text())
        a = d["attack"]
        gates = {"registered_claim_false":
                 d["control_claim_false"]["verdict"] == "OVERTURNED",
                 "registered_claim_true":
                 d["control_claim_true"]["verdict"] == "SURVIVES"}

        if a == "A1":
            gates["amendment_A1_PC_FALSE_B"] = am["A1_PC_FALSE_B"]["pass"]
        if a == "A4":
            gates["amendment_A4_PC_FALSE_B"] = am["A4_PC_FALSE_B"]["pass"]
        if a == "A5":
            # Amendment 1 B1: the deletion control no longer licenses A5; the
            # synthetic entry-snapshot-dependent-exit control does.
            gates["amendment_A5_PC_FALSE_B"] = am["A5_PC_FALSE_B"]["pass"]
            gates["registered_claim_false_supplementary_only"] = True
            gates.pop("registered_claim_false")
            d["control_claim_false"]["status"] = (
                "supplementary realism check, Amendment 1 B1, not licensing")
        if a == "A2":
            # Amendment 1 B4: pre-committed consequence, no discretion.
            delta = abs(d["control_claim_false"]["delta"])
            gates["amendment_B4_precommitted_delete"] = delta > 0.05
            d["amendment_B4"] = {"claim_false_delta": delta,
                                 "rule": "delete A2 and drop C2 if <= 0.05",
                                 "triggered_deletion": bool(delta <= 0.05)}

        d["gates"] = gates
        d["admissible"] = all(gates.values())
        if not d["admissible"] and "real" in d:
            d["real_withheld_inadmissible"] = d.pop("real")
            d["reported_verdict"] = "INADMISSIBLE"
        else:
            d["reported_verdict"] = d["real"]["verdict"]
        merged["attacks"][a] = d
        print(f"{a} claim={d['claim']} gates={gates} admissible={d['admissible']}"
              f" reported={d['reported_verdict']}")

    fell = [a for a, d in merged["attacks"].items()
            if d["reported_verdict"] == "OVERTURNED"]
    untested = [d["claim"] for d in merged["attacks"].values()
                if d["reported_verdict"] == "INADMISSIBLE"]
    merged["claims_overturned"] = fell
    merged["claims_untested_inadmissible_attack"] = untested
    merged["claims_surviving"] = [d["claim"] for d in merged["attacks"].values()
                                  if d["reported_verdict"] == "SURVIVES"]

    merged["withdrawal_sweep"] = {}
    if "A3" in fell:
        merged["withdrawal_sweep"]["C3"] = sweep(
            SWEEP_NUMBERS_C3 + SWEEP_PHRASES_C3, "C3 withdrawn, register Part 4")
    if "A1" in fell:
        merged["withdrawal_sweep"]["C1"] = sweep(SWEEP_C1, "C1 overturned")
    if "C5" in untested:
        merged["withdrawal_sweep"]["C5"] = sweep(
            SWEEP_C5, "C5 untested, attack inadmissible, informational scan")
    for k, v in merged["withdrawal_sweep"].items():
        print(f"sweep {k}: {v['files_with_hits']} files carry the terms: "
              f"{sorted(v['hits'])}")

    jdump(merged, RES / "v2_results.json")
