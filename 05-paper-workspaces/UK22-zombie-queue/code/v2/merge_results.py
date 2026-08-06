"""UK-22 v2: merge the ten attack runs into results/v2_results.json, add the
two decomposition diagnostics, and run the repository-wide number sweep."""
from __future__ import annotations

import json
import os
import re
import subprocess

import numpy as np
import pandas as pd

import v2common as V
from v2common import RESULTS

WS = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

OUT = {"paper": "UK-22 zombie-queue", "protocol": "ADVERSARIAL-PROTOCOL-V2",
       "register": "attacks/ATTACK-REGISTER-V2.md", "seed": 0,
       "as_at": "2026-07-17", "attacks": {}}

for f in ["v2_a1_a2_a3.json", "v2_a4.json", "v2_a5.json", "v2_a6.json",
          "v2_a7_a8.json", "v2_a9_a10.json"]:
    with open(os.path.join(RESULTS, f)) as fh:
        OUT["attacks"].update(json.load(fh))

# --- A4 decomposition: which columns drive lo and the range -----------------
cells = [c for c in OUT["attacks"]["A4"]["cells"] if "discarded" not in c]
def rng(sel):
    v = [c["theta_res_primary"] for c in sel]
    return {"n": len(v), "lo": round(min(v), 4), "hi": round(max(v), 4),
            "range": round(max(v) - min(v), 4)}
contract = [c for c in cells if c["col"] != "MW Connected"]
core = [c for c in contract
        if not (c["agg"] == "latest_effective_le_snapshot" and c["blank"] == "drop")]
OUT["attacks"]["A4"]["diagnostic_subgrids"] = {
    "all_48_cells_as_registered": rng(cells),
    "contracted_capacity_columns_only": rng(contract),
    "contracted_columns_excluding_le_snapshot_drop": rng(core),
    "note": ("the MW Connected column measures energised rather than contracted "
             "capacity and collapses the register to 0.07-81.8 GW; it is a "
             "registered dimension and is adjudicated, and the two sub-grids "
             "above are reported so the decomposition is visible")}

# --- A6 decomposition: which uncounted-departure leg drives the verdict -----
import a6  # noqa: E402
p = a6.load_snapshots()
s_cum, s_net = set(), set()
for a, b in zip(a6.SNAPS[:-1], a6.SNAPS[1:]):
    A = set(p[p.snapshot == a]["pid"])
    B = p[p.snapshot == b]
    Bp = B[B["pid"].isin(A)]
    cl = pd.to_numeric(Bp["cum_last"], errors="coerce").fillna(0.0)
    ni = pd.to_numeric(Bp["net_inc"], errors="coerce").fillna(0.0)
    s_cum |= set(Bp.loc[cl <= 0, "pid"])
    s_net |= set(Bp.loc[ni <= 0, "pid"])
iv = pd.DataFrame(OUT["attacks"]["A6"]["real"]["intervals"])
py = float((iv["at_risk"] * iv["years"]).sum())
ex = iv["exits"].to_numpy(float)
def lam_S(extra):
    add = extra * ex / ex.sum()
    return (round(100.0 * (ex.sum() + extra) / py, 4),
            round(float(np.prod(1 - (ex + add) / iv["at_risk"].to_numpy(float))), 4))
OUT["attacks"]["A6"]["diagnostic_legs"] = {
    "d_total": len(s_cum | s_net),
    "d_last_effective_cumulative_le_zero": len(s_cum),
    "d_net_increments_le_zero": len(s_net),
    "d_net_only": len(s_net - s_cum),
    "terminal_state_leg": "empty set derived; contributes nothing",
    "lambda_S_counting_cumulative_leg_only": lam_S(len(s_cum)),
    "lambda_S_counting_both_legs": lam_S(len(s_cum | s_net)),
    "note": ("the OVERTURNED verdict is carried by the net-increments leg. The "
             "re-identification leg, which the paper names as its unresolved "
             "limit, comes back clean: 3 of 129 exits, none of them by Project "
             "Number on the five checkable intervals")}

# --- verdict roll-up --------------------------------------------------------
roll = {}
for k, v in OUT["attacks"].items():
    if k == "A10":
        adm = v["admissible"]
        verd = v["power_gate"]["verdict"]
    else:
        adm = v["admissible"]
        verd = (v["real"] or {}).get("verdict") if adm else None
    roll[k] = {"admissible": bool(adm), "verdict": verd}
OUT["rollup"] = roll

# --- repository-wide number sweep on the numbers this run moves -------------
NUMS = ["7.44", "4.17", "51.43", "28.81", "15.52", "5.70", "69.6", "21.7",
        "11.4", "10.4", "26.90", "3.70", "2.33", "0.921", "43.3"]
sweep = {}
for n in NUMS:
    try:
        r = subprocess.run(["grep", "-rl", "--", n, WS], capture_output=True,
                           text=True, timeout=120)
        files = [os.path.relpath(x, WS) for x in r.stdout.split("\n")
                 if x and "/results/" not in x and "/code/" not in x]
        sweep[n] = sorted(set(files))
    except Exception as e:  # pragma: no cover
        sweep[n] = [f"sweep failed: {e}"]
OUT["withdrawal_sweep_targets"] = sweep

V.jdump(OUT, os.path.join(RESULTS, "v2_results.json"))
print(json.dumps(roll, indent=2))
print("A4 subgrids:", OUT["attacks"]["A4"]["diagnostic_subgrids"])
print("A6 legs:", {k: v for k, v in OUT["attacks"]["A6"]["diagnostic_legs"].items()
                   if k != "note"})
print("wrote results/v2_results.json")
