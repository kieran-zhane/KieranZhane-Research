#!/usr/bin/env python3
"""
06_supporting.py - UK-15 G2 pipeline, step 6: supporting measurement.

  (1) RQ2 coverage validation in both directions against the DESNZ Boiler
      Upgrade Scheme official statistics, including the detector's
      false-positive bound and the composition discrepancy against BUS
      table 1.5 (rural/urban) and table 1.6 (on/off gas grid).
  (2) An external extension of ATTACK B: reweight the detected installs so
      their rural/urban composition matches the official BUS population, then
      recompute both incidence indices.
  (3) RQ1 adoption profile: tenure, property type, technology, pre-install EPC
      band and fuel, subsidy-visible transaction types, era trend.
  (4) Scottish register diffusion counts (GB framing, RQ1 only).

Writes results/supporting.json.
"""

from __future__ import annotations

import json
import re
import time
from pathlib import Path

import numpy as np
import pandas as pd

from common import BUS_END, BUS_START, SEED, ci_bootstrap, era

np.random.seed(SEED)
WS = Path(__file__).resolve().parent.parent
PROC = WS / "data" / "processed"
RES = WS / "results"
RAW = WS / "data" / "raw"
BUS_XLSX = RAW / "BUS_statistics_May_2026.xlsx"
SCOT = RAW / "scotland_epc"
HP_RE = re.compile(r"heat pump|pwmp gwres", re.IGNORECASE)


def bus_tables() -> dict:
    la = re.compile(r"^(E0[6789]\d{6}|W06\d{6})$")
    q = pd.read_excel(BUS_XLSX, sheet_name="Q1.2", skiprows=12)
    q.columns = ["area_code", "region", "county_ua", "lad", "hp", "biomass"]
    q = q[q["area_code"].astype(str).str.match(la)]
    q["hp"] = pd.to_numeric(q["hp"], errors="coerce")
    redemptions_to_mar26 = int(q["hp"].dropna().sum())

    def split(sheet: str) -> dict:
        d = pd.read_excel(BUS_XLSX, sheet_name=sheet, skiprows=3, header=None)
        d = d.iloc[4:, [0, 1, 5]]
        d.columns = ["cls", "aswhp", "gshp"]
        d = d[d["cls"].notna()]
        d["aswhp"] = pd.to_numeric(d["aswhp"], errors="coerce")
        d["gshp"] = pd.to_numeric(d["gshp"], errors="coerce")
        d = d.dropna(subset=["aswhp"])
        d["hp"] = d["aswhp"] + d["gshp"].fillna(0)
        tot = d.loc[d["cls"].str.lower().str.contains("total"), "hp"]
        body = d[~d["cls"].str.lower().str.contains("total")]
        return {str(r["cls"]): {"heat_pumps": int(r["hp"]),
                                "share": round(float(r["hp"] / tot.iloc[0]), 4)}
                for _, r in body.iterrows()}

    return {"redemptions_paid_hp_to_mar2026_ew": redemptions_to_mar26,
            "table_1_5_rural_urban_to_may2026": split("1.5"),
            "table_1_6_gas_grid_to_may2026": split("1.6")}


def scotland_counts() -> dict:
    files = sorted(SCOT.glob("Q* *.csv"))
    yr_all: dict[str, int] = {}
    yr_hp: dict[str, int] = {}
    ten: dict[str, int] = {}
    t0 = time.time()
    for f in files:
        for enc in ("utf-8-sig", "latin-1"):
            try:
                d = pd.read_csv(f, skiprows=[1], dtype=str, encoding=enc,
                                usecols=lambda c: c.strip().upper() in
                                {"MAINHEAT_DESCRIPTION", "LODGEMENT_DATE",
                                 "TENURE"}, on_bad_lines="skip",
                                low_memory=False)
                break
            except UnicodeDecodeError:
                continue
        d.columns = [c.strip().upper() for c in d.columns]
        y = d["LODGEMENT_DATE"].fillna("").str.slice(0, 4)
        hp = d["MAINHEAT_DESCRIPTION"].fillna("").str.contains(HP_RE)
        for k, v in y.value_counts().items():
            yr_all[k] = yr_all.get(k, 0) + int(v)
        for k, v in y[hp].value_counts().items():
            yr_hp[k] = yr_hp.get(k, 0) + int(v)
        for k, v in d.loc[hp, "TENURE"].fillna("(missing)").value_counts().items():
            ten[k] = ten.get(k, 0) + int(v)
    print(f"  Scotland: {len(files)} quarterly files, "
          f"{sum(yr_all.values()):,} certificates, {sum(yr_hp.values()):,} "
          f"heat-pump certificates ({time.time() - t0:.0f}s)")
    return {"certificates_by_year": dict(sorted(yr_all.items())),
            "heat_pump_certificates_by_year": dict(sorted(yr_hp.items())),
            "heat_pump_tenure": dict(sorted(ten.items(), key=lambda kv: -kv[1]))}


