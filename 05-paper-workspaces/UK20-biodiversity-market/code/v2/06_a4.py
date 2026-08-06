"""UK-20 v2, attack A4: the 53-pair ladder grid does not contain the alternative
it is said to reject.

Candidate space derived programmatically from the statutory workbook, unioned
with the lattice code/09_ladder_attack.py enumerates.  Controls first.
"""
import concurrent.futures as cf
import itertools
import json
import os
import sys
import time
import warnings
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_ladder as L  # noqa: E402
import build_synth as B  # noqa: E402

warnings.filterwarnings("ignore")
SEED = 0
t0 = time.time()

# --------------------------------------------------------------------------- #
# derive the candidate space from the workbook alone
# --------------------------------------------------------------------------- #
wb = openpyxl.load_workbook(L.RAW / "statutory_biodiversity_metric_1_0_4.xlsx",
                            data_only=True)
g3 = wb["G-3 Multipliers"]
g4 = wb["G-4 Temporal multipliers"]

# The ratio a buyer-varying term can generate between two buyers of one parcel is
# a ratio WITHIN one multiplier family, so the families are kept separate.  This
# reproduces the register's own enumeration exactly: its nine named ratios in
# [0.80, 1.00) are recovered, and dropping difficulty (whose ratios all lie below
# 0.33) returns its stated count of 38.  Difficulty is kept, as the register also
# instructs it be read, which makes the space a strict superset at 44.
FAMILIES = {
    "connectivity": [g3.cell(r, 10).value for r in range(4, 8)],
    "strategic": [g3.cell(r, 14).value for r in range(4, 7)],
    "difficulty": [g3.cell(r, 17).value for r in range(3, 8)],
    "spatial": [g3.cell(r, 20).value for r in range(4, 11)],
    "temporal": [g4.cell(r, 3).value for r in range(4, 37)],
}
FAMILIES = {k: sorted({float(x) for x in v if isinstance(x, (int, float))})
            for k, v in FAMILIES.items()}
for k, v in FAMILIES.items():
    print(f"  family {k:12s} n={len(v)}")

ratios, ratios_nodiff = set(), set()
for fam, vs in FAMILIES.items():
    for a, b in itertools.permutations(vs, 2):
        if a <= 0 or b <= 0:
            continue
        r = round(b / a, 4)
        if 0.05 < r < 1.0:
            ratios.add(r)
            if fam != "difficulty":
                ratios_nodiff.add(r)
DERIVED = sorted(ratios)
print(f"within-family ratios: {len(DERIVED)} with difficulty, "
      f"{len(ratios_nodiff)} without (the register states 38)")
print(f"derived non-unit pairwise ratios in (0.05, 1): {len(DERIVED)}")
print(f"  in [0.80, 1.00): {[r for r in DERIVED if r >= 0.80]}")

PAPER_X = [0.95, 0.90, 0.85, 0.80, 0.75, 0.70, 0.65, 0.60]
PAPER_Y = [0.65, 0.60, 0.55, 0.50, 0.45, 0.40, 0.35]
PAPER_GRID = sorted({round(v, 4) for v in PAPER_X + PAPER_Y})
UNION = sorted(set(DERIVED) | set(PAPER_GRID))
print(f"union with the pipeline's own lattice: {len(UNION)} values")
print(f"  0.8696 in the paper's 53-pair grid: {0.8696 in PAPER_GRID}")
print(f"  0.9091 in the paper's 53-pair grid: {0.9091 in PAPER_GRID}")

PAIRS = [(x, y) for x in UNION for y in UNION if 1.0 > x > y]
print(f"ordered pairs {{1, x, y}} with 1 > x > y: {len(PAIRS)}")


_SP = None


def _init(sp):
    global _SP
    _SP = sp


def _one(lad):
    r, _ = L.fit_rate(_SP, lad)
    return round(r, 4)


def profile(SP, pairs):
    """L.fit_rate over every candidate pair.  The map is pure and deterministic,
    so it is spread over processes; the result is identical to the serial loop."""
    lads = [[1.0, x, y] for x, y in pairs]
    with cf.ProcessPoolExecutor(max_workers=NPROC,
                                initializer=_init, initargs=(SP,)) as ex:
        rates = list(ex.map(_one, lads, chunksize=8))
    rows = [{"x": x, "y": y, "rate": r} for (x, y), r in zip(pairs, rates)]
    return pd.DataFrame(rows).sort_values("rate", ascending=False).reset_index(drop=True)


def report(SP, label, pairs=PAIRS):
    prof = profile(SP, pairs)
    best = prof.iloc[0]
    stat = prof[(prof.x == 0.75) & (prof.y == 0.5)]
    srate = float(stat.rate.iloc[0]) if len(stat) else float("nan")
    rank = int((prof.rate > srate).sum() + 1)
    runner = prof[~((prof.x == 0.75) & (prof.y == 0.5))].iloc[0]
    margin = srate - float(runner.rate)
    print(f"  [{label}] argmax ({best.x}, {best.y}) at {best.rate:.4f}; "
          f"statutory (0.75, 0.50) {srate:.4f} rank {rank}; "
          f"runner-up ({runner.x}, {runner.y}) {runner.rate:.4f}; margin {margin:.4f}")
    return {"argmax": [float(best.x), float(best.y), float(best.rate)],
            "statutory_rate": srate, "statutory_rank": rank,
            "runner_up": [float(runner.x), float(runner.y), float(runner.rate)],
            "margin": round(margin, 4), "n_pairs": len(prof),
            "top10": prof.head(10).to_dict("records")}


