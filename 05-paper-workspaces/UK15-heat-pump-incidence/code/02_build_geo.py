#!/usr/bin/env python3
"""
02_build_geo.py - UK-15 G2 pipeline, step 2.

Builds the LSOA-2011 analysis frame that carries every denominator and every
confound control the incidence analysis and its attack need:

  households        DESNZ fuel-poverty sub-regional Table 4 (LSOA 2021 household
                    counts, England, 2024), apportioned to LSOA 2011 with an
                    ONSPD postcode crosswalk weighted by EPC dwelling stock.
  imd_rank/decile   IMD 2019 File 7 (England, LSOA 2011).
  gas_share         share of all 2012-2026 certificates in the LSOA whose
                    main_fuel is mains gas: an area-level gas-grid connection
                    measure built from the register itself, used because the
                    per-certificate mains_gas_flag is missing on 58 per cent of
                    heat-pump rows.
  rural             ONSPD RUC2011 (D/E/F = rural), dwelling-weighted share and
                    modal class.
  median_price      Land Registry Price Paid 2019-2026 median by LSOA.
  n_cert_*/n_eco_*  EPC lodgement counts, the alternative denominators.

Deterministic. Reads pc_stock.parquet from step 1.
"""

from __future__ import annotations

import time
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parent.parent
PROC = WS / "data" / "processed"
UK04 = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/05-paper-workspaces/UK04-green-redlining/data/raw"
)
DS = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/02-datasets/data/raw"
)
ONSPD = UK04 / "ONSPD_FEB_2026.zip"
IMD = UK04 / "IoD2019_File7_all_scores_ranks_deciles_LSOA.csv"
FP = DS / "fuel_poverty" / "fuel-poverty-sub-regional-2026-2024-data-tables.xlsx"
PP_YEARS = range(2019, 2027)

ONSPD_COLS = ["pcds", "doterm", "lsoa11cd", "lsoa21cd", "ruc11ind",
              "lad25cd", "ctry25cd"]


def load_onspd() -> pd.DataFrame:
    t0 = time.time()
    parts = []
    with zipfile.ZipFile(ONSPD) as z:
        names = [n for n in z.namelist()
                 if n.startswith("Data/multi_csv/") and n.endswith(".csv")]
        for n in sorted(names):
            with z.open(n) as fh:
                d = pd.read_csv(fh, usecols=ONSPD_COLS, dtype=str,
                                low_memory=False)
            d = d[d["ctry25cd"].isin(["E92000001", "W92000004"])]
            parts.append(d)
    pc = pd.concat(parts, ignore_index=True)
    pc["postcode"] = (pc["pcds"].str.upper()
                      .str.replace(r"\s+", " ", regex=True).str.strip())
    pc = pc.drop(columns=["pcds"])
    print(f"  ONSPD: {len(pc):,} E&W postcodes ({time.time() - t0:.0f}s)")
    return pc


def load_price_by_lsoa(pc: pd.DataFrame) -> pd.DataFrame:
    """Median Land Registry price 2019-2026 by LSOA 2011."""
    t0 = time.time()
    cols = ["pid", "price", "date", "postcode", "ptype", "newbuild", "dur",
            "paon", "saon", "street", "loc", "town", "district", "county",
            "cat", "status"]
    m = pc.set_index("postcode")["lsoa11cd"]
    parts = []
    for y in PP_YEARS:
        f = UK04 / f"pp-{y}.csv"
        if not f.exists():
            continue
        d = pd.read_csv(f, names=cols, header=None,
                        usecols=["price", "postcode", "cat", "newbuild"],
                        dtype={"postcode": str, "cat": str, "newbuild": str})
        d = d[(d["cat"] == "A") & d["postcode"].notna()]
        d["postcode"] = (d["postcode"].str.upper()
                         .str.replace(r"\s+", " ", regex=True).str.strip())
        d["lsoa11cd"] = d["postcode"].map(m)
        d = d.dropna(subset=["lsoa11cd"])
        parts.append(d[["lsoa11cd", "price"]])
    p = pd.concat(parts, ignore_index=True)
    g = p.groupby("lsoa11cd")["price"].agg(
        median_price="median", n_price_txn="size").reset_index()
    print(f"  price paid: {len(p):,} arms-length sales 2019-2026, "
          f"{len(g):,} LSOAs ({time.time() - t0:.0f}s)")
    return g


