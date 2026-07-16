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

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
OUT = PROC / "analysis"
OUT.mkdir(parents=True, exist_ok=True)

INTERMITTENT = ["Offshore Wind", "Onshore Wind", "Solar PV"]
PARTIAL_YEARS = {2016: "from 30 Jun", 2026: "to mid-Jul"}

# --- Rev 3 (red-team) constants -------------------------------------------
# DESNZ publishes AR7 strikes in BOTH bases, which identifies the official
# 2024->2012 deflator exactly: 65.45/91.20 and 64.23/89.49.
DESNZ_AR7_DUAL = [(65.45, 91.20), (64.23, 89.49)]
DEFLATOR_2024_TO_2012 = sum(a / b for a, b in DESNZ_AR7_DUAL) / len(DESNZ_AR7_DUAL)
ROUND_PRICE_BASE = {  # price base of the award, per DESNZ/LCCC
    "AR1": 2012, "AR2": 2012, "AR3": 2012, "AR4": 2012,
    "AR5": 2012, "AR6": 2012, "AR7": 2024,
}
# Adequately-sampled negative-price years (>=10 negative days); see R2 #2.
MIN_NEG_DAYS_FOR_RATIO = 10

# AR3 offshore projects: awarded 2012-real strike and scheduled delivery year
# (LCCC auction register), contracted CfD capacity (LCCC contract register),
# plant nameplate (DESNZ REPD Q1 2026), and BMU set (LCCC CfD-to-BMU mapping
# for Sofia; Elexon BMU registry lead-party/name for the others).
AR3_PROJECTS = {
    "Sofia": dict(strike_2012=39.650, delivery_year=2023, contract_MW=1400.0,
                  nameplate_MW=1400.0, repd_status="Under Construction"),
    "Dogger Bank A": dict(strike_2012=39.650, delivery_year=2023, contract_MW=1200.0,
                          nameplate_MW=1200.0, repd_status="Under Construction"),
    "Dogger Bank B": dict(strike_2012=41.611, delivery_year=2024, contract_MW=1200.0,
                          nameplate_MW=1200.0, repd_status="Under Construction"),
    "Seagreen": dict(strike_2012=41.611, delivery_year=2024, contract_MW=454.0,
                     nameplate_MW=1075.0, repd_status="Operational"),
}
# Dogger Bank C (Teesside A): £41.611, 1,200 MW, delivery 2024 — NO BMU is
# registered with Elexon and REPD records it Under Construction: zero output,
# no premium. Forthwind (12 MW, £39.650) was terminated.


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


