"""UK-40 v2: supplementary OpenFEMA pull for ATT-5 (back-fill test).

Six states, loss years 2015-2021 inclusive, four fields only
(rateMethod, dateOfLoss, yearOfLoss, censusGeoid) from api/open/v3/NfipClaims.
Every page cached gzipped with a sha256 sidecar; a v2 block is appended to
data/raw/MANIFEST.md. No policy pull.
"""

import gzip
import hashlib
import io
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd

WS = Path(__file__).resolve().parents[2]
CACHE = WS / "data" / "raw" / "api_cache_v2"
PROC = WS / "data" / "processed" / "v2"
for d in (CACHE, PROC):
    d.mkdir(parents=True, exist_ok=True)

BASE = "https://www.fema.gov/api/open/v3"
UA = {"User-Agent": "UK40-v2-academic-research/1.0 (PhD-by-publication "
                    "programme; contact: kieranzhane@gmail.com; polite "
                    "non-bulk API use)"}
RETRIEVED = "2026-08-06"
PAGE = 50_000
STATES = ["SC", "NC", "TX", "MS", "PR", "FL"]
YEARS = list(range(2015, 2022))
COLS = ["rateMethod", "dateOfLoss", "yearOfLoss", "censusGeoid"]


def http_get(url, timeout=120, retries=12):
    """An HTTP 200 with an empty body is a degraded response under congestion:
    a genuine zero-row CSV still carries a header line, so it is retried and
    never cached."""
    last = None
    for a in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
            if len(data) < 2:
                raise RuntimeError("empty 200 body (degraded response)")
            return data
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(min(5 * (a + 1), 60))
    raise RuntimeError(f"shed: {last}")


def cached_page(url, tag):
    key = hashlib.sha1(url.encode()).hexdigest()[:16]
    gz = CACHE / f"{tag}_{key}.csv.gz"
    meta = CACHE / f"{tag}_{key}.meta.json"
    if gz.exists():
        with gzip.open(gz, "rb") as f:
            return f.read()
    data = http_get(url)
    with gzip.open(gz, "wb", compresslevel=6) as f:
        f.write(data)
    meta.write_text(json.dumps({"url": url, "raw_bytes": len(data),
                                "sha256": hashlib.sha256(data).hexdigest(),
                                "retrieved": RETRIEVED}))
    time.sleep(0.2)
    return data


def fetch_window(st, y):
    frames, skip, pg = [], 0, 0
    flt = f"state eq '{st}' and yearOfLoss eq {y}"
    while True:
        q = urllib.parse.urlencode(
            {"$filter": flt, "$select": ",".join(COLS), "$top": str(PAGE),
             "$skip": str(skip), "$format": "csv"},
            quote_via=urllib.parse.quote)
        data = cached_page(f"{BASE}/NfipClaims?{q}", f"v2_clm_{st}_{y}_p{pg:02d}")
        try:
            df = pd.read_csv(io.BytesIO(data), dtype=str)
        except pd.errors.EmptyDataError:
            break
        for c in COLS:
            if c not in df.columns:
                df[c] = pd.NA
        df = df[COLS]
        if len(df):
            frames.append(df)
        if len(df) < PAGE:
            break
        skip += PAGE
        pg += 1
    if not frames:
        return pd.DataFrame({c: pd.Series(dtype="string") for c in COLS})
    out = pd.concat(frames, ignore_index=True)
    out["state"] = st
    return out


print("UK-40 v2 ATT-5 supplementary pull: six states, loss years 2015-2021")
todo = [(st, y) for st in STATES for y in YEARS]
got, rows, shed = {}, {}, []
for attempt in range(1, 6):
    pending = [k for k in todo if k not in got]
    if not pending:
        break
    print(f" pass {attempt}: {len(pending)} window(s) outstanding", flush=True)
    for st, y in pending:
        try:
            df = fetch_window(st, y)
        except RuntimeError as e:  # noqa: PERF203
            print(f"  {st} {y}: SHED ({e}); will retry", flush=True)
            time.sleep(20)
            continue
        if "state" not in df.columns:
            df["state"] = st
        got[(st, y)] = df
        rows[f"{st}_{y}"] = int(len(df))
        print(f"  {st} {y}: {len(df):,} rows", flush=True)
shed = [f"{st}_{y}" for st, y in todo if (st, y) not in got]
if shed:
    raise SystemExit(f"UNRECOVERED SHED WINDOWS: {shed}")
parts = [got[k] for k in todo]
all_df = pd.concat(parts, ignore_index=True)
all_df.to_parquet(PROC / "att5_claims_2015_2021.parquet", index=False)
print(f"\nTOTAL {len(all_df):,} rows -> "
      f"data/processed/v2/att5_claims_2015_2021.parquet")

# manifest block
metas = sorted(CACHE.glob("*.meta.json"))
tot = 0
lines = ["", "", "## v2 supplementary pull (ATT-5 back-fill test), retrieved "
         f"{RETRIEVED}", "",
         "Source: OpenFEMA api/open/v3/NfipClaims, six states, loss years "
         "2015-2021, four fields (rateMethod, dateOfLoss, yearOfLoss, "
         "censusGeoid). Public domain under the OpenFEMA Terms and Conditions.",
         "", "| file | bytes | sha256 | source URL |", "|---|---|---|---|"]
for m in metas:
    d = json.loads(m.read_text())
    tot += d["raw_bytes"]
    lines.append(f"| api_cache_v2/{m.name.replace('.meta.json', '.csv.gz')} | "
                 f"{d['raw_bytes']:,} | {d['sha256'][:16]}... | "
                 f"{d['url'][:120]} |")
lines += ["", f"v2 supplementary payload: {tot:,} bytes across {len(metas)} "
          f"pages. Rows by state and loss year: "
          f"{json.dumps(rows)}", ""]
with open(WS / "data" / "raw" / "MANIFEST.md", "a") as f:
    f.write("\n".join(lines))
print(f"MANIFEST.md appended: {tot:,} raw bytes, {len(metas)} pages")