def main() -> None:
    print("=== 02 build geo frame ===", flush=True)
    pc = load_onspd()
    stock = pd.read_parquet(PROC / "pc_stock.parquet")
    print(f"  pc_stock: {len(stock):,} postcodes from the register")

    pc = pc.merge(stock, on="postcode", how="left")
    for c in ["n_cert_all", "n_cert_bus", "n_fuel_known", "n_mainsgas",
              "n_eco_bus", "n_uprn_distinct"]:
        pc[c] = pc[c].fillna(0).astype("int64")

    # ---- households: LSOA21 (fuel poverty) apportioned onto LSOA11 ---------
    fp = pd.read_excel(FP, sheet_name="Table 4", skiprows=2)
    fp = fp.rename(columns={"LSOA Code": "lsoa21cd",
                            "Number of households": "households21"})
    fp = fp[fp["lsoa21cd"].astype(str).str.match(r"^E01\d{6}$")]
    fp["households21"] = pd.to_numeric(fp["households21"], errors="coerce")
    fp = fp.dropna(subset=["households21"])[["lsoa21cd", "households21"]]
    print(f"  fuel poverty LSOA21: {len(fp):,} LSOAs, "
          f"{int(fp['households21'].sum()):,} households (England)")

    live = pc[pc["doterm"].isna()].copy()
    # apportionment weight: EPC dwelling stock, equal weight where stock is 0
    live["w"] = live["n_uprn_distinct"].astype(float)
    tot21 = live.groupby("lsoa21cd")["w"].transform("sum")
    live["w"] = np.where(tot21 > 0, live["w"], 1.0)
    tot21 = live.groupby("lsoa21cd")["w"].transform("sum")
    live["share21"] = live["w"] / tot21
    live = live.merge(fp, on="lsoa21cd", how="left")
    live["hh_pc"] = live["households21"] * live["share21"]
    hh11 = (live.dropna(subset=["hh_pc"]).groupby("lsoa11cd")["hh_pc"].sum()
            .rename("households").reset_index())
    print(f"  households apportioned to {len(hh11):,} LSOA11s, "
          f"total {hh11['households'].sum():,.0f}")

    # ---- rural / urban, dwelling weighted --------------------------------
    pc["rural_flag"] = pc["ruc11ind"].fillna("").str[0].isin(
        list("DEF")).astype(int)
    w = pc["n_uprn_distinct"].clip(lower=0).astype(float)
    pc["_w"] = np.where(w > 0, w, 0.0)
    ru = pc.groupby("lsoa11cd").apply(
        lambda d: pd.Series({
            "rural_share": (float((d["_w"] * d["rural_flag"]).sum() /
                                  d["_w"].sum()) if d["_w"].sum() > 0
                            else float(d["rural_flag"].mean())),
        }), include_groups=False).reset_index()

    # ---- register-derived LSOA aggregates --------------------------------
    agg = (pc.groupby("lsoa11cd")[["n_cert_all", "n_cert_bus", "n_fuel_known",
                                   "n_mainsgas", "n_eco_bus",
                                   "n_uprn_distinct"]].sum().reset_index())
    agg["gas_share"] = np.where(agg["n_fuel_known"] > 0,
                                agg["n_mainsgas"] / agg["n_fuel_known"],
                                np.nan)

    # ---- IMD -------------------------------------------------------------
    imd = pd.read_csv(IMD)
    imd = imd.rename(columns={
        "LSOA code (2011)": "lsoa11cd",
        "Index of Multiple Deprivation (IMD) Rank (where 1 is most deprived)":
            "imd_rank",
        "Index of Multiple Deprivation (IMD) Decile (where 1 is most deprived "
        "10% of LSOAs)": "imd_decile",
        "Local Authority District code (2019)": "lad19cd",
    })[["lsoa11cd", "imd_rank", "imd_decile", "lad19cd"]]
    print(f"  IMD 2019: {len(imd):,} English LSOAs")

    price = load_price_by_lsoa(pc)

    ctry = (pc.groupby("lsoa11cd")["ctry25cd"]
            .agg(lambda s: s.mode().iloc[0] if len(s.mode()) else None)
            .rename("country_code").reset_index())

    frame = (agg.merge(hh11, on="lsoa11cd", how="left")
                .merge(ru, on="lsoa11cd", how="left")
                .merge(imd, on="lsoa11cd", how="left")
                .merge(price, on="lsoa11cd", how="left")
                .merge(ctry, on="lsoa11cd", how="left"))
    frame = frame[frame["lsoa11cd"].astype(str).str.match(r"^[EW]01\d{6}$")]
    frame.to_parquet(PROC / "lsoa_frame.parquet", index=False)

    eng = frame[frame["lsoa11cd"].str.startswith("E01")]
    print(f"\n  lsoa_frame: {len(frame):,} LSOAs "
          f"({len(eng):,} English), households "
          f"{frame['households'].sum():,.0f}")
    print(f"  with IMD decile: {frame['imd_decile'].notna().sum():,}; "
          f"with households: {frame['households'].notna().sum():,}; "
          f"with median price: {frame['median_price'].notna().sum():,}")
    print(f"  gas_share: mean {frame['gas_share'].mean():.3f}, "
          f"median {frame['gas_share'].median():.3f}")

    # postcode -> lsoa lookup for the heat-pump join
    pc[["postcode", "lsoa11cd", "lsoa21cd", "ruc11ind", "lad25cd",
        "ctry25cd", "rural_flag"]].drop_duplicates("postcode").to_parquet(
        PROC / "postcode_lookup.parquet", index=False)
    print(f"  postcode_lookup: {pc['postcode'].nunique():,} postcodes")


if __name__ == "__main__":
    main()
