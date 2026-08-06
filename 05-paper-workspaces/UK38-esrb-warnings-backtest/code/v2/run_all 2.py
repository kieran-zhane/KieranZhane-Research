"""Assemble results/v2_results.json from the per-attack parts.

An attack whose two controls did not return (OVERTURNED, SURVIVES) is
INADMISSIBLE: its real-data output is retained in the record under a key that
names it as not reportable, and no verdict is issued for its claim.
"""

import glob
import json
import os

from v2common import PARTS, RESULTS, banner

CLAIMS = {
    "C1": "Register: 26 ESRB RRE acts, 18 warned, all pre-2022",
    "C2": "Composition: warned set separates on household leverage, not price growth",
    "C3": "Milder realised shock for the warned group",
    "C4": "Unconditional banking contrast about +1 pp, absent in the arrears system",
    "C5": "Conditioned null on the magnitude scale, robust to the conditioner space",
    "C6": "Detectability: the design recovers an effect at the size claimed excluded",
    "C7": "Horse race: household debt/GDP change is the only surviving family",
    "C8": "Conditioning is not an artefact of current-vintage indicator series",
}

if __name__ == "__main__":
    banner("UK-38 protocol v2: assembly")
    parts = {}
    for p in sorted(glob.glob(os.path.join(PARTS, "*.json"))):
        parts[os.path.basename(p)[:-5]] = json.load(open(p))

    out = {"paper": "UK38", "protocol": "adversarial v2", "seed": 0,
           "register": "attacks/ATTACK-REGISTER-V2.md", "attacks": {},
           "claims": {}}
    admissible = inadmissible = 0
    for key in ("a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8"):
        r = parts.get(key)
        if r is None:
            continue
        tag = r["attack"]
        claim = r["claim"]
        adm = bool(r.get("attack_admissible"))
        rec = {"claim": claim, "claim_text": CLAIMS[claim],
               "control_false_verdict": r.get("control_false_verdict"),
               "control_true_verdict": r.get("control_true_verdict"),
               "attack_admissible": adm}
        if key == "a4":
            rec["control_false_arrears_verdict"] = r.get(
                "control_false_arrears_verdict")
        if key == "a8":
            rec["implementable"] = r.get("implementable")
            rec["countries_recovered_both"] = r.get("countries_recovered_both")
            rec["outcome"] = r.get("outcome")
            rec["note"] = r.get("note")
        if adm:
            admissible += 1
            rec["verdict"] = r["verdict"]
            rec["real"] = r["real"]
            out["claims"][claim] = rec["verdict"]
        else:
            inadmissible += 1
            rec["verdict"] = None
            if "real" in r:
                rec["real_not_admissible_do_not_report"] = r["real"]
            out["claims"][claim] = ("UNTESTABLE, attack not implementable"
                                    if key == "a8" else
                                    "UNTESTABLE, attack inadmissible")
        rec["controls"] = {k: v for k, v in r.items()
                           if k.startswith("control_")}
        out["attacks"][tag] = rec
        print(f"  {tag} vs {claim}: CF {rec['control_false_verdict']} / "
              f"CT {rec['control_true_verdict']} -> admissible {adm} -> "
              f"{out['claims'][claim]}")

    out["n_admissible"] = admissible
    out["n_inadmissible"] = inadmissible
    if "sweep" in parts:
        out["withdrawal_sweep"] = {
            "total_instances": parts["sweep"]["total_instances"],
            "by_claim": parts["sweep"]["by_claim"],
            "files_scanned": parts["sweep"]["files_scanned"]}
    with open(os.path.join(RESULTS, "v2_results.json"), "w") as f:
        json.dump(out, f, indent=2, default=str)
    print(f"  admissible {admissible}, inadmissible {inadmissible}")
    print("wrote results/v2_results.json")
