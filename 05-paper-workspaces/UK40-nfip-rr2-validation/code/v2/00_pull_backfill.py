"""UK-40 v2 step 0: supplementary OpenFEMA pull required by ATT-5.

Six states, loss years 2015 to 2021 inclusive, four fields only
(rateMethod, dateOfLoss, yearOfLoss, censusGeoid), from api/open/v3/NfipClaims.
Cached gzipped with a sha256 sidecar; the manifest is appended by 90_manifest.py.

Deterministic, no sampling. Reuses the polite header and paging discipline of
code/02_g1_pull.py verbatim.
"""

import concurrent.futures as cf
import gzip
import hashlib
import io
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

WS = Path(__file__).resolve().parents[2]
CACHE = WS / "data" / "raw" / "api_cache_v2"
PROC = WS / "data" / "processed" / "v2"
for d in (CACHE, PROC):
    d.mkdir(parents=True, exist_ok=True)

BASE = "https://www.fema.gov/api/open/v3"
UA = {"User-Agent": "UK40-G1-academic-research/1.0 (PhD-by-publication programme; "
                    "contact: kieranzhane@gmail.com; polite non-bulk API use)"}
RETRIEVED = "2026-08-06"
PAGE = 50_000
WORKERS = 5
STATES = ["SC", "NC", "TX", "MS", "PR", "FL"]
YEARS = list(range(2015, 2022))
COLS = ["rateMethod", "dateOfLoss", "yearOfLoss", "censusGeoid"]


def http_get(url, timeout=90, retries=6):
    last = None
    for a in range(retries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA),
                                        timeout=timeout) as r:
                data = r.read()
            if len(data) < 2:
                raise RuntimeError("empty 200 body (degraded response)")
            return data
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(min(4 * (a + 1), 25))
    raise RuntimeError(f"shed: {last}")


def cached_page(url, tag):
    key = hashlib.sha1(url.encode()).hexdigest()[:16]
    gz = CACHE / f"{tag}_{key}.csv.gz"
    if gz.exists():
        with gzip.open(gz, "rb") as f:
            return f.read()
    data = http_get(url)
    with gzip.open(gz, "wb", compresslevel=6) as f:
        f.write(data)
    (CACHE / f"{tag}_{key}.meta.json").write_text(json.dumps(
        {"url": url, "raw_bytes": len(data),
         "sha256": hashlib.sha256(data).hexdigest(), "retrieved": RETRIEVED}))
    time.sleep(0.2)
    return data


def page_to_df(data):
    try:
        df = pd.read_csv(io.BytesIO(data), dtype=str)
    except pd.errors.EmptyDataError:
        return pd.DataFrame({c: pd.Series(dtype="string") for c in COLS})
    for c in COLS:
        if c not in df.columns:
            df[c] = np.nan
    return df[COLS].astype("string")


def fetch_window(st, y):
    flt = f"state eq '{st}' and yearOfLoss eq {y}"
    sel = ",".join(COLS)
    frames, skip, pg = [], 0, 0
    while True:
        q = urllib.parse.urlencode({"$filter": flt, "$select": sel,
                                    "$top": str(PAGE), "$skip": str(skip),
                                    "$format": "csv"},
                                   quote_via=urllib.parse.quote)
        try:
            data = cached_page(f"{BASE}/NfipClaims?{q}", f"v2_clm_{st}_{y}_p{pg:02d}")
        except RuntimeError:
            return st, y, (pd.concat(frames, ignore_index=True) if frames
                           else None), True
        df = page_to_df(data)
        if len(df):
            frames.append(df)
        if len(df) < PAGE:
            break
        skip += PAGE
        pg += 1
    return st, y, (pd.concat(frames, ignore_index=True) if frames else None), False


print("=" * 78)
print("UK-40 v2 STEP 0  -  ATT-5 supplementary pull (six states, loss 2015-2021)")
print("=" * 78)

jobs = [(st, y) for st in STATES for y in YEARS]
parts, shed = [], []
t0 = time.time()
for i in range(0, len(jobs), WORKERS):
    batch = jobs[i:i + WORKERS]
    with cf.ThreadPoolExecutor(max_workers=WORKERS) as ex:
        for st, y, frame, sh in ex.map(lambda a: fetch_window(*a), batch):
            if sh:
                shed.append(f"{st}_{y}")
            if frame is not None and len(frame):
                frame = frame.copy()
                frame["state"] = st
                parts.append(frame)
    print(f"  windows {i + 1}-{i + len(batch)}/{len(jobs)} done "
          f"({time.time() - t0:.0f}s)", flush=True)

df = pd.concat(parts, ignore_index=True)
df.to_parquet(PROC / "clm_backfill_2015_2021.parquet", index=False)
meta = {"retrieved": RETRIEVED, "states": STATES, "years": YEARS,
        "rows": int(len(df)), "windows_shed": shed,
        "raw_bytes": sum(json.loads(p.read_text())["raw_bytes"]
                         for p in CACHE.glob("*.meta.json"))}
(PROC / "backfill_pull.json").write_text(json.dumps(meta, indent=2))
print(f"\nrows {len(df):,}; shed {shed}; raw {meta['raw_bytes'] / 1e6:.1f} MB")
print("data/processed/v2/clm_backfill_2015_2021.parquet written")
