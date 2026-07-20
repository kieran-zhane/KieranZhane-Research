#!/usr/bin/env python3
"""UK18 (CR-3): download Insolvency Service company insolvency statistics (June 2026
release, published 2026-07-17) - the independent aggregate cross-check for the Gazette
census. Open data, gov.uk, Open Government Licence v3.0. Attachment URLs resolved via
the gov.uk content API on 2026-07-20.

Outputs under data/raw/insolvency_service/.
"""
from __future__ import annotations

import hashlib
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw" / "insolvency_service"
OUT.mkdir(parents=True, exist_ok=True)

UA = "UK-papers-shared-infra/0.1 (research pipeline; contact: kieranzhane@gmail.com)"

FILES = {
    "long_run_series_jun2026.csv": "https://assets.publishing.service.gov.uk/media/6a57978e31fb6daf3141374b/Long-Run_Series_in_CSV_Format_-_Company_Insolvency_Statistics_June_2026.csv",
    "long_run_series_metadata_jun2026.csv": "https://assets.publishing.service.gov.uk/media/6a5798509e6315445441375c/Metadata_for_Long-Run_Series_in_CSV_Format_-_Company_Insolvency_Statistics_June_2026.csv",
    "data_tables_jun2026.xlsx": "https://assets.publishing.service.gov.uk/media/6a57a5272cbe5d1c179a65bb/Data_Tables_in_Excel__xlsx__Format_-_Company_Insolvency_Statistics_June_2026.xlsx",
    "record_level_ews_jun2026.zip": "https://assets.publishing.service.gov.uk/media/6a57978e31fb6daf3141374c/Record-level_data_for_England_Wales_and_Scotland_-_Company_Insolvency_Statistics_June_2026.zip",
}


def main() -> None:
    for name, url in FILES.items():
        dest = OUT / name
        if dest.exists() and dest.stat().st_size > 0:
            print(f"exists {name} ({dest.stat().st_size:,} B)")
            continue
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = r.read()
        dest.write_bytes(data)
        sha = hashlib.sha256(data).hexdigest()
        print(f"downloaded {name}: {len(data):,} B sha256={sha}")
    print("DONE 02_pull_insolvency_service")


if __name__ == "__main__":
    main()
