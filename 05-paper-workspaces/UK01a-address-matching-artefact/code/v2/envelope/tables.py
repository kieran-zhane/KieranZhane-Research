#!/usr/bin/env python3
"""Markdown fragments for attacks/ENVELOPE-CHECK.md."""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = [json.loads(l) for l in open(HERE / "cells.jsonl")]
DIMS = ["D_threshold", "D_outcome", "D_sic_missing", "D_intensity",
        "D_interact", "D_vintage_fe", "D_conc_key"]
BASE = {"D_threshold": 5, "D_outcome": "open_insolvency", "D_sic_missing": True,
        "D_intensity": False, "D_interact": False, "D_vintage_fe": "none",
        "D_conc_key": "reg_addr_key"}
SHORT = {"D_threshold": "N", "D_outcome": "outcome", "D_sic_missing": "SIC-missing",
         "D_intensity": "intensity", "D_interact": "interaction",
         "D_vintage_fe": "vintage FE", "D_conc_key": "concentration key"}


def norm(c):
    d = dict(c)
    d["D_threshold"] = int(d["D_threshold"])
    for k in ("D_sic_missing", "D_intensity", "D_interact"):
        if isinstance(d[k], str):
            d[k] = d[k] == "True"
    return d


ok = [r for r in rows if r.get("status") == "ok" and "F" in r and "A" in r]
for r in ok:
    r["c"] = norm(r["cell"])


def cellstr(c):
    return ", ".join(f"{SHORT[k]}={c[k]}" for k in DIMS)


def line(r, band):
    t = r[band]
    return (f"{t['or']:.3f} ({t['ci_low']:.3f} to {t['ci_high']:.3f}, "
            f"p = {t['p']:.2g}), n = {r['n']:,}, {r['events']:,} events")


def block(name, sub):
    f = sorted(sub, key=lambda r: r["F"]["or"])
    a = sorted(sub, key=lambda r: r["A"]["or"])
    print(f"\n### {name}  ({len(sub)} cells)\n")
    print(f"| | value | winning cell |")
    print(f"|---|---|---|")
    print(f"| band F **minimum** | {line(f[0], 'F')} | {cellstr(f[0]['c'])} |")
    print(f"| band F maximum | {line(f[-1], 'F')} | {cellstr(f[-1]['c'])} |")
    print(f"| band A minimum | {line(a[0], 'A')} | {cellstr(a[0]['c'])} |")
    print(f"| band A **maximum** | {line(a[-1], 'A')} | {cellstr(a[-1]['c'])} |")
    print()
    print(f"- band F interval covers 1.0 in **{sum(1 for r in sub if r['F']['ci_low'] <= 1.0)} of {len(sub)}** cells")
    print(f"- band A interval covers 1.0 in **{sum(1 for r in sub if r['A']['ci_high'] >= 1.0)} of {len(sub)}** cells")
    print(f"- band F point estimate below the published 1.380 interval floor in **{sum(1 for r in sub if r['F']['or'] < 1.380)} of {len(sub)}** cells")
    print(f"- band F below the lowest published robustness value 1.906 (Table 13 M1r) in **{sum(1 for r in sub if r['F']['or'] < 1.906)} of {len(sub)}** cells")
    print(f"- band A above the highest published robustness value 0.574 (Table 13 M5) in **{sum(1 for r in sub if r['A']['or'] > 0.574)} of {len(sub)}** cells")


block("Whole certified space", ok)
block("Holding the published cut N = 5 fixed", [r for r in ok if r["c"]["D_threshold"] == 5])
star = [r for r in ok if sum(1 for k in DIMS if r["c"][k] != BASE[k]) <= 1]
block("One-at-a-time star through the published cell", star)

print("\n### Marginal band F range by dimension, over the whole space\n")
print("| dimension | level | cells | min | median | max |")
print("|---|---|---:|---:|---:|---:|")
for d in DIMS:
    for v in sorted({r["c"][d] for r in ok}, key=str):
        s = sorted(r["F"]["or"] for r in ok if r["c"][d] == v)
        print(f"| {SHORT[d]} | {v} | {len(s)} | {s[0]:.3f} | {s[len(s)//2]:.3f} "
              f"| {s[-1]:.3f} |")

b = [r for r in ok if r["c"] == BASE][0]
print(f"\nBASE CELL: band F {line(b,'F')}; band A {line(b,'A')}")
