"""Consolidate round-2 attacks A7 to A10 into results/v2_results.json.

The round-1 block already in that file is preserved verbatim under
"round1_preserved" so that no adjudicated record is destroyed.
"""

import json
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
V2 = WS / "results" / "v2"
TARGET = WS / "results" / "v2_results.json"
ATTACKS = {"A7": "K1", "A8": "K2", "A9": "K3", "A10": "K4"}


def main():
    prev = {}
    if TARGET.exists():
        try:
            prev = json.loads(TARGET.read_text())
        except json.JSONDecodeError:
            prev = {"note": "unparsable round-1 file, left on disk untouched"}
    out = {"paper": "UK-41", "protocol": "adversarial v2, round 2",
           "register": "attacks/ATTACK-REGISTER-V2.md, AMENDMENT ROUND 2",
           "seed": 0, "reps": 400, "attacks": {}, "summary": {}}
    for a, claim in ATTACKS.items():
        f = V2 / f"{a.lower()}.json"
        if not f.exists():
            out["attacks"][a] = {"status": "NOT RUN"}
            continue
        d = json.loads(f.read_text())
        out["attacks"][a] = d
        cf = d.get("control_claim_false", {}).get("verdict")
        ct = d.get("control_claim_true", {}).get("verdict")
        out["summary"][a] = {
            "claim": claim, "control_claim_false": cf, "control_claim_true": ct,
            "admissible": d.get("admissible"), "verdict": d.get("verdict")}
    out["round1_preserved"] = prev
    TARGET.write_text(json.dumps(out, indent=2, default=str))
    print(json.dumps(out["summary"], indent=1))
    print("written", TARGET)


if __name__ == "__main__":
    sys.exit(main())
