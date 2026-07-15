#!/usr/bin/env python3
"""Parse the Companies House Basic Company Data snapshot (zipped CSV) to parquet.

Input : data/raw/BasicCompanyDataAsOneFile-YYYY-MM-DD.zip (CSV inside, ~2.8 GB)
Output: data/processed/companies_basic.parquet

Keeps: company number, name, status, category, incorporation/dissolution dates,
SIC codes (text + extracted 5-digit code), registered address + postcode,
accounts category (audit-exemption proxy used by UK-10).

Streamed in 200k-row chunks so peak memory stays ~ a few hundred MB.
Run:  .venv/bin/python code/basic_data_parse.py [path-to-zip]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
from tqdm import tqdm

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed" / "companies_basic.parquet"

KEEP = {
    # source column (post-strip) -> output column
    "CompanyName": "company_name",
    "CompanyNumber": "company_number",
    "CompanyStatus": "company_status",
    "CompanyCategory": "company_category",
    "IncorporationDate": "incorporation_date",
    "DissolutionDate": "dissolution_date",
    "RegAddress.AddressLine1": "address_line1",
    "RegAddress.PostTown": "post_town",
    "RegAddress.County": "county",
    "RegAddress.Country": "country",
    "RegAddress.PostCode": "postcode",
    "SICCode.SicText_1": "sic_text_1",
    "SICCode.SicText_2": "sic_text_2",
    "SICCode.SicText_3": "sic_text_3",
    "SICCode.SicText_4": "sic_text_4",
    "Accounts.AccountCategory": "accounts_category",
}

SIC_RE = re.compile(r"^(\d{4,5})")

SCHEMA = pa.schema(
    [pa.field(c, pa.string()) for c in KEEP.values()]
    + [pa.field("sic_code_1", pa.string())]
)


def main() -> None:
    zips = sorted(RAW.glob("BasicCompanyDataAsOneFile-*.zip"))
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else (zips[-1] if zips else None)
    if src is None or not src.exists():
        sys.exit("No BasicCompanyDataAsOneFile-*.zip found in data/raw/")
    print(f"Parsing {src.name} -> {OUT.relative_to(ROOT)}")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    writer = pq.ParquetWriter(OUT, SCHEMA, compression="zstd")
    total = 0
    reader = pd.read_csv(
        src, dtype=str, chunksize=200_000, keep_default_na=False, low_memory=False
    )
    for chunk in tqdm(reader, unit="chunk"):
        # CH headers carry stray leading spaces (e.g. " CompanyNumber")
        chunk.columns = [c.strip() for c in chunk.columns]
        df = chunk[[c for c in KEEP if c in chunk.columns]].rename(columns=KEEP)
        df["company_number"] = df["company_number"].str.strip().str.upper()
        df["postcode"] = df["postcode"].str.strip().str.upper()
        df["sic_code_1"] = (
            df["sic_text_1"].str.extract(SIC_RE, expand=False).fillna("")
        )
        df = df.replace({"": None})
        writer.write_table(pa.Table.from_pandas(df, schema=SCHEMA, preserve_index=False))
        total += len(df)
    writer.close()
    print(f"Wrote {total:,} rows to {OUT}")


if __name__ == "__main__":
    main()
