"""A3. The derived cut space for the deterioration null.

Registered in attacks/ATTACK-REGISTER-V2.md Part 3 A3. The candidate space is
enumerated programmatically from the pipeline's parameter surface (cells.DIMS,
read off code/common.py and code/9x_redteam_fixes.py), never listed by hand.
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
from cells import (DIMS, cell_label, corporate_groups,        # noqa: E402
                   eval_cell, event_rows)

MIN_N = 20          # fixed in the register before the sweep ran
REPORTED = [
    dict(metric="avg_days"), dict(metric="pct_late"),
    dict(metric="avg_days", cutoff="event"),
    dict(metric="pct_late", cutoff="event"),
    dict(metric="avg_days", demeaned=True),
    dict(metric="pct_late", demeaned=True),
    dict(metric="avg_days", matching="sector_matched_events"),
    dict(metric="avg_days", activity="active_365"),
    dict(metric="pct_late", activity="active_365"),
    dict(metric="avg_days", validity="strict"),
    dict(metric="pct_late", validity="strict"),
    dict(metric="avg_days", dedup="group_first"),
    dict(metric="avg_days", matching="baseline_tercile"),
    dict(metric="pct_late", matching="baseline_tercile"),
]
BASE = dict(metric="avg_days", cutoff="last_filing", demeaned=False,
            pool="poolC_repaired", validity="presence", dedup="entity",
            matching="cohort_sector", activity="all")


def reported_labels():
    out = set()
    for r in REPORTED:
        c = dict(BASE)
        c.update(r)
        out.add(cell_label(c))
    return out


def sweep(prep, groups, evd, d_shift=None, permute=None, tag=""):
    sc, blk = {}, {}
    keys = list(DIMS)
    cells = []
    t0 = time.time()
    for combo in itertools.product(*[DIMS[k] for k in keys]):
        cell = dict(zip(keys, combo))
        r = eval_cell(prep, cell, groups, evd, sc, blk, d_shift=d_shift,
                      permute=permute)
        r["label"] = cell_label(cell)
        r.update({k: cell[k] for k in keys})
        cells.append(r)
    print(f"  [{tag}] {len(cells)} cells in {time.time() - t0:.0f}s")
    return cells


def adjudicate(cells, reported):
    big = [c for c in cells if c["n"] >= MIN_N]
    prim = [c for c in big if c["metric"] == "avg_days"]
    a_lo = [c for c in prim if c["wilson_lo"] > 0.5]
    a_hi = [c for c in prim if c["wilson_hi"] < 0.5]
    b = [c for c in big if c["share"] > 0.636]
    mx = max(big, key=lambda c: c["share"])
    return {
        "n_cells": len(cells), "n_cells_n_ge_20": len(big),
        "primary_cells_n_ge_20": len(prim),
        "cond_a_lower_bound_above_half": len(a_lo),
        "cond_a_upper_bound_below_half": len(a_hi),
        "cond_a_examples": [c["label"] for c in (a_lo + a_hi)[:5]],
        "cond_b_cells_above_0.636": len(b),
        "cond_b_examples": [{"label": c["label"], "k": c["k"], "n": c["n"],
                             "share": c["share"],
                             "wilson": [c["wilson_lo"], c["wilson_hi"]],
                             "binom_p": c["binom_p"]}
                            for c in sorted(b, key=lambda x: -x["share"])[:8]],
        "max_cell": {"label": mx["label"], "k": mx["k"], "n": mx["n"],
                     "share": mx["share"],
                     "wilson": [mx["wilson_lo"], mx["wilson_hi"]],
                     "binom_p": mx["binom_p"]},
        "max_cell_is_reported": mx["label"] in reported,
        "primary_share_range": [min(c["share"] for c in prim),
                                max(c["share"] for c in prim)],
        "all_share_range": [min(c["share"] for c in big),
                            max(c["share"] for c in big)],
    }


prep = load_prep()
groups, evd, _ = corporate_groups(prep)
reported = reported_labels()
card = int(np.prod([len(v) for v in DIMS.values()]))
print("=" * 70)
print("A3 derived candidate space")
print("=" * 70)
for k, v in DIMS.items():
    print(f"  {k}: {v}")
print(f"  cardinality {card} against {len(REPORTED)} reported cuts "
      f"({card / len(REPORTED):.0f}x)")

# ---------------------------------------------------------- positive controls
print()
print("=" * 70)
print("A3 positive controls")
print("=" * 70)
sc0, blk0 = {}, {}
rows0 = event_rows(prep, BASE, sc0, blk0)
elig = sorted(r["num_norm"] for r in rows0)
rng = np.random.default_rng(SEED)
seeded12 = set(rng.choice(np.array(elig), size=12, replace=False).tolist())
d_shift = {n: 12.0 for n in seeded12}
print(f"OVERTURNED control: +12.0 added to the final value of 12 of "
      f"{len(elig)} eligible failed reporters")
cells_over = sweep(prep, groups, evd, d_shift=d_shift, tag="overturned control")
adj_over = adjudicate(cells_over, reported)
base_over = [c for c in cells_over if c["label"] == cell_label(BASE)][0]
prim_over = [c for c in cells_over
             if c["metric"] == "avg_days" and c["n"] >= MIN_N]
maj = sum(c["wilson_lo"] > 0.5 for c in prim_over) / len(prim_over)
ctrl_over = (base_over["wilson_lo"] > 0.5) and maj > 0.5
print(f"  base cell {base_over['k']}/{base_over['n']} = {base_over['share']:.3f}"
      f" (Wilson lower {base_over['wilson_lo']:.3f}); primary cells clearing "
      f"one half: {maj:.1%} -> control returns OVERTURNED = {ctrl_over}")

perm = {n: float(u) for n, u in
        zip(sorted(r["num_norm"] for r in prep.events),
            np.random.default_rng(SEED).random(len(prep.events)))}
print("SURVIVES control: failed and control labels permuted within each "
      "matched set (SEED=0)")
cells_surv = sweep(prep, groups, evd, permute=perm, tag="survives control")
adj_surv = adjudicate(cells_surv, reported)
base_surv = [c for c in cells_surv if c["label"] == cell_label(BASE)][0]
prim_surv = [c for c in cells_surv
             if c["metric"] == "avg_days" and c["n"] >= MIN_N]
frac_clear = (sum(c["wilson_lo"] > 0.5 or c["wilson_hi"] < 0.5
                  for c in prim_surv) / len(prim_surv))
ctrl_surv = (not (base_surv["wilson_lo"] > 0.5 or base_surv["wilson_hi"] < 0.5)
             and frac_clear <= 0.05)
print(f"  base cell {base_surv['k']}/{base_surv['n']} = "
      f"{base_surv['share']:.3f}; primary cells excluding one half: "
      f"{frac_clear:.1%} -> control returns SURVIVES = {ctrl_surv}")
ADMISSIBLE = ctrl_over and ctrl_surv
print(f"A3 admissible: {ADMISSIBLE}")

# ------------------------------------------------------------------- the run
print()
print("=" * 70)
print("A3 the sweep as registered")
print("=" * 70)
cells = sweep(prep, groups, evd, tag="real")
adj = adjudicate(cells, reported)
for k, v in adj.items():
    if k not in ("cond_b_examples", "cond_a_examples"):
        print(f"  {k}: {v}")
print("  cells above 0.636 (top 8):")
for c in adj["cond_b_examples"]:
    print(f"    {c['share']:.3f} {c['k']}/{c['n']} Wilson "
          f"{c['wilson'][0]:.3f}-{c['wilson'][1]:.3f} p={c['binom_p']:.3f} "
          f"{c['label']}")

fire_a = (adj["cond_a_lower_bound_above_half"] > 0
          or adj["cond_a_upper_bound_below_half"] > 0)
fire_b = adj["cond_b_cells_above_0.636"] > 0
fire_c = (card >= 4 * len(REPORTED)) and not adj["max_cell_is_reported"]
verdict = ("OVERTURNED" if (fire_a or fire_b)
           else ("WEAKENED" if fire_c else "SURVIVES"))
print()
print(f"A3 conditions: (a) {fire_a}, (b) {fire_b}, (c) {fire_c}")
print(f"A3 VERDICT: {verdict}")

out = {"admissible": ADMISSIBLE, "dimensions": DIMS, "cardinality": card,
       "n_reported": len(REPORTED),
       "controls": {"overturned": {"base_cell": base_over,
                                   "primary_majority_clearing": maj,
                                   "returns_overturned": bool(ctrl_over)},
                    "survives": {"base_cell": base_surv,
                                 "primary_fraction_excluding_half": frac_clear,
                                 "returns_survives": bool(ctrl_surv)}},
       "adjudication": adj,
       "falsification_fired": {"a": bool(fire_a), "b": bool(fire_b),
                               "c": bool(fire_c)},
       "verdict": verdict,
       "all_cells": [{k: c[k] for k in
                      ["label", "k", "n", "share", "wilson_lo", "wilson_hi",
                       "binom_p"]} for c in cells]}
json.dump(out, open(Path(__file__).resolve().parent / "_a3.json", "w"),
          indent=2, default=str)
