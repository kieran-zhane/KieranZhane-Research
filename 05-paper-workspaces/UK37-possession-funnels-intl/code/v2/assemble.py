"""Assemble attacks/v2_results.json and attacks/V2-RUN.md from the five runs."""

import json
import platform
import sys
from datetime import date

import numpy as np
import pandas as pd

import v2common as V

A = {k: json.load(open(V.INTER / f"{k}.json")) for k in
     ["a1", "a2", "a3", "a4", "a5"]}

SUMMARY = {
    "A1": {
        "verdict": A["a1"]["verdict_primary_cohort_H5"]["verdict"],
        "verdict_alt_reading": A["a1"]["verdict_annual_flow_form"]["verdict"],
        "control": A["a1"]["positive_control_synthetic"]["criteria"]["verdict_on_control"],
        "admissible": A["a1"]["admissible"],
    },
    "A2": {"verdict": A["a2"]["verdict"]["verdict"],
           "control": A["a2"]["positive_control_synthetic_verdict"],
           "admissible": A["a2"]["admissible"]},
    "A3": {"verdict": A["a3"]["verdict"]["verdict"],
           "control": A["a3"]["positive_control_synthetic_verdict"],
           "admissible": A["a3"]["admissible"]},
    "A4": {"verdict": A["a4"]["verdict"]["verdict"],
           "control": A["a4"]["positive_control_synthetic"]["verdict"],
           "admissible": A["a4"]["admissible"]},
    "A5": {"verdict": A["a5"]["verdict"]["verdict"],
           "control": A["a5"]["positive_control_synthetic"]["verdict"],
           "admissible": A["a5"]["admissible"]},
}

out = {
    "paper": "UK-37 possession funnels, four legal systems",
    "protocol": "ADVERSARIAL-PROTOCOL-V2, ANALYST role",
    "run_date": str(date.today()),
    "seed": V.SEED,
    "environment": {"python": sys.version.split()[0],
                    "numpy": np.__version__, "pandas": pd.__version__,
                    "platform": platform.platform(),
                    "venv": "05-paper-workspaces/_shared-credit-data/.venv"},
    "scripts": ["code/v2/v2common.py", "code/v2/gridcore.py",
                "code/v2/a1_flow_matched.py", "code/v2/a2_grid.py",
                "code/v2/a3_measurement_variance.py",
                "code/v2/a4_us_censoring.py", "code/v2/a5_ew_perimeter.py",
                "code/v2/run_all.py", "code/v2/assemble.py"],
    "summary": SUMMARY,
    "attacks": A,
}
with open(V.ATTACKS / "v2_results.json", "w") as f:
    json.dump(out, f, indent=1, default=float)
print("written", V.ATTACKS / "v2_results.json")
