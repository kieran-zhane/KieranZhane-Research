# Merge all eleven attack parts and the precondition into one results object.
# A1-A9 as run earlier; A2 and A8 re-run under AMENDMENT 1; A10 and A11 new.
import json

import v2common as V

CLAIM = {"A1": "C1", "A2": "C2", "A3": "C3", "A4": "C4", "A5": "C5",
         "A6": "C6", "A7": "C7", "A8": "C8", "A9": "C9", "A10": "C3",
         "A11": "C10"}
ORDER = ["A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "A10", "A11"]
out = {"paper": "UK-36", "protocol": "ADVERSARIAL-PROTOCOL-V2",
       "register": "attacks/ATTACK-REGISTER-V2.md including AMENDMENT 1",
       "seed": V.SEED, "role": "ANALYST", "delta_per_10pp": V.DELTA,
       "precondition": json.loads((V.PARTS / "a0_precondition.json").read_text()),
       "attacks": {}}
for a in ORDER:
    out["attacks"][a] = json.loads((V.PARTS / f"{a}.json").read_text())

adm = [a for a in ORDER if out["attacks"][a]["admissible"]]
ina = [a for a in ORDER if not out["attacks"][a]["admissible"]]

status = {}
for c in sorted(set(CLAIM.values()), key=lambda x: (len(x), x)):
    mine = [a for a in ORDER if CLAIM[a] == c]
    ok = [a for a in mine if a in adm]
    if not ok:
        status[c] = "DROPPED, no admissible attack"
    elif any(out["attacks"][a]["verdict_real"] == "OVERTURNED" for a in ok):
        status[c] = "OVERTURNED"
    elif any(out["attacks"][a]["verdict_real"] == "WEAKENED" for a in ok):
        status[c] = "WEAKENED"
    else:
        status[c] = "SURVIVES"

out["summary"] = {
    "attack_to_claim": CLAIM,
    "admissible": adm, "inadmissible": ina,
    "results_of_admissible_attacks": {a: out["attacks"][a]["verdict_real"]
                                      for a in adm},
    "claim_status": status,
    "claims_overturned": sorted([c for c, v in status.items() if v == "OVERTURNED"]),
    "claims_dropped_for_want_of_an_admissible_attack":
        sorted([c for c, v in status.items() if v.startswith("DROPPED")]),
    "claims_surviving": sorted([c for c, v in status.items() if v == "SURVIVES"]),
}
for p in (V.RES / "v2_results.json", V.ATT / "v2_results.json"):
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str))
print(json.dumps(out["summary"], indent=1))