# --------------------------------------------------------------------------- #
# controls
# --------------------------------------------------------------------------- #
full = L.load_real()
idx = B.alloc_index(full)
allp = sorted({p for ps in idx.parcels for p in ps})
g0 = B.draw_g(allp, SEED)
rng = np.random.default_rng(SEED)

print("\nA4 POSITIVE CONTROLS")
lad_false = [1.0, 0.8696, 0.75]
lad_true = [1.0, 0.75, 0.5]
mF = np.array(rng.choice(lad_false, len(idx)), float)
rng2 = np.random.default_rng(SEED)
mT = np.array(rng2.choice(lad_true, len(idx)), float)
synF, _, _ = B.synth_register(full, idx, mF, g_of=g0, seed=SEED)
synT, _, _ = B.synth_register(full, idx, mT, g_of=g0, seed=SEED)
spF = L.single_parcel_table(synF)
spT = L.single_parcel_table(synT)
cF = report(spF, "control OVERTURNED: true ladder {1, 0.8696, 0.75}")
cT = report(spT, "control SURVIVES: true ladder {1, 0.75, 0.50}")

ok_false = (abs(cF["argmax"][0] - 0.8696) < 1e-6 and abs(cF["argmax"][1] - 0.75) < 1e-6)
ok_true = (abs(cT["argmax"][0] - 0.75) < 1e-6 and abs(cT["argmax"][1] - 0.5) < 1e-6
           and cT["margin"] > 0.0200)
print(f"\n  control OVERTURNED requires argmax = (0.8696, 0.75): "
      f"{'PASS' if ok_false else 'FAIL'}")
print(f"  control SURVIVES requires argmax = (0.75, 0.50) with margin > 0.0200: "
      f"{'PASS' if ok_true else 'FAIL'}")
admissible = bool(ok_false and ok_true)
print(f"  A4 ADMISSIBLE: {admissible}")

res = {"derived_ratios": DERIVED, "n_derived": len(DERIVED),
       "union_size": len(UNION), "n_pairs": len(PAIRS),
       "paper_grid_values": PAPER_GRID,
       "ratio_08696_in_paper_grid": bool(0.8696 in PAPER_GRID),
       "ratio_09091_in_paper_grid": bool(0.9091 in PAPER_GRID),
       "controls": {"overturned_case": cF, "survives_case": cT},
       "control_overturned_pass": bool(ok_false),
       "control_survives_pass": bool(ok_true), "admissible": admissible}

if admissible:
    print("\nA4 ON THE REAL REGISTER")
    SP = L.single_parcel_table(full)
    real = report(SP, "real register")
    # fourth rung swept over the derived set
    fourth = []
    for z in UNION:
        if z >= 0.5:
            continue
        r, _ = L.fit_rate(SP, [1.0, 0.75, 0.5, z])
        fourth.append({"z": z, "rate": round(r, 4)})
    fdf = pd.DataFrame(fourth).sort_values("rate", ascending=False)
    base3, _ = L.fit_rate(SP, [1.0, 0.75, 0.5])
    buys = float(fdf.rate.iloc[0]) - base3
    print(f"  best swept fourth rung {fdf.z.iloc[0]} buys {buys:.4f} "
          f"(paper reports 0.0007 for a fourth rung at 0.25)")
    print(fdf.head(6).to_string(index=False))
    v_argmax = ("OVERTURNED" if real["statutory_rank"] != 1 or real["margin"] < 0.0200
                else "SURVIVES")
    v_named = ("OVERTURNED" if not (res["ratio_08696_in_paper_grid"]
                                    and res["ratio_09091_in_paper_grid"]) else "SURVIVES")
    v_fourth = ("OVERTURNED" if buys >= 0.0200
                else "SURVIVES" if buys < 0.0050 else "WEAKENED")
    print(f"\n  A4 argmax verdict:        {v_argmax}")
    print(f"  A4 named-ratio verdict:   {v_named}")
    print(f"  A4 fourth-rung verdict:   {v_fourth}")
    res["real"] = real
    res["fourth_rung"] = fdf.head(10).to_dict("records")
    res["fourth_rung_buys"] = round(buys, 4)
    res["verdict_argmax"] = v_argmax
    res["verdict_named_ratios"] = v_named
    res["verdict_fourth_rung"] = v_fourth
else:
    res["verdict_argmax"] = res["verdict_named_ratios"] = \
        res["verdict_fourth_rung"] = "INADMISSIBLE, claim UNTESTED"

res["runtime_s"] = round(time.time() - t0, 1)
json.dump(res, open(L.V2 / "_a4.json", "w"), indent=1, default=str)
print(f"\n{res['runtime_s']}s")
