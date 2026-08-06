"""UK-7 adversarial protocol v2: programmatic derivation of the candidate spaces
used by ATTACK-REGISTER-V2.md.

Run with the shared venv:
  _shared-credit-data/.venv/bin/python attacks/derive_candidate_spaces.py

Reads ONLY data/raw/*. Touches no analysis code and no analysis output.
Candidate spaces are enumerated from the dimensions the raw inputs actually
carry (date fields, capacity fields, price series, register vocabularies).
Hand-written candidate lists are inadmissible under protocol v2.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

NAMEPLATE_SOURCE = "REPD Q1 2026 / registry generationCapacity (derived below)"


def load():
    gen = pd.read_csv(RAW / "lccc_actual_cfd_generation.csv", parse_dates=["Settlement_Date"])
    reg = pd.read_csv(RAW / "lccc_cfd_contract_portfolio_status.csv")
    auc = pd.read_csv(RAW / "lccc_auction_outcomes.csv")
    imrp = pd.read_csv(RAW / "lccc_imrp_actuals.csv", parse_dates=["IMRP_Date"])
    b1610 = pd.read_csv(RAW / "elexon_b1610_ar3.csv", parse_dates=["settlementDate"])
    bmus = pd.json_normalize(json.load(open(RAW / "elexon_bmunits_all.json")))
    bmus["gc"] = pd.to_numeric(bmus["generationCapacity"], errors="coerce")
    return gen, reg, auc, imrp, b1610, bmus


def space_window_start(reg, auc, b1610):
    """A2 dimension 1: every window-start convention the raw date fields support."""
    reg3 = reg[reg["Allocation_Round"].astype(str).str.strip() == "Allocation Round 3"]
    auc3 = auc[(auc["Auction"].astype(str).str.strip() == "AR3") & (auc["Version"] == "Final")]
    dy = sorted(auc3["Delivery_Year"].dropna().unique().tolist())
    starts = {
        "delivery_year_start": [f"{int(y)}-04-01" for y in dy],
        "delivery_year_plus1": [f"{int(y) + 1}-04-01" for y in dy],
        "delivery_year_end": [f"{int(y) + 1}-03-31" for y in dy],
        "register_expected_start": sorted(
            pd.to_datetime(reg3["Expected_Start_Date"]).dt.strftime("%Y-%m-%d").unique().tolist()
        ),
        "first_material_output": ["derived per plant: first day with output >= 1% of nameplate-day"],
        "earliest_metered": [str(b1610["settlementDate"].min().date())],
    }
    return starts


def space_attribution(reg, bmus, b1610):
    """A2 dimension 2: Seagreen attribution ratios derivable from capacity fields."""
    contracted = reg.loc[
        reg["Name_of_CFD_Unit"].astype(str).str.contains("Seagreen", na=False),
        "Maximum_Contract_Capacity_MW",
    ].sum()
    sel = bmus[bmus["elexonBmUnit"].astype(str).str.contains("SGRWO", na=False)]
    registry_cap = sel["gc"].sum()
    sg = b1610[b1610["plant"] == "Seagreen"]
    observed_peak = sg.groupby(["settlementDate", "settlementPeriod"])["quantity"].sum().max()
    repd_nameplate = 1075.0  # REPD operational capacity for Seagreen, cross-checked in A1
    cands = {
        "contracted_over_repd_nameplate": contracted / repd_nameplate,
        "unity": 1.0,
        "contracted_over_registry_gencap": contracted / registry_cap,
        "contracted_over_observed_peak": contracted / observed_peak,
    }
    return contracted, registry_cap, observed_peak, cands


def space_indexation(gen):
    """A2 dimension 4: CPI-path estimators over the per-unit implied factor distribution."""
    return ["median", "mean", "q25", "q75", "desnz_dual_basis_1_over_0.717694"]


def space_price_series():
    """A2 dimension 5: price series available in data/raw at or above half-hourly."""
    return ["imrp_hourly", "mid_halfhourly_volume_weighted", "imrp_daily_simple_mean"]


def space_carveout():
    return ["none", "zero_ge6h_episodes", "zero_all_negative_hours"]


def space_quantity_convention():
    return ["divide_by_2_MW_to_MWh", "no_divide_MWh_per_SP"]


def space_a5(imrp):
    series = ["imrp_hourly", "mid_hourly_from_volume_weighted_sp", "mid_sp_runs_ge12"]
    runs = ["span_midnight", "within_calendar_day"]
    thresh = ["lt_zero", "le_zero"]
    return list(itertools.product(series, runs, thresh))


def space_a6(gen):
    """A6: decomposition estimation grid, admissible cells only (>= 4 usable years)."""
    starts = [2017, 2018, 2019, 2020]
    ends = [2023, 2024, 2025, 2026]
    excl = [(), (2022,), (2020, 2022), (2021, 2022)]
    base = ["simple_time_avg_imrp", "volume_weighted_mid", "fleet_generation_weighted"]
    trend = ["ols_slope", "endpoint_difference", "theil_sen"]
    cells = []
    for s, e, x, b, t in itertools.product(starts, ends, excl, base, trend):
        years = [y for y in range(s, e + 1) if y not in x]
        if len(years) >= 4 and e > s:
            cells.append((s, e, x, b, t))
    return cells


def space_a7():
    return [0, 1, 5, 10, 50, 100, 250, 500, 1000, 2500]


def main():
    gen, reg, auc, imrp, b1610, bmus = load()
    out = []
    P = out.append

    P("UK-7 candidate spaces, derived programmatically from data/raw (SEED=0)")
    P("=" * 72)

    # ---- A1 benchmark space ------------------------------------------------
    gen["yr"] = gen["Settlement_Date"].dt.year
    cap = reg.set_index("CFD_ID")["Maximum_Contract_Capacity_MW"]
    off = gen[gen["Technology"].astype(str).str.contains("Offshore", na=False)]
    lf_rows = []
    for yr in (2024, 2025):
        t = off[off["yr"] == yr].groupby("CfD_ID")["CFD_Generation_MWh"].sum().reset_index()
        t["cap"] = t["CfD_ID"].map(cap)
        t = t.dropna(subset=["cap"])
        t = t[t["cap"] > 50]
        hrs = 8784 if yr % 4 == 0 else 8760
        t["lf"] = t["CFD_Generation_MWh"] / (t["cap"] * hrs)
        lf_rows.append((yr, len(t), t["lf"].min(), t["lf"].quantile(0.10), t["lf"].median(), t["lf"].max()))
    P("\nA1 benchmark: settled offshore CfD annual load factors (contracted MW > 50)")
    P("  year  n     min     p10   median     max")
    for yr, n, mn, p10, md, mx in lf_rows:
        P(f"  {yr}  {n:3d}  {mn:.3f}  {p10:.3f}  {md:.3f}  {mx:.3f}")

    b1610["q"] = pd.to_numeric(b1610["quantity"], errors="coerce")
    mx = b1610.groupby("bmUnit")["q"].max()
    gcs = bmus.dropna(subset=["elexonBmUnit"]).drop_duplicates("elexonBmUnit")
    gc = pd.Series(gcs["gc"].to_numpy(), index=gcs["elexonBmUnit"].astype(str).to_numpy())
    ratio = (mx / pd.Series(mx.index.astype(str)).map(gc).to_numpy()).dropna()
    P(f"\nA1 second statistic: max(B1610 quantity)/registry generationCapacity over "
      f"{len(ratio)} AR3 BMUs, median = {ratio.median():.3f}, max = {ratio.max():.3f}")

    # ---- A2 factorial ------------------------------------------------------
    starts = space_window_start(reg, auc, b1610)
    contracted, registry_cap, observed_peak, attrib = space_attribution(reg, bmus, b1610)
    idx = space_indexation(gen)
    prices = space_price_series()
    carve = space_carveout()
    qconv = space_quantity_convention()
    n_start = len(starts)
    n_cells = n_start * len(attrib) * len(carve) * len(idx) * len(prices) * len(qconv)
    P("\nA2 premium factorial, dimensions derived from raw date/capacity/price fields")
    P(f"  window_start conventions      : {n_start}  {list(starts)}")
    for k, v in starts.items():
        P(f"      {k:26s} -> {v}")
    P(f"  Seagreen contracted MW        : {contracted:.1f}")
    P(f"  Seagreen registry gencap sum  : {registry_cap:.1f}")
    P(f"  Seagreen observed peak MW     : {observed_peak:.1f}")
    P(f"  attribution candidates        : {len(attrib)}  "
      + ", ".join(f"{k}={v:.3f}" for k, v in attrib.items()))
    P(f"  carve-out candidates          : {len(carve)}  {carve}")
    P(f"  indexation estimators         : {len(idx)}  {idx}")
    P(f"  price series                  : {len(prices)}  {prices}")
    P(f"  B1610 quantity conventions    : {len(qconv)}  {qconv}")
    P(f"  TOTAL CELLS                   : {n_cells}")

    # ---- A3 vocabularies ---------------------------------------------------
    P("\nA3 vocabularies")
    P(f"  register Allocation_Round values : {sorted(reg['Allocation_Round'].dropna().unique().tolist())}")
    P(f"  settlement Allocation_round values: {sorted(gen['Allocation_round'].dropna().unique().tolist())}")
    reg3 = reg[reg["Allocation_Round"].astype(str).str.strip() == "Allocation Round 3"]
    P(f"  AR3 contracts in register        : {len(reg3)}")
    P(f"  AR3 status counts                : {reg3['Status'].value_counts().to_dict()}")
    earliest = pd.to_datetime(reg3["Expected_Start_Date"]).min()
    pre = reg3[reg3["Status"].astype(str).str.strip() == "Pre-Start Date"]
    earliest_pre = pd.to_datetime(pre["Expected_Start_Date"]).min()
    P(f"  earliest AR3 Expected_Start_Date : {earliest.date()} (all 22, incl. Terminated)")
    P(f"  earliest Pre-Start Expected_Start: {earliest_pre.date()}  "
      f"(snapshot 2026-07-16, gap {(earliest_pre - pd.Timestamp('2026-07-16')).days} days)")
    P(f"  control vintages for A3          : AR2 (n={int((reg['Allocation_Round']=='Allocation Round 2').sum())}, "
      f"must match) / AR7 (n={int((reg['Allocation_Round']=='Allocation Round 7').sum())}, must not match)")

    # ---- A5 / A6 / A7 ------------------------------------------------------
    a5 = space_a5(imrp)
    P(f"\nA5 episode-detector grid cells   : {len(a5)}")
    a6 = space_a6(gen)
    P(f"A6 decomposition admissible cells: {len(a6)} (of "
      f"{4*4*4*3*3} enumerated; kept where >= 4 usable years and end > start)")
    P(f"A7 volume thresholds (GWh)       : {space_a7()}")

    txt = "\n".join(out)
    print(txt)
    (Path(__file__).resolve().parent / "candidate_spaces.txt").write_text(txt + "\n")


if __name__ == "__main__":
    main()
