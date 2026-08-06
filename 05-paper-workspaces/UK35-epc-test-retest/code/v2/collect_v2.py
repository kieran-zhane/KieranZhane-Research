#!/usr/bin/env python3
"""Collect the twelve per-attack JSON files into results/v2_results.json."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2lib import RES, RESV2

ORDER = [("A1", "K1", "a01_nl_release"), ("A2", "K2", "a02_method_break"),
         ("A3", "K3", "a03_trend"), ("A4", "K4", "a04_placebo"),
         ("A5", "K5", "a05_least_favourable"), ("A6", "K6", "a06_bandc"),
         ("A7", "K7", "a07_asymmetry"), ("A8", "K8", "a08_replay"),
         ("A9", "K9", "a09_scotland"), ("A10", "K10", "a10_french_key"),
         ("A11", "K11", "a11_between_month"),
         ("A12", "K12", "a12_assessor_profile")]


def main():
    out = {"paper": "UK-35", "protocol": "adversarial v2",
           "register": "attacks/ATTACK-REGISTER-V2.md with amendments 1 and 2",
           "seed": 0, "run": "2026-08-06", "attacks": {}}
    tally = {}
    for a, k, f in ORDER:
        p = RESV2 / f"{f}.json"
        if not p.exists():
            out["attacks"][a] = {"claim": k, "status": "not run"}
            continue
        d = json.loads(p.read_text())
        v = d.get("verdict")
        out["attacks"][a] = {
            "claim": k, "file": f"results/v2/{f}.json",
            "control_false_verdict": d.get("control_false_verdict"),
            "control_true_verdict": d.get("control_true_verdict"),
            "attack_admissible": d.get("attack_admissible"),
            "verdict": v}
        tally[v] = tally.get(v, 0) + 1
    out["tally"] = tally
    out["admissible"] = sum(1 for a in out["attacks"].values()
                            if a.get("attack_admissible"))
    out["inadmissible"] = [a for a, v in out["attacks"].items()
                           if v.get("attack_admissible") is False]
    (RES / "v2_results.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({"tally": tally, "admissible": out["admissible"],
                      "inadmissible": out["inadmissible"],
                      "verdicts": {a: v["verdict"]
                                   for a, v in out["attacks"].items()}},
                     indent=1))


if __name__ == "__main__":
    main()
