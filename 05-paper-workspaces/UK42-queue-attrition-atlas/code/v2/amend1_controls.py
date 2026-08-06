"""Amendment 1 controls, ATTACK-REGISTER-V2.md lines 419 to 533.

Four mandatory additional controls registered by the second ADVERSARY pass. Each
is a drop-in substitution on the same code path as the real run: the attack
functions are imported unchanged from a1_recording, a4_crosswalk and a5_snapshot
and are not re-implemented here.

B1  A5-PC-FALSE-B  synthetic panel, exit probability a function of entry
                   snapshot, spread 0.18. Must return OVERTURNED, rho >= 0.10.
B3  A1-PC-FALSE-B  ia_date blanked on a SEED=0 random 25 per cent of cohort rows
                   carrying it, restricted to q_status != withdrawn. Must return
                   OVERTURNED, fn > 0.20.
B4  A2 pre-committed consequence: the claim-false delta must exceed 0.05 or A2
                   is deleted and C2 dropped.
B5  A4-PC-FALSE-B  one added string column carrying the token Terminated on a
                   SEED=0 random 1.0 per cent of GB project-snapshot rows. Must
                   return OVERTURNED, g > 0.005.

B2 is a tightening of A3's falsification condition and lives in a3_grid.py.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2_lib import (V2, jdump, load_gb, load_ie, load_us_cohort,  # noqa: E402
                    load_us_full, r4)
from a1_recording import a1_attack  # noqa: E402
from a4_crosswalk import a4_attack  # noqa: E402
from a5_snapshot import a5_attack  # noqa: E402

SEED = 0
ENTRY_EXIT_P = [0.02, 0.05, 0.08, 0.12, 0.16, 0.20]


# --------------------------------------------------------------------------
# B3. A1-PC-FALSE-B
# --------------------------------------------------------------------------
def a1_ctrl_false_b(coh):
    """Blank ia_date on a SEED=0 random 25 per cent of cohort rows that carry
    it, restricted to rows whose q_status is not withdrawn. Recording failure is
    concentrated among non-withdrawers, the differential form of the confound."""
    c = coh.copy()
    elig = np.flatnonzero((c["ia_date"].notna()
                           & c["q_status"].ne("withdrawn")).to_numpy())
    gen = np.random.default_rng(SEED)
    pick = gen.choice(elig, size=int(round(0.25 * len(elig))), replace=False)
    c.loc[c.index[pick], "ia_date"] = pd.NaT
    return c, int(len(elig)), int(len(pick))


# --------------------------------------------------------------------------
# B5. A4-PC-FALSE-B
# --------------------------------------------------------------------------
def a4_ctrl_false_b(gb):
    """Add one string column whose value is the token Terminated on a SEED=0
    random 1.0 per cent of project-snapshot rows and a neutral token elsewhere."""
    c = gb.copy()
    gen = np.random.default_rng(SEED)
    k = int(round(0.010 * len(c)))
    pick = gen.choice(len(c), size=k, replace=False)
    vals = np.array(["neutral"] * len(c), dtype=object)
    vals[pick] = "Terminated"
    c["injected_flag"] = pd.Series(vals, index=c.index).astype("string")
    return c, k


# --------------------------------------------------------------------------
# B1. A5-PC-FALSE-B
# --------------------------------------------------------------------------
def a5_ctrl_false_b(snaps):
    """Synthetic 7-snapshot panel, 1,000 projects, entry snapshot uniform at
    SEED=0 over snapshots 1 to 6, exit probability a function of entry snapshot
    (0.02, 0.05, 0.08, 0.12, 0.16, 0.20), exit realised at a uniform random
    later snapshot, no reappearance, no project reaching Built."""
    gen = np.random.default_rng(SEED)
    n = 1000
    last = len(snaps) - 1
    entry = gen.integers(0, len(ENTRY_EXIT_P), size=n)      # indices 0..5
    u = gen.random(n)
    exits = u < np.array(ENTRY_EXIT_P)[entry]
    rows = []
    for i in range(n):
        e = int(entry[i])
        if exits[i]:
            x = int(gen.integers(e + 1, last + 1))          # uniform later snap
            end = x - 1
        else:
            end = last
        for j in range(e, end + 1):
            rows.append({"pid": f"F{i:04d}", "snapshot": snaps[j],
                         "status": "Scoping", "mw_connected": 0.0})
    df = pd.DataFrame(rows)
    truth = {}
    for e in range(len(ENTRY_EXIT_P)):
        m = entry == e
        truth[snaps[e]] = {"n": int(m.sum()),
                           "designed_exit_p": ENTRY_EXIT_P[e],
                           "realised_exit_share": r4(float(exits[m].mean()))}
    return df, truth


if __name__ == "__main__":
    out = {"amendment": "ATTACK-REGISTER-V2.md Amendment 1", "seed": SEED}

    # ---- B3 -------------------------------------------------------------
    coh = load_us_cohort()
    assert len(coh) == 22279, f"cohort n={len(coh)} not 22279"
    print(f"cohort n={len(coh)} confirmed")
    cb, n_elig, n_blank = a1_ctrl_false_b(coh)
    r = a1_attack(cb)
    ok1 = (r["verdict"] == "OVERTURNED") and (r["fn"] > 0.20)
    print(f"A1-PC-FALSE-B: blanked {n_blank} of {n_elig} eligible ia_date rows; "
          f"fn={r['fn']} (required >0.20) pi_corr={r['pi_corr']} "
          f"A_never_corr={r['A_never_corr']} -> {r['verdict']} "
          f"(required OVERTURNED) pass={ok1}")
    out["A1_PC_FALSE_B"] = {"n_eligible": n_elig, "n_blanked": n_blank,
                            "fn": r["fn"], "pi_corr": r["pi_corr"],
                            "A_never_corr": r["A_never_corr"],
                            "verdict": r["verdict"], "required": "OVERTURNED",
                            "pass": bool(ok1)}

    # ---- B5 -------------------------------------------------------------
    gb, ie, us = load_gb(), load_ie(), load_us_full()
    gbb, n_tok = a4_ctrl_false_b(gb)
    r4res = a4_attack(gbb, ie, us)
    ok4 = (r4res["verdict"] == "OVERTURNED") and (r4res["g"] > 0.005)
    print(f"A4-PC-FALSE-B: token Terminated on {n_tok} of {len(gb)} GB rows; "
          f"g={r4res['g']} (required >0.005) -> {r4res['verdict']} "
          f"(required OVERTURNED) pass={ok4}")
    out["A4_PC_FALSE_B"] = {"n_rows": int(len(gb)), "n_token_rows": n_tok,
                            "g": r4res["g"], "verdict": r4res["verdict"],
                            "required": "OVERTURNED",
                            "failures": r4res["failures"], "pass": bool(ok4)}

    # ---- B1 -------------------------------------------------------------
    snaps = sorted(gb["snapshot"].unique())
    synth, truth = a5_ctrl_false_b(snaps)
    r5 = a5_attack(synth)
    ok5 = (r5["verdict"] == "OVERTURNED") and (r5["rho"] >= 0.10)
    print(f"A5-PC-FALSE-B: synthetic panel rows={len(synth)} pids="
          f"{synth['pid'].nunique()}; rho={r5['rho']} (required >=0.10) "
          f"tau={r5['tau']} -> {r5['verdict']} (required OVERTURNED) pass={ok5}")
    print("A5-PC-FALSE-B designed vs measured by entry snapshot:")
    for s, t in truth.items():
        meas = r5["cohorts"].get(s, {})
        print(f"  {s}: designed p={t['designed_exit_p']} realised="
              f"{t['realised_exit_share']} measured_h2={meas.get('exit_share_h2')} "
              f"n={meas.get('n')}")
    out["A5_PC_FALSE_B"] = {"rho": r5["rho"], "tau": r5["tau"],
                            "verdict": r5["verdict"], "required": "OVERTURNED",
                            "rho_floor": 0.10, "pass": bool(ok5),
                            "designed": truth,
                            "cohorts": r5["cohorts"],
                            "excluded_cohorts_lt50": r5["excluded_cohorts_lt50"],
                            "dec2023_base_exit_share":
                                r5["dec2023_base_exit_share"],
                            "leave_one_out": r5["leave_one_out"]}

    out["all_added_controls_pass"] = bool(ok1 and ok4 and ok5)
    print("amendment 1 added controls all pass:", out["all_added_controls_pass"])
    jdump(out, V2 / "amend1.json")
