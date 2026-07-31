"""Run the five round-two registered attacks in order, then assemble.

    ../_shared-credit-data/.venv/bin/python run_all.py

Deterministic, SEED=0, no network. Each attack runs its positive controls
before it touches real data and records whether the control fired.
"""

import json
import time

import r2common as R
import r2_a1
import r2_a2
import r2_a3
import r2_a4
import r2_a5

MODS = [("a1", r2_a1), ("a2", r2_a2), ("a3", r2_a3), ("a4", r2_a4),
        ("a5", r2_a5)]

if __name__ == "__main__":
    lg = R.Tee(R.INTER / "run_all_log.txt")
    t0 = time.time()
    for name, mod in MODS:
        lg("\n" + "#" * 78)
        lg(f"# {name.upper()}")
        lg("#" * 78)
        res = mod.run(lg)
        with open(R.INTER / f"{name}.json", "w") as f:
            json.dump(res, f, indent=1, default=float)
        lg(f"# {name} written, {time.time() - t0:.1f}s elapsed")
    lg.close()
    import r2assemble                                           # noqa: F401
