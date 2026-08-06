"""A1. The metered basis of the headline premium. Run exactly as registered.

Falsification condition (ATTACK-REGISTER-V2.md, A1):
  OVERTURNED if (i) the implied load factor of any REPD-Operational AR3 plant in
  a full year falls below 0.195 under the convention the pipeline uses, or
  (ii) the median of max(quantity)/generationCapacity across the 20 AR3 BM Units
  is below 0.60.
  WEAKENED if the implied load factor falls in [0.195, 0.231).
  SURVIVES only if LF >= 0.231 and the capacity-ratio median >= 0.60.

Both positive controls are built and run FIRST, before any real-data statistic.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from common import (AR3_PROJECTS, RAW, SEED, hours_in_year, jdump, load_b1610,
                    load_bmu_registry, load_register, load_settlement)

LF_OVERTURN = 0.195   # 2025 settled-offshore null minimum
LF_WEAKEN = 0.231     # 2025 settled-offshore null p10
CAPRATIO_OVERTURN = 0.60


# --------------------------------------------------------------------------
# step 2: the null, rebuilt here from raw (settled offshore CfD units)
# --------------------------------------------------------------------------
def settled_offshore_null(gen: pd.DataFrame, reg: pd.DataFrame) -> pd.DataFrame:
    cap = reg.set_index("CFD_ID")["Maximum_Contract_Capacity_MW"]
    off = gen[gen["Technology"].astype(str).str.contains("Offshore", na=False)].copy()
    off["yr"] = off["Settlement_Date"].dt.year
    rows = []
    for yr in (2024, 2025):
        t = off[off["yr"] == yr].groupby("CfD_ID")["CFD_Generation_MWh"].sum().reset_index()
        t["cap"] = t["CfD_ID"].map(cap)
        t = t.dropna(subset=["cap"])
        t = t[t["cap"] > 50]
        t["lf"] = t["CFD_Generation_MWh"] / (t["cap"] * hours_in_year(yr))
        rows.append(dict(year=yr, n=len(t), min=t["lf"].min(), p10=t["lf"].quantile(0.10),
                         median=t["lf"].median(), max=t["lf"].max()))
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# the attack statistic, as a function of an annual-output series
# --------------------------------------------------------------------------
def lf_from_annual(attributed_mwh: float, denom_mw: float, year: int) -> float:
    return attributed_mwh / (denom_mw * hours_in_year(year))


def verdict_from_lf(min_lf: float, cap_ratio_median: float | None) -> str:
    if min_lf < LF_OVERTURN:
        return "OVERTURNED"
    if cap_ratio_median is not None and cap_ratio_median < CAPRATIO_OVERTURN:
        return "OVERTURNED"
    if min_lf < LF_WEAKEN:
        return "WEAKENED"
    return "SURVIVES"


# --------------------------------------------------------------------------
# POSITIVE CONTROLS (run first)
# --------------------------------------------------------------------------
def controls(gen: pd.DataFrame, reg: pd.DataFrame) -> dict:
    """Claim-FALSE: a settled offshore unit (contracted MW > 300, full year of
    settlement) whose daily generation is thinned to a deterministic 1-in-6
    subsample; complete measurement is false by construction -> must OVERTURN.
    Claim-TRUE: the same unit unthinned -> must SURVIVE."""
    cap = reg.set_index("CFD_ID")["Maximum_Contract_Capacity_MW"]
    off = gen[gen["Technology"].astype(str).str.contains("Offshore", na=False)].copy()
    off["yr"] = off["Settlement_Date"].dt.year
    y = 2025
    t = off[off["yr"] == y].groupby(["CfD_ID", "Settlement_Date"])["CFD_Generation_MWh"].sum()
    t = t.reset_index()
    t["cap"] = t["CfD_ID"].map(cap)
    t = t.dropna(subset=["cap"])
    t = t[t["cap"] > 300]
    nd = t.groupby("CfD_ID")["Settlement_Date"].nunique()
    elig = sorted(nd[nd >= 360].index.tolist())
    # deterministic pick: largest contracted capacity, ties broken by CfD_ID
    caps = {u: float(cap[u]) for u in elig}
    unit = sorted(elig, key=lambda u: (-caps[u], u))[0]
    u = t[t["CfD_ID"] == unit].sort_values("Settlement_Date").reset_index(drop=True)
    denom = float(caps[unit])

    lf_true = lf_from_annual(u["CFD_Generation_MWh"].sum(), denom, y)
    keep = (np.arange(len(u)) % 6) == 0          # deterministic 1-in-6, SEED=0
    lf_false = lf_from_annual(u.loc[keep, "CFD_Generation_MWh"].sum(), denom, y)

    v_false = verdict_from_lf(lf_false, None)
    v_true = verdict_from_lf(lf_true, None)
    return dict(control_unit=unit, control_cap_MW=denom, control_year=y,
                control_days=int(len(u)),
                claim_false_lf=lf_false, claim_false_verdict=v_false,
                claim_false_pass=bool(v_false == "OVERTURNED"),
                claim_true_lf=lf_true, claim_true_verdict=v_true,
                claim_true_pass=bool(v_true == "SURVIVES"))


# --------------------------------------------------------------------------
# REAL ATTACK
# --------------------------------------------------------------------------
def run_real(b: pd.DataFrame, gen: pd.DataFrame, reg: pd.DataFrame,
             bm: pd.DataFrame) -> dict:
    null = settled_offshore_null(gen, reg)

    b = b.copy()
    b["yr"] = b["settlementDate"].dt.year
    cover = b.groupby(["plant", "yr"])["settlementDate"].nunique()

    # step 1: implied load factor for REPD-Operational AR3 plants, full years
    rows = []
    for plant, meta in AR3_PROJECTS.items():
        if meta["repd_status"] != "Operational":
            continue
        share = min(meta["contract_MW"] / meta["nameplate_MW"], 1.0)
        for yr in sorted(b.loc[b["plant"] == plant, "yr"].unique()):
            days = int(cover.get((plant, yr), 0))
            full = days >= (366 if yr % 4 == 0 else 365)
            if not full:
                continue
            qsum = float(b[(b["plant"] == plant) & (b["yr"] == yr)]["q"].sum())
            for conv, mwh in (("divide_by_2_MW_to_MWh", qsum / 2.0),
                              ("no_divide_MWh_per_SP", qsum)):
                rows.append(dict(
                    plant=plant, year=int(yr), convention=conv, days=days,
                    plant_MWh=mwh, attributed_MWh=mwh * share,
                    attrib_share=share,
                    lf_registered=lf_from_annual(mwh * share, meta["nameplate_MW"], yr),
                    lf_vs_contracted=lf_from_annual(mwh * share, meta["contract_MW"], yr),
                    lf_plant_vs_nameplate=lf_from_annual(mwh, meta["nameplate_MW"], yr),
                ))
    lf = pd.DataFrame(rows)

    # step 3: max(quantity)/generationCapacity over the 20 AR3 BM Units
    gcs = bm.dropna(subset=["elexonBmUnit"]).drop_duplicates("elexonBmUnit")
    gc = pd.Series(gcs["gc"].to_numpy(), index=gcs["elexonBmUnit"].astype(str).to_numpy())
    mx = b.groupby("bmUnit")["q"].max()
    cr = {}
    for conv, div in (("divide_by_2_MW_to_MWh", 2.0), ("no_divide_MWh_per_SP", 1.0)):
        r = ((mx / div) / pd.Series(mx.index.astype(str)).map(gc).to_numpy()).dropna()
        cr[conv] = dict(n=int(len(r)), median=float(r.median()), max=float(r.max()))

    # plant peak against nameplate: the diagnostic that reads the convention
    peaks = {}
    for plant, meta in AR3_PROJECTS.items():
        t = b[b["plant"] == plant].groupby(["settlementDate", "settlementPeriod"])["q"].sum()
        if len(t) == 0:
            continue
        pk = float(t.max())
        peaks[plant] = dict(
            peak_q=pk, nameplate_MW=meta["nameplate_MW"],
            peak_over_nameplate_paper_convention=pk / meta["nameplate_MW"],
            peak_over_nameplate_q_as_MWh=2 * pk / meta["nameplate_MW"],
            sp_within_1pc_of_peak=int((t >= 0.99 * pk).sum()))

    # SUPPLEMENTARY, not part of the registered adjudication. The peak-daily-load-
    # factor test reads the quantity convention: a real offshore farm has days at
    # or near full output, so its best day benchmarks the units of the raw field.
    dcap = gen[gen["Technology"].astype(str).str.contains("Offshore", na=False)].copy()
    dcap["yr"] = dcap["Settlement_Date"].dt.year
    capm = reg.set_index("CFD_ID")["Maximum_Contract_Capacity_MW"]
    dd = (dcap[dcap["yr"] == 2025]
          .groupby(["CfD_ID", "Settlement_Date"])["CFD_Generation_MWh"].sum().reset_index())
    dd["cap"] = dd["CfD_ID"].map(capm)
    dd = dd.dropna(subset=["cap"])
    dd = dd[dd["cap"] > 300]
    pk = dd.groupby("CfD_ID").apply(
        lambda x: x["CFD_Generation_MWh"].max() / (x["cap"].iloc[0] * 24),
        include_groups=False)
    sg = b[b["plant"] == "Seagreen"].groupby("settlementDate")["q"].sum()
    best_raw = float(sg.max())
    peak_daily = dict(
        settled_null_n=int(len(pk)), settled_null_median=float(pk.median()),
        settled_null_min=float(pk.min()), settled_null_max=float(pk.max()),
        settled_share_ge_0p90=float((pk >= 0.90).mean()),
        seagreen_best_day_raw_units=best_raw,
        seagreen_peak_daily_lf_paper_convention=best_raw * 0.5 / (1075.0 * 24),
        seagreen_peak_daily_lf_q_as_MWh=best_raw / (1075.0 * 24))

    pipeline = lf[lf["convention"] == "divide_by_2_MW_to_MWh"]
    min_lf_registered = float(pipeline["lf_registered"].min())
    min_lf_most_generous = float(lf[lf["convention"] == "no_divide_MWh_per_SP"]
                                 ["lf_plant_vs_nameplate"].min())
    v = verdict_from_lf(min_lf_registered,
                        cr["divide_by_2_MW_to_MWh"]["median"])
    return dict(
        null=null.to_dict("records"),
        load_factors=lf.to_dict("records"),
        min_lf_pipeline_convention=min_lf_registered,
        min_lf_most_generous_variant=min_lf_most_generous,
        capacity_ratio=cr, plant_peaks=peaks,
        supplementary_peak_daily_lf=peak_daily,
        verdict=v)


def main() -> dict:
    gen, reg, b, bm = load_settlement(), load_register(), load_b1610(), load_bmu_registry()
    ctl = controls(gen, reg)
    admissible = bool(ctl["claim_false_pass"] and ctl["claim_true_pass"])
    out = dict(attack="A1", seed=SEED, controls=ctl, admissible=admissible)
    if not admissible:
        out["verdict"] = "INADMISSIBLE"
        out["result"] = "attack deleted; claim recorded UNTESTED"
        return out
    out.update(run_real(b, gen, reg, bm))
    return out


if __name__ == "__main__":
    import json
    r = main()
    print(json.dumps(jdump(r), indent=1)[:6000])