def negative_exposure(
    gen: pd.DataFrame, imrp: pd.DataFrame, contracts: pd.DataFrame | None = None
) -> pd.DataFrame:
    """(ii cont.) share of intermittent CfD generation on days with >=1
    negative IMRP hour; generation intensity on those days.

    Rev 3 (R2 #2): adds negative-day counts, a delta-method CI on each ratio,
    an adequate-sampling flag, and a capacity-normalised (load-factor) ratio
    that removes the within-year fleet-growth confound.
    """
    day_neg = imrp.groupby("date").agg(neg_hours=("price", lambda x: int((x < 0).sum())))
    day_neg["neg_day"] = day_neg["neg_hours"] > 0
    g = gen[gen["Reference_Type"] == "IMRP"].copy()
    g = g[g["CFD_Generation_MWh"] > 0]
    g = g.merge(day_neg, left_on="Settlement_Date", right_index=True, how="left")
    g = g.dropna(subset=["neg_day"])
    if contracts is not None:
        cap = contracts.set_index("CFD_ID")["Maximum_Contract_Capacity_MW"]
        g["cap_MW"] = g["CfD_ID"].map(cap)
    rows = []
    for (tech, year), d in g.groupby(["Technology", "year"]):
        tot = d["CFD_Generation_MWh"].sum()
        on_neg = d.loc[d["neg_day"], "CFD_Generation_MWh"].sum()
        aggs = {"gen": ("CFD_Generation_MWh", "sum"), "neg": ("neg_day", "first")}
        if "cap_MW" in d.columns:
            aggs["cap_MW"] = ("cap_MW", "sum")
        days = d.groupby("Settlement_Date").agg(**aggs)
        # Rev 3: capacity-normalised load factor removes fleet-growth confound
        lf_ratio = float("nan")
        if "cap_MW" in days.columns:
            days["lf"] = days["gen"] / (days["cap_MW"] * 24.0)
            lf_n = days.loc[days["neg"], "lf"]
            lf_o = days.loc[~days["neg"], "lf"]
            if len(lf_n) and len(lf_o) and lf_o.mean():
                lf_ratio = float(lf_n.mean() / lf_o.mean())
        nd = days.loc[days["neg"], "gen"]
        od = days.loc[~days["neg"], "gen"]
        mean_neg = nd.mean() if len(nd) else float("nan")
        mean_pos = od.mean() if len(od) else float("nan")
        # Rev 3 (R2 #2): sample sizes and an uncertainty measure on the ratio.
        # Delta-method SE for the ratio of two independent means.
        se = float("nan")
        if len(nd) > 1 and len(od) > 1 and mean_pos:
            v = (nd.var(ddof=1) / len(nd)) / (mean_pos ** 2) + (
                (nd.mean() ** 2) * (od.var(ddof=1) / len(od)) / (mean_pos ** 4)
            )
            se = float(np.sqrt(v))
        rows.append(
            {
                "Technology": tech,
                "year": year,
                "gen_GWh": tot / 1e3,
                "n_negative_days": int(days["neg"].sum()),
                "n_other_days": int((~days["neg"]).sum()),
                "share_gen_on_neg_days_pct": 100 * on_neg / tot,
                "mean_daily_gen_neg_days_GWh": mean_neg / 1e3,
                "mean_daily_gen_other_days_GWh": mean_pos / 1e3,
                "intensity_ratio_se": se,
                "intensity_ratio_load_factor": lf_ratio,
            }
        )
    t = pd.DataFrame(rows).sort_values(["Technology", "year"])
    t["gen_intensity_ratio_neg_vs_other"] = (
        t["mean_daily_gen_neg_days_GWh"] / t["mean_daily_gen_other_days_GWh"]
    )
    t["ratio_ci95_lo"] = t["gen_intensity_ratio_neg_vs_other"] - 1.96 * t["intensity_ratio_se"]
    t["ratio_ci95_hi"] = t["gen_intensity_ratio_neg_vs_other"] + 1.96 * t["intensity_ratio_se"]
    t["adequately_sampled"] = t["n_negative_days"] >= MIN_NEG_DAYS_FOR_RATIO
    t["partial_year"] = t["year"].map(PARTIAL_YEARS).fillna("")
    t.to_csv(OUT / "negative_exposure.csv", index=False)
    return t


