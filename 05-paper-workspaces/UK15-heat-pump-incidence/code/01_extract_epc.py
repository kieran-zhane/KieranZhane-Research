#!/usr/bin/env python3
"""
01_extract_epc.py - UK-15 G2 pipeline, step 1.

Single streaming pass over the England and Wales domestic EPC register
(certificates-2012.csv .. certificates-2026.csv, ~23.5M rows, 68 GB) that
produces everything the incidence analysis needs at once:

  (a) every heat-pump lodgement, with the property attributes the paper uses
      (data/processed/hp_lodgements.parquet);
  (b) postcode-level denominators and context counts
      (data/processed/pc_stock.parquet):
        n_cert_all        all domestic certificates 2012-2026
        n_cert_bus        certificates lodged in the BUS window
        n_uprn_distinct   distinct UPRNs ever certified (EPC-covered stock)
        n_fuel_known      certificates with a non-missing main_fuel
        n_mainsgas        certificates whose main_fuel is mains gas
        n_eco_bus         ECO-assessment lodgements in the BUS window
                          (the internal targeted-scheme benchmark)
  (c) a lodgement-month x heat-pump count series (data/processed/month_counts.csv).

Deterministic: no sampling, no wall-clock dependence. SEED fixed for the
programme convention even though nothing here is stochastic.
"""

from __future__ import annotations

import re
import time
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parent.parent
EPC_DIR = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/02-datasets/data/raw/epc"
)
PROC = WS / "data" / "processed"

CHUNK = 400_000
BUS_START = "2022-05-23"
BUS_END = "2026-03-31"

HP_RE = re.compile(r"heat pump|pwmp gwres", re.IGNORECASE)
GAS_RE = re.compile(r"mains gas", re.IGNORECASE)

USECOLS = [
    "postcode", "lodgement_date", "mainheat_description", "main_fuel",
    "uprn", "tenure", "transaction_type", "property_type", "built_form",
    "construction_age_band", "total_floor_area", "mains_gas_flag",
    "current_energy_rating", "local_authority", "local_authority_label",
    "country",
]
KEEP_HP = [
    "postcode", "lodgement_date", "main_fuel", "uprn", "tenure",
    "transaction_type", "property_type", "built_form",
    "construction_age_band", "total_floor_area", "mains_gas_flag",
    "current_energy_rating", "local_authority", "local_authority_label",
    "country", "hp_subtype",
]


def year_files() -> list[Path]:
    return [EPC_DIR / f"certificates-{y}.csv" for y in range(2012, 2027)
            if (EPC_DIR / f"certificates-{y}.csv").exists()]


def hp_subtype(md: pd.Series) -> pd.Series:
    low = md.fillna("").str.lower()
    out = pd.Series("other_hp", index=md.index, dtype=object)
    out[low.str.contains("ground source|ground-source|ddaear")] = "ground_source"
    out[low.str.contains("air source|air-source|awyr")] = "air_source"
    out[low.str.contains("water source|water-source")] = "water_source"
    out[low.str.contains("community")] = "community"
    return out


def main() -> None:
    PROC.mkdir(parents=True, exist_ok=True)
    hp_parts: list[pd.DataFrame] = []
    stock_parts: list[pd.DataFrame] = []
    month_parts: list[pd.DataFrame] = []
    uprn_pc: list[pd.DataFrame] = []
    t0 = time.time()
    n_total = 0

    for f in year_files():
        n_file = 0
        s_acc: list[pd.DataFrame] = []
        u_acc: list[pd.DataFrame] = []
        for ch in pd.read_csv(f, usecols=USECOLS, dtype=str, chunksize=CHUNK,
                              encoding="utf-8", on_bad_lines="skip",
                              low_memory=False):
            n_file += len(ch)
            ch["postcode"] = ch["postcode"].fillna("").str.upper().str.replace(
                r"\s+", " ", regex=True).str.strip()
            ld = ch["lodgement_date"].fillna("")
            in_bus = (ld >= BUS_START) & (ld <= BUS_END)
            fuel = ch["main_fuel"].fillna("")
            tt = ch["transaction_type"].fillna("").str.lower()

            s = pd.DataFrame({
                "postcode": ch["postcode"],
                "n_cert_all": 1,
                "n_cert_bus": in_bus.astype("int32"),
                "n_fuel_known": (fuel != "").astype("int32"),
                "n_mainsgas": fuel.str.contains(GAS_RE).astype("int32"),
                "n_eco_bus": (in_bus & tt.str.contains("eco assessment")
                              ).astype("int32"),
            }).groupby("postcode", sort=False).sum()
            s_acc.append(s)

            u = pd.DataFrame({
                "uprn": pd.to_numeric(ch["uprn"], errors="coerce"),
                "postcode": ch["postcode"],
            }).dropna(subset=["uprn"])
            u["uprn"] = u["uprn"].astype("int64")
            u_acc.append(u.drop_duplicates("uprn"))

            hp = ch["mainheat_description"].fillna("").str.contains(HP_RE)
            if hp.any():
                d = ch.loc[hp].copy()
                d["hp_subtype"] = hp_subtype(d["mainheat_description"])
                hp_parts.append(d[KEEP_HP])

            m = pd.DataFrame({
                "month": ld.str.slice(0, 7),
                "n_cert": 1,
                "n_hp": hp.astype("int32"),
            }).groupby("month", sort=False).sum()
            month_parts.append(m)

        stock_parts.append(pd.concat(s_acc).groupby(level=0).sum())
        uprn_pc.append(pd.concat(u_acc, ignore_index=True)
                       .drop_duplicates("uprn"))
        n_total += n_file
        print(f"  {f.name}: {n_file:,} rows, cum {n_total:,}, "
              f"{time.time() - t0:.0f}s", flush=True)

    hp = pd.concat(hp_parts, ignore_index=True)
    hp["total_floor_area"] = pd.to_numeric(hp["total_floor_area"],
                                           errors="coerce")
    hp.to_parquet(PROC / "hp_lodgements.parquet", index=False)
    print(f"hp_lodgements: {len(hp):,} rows -> hp_lodgements.parquet")

    stock = pd.concat(stock_parts).groupby(level=0).sum()
    up = (pd.concat(uprn_pc, ignore_index=True)
          .drop_duplicates("uprn")
          .groupby("postcode").size().rename("n_uprn_distinct"))
    stock = stock.join(up, how="left")
    stock["n_uprn_distinct"] = stock["n_uprn_distinct"].fillna(0).astype("int64")
    stock = stock.reset_index()
    stock.to_parquet(PROC / "pc_stock.parquet", index=False)
    print(f"pc_stock: {len(stock):,} postcodes, "
          f"{int(stock['n_cert_all'].sum()):,} certificates, "
          f"{int(stock['n_uprn_distinct'].sum()):,} distinct UPRNs")

    mc = pd.concat(month_parts).groupby(level=0).sum().sort_index()
    mc.to_csv(PROC / "month_counts.csv")
    print(f"month_counts: {len(mc)} months -> month_counts.csv")
    print(f"total rows streamed: {n_total:,} in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
