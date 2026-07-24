"""UK-39 G1 anchor: the Freddie SFLLD field-population matrix by calendar year.

For every performance-file field, count populated (non-blank) loan-months per
calendar year, streamed across a spread of origination vintages so that every
calendar year 2000-2025 carries at-risk loan-months from multiple cohorts. This
is the paper's Table 1 anchor: fields born mid-window (borrower assistance
2014, payment deferral 2016, estimated LTV 2017 per Stage-0) manufacture
apparent structural change at their birth dates, and the full matrix documents
every such birth with counts rather than two examples.

Design notes:
- One vintage per origination year (Q3 where available) keeps IO bounded
  (~26 quarters instead of 107) while covering every calendar year with several
  cohorts at different loan ages; birth dates are CALENDAR facts, so any cohort
  observed through a birth date exhibits it. The vintage subset is recorded in
  the output for the manuscript's methods note.
- All 32 performance fields are counted; blank-after-strip counts as absent.
- Deterministic; no sampling (full files, streamed in chunks).
Output: results/freddie_field_matrix.json + a printed birth-year summary.
"""
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

import pandas as pd

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
sys.path.insert(0, str(ROOT / "05-paper-workspaces/_shared-credit-data/code"))
import gse_freddie as gf  # noqa: E402

OUT = ROOT / "05-paper-workspaces/UK39-field-birthdays/results"
OUT.mkdir(parents=True, exist_ok=True)
FREDDIE = ROOT / "02-datasets/Freddie Data"
CHUNK = 1_500_000
t0 = time.time()

pairs = {q.key: q for q in gf.discover_files(FREDDIE)}
picks = []
for yr in range(1999, 2026):
    for q in ("Q3", "Q1", "Q2", "Q4"):
        k = f"{yr}{q}"
        if k in pairs:
            picks.append(k)
            break
print(f"vintages: {len(picks)} ({picks[0]}..{picks[-1]})", flush=True)

pop = defaultdict(lambda: defaultdict(int))   # field -> year -> populated count
tot = defaultdict(int)                        # year -> loan-months observed
for key in picks:
    ref = pairs[key].performance
    n = 0
    for chunk in pd.read_csv(
            gf._open_text(ref), sep="|", header=None,
            names=gf.PERFORMANCE_COLUMNS, dtype=str, na_filter=False,
            engine="c", chunksize=CHUNK):
        yr = pd.to_numeric(chunk["monthly_reporting_period"],
                           errors="coerce") // 100
        yr = yr.astype("Int64")
        ok = yr.notna()
        yv = yr[ok].astype(int)
        for y, cnt in yv.value_counts().items():
            tot[int(y)] += int(cnt)
        for col in gf.PERFORMANCE_COLUMNS:
            filled = ok & (chunk[col].str.strip() != "")
            fy = yr[filled].astype(int)
            for y, cnt in fy.value_counts().items():
                pop[col][int(y)] += int(cnt)
        n += len(chunk)
    print(f"[{key}] {n:,} rows  ({time.time()-t0:.0f}s)", flush=True)

years = sorted(tot)
births = {}
for col in gf.PERFORMANCE_COLUMNS:
    series = {y: pop[col].get(y, 0) for y in years}
    first = next((y for y in years if series[y] > 0), None)
    # share of observed loan-months populated, per year
    share = {y: (series[y] / tot[y] if tot[y] else 0.0) for y in years}
    births[col] = {"first_populated_year": first,
                   "populated_by_year": series, "share_by_year": share}

with open(OUT / "freddie_field_matrix.json", "w") as f:
    json.dump({"vintages": picks, "loan_months_by_year": dict(tot),
               "fields": births}, f, indent=1)

print("\n=== field birth summary (first year with any population) ===")
obs_start = years[0]
for col in gf.PERFORMANCE_COLUMNS:
    b = births[col]["first_populated_year"]
    tag = "" if b in (None, obs_start) else "   <-- MID-WINDOW BIRTH"
    print(f"  {col:42} {b}{tag}")
print(f"\nDONE in {round(time.time()-t0, 1)}s -> results/freddie_field_matrix.json",
      flush=True)
