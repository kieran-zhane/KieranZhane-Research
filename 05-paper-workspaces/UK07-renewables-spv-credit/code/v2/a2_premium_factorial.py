"""A2. The premium bound, on the derived 2,160-cell factorial. Run as registered.

Falsification condition (A2): OVERTURNED if the grid minimum is below GBP 38.5 m;
OVERTURNED above if the grid maximum exceeds GBP 69.7 m; WEAKENED if the grid IQR
does not contain 40.5; SURVIVES if the whole grid lies in [38.5, 69.7].

Controls first:
  claim FALSE  price := the plant's own indexed strike in every half hour, true
               premium exactly 0 in every cell -> must return OVERTURNED.
  claim TRUE   synthetic plant, constant 100 MW over exactly 1,000 hours, price
               100, indexed strike 60, no negative hours, contracted = nameplate.
               True premium exactly GBP 4.000 m; registered bound 3.80 to 4.20 ->
               must return SURVIVES.
"""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd

from common import (AR3_PROJECTS, DEFLATOR_2024_TO_2012, PROC, RAW, SEED, jdump,
                    load_b1610, load_imrp_sp, load_indexation, load_mid_sp,
                    load_register)

GRID_LO, GRID_HI = 38.5, 69.7
ATTRIB = {"contracted_over_repd_nameplate": 454.0 / 1075.0, "unity": 1.0,
          "contracted_over_registry_gencap": 454.0 / 1991.1,
          "contracted_over_observed_peak": 454.0 / 536.27}
IDX_EST = ["median", "mean", "q25", "q75", "desnz_dual_basis"]
PRICE_SERIES = ["imrp_hourly", "mid_halfhourly_volume_weighted", "imrp_daily_simple_mean"]
CARVE = ["none", "zero_ge6h_episodes", "zero_all_negative_hours"]
QCONV = {"divide_by_2_MW_to_MWh": 0.5, "no_divide_MWh_per_SP": 1.0}
WINDOWS = ["delivery_year_start", "delivery_year_plus1", "delivery_year_end",
           "register_expected_start", "first_material_output", "earliest_metered"]


