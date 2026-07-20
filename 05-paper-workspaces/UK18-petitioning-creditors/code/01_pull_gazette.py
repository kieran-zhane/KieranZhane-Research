#!/usr/bin/env python3
"""UK18 (CR-3) Gazette pull: winding-up petitions, dismissals, orders top-up.

Reuses the shared-infrastructure Gazette Atom-feed approach (gazette_pull.py,
verified 2026-07-15) but filters by noticetypes=<code> which works on the
all-notices feed (verified live 2026-07-20):
  2450  Petitions to Wind Up (Companies)      - the census
  2451  Petitions to Wind Up (Partnerships)   - year totals only at Stage-0
  2452  Winding-Up Orders                     - top-up 2025-01..2026-07-19
                                                (2022-2024 already on disk in
                                                _shared-infrastructure)
  2461  Dismissal of Winding Up Petition      - full window
Fair use: <= 5 requests / 10 s; we use a 4 s delay (programme precedent).
Licence: Open Government Licence v3.0 (personal-data reuse excluded).
No account, no key, no wall: anonymous open feed.

Outputs (all under data/raw/):
  gazette_year_totals.csv        year x notice-type feed totals (existence check)
  gazette_feed_uk18.parquet      entry-level rows for the three bulk pulls
  gazette_backfill_ids.csv       sampled notice ids for 2016/2019 parse checks
"""
from __future__ import annotations

import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

BASE = "https://www.thegazette.co.uk/all-notices/notice/data.feed"
USER_AGENT = "UK-papers-shared-infra/0.1 (research pipeline; contact: kieranzhane@gmail.com)"
DELAY = 4.0
END = "2026-07-19"

NS = {"a": "http://www.w3.org/2005/Atom", "f": "https://www.thegazette.co.uk/facets"}

COMPANY_NO_RE = re.compile(
    r"(?:Company\s+Number|Registered\s+(?:No|Number))[:.\s]+\(?([A-Z]{0,2}\s?\d{5,8})\)?",
    re.IGNORECASE,
)


def fetch(params: dict, retries: int = 5) -> bytes:
    url = BASE + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as exc:
            if exc.code == 429 or exc.code >= 500:
                wait = 30 * (attempt + 1)
                print(f"  HTTP {exc.code} - backing off {wait}s", file=sys.stderr, flush=True)
                time.sleep(wait)
                continue
            raise
        except Exception as exc:
            print(f"  network error ({exc}); retry in 20s", file=sys.stderr, flush=True)
            time.sleep(20)
    raise RuntimeError("Failed after retries; aborting politely.")


def parse_entries(xml: bytes, notice_type: str) -> tuple[list[dict], int]:
    root = etree.fromstring(xml)
    total = int(root.findtext("f:total", default="0", namespaces=NS))
    rows = []
    for e in root.findall("a:entry", NS):
        c = e.find("a:content", NS)
        content = " ".join(c.itertext()).strip() if c is not None else ""
        m = COMPANY_NO_RE.search(content)
        number = m.group(1).replace(" ", "").upper() if m else None
        if number and number.isdigit():
            number = number.zfill(8)
        rows.append(
            {
                "notice_id": (e.findtext("a:id", default="", namespaces=NS)).rsplit("/", 1)[-1],
                "notice_code": notice_type,
                "company_name": e.findtext("a:title", default=None, namespaces=NS),
                "company_number": number,
                "published_date": (e.findtext("a:published", default="", namespaces=NS))[:10] or None,
                "content_snippet": content[:300],
            }
        )
    return rows, total


def total_only(notice_type: str, start: str, end: str) -> int:
    params = {
        "noticetypes": notice_type,
        "start-publish-date": start,
        "end-publish-date": end,
        "results-page-size": 1,
        "results-page": 1,
    }
    _, total = parse_entries(fetch(params), notice_type)
    time.sleep(DELAY)
    return total


def bulk_pull(notice_type: str, start: str, end: str) -> list[dict]:
    params = {
        "noticetypes": notice_type,
        "start-publish-date": start,
        "end-publish-date": end,
        "results-page-size": 100,
        "results-page": 1,
    }
    rows, total = parse_entries(fetch(params), notice_type)
    n_pages = -(-total // 100)
    print(f"{notice_type} {start}..{end}: {total:,} notices, {n_pages} pages", flush=True)
    out = list(rows)
    for page in range(2, n_pages + 1):
        time.sleep(DELAY)
        params["results-page"] = page
        rows, _ = parse_entries(fetch(params), notice_type)
        out.extend(rows)
        if page % 25 == 0:
            print(f"  ...page {page}/{n_pages} ({len(out):,} rows)", flush=True)
    time.sleep(DELAY)
    return out


def main() -> None:
    # A. Year totals (existence and backfill-depth check)
    year_rows = []
    for nt, years in [
        ("2450", range(2010, 2027)),
        ("2461", range(2015, 2027)),
        ("2451", range(2022, 2027)),
    ]:
        for y in years:
            end = END if y == 2026 else f"{y}-12-31"
            t = total_only(nt, f"{y}-01-01", end)
            year_rows.append({"notice_code": nt, "year": y, "feed_total": t})
            print(f"  total {nt} {y}: {t:,}", flush=True)
    pd.DataFrame(year_rows).to_csv(RAW / "gazette_year_totals.csv", index=False)

    # B. Bulk pulls
    all_rows: list[dict] = []
    all_rows += bulk_pull("2450", "2022-01-01", END)
    all_rows += bulk_pull("2461", "2022-01-01", END)
    all_rows += bulk_pull("2452", "2025-01-01", END)
    df = pd.DataFrame(all_rows).drop_duplicates(subset="notice_id")
    df.to_parquet(RAW / "gazette_feed_uk18.parquet", index=False)
    print(f"Wrote {len(df):,} unique feed rows -> gazette_feed_uk18.parquet", flush=True)

    # C. Backfill id samples for the 2016/2019 petitioner-parse checks
    back = []
    for y in (2016, 2019):
        params = {
            "noticetypes": "2450",
            "start-publish-date": f"{y}-05-01",
            "end-publish-date": f"{y}-07-31",
            "results-page-size": 100,
            "results-page": 1,
        }
        rows, total = parse_entries(fetch(params), "2450")
        time.sleep(DELAY)
        for r in rows:
            r["backfill_year"] = y
        back.extend(rows)
        print(f"backfill {y} (May-Jul window): total {total:,}, sampled page of {len(rows)}", flush=True)
    pd.DataFrame(back).to_csv(RAW / "gazette_backfill_ids.csv", index=False)
    print("DONE 01_pull_gazette", flush=True)


if __name__ == "__main__":
    main()
