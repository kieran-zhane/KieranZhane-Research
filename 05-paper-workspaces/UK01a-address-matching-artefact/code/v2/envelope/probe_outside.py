#!/usr/bin/env python3
"""Three published arms the AST extractors cannot see, applied to the certified
space's own extreme cells.

  lodged2019  a5_vintage.run_all variant (b): d[d["lodgement_year"] >= 2019].
              A `>=` against an inline literal; no extractor reads it.
  trading     03_analysis M4b: prim[~prim["sic_section"].isin(
              NON_TRADING_CATEGORIES)]. An on/off sample switch with no
              enumerable level set.
  noip        03_analysis M1x: prim[~prim["at_ip_address"]]. Likewise.

These widen the space beyond what the module could certify. Reported separately
so the certified count stays exactly what the tool derived.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import evaluator as E                                            # noqa: E402

cells = [json.loads(l) for l in open(HERE / "cells.jsonl")]
ok = [r for r in cells if r.get("status") == "ok" and "F" in r and "A" in r]
byF = sorted(ok, key=lambda r: r["F"]["or"])
byA = sorted(ok, key=lambda r: r["A"]["or"])
BASE = {"D_threshold": 5, "D_outcome": "open_insolvency", "D_sic_missing": True,
        "D_intensity": False, "D_interact": False, "D_vintage_fe": "none",
        "D_conc_key": "reg_addr_key"}

seeds = {"certified F-min": byF[0]["cell"], "certified F-max": byF[-1]["cell"],
         "certified A-min": byA[0]["cell"], "certified A-max": byA[-1]["cell"],
         "published base cell": BASE}
# de-duplicate identical seed cells, keeping the first name
seen, use = set(), {}
for k, v in seeds.items():
    t = tuple(sorted(v.items()))
    if t not in seen:
        seen.add(t)
        use[k] = v

combos = [None] + ["+".join(c) for r in (1, 2, 3)
                   for c in itertools.combinations(("lodged2019", "trading",
                                                    "noip"), r)]
out = []
for name, cell in use.items():
    cell = {k: (int(v) if k == "D_threshold" else
                (v == "True" if isinstance(v, str) and v in ("True", "False")
                 else v)) for k, v in cell.items()}
    for f in combos:
        r = E.run(cell, extra_filter=f)
        rec = {"seed": name, "filter": f or "(none)", "cell": cell,
               "n": r.get("n"), "events": r.get("events"),
               "status": r.get("status"),
               "F": r.get("F", {}).get("or"), "A": r.get("A", {}).get("or"),
               "F_ci_low": r.get("F", {}).get("ci_low"),
               "F_ci_high": r.get("F", {}).get("ci_high"),
               "F_p": r.get("F", {}).get("p"), "A_p": r.get("A", {}).get("p")}
        out.append(rec)
        print(f"  {name:22s} {rec['filter']:28s} n={rec['n']:>7} "
              f"ev={rec['events']:>5} F={rec['F']} A={rec['A']}", flush=True)

with open(HERE / "probe_outside.json", "w") as fh:
    json.dump(out, fh, indent=1, default=str)
print("wrote probe_outside.json")
