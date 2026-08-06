"""Consolidate the six v2 attack runs into results/v2_results.json."""

import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_v2 import V2OUT  # noqa: E402

WS = Path(__file__).resolve().parents[2]


def sweep():
    pats = {"MDE bound 0.43": r"0\.43",
            "least-favourable cut +0.48": r"0\.48",
            "drought DiD +0.265": r"0\.265",
            "seat-only protective reading": r"protective",
            "the wedge as a result": r"wedge",
            "never-ever cut +3.017": r"3\.017"}
    out = {}
    for name, pat in pats.items():
        hits = {}
        for f in ["RESULTS.md", "SPEC.md", "STAGE0.md", "manuscript/MANUSCRIPT.md"]:
            p = WS / f
            if not p.exists():
                continue
            r = subprocess.run(["grep", "-EIc", pat, str(p)], capture_output=True,
                               text=True)
            n = int(r.stdout.strip() or 0)
            if n:
                hits[f] = n
        out[name] = hits
    return out


def main():
    j = {k: json.loads((V2OUT / f"{k}.json").read_text())
         for k in ("preflight", "a1", "a2", "a3a4", "a5", "a6")}
    res = {
        "paper": "UK-41",
        "protocol": "adversarial protocol v2, ANALYST run",
        "seed": 0, "bootstrap_reps": 400,
        "preflight": j["preflight"],
        "attacks": {
            "A1": {"claim": "C1", "admissible": j["a1"]["admissible"],
                   "verdict": j["a1"]["verdict"],
                   "control_claim_false": j["a1"]["control_claim_false"]["verdict"],
                   "control_claim_true": j["a1"]["control_claim_true"]["verdict"],
                   "detail": j["a1"]},
            "A2": {"claim": "C2", "admissible": j["a2"]["admissible"],
                   "verdict": j["a2"]["verdict"],
                   "control_claim_false": j["a2"]["control_claim_false"]["verdict"],
                   "control_claim_true": j["a2"]["control_claim_true"]["verdict"],
                   "detail": j["a2"]},
            "A3": {"claim": "C3", "admissible": j["a3a4"]["a3_admissible"],
                   "verdict": j["a3a4"]["a3_verdict"],
                   "control_claim_false": j["a3a4"]["control_claim_false"]["a3"]["verdict"],
                   "control_claim_true": j["a3a4"]["control_claim_true"]["a3"]["verdict"],
                   "detail": {k: j["a3a4"][k] for k in
                              ("control_claim_false", "control_claim_true", "real")}},
            "A4": {"claim": "C4", "admissible": j["a3a4"]["a4_admissible"],
                   "verdict": j["a3a4"]["a4_verdict"],
                   "control_claim_false": j["a3a4"]["control_claim_false"]["a4"]["verdict"],
                   "control_claim_true": j["a3a4"]["control_claim_true"]["a4"]["verdict"],
                   "union_note": j["a3a4"]["bootstrap_note"],
                   "overlap_flood2023_drought2022":
                       j["a3a4"]["overlap_flood2023_drought2022"]},
            "A5": {"claim": "C5", "admissible": j["a5"]["admissible"],
                   "verdict": j["a5"]["verdict"],
                   "control_claim_false": j["a5"]["control_claim_false"]["verdict"],
                   "control_claim_true": j["a5"]["control_claim_true"]["verdict"],
                   "detail": j["a5"]},
            "A6": {"claim": "C6", "admissible": j["a6"]["admissible"],
                   "verdict": j["a6"]["verdict"],
                   "control_claim_false": j["a6"]["control_claim_false"]["verdict"],
                   "control_claim_true": j["a6"]["control_claim_true"]["verdict"],
                   "detail": j["a6"]},
        },
        "claim_status": {
            "C1": "DROPPED, no admissible test (A1 inadmissible)",
            "C2": "SURVIVES",
            "C3": "DROPPED, no admissible test (A3 inadmissible)",
            "C4": "OVERTURNED",
            "C5": "SURVIVES",
            "C6": "SURVIVES",
        },
        "withdrawal_sweep_surviving_instances": sweep(),
    }
    (WS / "results" / "v2_results.json").write_text(json.dumps(res, indent=2))
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "detail"}
                      for k, v in res["attacks"].items()}, indent=1))
    print(json.dumps(res["withdrawal_sweep_surviving_instances"], indent=1))


if __name__ == "__main__":
    main()
