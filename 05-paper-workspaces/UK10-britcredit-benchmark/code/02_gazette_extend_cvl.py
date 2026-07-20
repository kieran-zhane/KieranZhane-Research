#!/usr/bin/env python3
"""UK-10: extend the shared Gazette insolvency sample with CVL liquidator-
appointment notices for 2022 and 2024.

Why: the shared-infrastructure pull (docs/INFRASTRUCTURE.md §3) covers
winding-up orders and administrator appointments for 2022-01-01..2024-12-31
but CVL notices for 2023 only. UK-10's label design needs the full event set
over 2022-01-01..2024-12-31 so that every balance-sheet date t in
[2022-01-01, 2023-12-31] has a fully-covered 12-month outcome window.

Per the shared BLOCKERS.md §2 lesson, the *liquidator-appointment* notice
class (company-number extraction 99.1% in 2023) is the linkage-grade CVL
source; resolution notices (13.1%) are NOT re-pulled for the extra years —
the resolution→appointment publication lag is instead quantified from the
2023 sample where both exist (see 03_build_labels.py).

Fair-use compliance (https://www.thegazette.co.uk/fair-use-policy, retrieved
2026-07-15 by the shared build): automated crawling only 21:00–07:00 UK,
<=5 requests/10 s. This script refuses to start outside the window (unless
--force, for smoke tests only) and uses the shared 2.5 s delay (80% of the
permitted rate) and identifiable User-Agent.

Run:  .venv/bin/python code/02_gazette_extend_cvl.py --delay 2.5
Output: data/processed/gazette_cvl_liq_2022_2024.parquet
Reuses fetch_page/parse_entries from the shared gazette_pull.py — no rebuild.
"""
from __future__ import annotations

import argparse
import datetime as dt
import sys
import time
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT.parent / "_shared-infrastructure"
sys.path.insert(0, str(SHARED / "code"))

from gazette_pull import USER_AGENT, fetch_page, parse_entries  # noqa: E402

OUT = ROOT / "data" / "processed" / "gazette_cvl_liq_2022_2024.parquet"

PULLS = [
    ("G405010202", "cvl_liquidator_appointment", "2022-01-01", "2022-12-31"),
    ("G405010202", "cvl_liquidator_appointment", "2024-01-01", "2024-12-31"),
]


def in_window(now: dt.datetime) -> bool:
    return now.hour >= 21 or now.hour < 7


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--delay", type=float, default=2.5)
    ap.add_argument("--force", action="store_true", help="skip window check (smoke only)")
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()

    now = dt.datetime.now()
    if not in_window(now) and not args.force:
        sys.exit(f"Refusing to crawl at {now:%H:%M} — Gazette fair-use window is 21:00–07:00 UK.")
    print(f"Start {now:%Y-%m-%d %H:%M:%S} (inside fair-use window), delay {args.delay}s")

    session = requests.Session()
    session.headers["User-Agent"] = USER_AGENT

    all_rows: list[dict] = []
    for code, event_type, start, end in PULLS:
        params = {
            "categorycode": code,
            "start-publish-date": start,
            "end-publish-date": end,
            "results-page-size": 100,
            "results-page": 1,
        }
        xml = fetch_page(session, params)
        rows, total = parse_entries(xml, event_type)
        n_pages = -(-total // 100)
        print(f"{event_type} [{code}] {start}..{end}: {total:,} notices, {n_pages} pages", flush=True)
        all_rows.extend(rows)
        for page in range(2, n_pages + 1):
            time.sleep(args.delay)
            params["results-page"] = page
            rows, _ = parse_entries(fetch_page(session, params), event_type)
            all_rows.extend(rows)
            if page % 25 == 0:
                print(f"  ...page {page}/{n_pages} ({len(all_rows):,} rows so far)", flush=True)
        time.sleep(args.delay)

    df = pd.DataFrame(all_rows).drop_duplicates(subset="notice_id")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(args.out, index=False)

    n = len(df)
    with_no = df["company_number"].notna().sum()
    print(f"\nWrote {n:,} unique notices to {args.out}")
    print(f"Company-number extraction coverage: {with_no:,}/{n:,} = {with_no/n:.1%}")
    df["year"] = df["published_date"].str[:4]
    print(df.groupby("year").agg(notices=("notice_id", "size"),
                                 with_company_number=("company_number", lambda s: s.notna().sum())))
    print(f"End {dt.datetime.now():%Y-%m-%d %H:%M:%S}")


if __name__ == "__main__":
    main()
