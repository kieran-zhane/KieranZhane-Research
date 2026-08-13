#!/usr/bin/env python3
"""Evaluate the band F and band A odds ratios over every admissible cell."""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import evaluator as E                                            # noqa: E402
import space as S                                                # noqa: E402

OUT = HERE / "cells.jsonl"
BASE = {"D_threshold": 5, "D_outcome": "open_insolvency", "D_sic_missing": True,
        "D_intensity": False, "D_interact": False, "D_vintage_fe": "none",
        "D_conc_key": "reg_addr_key"}

sp = S.build().build()
print(sp.summary()[:1200], flush=True)
print(f"\n{len(sp.cells)} admissible cells\n", flush=True)

# ---------------------------------------------------------------------------
# Resumption. Each cell is a cluster-robust logit on about 100k rows and costs
# roughly 190 seconds, so a full pass over the 360 admissible cells runs about
# nineteen hours. evaluator._CACHE makes the second band free WITHIN a process
# but dies with it: an earlier run reached cell 108 after 5h46m and lost all of
# it. cells.jsonl is the durable copy, so it is now read back into the
# evaluator's cache before anything is fitted and appended to thereafter. A
# killed run costs only the cell it was in the middle of.
# ---------------------------------------------------------------------------
seen = {}
if OUT.exists():
    restored = 0
    for line in OUT.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue          # a torn final line from a killed run
        cell, label = rec.get("cell"), rec.get("label")
        if not cell or not label or label in seen:
            continue
        r = {k: v for k, v in rec.items() if k not in ("cell", "label")}
        try:
            key = E._key(cell) + ("premises_key", None)
        except (KeyError, TypeError, ValueError):
            continue          # a record from an older, differently shaped space
        E._CACHE[key] = r
        seen[label] = True
        restored += 1
    print(f"resumed {restored} cell(s) from {OUT.name}; "
          f"{len(sp.cells) - restored} left to fit\n", flush=True)

fh = open(OUT, "a")
t0 = time.time()


def stat(band):
    def f(cell):
        r = E.run(cell)
        k = cell.label()
        if k not in seen:
            seen[k] = True
            rec = {"cell": cell.as_dict(), "label": k, **r}
            fh.write(json.dumps(rec, default=str) + "\n")
            fh.flush()
            print(f"  [{len(seen):>3}/{len(sp.cells)}  {time.time()-t0:6.0f}s] "
                  f"{k}  n={r.get('n')} ev={r.get('events')} "
                  f"F={r.get('F', {}).get('or')} A={r.get('A', {}).get('or')}",
                  flush=True)
        if r.get("status") != "ok" or band not in r:
            return None
        return r[band]["or"]
    return f


resF = sp.extremes(stat("F"))
resA = sp.extremes(stat("A"))
fh.close()

print("\n" + "=" * 78)
print(resF.report(title="UK-1a band F odds ratio (filtered join)",
                  direction="min", base_cell=BASE))
print("\n" + "=" * 78)
print(resA.report(title="UK-1a band A odds ratio (filtered join)",
                  direction="max", base_cell=BASE))
print("\n" + "=" * 78)
print(sp.limitations())

with open(HERE / "extremes.json", "w") as f:
    json.dump({"band_F": resF.to_json(base_cell=BASE),
               "band_A": resA.to_json(base_cell=BASE),
               "counts": sp.counts(),
               "space": sp.to_json()}, f, indent=1, default=str)
print(f"\nwrote extremes.json  ({time.time()-t0:.0f}s total)")
