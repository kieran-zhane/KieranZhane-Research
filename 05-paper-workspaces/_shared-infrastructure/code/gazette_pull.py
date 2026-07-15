#!/usr/bin/env python3
"""Pull corporate insolvency notices from The Gazette's open Atom feed.

API facts (verified 2026-07-15, documented in docs/INFRASTRUCTURE.md):
  * Endpoint: https://www.thegazette.co.uk/insolvency/notice/data.feed
    - anonymous access works; no key or registration needed for search feeds
  * Filters: categorycode=<G-code> (one per request), start-publish-date /
    end-publish-date (YYYY-MM-DD), results-page (max page size 100)
  * Fair use policy (https://www.thegazette.co.uk/fair-use-policy):
    - <= 5 requests / 10 s; robots.txt Crawl-delay: 10
    - bulk crawling in non-business hours (21:00-07:00 UK)
    - identifiable User-Agent with contact method
  * Licence: Open Government Licence v3.0 (personal-data reuse excluded)

Category codes (scraped from the live insolvency search facets, 2026-07-15):
  G405010311  Winding-up orders            (compulsory liquidation)
  G405010102  Appointment of administrators
  G405010206  Resolution for winding-up    (CVL commencement)
  G405010202  Appointment of liquidators   (CVL)

Company numbers are not a structured feed field; they are extracted by regex
from the notice content snippet. Extraction coverage is reported, not assumed.

Usage:
  .venv/bin/python code/gazette_pull.py                   # full bounded sample
  .venv/bin/python code/gazette_pull.py --smoke           # 2 pages/category test
  .venv/bin/python code/gazette_pull.py --delay 4.0
Output: data/processed/gazette_events_sample.parquet
"""
from __future__ import annotations

import argparse
import re
import sys
import time
from pathlib import Path

import pandas as pd
import requests
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "processed" / "gazette_events_sample.parquet"

BASE = "https://www.thegazette.co.uk/insolvency/notice/data.feed"
USER_AGENT = "UK-papers-shared-infra/0.1 (research pipeline; contact: kieranzhane@gmail.com)"

# (category code, event type, start date, end date)
# CVL pulls bounded to 2023 to keep the sample pull inside fair use;
# winding-up orders and administrations are small enough for the full window.
# cvl_liquidator_appointment is included because the feed's truncated content
# snippet for cvl_resolution notices usually cuts off BEFORE the company
# number (observed 2026-07-15: 9% extraction), while liquidator-appointment
# snippets lead with it; the two notices refer to the same liquidation event.
PULLS = [
    ("G405010311", "winding_up_order", "2022-01-01", "2024-12-31"),
    ("G405010102", "administrator_appointment", "2022-01-01", "2024-12-31"),
    ("G405010206", "cvl_resolution", "2023-01-01", "2023-12-31"),
    ("G405010202", "cvl_liquidator_appointment", "2023-01-01", "2023-12-31"),
]

NS = {
    "a": "http://www.w3.org/2005/Atom",
    "f": "https://www.thegazette.co.uk/facets",
}

# Gazette body text conventions, e.g. "(Company Number 11958959)",
# "Company Number: 07027441". NI/Scottish prefixes: NI123456, SC123456 etc.
COMPANY_NO_RE = re.compile(
    r"(?:Company\s+Number|Registered\s+(?:No|Number))[:.\s]+\(?([A-Z]{0,2}\s?\d{5,8})\)?",
    re.IGNORECASE,
)


def fetch_page(session: requests.Session, params: dict, retries: int = 5) -> bytes:
    for attempt in range(retries):
        try:
            r = session.get(BASE, params=params, timeout=60)
        except requests.RequestException as exc:
            print(f"  network error ({exc}); retry in 20s", file=sys.stderr)
            time.sleep(20)
            continue
        if r.status_code == 429 or r.status_code >= 500:
            wait = 30 * (attempt + 1)
            print(f"  HTTP {r.status_code} - backing off {wait}s", file=sys.stderr)
            time.sleep(wait)
            continue
        r.raise_for_status()
        return r.content
    raise RuntimeError(f"Failed after {retries} attempts; aborting politely.")


def parse_entries(xml: bytes, event_type: str) -> tuple[list[dict], int]:
    root = etree.fromstring(xml)
    total = int(root.findtext("f:total", default="0", namespaces=NS))
    rows = []
    for e in root.findall("a:entry", NS):
        content = " ".join(e.find("a:content", NS).itertext()).strip() if e.find("a:content", NS) is not None else ""
        m = COMPANY_NO_RE.search(content)
        company_number = m.group(1).replace(" ", "").upper() if m else None
        if company_number and company_number.isdigit():
            company_number = company_number.zfill(8)
        cat = e.find("a:category", NS)
        rows.append(
            {
                "notice_id": (e.findtext("a:id", default="", namespaces=NS)).rsplit("/", 1)[-1],
                "notice_code": e.findtext("f:notice-code", default=None, namespaces=NS),
                "notice_category": cat.get("term") if cat is not None else None,
                "event_type": event_type,
                "company_name": e.findtext("a:title", default=None, namespaces=NS),
                "company_number": company_number,
                "published_date": (e.findtext("a:published", default="", namespaces=NS))[:10] or None,
                "content_snippet": content[:300],
            }
        )
    return rows, total


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="pull only 2 pages per category")
    ap.add_argument("--delay", type=float, default=4.0, help="seconds between requests")
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()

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
        if args.smoke:
            n_pages = min(n_pages, 2)
        print(f"{event_type} [{code}] {start}..{end}: {total:,} notices, {n_pages} pages")
        all_rows.extend(rows)
        for page in range(2, n_pages + 1):
            time.sleep(args.delay)
            params["results-page"] = page
            rows, _ = parse_entries(fetch_page(session, params), event_type)
            all_rows.extend(rows)
            if page % 25 == 0:
                print(f"  ...page {page}/{n_pages} ({len(all_rows):,} rows so far)")
        time.sleep(args.delay)

    df = pd.DataFrame(all_rows).drop_duplicates(subset="notice_id")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(args.out, index=False)

    n = len(df)
    with_no = df["company_number"].notna().sum()
    print(f"\nWrote {n:,} unique notices to {args.out}")
    print(f"Company-number extraction coverage: {with_no:,}/{n:,} = {with_no/n:.1%}")
    print(df.groupby("event_type").agg(notices=("notice_id", "size"), with_company_number=("company_number", lambda s: s.notna().sum())))


if __name__ == "__main__":
    main()
