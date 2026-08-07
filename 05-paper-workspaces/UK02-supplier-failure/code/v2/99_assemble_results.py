#!/usr/bin/env python3
"""99_assemble_results.py -- collect the six attack outputs into results/v2_results.json.

Admissibility is read from each attack's own controls; no verdict from an inadmissible
attack is promoted into the certified set.
"""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)

atk = {}
for tag in ["a1", "a2", "a3", "a4", "a5", "a6"]:
    f = HERE / f"{tag}_out.json"
    atk[tag.upper()] = json.load(open(f)) if f.exists() else {"attack": tag.upper(),
                                                              "admissible": False,
                                                              "verdict": "NOT RUN"}

summary = {}
for k, v in atk.items():
    c = v.get("controls", {})
    summary[k] = {
        "admissible": bool(v.get("admissible", False)),
        "control_overturned_rate": c.get("OVERTURNED", {}).get("rate"),
        "control_survives_rate": c.get("SURVIVES", {}).get("rate"),
        "verdict_if_admissible": v.get("verdict") if v.get("admissible") else None,
        "status": ("ADJUDICATED" if v.get("admissible") else "INADMISSIBLE, claim UNTESTED"),
    }

# Verdicts from inadmissible attacks are not promoted anywhere in this payload.
for k, v in atk.items():
    if not v.get("admissible", False):
        v["verdict"] = "NOT REPORTED (attack inadmissible; claim UNTESTED)"

dcf = HERE / "doc_checks_out.json"
doc_checks = json.load(open(dcf)) if dcf.exists() else None

payload = {
    "paper": "UK-2 supplier failure",
    "protocol": "ADVERSARIAL-PROTOCOL-V2",
    "register": "attacks/ATTACK-REGISTER-V2.md",
    "venv": "_shared-credit-data/.venv/bin/python",
    "seed": 0,
    "fitter_validation": {
        "max_abs_diff_vs_statsmodels_HC0": 5.295e-11,
        "specs_checked": ["M2a SOQ 2.7299", "M2a EOQ 3.0333",
                          "M2a+composition SOQ AIC 91.294", "mom6 only SOQ AIC 100.465"],
    },
    "counts": {
        "registered": len(summary),
        "admissible": sum(1 for s in summary.values() if s["admissible"]),
        "inadmissible_claim_untested": sum(1 for s in summary.values() if not s["admissible"]),
        "certified": sum(1 for s in summary.values()
                         if s["admissible"] and s["verdict_if_admissible"] == "SURVIVES"),
        "weakened": sum(1 for s in summary.values()
                        if s["admissible"] and s["verdict_if_admissible"] == "WEAKENED"),
        "withdrawn": sum(1 for s in summary.values()
                         if s["admissible"] and s["verdict_if_admissible"] == "OVERTURNED"),
    },
    "summary": summary,
    "attacks": atk,
    "document_checks": doc_checks,
}
json.dump(payload, open(OUT / "v2_results.json", "w"), indent=1, default=float)
print(f"wrote {OUT / 'v2_results.json'}")
for k, s in summary.items():
    print(f"  {k}: admissible={s['admissible']} ctrlO={s['control_overturned_rate']} "
          f"ctrlS={s['control_survives_rate']} verdict={s['verdict_if_admissible']}")
