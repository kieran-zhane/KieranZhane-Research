"""Collect the v2 attack outputs into results/v2_results.json and run the
repository-wide withdrawal sweep for the claims that did not survive."""
import json
import os
import re
import subprocess

import _common as C

parts = {"estimator_check": "v2_estimator_check.json",
         "A1": "v2_a1.json", "A2": "v2_a2.json", "A3": "v2_a3.json",
         "A4_A5": "v2_a4_a5.json", "A6": "v2_a6.json", "A7": "v2_a7.json",
         "A4_robustness": "v2_a4_robustness.json"}
res = {}
for k, f in parts.items():
    res[k] = json.load(open(os.path.join(C.RESULTS, f)))

A = res["A4_A5"]
verdicts = {
    "A1": {"claim": "abstract: the band-exclusion reading of the headline "
                    "interval against the 0.87 to 3.88 pp band, with the "
                    "bootstrap draw count offered beside it",
           "admissible": res["A1"]["admissible"],
           "verdict": res["A1"]["verdict"]},
    "A2": {"claim": "abstract: the headline null +0.08 pp, p = 0.69, 95 per "
                    "cent CI [-0.30, +0.45] on pre-determined controls",
           "admissible": res["A2"]["admissible"],
           "verdict": res["A2"]["verdict"]},
    "A3": {"claim": "abstract: adversarial simulation recovers a true effect of "
                    "conventional magnitude; only a zero-effect process "
                    "reproduces the collapse",
           "admissible": res["A3"]["admissible"],
           "verdict": res["A3"]["verdict"]},
    "A4": {"claim": "section 6.5 / Table A5: the feasibility-ceiling disposal "
                    "of the surviving positive possession coefficients",
           "admissible": A["A4"]["admissible"], "verdict": A["A4"]["verdict"]},
    "A5": {"claim": "abstract: detection would require treated claims to fall "
                    "by 49 to 245% of plausible baselines",
           "admissible": A["A5"]["admissible"], "verdict": A["A5"]["verdict"]},
    "A6": {"claim": "abstract: delivery is strongly targeted, r = 0.70 with "
                    "deprivation",
           "admissible": res["A6"]["admissible"],
           "verdict": res["A6"]["verdict"]},
    "A7": {"claim": "section 6.5: the tenure hypothesis is refuted",
           "admissible": bool(res["A7"]["admissibility_gate_0.10_met"]
                              and res["A7"]["positive_control_true_passes"]),
           "verdict": res["A7"]["verdict"]},
}

# ---- withdrawal sweep for the claims that did not survive -----------------
PATTERNS = {
    "A4_infeasible_ceiling": [r"infeasible as (a )?treatment effect",
                              r"0\.1696", r"7\.3\s*[x×]", r"2\.5\s*[x×]",
                              r"1\.7\s*[x×]", r"0\.0468", r"0\.0372"],
}
sweep = {}
for tag, pats in PATTERNS.items():
    hits = []
    for root, dirs, files in os.walk(C.WS):
        dirs[:] = [x for x in dirs
                   if x not in {".venv", "__pycache__", ".git", "figures"}]
        for fn in files:
            if not fn.endswith((".md", ".py")):
                continue
            if "/results/" in os.path.join(root, fn) or root.endswith("/v2"):
                continue
            p = os.path.join(root, fn)
            try:
                txt = open(p, errors="ignore").read()
            except OSError:
                continue
            for pat in pats:
                for m in re.finditer(pat, txt, flags=re.I):
                    line = txt[:m.start()].count("\n") + 1
                    hits.append({"file": os.path.relpath(p, C.WS),
                                 "line": line, "pattern": pat})
    # The v2 verification record itself quotes the withdrawn numbers in order
    # to document the withdrawal. Those are not surviving instances of the
    # claim, so they are counted separately rather than inflating the total.
    paper = [h for h in hits if not h["file"].startswith("attacks/")]
    record = [h for h in hits if h["file"].startswith("attacks/")]
    sweep[tag] = {"n_hits_in_paper": len(paper),
                  "n_hits_in_v2_record": len(record),
                  "files": sorted({h["file"] for h in paper}),
                  "hits": paper[:200]}
    print(f"  withdrawal sweep {tag}: {len(paper)} surviving instances in the "
          f"paper across {len(sweep[tag]['files'])} files "
          f"({len(record)} further in the v2 record, excluded)")
    for f in sweep[tag]["files"]:
        print(f"    {f}")

out = {"paper": "UK-11 retrofit-resilience",
       "protocol": "ADVERSARIAL-PROTOCOL-V2, ANALYST run",
       "seed": 0,
       "estimator_check": res["estimator_check"],
       "verdicts": verdicts,
       "withdrawal_sweep": sweep,
       "a4_robustness": res["A4_robustness"]["a4_robustness"],
       "uk15_analogue": res["A4_robustness"]["uk15_analogue"],
       "attacks": {k: res[k] for k in ["A1", "A2", "A3", "A4_A5", "A6", "A7"]}}
json.dump(out, open(os.path.join(C.RESULTS, "v2_results.json"), "w"), indent=1)
n_adm = sum(1 for v in verdicts.values() if v["admissible"])
print(f"\n  admissible attacks: {n_adm} of {len(verdicts)}")
for k, v in verdicts.items():
    print(f"    {k}: admissible={v['admissible']}  {v['verdict']}")
print("  written results/v2_results.json")
