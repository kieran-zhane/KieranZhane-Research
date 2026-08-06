"""A3. "Never activated" as a contract fact rather than a snapshot fact.

Falsification condition (A3):
  "None has activated" OVERTURNED if the identity join returns one or more AR3
  rows with positive generation.
  "An entire auction vintage has DECLINED its contract" OVERTURNED if the
  deferrable share is below 0.75 of 22 contracts, WEAKENED if below 0.90.
  The unqualified tense of "has never activated" is WEAKENED and must be dated
  if the snapshot-to-earliest-expected-start gap is under 90 days.

Controls: AR2 (n=16, must match, proving the join can find activation) and
AR7 (n=211, must return zero rows).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from common import (AR3_PROJECTS, RAW, SEED, SNAPSHOT, jdump, load_b1610,
                    load_register, load_settlement)

# the paper's own name-based BMU identification (code/01_download.py AR3_BMUS)
AR3_BMUS = {
    "Seagreen": ["T_SGRWO-1", "T_SGRWO-2", "T_SGRWO-3", "T_SGRWO-4", "T_SGRWO-5", "T_SGRWO-6"],
    "Dogger Bank A": ["T_DBAWO-1", "T_DBAWO-2", "T_DBAWO-3", "T_DBAWO-4", "T_DBAWO-5"],
    "Dogger Bank B": ["T_DBBWO-1", "T_DBBWO-2", "T_DBBWO-3", "T_DBBWO-4", "T_DBBWO-5"],
    "Sofia": ["T_SOFOW-11", "T_SOFOW-12", "T_SOFOW-21", "T_SOFOW-22"],
}
CONTRACT_PLANT = {  # register CFD_ID -> B1610 plant, from Name_of_CFD_Unit
    "AR3-SEW-101": "Seagreen", "AR3-SEW-102": "Seagreen", "AR3-SEW-103": "Seagreen",
    "AR3-SOW-101": "Sofia", "AR3-SOW-102": "Sofia", "AR3-SOW-103": "Sofia",
    "AR3-DP1-101": "Dogger Bank A", "AR3-DP1-102": "Dogger Bank A", "AR3-DP1-103": "Dogger Bank A",
    "AR3-DP2-201": "Dogger Bank B", "AR3-DP2-202": "Dogger Bank B", "AR3-DP2-203": "Dogger Bank B",
}


def identity_join(reg: pd.DataFrame, gen: pd.DataFrame, round_label: str,
                  prefix: str) -> dict:
    ids = reg.loc[reg["Allocation_Round"].astype(str).str.strip() == round_label,
                  "CFD_ID"].astype(str).str.strip().unique().tolist()
    g = gen.copy()
    g["cid"] = g["CfD_ID"].astype(str).str.strip()
    exact = g[g["cid"].isin(ids)]
    pref = g[g["cid"].str.startswith(prefix)]
    both = pd.concat([exact, pref]).drop_duplicates()
    pos = both[both["CFD_Generation_MWh"] > 0]
    return dict(n_contracts=len(ids), matched_rows=int(len(both)),
                matched_rows_positive_gen=int(len(pos)),
                matched_generation_MWh=float(both["CFD_Generation_MWh"].sum()),
                matched_ids=sorted(both["cid"].unique().tolist())[:5])


def deferral_feasibility(reg: pd.DataFrame, gen: pd.DataFrame, b: pd.DataFrame,
                         round_label: str, mapping: pd.DataFrame,
                         qdiv: float = 2.0) -> dict:
    r = reg[reg["Allocation_Round"].astype(str).str.strip() == round_label].copy()
    mapped = set(mapping["CFD_Id"].astype(str).str.strip())
    plant_cum = (b.groupby("plant")["q"].sum() / qdiv).to_dict()
    settle = gen.groupby(gen["CfD_ID"].astype(str).str.strip())["CFD_Generation_MWh"].sum()
    rows = []
    for _, x in r.iterrows():
        cid = str(x["CFD_ID"]).strip()
        plant = CONTRACT_PLANT.get(cid)
        has_bmu = bool(cid in mapped or (plant is not None and plant in AR3_BMUS))
        out = plant_cum.get(plant, np.nan) if plant else settle.get(cid, 0.0)
        out = 0.0 if not np.isfinite(out) else float(out)
        cap = float(x["Maximum_Contract_Capacity_MW"])
        thr = 0.01 * cap * 8760
        rows.append(dict(cid=cid, cap_MW=cap, has_bmu=has_bmu, cum_MWh=out,
                         threshold_MWh=thr, deferrable=bool(has_bmu and out >= thr)))
    t = pd.DataFrame(rows)
    return dict(n=int(len(t)), n_deferrable=int(t["deferrable"].sum()),
                share_contracts=float(t["deferrable"].mean()),
                share_MW=float(t.loc[t["deferrable"], "cap_MW"].sum() / t["cap_MW"].sum()),
                total_MW=float(t["cap_MW"].sum()),
                deferrable_MW=float(t.loc[t["deferrable"], "cap_MW"].sum()),
                detail=t.to_dict("records"))


def main() -> dict:
    reg, gen, b = load_register(), load_settlement(), load_b1610()
    mapping = pd.read_csv(RAW / "lccc_cfd_to_bm_unit_mapping.csv")

    # ---- controls first ------------------------------------------------------
    j2 = identity_join(reg, gen, "Allocation Round 2", "AR2-")
    j7 = identity_join(reg, gen, "Allocation Round 7", "AR7-")
    d2 = deferral_feasibility(reg, gen, b, "Allocation Round 2", mapping)
    d7 = deferral_feasibility(reg, gen, b, "Allocation Round 7", mapping)
    ctl = dict(
        claim_false_AR2_join=j2, claim_false_AR2_deferral_share=d2["share_contracts"],
        claim_false_verdict="OVERTURNED" if j2["matched_rows_positive_gen"] > 0 else "SURVIVES",
        claim_false_pass=bool(j2["matched_rows_positive_gen"] > 0),
        claim_true_AR7_join=j7, claim_true_AR7_deferral_share=d7["share_contracts"],
        claim_true_verdict="SURVIVES" if j7["matched_rows"] == 0 else "OVERTURNED",
        claim_true_pass=bool(j7["matched_rows"] == 0))
    admissible = bool(ctl["claim_false_pass"] and ctl["claim_true_pass"])
    out = dict(attack="A3", seed=SEED, controls=ctl, admissible=admissible)
    if not admissible:
        out["verdict"] = "INADMISSIBLE"
        return out

    # ---- real attack ---------------------------------------------------------
    j3 = identity_join(reg, gen, "Allocation Round 3", "AR3-")
    d3 = deferral_feasibility(reg, gen, b, "Allocation Round 3", mapping, qdiv=2.0)
    d3_nodiv = deferral_feasibility(reg, gen, b, "Allocation Round 3", mapping, qdiv=1.0)
    r3 = reg[reg["Allocation_Round"].astype(str).str.strip() == "Allocation Round 3"]
    pre = r3[r3["Status"].astype(str).str.strip() == "Pre-Start Date"]
    earliest_pre = pd.to_datetime(pre["Expected_Start_Date"]).min()
    gap = int((earliest_pre - SNAPSHOT).days)

    v_activated = "OVERTURNED" if j3["matched_rows_positive_gen"] > 0 else "SURVIVES"
    s = d3["share_contracts"]
    v_declined = "OVERTURNED" if s < 0.75 else ("WEAKENED" if s < 0.90 else "SURVIVES")
    v_tense = "WEAKENED" if gap < 90 else "SURVIVES"
    out.update(join=j3, deferral=dict(share_contracts=s, share_MW=d3["share_MW"],
                                      n_deferrable=d3["n_deferrable"], n=d3["n"],
                                      total_MW=d3["total_MW"],
                                      deferrable_MW=d3["deferrable_MW"],
                                      share_contracts_no_divide=d3_nodiv["share_contracts"],
                                      detail=d3["detail"]),
               status_counts=r3["Status"].value_counts().to_dict(),
               snapshot=str(SNAPSHOT.date()),
               earliest_pre_start_expected=str(earliest_pre.date()), gap_days=gap,
               verdict_none_activated=v_activated, verdict_vintage_declined=v_declined,
               verdict_unqualified_tense=v_tense)
    return out


if __name__ == "__main__":
    import json
    r = main()
    r2 = {k: v for k, v in r.items()}
    if "deferral" in r2:
        r2["deferral"] = {k: v for k, v in r2["deferral"].items() if k != "detail"}
    print(json.dumps(jdump(r2), indent=1)[:4000])
    if "deferral" in r:
        print("\nper-contract deferrability:")
        print(pd.DataFrame(r["deferral"]["detail"]).to_string())
