#!/usr/bin/env python3
"""UK18 (CR-3): fetch full notice text for a stratified sample of Gazette notices.

The all-notices feed truncates notice content at about 200 characters, before the
petitioner name. Per-notice structured XML (https://www.thegazette.co.uk/notice/<id>/data.xml,
anonymous, open) carries the full text including "presented on <date> by <petitioner>
of <address>". This script fetches a seeded stratified sample to quantify, at Stage-0,
petitioner-name parseability by year (the named G1 gate), company-number extraction,
and petition-to-order sequencing.

Sample design (SEED=0):
  2450 petitions: 60 per publication year 2022-2026 (from the bulk feed pull)
  2450 backfill:  30 each for 2016 and 2019 (from gazette_backfill_ids.csv)
  2461 dismissals: 25 across 2022-2026
Fair use: 3.5 s delay between requests (well under 5 requests / 10 s).

Output: data/raw/notice_sample_fulltext.parquet
"""
from __future__ import annotations

import re
import sys
import time
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = RAW / "notice_sample_fulltext.parquet"

UA = "UK-papers-shared-infra/0.1 (research pipeline; contact: kieranzhane@gmail.com)"
DELAY = 3.5
SEED = 0


def fetch_notice(notice_id: str, retries: int = 4) -> str | None:
    url = f"https://www.thegazette.co.uk/notice/{notice_id}/data.xml"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            if exc.code in (404, 410):
                return None
            if exc.code == 429 or exc.code >= 500:
                wait = 30 * (attempt + 1)
                print(f"  HTTP {exc.code} on {notice_id}; backing off {wait}s", file=sys.stderr, flush=True)
                time.sleep(wait)
                continue
            return None
        except Exception as exc:
            print(f"  network error on {notice_id} ({exc}); retry in 20s", file=sys.stderr, flush=True)
            time.sleep(20)
    return None


def squeeze(xml: str) -> str:
    txt = re.sub(r"<[^>]+>", " ", xml)
    return re.sub(r"\s+", " ", txt).strip()


def main() -> None:
    rng = np.random.default_rng(SEED)
    feed = pd.read_parquet(RAW / "gazette_feed_uk18.parquet")
    feed["year"] = feed["published_date"].str[:4]

    frames = []
    pet = feed[feed.notice_code == "2450"]
    for y in ["2022", "2023", "2024", "2025", "2026"]:
        g = pet[pet.year == y]
        take = min(60, len(g))
        frames.append(g.sample(n=take, random_state=int(rng.integers(1 << 31))).assign(stratum=f"2450_{y}"))
    dis = feed[feed.notice_code == "2461"]
    take = min(25, len(dis))
    frames.append(dis.sample(n=take, random_state=int(rng.integers(1 << 31))).assign(stratum="2461_2022_2026"))

    back = pd.read_csv(RAW / "gazette_backfill_ids.csv", dtype={"notice_id": str})
    for y in (2016, 2019):
        g = back[back.backfill_year == y]
        take = min(30, len(g))
        s = g.sample(n=take, random_state=int(rng.integers(1 << 31)))
        s = s.assign(stratum=f"2450_backfill_{y}", notice_code="2450")
        frames.append(s[["notice_id", "notice_code", "company_name", "published_date", "stratum"]])

    sample = pd.concat(frames, ignore_index=True)
    sample = sample.drop_duplicates(subset="notice_id")
    print(f"sample size: {len(sample)} notices", flush=True)

    rows = []
    for i, r in enumerate(sample.itertuples(), 1):
        xml = fetch_notice(str(r.notice_id))
        rows.append(
            {
                "notice_id": str(r.notice_id),
                "notice_code": r.notice_code,
                "stratum": r.stratum,
                "published_date": r.published_date,
                "company_name": r.company_name,
                "full_text": squeeze(xml) if xml else None,
                "fetch_ok": xml is not None,
            }
        )
        if i % 25 == 0:
            print(f"  ...fetched {i}/{len(sample)}", flush=True)
        time.sleep(DELAY)

    df = pd.DataFrame(rows)
    df.to_parquet(OUT, index=False)
    ok = df.fetch_ok.sum()
    print(f"Wrote {len(df)} rows ({ok} fetched ok) -> {OUT}", flush=True)
    print("DONE 03_fetch_notice_sample", flush=True)


if __name__ == "__main__":
    main()
