"""UK-7: Clean raw downloads into typed parquet tables in data/processed/.

Run:  .venv/bin/python code/02_clean.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
PROC.mkdir(parents=True, exist_ok=True)


def clean_generation() -> pd.DataFrame:
    df = pd.read_csv(RAW / "lccc_actual_cfd_generation.csv")
    df = df.drop(columns=["_id"])
    df["Settlement_Date"] = pd.to_datetime(df["Settlement_Date"].str[:10])
    num_cols = [
        "CFD_Generation_MWh",
        "Avoided_GHG_tonnes_CO2e",
        "Strike_Price_GBP_Per_MWh",
        "CFD_Payments_GBP",
        "Avoided_GHG_Cost_GBP",
        "Market_Reference_Price_GBP_Per_MWh",
        "Weighted_IMRP_GBP_Per_MWh",
    ]
    for c in num_cols:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df["year"] = df["Settlement_Date"].dt.year
    df.to_parquet(PROC / "gen_daily.parquet", index=False)
    return df


def clean_imrp() -> pd.DataFrame:
    df = pd.read_csv(RAW / "lccc_imrp_actuals.csv")
    df = df.drop(columns=["_id"])
    df["date"] = pd.to_datetime(df["IMRP_Date"].str[:10])
    df["sp"] = pd.to_numeric(df["Settlement_Period"], errors="coerce").astype("Int64")
    df["price"] = pd.to_numeric(df["IMRP_Amount"], errors="coerce")
    df = (
        df[["date", "sp", "price"]]
        .dropna()
        .drop_duplicates(subset=["date", "sp"])
        .sort_values(["date", "sp"])
        .reset_index(drop=True)
    )
    df["year"] = df["date"].dt.year
    df.to_parquet(PROC / "imrp_sp.parquet", index=False)
    return df


def clean_mid() -> pd.DataFrame:
    df = pd.read_csv(RAW / "elexon_mid_2016_2026.csv")
    df["settlementDate"] = pd.to_datetime(df["settlementDate"])
    df = df[df["volume"] > 0]  # zero-volume index publications carry no price signal
    # volume-weighted price across data providers (APXMIDP, N2EXMIDP) per SP
    g = df.groupby(["settlementDate", "settlementPeriod"], as_index=False).apply(
        lambda x: pd.Series(
            {
                "price": (x["price"] * x["volume"]).sum() / x["volume"].sum(),
                "volume": x["volume"].sum(),
            }
        ),
        include_groups=False,
    )
    g = g.rename(columns={"settlementDate": "date", "settlementPeriod": "sp"})
    g["year"] = g["date"].dt.year
    g.to_parquet(PROC / "mid_sp.parquet", index=False)
    return g


def clean_contracts() -> pd.DataFrame:
    df = pd.read_csv(RAW / "lccc_cfd_contract_portfolio_status.csv").drop(columns=["_id"])
    df["Maximum_Contract_Capacity_MW"] = pd.to_numeric(
        df["Maximum_Contract_Capacity_MW"], errors="coerce"
    )
    df["Expected_Start_Date"] = pd.to_datetime(
        df["Expected_Start_Date"].astype(str).str[:10], errors="coerce"
    )
    df.to_parquet(PROC / "contracts.parquet", index=False)
    return df


def clean_auction() -> pd.DataFrame:
    df = pd.read_csv(RAW / "lccc_auction_outcomes.csv").drop(columns=["_id"])
    df["Strike_Price_GBP_Per_MWh"] = pd.to_numeric(
        df["Strike_Price_GBP_Per_MWh"], errors="coerce"
    )
    df["Capacity_MW"] = pd.to_numeric(df["Capacity_MW"], errors="coerce")
    df["Delivery_Year"] = pd.to_numeric(df["Delivery_Year"], errors="coerce")
    df.to_parquet(PROC / "auction.parquet", index=False)
    return df


def clean_forecast_payments() -> pd.DataFrame:
    df = pd.read_csv(RAW / "lccc_forecast_cfd_payments.csv").drop(columns=["_id"])
    df["Settlement_Day"] = pd.to_datetime(df["Settlement_Day"].str[:10])
    df["Forecast_CFD_Payments_GBP"] = pd.to_numeric(
        df["Forecast_CFD_Payments_GBP"], errors="coerce"
    )
    df.to_parquet(PROC / "forecast_payments.parquet", index=False)
    return df


def clean_repd() -> pd.DataFrame:
    try:
        df = pd.read_csv(RAW / "repd_q1_2026.csv", low_memory=False)
    except UnicodeDecodeError:
        df = pd.read_csv(RAW / "repd_q1_2026.csv", encoding="cp1252", low_memory=False)
    keep = [
        "Ref ID",
        "Site Name",
        "Technology Type",
        "Installed Capacity (MWelec)",
        "CfD Allocation Round",
        "CfD Capacity (MW)",
        "Development Status",
        "Development Status (short)",
        "Country",
        "Operational",
    ]
    keep = [c for c in keep if c in df.columns]
    df = df[keep].copy()
    cap = "Installed Capacity (MWelec)"
    df[cap] = pd.to_numeric(df[cap], errors="coerce")
    if "Operational" in df.columns:
        df["Operational"] = pd.to_datetime(df["Operational"], format="%d/%m/%Y", errors="coerce")
    df.to_parquet(PROC / "repd.parquet", index=False)
    return df


def main() -> None:
    gen = clean_generation()
    print(f"gen_daily: {len(gen):,} rows, {gen['Settlement_Date'].min().date()} .. "
          f"{gen['Settlement_Date'].max().date()}, techs={sorted(gen['Technology'].unique())}")
    imrp = clean_imrp()
    print(f"imrp_sp: {len(imrp):,} rows, {imrp['date'].min().date()} .. {imrp['date'].max().date()}")
    contracts = clean_contracts()
    print(f"contracts: {len(contracts):,} rows")
    auction = clean_auction()
    print(f"auction: {len(auction):,} rows, rounds={sorted(auction['Auction'].unique())}")
    fp = clean_forecast_payments()
    print(f"forecast_payments: {len(fp):,} rows")
    repd = clean_repd()
    print(f"repd: {len(repd):,} rows")
    if (RAW / "elexon_mid_2016_2026.csv").exists():
        mid = clean_mid()
        print(f"mid_sp: {len(mid):,} rows, {mid['date'].min().date()} .. {mid['date'].max().date()}")
    else:
        print("WARNING: elexon_mid_2016_2026.csv not present yet — run 01_download.py first")


if __name__ == "__main__":
    main()
