"""UK-20 v2, attack A4, serial re-run.

Identical computation to 06_a4.py, with the process pool removed: this machine
runs one job at a time under the house memory rule.  Candidate space is derived
programmatically from the statutory workbook and unioned with the lattice
code/09_ladder_attack.py enumerates, the latter parsed out of that file's source
rather than retyped.  Controls first; the real refit runs only if both pass.
"""
import ast
import itertools
import json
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


def workbook_families():
    wb = openpyxl.load_workbook(L.RAW / "statutory_biodiversity_metric_1_0_4.xlsx",
                                data_only=True)
    g3 = wb["G-3 Multipliers"]
    g4 = wb["G-4 Temporal multipliers"]
    fam = {
        "connectivity": [g3.cell(r, 10).value for r in range(4, 8)],
        "strategic": [g3.cell(r, 14).value for r in range(4, 7)],
        "difficulty": [g3.cell(r, 17).value for r in range(3, 8)],
        "spatial": [g3.cell(r, 20).value for r in range(4, 11)],
        "temporal": [g4.cell(r, 3).value for r in range(4, 37)],
    }
    return {k: sorted({float(x) for x in v if isinstance(x, (int, float))})
            for k, v in fam.items()}


def paper_lattice():
    """Parse the two literal lists 09_ladder_attack.py sweeps in ATTACK 1b, and
    the fourth rung it fixes in 1d, straight from the source tree."""
    src = (L.ROOT / "code" / "09_ladder_attack.py").read_text()
    tree = ast.parse(src)
    xs = ys = fourth = None
    for node in ast.walk(tree):
        if isinstance(node, ast.For) and isinstance(node.iter, ast.List):
            vals = [v.value for v in node.iter.elts
                    if isinstance(v, ast.Constant) and isinstance(v.value, float)]
            if not vals:
                continue
            inner = [n for n in node.body
                     if isinstance(n, ast.For) and isinstance(n.iter, ast.List)]
            if inner:
                xs = vals
                ys = [v.value for v in inner[0].iter.elts
                      if isinstance(v, ast.Constant)]
        if isinstance(node, ast.List):
            vals = [v.value for v in node.elts
                    if isinstance(v, ast.Constant) and isinstance(v.value, float)]
            if len(vals) == 4 and vals[:3] == [1.0, 0.75, 0.5]:
                fourth = vals[3]
    if xs is None or ys is None:
        raise RuntimeError("could not parse the pipeline's ladder lattice")
    return xs, ys, fourth


def profile(SP, pairs, label):
    t = time.time()
    rows = []
    for i, (x, y) in enumerate(pairs):
        r, _ = L.fit_rate(SP, [1.0, x, y])
        rows.append({"x": x, "y": y, "rate": round(r, 4)})
        if (i + 1) % 250 == 0:
            print(f"      {label}: {i+1}/{len(pairs)} ({time.time()-t:.0f}s)",
                  flush=True)
    return pd.DataFrame(rows).sort_values("rate", ascending=False).reset_index(drop=True)


def report(SP, label, pairs):
    prof = profile(SP, pairs, label)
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


