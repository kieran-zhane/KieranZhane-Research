#!/usr/bin/env python3
"""
00_stage0_age_bands.py — STAGE 0 identification check for UK-5 (Flood Re RDD).

QUESTION (decides whether the paper proceeds at all):
Can the Flood Re eligibility cutoff — homes built before 1 January 2009 are
eligible, homes built on/after it are permanently ineligible — be resolved as a
running variable from the public data on disk?

The candidate running variable is EPC `construction_age_band` in the domestic
register (02-datasets/data/raw/epc/certificates-2012..2026.csv, read in place,
never copied — chunked streaming per UK04's 00_epc_aggregate.py approach).

WHAT THIS SCRIPT COMPUTES (single streaming pass, bounded memory):
  1. The complete value distribution of `construction_age_band` — every distinct
     value with its certificate count, and counts by lodgement-file year.
     This establishes whether 1 Jan 2009 is a band boundary or interior.
  2. For exact-year values (regex ^\\d{4}$) in 2000-2020: a cross-tab against
     `transaction_type`, to show WHERE exact years come from (new-dwelling
     lodgements vs RdSAP existing-dwelling assessments).
  3. Distinct-UPRN counts for exact years 2003-2015 and for the age bands whose
     intervals surround/contain 2009, so the exact-year subset can be sized
     against the cohort it would have to represent.

Outputs (data/processed/, all small, committed):
  stage0_age_band_value_counts.csv        value x certificate count x n_files
  stage0_age_band_by_lodgement_year.csv   value x lodgement-file-year counts
  stage0_exact_year_by_transaction.csv    exact-year value x transaction_type
  stage0_uprn_dedup_counts.csv            tracked value x distinct UPRNs
  stage0_summary.txt                      printed verdict inputs

Usage:
    python3 code/00_stage0_age_bands.py            # all files, ~21 GB streamed
    python3 code/00_stage0_age_bands.py 2012 2013  # file-year range (testing)
"""

from __future__ import annotations

import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd

EPC_DIR = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/02-datasets/data/raw/epc"
)
OUT_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"

USECOLS = ["construction_age_band", "transaction_type", "uprn"]
CHUNK = 1_000_000

EXACT_YEAR_RE = re.compile(r"^\d{4}$")

# Values for which distinct UPRNs are collected (bounded sets):
# exact years bracketing the cutoff, and every band form whose interval
# contains or abuts 2009 in any country prefix observed in the register.
TRACK_YEARS = {str(y) for y in range(2003, 2016)}
TRACK_BAND_CORES = {
    "2003-2006",
    "2007 onwards",
    "2007-2011",
    "2012 onwards",
}


def band_core(v: str) -> str:
    """Strip a country prefix like 'England and Wales: ' if present."""
    return v.split(": ", 1)[1] if ": " in v else v


def year_files(lo: int, hi: int) -> list[Path]:
    return [
        EPC_DIR / f"certificates-{y}.csv"
        for y in range(lo, hi + 1)
        if (EPC_DIR / f"certificates-{y}.csv").exists()
    ]


