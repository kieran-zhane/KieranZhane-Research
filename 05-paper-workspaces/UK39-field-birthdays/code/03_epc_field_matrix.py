"""UK-39 G1: UK EPC (E&W domestic) FULL-FILE field x calendar-year matrix.

Streams all 15 on-disk year files end to end (no sampling, unlike Stage 0) and
produces:

1. The full 93-column field x lodgement-year populated-count matrix (nonblank
   after strip is populated). This is the register's Table 1 panel and the
   direct test of every Stage-0 sampled share.
2. The pre-named G2 demonstration series, monthly by lodgement month:
   - naive_gas_share: certificates with mains_gas_flag == 'Y' over ALL
     certificates (blank coalesced to not-flagged, the naive pooled read);
   - witness_gas_share: certificates whose mainheat_description contains
     'mains gas' (case-insensitive) over all certificates. The witness field is
     populated from 2012, so it testifies whether gas penetration itself moved
     at the flag's birth.
   - populated share of mains_gas_flag (any nonblank, Y or N), monthly.
3. The backfill exhibit (G2 attack 2): uprn and uprn_source populated counts by
   lodgement year on the full file. UPRN entered the published extract in
   November 2020; full population back to 2012 proves publication-time
   backfill, which breaks any birth-date reading from population alone.

Deterministic, full files. Output: results/epc_field_matrix.json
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
CHUNK = 500_000

t0 = time.time()
files = sorted(EPC_DIR.glob("certificates-*.csv"))
print(f"{len(files)} year files", flush=True)

cols = list(pd.read_csv(files[0], nrows=0).columns)
ncol = len(cols)
year_tot = defaultdict(int)
year_pop = defaultdict(lambda: np.zeros(ncol, dtype=np.int64))
m_tot = defaultdict(int)
m_gasY = defaultdict(int)
m_gaspop = defaultdict(int)
m_wit = defaultdict(int)
rows = 0

for path in files:
    fr = 0
    for chunk in pd.read_csv(path, dtype=str, na_filter=False,
                             keep_default_na=False, engine="c",
                             chunksize=CHUNK):
        ld = chunk["lodgement_date"].astype(str)
        ym = ld.str[:7]
        yr = ld.str[:4]
        vals = chunk.to_numpy(dtype=object)
        nonblank = vals != ""
        for y, idx in chunk.groupby(yr).indices.items():
            if not y.isdigit():
                continue
            year_tot[y] += len(idx)
            year_pop[y] += nonblank[idx].sum(axis=0)
        gasY = (chunk["mains_gas_flag"] == "Y").to_numpy()
        gaspop = (chunk["mains_gas_flag"] != "").to_numpy()
        wit = chunk["mainheat_description"].str.lower().str.contains(
            "mains gas", regex=False).to_numpy()
        for m, idx in chunk.groupby(ym).indices.items():
            if len(m) != 7 or not m[:4].isdigit():
                continue
            m_tot[m] += len(idx)
            m_gasY[m] += int(gasY[idx].sum())
            m_gaspop[m] += int(gaspop[idx].sum())
            m_wit[m] += int(wit[idx].sum())
        fr += len(chunk)
        rows += len(chunk)
    print(f"  {path.name}: {fr:,} rows ({time.time()-t0:.0f}s)", flush=True)

years = sorted(y for y in year_tot if year_tot[y] >= 1000)
matrix = {c: {y: int(year_pop[y][i]) for y in years} for i, c in enumerate(cols)}
share = {c: {y: round(matrix[c][y] / year_tot[y], 4) for y in years}
         for c in cols}
birth_year = {}
for c in cols:
    by = None
    for y in years:
        if share[c][y] >= 0.01:
            by = int(y)
            break
    birth_year[c] = by
mid_window = {c: b for c, b in birth_year.items()
              if b is not None and b > int(years[0])}

months = sorted(m for m in m_tot if m_tot[m] >= 100)
out = {
    "rows_total": rows,
    "years": years,
    "certificates_by_year": {y: year_tot[y] for y in years},
    "populated_by_year": matrix,
    "populated_share_by_year": share,
    "birth_year_ge_1pct": birth_year,
    "mid_window_births": mid_window,
    "backfill_exhibit_uprn": {
        "uprn_share_by_year": share["uprn"],
        "uprn_source_share_by_year": share["uprn_source"],
        "note": "UPRN entered the published extract November 2020; near-full "
                "population in every lodgement year including 2012 is "
                "publication-time backfill",
    },
    "monthly_demo": {
        "definition": {
            "naive_gas_share": "mains_gas_flag == 'Y' over all certificates "
                               "(blank coalesced to not-flagged)",
            "witness_gas_share": "mainheat_description contains 'mains gas' "
                                 "(case-insensitive) over all certificates",
            "gas_flag_populated_share": "mains_gas_flag nonblank over all",
        },
        "months": months,
        "total": {m: m_tot[m] for m in months},
        "gas_flag_Y": {m: m_gasY.get(m, 0) for m in months},
        "gas_flag_populated": {m: m_gaspop.get(m, 0) for m in months},
        "witness_mains_gas": {m: m_wit.get(m, 0) for m in months},
    },
    "elapsed_s": round(time.time() - t0, 1),
}
with open(OUT / "epc_field_matrix.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"\nrows {rows:,}; DONE in {out['elapsed_s']}s -> "
      f"results/epc_field_matrix.json", flush=True)
print("mid-window births (>=1% threshold, full file):")
for c, b in sorted(mid_window.items(), key=lambda x: x[1]):
    print(f"  {c:42} {b}")
