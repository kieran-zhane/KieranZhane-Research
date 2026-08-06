#!/usr/bin/env python3
"""A3. The gas covariate is contaminated by the outcome.

gas_share is the share of an LSOA's 2012-2026 certificates whose main fuel is
mains gas, computed over ALL certificates including the heat-pump certificates
that form the numerator. Rebuild it with every heat-pump certificate removed
from both counts, refit, recompute.

OVERTURNED if C_value* on (gas_share_purged, rural_share) > +0.0479;
WEAKENED if in (+0.0319, +0.0479]; SURVIVES if <= +0.0319.
Controls: WORLD-PRICE must OVERTURN; WORLD-GAS must SURVIVE.
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from v2common import (PROC, RES, SEED, _purged_gas, load_frame, make_world,
                      standardised_index, verdict)

SURV, OVER = 0.0319, 0.0479


def purged_gasflag(f: pd.DataFrame) -> pd.Series:
    """The same purge applied to the second gas measure."""
    comp = pd.read_parquet(PROC / "pc_composition.parquet",
                           columns=["postcode", "n_gasflag_known",
                                    "n_gasflag_y"])
    pcl = pd.read_parquet(PROC / "postcode_lookup.parquet",
                          columns=["postcode", "lsoa11cd"])
    g = (comp.merge(pcl, on="postcode", how="inner")
         .groupby("lsoa11cd")[["n_gasflag_known", "n_gasflag_y"]].sum()
         .reset_index())
    hp = pd.read_parquet(PROC / "hp_lodgements.parquet",
                         columns=["postcode", "mains_gas_flag"])
    hp = hp.merge(pcl, on="postcode", how="left")
    gf = hp["mains_gas_flag"].fillna("")
    hp["gk"] = gf.isin(["Y", "N"]).astype(int)
    hp["gy"] = (gf == "Y").astype(int)
    hgs = hp.groupby("lsoa11cd")[["gk", "gy"]].sum().reset_index()
    g = g.merge(hgs, on="lsoa11cd", how="left").fillna({"gk": 0, "gy": 0})
    g["K"] = g["n_gasflag_known"] - g["gk"]
    g["Y"] = g["n_gasflag_y"] - g["gy"]
    g["gasflag_share_purged"] = np.where(g["K"] > 0, g["Y"] / g["K"], np.nan)
    return f[["lsoa11cd"]].merge(
        g[["lsoa11cd", "gasflag_share_purged"]], on="lsoa11cd",
        how="left")["gasflag_share_purged"]


def run(f: pd.DataFrame, gas_purged: np.ndarray,
        gasflag_purged=None, boot: bool = False) -> dict:
    d = f.copy()
    d["gas_share_purged"] = gas_purged
    d["gas_share_purged2"] = d["gas_share_purged"] ** 2
    if gasflag_purged is not None:
        d["gasflag_share_purged"] = gasflag_purged
    dv = d[d["median_price"].notna()].copy()
    res = {}
    res["value_2cov_purged"] = standardised_index(
        dv, "installs", "households", "median_price",
        ("gas_share_purged", "rural_share"), boot=boot)
    res["value_5cov_purged"] = standardised_index(
        dv, "installs", "households", "median_price",
        ("gas_share_purged", "gas_share_purged2", "rural_share", "flat_share",
         "mean_floor_area"), boot=boot)
    res["imd_2cov_purged"] = standardised_index(
        d, "installs", "households", "imd_rank",
        ("gas_share_purged", "rural_share"), boot=boot)
    if gasflag_purged is not None:
        res["value_2cov_gasflag_purged"] = standardised_index(
            dv, "installs", "households", "median_price",
            ("gasflag_share_purged", "rural_share"), boot=boot)
    ok = d["gas_share"].notna() & d["gas_share_purged"].notna()
    res["corr_gas_vs_purged"] = round(float(np.corrcoef(
        d.loc[ok, "gas_share"], d.loc[ok, "gas_share_purged"])[0, 1]), 4)
    x = res["value_2cov_purged"]["C"]
    res["verdict"] = verdict(x, SURV, OVER)
    return res


def main() -> dict:
    f = load_frame()
    out = {"attack": "A3", "thresholds": {"surv_le": SURV, "over_gt": OVER}}

    for tag, world, want in [("control_claim_false", "WORLD-PRICE",
                              "OVERTURNED"),
                             ("control_claim_true", "WORLD-GAS", "SURVIVES")]:
        w = make_world(world, f)
        wf = w["frame"]
        # the world's own purged gas measure is the true one it was built on
        r = run(wf, wf["gas_share_purged_true"].to_numpy())
        r["pop_C_value"] = w["pop_C_value"]
        out[tag] = {"world": world, "want": want, **r}
        print(f"  CONTROL {world:12s} popCval={w['pop_C_value']:+.4f} "
              f"C_value*={r['value_2cov_purged']['C']:+.4f} -> {r['verdict']}")

    ok = (out["control_claim_false"]["verdict"] == "OVERTURNED"
          and out["control_claim_true"]["verdict"] == "SURVIVES")
    out["admissible"] = bool(ok)
    if not ok:
        out["result"] = "INADMISSIBLE: claim recorded UNTESTED"
        print("  A3 INADMISSIBLE")
        return out

    pg = _purged_gas(f)
    gfp = purged_gasflag(f)
    r = run(f, pg["gas_share_purged"].to_numpy(), gfp.to_numpy(), boot=True)
    r["hp_certs_removed_from_gas_denominator"] = int(pg["fk"].sum())
    r["hp_certs_recording_mains_gas"] = int(pg["mg"].sum())
    out["real"] = r
    for k in ["value_2cov_purged", "value_5cov_purged",
              "value_2cov_gasflag_purged", "imd_2cov_purged"]:
        b = r[k].get("boot", {})
        print(f"  REAL {k:26s} C*={r[k]['C']:+.4f} "
              f"[{b.get('lo95', float('nan')):+.4f},"
              f"{b.get('hi95', float('nan')):+.4f}]")
    print(f"  corr(gas_share, purged) = {r['corr_gas_vs_purged']} "
          f"-> {r['verdict']}")
    return out


if __name__ == "__main__":
    o = main()
    (RES / "v2_a3.json").write_text(json.dumps(o, indent=2))
