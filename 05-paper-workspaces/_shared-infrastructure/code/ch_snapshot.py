#!/usr/bin/env python3
"""
ch_snapshot.py — monthly Companies House register snapshot capture.

WHY THIS EXISTS
---------------
Companies House publishes the register as it stands *today*. Dissolved companies
are removed: they are not flagged, they simply disappear. The UK-1 pipeline
confirmed this the hard way — `dissolution_date` is populated for 0 of 5,734,779
rows, so both the risk set and the events in any survival design are conditioned
on survival to the snapshot date.

A firm-survival panel therefore **cannot be built retrospectively**. It can only
accrue forward: a company present in month t and absent in month t+1 dissolved in
between, and that is the event. Every month without a snapshot is permanently
lost — the data does not exist anywhere else and cannot be reconstructed.

This script captures one month. Run it monthly, forever, starting now.

WHAT IT KEEPS
-------------
The full snapshot is ~500 MB zipped / ~2.8 GB raw. Survival needs very little of
it, so we parse to a lean parquet (~60 MB) and delete the zip:

    company_number, company_status, postcode, sic_1, incorporation_date, snapshot

Usage
-----
    python3 ch_snapshot.py                 # capture the current month
    python3 ch_snapshot.py --month 2026-07 # capture a specific month
    python3 ch_snapshot.py --keep-zip      # don't delete the download
    python3 ch_snapshot.py --list          # show what has been captured

Idempotent: a month already captured is skipped.
"""

from __future__ import annotations

import argparse
import sys
import zipfile
from datetime import date
from pathlib import Path

import pandas as pd
import requests

INFRA = Path(__file__).resolve().parent.parent
RAW = INFRA / "data" / "raw"
SNAPSHOTS = INFRA / "data" / "snapshots"
URL = "http://download.companieshouse.gov.uk/BasicCompanyDataAsOneFile-{d}.zip"

# The columns a survival panel actually needs. Everything else is re-derivable
# from the certificate/accounts sides or simply unused.
KEEP = {
    "CompanyNumber": "company_number",
    "CompanyStatus": "company_status",
    "RegAddress.PostCode": "postcode",
    "SICCode.SicText_1": "sic_1",
    "IncorporationDate": "incorporation_date",
}


def snapshot_path(month: str) -> Path:
    return SNAPSHOTS / f"ch_register_{month}.parquet"


def do_list() -> None:
    SNAPSHOTS.mkdir(parents=True, exist_ok=True)
    files = sorted(SNAPSHOTS.glob("ch_register_*.parquet"))
    if not files:
        print("No snapshots captured yet. The survival panel has not started accruing.")
        return
    print(f"{len(files)} snapshot(s) captured — the survival panel spans these months:\n")
    prev = None
    for f in files:
        month = f.stem.replace("ch_register_", "")
        n = len(pd.read_parquet(f, columns=["company_number"]))
        line = f"  {month}   {n:>9,} companies   {f.stat().st_size/1e6:6.1f} MB"
        if prev is not None:
            gone = prev - set(pd.read_parquet(f, columns=["company_number"])["company_number"])
            line += f"   ({len(gone):,} left the register since the previous snapshot)"
        print(line)
        prev = set(pd.read_parquet(f, columns=["company_number"])["company_number"])
    if len(files) < 2:
        print("\nNote: survival events require >=2 snapshots. Keep running monthly.")


def capture(month: str, keep_zip: bool) -> int:
    SNAPSHOTS.mkdir(parents=True, exist_ok=True)
    RAW.mkdir(parents=True, exist_ok=True)

    out = snapshot_path(month)
    if out.exists():
        print(f"{month} already captured ({out.name}) — nothing to do.")
        return 0

    day = f"{month}-01"
    local = RAW / f"BasicCompanyDataAsOneFile-{day}.zip"

    if not local.exists():
        url = URL.format(d=day)
        print(f"Downloading {url}")
        try:
            with requests.get(url, stream=True, timeout=120) as r:
                if r.status_code != 200:
                    print(f"  HTTP {r.status_code} — snapshot for {day} not published yet?")
                    return 1
                total = 0
                with open(local, "wb") as fh:
                    for chunk in r.iter_content(1 << 20):
                        fh.write(chunk)
                        total += len(chunk)
                print(f"  {total/1e6:.0f} MB")
        except Exception as e:
            local.unlink(missing_ok=True)
            print(f"  download failed: {e}")
            return 1
    else:
        print(f"Using existing download: {local.name}")

    print("Parsing…")
    with zipfile.ZipFile(local) as z:
        name = z.namelist()[0]
        with z.open(name) as fh:
            df = pd.read_csv(
                fh,
                usecols=lambda c: c.strip() in KEEP,
                dtype=str,
                low_memory=False,
                encoding="utf-8",
                on_bad_lines="skip",
            )
    df.columns = [c.strip() for c in df.columns]
    df = df.rename(columns=KEEP)
    df["snapshot"] = month
    df["company_number"] = df["company_number"].str.strip()
    df = df.drop_duplicates(subset="company_number")

    df.to_parquet(out, index=False, compression="snappy")
    print(f"  {len(df):,} companies -> {out.name} ({out.stat().st_size/1e6:.1f} MB)")

    if not keep_zip:
        local.unlink()
        print(f"  deleted {local.name} (re-downloadable; the parquet is the asset)")

    # If we now have a predecessor, report the events this month bought us.
    prevs = sorted(SNAPSHOTS.glob("ch_register_*.parquet"))
    if len(prevs) >= 2:
        a = pd.read_parquet(prevs[-2], columns=["company_number"])["company_number"]
        b = set(df["company_number"])
        gone = set(a) - b
        print(f"\n  {len(gone):,} companies left the register since {prevs[-2].stem[-7:]}"
              f" — these are survival events that exist nowhere else.")
    return 0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--month", help="YYYY-MM (default: current month)")
    ap.add_argument("--keep-zip", action="store_true")
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()

    if args.list:
        do_list()
        return
    month = args.month or date.today().strftime("%Y-%m")
    sys.exit(capture(month, args.keep_zip))


if __name__ == "__main__":
    main()
