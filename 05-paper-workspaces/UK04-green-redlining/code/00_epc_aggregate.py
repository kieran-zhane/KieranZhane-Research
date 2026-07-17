#!/usr/bin/env python3
"""
00_epc_aggregate.py — collapse the 23.5M-row domestic EPC register to a small,
committed LA x lodgement-year x band x tenure count table.

WHY THIS EXISTS
---------------
The rebuild design (2026 EPC-C announcement, identified off the private-rented
margin) needs only three inputs from the register, all aggregate:
  - D-or-below band share of stock, by local authority
  - private-rented share, by local authority
  - the same, resolved by tenure, so the D-share x PRS interaction is computable

It does NOT need the 68 GB register resident. Streaming each annual file in
bounded-memory chunks and keeping five columns collapses it to a ~KB table. The
earlier rebuild attempts stalled trying to hold the register whole; this removes
that bottleneck once, reproducibly, and the output is small enough to commit.

The register is read in place (gitignored, never copied). Output:
  data/processed/epc_la_year_band_tenure.csv   (the aggregate; committed)

Usage:
    python3 code/00_epc_aggregate.py            # all years 2012-2026
    python3 code/00_epc_aggregate.py 2019 2026  # a year range
"""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

EPC_DIR = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/02-datasets/data/raw/epc"
)
OUT = Path(__file__).resolve().parent.parent / "data" / "processed" / "epc_la_year_band_tenure.csv"

USECOLS = [
    "local_authority",
    "local_authority_label",
    "current_energy_rating",
    "tenure",
    "lodgement_date",
]
CHUNK = 500_000  # rows; ~five columns of str, comfortably bounded

# Normalise the four tenure strings to three analysis categories.
TENURE_MAP = {
    "owner-occupied": "owner",
    "rented (private)": "private_rented",
    "rented (social)": "social_rented",
    "unknown": "unknown",
    "": "unknown",
}
VALID_BANDS = set("ABCDEFG")


def year_files(lo: int, hi: int) -> list[Path]:
    out = []
    for y in range(lo, hi + 1):
        f = EPC_DIR / f"certificates-{y}.csv"
        if f.exists():
            out.append(f)
    return out


def process(files: list[Path]) -> pd.DataFrame:
    parts: list[pd.DataFrame] = []
    for f in files:
        n_rows = 0
        for chunk in pd.read_csv(
            f, usecols=USECOLS, dtype=str, chunksize=CHUNK,
            encoding="utf-8", on_bad_lines="skip", low_memory=False,
        ):
            n_rows += len(chunk)
            chunk["band"] = chunk["current_energy_rating"].str.strip().str.upper()
            chunk = chunk[chunk["band"].isin(VALID_BANDS)]
            chunk["tenure_cat"] = (
                chunk["tenure"].str.strip().str.lower().map(TENURE_MAP).fillna("unknown")
            )
            # lodgement year drives "stock as lodged" composition
            chunk["ly"] = chunk["lodgement_date"].str.slice(0, 4)
            g = (
                chunk.groupby(
                    ["local_authority", "local_authority_label", "ly", "band", "tenure_cat"],
                    dropna=False,
                )
                .size()
                .rename("n")
                .reset_index()
            )
            parts.append(g)
        print(f"  {f.name}: {n_rows:,} rows streamed", flush=True)

    agg = (
        pd.concat(parts, ignore_index=True)
        .groupby(
            ["local_authority", "local_authority_label", "ly", "band", "tenure_cat"],
            dropna=False,
        )["n"]
        .sum()
        .reset_index()
    )
    return agg


def main() -> None:
    lo, hi = 2012, 2026
    if len(sys.argv) == 3:
        lo, hi = int(sys.argv[1]), int(sys.argv[2])
    files = year_files(lo, hi)
    if not files:
        sys.exit(f"No certificate files for {lo}-{hi} in {EPC_DIR}")
    print(f"Aggregating {len(files)} annual file(s), {lo}-{hi} …", flush=True)

    agg = process(files)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    agg.to_csv(OUT, index=False)

    total = agg["n"].sum()
    las = agg["local_authority"].nunique()
    print(f"\n-> {OUT.name}: {len(agg):,} rows, {las} local authorities, "
          f"{total:,} certificates, {OUT.stat().st_size/1e3:.0f} KB")


if __name__ == "__main__":
    main()