def main() -> None:
    lo, hi = 2012, 2026
    if len(sys.argv) == 3:
        lo, hi = int(sys.argv[1]), int(sys.argv[2])
    files = year_files(lo, hi)
    if not files:
        sys.exit("no certificate files found")

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    value_counts: Counter[str] = Counter()
    value_by_fileyear: dict[str, Counter[int]] = defaultdict(Counter)
    exact_by_transaction: Counter[tuple[str, str]] = Counter()
    uprn_sets: dict[str, set[int]] = defaultdict(set)
    uprn_missing: Counter[str] = Counter()
    total_rows = 0
    rows_per_file: dict[int, int] = {}

    for f in files:
        fy = int(f.stem.split("-")[1])
        n = 0
        for chunk in pd.read_csv(
            f, usecols=USECOLS, dtype=str, chunksize=CHUNK,
            encoding="utf-8", on_bad_lines="skip", low_memory=False,
        ):
            n += len(chunk)
            age = chunk["construction_age_band"].fillna("").str.strip()
            vc = age.value_counts()
            for v, c in vc.items():
                value_counts[v] += int(c)
                value_by_fileyear[v][fy] += int(c)

            # exact-year x transaction_type
            is_exact = age.str.match(EXACT_YEAR_RE)
            if is_exact.any():
                sub = chunk.loc[is_exact]
                sub_age = age[is_exact]
                keep = sub_age.between("2000", "2020")  # lexical == numeric here
                if keep.any():
                    tt = sub.loc[keep, "transaction_type"].fillna("").str.strip().str.lower()
                    for (a, t), c in (
                        pd.DataFrame({"a": sub_age[keep], "t": tt})
                        .groupby(["a", "t"]).size().items()
                    ):
                        exact_by_transaction[(a, t)] += int(c)

            # distinct UPRNs for tracked values
            tracked = age.map(
                lambda v: v if (v in TRACK_YEARS or band_core(v) in TRACK_BAND_CORES) else None
            )
            mask = tracked.notna()
            if mask.any():
                sub = chunk.loc[mask, "uprn"].fillna("")
                for v, u in zip(tracked[mask], sub):
                    key = v if v in TRACK_YEARS else band_core(v)
                    u = u.strip()
                    if u and u.replace(".", "", 1).isdigit():
                        uprn_sets[key].add(int(float(u)))
                    else:
                        uprn_missing[key] += 1
        rows_per_file[fy] = n
        total_rows += n
        print(f"{f.name}: {n:,} rows", flush=True)

    # ---- outputs -----------------------------------------------------------
    pd.DataFrame(
        [(v, c) for v, c in value_counts.most_common()],
        columns=["construction_age_band", "certificates"],
    ).to_csv(OUT_DIR / "stage0_age_band_value_counts.csv", index=False)

    fy_rows = []
    for v, ctr in value_by_fileyear.items():
        for fy, c in sorted(ctr.items()):
            fy_rows.append((v, fy, c))
    pd.DataFrame(
        fy_rows, columns=["construction_age_band", "lodgement_file_year", "certificates"]
    ).to_csv(OUT_DIR / "stage0_age_band_by_lodgement_year.csv", index=False)

    pd.DataFrame(
        [(a, t, c) for (a, t), c in sorted(exact_by_transaction.items())],
        columns=["exact_year", "transaction_type", "certificates"],
    ).to_csv(OUT_DIR / "stage0_exact_year_by_transaction.csv", index=False)

    pd.DataFrame(
        [
            (k, len(s), uprn_missing.get(k, 0))
            for k, s in sorted(uprn_sets.items())
        ],
        columns=["tracked_value", "distinct_uprns", "certs_missing_uprn"],
    ).to_csv(OUT_DIR / "stage0_uprn_dedup_counts.csv", index=False)

    # ---- summary -----------------------------------------------------------
    lines = []
    lines.append(f"total certificate rows streamed: {total_rows:,}")
    for fy in sorted(rows_per_file):
        lines.append(f"  certificates-{fy}.csv: {rows_per_file[fy]:,}")
    lines.append("")
    lines.append(f"distinct construction_age_band values: {len(value_counts):,}")
    lines.append("")
    lines.append("top 40 values:")
    for v, c in value_counts.most_common(40):
        lines.append(f"  {v!r}: {c:,}")
    lines.append("")
    lines.append("band values (non-exact-year), full list:")
    for v, c in value_counts.most_common():
        if not EXACT_YEAR_RE.match(v):
            lines.append(f"  {v!r}: {c:,}")
    lines.append("")
    lines.append("distinct UPRNs, tracked values:")
    for k, s in sorted(uprn_sets.items()):
        lines.append(f"  {k}: {len(s):,} (certs missing uprn: {uprn_missing.get(k, 0):,})")
    txt = "\n".join(lines)
    (OUT_DIR / "stage0_summary.txt").write_text(txt)
    print(txt)


if __name__ == "__main__":
    main()