# --------------------------------------------------------------------------
def build_price_panel(imrp: pd.DataFrame, mid: pd.DataFrame) -> pd.DataFrame:
    p = imrp.rename(columns={"sp": "hour"})[["date", "hour", "price"]].copy()
    p = p.rename(columns={"price": "imrp_hourly"})
    m = mid.copy()
    m["hour"] = ((m["sp"] - 1) // 2) + 1
    m["pv"] = m["price"] * m["volume"]
    mh = m.groupby(["date", "hour"]).agg(pv=("pv", "sum"), v=("volume", "sum")).reset_index()
    mh["mid_halfhourly_volume_weighted"] = mh["pv"] / mh["v"]
    p = p.merge(mh[["date", "hour", "mid_halfhourly_volume_weighted"]],
                on=["date", "hour"], how="left")
    dm = p.groupby("date")["imrp_hourly"].mean().rename("imrp_daily_simple_mean")
    p = p.merge(dm, on="date", how="left")
    # carve-out masks, defined on the contractual hourly IMRP as the pipeline does
    s = p.sort_values(["date", "hour"]).reset_index(drop=True)
    s["neg"] = s["imrp_hourly"] < 0
    s["run"] = (s["neg"] != s["neg"].shift()).cumsum()
    sz = s[s["neg"]].groupby("run")["imrp_hourly"].size()
    qual = set(sz[sz >= 6].index)
    s["m_none"] = 1.0
    s["m_zero_ge6h_episodes"] = np.where(s["neg"] & s["run"].isin(qual), 0.0, 1.0)
    s["m_zero_all_negative_hours"] = np.where(s["neg"], 0.0, 1.0)
    return s


def build_index_paths(idx_daily: pd.DataFrame) -> pd.DataFrame:
    """Per-date CPI factor under the five registered estimators."""
    gen = pd.read_csv(RAW / "lccc_actual_cfd_generation.csv", parse_dates=["Settlement_Date"])
    auc = pd.read_parquet(PROC / "auction.parquet")
    a = auc[auc["Version"] == "Final"].copy()
    norm = lambda s: "".join(ch for ch in str(s).lower() if ch.isalnum())
    a["k"] = a["Project_Name"].map(norm)
    a = a.dropna(subset=["Strike_Price_GBP_Per_MWh"]).drop_duplicates(subset=["k"])
    g = gen.dropna(subset=["Strike_Price_GBP_Per_MWh"]).copy()
    g["k"] = g["Name_of_CfD_Unit"].map(norm)
    m = g.merge(a[["k", "Strike_Price_GBP_Per_MWh", "Auction"]].rename(
        columns={"Strike_Price_GBP_Per_MWh": "awarded_2012"}), on="k", how="inner")
    m = m[m["Auction"].isin(["AR1", "AR2", "AR3", "AR4", "AR5", "AR6"])]
    m["f"] = m["Strike_Price_GBP_Per_MWh"] / m["awarded_2012"]
    d = m.groupby("Settlement_Date")["f"].agg(
        median="median", mean="mean", q25=lambda x: x.quantile(0.25),
        q75=lambda x: x.quantile(0.75)).reset_index()
    d["desnz_dual_basis"] = 1.0 / DEFLATOR_2024_TO_2012
    d = d.rename(columns={"Settlement_Date": "date"}).set_index("date").sort_index()
    # reindex to every calendar day and forward-fill, exactly as the pipeline
    # does (code/03_analysis.py ar3_deferral_premium)
    full = pd.date_range(d.index.min(), pd.Timestamp("2026-12-31"), freq="D")
    d = d.reindex(full).ffill().rename_axis("date").reset_index()
    return d


def plant_hour_panel(b: pd.DataFrame) -> pd.DataFrame:
    ph = (b.groupby(["plant", "settlementDate", "hour_idx"], as_index=False)["q"].sum()
          .rename(columns={"settlementDate": "date", "hour_idx": "hour"}))
    return ph


def window_starts(reg: pd.DataFrame, ph: pd.DataFrame) -> dict:
    """Six window-start conventions, per plant."""
    reg3 = reg[reg["Allocation_Round"].astype(str).str.strip() == "Allocation Round 3"].copy()
    keys = {"Seagreen": "Seagreen", "Sofia": "Sofia",
            "Dogger Bank A": "Dogger Bank A", "Dogger Bank B": "Dogger Bank B"}
    out = {}
    earliest_metered = ph["date"].min()
    for plant, meta in AR3_PROJECTS.items():
        dy = int(meta["delivery_year"])
        sub = reg3[reg3["Name_of_CFD_Unit"].astype(str).str.contains(keys[plant], na=False)]
        exp = pd.to_datetime(sub["Expected_Start_Date"], errors="coerce").min()
        t = ph[ph["plant"] == plant]
        thr = meta["nameplate_MW"] * 24 * 0.01          # 1 per cent of a nameplate-day
        dd = t.groupby("date")["q"].sum()
        fm = dd[dd >= thr].index.min() if (dd >= thr).any() else t["date"].max()
        out[plant] = {
            "delivery_year_start": pd.Timestamp(f"{dy}-04-01"),
            "delivery_year_plus1": pd.Timestamp(f"{dy + 1}-04-01"),
            "delivery_year_end": pd.Timestamp(f"{dy + 1}-03-31"),
            "register_expected_start": exp if pd.notna(exp) else pd.Timestamp(f"{dy}-04-01"),
            "first_material_output": pd.Timestamp(fm),
            "earliest_metered": pd.Timestamp(earliest_metered),
        }
    return out


# --------------------------------------------------------------------------
def grid(ph: pd.DataFrame, prices: pd.DataFrame, idx: pd.DataFrame,
         wins: dict, meta: dict, attrib_map, price_is_strike: bool = False) -> pd.DataFrame:
    """Evaluate all 2,160 cells. Returns a tidy frame of cell -> premium GBP m."""
    d = ph.merge(prices, on=["date", "hour"], how="inner").merge(idx, on="date", how="inner")
    strike12 = d["plant"].map({k: v["strike_2012"] for k, v in meta.items()})
    rows = []
    for w in WINDOWS:
        st = d["plant"].map({p: wins[p][w] for p in wins})
        inwin = (d["date"] >= st).to_numpy()
        for carve in CARVE:
            mask = d[f"m_{carve}"].to_numpy() * inwin
            for ps in PRICE_SERIES:
                P = d[ps].to_numpy()
                for est in IDX_EST:
                    F = d[est].to_numpy()
                    S = strike12.to_numpy() * F
                    Pu = S if price_is_strike else P
                    ok = np.isfinite(Pu) & np.isfinite(S)
                    w_ = mask * ok
                    qq = d["q"].to_numpy()
                    contrib = qq * (np.nan_to_num(Pu) - S) * w_
                    per_plant = pd.Series(contrib).groupby(d["plant"].to_numpy()).sum()
                    for aname, aval in attrib_map.items():
                        tot = 0.0
                        for p, v in per_plant.items():
                            share = aval if p == "Seagreen" else 1.0
                            tot += v * min(share, 1.0)
                        for qn, qf in QCONV.items():
                            rows.append(dict(window=w, carve_out=carve, price_series=ps,
                                             indexation=est, attribution=aname,
                                             quantity=qn, premium_GBPm=tot * qf / 1e6))
    return pd.DataFrame(rows)


def synth_true_control(hourly_q: float = 100.0) -> pd.DataFrame:
    """Synthetic plant: constant 100 MW over exactly 1,000 hours, price 100 on every
    series, indexed strike 60 under every estimator, no negative hours,
    contracted = nameplate so every attribution candidate is 1.0."""
    dates = pd.date_range("2025-01-01", periods=1000 // 24 + 1, freq="D")
    recs = []
    n = 0
    for dt in dates:
        for h in range(1, 25):
            if n >= 1000:
                break
            recs.append((dt, h))
            n += 1
    ph = pd.DataFrame(recs, columns=["date", "hour"])
    ph["plant"] = "SYNTH"
    ph["q"] = hourly_q       # raw field, anchored per the caller
    prices = ph[["date", "hour"]].copy()
    for c in PRICE_SERIES:
        prices[c] = 100.0
    prices["m_none"] = 1.0
    prices["m_zero_ge6h_episodes"] = 1.0
    prices["m_zero_all_negative_hours"] = 1.0
    strike12 = 60.0 * DEFLATOR_2024_TO_2012          # so desnz estimator also gives 60
    idx = pd.DataFrame({"date": sorted(ph["date"].unique())})
    for e in IDX_EST:
        idx[e] = 60.0 / strike12
    meta = {"SYNTH": dict(strike_2012=strike12, delivery_year=2023,
                          contract_MW=100.0, nameplate_MW=100.0)}
    wins = {"SYNTH": {w: pd.Timestamp("2022-01-01") for w in WINDOWS}}
    amap = {k: 1.0 for k in ATTRIB}
    return grid(ph[["plant", "date", "hour", "q"]], prices, idx, wins, meta, amap)


def main() -> dict:
    b = load_b1610()
    reg = load_register()
    ph = plant_hour_panel(b)
    prices = build_price_panel(load_imrp_sp(), load_mid_sp())
    idx = build_index_paths(load_indexation())
    wins = window_starts(reg, ph)

    # ---- control, claim FALSE ------------------------------------------------
    gf = grid(ph, prices, idx, wins, AR3_PROJECTS, ATTRIB, price_is_strike=True)
    f_min, f_max = float(gf["premium_GBPm"].min()), float(gf["premium_GBPm"].max())
    f_verdict = "OVERTURNED" if (f_min < GRID_LO or f_max > GRID_HI) else "SURVIVES"

    # ---- control, claim TRUE -------------------------------------------------
    # Two anchorings of the synthetic raw field, so the outcome cannot be an
    # artefact of which convention the synthetic is written in:
    #   200/h -> the pipeline's own convention (q = MW per SP) recovers 100 MW
    #   100/h -> the no-divide convention (q = MWh per SP) recovers 100 MW
    anchors = {}
    for label, hq in (("q_as_MW_per_SP", 200.0), ("q_as_MWh_per_SP", 100.0)):
        g_ = synth_true_control(hq)
        anchors[label] = dict(min=float(g_["premium_GBPm"].min()),
                              max=float(g_["premium_GBPm"].max()),
                              distinct=sorted(round(x, 4) for x in g_["premium_GBPm"].unique()))
    gt = synth_true_control(200.0)
    t_min, t_max = float(gt["premium_GBPm"].min()), float(gt["premium_GBPm"].max())
    t_verdict = "SURVIVES" if (t_min >= 3.80 and t_max <= 4.20) else "OVERTURNED"

    ctl = dict(claim_false_grid_min=f_min, claim_false_grid_max=f_max,
               claim_false_cells=int(len(gf)), claim_false_verdict=f_verdict,
               claim_false_pass=bool(f_verdict == "OVERTURNED"),
               claim_true_grid_min=t_min, claim_true_grid_max=t_max,
               claim_true_cells=int(len(gt)), claim_true_verdict=t_verdict,
               claim_true_pass=bool(t_verdict == "SURVIVES"),
               claim_true_distinct=sorted(round(x, 4) for x in gt["premium_GBPm"].unique()),
               claim_true_both_anchorings=anchors)
    admissible = bool(ctl["claim_false_pass"] and ctl["claim_true_pass"])
    out = dict(attack="A2", seed=SEED, controls=ctl, admissible=admissible)
    if not admissible:
        out["verdict"] = "INADMISSIBLE"
        # the quoted bound was withdrawn at repair (2026-08-07); see attacks/ENVELOPE-CHECK.md
        out["result"] = "attack deleted; claim 'bounded GBP 40.5-66.4 m' recorded UNTESTED"
        return out

    g = grid(ph, prices, idx, wins, AR3_PROJECTS, ATTRIB)
    lo, hi = g["premium_GBPm"].min(), g["premium_GBPm"].max()
    q1, q3 = g["premium_GBPm"].quantile(0.25), g["premium_GBPm"].quantile(0.75)
    v = "OVERTURNED" if (lo < GRID_LO or hi > GRID_HI) else (
        "WEAKENED" if not (q1 <= 40.5 <= q3) else "SURVIVES")
    out.update(cells=int(len(g)), grid_min=float(lo), grid_max=float(hi),
               grid_iqr=[float(q1), float(q3)],
               min_cell=g.loc[g["premium_GBPm"].idxmin()].to_dict(),
               max_cell=g.loc[g["premium_GBPm"].idxmax()].to_dict(), verdict=v)
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(jdump(main()), indent=1)[:5000])
