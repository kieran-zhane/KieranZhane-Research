#!/usr/bin/env python3
"""UK-10: expand the parsed accounts base with additional Companies House
Accounts Monthly Data files (iXBRL), using the shared-infrastructure parser.

Design (see docs/SCALE-PLAN.md §1, option (a)): download ONE month zip at a
time into _shared-infrastructure/data/raw/, sha256 it, parse it with the
proven shared code/ixbrl_parse.py (measured 213 filings/s, 8 workers),
verify the parquet, then DELETE the zip. Peak extra disk = one zip (<= 4.1
GiB); the manifest (URL + checksum) makes every download reproducible, so
deleting payloads is protocol-compliant (PAPER-PROTOCOL.md §4).

Month choice: filing deadlines for UK private companies are 9 months after
period end, so a monthly file is dominated by balance-sheet dates ~7-10
months earlier. The six months below give balance-sheet cohorts spanning
2022 (train years) and 2023 (test year), whose 12-month outcome windows all
close inside the Gazette event coverage 2022-01-01..2024-12-31:

  September2023 -> bs ~Dec 2022   December2022 -> bs ~Mar 2022
  March2023     -> bs ~Jun 2022   December2023 -> bs ~Mar 2023
  March2024     -> bs ~Jun 2023   September2024 -> bs ~Dec 2023

Run:  .venv/bin/python code/01_expand_accounts.py            # all six
      .venv/bin/python code/01_expand_accounts.py September2023 ...
Outputs: _shared-infrastructure/data/processed/accounts_<tag>.parquet
         data/raw/expansion_manifest.jsonl (one provenance record per month)
         docs/parse_<tag>.log (full parser stdout incl. coverage table)
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT.parent / "_shared-infrastructure"
RAW = SHARED / "data" / "raw"
PROCESSED = SHARED / "data" / "processed"
VENV_PY = SHARED / ".venv" / "bin" / "python"
PARSER = SHARED / "code" / "ixbrl_parse.py"
MANIFEST = ROOT / "data" / "raw" / "expansion_manifest.jsonl"
LOGDIR = ROOT / "docs"

# Ordered so that train- and test-cohort months arrive alternately.
MONTHS = ["September2023", "March2024", "December2023",
          "March2023", "September2024", "December2022"]

BASE_URL = "https://download.companieshouse.gov.uk/archive"
MIN_FREE_GIB = 10  # refuse to download unless zip fits with this much headroom


def sha256(path: Path, bufsize: int = 1 << 22) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(bufsize):
            h.update(chunk)
    return h.hexdigest()


def free_gib(path: Path) -> float:
    return shutil.disk_usage(path).free / 2**30


def process_month(month: str) -> None:
    tag = month.lower()
    parquet = PROCESSED / f"accounts_{tag}.parquet"
    if parquet.exists():
        print(f"[{month}] {parquet.name} already exists — skipping.", flush=True)
        return

    url = f"{BASE_URL}/Accounts_Monthly_Data-{month}.zip"
    zpath = RAW / f"Accounts_Monthly_Data-{month}.zip"

    # remote size, then disk check BEFORE download
    head = subprocess.run(["curl", "-sIL", url], capture_output=True, text=True, check=True)
    size = next((int(l.split(":")[1]) for l in head.stdout.lower().splitlines()
                 if l.startswith("content-length")), None)
    if size is None:
        raise RuntimeError(f"[{month}] no content-length from HEAD {url}")
    need = size / 2**30 + MIN_FREE_GIB
    have = free_gib(RAW)
    print(f"[{month}] remote {size/2**30:.2f} GiB; free {have:.1f} GiB; need {need:.1f} GiB", flush=True)
    if have < need:
        raise RuntimeError(f"[{month}] insufficient disk ({have:.1f} < {need:.1f} GiB) — aborting before download")

    t0 = time.time()
    print(f"[{month}] downloading {url}", flush=True)
    subprocess.run(["curl", "-fSL", "--retry", "3", "--retry-delay", "10",
                    "-o", str(zpath), url], check=True)
    dl_s = time.time() - t0
    digest = sha256(zpath)
    actual = zpath.stat().st_size
    print(f"[{month}] downloaded {actual:,} B in {dl_s:.0f}s; sha256={digest}", flush=True)

    # parse with the shared parser (reads members straight from the zip)
    log = LOGDIR / f"parse_{tag}.log"
    t1 = time.time()
    with open(log, "w") as lf:
        subprocess.run([str(VENV_PY), str(PARSER), str(zpath), "--workers", "8"],
                       stdout=lf, stderr=subprocess.STDOUT, check=True, cwd=str(SHARED))
    parse_s = time.time() - t1

    if not parquet.exists():
        raise RuntimeError(f"[{month}] parser did not produce {parquet}")
    import pyarrow.parquet as pq
    n_rows = pq.ParquetFile(parquet).metadata.num_rows
    print(f"[{month}] parsed {n_rows:,} filings in {parse_s:.0f}s -> {parquet.name}", flush=True)

    zpath.unlink()  # delete payload; manifest keeps provenance
    print(f"[{month}] zip deleted; free now {free_gib(RAW):.1f} GiB", flush=True)

    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    with open(MANIFEST, "a") as mf:
        mf.write(json.dumps({
            "file": zpath.name, "url": url,
            "downloaded_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "size_bytes": actual, "sha256": digest,
            "download_seconds": round(dl_s, 1), "parse_seconds": round(parse_s, 1),
            "filings_rows": int(n_rows), "parquet": str(parquet.relative_to(SHARED)),
            "parse_log": str(log.relative_to(ROOT)), "zip_deleted_after_parse": True,
        }) + "\n")


def main() -> None:
    months = sys.argv[1:] or MONTHS
    LOGDIR.mkdir(exist_ok=True)
    for month in months:
        process_month(month)
    print("All months done.", flush=True)


if __name__ == "__main__":
    main()
