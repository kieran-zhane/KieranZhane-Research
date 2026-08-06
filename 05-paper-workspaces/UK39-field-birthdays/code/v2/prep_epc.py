"""UK-39 v2 prep: E&W EPC (certificate register) population history by month.

Serves the certificate legs of A1 and A3.

Streams every certificates-*.csv year file found by a directory glob (no list).
Columns are the file header. Emits, per lodgement month: certificate count,
populated count of every column, the count of mains_gas_flag == 'Y', and the
count of certificates whose mainheat_description matches the A1-registered
regular expression r'mains\\s*gas|main\\s*gas' (case-insensitive).

Deterministic, full files. Output: results/v2_prep_epc.json
"""
import json
import time
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
EPC_DIR = ROOT / "02-datasets/data/raw/epc"
OUT = ROOT / "05-paper-workspaces/UK39-field-birthdays/results"
CHUNK = 400_000
WITNESS_RE = r"mains\s*gas|main\s*gas"

t0 = time.time()
files = sorted(EPC_DIR.glob("certificates-*.csv"))
cols = list(pd.read_csv(files[0], nrows=0).columns)
nc = len(cols)
m_tot = defaultdict(int)
m_pop = defaultdict(lambda: np.zeros(nc, dtype=np.int64))
m_gasY = defaultdict(int)
m_wit = defaultdict(int)
rows = 0
for path in files:
    for chunk in pd.read_csv(path, dtype=str, na_filter=False,
                            keep_default_na=False, engine="c",
                            chunksize=CHUNK):
        ym = chunk["lodgement_date"].astype(str).str[:7]
        vals = chunk.to_numpy(dtype=object)
        nonblank = vals != ""
        gasY = (chunk["mains_gas_flag"] == "Y").to_numpy()
        wit = chunk["mainheat_description"].str.contains(
            WITNESS_RE, case=False, regex=True, na=False).to_numpy()
        for m, idx in chunk.groupby(ym).indices.items():
            if len(m) != 7 or not m[:4].isdigit():
                continue
            m_tot[m] += len(idx)
            m_pop[m] += nonblank[idx].sum(axis=0)
            m_gasY[m] += int(gasY[idx].sum())
            m_wit[m] += int(wit[idx].sum())
        rows += len(chunk)
    print(f"[{path.name}] cum {rows:,} rows ({time.time()-t0:.0f}s)", flush=True)

months = sorted(m_tot)
out = {
    "seed": 0,
    "files": [f.name for f in files],
    "columns": cols,
    "rows": rows,
    "months": months,
    "certificates_by_month": {m: int(m_tot[m]) for m in months},
    "populated_by_month": {cols[j]: {m: int(m_pop[m][j]) for m in months}
                           for j in range(nc)},
    "mains_gas_flag_Y_by_month": {m: int(m_gasY[m]) for m in months},
    "witness_regex": WITNESS_RE,
    "witness_mainheat_by_month": {m: int(m_wit[m]) for m in months},
    "elapsed_s": round(time.time() - t0, 1),
}
with open(OUT / "v2_prep_epc.json", "w") as f:
    json.dump(out, f)
print(f"DONE {out['elapsed_s']}s rows {rows:,} months {len(months)}", flush=True)
