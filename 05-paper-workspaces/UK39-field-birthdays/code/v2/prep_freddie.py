"""UK-39 v2 prep: Freddie SFLLD population history, all vintages, all fields.

Serves A2 (C2), A12 (C12) and the Freddie leg of A3 (C3).

Candidate set derivation: the vintage set is EVERY origination quarter found by
gse_freddie.discover_files on the directory listing of 02-datasets/Freddie Data
(no hand-written list). The field set is the 32 performance columns of the
pinned public file layout, which the files themselves carry without a header.

Emits, for every vintage and every performance field:
  first populated calendar month (YYYYMM), and the loan age in months of that
  month relative to the vintage's origination month (first month of the
  origination quarter).
Emits, pooled over all vintages, the per calendar month populated count of
every field and the per month total loan-month count.

Deterministic. No sampling. Output: results/v2_prep_freddie.json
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
CHUNK = 2_000_000
COLS = list(gf.PERFORMANCE_COLUMNS)
NC = len(COLS)
BIG = 999912

t0 = time.time()
pairs = {q.key: q for q in gf.discover_files(FREDDIE)}
keys = sorted(pairs)
print(f"vintages enumerated from directory listing: {len(keys)}", flush=True)

first_month = {}                       # vintage -> field -> YYYYMM or None
month_pop = defaultdict(lambda: np.zeros(NC, dtype=np.int64))
month_tot = defaultdict(int)
rows_by_vintage = {}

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
        codes, uniq = pd.factorize(mcode[ok], sort=True)
        nu = len(uniq)
        tot_c = np.bincount(codes, minlength=nu)
        for u, c in zip(uniq, tot_c):
            month_tot[int(u)] += int(c)
        for i, col in enumerate(COLS):
            v = chunk[col].to_numpy()
            m_i = (v != "") & (v != " ")
            m_ok = m_i[ok]
            if not m_ok.any():
                continue
            cnt = np.bincount(codes[m_ok], minlength=nu)
            for u, c in zip(uniq[cnt > 0], cnt[cnt > 0]):
                month_pop[int(u)][i] += int(c)
            mn = mcode[ok][m_ok].min()
            if mn < best[i]:
                best[i] = mn
        n += len(chunk)
    first_month[key] = {c: (None if best[i] == BIG else int(best[i]))
                        for i, c in enumerate(COLS)}
    rows_by_vintage[key] = n
    print(f"[{key}] {n:,} rows  ({time.time()-t0:.0f}s)", flush=True)

months = sorted(month_tot)
out = {
    "seed": 0,
    "vintages": keys,
    "n_vintages": len(keys),
    "fields": COLS,
    "vintage_origination_month_rule": "first month of the origination quarter of the vintage key",
    "first_populated_month_by_vintage": first_month,
    "rows_by_vintage": rows_by_vintage,
    "months": months,
    "loan_months_by_month": {str(m): int(month_tot[m]) for m in months},
    "populated_by_month": {c: {str(m): int(month_pop[m][i]) for m in months}
                           for i, c in enumerate(COLS)},
    "elapsed_s": round(time.time() - t0, 1),
}
with open(OUT / "v2_prep_freddie.json", "w") as f:
    json.dump(out, f)
print(f"DONE {out['elapsed_s']}s -> v2_prep_freddie.json", flush=True)