def ar4_composition(gen: pd.DataFrame) -> pd.DataFrame:
    """Rev 3 (R1 M5): decompose the AR4 realized strike-vs-capture by technology,
    exposing the generation base behind the -£2.95/MWh 2025 headline."""
    g = gen[(gen["Reference_Type"] == "IMRP") & (gen["CFD_Generation_MWh"] > 0)].copy()
    g = g.dropna(subset=["Strike_Price_GBP_Per_MWh", "Weighted_IMRP_GBP_Per_MWh"])
    g = g[g["Allocation_round"] == "Allocation Round 4"]
    t = (
        g.groupby(["year", "Technology"])
        .apply(
            lambda x: pd.Series(
                {
                    "n_units": x["CfD_ID"].nunique(),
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
    t["gap_GBP_MWh"] = t["gw_strike_nominal"] - t["gw_capture_nominal"]
    t["partial_year"] = t["year"].map(PARTIAL_YEARS).fillna("")
    t.to_csv(OUT / "ar4_composition.csv", index=False)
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


def strike_vs_reference(gen: pd.DataFrame, auction: pd.DataFrame) -> pd.DataFrame:
    """(iv) realized nominal strike vs realized capture price by round-year.

    (Awarded-strike table moved to price_base_correction() in Rev 3.)
    """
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
    return real


def indexation_path(gen: pd.DataFrame, auction: pd.DataFrame) -> pd.DataFrame:
    """Rev 3: identify the CfD CPI indexation path (2012 base -> nominal).

    Every CfD strike is indexed from a common 2012 base. For contracts whose
    awarded 2012-real strike is in the auction register AND whose indexed
    nominal strike is observed in settlement, factor = nominal / awarded_2012.
    The factor is a property of the date, not the contract, so agreement across
    contracts and across rounds validates the path. Needed because AR3 never
    activated and therefore has NO indexed strike in the settlement record.
    """
    a = auction[auction["Version"] == "Final"].copy()

    def norm(s: str) -> str:
        return "".join(ch for ch in str(s).lower() if ch.isalnum())

    a["k"] = a["Project_Name"].map(norm)
    a = a.dropna(subset=["Strike_Price_GBP_Per_MWh"]).drop_duplicates(subset=["k"])
    g = gen.dropna(subset=["Strike_Price_GBP_Per_MWh"]).copy()
    g["k"] = g["Name_of_CfD_Unit"].map(norm)
    m = g.merge(
        a[["k", "Strike_Price_GBP_Per_MWh", "Auction"]].rename(
            columns={"Strike_Price_GBP_Per_MWh": "awarded_2012"}
        ),
        on="k", how="inner",
    )
    # AR7 awards are in the 2024 base: exclude from a 2012-base identification.
    m = m[m["Auction"].map(ROUND_PRICE_BASE) == 2012]
    m["factor"] = m["Strike_Price_GBP_Per_MWh"] / m["awarded_2012"]
    daily = (
        m.groupby("Settlement_Date")
        .agg(factor=("factor", "median"), factor_sd=("factor", "std"),
             n_contracts=("factor", "size"), n_rounds=("Auction", "nunique"))
        .reset_index()
    )
    daily.to_parquet(PROC / "indexation_path.parquet", index=False)
    yearly = (
        m.groupby("year")
        .agg(factor_median=("factor", "median"), factor_sd=("factor", "std"),
             factor_min=("factor", "min"), factor_max=("factor", "max"),
             n_obs=("factor", "size"), n_units=("CfD_ID", "nunique"))
        .reset_index()
    )
    yearly.to_csv(OUT / "indexation_path_by_year.csv", index=False)
    return daily


def price_base_correction(auction: pd.DataFrame) -> pd.DataFrame:
    """Rev 3 (R1 M1 / R2 #1): put every awarded strike on ONE price base.

    The old column `cw_strike_2012GBP_MWh` was silently mislabelled: AR7 rows
    are in DESNZ's 2024 base. Here the award-base value keeps its own label,
    an explicit `price_base` column records it, and a common-2012-base column
    deflates AR7 by the DESNZ-published dual-basis factor.
    """
    a = auction[auction["Version"] == "Final"] if "Final" in set(auction["Version"]) else auction
    aw = (
        a.dropna(subset=["Strike_Price_GBP_Per_MWh", "Capacity_MW"])
        .groupby(["Auction", "Technology_Type"])
        .apply(
            lambda x: pd.Series(
                {
                    "n_projects": len(x),
                    "capacity_MW": x["Capacity_MW"].sum(),
                    "cw_strike_award_base": (
                        (x["Strike_Price_GBP_Per_MWh"] * x["Capacity_MW"]).sum()
                        / x["Capacity_MW"].sum()
                    ),
                    "min_strike_award_base": x["Strike_Price_GBP_Per_MWh"].min(),
                    "max_strike_award_base": x["Strike_Price_GBP_Per_MWh"].max(),
                }
            ),
            include_groups=False,
        )
        .reset_index()
    )
    aw["price_base"] = aw["Auction"].map(ROUND_PRICE_BASE)
    conv = aw["price_base"].map({2012: 1.0, 2024: DEFLATOR_2024_TO_2012})
    aw["cw_strike_2012_common"] = aw["cw_strike_award_base"] * conv
    aw["min_strike_2012_common"] = aw["min_strike_award_base"] * conv
    aw["max_strike_2012_common"] = aw["max_strike_award_base"] * conv
    aw["deflator_applied"] = conv
    aw.to_csv(OUT / "auction_strikes_by_round.csv", index=False)
    return aw


def six_hour_episodes(imrp: pd.DataFrame, gen: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Rev 3 (R1 M2): episodes of >=6 CONSECUTIVE negative day-ahead hours.

    This is the quantity that governs the AR2/AR3 carve-out (no difference
    payment while the reference price is negative for six or more consecutive
    hours), as distinct from the AR4+ any-negative-hour regime counted in
    negative_hours.csv. Consecutive runs are found on the hourly IMRP series
    ordered by (date, hour) and DO span midnight.
    """
    s = imrp.sort_values(["date", "sp"]).reset_index(drop=True).copy()
    s["neg"] = s["price"] < 0
    # label maximal runs of consecutive negative hours
    s["run"] = (s["neg"] != s["neg"].shift()).cumsum()
    runs = (
        s[s["neg"]]
        .groupby("run")
        .agg(start=("date", "first"), end=("date", "last"), hours=("price", "size"),
             min_price=("price", "min"), mean_price=("price", "mean"))
        .reset_index(drop=True)
    )
    runs["year"] = pd.to_datetime(runs["start"]).dt.year
    runs["qualifying"] = runs["hours"] >= 6
    runs.to_csv(OUT / "negative_episodes_all.csv", index=False)

    q = runs[runs["qualifying"]]
    years = sorted(imrp["year"].unique())
    rows = []
    for y in years:
        qy = q[q["year"] == y]
        ally = runs[runs["year"] == y]
        # days containing a qualifying episode (settlement generation is daily)
        qdays: set = set()
        for _, r in qy.iterrows():
            qdays.update(pd.date_range(r["start"], r["end"], freq="D"))
        gy = gen[(gen["Reference_Type"] == "IMRP") & (gen["year"] == y)
                 & (gen["CFD_Generation_MWh"] > 0)]
        tot = gy["CFD_Generation_MWh"].sum()
        on_q = gy.loc[gy["Settlement_Date"].isin(qdays), "CFD_Generation_MWh"].sum()
        rows.append(
            {
                "year": y,
                "episodes_ge6h": len(qy),
                "hours_in_ge6h_episodes": int(qy["hours"].sum()),
                "longest_episode_h": int(ally["hours"].max()) if len(ally) else 0,
                "all_negative_hours": int(ally["hours"].sum()),
                "share_neg_hours_qualifying_pct": (
                    100 * qy["hours"].sum() / ally["hours"].sum() if len(ally) and ally["hours"].sum() else 0.0
                ),
                "days_with_qualifying_episode": len(qdays),
                "cfd_gen_on_qualifying_days_GWh": on_q / 1e3,
                "cfd_gen_total_GWh": tot / 1e3,
                "share_gen_on_qualifying_days_pct": 100 * on_q / tot if tot else float("nan"),
                "partial_year": PARTIAL_YEARS.get(y, ""),
            }
        )
    t = pd.DataFrame(rows)
    t.to_csv(OUT / "six_hour_episodes.csv", index=False)
    return t, runs


def ar3_deferral_premium(
    b1610: pd.DataFrame, imrp: pd.DataFrame, idx_path: pd.DataFrame, runs: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Rev 3 (R3 #2 / adjudication A3): realized merchant premium earned by AR3
    plants while their CfDs stayed dormant.

    premium = SUM_h attributed_MWh_h x (IMRP_h - indexed_nominal_strike_h)

    - Output: Elexon B1610 half-hourly metered generation per BMU, summed to
      the plant and matched to the hourly IMRP (the CfD reference price the
      contract would have used).
    - Strike: AR3 has no settled strike (never activated), so the 2012-real
      awarded strike is indexed to nominal with the CPI path identified from
      contracts that DID activate (indexation_path()).
    - Attribution: full output where contracted CfD capacity equals plant
      nameplate (Sofia, Dogger Bank A, Dogger Bank B); pro-rata by
      contract_MW/nameplate_MW for Seagreen (454 of 1,075 MW) — a stated
      assumption, not a measurement.
    - Carve-out variant: under the AR2/AR3 rule an active CfD pays no
      difference payment during a >=6-consecutive-hour negative episode, so in
      those hours CfD revenue equals the market price and the premium is zero.
    """
    idx = idx_path.set_index("Settlement_Date")["factor"]
    idx = idx.reindex(pd.date_range(idx.index.min(), imrp["date"].max(), freq="D")).ffill()

    q = runs[runs["qualifying"]]
    qhours: set = set()
    for _, r in q.iterrows():
        for d in pd.date_range(r["start"], r["end"], freq="D"):
            qhours.add(d)  # day-level flag; refined to hour below via merge
    # exact qualifying (date, hour) pairs
    s = imrp.sort_values(["date", "sp"]).reset_index(drop=True).copy()
    s["neg"] = s["price"] < 0
    s["run"] = (s["neg"] != s["neg"].shift()).cumsum()
    runsz = s[s["neg"]].groupby("run")["price"].size()
    qual_runs = set(runsz[runsz >= 6].index)
    s["carveout"] = s["neg"] & s["run"].isin(qual_runs)
    hourly = s[["date", "sp", "price", "carveout"]]

    b = b1610.copy()
    plant_hour = (
        b.groupby(["plant", "settlementDate", "hour_idx"], as_index=False)["mwh"].sum()
        .rename(columns={"settlementDate": "date", "hour_idx": "sp"})
    )
    d = plant_hour.merge(hourly, on=["date", "sp"], how="inner")
    d["factor"] = d["date"].map(idx)
    meta = pd.DataFrame(AR3_PROJECTS).T.reset_index().rename(columns={"index": "plant"})
    d = d.merge(meta, on="plant", how="left")
    d["attrib_share"] = (d["contract_MW"] / d["nameplate_MW"]).clip(upper=1.0)
    d["attrib_mwh"] = d["mwh"] * d["attrib_share"]
    d["strike_nominal"] = d["strike_2012"] * d["factor"]
    d["premium_gbp"] = d["attrib_mwh"] * (d["price"] - d["strike_nominal"])
    d["premium_gbp_carveout"] = d["premium_gbp"].where(~d["carveout"], 0.0)
    # deferral window proper: from 1 April of the scheduled delivery year
    d["dy_start"] = pd.to_datetime(d["delivery_year"].astype(int).astype(str) + "-04-01")
    d["in_deferral_window"] = d["date"] >= d["dy_start"]
    d["year"] = d["date"].dt.year

    def agg(x: pd.DataFrame) -> pd.Series:
        gross = x["attrib_mwh"].sum()
        return pd.Series(
            {
                "attributed_GWh": gross / 1e3,
                "capture_price_GBP_MWh": (
                    (x["attrib_mwh"] * x["price"]).sum() / gross if gross else float("nan")
                ),
                "gw_strike_nominal_GBP_MWh": (
                    (x["attrib_mwh"] * x["strike_nominal"]).sum() / gross if gross else float("nan")
                ),
                "premium_GBPm": x["premium_gbp"].sum() / 1e6,
                "premium_carveout_adj_GBPm": x["premium_gbp_carveout"].sum() / 1e6,
            }
        )

    dw = d[d["in_deferral_window"]]
    by_plant_year = dw.groupby(["plant", "year"]).apply(agg, include_groups=False).reset_index()
    by_plant_year["premium_GBP_per_MWh"] = (
        by_plant_year["capture_price_GBP_MWh"] - by_plant_year["gw_strike_nominal_GBP_MWh"]
    )
    by_plant_year["partial_year"] = by_plant_year["year"].map(PARTIAL_YEARS).fillna("")
    by_plant_year.to_csv(OUT / "ar3_premium_by_plant_year.csv", index=False)

    rows = []
    for plant, x in dw.groupby("plant"):
        r = agg(x)
        r["plant"] = plant
        r["window_start"] = x["date"].min().date()
        r["window_end"] = x["date"].max().date()
        r["first_output_all_data"] = d[(d["plant"] == plant) & (d["mwh"] > 0)]["date"].min().date()
        r["attrib_share"] = x["attrib_share"].iloc[0]
        r["strike_2012"] = x["strike_2012"].iloc[0]
        rows.append(r)
    by_plant = pd.DataFrame(rows)
    by_plant["premium_GBP_per_MWh"] = (
        by_plant["capture_price_GBP_MWh"] - by_plant["gw_strike_nominal_GBP_MWh"]
    )
    # full observed merchant window (not just from the delivery year)
    full = d.groupby("plant").apply(agg, include_groups=False).reset_index()
    by_plant = by_plant.merge(
        full[["plant", "attributed_GWh", "premium_GBPm"]].rename(
            columns={"attributed_GWh": "attributed_GWh_full_window",
                     "premium_GBPm": "premium_GBPm_full_window"}),
        on="plant", how="left",
    )
    cols = ["plant", "strike_2012", "attrib_share", "first_output_all_data", "window_start",
            "window_end", "attributed_GWh", "capture_price_GBP_MWh",
            "gw_strike_nominal_GBP_MWh", "premium_GBP_per_MWh", "premium_GBPm",
            "premium_carveout_adj_GBPm", "attributed_GWh_full_window",
            "premium_GBPm_full_window"]
    by_plant = by_plant[cols].sort_values("premium_GBPm", ascending=False)
    by_plant.to_csv(OUT / "ar3_premium_by_plant.csv", index=False)
    return by_plant, by_plant_year


def mechanical_channel(gen: pd.DataFrame, imrp: pd.DataFrame) -> pd.DataFrame:
    """Rev 3 (R1 M4 / R2 #2 suggestion): exact decomposition of the capture ratio.

    With daily generation weights w_d (summing to 1) and relative day prices
    r_d = P_d / p_bar, the capture ratio is EXACTLY

        CR = SUM_d w_d r_d = mean_d(r_d) + N cov_d(w_d, r_d)

    - mean(r)      = price term: where the average day sits vs the time average
    - N*cov(w, r)  = concentration term: the mechanical channel — does the
                     fleet generate more on cheap days?

    If the concentration term is flat while CR trends, the mechanical channel
    explains the LEVEL of the discount, not its TREND (R1's claim, tested).
    """
    g = gen[(gen["Reference_Type"] == "IMRP") & (gen["CFD_Generation_MWh"] > 0)].copy()
    g = g.dropna(subset=["Weighted_IMRP_GBP_Per_MWh"])
    g["rev"] = g["CFD_Generation_MWh"] * g["Weighted_IMRP_GBP_Per_MWh"]
    base = imrp.groupby("year")["price"].mean()
    rows = []
    for (tech, year), x in g.groupby(["Technology", "year"]):
        day = x.groupby("Settlement_Date").agg(G=("CFD_Generation_MWh", "sum"), R=("rev", "sum"))
        day["P"] = day["R"] / day["G"]
        pbar = base.loc[year]
        w = day["G"] / day["G"].sum()
        r = day["P"] / pbar
        n = len(day)
        cr = float((w * r).sum())
        mean_r = float(r.mean())
        conc = cr - mean_r  # == N * cov(w, r) with the population covariance
        # Further split the concentration term: N*cov = N*corr*sd(w)*sd(r).
        # corr(w,r)  : how tightly output tracks relatively cheap days (profile)
        # sd(r)      : dispersion of daily relative prices (price formation)
        corr = float(np.corrcoef(w, r)[0, 1]) if n > 2 else float("nan")
        sd_r = float(r.std(ddof=0))
        sd_w = float(w.std(ddof=0))
        rows.append(
            {"Technology": tech, "year": year, "n_days": n, "capture_ratio": cr,
             "price_term_mean_r": mean_r, "concentration_term": conc,
             "corr_w_r": corr, "sd_relative_price": sd_r, "n_sd_w": n * sd_w,
             "partial_year": PARTIAL_YEARS.get(year, "")}
        )
    t = pd.DataFrame(rows).sort_values(["Technology", "year"])
    t.to_csv(OUT / "mechanical_decomposition.csv", index=False)
    return t


def intraday_ratio(neg: pd.DataFrame) -> pd.DataFrame:
    """Rev 3 (R2 #3): full MID/IMRP ratio series + MID settlement-period coverage."""
    t = neg.copy()
    t["mid_over_imrp"] = t["neg_hours_MID"] / t["neg_hours_IMRP"].replace(0, np.nan)
    # expected SPs in the year (48/day, +/-2 at clock change) from the IMRP hour count
    t["expected_sp"] = t["hours_IMRP"] * 2
    t["mid_sp_coverage_pct"] = 100 * t["sp_MID"] / t["expected_sp"]
    t = t[["year", "neg_hours_IMRP", "neg_hours_MID", "mid_over_imrp", "sp_MID",
           "expected_sp", "mid_sp_coverage_pct", "min_IMRP", "min_MID", "partial_year"]]
    t.to_csv(OUT / "intraday_ratio.csv", index=False)
    return t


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
    pd.set_option("display.width", 220, "display.max_rows", 400, "display.float_format", lambda v: f"{v:,.3f}")

    cap = capture_prices(gen, imrp)
    print("\n=== (i) Capture price & capture ratio by technology-year ===")
    print(cap.to_string(index=False))

    neg = negative_hours(imrp, mid)
    print("\n=== (ii) Negative-price hours per year (IMRP hourly primary; Elexon MID cross-check) ===")
    print(neg.to_string(index=False))

    contracts = pd.read_parquet(PROC / "contracts.parquet")
    exp = negative_exposure(gen, imrp, contracts)
    print("\n=== (ii cont.) Generation exposure to negative-price days [Rev 3: + day counts, CI, LF] ===")
    print(exp.to_string(index=False))
    ok = exp[exp["adequately_sampled"] & (exp["Technology"] != "Solar PV")]
    print(f"\n[R2 #2] WIND intensity ratio, adequately-sampled years only "
          f"(>= {MIN_NEG_DAYS_FOR_RATIO} negative days): "
          f"{ok['gen_intensity_ratio_neg_vs_other'].min():.2f}-"
          f"{ok['gen_intensity_ratio_neg_vs_other'].max():.2f}  "
          f"| capacity-normalised (load factor): "
          f"{ok['intensity_ratio_load_factor'].min():.2f}-"
          f"{ok['intensity_ratio_load_factor'].max():.2f}")
    print(f"[R2 #2] excluded small-sample years: "
          f"{sorted(exp.loc[~exp['adequately_sampled'] & exp['n_negative_days'].between(1, 9), 'year'].unique().tolist())}")

    pay = payment_flows(gen)
    print("\n=== (iii) Market revenue vs CfD top-up (GBP million, nominal) ===")
    print(pay.to_string(index=False))

    real = strike_vs_reference(gen, auction)
    print("\n=== (iv) Realized nominal strike vs realized capture by round-year ===")
    print(real.to_string(index=False))

    # ---------------- Rev 3: post-red-team computations ----------------
    print("\n" + "=" * 30 + " REV 3 (post-red-team) " + "=" * 30)

    aw = price_base_correction(auction)
    print("\n=== R1 M1 / R2 #1: awarded strikes on a COMMON 2012 base ===")
    print(f"DESNZ-implied deflator 2024->2012 = {DEFLATOR_2024_TO_2012:.6f} "
          f"(from {DESNZ_AR7_DUAL})")
    print(aw[["Auction", "Technology_Type", "capacity_MW", "price_base",
              "cw_strike_award_base", "cw_strike_2012_common"]].to_string(index=False))

    idxp = indexation_path(gen, auction)
    iy = pd.read_csv(OUT / "indexation_path_by_year.csv")
    print("\n=== Rev 3: CfD CPI indexation path identified from settlement (2012 -> nominal) ===")
    print(iy.to_string(index=False))
    print(f"[cross-check] settlement-implied 2024 factor vs DESNZ AR7 factor "
          f"{1/DEFLATOR_2024_TO_2012:.4f}")

    six, runs = six_hour_episodes(imrp, gen)
    print("\n=== R1 M2: >=6-consecutive-hour negative episodes (AR2/AR3 carve-out regime) ===")
    print(six.to_string(index=False))

    mech = mechanical_channel(gen, imrp)
    print("\n=== R1 M4: exact capture-ratio decomposition (price term + concentration term) ===")
    print(mech.to_string(index=False))
    print("\n[R1 M4 TEST] Trend 2019->2025 (full years), by technology:")
    for tech, d in mech[mech["year"].between(2019, 2025)].groupby("Technology"):
        d = d.sort_values("year")
        f, l = d.iloc[0], d.iloc[-1]
        d2 = d[d["year"] != 2022]  # 2022 = gas-crisis outlier, excluded per manuscript
        slope_cr = np.polyfit(d2["year"], d2["capture_ratio"], 1)[0]
        slope_pr = np.polyfit(d2["year"], d2["price_term_mean_r"], 1)[0]
        slope_cc = np.polyfit(d2["year"], d2["concentration_term"], 1)[0]
        print(f"  {tech:14s} CR {f['capture_ratio']:.3f}->{l['capture_ratio']:.3f} "
              f"({slope_cr:+.4f}/yr) = price {f['price_term_mean_r']:.3f}->"
              f"{l['price_term_mean_r']:.3f} ({slope_pr:+.4f}/yr) + concentration "
              f"{f['concentration_term']:+.3f}->{l['concentration_term']:+.3f} "
              f"({slope_cc:+.4f}/yr) | share of CR trend from concentration: "
              f"{100*slope_cc/slope_cr:.0f}%")

    intr = intraday_ratio(neg)
    print("\n=== R2 #3: MID/IMRP negative-hour ratio + MID SP coverage ===")
    print(intr.to_string(index=False))

    ar4 = ar4_composition(gen)
    print("\n=== R1 M5: AR4 realized gap decomposed by technology ===")
    print(ar4.to_string(index=False))

    b1610_p = PROC / "b1610_ar3.parquet"
    if b1610_p.exists():
        b1610 = pd.read_parquet(b1610_p)
        prem, prem_y = ar3_deferral_premium(b1610, imrp, idxp, runs)
        print("\n=== R3 #2 / A3: AR3 deferral premium (real metered output x realized prices) ===")
        print(prem.to_string(index=False))
        print("\n--- by plant-year ---")
        print(prem_y.to_string(index=False))
        print(f"\nAR3 TOTAL premium (deferral window, attributed): "
              f"£{prem['premium_GBPm'].sum():,.1f}m | carve-out adjusted: "
              f"£{prem['premium_carveout_adj_GBPm'].sum():,.1f}m")
    else:
        print("\n[AR3 premium skipped: b1610_ar3.parquet absent — run 01/02 first]")

    fleet = repd_context(repd)
    print("\n=== REPD operational fleet context (top 15) ===")
    print(fleet.head(15).to_string(index=False))


if __name__ == "__main__":
    main()