def main() -> None:
    RES.mkdir(parents=True, exist_ok=True)
    out: dict = {"seed": SEED}

    hp = pd.read_parquet(PROC / "hp_lodgements.parquet")
    hp["tt"] = hp["transaction_type"].fillna("").str.lower()
    hp["retrofit"] = ~hp["tt"].str.contains("new dwelling")
    hp["era"] = era(hp["lodgement_date"])
    inst = pd.read_parquet(PROC / "bus_installs.parquet")
    prior = pd.read_parquet(PROC / "prior_cert.parquet")
    f = pd.read_parquet(PROC / "lsoa_analysis_plus.parquet")
    eng = set(f["lsoa11cd"])
    bus = bus_tables()
    out["bus_official"] = bus

    # ---------------- RQ2 coverage, both directions -----------------------
    inst["uprn_key"] = pd.to_numeric(inst["uprn"], errors="coerce")
    m = inst.merge(prior.rename(columns={"uprn_i": "uprn_key"})[
        ["uprn_key", "prior_date", "prior_is_hp", "prior_main_fuel",
         "prior_band"]], on="uprn_key", how="left")
    m["prior_is_hp_b"] = m["prior_is_hp"].astype("object")
    n_ew = len(m)
    n_already = int((m["prior_is_hp_b"] == True).sum())            # noqa: E712
    n_switch = int((m["prior_is_hp_b"] == False).sum())            # noqa: E712
    n_noprior = int(m["prior_date"].isna().sum())
    red = bus["redemptions_paid_hp_to_mar2026_ew"]
    cov = {
        "epc_bus_window_retrofit_properties_ew": n_ew,
        "bus_redemptions_paid_hp_to_mar2026_ew": red,
        "raw_ratio_epc_over_bus": round(n_ew / red, 4),
        "detector_false_positive_prior_cert_already_heat_pump": n_already,
        "false_positive_share": round(n_already / n_ew, 4),
        "properties_after_stripping_known_prior_heat_pump": n_ew - n_already,
        "ratio_after_stripping": round((n_ew - n_already) / red, 4),
        "observed_switchers": n_switch,
        "no_prior_certificate": n_noprior,
    }
    print("RQ2 coverage validation (England and Wales):")
    for k, v in cov.items():
        print(f"  {k}: {v:,}" if isinstance(v, int) else f"  {k}: {v}")
    out["coverage"] = cov

    # composition against the official population
    me = m[m["lsoa11cd"].isin(eng)].merge(
        f[["lsoa11cd", "rural", "imd_decile", "gas_q"]], on="lsoa11cd",
        how="left")
    rr = me["rural"].value_counts(normalize=True).round(4).to_dict()
    off = (me.loc[me["prior_is_hp_b"] == False, "prior_main_fuel"]  # noqa: E712
           .fillna("").str.lower())
    off = off[off != ""]
    comp = {
        "epc_detected_rural_share_england": float(rr.get("rural", np.nan)),
        "bus_official_rural_share": bus["table_1_5_rural_urban_to_may2026"]
            .get("Rural", {}).get("share"),
        "epc_switchers_previously_mains_gas_share": round(
            float(off.str.contains("mains gas").mean()), 4),
        "epc_switchers_with_readable_prior_fuel": int(len(off)),
        "bus_official_on_gas_grid_share": bus["table_1_6_gas_grid_to_may2026"]
            .get("On gas grid", {}).get("share"),
        "note": ("the rural comparison is like for like, both being the ONS "
                 "rural/urban classification of the property postcode; the "
                 "gas comparison is not, EPC measuring the dwelling's "
                 "pre-install heating fuel and BUS measuring Xoserve gas-grid "
                 "connection of the postcode"),
    }
    out["composition_vs_official"] = comp
    print("\ncomposition against the official BUS population:")
    for k, v in comp.items():
        if k != "note":
            print(f"  {k}: {v}")

    # ---------------- ATTACK B, external reweight -------------------------
    tgt = bus["table_1_5_rural_urban_to_may2026"]["Rural"]["share"]
    obs = float(rr.get("rural"))
    w_rural = tgt / obs
    w_urban = (1 - tgt) / (1 - obs)
    cnt = (me.assign(w=np.where(me["rural"] == "rural", w_rural, w_urban))
           .groupby("lsoa11cd")["w"].sum().rename("n_w").reset_index())
    g = f.merge(cnt, on="lsoa11cd", how="left")
    g["n_w"] = g["n_w"].fillna(0)
    rw_imd = ci_bootstrap(g["n_w"].to_numpy(), g["households"].to_numpy(),
                          g["imd_rank"].to_numpy(), seed=SEED)
    gv = g[g["median_price"].notna()]
    rw_val = ci_bootstrap(gv["n_w"].to_numpy(), gv["households"].to_numpy(),
                          gv["median_price"].to_numpy(), seed=SEED)
    out["attack_B_external_reweight"] = {
        "target_rural_share": tgt, "observed_rural_share": round(obs, 4),
        "weight_rural": round(w_rural, 4), "weight_urban": round(w_urban, 4),
        "C_IMD_reweighted": rw_imd, "C_value_reweighted": rw_val,
    }
    print(f"\nreweighted to the official rural share ({tgt:.3f}): "
          f"C_IMD = {rw_imd['ci']:+.4f} [{rw_imd['lo95']:+.4f}, "
          f"{rw_imd['hi95']:+.4f}], C_value = {rw_val['ci']:+.4f} "
          f"[{rw_val['lo95']:+.4f}, {rw_val['hi95']:+.4f}]")

    # ---------------- RQ1 profile -----------------------------------------
    prof: dict = {}
    prof["lodgements_by_era_and_type"] = (
        hp.groupby(["era", "retrofit"]).size().rename("n")
        .reset_index().to_dict("records"))
    prof["bus_window_property_type"] = (
        m["property_type"].fillna("(missing)").value_counts().to_dict())
    prof["bus_window_tenure"] = (
        m["tenure"].fillna("(missing)").value_counts().to_dict())
    prof["bus_window_technology"] = m["hp_subtype"].value_counts().to_dict()
    prof["bus_window_transaction_type"] = (
        m["tt"].replace("", "(missing)").value_counts().head(12).to_dict())
    prof["prior_band_of_switchers"] = (
        m.loc[m["prior_is_hp_b"] == False, "prior_band"]     # noqa: E712
        .fillna("(missing)").value_counts().to_dict())
    prof["prior_fuel_of_switchers"] = (
        m.loc[m["prior_is_hp_b"] == False, "prior_main_fuel"]  # noqa: E712
        .fillna("(missing)").str.lower().value_counts().head(12).to_dict())
    prof["bus_window_country"] = m["country"].value_counts().to_dict()

    ten = (me.groupby(["imd_decile", "tenure"]).size().unstack(fill_value=0))
    prof["tenure_by_imd_decile"] = ten.to_dict()
    prof["median_floor_area_bus_window"] = float(
        m["total_floor_area"].median())
    mc = pd.read_csv(PROC / "month_counts.csv")
    prof["monthly_counts_head_tail"] = {
        "first": mc.head(3).to_dict("records"), "last": mc.tail(6).to_dict(
            "records")}
    out["rq1_profile"] = prof
    print("\nRQ1 profile, BUS-window properties (England and Wales):")
    print(f"  property type: {prof['bus_window_property_type']}")
    print(f"  tenure: {prof['bus_window_tenure']}")
    print(f"  technology: {prof['bus_window_technology']}")
    print(f"  country: {prof['bus_window_country']}")
    print(f"  median floor area: "
          f"{prof['median_floor_area_bus_window']:.0f} m2")

    print("\nScottish register (RQ1 diffusion census only):")
    out["scotland"] = scotland_counts()

    with open(RES / "supporting.json", "w") as fh:
        json.dump(out, fh, indent=2, default=float)
    print(f"\nwrote {RES / 'supporting.json'}")


if __name__ == "__main__":
    main()
