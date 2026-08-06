"""Assemble results/v2_results.json from the six pass-2 attack runs.

Pass 1's file is preserved at results/v2_results_PASS1_ARCHIVED.json.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p2lib as L  # noqa: E402

ORDER = ["att1", "att2", "att3", "att4", "att5", "att6"]
CLAIM = {"att1": "C1 claims-side regime share exceeds in-force exposure share "
                 "in every month of the 2022 phase-in",
         "att2": "C2 the 48-fold RR2.0 to legacy frequency gap is composition, "
                 "not risk",
         "att3": "C3 neither tariff ranks attritional loss",
         "att4": "C4 within each regime premium is monotone on realised loss "
                 "across exposure-weighted quintiles",
         "att5": "C5 the pooled positive delta_AUC is an aggregation artefact",
         "att6": "C6 no pre-enumerated specification shows a significant RR2.0 "
                 "discrimination advantage in the 2022 overlap"}


def main():
    out = {"paper": "UK-40", "protocol": "adversarial v2, pass 2",
           "register": "attacks/ATTACK-REGISTER-V2.md",
           "seed": 0, "bootstrap_draws": 1000,
           "python": sys.version.split()[0],
           "note": ("Both positive controls were built and run before the real "
                    "data was touched for every attack. An attack whose "
                    "claim-false control did not return OVERTURNED, or whose "
                    "claim-true control did not return SURVIVES, is reported "
                    "as INADMISSIBLE and its real result was not computed."),
           "attacks": {}}
    n_adm = 0
    for a in ORDER:
        p = L.RESULTS / f"v2p2_{a}.json"
        if not p.exists():
            out["attacks"][a] = {"verdict": "NOT RUN"}
            continue
        d = json.loads(p.read_text())
        d["claim_text"] = CLAIM[a]
        out["attacks"][a] = d
        n_adm += int(bool(d.get("admissible")))
    out["admissible_attacks"] = n_adm
    out["inadmissible_attacks"] = [a for a in ORDER
                                   if not out["attacks"][a].get("admissible")]
    out["verdicts"] = {a: out["attacks"][a].get("verdict") for a in ORDER}
    (L.RESULTS / "v2_results.json").write_text(json.dumps(out, indent=2,
                                                          default=float))
    print(json.dumps(out["verdicts"], indent=2))
    print(f"admissible {n_adm}/6; written to results/v2_results.json")


if __name__ == "__main__":
    main()
