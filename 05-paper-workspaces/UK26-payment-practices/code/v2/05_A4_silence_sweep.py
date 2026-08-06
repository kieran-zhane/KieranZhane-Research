"""A4. The derived cut space for the silence headline, and its missing sector
dimension.

Registered in attacks/ATTACK-REGISTER-V2.md Part 3 A4.
"""

import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WS / "code"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import SEED                                       # noqa: E402
from prep import load_prep                                    # noqa: E402
from cells import corporate_groups                            # noqa: E402
from silence import (SIL_DIMS, SilenceCache, sil_label,       # noqa: E402
                     silence_cell)

MIN_N = 30      # fixed in the register before the sweep ran
REPORTED = ["pool C entity", "pool D entity", "tenure>=4", "group de-dup",
            "second-stage excluded", "event date -30d"]

prep = load_prep()
groups, evd, _ = corporate_groups(prep)
cache = SilenceCache(prep, shifts=(0, 30))
card = int(np.prod([len(v) for v in SIL_DIMS.values()]))

print("=" * 70)
print("A4 derived candidate space")
print("=" * 70)
for k, v in SIL_DIMS.items():
    print(f"  {k}: {v}")
print(f"  cardinality {card} against {len(REPORTED)} reported cuts "
      f"({card / len(REPORTED):.0f}x)")


def sweep(tag, **kw):
    keys = list(SIL_DIMS)
    out = []
    t0 = time.time()
    for combo in itertools.product(*[SIL_DIMS[k] for k in keys]):
        cell = dict(zip(keys, combo))
        r = silence_cell(prep, cache, cell, groups, evd, **kw)
        if r["n"] == 0:
            continue
        r["label"] = sil_label(cell)
        r.update(cell)
        out.append(r)
    print(f"  [{tag}] {len(out)} cells in {time.time() - t0:.0f}s")
    return out


def adjudicate(cells):
    big = [c for c in cells if c["n"] >= MIN_N]
    rr = [c["risk_ratio_vs_pooled"] for c in big]
    mn = min(big, key=lambda c: c["risk_ratio_vs_pooled"])
    cov0 = [c for c in big if c["newcombe_diff_vs_pooled"][1] <= 0
            <= c["newcombe_diff_vs_pooled"][2]]
    psig = [c for c in big if c["simulation_p_one_sided"] > 0.05]
    p01 = [c for c in big if c["simulation_p_one_sided"] >= 0.01]
    return {
        "n_cells": len(cells), "n_cells_n_ge_30": len(big),
        "min_pooled_rr": float(min(rr)), "max_pooled_rr": float(max(rr)),
        "min_cell": {"label": mn["label"], "k": mn["k"], "n": mn["n"],
                     "share": mn["share"],
                     "control_pooled": mn["control_pooled"],
                     "rr_pooled": mn["risk_ratio_vs_pooled"],
                     "newcombe": mn["newcombe_diff_vs_pooled"],
                     "sim_p": mn["simulation_p_one_sided"]},
        "cells_newcombe_covering_zero": len(cov0),
        "cells_sim_p_above_0.05": len(psig),
        "cells_sim_p_at_or_above_0.01": len(p01),
        "all_cells_rr_ge_1.60": bool(min(rr) >= 1.60),
    }


# ---------------------------------------------------------- positive controls
print()
print("=" * 70)
print("A4 positive controls")
print("=" * 70)
swap = {n: float(u) for n, u in
        zip(sorted(e["num_norm"] for e in prep.events),
            np.random.default_rng(SEED).random(len(prep.events)))}
cells_over = sweep("overturned control", swap=swap)
adj_over = adjudicate(cells_over)
ctrl_over = (adj_over["min_pooled_rr"] < 1.30
             and adj_over["cells_newcombe_covering_zero"] > 0)
print(f"  relabelling control: min pooled RR {adj_over['min_pooled_rr']:.3f}, "
      f"{adj_over['cells_newcombe_covering_zero']} cells with intervals "
      f"covering 0 -> OVERTURNED = {ctrl_over}")

