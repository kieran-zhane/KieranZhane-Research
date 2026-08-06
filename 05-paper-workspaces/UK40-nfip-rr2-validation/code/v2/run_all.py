"""UK-40 protocol v2: run every registered attack through its two-sided
admissibility gate and write results/v2_results.json.

For each attack the claim-false control must return OVERTURNED and the
claim-true control must return SURVIVES.  An attack failing either is
INADMISSIBLE and its result on the real data is NOT reported.  No threshold in
attacks/ATTACK-REGISTER-V2.md is altered anywhere in this directory.
"""

import json
import platform
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd

import att1
import att2
import att3
import att4
import att5
import att6
from v2lib import RESULTS, SEED

MODULES = [("ATT-1", "K2", att1), ("ATT-2", "K3", att2), ("ATT-3", "K4", att3),
           ("ATT-4", "K5", att4), ("ATT-5", "K6", att5), ("ATT-6", "K1", att6)]

out = {"paper": "UK-40", "protocol": "adversarial v2",
       "register": "attacks/ATTACK-REGISTER-V2.md",
       "run_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
       "seed": SEED, "python": sys.version.split()[0],
       "numpy": np.__version__, "pandas": pd.__version__,
       "platform": platform.platform(), "attacks": {}}

for name, claim, mod in MODULES:
    print("\n" + "=" * 78)
    print(f"{name}  (claim {claim})")
    print("=" * 78)
    try:
        out["attacks"][name] = mod.main()
    except Exception as e:  # noqa: BLE001
        out["attacks"][name] = {"attack": name, "claim": claim,
                                "verdict": "NOT RUN", "error": repr(e)}
        print(f"  {name} NOT RUN: {e!r}")

adm = [k for k, v in out["attacks"].items() if v.get("attack_admissible")]
inadm = [k for k, v in out["attacks"].items() if not v.get("attack_admissible")]
out["summary"] = {
    "admissible": sorted(adm), "inadmissible": sorted(inadm),
    "verdicts": {k: v.get("verdict") for k, v in out["attacks"].items()}}

with open(RESULTS / "v2_results.json", "w") as f:
    json.dump(out, f, indent=2, default=float)

print("\n" + "=" * 78)
print("SUMMARY")
for k, v in out["attacks"].items():
    print(f"  {k}: control_false={v.get('control_false_verdict')} "
          f"control_true={v.get('control_true_verdict')} "
          f"admissible={v.get('attack_admissible')} -> {v.get('verdict')}")
print(f"\nresults/v2_results.json written ({len(adm)} admissible, "
      f"{len(inadm)} inadmissible)")
