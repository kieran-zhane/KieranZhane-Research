#!/usr/bin/env python3
"""
01_stage0_derived.py — derived Stage 0 quantities cited in RESULTS.md and
BLOCKERS.md, computed from the outputs of code/00_stage0_age_bands.py plus the
one Land Registry Price Paid file on disk.

Every number quoted in the Stage 0 verdict that is not a raw count from
00_stage0_age_bands.py is printed here, so the full verdict reproduces with:

    python3 code/00_stage0_age_bands.py
    python3 code/01_stage0_derived.py
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
PROC = ROOT / "data" / "processed"
PPD = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/02-datasets/data/raw/house_prices/pp-2025.csv"
)


def main() -> None:
    u = pd.read_csv(
        PROC / "stage0_uprn_dedup_counts.csv", dtype={"tracked_value": str}
    ).set_index("tracked_value")["distinct_uprns"]
    ey = {y: int(u[str(y)]) for y in range(2003, 2016)}

    print("== exact-year (distinct-UPRN) coverage around the cutoff ==")
    print("exact-year UPRNs, build years 2007-2011 total:",
          sum(ey[y] for y in range(2007, 2012)))
    print("eligible side (2007+2008):", ey[2007] + ey[2008])
    print("ineligible side (2009-2011):", ey[2009] + ey[2010] + ey[2011])
    print("ratio 2011/2008: %.2f" % (ey[2011] / ey[2008]))
    print("ratio 2009/2008: %.3f" % (ey[2009] / ey[2008]))
    print("ratio 2013/2008: %.1f" % (int(u["2013"]) / ey[2008]))
    band_k, band_7on = int(u["2007-2011"]), int(u["2007 onwards"])
    exact_0711 = sum(ey[y] for y in range(2007, 2012))
    denom = band_k + band_7on + exact_0711
    print("band '2007-2011' distinct UPRNs:", band_k)
    print("band '2007 onwards' distinct UPRNs:", band_7on)
    print("exact-year share of observed 2007-2011 cohort values: %.1f%%"
          % (100 * exact_0711 / denom))

    print("\n== register-level shares ==")
    v = pd.read_csv(PROC / "stage0_age_band_value_counts.csv")
    v["core"] = v["construction_age_band"].astype(str).str.replace(
        "England and Wales: ", "", regex=False
    )
    total = int(v["certificates"].sum())
    print("total certificates:", total)
    contains = int(
        v[v["core"].isin(["2007-2011", "2007 onwards"])]["certificates"].sum()
    )
    print("certificates in bands whose interval contains 1 Jan 2009: %d (%.2f%%)"
          % (contains, 100 * contains / total))
    exact = v[v["construction_age_band"].astype(str).str.fullmatch(r"\d{4}")]
    print("certificates carrying any exact 4-digit year:",
          int(exact["certificates"].sum()))
    e0709 = int(
        exact[exact["construction_age_band"].astype(str)
              .isin(["2007", "2008", "2009"])]["certificates"].sum()
    )
    print("certificates with exact year 2007/2008/2009: %d (%.3f%% of register)"
          % (e0709, 100 * e0709 / total))

    vv = v.copy()
    vv["construction_age_band"] = vv["construction_age_band"].astype(str).fillna("")
    is_band = vv["construction_age_band"].str.contains(": ")
    is_year = vv["construction_age_band"].str.fullmatch(r"\d{4}")
    mal = vv[~is_band & ~is_year]
    print("distinct values: %d = %d bands + %d exact years + %d malformed/empty"
          % (len(vv), int(is_band.sum()), int(is_year.sum()), len(mal)))
    print("certificates on malformed/empty values:", int(mal["certificates"].sum()))

    t = pd.read_csv(
        PROC / "stage0_exact_year_by_transaction.csv", dtype={"exact_year": str}
    )
    w = t[t.exact_year.between("2007", "2009")]
    nd = int(w[w.transaction_type == "new dwelling"]["certificates"].sum())
    print("exact-year 2007-2009 certificates: %d; 'new dwelling': %d (%.1f%%)"
          % (int(w["certificates"].sum()), nd, 100 * nd / int(w["certificates"].sum())))

    print("\n== Land Registry PPD on disk ==")
    c: Counter[str] = Counter()
    dates: list[str] = []
    with open(PPD, newline="") as f:
        for row in csv.reader(f):
            c[row[5]] += 1  # col 6: old/new flag (Y = new build at first sale)
            dates.append(row[2])
    print("pp-2025.csv rows:", sum(c.values()), "| new-build flag:", dict(c))
    print("transaction date range:", min(dates), "to", max(dates))


if __name__ == "__main__":
    main()
