#!/usr/bin/env python3
"""
04_headline.py - UK-15 G2 pipeline, step 4: THE HEADLINE STATISTIC.

Named before it is computed (G2 rule):

  The abstract-carrying statistic is the deprivation concentration index of
  Boiler Upgrade Scheme era heat-pump adoption in England, C_IMD: the
  household-weighted concentration index of observed heat-pump adoptions per
  household across LSOAs ranked from most to least deprived (IMD 2019). It is
  identically the concentration index of BUS spending, because the grant is a
  flat per-installation payment. C_IMD > 0 means the money lands in the less
  deprived half of the country.

Reported alongside it, as the communicable form of the same quantity: the
ratio of the adoption rate in the least deprived decile to the most deprived
decile, and the share of adoptions in the less deprived half of England.

Also computed here (same machinery, so the headline has internal benchmarks):
  - the value concentration index against LSOA median sale price, plus a
    Kakwani-style index against the property-value Gini;
  - the same index for RHI-era adoptions (regime shift);
  - the same index for ECO assessment lodgements in the same window (the
    targeted-scheme benchmark, computed on identical machinery);
  - the same index for ALL BUS-window lodgements (the lodgement-propensity
    gradient, which attack A needs).

Writes results/headline.json.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from common import (BUS_END, BUS_GRANT_HP, BUS_START, SEED, ci_bootstrap,
                    concentration_index, era, gini, poisson_rate_ci,
                    rate_ratio_ci)

np.random.seed(SEED)
WS = Path(__file__).resolve().parent.parent
PROC = WS / "data" / "processed"
RES = WS / "results"


def load_installs() -> pd.DataFrame:
    """BUS-era retrofit heat-pump adoptions, one row per property."""
    hp = pd.read_parquet(PROC / "hp_lodgements.parquet")
    hp["tt"] = hp["transaction_type"].fillna("").str.lower()
    hp["retrofit"] = ~hp["tt"].str.contains("new dwelling")
    hp["era"] = era(hp["lodgement_date"])
    hp["uprn_i"] = pd.to_numeric(hp["uprn"], errors="coerce")

    pcl = pd.read_parquet(PROC / "postcode_lookup.parquet")
    hp = hp.merge(pcl[["postcode", "lsoa11cd", "ctry25cd", "rural_flag"]],
                  on="postcode", how="left")
    return hp


def dedupe_first(d: pd.DataFrame) -> pd.DataFrame:
    """One row per property: the earliest heat-pump lodgement in the window.
    Rows without a UPRN are kept as their own property (documented)."""
    has = d["uprn_i"].notna()
    a = (d[has].sort_values("lodgement_date")
         .drop_duplicates("uprn_i", keep="first"))
    return pd.concat([a, d[~has]], ignore_index=True)


def by_lsoa(d: pd.DataFrame, frame: pd.DataFrame, col: str) -> pd.DataFrame:
    c = d.groupby("lsoa11cd").size().rename(col)
    out = frame.merge(c, on="lsoa11cd", how="left")
    out[col] = out[col].fillna(0)
    return out


def decile_table(f: pd.DataFrame, ncol: str, popcol: str,
                 dcol: str) -> pd.DataFrame:
    g = f.groupby(dcol).agg(n=(ncol, "sum"), pop=(popcol, "sum"),
                            lsoas=(ncol, "size")).reset_index()
    rows = []
    for _, r in g.iterrows():
        rate, lo, hi = poisson_rate_ci(int(r["n"]), float(r["pop"]))
        rows.append({dcol: int(r[dcol]), "lsoas": int(r["lsoas"]),
                     "households": float(r["pop"]), "installs": int(r["n"]),
                     "rate_per_1000": round(rate, 3),
                     "lo95": round(lo, 3), "hi95": round(hi, 3)})
    return pd.DataFrame(rows)


def main() -> None:
    RES.mkdir(parents=True, exist_ok=True)
    out: dict = {"seed": SEED, "bus_window": [BUS_START, BUS_END],
                 "grant_per_hp_gbp": BUS_GRANT_HP}

    hp = load_installs()
    frame = pd.read_parquet(PROC / "lsoa_frame.parquet")
    eng = frame[frame["lsoa11cd"].str.startswith("E01")
                & frame["households"].notna()
                & frame["imd_rank"].notna()].copy()
    print(f"English analysis frame: {len(eng):,} LSOAs, "
          f"{eng['households'].sum():,.0f} households")

    # ---------------- numerator ------------------------------------------
    busd = hp[(hp["era"] == "bus") & hp["retrofit"]].copy()
    inst = dedupe_first(busd)
    out["counts"] = {
        "hp_lodgements_all_2012_2026": int(len(hp)),
        "bus_window_retrofit_hp_lodgements": int(len(busd)),
        "bus_window_properties_deduped": int(len(inst)),
        "lsoa_join_rate": round(float(inst["lsoa11cd"].notna().mean()), 4),
    }
    ie = inst[inst["lsoa11cd"].isin(set(eng["lsoa11cd"]))].copy()
    out["counts"]["england_installs_in_frame"] = int(len(ie))
    print(f"BUS-window retrofit heat-pump lodgements: {len(busd):,}")
    print(f"  deduped to properties: {len(inst):,} "
          f"(LSOA join {inst['lsoa11cd'].notna().mean():.3%})")
    print(f"  in the English frame: {len(ie):,}")

    f = by_lsoa(ie, eng, "installs")

    # ---------------- HEADLINE -------------------------------------------
    boot = ci_bootstrap(f["installs"].to_numpy(), f["households"].to_numpy(),
                        f["imd_rank"].to_numpy(), reps=1000, seed=SEED)
    out["headline_C_IMD"] = boot
    print(f"\nHEADLINE  C_IMD = {boot['ci']:+.4f} "
          f"[{boot['lo95']:+.4f}, {boot['hi95']:+.4f}] "
          f"on {boot['n_events']:,} adoptions in {boot['n_areas']:,} LSOAs")

    dt = decile_table(f, "installs", "households", "imd_decile")
    out["decile_table_imd"] = dt.to_dict("records")
    print("\nadoption rate per 1,000 households by IMD decile "
          "(1 = most deprived):")
    print(dt.to_string(index=False))

    d1 = dt[dt["imd_decile"] == 1].iloc[0]
    d10 = dt[dt["imd_decile"] == 10].iloc[0]
    rr, rlo, rhi = rate_ratio_ci(int(d10["installs"]), d10["households"],
                                 int(d1["installs"]), d1["households"])
    out["decile10_over_decile1"] = {"ratio": round(rr, 3),
                                    "lo95": round(rlo, 3),
                                    "hi95": round(rhi, 3)}
    print(f"\nleast-deprived / most-deprived rate ratio: {rr:.2f} "
          f"[{rlo:.2f}, {rhi:.2f}]")

    top5 = dt[dt["imd_decile"] >= 6]
    out["share_installs_less_deprived_half"] = round(
        float(top5["installs"].sum() / dt["installs"].sum()), 4)
    out["share_households_less_deprived_half"] = round(
        float(top5["households"].sum() / dt["households"].sum()), 4)
    out["spend_note"] = (
        "no spending total is reported: the grant is flat per installation, so "
        "the concentration index of spending equals the concentration index of "
        "adoption whatever the grant level, and the detected numerator is not "
        "the BUS-funded population (see RESULTS.md Finding 5)")
    print(f"share of adoptions in the less deprived half: "
          f"{out['share_installs_less_deprived_half']:.3f} "
          f"(households {out['share_households_less_deprived_half']:.3f})")

    # ---------------- value arm ------------------------------------------
    fv = f[f["median_price"].notna() & (f["n_price_txn"] >= 5)].copy()
    bv = ci_bootstrap(fv["installs"].to_numpy(), fv["households"].to_numpy(),
                      fv["median_price"].to_numpy(), reps=1000, seed=SEED)
    g_val = gini(fv["median_price"].to_numpy(), fv["households"].to_numpy())
    out["value_arm"] = {
        "C_value": bv,
        "gini_lsoa_median_price": round(g_val, 4),
        "kakwani_C_minus_gini": round(bv["ci"] - g_val, 4),
        "lsoas_used": int(len(fv)),
        "min_price_txn_per_lsoa": 5,
    }
    fv = fv.copy()
    fv["value_decile"] = pd.qcut(fv["median_price"].rank(method="first"), 10,
                                 labels=False) + 1
    vt = decile_table(fv, "installs", "households", "value_decile")
    out["decile_table_value"] = vt.to_dict("records")
    print(f"\nC_value (against LSOA median sale price) = {bv['ci']:+.4f} "
          f"[{bv['lo95']:+.4f}, {bv['hi95']:+.4f}]; "
          f"Gini(value) = {g_val:.4f}; Kakwani = {bv['ci'] - g_val:+.4f}")
    print(vt.to_string(index=False))

    # ---------------- internal benchmarks ---------------------------------
    bench: dict = {}

    rhi = dedupe_first(hp[(hp["era"] == "rhi") & hp["retrofit"]].copy())
    rhi = rhi[rhi["lsoa11cd"].isin(set(eng["lsoa11cd"]))]
    fr = by_lsoa(rhi, eng, "n")
    bench["rhi_era_hp"] = ci_bootstrap(fr["n"].to_numpy(),
                                       fr["households"].to_numpy(),
                                       fr["imd_rank"].to_numpy(), seed=SEED)

    pre = dedupe_first(hp[(hp["era"] == "pre_rhi") & hp["retrofit"]].copy())
    pre = pre[pre["lsoa11cd"].isin(set(eng["lsoa11cd"]))]
    fp = by_lsoa(pre, eng, "n")
    bench["pre_rhi_hp"] = ci_bootstrap(fp["n"].to_numpy(),
                                       fp["households"].to_numpy(),
                                       fp["imd_rank"].to_numpy(), seed=SEED)

    bench["eco_assessments_bus_window"] = ci_bootstrap(
        eng["n_eco_bus"].to_numpy(), eng["households"].to_numpy(),
        eng["imd_rank"].to_numpy(), seed=SEED)
    bench["all_lodgements_bus_window"] = ci_bootstrap(
        eng["n_cert_bus"].to_numpy(), eng["households"].to_numpy(),
        eng["imd_rank"].to_numpy(), seed=SEED)

    newb = dedupe_first(hp[(hp["era"] == "bus") & (~hp["retrofit"])].copy())
    newb = newb[newb["lsoa11cd"].isin(set(eng["lsoa11cd"]))]
    fn = by_lsoa(newb, eng, "n")
    bench["new_dwelling_hp_bus_window"] = ci_bootstrap(
        fn["n"].to_numpy(), fn["households"].to_numpy(),
        fn["imd_rank"].to_numpy(), seed=SEED)

    out["benchmarks"] = bench
    print("\ninternal benchmarks (same machinery, same frame):")
    for k, v in bench.items():
        print(f"  {k:32s} C = {v['ci']:+.4f} "
              f"[{v['lo95']:+.4f}, {v['hi95']:+.4f}]  n = {v['n_events']:,}")

    f.to_parquet(PROC / "lsoa_analysis.parquet", index=False)
    inst.to_parquet(PROC / "bus_installs.parquet", index=False)
    with open(RES / "headline.json", "w") as fh:
        json.dump(out, fh, indent=2)
    print(f"\nwrote {RES / 'headline.json'}")


if __name__ == "__main__":
    main()
