# Merge the nine attack parts and the precondition into one results object.
import json

import v2common as V

CLAIM = {"A1": "C1", "A2": "C2", "A3": "C3", "A4": "C4", "A5": "C5",
         "A6": "C6", "A7": "C7", "A8": "C8", "A9": "C9"}
out = {"paper": "UK-36", "protocol": "ADVERSARIAL-PROTOCOL-V2", "seed": V.SEED,
       "role": "ANALYST", "delta_per_10pp": V.DELTA,
       "precondition": json.loads((V.PARTS / "a0_precondition.json").read_text()),
       "attacks": {}}
for a in sorted(CLAIM):
    out["attacks"][a] = json.loads((V.PARTS / f"{a}.json").read_text())

adm = [a for a in sorted(CLAIM) if out["attacks"][a]["admissible"]]
ina = [a for a in sorted(CLAIM) if not out["attacks"][a]["admissible"]]
out["summary"] = {
    "admissible": adm, "inadmissible": ina,
    "results_of_admissible_attacks": {a: out["attacks"][a]["verdict_real"] for a in adm},
    "claims_overturned": sorted({CLAIM[a] for a in adm
                                 if out["attacks"][a]["verdict_real"] == "OVERTURNED"}),
    "claims_dropped_for_want_of_an_admissible_attack": sorted({CLAIM[a] for a in ina}),
    "claims_surviving": sorted({CLAIM[a] for a in adm
                                if out["attacks"][a]["verdict_real"] == "SURVIVES"}),
}
for p in (V.RES / "v2_results.json", V.ATT / "v2_results.json"):
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str))
print(json.dumps(out["summary"], indent=1))
