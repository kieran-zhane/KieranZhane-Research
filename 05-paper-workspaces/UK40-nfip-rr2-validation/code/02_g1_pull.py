"""UK-40 G1 step 2: seeded multi-state pull from the v3 endpoints, phased,
concurrent, memory-safe and resumable.

Design (fixed before any download, SEED=0):
  - Core states, forced by the G1 brief: FL (Ian and Milton), NC (Helene), SC.
  - Seeded extras broaden geography and add legacy claim mass (Stage-0 flagged the
    legacy arm needs national pooling). The 53-state inlinecount frame the original
    design ranked on LOAD-SHED PERSISTENTLY on 2026-07-24 (OpenFEMA conjunction /
    inlinecount queries 503 under load while plain data pages serve), so extras are
    a seeded stratified sample from a pinned candidate ranking of flood-exposed
    non-core states by NFIP scale, one per stratum, numpy default_rng(SEED).

Phasing (so the abstract-carrying window is secured first):
  - PHASE HH (head-to-head, ALL six states): policies effective 2021-2022, claims
    loss years 2022-2023. This is the RR2.0-vs-legacy overlap that carries the
    headline delta-AUC and both pre-specified attacks (Ian is a 2022 loss).
  - PHASE CAL (calibration leg, CORE states only): policies effective 2023-2025,
    claims 2024-2025. This is the five-year RR2.0 calibration backtest that scores
    the price against Helene and Milton (2024). Best-effort: it runs only after HH
    is complete, so an API stall here still leaves the headline intact.

Operational hardening (2026-07-24 API congestion, per-request latency 15-110s):
  - Column selection; MONTHLY policy windows; CSV pages of up to 50,000 rows.
  - Bounded concurrency (5 workers) hides per-request latency; ordered writes.
  - Every raw page cached gzipped with a .meta sidecar (url, bytes, sha256);
    re-running re-uses the cache and never re-fetches a page on disk.
  - Pages stream into per-(state, phase) parquet via pyarrow (peak memory is a
    batch of windows, not a state). A window the API sheds after retries is
    RECORDED and the pull continues; a phase with no shed gets a .done marker so
    re-runs skip it, a partial phase is retried (cached pages are instant).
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
import pyarrow as pa
import pyarrow.parquet as pq

SEED = 0
WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
CACHE = RAW / "api_cache_g1"
PROC = WS / "data" / "processed" / "g1"
RESULTS = WS / "results"
for d in (CACHE, PROC, RESULTS):
    d.mkdir(parents=True, exist_ok=True)

BASE = "https://www.fema.gov/api/open/v3"
UA = {"User-Agent": "UK40-G1-academic-research/1.0 (PhD-by-publication programme; "
                    "contact: kieranzhane@gmail.com; polite non-bulk API use)"}
RETRIEVED = "2026-07-24"
PAGE = 50_000
WORKERS = 5

POL_COLS = ["propertyState", "censusGeoid", "rateMethod",
            "totalInsurancePremiumOfThePolicy", "policyEffectiveDate",
            "policyTerminationDate", "cancellationDateOfFloodPolicy",
            "totalBuildingInsuranceCoverage", "totalContentsInsuranceCoverage",
            "ratedFloodZone", "occupancyType", "originalConstructionDate",
            "policyCount", "policyTermIndicator"]
CLM_COLS = ["state", "censusGeoid", "rateMethod", "dateOfLoss", "yearOfLoss",
            "amountPaidOnBuildingClaim", "amountPaidOnContentsClaim", "floodEvent",
            "ratedFloodZone", "occupancyType", "originalConstructionDate",
            "totalBuildingInsuranceCoverage", "totalContentsInsuranceCoverage",
            "policyCount"]
NUMERIC = {"totalInsurancePremiumOfThePolicy", "totalBuildingInsuranceCoverage",
           "totalContentsInsuranceCoverage", "policyCount", "yearOfLoss",
           "amountPaidOnBuildingClaim", "amountPaidOnContentsClaim"}


def schema_for(cols):
    return pa.schema([(c, pa.float64() if c in NUMERIC else pa.string())
                      for c in cols])


CORE = ["FL", "NC", "SC"]
CAND = {"A_large": ["TX", "LA", "NJ", "NY", "CA"],
        "B_mid": ["VA", "GA", "AL", "MS", "PA", "MD", "MA"],
        "C_small": ["MO", "KY", "TN", "WV", "CT", "RI", "PR"]}
rng = np.random.default_rng(SEED)
EXTRAS = [str(rng.choice(sorted(v))) for v in CAND.values()]
ALL6 = ["SC", "NC"] + EXTRAS + ["FL"]  # smallest-first, FL last within a phase


def http_get(url, timeout=75, retries=6):
    """Under load the API sometimes returns HTTP 200 with an EMPTY body (a
    degraded response); a genuine zero-row CSV still carries a header line, so an
    empty body is treated as a transient failure and retried, never cached."""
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


def page_to_df(data, cols):
    try:
        df = pd.read_csv(io.BytesIO(data), dtype=str)
    except pd.errors.EmptyDataError:
        return pd.DataFrame({c: pd.Series(dtype="string") for c in cols})
    for c in cols:
        if c not in df.columns:
            df[c] = np.nan
    df = df[cols]
    for c in cols:
        df[c] = pd.to_numeric(df[c], errors="coerce") if c in NUMERIC \
            else df[c].astype("string")
    return df


def fetch_window(entity, flt, cols, tag):
    """Page one window (sequential within a window; the caller runs windows
    concurrently). Returns (frame_or_None, shed_bool)."""
    frames, skip, pg = [], 0, 0
    sel = ",".join(cols)
    while True:
        q = urllib.parse.urlencode({"$filter": flt, "$select": sel,
                                    "$top": str(PAGE), "$skip": str(skip),
                                    "$format": "csv"}, quote_via=urllib.parse.quote)
        try:
            data = cached_page(f"{BASE}/{entity}?{q}", f"{tag}_p{pg:02d}")
        except RuntimeError:
            return (pd.concat(frames, ignore_index=True) if frames else None), True
        df = page_to_df(data, cols)
        n = len(df)
        if n:
            frames.append(df)
        if n < PAGE:
            break
        skip += PAGE
        pg += 1
    return (pd.concat(frames, ignore_index=True) if frames else None), False


def build_stream(entity, windows, cols, writer, schema, label):
    """windows: list of (flt, tag, wlabel). Concurrent fetch in batches of
    WORKERS, ordered write into the open ParquetWriter. Returns (rows, shed)."""
    total, shed = 0, []
    for i in range(0, len(windows), WORKERS):
        batch = windows[i:i + WORKERS]
        res = {}
        with cf.ThreadPoolExecutor(max_workers=WORKERS) as ex:
            futs = {ex.submit(fetch_window, entity, flt, cols, tag): k
                    for k, (flt, tag, _) in enumerate(batch)}
            for fut in cf.as_completed(futs):
                res[futs[fut]] = fut.result()
        for k in range(len(batch)):
            frame, sh = res[k]
            if sh:
                shed.append(batch[k][2])
            if frame is not None and len(frame):
                writer.write_table(pa.Table.from_pandas(frame, schema=schema,
                                                        preserve_index=False))
                total += len(frame)
        print(f"    {label} windows {i + 1}-{i + len(batch)}/{len(windows)}: "
              f"cum {total:,} rows"
              f"{'  SHED ' + str([b[2] for k, b in enumerate(batch) if res[k][1]]) if any(res[k][1] for k in range(len(batch))) else ''}",
              flush=True)
    return total, shed


def months(y0, y1):
    ms = pd.date_range(f"{y0}-01-01", f"{y1 + 1}-01-01", freq="MS")
    return [(str(ms[i].date()), str(ms[i + 1].date())) for i in range(len(ms) - 1)]


def pol_windows(st, y0, y1):
    out = []
    for a, b in months(y0, y1):
        flt = (f"propertyState eq '{st}' and "
               f"policyEffectiveDate ge '{a}T00:00:00.000z' and "
               f"policyEffectiveDate lt '{b}T00:00:00.000z'")
        out.append((flt, f"g1_pol_{st}_{a[:7]}", a[:7]))
    return out


def clm_windows(st, years):
    return [(f"state eq '{st}' and yearOfLoss eq {y}", f"g1_clm_{st}_{y}", str(y))
            for y in years]


def run_phase(st, phase, py0, py1, cyears):
    pol_f = PROC / f"pol_{st}_{phase}.parquet"
    clm_f = PROC / f"clm_{st}_{phase}.parquet"
    done = PROC / f"{st}_{phase}.done.json"
    if done.exists():
        d = json.loads(done.read_text())
        print(f"  {st}/{phase}: done ({d['policy_rows']:,}p/{d['claim_rows']:,}c)"
              " - skipped")
        return d
    print(f"  {st}/{phase}: pol {py0}-{py1}, clm {cyears} ...", flush=True)
    ps = schema_for(POL_COLS)
    w = pq.ParquetWriter(pol_f, ps, compression="zstd")
    pr, psh = build_stream("NfipPolicies", pol_windows(st, py0, py1), POL_COLS,
                           w, ps, f"{st}/{phase} pol")
    w.close()
    cs = schema_for(CLM_COLS)
    w = pq.ParquetWriter(clm_f, cs, compression="zstd")
    cr, csh = build_stream("NfipClaims", clm_windows(st, cyears), CLM_COLS,
                           w, cs, f"{st}/{phase} clm")
    w.close()
    d = {"state": st, "phase": phase, "policy_rows": pr, "claim_rows": cr,
         "policy_windows_shed": psh, "claim_windows_shed": csh,
         "complete": not (psh or csh)}
    (done if d["complete"] else PROC / f"{st}_{phase}.partial.json").write_text(
        json.dumps(d))
    print(f"  {st}/{phase} DONE: {pr:,}p / {cr:,}c"
          f"{' SHED' if (psh or csh) else ''}", flush=True)
    return d


print("=" * 78)
print("UK-40 G1 STEP 2  -  seeded multi-state pull (v3, phased, concurrent)")
print("=" * 78)
print(f"  seeded extras (one per stratum, SEED={SEED}): {EXTRAS}")
print(f"  head-to-head states: {ALL6}; calibration states: {CORE}")
(RESULTS / "g1_sample.json").write_text(json.dumps(
    {"core": CORE, "extras": EXTRAS, "all_head_to_head": ALL6,
     "candidate_frame": CAND,
     "frame_note": "53-state inlinecount frame load-shed on 2026-07-24; extras "
                   "drawn by seeded stratified sample from the pinned candidate "
                   "ranking (numpy default_rng(0), one per stratum)."}, indent=2))

t0 = time.time()
stats = {"seed": SEED, "core": CORE, "extras": EXTRAS, "phases": {}}
print("\n[PHASE HH] head-to-head 2021-2022, all six states")
for st in ALL6:
    stats["phases"][f"{st}_HH"] = run_phase(st, "HH", 2021, 2022, [2022, 2023])
print("\n[PHASE CAL] calibration leg 2023-2025, core states")
for st in CORE:
    stats["phases"][f"{st}_CAL"] = run_phase(st, "CAL", 2023, 2025, [2024, 2025])

# ---------------------------------------------------------- manifest (G1 section)
metas = sorted(CACHE.glob("*.meta.json"))
gz_bytes = sum(p.stat().st_size for p in CACHE.glob("*.csv.gz"))
raw_bytes, rows = 0, []
for mp in metas:
    m = json.loads(mp.read_text())
    raw_bytes += m["raw_bytes"]
    fn = mp.name.replace(".meta.json", ".csv.gz")
    rows.append(f"| api_cache_g1/{fn} | {m['raw_bytes']:,} | {m['sha256'][:16]}... "
                f"| {m['url'][:150]} |")
json_bytes = sum(p.stat().st_size for p in CACHE.glob("*.json")
                 if not p.name.endswith(".meta.json"))
marker = "## G1 pull (v3 endpoints)"
man = RAW / "MANIFEST.md"
txt = (man.read_text() if man.exists() else "# UK-40 data/raw manifest\n")
txt = txt.split(marker)[0].rstrip() + "\n\n"
txt += (f"{marker}\n\n"
        f"Retrieval date: {RETRIEVED}. Source: OpenFEMA API v3 (api/open/v3), "
        "datasets NfipPolicies v3 and NfipClaims v3, plus v1 metadata entities. "
        "Licence: US Government public domain under the OpenFEMA Terms and "
        "Conditions; no registration. English-language source.\n\n"
        f"Sample: core states {', '.join(CORE)} (policies effective 2021-2025, "
        f"claims 2022-2025); seeded extras {', '.join(EXTRAS)} (policies 2021-2022, "
        "claims 2022-2023), one per rank stratum of the pinned candidate frame "
        "(numpy default_rng(0)); see results/g1_sample.json. Monthly policy "
        "windows; raw CSV pages stored gzipped, sha256 of the raw payload below. "
        f"Raw payload total {raw_bytes:,} bytes ({gz_bytes:,} gzipped) plus "
        f"{json_bytes:,} bytes JSON metadata. Under the 2 GB cap.\n\n"
        "| file | raw bytes | sha256 (raw) | source URL |\n|---|---|---|---|\n"
        + "\n".join(rows) + "\n")
man.write_text(txt)

stats["raw_bytes_total"] = raw_bytes
stats["gz_bytes_on_disk"] = gz_bytes
stats["elapsed_s"] = round(time.time() - t0, 1)
(RESULTS / "g1_pull.json").write_text(json.dumps(stats, indent=2))
print(f"\nDONE in {stats['elapsed_s']:,}s. raw {raw_bytes / 1e6:,.0f} MB "
      f"({gz_bytes / 1e6:,.0f} MB gzipped). results/g1_pull.json + MANIFEST.md")