def main():
    t0 = time.time()
    FAMILIES = workbook_families()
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
    print(f"  in [0.80, 1.00): {[r for r in DERIVED if r >= 0.80]}")

    PAPER_X, PAPER_Y, PAPER_FOURTH = paper_lattice()
    print(f"pipeline lattice parsed from code/09_ladder_attack.py: "
          f"x {PAPER_X}, y {PAPER_Y}, fixed fourth rung {PAPER_FOURTH}")
    PAPER_GRID = sorted({round(v, 4) for v in PAPER_X + PAPER_Y})
    PAPER_PAIRS = sorted({(round(x, 4), round(y, 4))
                          for x in PAPER_X for y in PAPER_Y if y < x})
    print(f"  the pipeline's own 1b grid holds {len(PAPER_PAIRS)} ordered pairs "
          f"(the manuscript says 53)")

    UNION = sorted(set(DERIVED) | set(PAPER_GRID))
    print(f"union with the pipeline's own lattice: {len(UNION)} values")
    print(f"  0.8696 in the paper's 53-pair grid: {0.8696 in PAPER_GRID}")
    print(f"  0.9091 in the paper's 53-pair grid: {0.9091 in PAPER_GRID}")
    on_lattice = [v for v in PAPER_GRID if abs(round(v / 0.05) * 0.05 - v) < 1e-9]
    print(f"  members of the paper's grid on a 0.05 lattice: "
          f"{len(on_lattice)} of {len(PAPER_GRID)}")

    PAIRS = [(x, y) for x in UNION for y in UNION if 1.0 > x > y]
    print(f"ordered pairs {{1, x, y}} with 1 > x > y: {len(PAIRS)}")

    full = L.load_real()
    idx = B.alloc_index(full)
    allp = sorted({p for ps in idx.parcels for p in ps})
    g0 = B.draw_g(allp, SEED)
    rng = np.random.default_rng(SEED)

    print("\nA4 POSITIVE CONTROLS", flush=True)
    lad_false = [1.0, 0.8696, 0.75]
    lad_true = [1.0, 0.75, 0.5]
    mF = np.array(rng.choice(lad_false, len(idx)), float)
    rng2 = np.random.default_rng(SEED)
    mT = np.array(rng2.choice(lad_true, len(idx)), float)
    synF, _, _ = B.synth_register(full, idx, mF, g_of=g0, seed=SEED)
    synT, _, _ = B.synth_register(full, idx, mT, g_of=g0, seed=SEED)
    spF = L.single_parcel_table(synF)
    spT = L.single_parcel_table(synT)
    cF = report(spF, "control OVERTURNED: true ladder {1, 0.8696, 0.75}", PAIRS)
    print(f"    ({time.time()-t0:.0f}s)", flush=True)
    cT = report(spT, "control SURVIVES: true ladder {1, 0.75, 0.50}", PAIRS)
    print(f"    ({time.time()-t0:.0f}s)", flush=True)

    ok_false = (abs(cF["argmax"][0] - 0.8696) < 1e-6
                and abs(cF["argmax"][1] - 0.75) < 1e-6)
    ok_true = (abs(cT["argmax"][0] - 0.75) < 1e-6 and abs(cT["argmax"][1] - 0.5) < 1e-6
               and cT["margin"] > 0.0200)
    print(f"\n  control OVERTURNED requires argmax = (0.8696, 0.75): "
          f"{'PASS' if ok_false else 'FAIL'}")
    print(f"  control SURVIVES requires argmax = (0.75, 0.50) with margin > 0.0200: "
          f"argmax ({cT['argmax'][0]}, {cT['argmax'][1]}), margin {cT['margin']:.4f} "
          f"-> {'PASS' if ok_true else 'FAIL'}")
    admissible = bool(ok_false and ok_true)
    print(f"  A4 ADMISSIBLE: {admissible}")

    res = {"derived_ratios": DERIVED, "n_derived": len(DERIVED),
           "n_derived_no_difficulty": len(ratios_nodiff),
           "union_size": len(UNION), "n_pairs": len(PAIRS),
           "paper_grid_values": PAPER_GRID, "paper_grid_pairs": len(PAPER_PAIRS),
           "paper_grid_all_on_005_lattice": bool(len(on_lattice) == len(PAPER_GRID)),
           "pipeline_fourth_rung": PAPER_FOURTH,
           "ratio_08696_in_paper_grid": bool(0.8696 in PAPER_GRID),
           "ratio_09091_in_paper_grid": bool(0.9091 in PAPER_GRID),
           "controls": {"overturned_case": cF, "survives_case": cT},
           "control_overturned_pass": bool(ok_false),
           "control_survives_pass": bool(ok_true), "admissible": admissible}

    # The named-ratio claim is a fact about the paper's own grid, which the
    # register severs from the degree-based conditions: "a fact about the grid
    # the ANALYST prints and not a matter of degree".  It needs no estimator and
    # therefore no control, exactly like A0.
    res["verdict_named_ratios"] = (
        "OVERTURNED" if not (res["ratio_08696_in_paper_grid"]
                             and res["ratio_09091_in_paper_grid"]) else "SURVIVES")
    print(f"\n  A4 named-ratio verdict (grid-membership fact, control-free): "
          f"{res['verdict_named_ratios']}")

    if admissible:
        print("\nA4 ON THE REAL REGISTER", flush=True)
        SP = L.single_parcel_table(full)
        real = report(SP, "real register", PAIRS)
        fourth = []
        for z in UNION:
            if z in (1.0, 0.75, 0.5):
                continue
            r, _ = L.fit_rate(SP, sorted([1.0, 0.75, 0.5, z], reverse=True))
            fourth.append({"z": z, "rate": round(r, 4)})
        fdf = pd.DataFrame(fourth).sort_values("rate", ascending=False)
        base3, _ = L.fit_rate(SP, [1.0, 0.75, 0.5])
        r25, _ = L.fit_rate(SP, [1.0, 0.75, 0.5, PAPER_FOURTH])
        buys = float(fdf.rate.iloc[0]) - base3
        print(f"  three-rung base rate {base3:.4f}; the pipeline's fixed fourth "
              f"rung {PAPER_FOURTH} buys {r25 - base3:.4f}")
        print(f"  best swept fourth rung {fdf.z.iloc[0]} buys {buys:.4f}")
        res["real"] = real
        res["fourth_rung"] = fdf.head(10).to_dict("records")
        res["fourth_rung_buys"] = round(buys, 4)
        res["three_rung_rate"] = round(float(base3), 4)
        res["pipeline_fourth_rung_buys"] = round(float(r25 - base3), 4)
        res["verdict_argmax"] = ("OVERTURNED" if real["statutory_rank"] != 1
                                 or real["margin"] < 0.0200 else "SURVIVES")
        res["verdict_fourth_rung"] = ("OVERTURNED" if buys >= 0.0200
                                      else "SURVIVES" if buys < 0.0050 else "WEAKENED")
        print(f"\n  A4 argmax verdict:      {res['verdict_argmax']}")
        print(f"  A4 fourth-rung verdict: {res['verdict_fourth_rung']}")
    else:
        res["verdict_argmax"] = "INADMISSIBLE, claim UNTESTED"
        res["verdict_fourth_rung"] = "INADMISSIBLE, claim UNTESTED"

    res["runtime_s"] = round(time.time() - t0, 1)
    json.dump(res, open(L.V2 / "_a4_serial.json", "w"), indent=1, default=str)
    print(f"\n{res['runtime_s']}s")


if __name__ == "__main__":
    main()
