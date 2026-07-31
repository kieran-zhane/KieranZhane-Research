"""Run the five registered adversarial-protocol-v2 attacks end to end.

Writes attacks/v2_results.json (machine readable) and attacks/V2-RUN.md
(readable log). Deterministic, SEED=0, shared venv, no new packages.
"""

import json
import platform
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

import v2common as V
import a1_flow_matched as A1
import a2_grid as A2
import a3_measurement_variance as A3
import a4_us_censoring as A4
import a5_ew_perimeter as A5

OUT_JSON = V.ATTACKS / "v2_results.json"
OUT_MD = V.ATTACKS / "V2-RUN.md"


def main():
    log = V.Tee(V.INTER / "run_all_log.txt")
    t0 = time.time()
    log("UK-37 adversarial protocol v2: ANALYST run")
    log(f"python {sys.version.split()[0]} on {platform.platform()}")
    log(f"numpy {np.__version__}, pandas {pd.__version__}")
    log(f"SEED = {V.SEED}")
    results = {}
    for name, mod in [("A1", A1), ("A2", A2), ("A3", A3), ("A4", A4),
                      ("A5", A5)]:
        log("\n" + "#" * 78)
        log(f"# ATTACK {name}")
        log("#" * 78)
        results[name] = mod.run(log)
        with open(V.INTER / f"{name.lower()}.json", "w") as f:
            json.dump(results[name], f, indent=1, default=float)
    log(f"\ntotal runtime {time.time() - t0:.1f}s")
    log.close()
    return results


if __name__ == "__main__":
    main()
