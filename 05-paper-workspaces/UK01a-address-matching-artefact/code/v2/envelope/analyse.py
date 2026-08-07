#!/usr/bin/env python3
"""Summaries for the write-up, read off cells.jsonl."""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = [json.loads(l) for l in open(HERE / "cells.jsonl")]
ok = [r for r in rows if r.get("status") == "ok" and "F" in r and "A" in r]
print(f"cells written {len(rows)}, usable {len(ok)}")

DIMS = ["D_threshold", "D_outcome", "D_sic_missing", "D_intensity",
        "D_interact", "D_vintage_fe", "D_conc_key"]
BASE = {"D_threshold": 5, "D_outcome": "open_insolvency", "D_sic_missing": True,
        "D_intensity": False, "D_interact": False, "D_vintage_fe": "none",
        "D_conc_key": "reg_addr_key"}


def norm(c):
    d = dict(c)
    d["D_threshold"] = int(d["D_threshold"])
    for k in ("D_sic_missing", "D_intensity", "D_interact"):
        if isinstance(d[k], str):
            d[k] = d[k] == "True"
    return d


for r in ok:
    r["c"] = norm(r["cell"])


def show(label, sub):
    if not sub:
        print(f"\n{label}: EMPTY")
        return
    f = sorted(sub, key=lambda r: r["F"]["or"])
    a = sorted(sub, key=lambda r: r["A"]["or"])
    print(f"\n{label}  ({len(sub)} cells)")
    print(f"  band F  min {f[0]['F']['or']:.4f}  [{f[0]['F']['ci_low']:.4f},"
          f"{f[0]['F']['ci_high']:.4f}] p={f[0]['F']['p']:.2e} "
          f"n={f[0]['n']} ev={f[0]['events']}")
    print(f"          at {f[0]['label']}")
    print(f"  band F  max {f[-1]['F']['or']:.4f}  [{f[-1]['F']['ci_low']:.4f},"
          f"{f[-1]['F']['ci_high']:.4f}] p={f[-1]['F']['p']:.2e}")
    print(f"          at {f[-1]['label']}")
    print(f"  band A  min {a[0]['A']['or']:.4f}   at {a[0]['label']}")
    print(f"  band A  max {a[-1]['A']['or']:.4f}  [{a[-1]['A']['ci_low']:.4f},"
          f"{a[-1]['A']['ci_high']:.4f}] p={a[-1]['A']['p']:.2e} "
          f"n={a[-1]['n']} ev={a[-1]['events']}")
    print(f"          at {a[-1]['label']}")
    nF = sum(1 for r in sub if r["F"]["ci_low"] <= 1.0)
    nA = sum(1 for r in sub if r["A"]["ci_high"] >= 1.0)
    print(f"  cells whose band F clustered interval covers 1.0: {nF}/{len(sub)}")
    print(f"  cells whose band A clustered interval covers 1.0: {nA}/{len(sub)}")
    print(f"  cells with band F below the published 1.380 CI floor: "
          f"{sum(1 for r in sub if r['F']['or'] < 1.380)}/{len(sub)}")
    print(f"  cells with band F below Table 13's published low 1.906: "
          f"{sum(1 for r in sub if r['F']['or'] < 1.906)}/{len(sub)}")
    print(f"  cells with band A above Table 13's published high 0.574: "
          f"{sum(1 for r in sub if r['A']['or'] > 0.574)}/{len(sub)}")


show("WHOLE CERTIFIED SPACE", ok)
show("AT THE PUBLISHED CUT N=5 ONLY", [r for r in ok if r["c"]["D_threshold"] == 5])

# one-at-a-time star through the published base cell
star = [r for r in ok
        if sum(1 for k in DIMS if r["c"][k] != BASE[k]) <= 1]
show("ONE-AT-A-TIME STAR THROUGH THE PUBLISHED CELL", star)

print("\nMARGINAL band F range by dimension (over the whole space)")
for d in DIMS:
    lv = sorted({r["c"][d] for r in ok}, key=str)
    for v in lv:
        s = [r["F"]["or"] for r in ok if r["c"][d] == v]
        print(f"  {d:16s} {str(v):18s} n={len(s):3d}  "
              f"min {min(s):.4f}  med {sorted(s)[len(s)//2]:.4f}  max {max(s):.4f}")

base = [r for r in ok if r["c"] == BASE]
if base:
    b = base[0]
    print(f"\nBASE CELL  F={b['F']['or']:.5f} [{b['F']['ci_low']:.4f},"
          f"{b['F']['ci_high']:.4f}] p={b['F']['p']:.3e}  "
          f"A={b['A']['or']:.5f} [{b['A']['ci_low']:.4f},{b['A']['ci_high']:.4f}] "
          f"p={b['A']['p']:.3e}  n={b['n']} ev={b['events']}")
