"""UK-7: Core analysis — capture prices, cannibalisation, negative-price
exposure, CfD payment decomposition, strike vs reference by allocation round.

Run:  .venv/bin/python code/03_analysis.py
Writes summary tables to data/processed/analysis/*.csv and prints them.

Definitions
-----------
- Capture price (tech, year): generation-weighted mean of the unit-day
  Weighted_IMRP (each unit-day's generation-weighted average of the hourly
  GB day-ahead price, as settled by LCCC), weighted by unit-day CfD generation.
- Baseline price (year): time-weighted (simple) mean of the hourly IMRP series.
- Capture ratio = capture price / baseline price. <1 = cannibalisation.
- Negative-price hours: IMRP series is hourly -> direct count of price < 0.
  Elexon MID is half-hourly -> count(price
  < 0) / 2 (cross-check series).
- Market revenue: IMRP rows gen x Weighted_IMRP; BMRP rows gen x MRP.
  Top-up: CFD_Payments (negative when reference price > strike).
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
OUT = PROC / "analysis"
OUT.mkdir(parents=True, exist_ok=True)

INTERMITTENT = ["Offshore Wind", "Onshore Wind", "Solar PV"]
PARTIAL_YEARS = {2016: "from 30 Jun", 2026: "to mid-Jul"}


def load() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    gen = pd.read_parquet(PROC / "gen_daily.parquet")
    imrp = pd.read_parquet(PROC / "imrp_sp.parquet")
    mid = pd.read_parquet(PROC / "mid_sp.parquet")
    auction = pd.read_parquet(PROC / "auction.parquet")
    repd = pd.read_parquet(PROC / "repd.parquet")
    return gen, imrp, mid, auction, repd


def capture_prices(gen: pd.DataFrame, imrp: pd.DataFrame) -> pd.DataFrame:
    """(i) capture price, baseline, capture ratio per technology-year."""
    g = gen[gen["Reference_Type"] == "IMRP"].copy()
    g = g.dropna(subset=["CFD_Generation_MWh", "Weighted_IMRP_GBP_Per_MWh"])
    g = g[g["CFD_Generation_MWh"] > 0]
    g["rev"] = g["CFD_Generation_MWh"] * g["Weighted_IMRP_GBP_Per_MWh"]
    cap = (
        g.groupby(["Technology", "year"])
        .agg(gen_GWh=("CFD_Generation_MWh", lambda x: x.sum() / 1e3), rev=("rev", "sum"))
        .reset_index()
    )
    cap["capture_price_GBP_MWh"] = cap["rev"] / (cap["gen_GWh"] * 1e3)
    base = imrp.groupby("year")["price"].mean().rename("baseline_IMRP_GBP_MWh").reset_index()
    cap = cap.merge(base, on="year")
    cap["capture_ratio"] = cap["capture_price_GBP_MWh"] / cap["baseline_IMRP_GBP_MWh"]
    cap["partial_year"] = cap["year"].map(PARTIAL_YEARS).fillna("")
    cap = cap.drop(columns=["rev"]).sort_values(["Technology", "year"])
    cap.to_csv(OUT / "capture_ratios.csv", index=False)
    return cap


def negative_hours(imrp: pd.DataFrame, mid: pd.DataFrame) -> pd.DataFrame:
    """(ii) negative-price hours per year, IMRP (primary) and MID (cross-check)."""
    a = imrp.groupby("year").agg(
        neg_hours_IMRP=("price", lambda x: int((x < 0).sum())),
        hours_IMRP=("price", "size"),
        min_IMRP=("price", "min"),
        mean_IMRP=("price", "mean"),
    )
    b = mid.groupby("year").agg(
        neg_sp_MID=("price", lambda x: int((x < 0).sum())),
        sp_MID=("price", "size"),
        min_MID=("price", "min"),
    )
    b["neg_hours_MID"] = b["neg_sp_MID"] / 2.0
    t = a.join(b, how="outer").reset_index()
    t["share_neg_IMRP_pct"] = 100 * t["neg_hours_IMRP"] / t["hours_IMRP"]
    t["partial_year"] = t["year"].map(PARTIAL_YEARS).fillna("")
    t.to_csv(OUT / "negative_hours.csv", index=False)
    return t


def negative_exposure(gen: pd.DataFrame, imrp: pd.DataFrame) -> pd.DataFrame:
    """(ii cont.) share of intermittent CfD generation on days with >=1
    negative IMRP hour; generation intensity on those days."""
    day_neg = imrp.groupby("date").agg(neg_hours=("price", lambda x: int((x < 0).sum())))
    day_neg["neg_day"] = day_neg["neg_hours"] > 0
    g = gen[gen["Reference_Type"] == "IMRP"].copy()
    g = g[g["CFD_Generation_MWh"] > 0]
    g = g.merge(day_neg, left_on="Settlement_Date", right_index=True, how="left")
    g = g.dropna(subset=["neg_day"])
    rows = []
    for (tech, year), d in g.groupby(["Technology", "year"]):
        tot = d["CFD_Generation_MWh"].sum()
        on_neg = d.loc[d["neg_day"], "CFD_Generation_MWh"].sum()
        days = d.groupby("Settlement_Date").agg(
            gen=("CFD_Generation_MWh", "sum"), neg=("neg_day", "first")
        )
        mean_neg = days.loc[days["neg"], "gen"].mean() if days["neg"].any() else float("nan")
        mean_pos = days.loc[~days["neg"], "gen"].mean() if (~days["neg"]).any() else float("nan")
        rows.append(
            {
                "Technology": tech,
                "year": year,
                "gen_GWh": tot / 1e3,
                "share_gen_on_neg_days_pct": 100 * on_neg / tot,
                "mean_daily_gen_neg_days_GWh": mean_neg / 1e3,
                "mean_daily_gen_other_days_GWh": mean_pos / 1e3,
            }
        )
    t = pd.DataFrame(rows).sort_values(["Technology", "year"])
    t["gen_intensity_ratio_neg_vs_other"] = (
        t["mean_daily_gen_neg_days_GWh"] / t["mean_daily_gen_other_days_GWh"]
    )
    t["partial_year"] = t["year"].map(PARTIAL_YEARS).fillna("")
    t.to_csv(OUT / "negative_exposure.csv", index=False)
    return t


def payment_flows(gen: pd.DataFrame) -> pd.DataFrame:
    """(iii) market revenue vs CfD top-up per technology group and year."""
    g = gen.dropna(subset=["CFD_Generation_MWh", "CFD_Payments_GBP"]).copy()
    price = g["Weighted_IMRP_GBP_Per_MWh"].where(
        g["Reference_Type"] == "IMRP", g["Market_Reference_Price_GBP_Per_MWh"]
    )
    g["market_rev_GBP"] = g["CFD_Generation_MWh"] * price
    g["tech_group"] = g["Technology"].where(g["Technology"].isin(INTERMITTENT), "Other (baseload)")
    t = (
        g.groupby(["tech_group", "year"])
        .agg(
            gen_GWh=("CFD_Generation_MWh", lambda x: x.sum() / 1e3),
            market_rev_GBPm=("market_rev_GBP", lambda x: x.sum() / 1e6),
            topup_GBPm=("CFD_Payments_GBP", lambda x: x.sum() / 1e6),
        )
        .reset_index()
    )
    t["total_rev_GBPm"] = t["market_rev_GBPm"] + t["topup_GBPm"]
    t["topup_share_pct"] = 100 * t["topup_GBPm"] / t["total_rev_GBPm"]
    t["partial_year"] = t["year"].map(PARTIAL_YEARS).fillna("")
    t.to_csv(OUT / "payment_flows.csv", index=False)
    return t


def strike_vs_reference(gen: pd.DataFrame, auction: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """(iv) awarded strikes by allocation round (2012 real, capacity-weighted)
    and realized nominal strike vs realized capture price by round-year."""
    a = auction[auction["Version"] == "Final"] if "Final" in set(auction["Version"]) else auction
    aw = (
        a.dropna(subset=["Strike_Price_GBP_Per_MWh", "Capacity_MW"])
        .groupby(["Auction", "Technology_Type"])
        .apply(
            lambda x: pd.Series(
                {
                    "n_projects": len(x),
                    "capacity_MW": x["Capacity_MW"].sum(),
                    "cw_strike_2012GBP_MWh": (
                        (x["Strike_Price_GBP_Per_MWh"] * x["Capacity_MW"]).sum()
                        / x["Capacity_MW"].sum()
                    ),
                    "min_strike": x["Strike_Price_GBP_Per_MWh"].min(),
                    "max_strike": x["Strike_Price_GBP_Per_MWh"].max(),
                }
            ),
            include_groups=False,
        )
        .reset_index()
    )
    aw.to_csv(OUT / "auction_strikes_by_round.csv", index=False)

    g = gen[(gen["Reference_Type"] == "IMRP") & (gen["CFD_Generation_MWh"] > 0)].copy()
    g = g.dropna(subset=["Strike_Price_GBP_Per_MWh", "Weighted_IMRP_GBP_Per_MWh"])
    real = (
        g.groupby(["Allocation_round", "year"])
        .apply(
            lambda x: pd.Series(
                {
                    "gen_GWh": x["CFD_Generation_MWh"].sum() / 1e3,
                    "gw_strike_nominal": (
                        (x["Strike_Price_GBP_Per_MWh"] * x["CFD_Generation_MWh"]).sum()
                        / x["CFD_Generation_MWh"].sum()
                    ),
                    "gw_capture_nominal": (
                        (x["Weighted_IMRP_GBP_Per_MWh"] * x["CFD_Generation_MWh"]).sum()
                        / x["CFD_Generation_MWh"].sum()
                    ),
                }
            ),
            include_groups=False,
        )
        .reset_index()
    )
    real["topup_gap_GBP_MWh"] = real["gw_strike_nominal"] - real["gw_capture_nominal"]
    real["partial_year"] = real["year"].map(PARTIAL_YEARS).fillna("")
    real.to_csv(OUT / "realized_strike_vs_reference.csv", index=False)
    return aw, real


def repd_context(repd: pd.DataFrame) -> pd.DataFrame:
    """Wider-fleet context: operational GB capacity by technology."""
    r = repd.copy()
    status_col = "Development Status (short)" if "Development Status (short)" in r.columns else "Development Status"
    op = r[r[status_col].astype(str).str.contains("Operational", case=False, na=False)]
    t = (
        op.groupby("Technology Type")
        .agg(n_sites=("Technology Type", "size"), capacity_MW=("Installed Capacity (MWelec)", "sum"))
        .sort_values("capacity_MW", ascending=False)
        .reset_index()
    )
    t.to_csv(OUT / "repd_operational_fleet.csv", index=False)
    return t


def main() -> None:
    gen, imrp, mid, auction, repd = load()
    pd.set_option("display.width", 200, "display.max_rows", 300, "display.float_format", lambda v: f"{v:,.2f}")

    cap = capture_prices(gen, imrp)
    print("\n=== (i) Capture price & capture ratio by technology-year ===")
    print(cap.to_string(index=False))

    neg = negative_hours(imrp, mid)
    print("\n=== (ii) Negative-price hours per year (IMRP hourly primary; Elexon MID cross-check) ===")
    print(neg.to_string(index=False))

    exp = negative_exposure(gen, imrp)
    print("\n=== (ii cont.) Generation exposure to negative-price days ===")
    print(exp.to_string(index=False))

    pay = payment_flows(gen)
    print("\n=== (iii) Market revenue vs CfD top-up (GBP million, nominal) ===")
    print(pay.to_string(index=False))

    aw, real = strike_vs_reference(gen, auction)
    print("\n=== (iv) Awarded strike prices by round (2012 real GBP/MWh, capacity-weighted) ===")
    print(aw.to_string(index=False))
    print("\n=== (iv cont.) Realized nominal strike vs realized capture by round-year ===")
    print(real.to_string(index=False))

    fleet = repd_context(repd)
    print("\n=== REPD operational fleet context (top 15) ===")
    print(fleet.head(15).to_string(index=False))


if __name__ == "__main__":
    main()
