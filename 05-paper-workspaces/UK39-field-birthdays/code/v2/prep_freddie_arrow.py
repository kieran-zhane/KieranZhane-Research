"""UK-39 v2 prep worker (Arrow reader): one stripe of the Freddie vintage list.

Identical computation and identical output shape to prep_freddie_worker.py; the
CSV is parsed by pyarrow instead of pandas, which removes the per-element object
comparisons that dominated the pandas path. Populated means the field is not the
empty string and not a whitespace-only string, which is expressed to the reader
as the null set {"", " "}; every other token counts as populated.

Usage: prep_freddie_arrow.py PART N_PARTS
"""
import json
import sys
import time
import zipfile
from collections import defaultdict
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.csv as pcsv

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
sys.path.insert(0, str(ROOT / "05-paper-workspaces/_shared-credit-data/code"))
import gse_freddie as gf  # noqa: E402

OUT = ROOT / "05-paper-workspaces/UK39-field-birthdays/results"
FREDDIE = ROOT / "02-datasets/Freddie Data"
COLS = list(gf.PERFORMANCE_COLUMNS)
NC = len(COLS)
BIG = 999912
MP = COLS.index("monthly_reporting_period")

part, nparts = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time()
pairs = {q.key: q for q in gf.discover_files(FREDDIE)}
keys = sorted(pairs)[part::nparts]
print(f"arrow worker {part}/{nparts}: {len(keys)} vintages", flush=True)

first_month, rows_by_vintage = {}, {}
month_pop = defaultdict(lambda: np.zeros(NC, dtype=np.int64))
month_tot = defaultdict(int)

ro = pcsv.ReadOptions(column_names=COLS, block_size=32 << 20)
po = pcsv.ParseOptions(delimiter="|")
co = pcsv.ConvertOptions(column_types={c: pa.string() for c in COLS},
                         strings_can_be_null=True, null_values=["", " "])

for key in keys:
    ref = pairs[key].performance
    if ref is None:
        continue
    zp, member = ref
    best = np.full(NC, BIG, dtype=np.int64)
    n = 0
    with zipfile.ZipFile(zp) as zf, zf.open(member, "r") as fh:
        rdr = pcsv.open_csv(fh, read_options=ro, parse_options=po,
                            convert_options=co)
        for batch in rdr:
            n += batch.num_rows
            mp = batch.column(MP).to_numpy(zero_copy_only=False)
            mcode = np.array([int(x) if x is not None and str(x).isdigit()
                              else -1 for x in mp], dtype=np.int64)
            ok = mcode > 0
            mok = mcode[ok]
            uniq, codes = np.unique(mok, return_inverse=True)
            nu = len(uniq)
            for u, c in zip(uniq, np.bincount(codes, minlength=nu)):
                month_tot[int(u)] += int(c)
            for i in range(NC):
                valid = batch.column(i).is_valid().to_numpy(zero_copy_only=False)
                v_ok = valid[ok]
                if not v_ok.any():
                    continue
                cnt = np.bincount(codes[v_ok], minlength=nu)
                nz = cnt > 0
                for u, c in zip(uniq[nz], cnt[nz]):
                    month_pop[int(u)][i] += int(c)
                mn = mok[v_ok].min()
                if mn < best[i]:
                    best[i] = mn
    first_month[key] = {c: (None if best[i] == BIG else int(best[i]))
                        for i, c in enumerate(COLS)}
    rows_by_vintage[key] = n
    print(f"[{key}] {n:,} rows ({time.time()-t0:.0f}s)", flush=True)

months = sorted(month_tot)
out = {"part": part, "nparts": nparts, "vintages": keys, "fields": COLS,
       "reader": "pyarrow",
       "first_populated_month_by_vintage": first_month,
       "rows_by_vintage": rows_by_vintage,
       "loan_months_by_month": {str(m): int(month_tot[m]) for m in months},
       "populated_by_month": {c: {str(m): int(month_pop[m][i]) for m in months
                                  if month_pop[m][i]}
                              for i, c in enumerate(COLS)},
       "elapsed_s": round(time.time() - t0, 1)}
with open(OUT / f"v2_prep_freddie_part{part}.json", "w") as f:
    json.dump(out, f)
print(f"arrow worker {part} DONE {out['elapsed_s']}s", flush=True)
