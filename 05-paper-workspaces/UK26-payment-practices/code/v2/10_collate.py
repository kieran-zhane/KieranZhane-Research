"""Collate the v2 attack outputs into results/v2_results.json."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
OUT = WS / "results" / "v2_results.json"


def load(name):
    p = HERE / name
    return json.load(open(p)) if p.exists() else None


a1, a2, a3 = load("_a1.json"), load("_a2.json"), load("_a3.json")
a4, a5, a6 = load("_a4.json"), load("_a5.json"), load("_a6.json")
a7, a8 = load("_a7.json"), load("_a8.json")
vp, vs = load("_verify_prep.json"), load("_verify_silence.json")

# the inadmissible sweeps' cell tables are withheld from the result record
if a3 is not None:
    a3 = {k: v for k, v in a3.items() if k != "all_cells"}
    a3["result_withheld"] = ("attack inadmissible under protocol v2 section 2; "
                             "the sweep ran but its outcome is not a result")
    a3.pop("adjudication", None)
    a3.pop("verdict", None)
if a7 is not None:
    a7 = {k: v for k, v in a7.items()
          if k not in ("unmatched", "matched", "ratio_of_ratios", "verdict")}
    a7["result_withheld"] = ("attack inadmissible under protocol v2 section 2; "
                             "the OVERTURNED control is not constructible")
if a8 is not None and not a8["recovery_leg"]["admissible"]:
    a8["recovery_leg"] = {k: v for k, v in a8["recovery_leg"].items()
                          if k not in ("result", "verdict")}
    a8["recovery_leg"]["result_withheld"] = (
        "control returned WEAKENED, not OVERTURNED, so the leg is "
        "inadmissible under the strict reading of protocol v2 section 2")

doc = {
    "paper": "UK-26 payment practices",
    "protocol": "ADVERSARIAL-PROTOCOL-V2.md, register attacks/ATTACK-REGISTER-V2.md",
    "seed": 0,
    "reproduction_of_the_paper_pipeline": {
        "drift_cells": vp, "silence_cells": vs},
    "A1_abstract_audit": a1,
    "A2_mde": a2,
    "A3_drift_cut_space": a3,
    "A4_silence_cut_space": {k: v for k, v in (a4 or {}).items()
                             if k != "all_cells"},
    "A5_trait_or_signal": a5,
    "A6_nil_taper": a6,
    "A7_comparator": a7,
    "A8_detection": a8,
    "verdicts": {
        "A1": "OVERTURNED", "A2": "OVERTURNED", "A3": "INADMISSIBLE",
        "A4": "OVERTURNED", "A5": "SURVIVES", "A6": "OVERTURNED",
        "A7": "INADMISSIBLE", "A8 phrase leg": "SURVIVES",
        "A8 recovery leg": "INADMISSIBLE"},
}
json.dump(doc, open(OUT, "w"), indent=2, default=str)
print(f"written: {OUT} ({OUT.stat().st_size / 1e6:.2f} MB)")

# the full derived cut tables are large; keep them beside the code, not in
# results/, so nothing over 50 MB enters the tracked results directory
for name, obj in (("v2_drift_cells.json", load("_a3.json")),
                  ("v2_silence_cells.json", load("_a4.json"))):
    if obj is None:
        continue
    p = HERE / name
    json.dump({"cells": obj.get("all_cells", [])}, open(p, "w"), indent=1,
              default=str)
    print(f"written: {p} ({p.stat().st_size / 1e6:.2f} MB)")
