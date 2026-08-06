"""A1 preliminaries: derive the candidate space programmatically, check that the
fast solver reproduces the published estimator, and count admissible cells.

No dimension value is typed by hand: D1 comes from the specification registries
in code/04_attack.py and code/06_redteam_fixes.py, D2 from the assembled panel,
D3 from a regex over code/*.py, D4 to D6 from deciles of bank-level medians.
"""

import json
import os
import re
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2common as V  # noqa: E402

p = V.load_panel()
MIX, QUALITY = V.control_blocks(p)
print(f"panel {len(p):,} bank-quarters, {p.LEI_Code.nunique()} banks, "
      f"{p.Period.nunique()} quarters")

# ---------------------------------------------------------- solver equivalence
r_fast, k_f, _ = V.residualise(p, "s2_share", MIX + QUALITY, fast=True)
r_slow, k_s, _ = V.residualise(p, "s2_share", MIX + QUALITY, fast=False)
vc_f = V.variance_components(p.LEI_Code.to_numpy(), r_fast, k_f)
vc_s = V.variance_components(p.LEI_Code.to_numpy(), r_slow, k_s)
print(f"solver check S3: gelsy lambda {vc_f['style_share']:.6f} vs gelsd "
      f"{vc_s['style_share']:.6f}; max |resid diff| = {np.abs(r_fast - r_slow).max():.2e}")
assert abs(vc_f["style_share"] - vc_s["style_share"]) < 1e-9

t0 = time.time()
for _ in range(20):
    V.residualise(p, "s2_share", MIX + QUALITY, fast=True)
print(f"  one S3 first stage on the full panel: {(time.time()-t0)/20*1000:.1f} ms")

# ------------------------------------------------------------------- D1 specs
src = ""
for fn in ("04_attack.py", "06_redteam_fixes.py"):
    with open(os.path.join(V.CODE, fn)) as f:
        src += f.read()
registry = {}
for m in re.finditer(r'spec\(\s*(?:p|sub\d?|p_w|sub)\s*,\s*"(S\d[a-z]?)[^"]*"\s*,\s*'
                     r'([A-Za-z_ +]+)\s*(?:,\s*(\[[^\]]*\]))?\s*\)', src):
    tag, ctrl, extra = m.group(1), m.group(2).strip(), m.group(3)
    registry.setdefault(tag, (ctrl, extra))
for m in re.finditer(r'"(S\d)":\s*\{"controls":\s*([A-Za-z_ +]+?),\s*"extra":\s*'
                     r'(None|\[[^\]]*\])', src):
    registry.setdefault(m.group(1), (m.group(2).strip(), m.group(3)))
print("\nD1 first-stage registry discovered in code/:")
BLOCKS = {"MIX": set(MIX), "QUALITY": set(QUALITY), "DILUTION": {"w_dilutive"}, "[]": set()}
d1 = []
for tag, (ctrl, extra) in sorted(registry.items()):
    names = set()
    for tok in [t.strip() for t in ctrl.split("+")]:
        names |= BLOCKS.get(tok, set())
    superset = names >= (set(MIX) | set(QUALITY))
    print(f"  {tag:<4} controls={ctrl:<15} extra={extra} n={len(names):3d} "
          f"superset_of_portfolio_union_quality={superset}")
    if superset:
        d1.append({"tag": tag, "controls": ctrl,
                   "extra": None if extra in (None, "None") else ["NSA"]})
print(f"  D1 retained: {[d['tag'] for d in d1]}")

# ------------------------------------------------------------------ D2 T_i set
Ti = p.groupby("LEI_Code").size()
d2 = sorted(int(x) for x in Ti.unique())
print(f"\nD2 support of T_i ({len(d2)} values): {d2}")

# -------------------------------------------------------------- D3 tail frac
d3 = V.discover_tail_fractions(V.CODE)
print(f"D3 tail fractions discovered by regex over code/*.py: {d3}")

# ------------------------------------------------------- D4, D5, D6 bank cuts
DEC = [round(0.1 * i, 1) for i in range(10)]
bank_book = p.groupby("LEI_Code")["gca_tot"].median()
bank_core = p.groupby("LEI_Code")["w_core"].median()
bank_scope = p.groupby("LEI_Code")["scope_ratio_oth_vs_cre"].median()
d4 = [float(bank_book.quantile(q)) for q in DEC]
d5 = [float(bank_core.quantile(q)) for q in DEC]
d6 = [float(bank_scope.quantile(q)) for q in DEC]
print(f"D4 loan-book deciles (EUR m): {[round(x) for x in d4]}")
print(f"D5 core-lending deciles     : {[round(x, 4) for x in d5]}")
print(f"D6 scope-purity deciles     : {[round(x, 4) for x in d6]}")

# ------------------------------------------------------------- admissibility
n_cells = len(d1) * len(d2) * len(d3) * len(d4) * len(d5) * len(d6)
adm = 0
seen = set()
for t in d2:
    for b in d4:
        for c in d5:
            for s in d6:
                keep = Ti[(Ti >= t)].index
                keep = keep.intersection(bank_book[bank_book >= b].index)
                keep = keep.intersection(bank_core[bank_core >= c].index)
                keep = keep.intersection(bank_scope[bank_scope >= s].index)
                sub = p[p.LEI_Code.isin(keep)]
                if len(sub) == 0:
                    continue
                ti2 = sub.groupby("LEI_Code").size()
                nb = int((ti2 >= 4).sum())
                nobs = int(len(sub))
                if nb >= 50 and nobs >= 500:
                    adm += 1
                    seen.add(tuple(sorted(keep)))
print(f"\nfull cross product: {n_cells:,} cells "
      f"({len(d1)} x {len(d2)} x {len(d3)} x {len(d4)} x {len(d5)} x {len(d6)})")
print(f"admissible sample cuts (D2 x D4 x D5 x D6): {adm:,} of "
      f"{len(d2)*len(d4)*len(d5)*len(d6):,}; distinct bank sets: {len(seen):,}")
print(f"admissible cells overall: {adm * len(d1) * len(d3):,}")

out = {"d1": d1, "d2": d2, "d3": d3, "d4": d4, "d5": d5, "d6": d6,
       "deciles": DEC, "n_cells_full_cross": n_cells,
       "n_admissible_sample_cuts": adm,
       "n_distinct_bank_sets": len(seen),
       "n_admissible_cells": adm * len(d1) * len(d3),
       "solver_check": {"gelsy": vc_f["style_share"], "gelsd": vc_s["style_share"]}}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "grid.json"), "w") as f:
    json.dump(out, f, indent=2)
print("wrote grid.json")
