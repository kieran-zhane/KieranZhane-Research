"""Merge the Freddie prep shards into results/v2_prep_freddie.json."""
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
OUT = ROOT / "05-paper-workspaces/UK39-field-birthdays/results"

nparts = int(sys.argv[1])
parts = []
for i in range(nparts):
    p = OUT / f"v2_prep_freddie_part{i}.json"
    if not p.exists():
        raise SystemExit(f"missing shard {p}")
    parts.append(json.loads(p.read_text()))

fields = parts[0]["fields"]
first, rows = {}, {}
tot = defaultdict(int)
pop = {c: defaultdict(int) for c in fields}
for pr in parts:
    assert pr["fields"] == fields
    first.update(pr["first_populated_month_by_vintage"])
    rows.update(pr["rows_by_vintage"])
    for m, v in pr["loan_months_by_month"].items():
        tot[m] += v
    for c, d in pr["populated_by_month"].items():
        for m, v in d.items():
            pop[c][m] += v

months = sorted(tot)
out = {"seed": 0, "n_vintages": len(first), "vintages": sorted(first),
       "fields": fields,
       "vintage_origination_month_rule":
           "first month of the origination quarter of the vintage key",
       "first_populated_month_by_vintage": first,
       "rows_by_vintage": rows, "months": months,
       "loan_months_by_month": {m: tot[m] for m in months},
       "populated_by_month": {c: {m: pop[c].get(m, 0) for m in months}
                              for c in fields},
       "total_rows": sum(rows.values()),
       "shard_elapsed_s": [p["elapsed_s"] for p in parts]}
with open(OUT / "v2_prep_freddie.json", "w") as f:
    json.dump(out, f)
print("merged", out["n_vintages"], "vintages,", out["total_rows"], "rows,",
      len(months), "months")