cells_surv = sweep("survives control", trunc_failed_days=400)
adj_surv = adjudicate(cells_surv)
ctrl_surv = (adj_surv["min_pooled_rr"] > 1.30
             and adj_surv["cells_sim_p_at_or_above_0.01"] == 0)
print(f"  400-day truncation control: min pooled RR "
      f"{adj_surv['min_pooled_rr']:.3f}, cells with sim p >= 0.01: "
      f"{adj_surv['cells_sim_p_at_or_above_0.01']} -> SURVIVES = {ctrl_surv}")
if not ctrl_surv:
    bad = sorted([c for c in cells_surv if c["n"] >= MIN_N
                  and (c["risk_ratio_vs_pooled"] <= 1.30
                       or c["simulation_p_one_sided"] >= 0.01)],
                 key=lambda c: c["risk_ratio_vs_pooled"])[:5]
    for c in bad:
        print(f"     control failure cell: RR {c['risk_ratio_vs_pooled']:.3f} "
              f"sim p {c['simulation_p_one_sided']:.4f} {c['label']}")
ADMISSIBLE = ctrl_over and ctrl_surv
print(f"A4 admissible: {ADMISSIBLE}")

# ------------------------------------------------------------------- the run
print()
print("=" * 70)
print("A4 the sweep as registered")
print("=" * 70)
cells = sweep("real")
adj = adjudicate(cells)
for k, v in adj.items():
    if k != "min_cell":
        print(f"  {k}: {v}")
mc = adj["min_cell"]
print(f"  minimum pooled RR cell: {mc['k']}/{mc['n']} = {mc['share']:.3f} "
      f"against pooled {mc['control_pooled']:.3f}, RR "
      f"{mc['rr_pooled']:.3f}, Newcombe "
      f"{mc['newcombe'][0]:+.3f} ({mc['newcombe'][1]:+.3f} to "
      f"{mc['newcombe'][2]:+.3f}), sim p {mc['sim_p']:.4f}")
print(f"  {mc['label']}")

# the missing sector dimension, reported separately as the register requires
sec = [c for c in cells if c["matching"] == "sector_matched_events"
       and c["n"] >= MIN_N]
if sec:
    smin = min(sec, key=lambda c: c["risk_ratio_vs_pooled"])
    print(f"  sector-matched-events cells (n >= 30): {len(sec)}; min pooled RR "
          f"{smin['risk_ratio_vs_pooled']:.3f} at {smin['k']}/{smin['n']}")

fire_over = (adj["min_pooled_rr"] < 1.30
             or adj["cells_newcombe_covering_zero"] > 0
             or adj["cells_sim_p_above_0.05"] > 0)
fire_weak = 1.30 <= adj["min_pooled_rr"] < 1.60
certified = adj["all_cells_rr_ge_1.60"] and adj["cells_sim_p_at_or_above_0.01"] == 0
verdict = ("OVERTURNED" if fire_over else
           ("WEAKENED" if fire_weak else
            ("SURVIVES" if certified else "WEAKENED")))
print()
print(f"A4 VERDICT: {verdict}")

out = {"admissible": ADMISSIBLE, "dimensions": {k: list(map(str, v))
                                                for k, v in SIL_DIMS.items()},
       "cardinality": card, "n_reported": len(REPORTED),
       "controls": {"overturned": adj_over, "survives": adj_surv,
                    "overturned_passes": bool(ctrl_over),
                    "survives_passes": bool(ctrl_surv)},
       "adjudication": adj,
       "sector_matched_cells": len(sec),
       "verdict": verdict,
       "all_cells": [{k: c[k] for k in
                      ["label", "k", "n", "share", "control_pooled",
                       "control_mean", "risk_ratio_vs_pooled",
                       "risk_ratio_vs_mean", "newcombe_diff_vs_pooled",
                       "simulation_p_one_sided"]} for c in cells]}
json.dump(out, open(Path(__file__).resolve().parent / "_a4.json", "w"),
          indent=2, default=str)
