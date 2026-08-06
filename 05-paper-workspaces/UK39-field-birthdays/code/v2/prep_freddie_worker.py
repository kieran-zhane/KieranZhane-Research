"""UK-39 v2 prep worker: one stripe of the Freddie vintage list.

Same computation as prep_freddie.py, sharded by vintage so the 107 vintages of
the directory listing can be streamed in parallel. Deterministic: the shard
assignment is keys[i::n] over the sorted directory listing, and every statistic
is an integer count or a minimum, so the merge is order-free.

Usage: prep_freddie_worker.py PART N_PARTS
"""
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
sys.path.insert(0, str(ROOT / "05-paper-workspaces/_shared-credit-data/code"))
import gse_freddie as gf  # noqa: E402

OUT = ROOT / "05-paper-workspaces/UK39-field-birthdays/results"
FREDDIE = ROOT / "02-datasets/Freddie Data"
CHUNK = 750_000
COLS = list(gf.PERFORMANCE_COLUMNS)
NC = len(COLS)
BIG = 999912

part, nparts = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time()
pairs = {q.key: q for q in gf.discover_files(FREDDIE)}
keys = sorted(pairs)[part::nparts]
print(f"worker {part}/{nparts}: {len(keys)} vintages", flush=True)

first_month, rows_by_vintage = {}, {}
month_pop = defaultdict(lambda: np.zeros(NC, dtype=np.int64))
month_tot = defaultdict(int)

for key in keys:
    ref = pairs[key].performance
    if ref is None:
        continue
    best = np.full(NC, BIG, dtype=np.int64)
    n = 0
    for chunk in pd.read_csv(
            gf._open_text(ref), sep="|", header=None, names=COLS,
            dtype=str, na_filter=False, engine="c", chunksize=CHUNK):
        mp = pd.to_numeric(chunk["monthly_reporting_period"], errors="coerce")
        ok = mp.notna().to_numpy()
        mcode = mp.fillna(0).astype(np.int64).to_numpy()
        mok = mcode[ok]
        codes, uniq = pd.factorize(mok, sort=True)
        nu = len(uniq)
        for u, c in zip(uniq, np.bincount(codes, minlength=nu)):
            month_tot[int(u)] += int(c)
        for i, col in enumerate(COLS):
            v = chunk[col].to_numpy()
            m_ok = ((v != "") & (v != " "))[ok]
            if not m_ok.any():
                continue
            cnt = np.bincount(codes[m_ok], minlength=nu)
            nz = cnt > 0
            for u, c in zip(uniq[nz], cnt[nz]):
                month_pop[int(u)][i] += int(c)
            mn = mok[m_ok].min()
            if mn < best[i]:
                best[i] = mn
        n += len(chunk)
    first_month[key] = {c: (None if best[i] == BIG else int(best[i]))
                        for i, c in enumerate(COLS)}
    rows_by_vintage[key] = n
    print(f"[{key}] {n:,} rows ({time.time()-t0:.0f}s)", flush=True)

months = sorted(month_tot)
out = {"part": part, "nparts": nparts, "vintages": keys, "fields": COLS,
       "first_populated_month_by_vintage": first_month,
       "rows_by_vintage": rows_by_vintage,
       "loan_months_by_month": {str(m): int(month_tot[m]) for m in months},
       "populated_by_month": {c: {str(m): int(month_pop[m][i]) for m in months
                                  if month_pop[m][i]}
                              for i, c in enumerate(COLS)},
       "elapsed_s": round(time.time() - t0, 1)}
with open(OUT / f"v2_prep_freddie_part{part}.json", "w") as f:
    json.dump(out, f)
print(f"worker {part} DONE {out['elapsed_s']}s", flush=True)
