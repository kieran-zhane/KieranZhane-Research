"""UK-22 (E2) 03 - the named headline statistic.

THE ABSTRACT-CARRYING STATISTIC (named before it was computed, per the G2 rule):

  ZOMBIE CAPACITY SHARE
  the share of Great Britain's contracted transmission connection queue
  capacity, as at the NESO TEC Register of 17 July 2026, that is held by
  developer entities whose most recent Companies House accounts filing shows
  negligible balance-sheet substance (dormant, no accounts filed, micro-entity
  or total-exemption-small).

Everything else in the paper is supporting. This script computes it, its
uncertainty, its bounds under the unmatched residual, and its composition.
Script 04 then attacks it. Deterministic, no network. SEED=0.
"""
from __future__ import annotations

import json
import os

import numpy as np
import pandas as pd

from common import (AS_AT, PROC, RESULTS, SEED, cluster_bootstrap_share,
                    jprint, wilson)

out: dict = {"paper": "UK-22 (E2) The Zombie Queue", "stage": "G2 headline",
             "seed": SEED, "as_at": str(AS_AT.date()),
             "statistic_name": "zombie capacity share",
             "definition": ("share of TEC Register contracted capacity (max "
                            "cumulative total capacity per project, 17 July 2026) "
                            "held by developers whose latest Companies House "
                            "accounts_category is DORMANT, NO ACCOUNTS FILED, "
                            "MICRO ENTITY or TOTAL EXEMPTION SMALL")}

tec = pd.read_parquet(os.path.join(PROC, "queue_panel.parquet"))
cur = tec[tec.snapshot == "2026-07-17"].copy()

TOT_GW = float(cur.cap_mw.sum()) / 1000
MATCH_GW = float(cur.loc[cur.matched, "cap_mw"].sum()) / 1000
UNMATCH_GW = TOT_GW - MATCH_GW
THIN_GW = float(cur.loc[cur.thin, "cap_mw"].sum()) / 1000
TIER_A_GW = float(cur.loc[cur.tier == "A_none", "cap_mw"].sum()) / 1000
TIER_B_GW = float(cur.loc[cur.tier == "B_minimal", "cap_mw"].sum()) / 1000

jprint("03 HEADLINE - zombie capacity share, GB transmission queue, 2026-07-17")
print(f"  Register total                       : {TOT_GW:8.2f} GW "
      f"across {len(cur):,} projects")
print(f"  Matched to Companies House           : {MATCH_GW:8.2f} GW "
      f"({MATCH_GW / TOT_GW * 100:.1f} per cent)")
print(f"  Unmatched residual                   : {UNMATCH_GW:8.2f} GW "
      f"({UNMATCH_GW / TOT_GW * 100:.1f} per cent)")
print()
print(f"  Tier A (dormant / no accounts filed) : {TIER_A_GW:8.2f} GW")
print(f"  Tier B (micro-entity / small exempt) : {TIER_B_GW:8.2f} GW")
print(f"  THIN = A + B                         : {THIN_GW:8.2f} GW")
print()

share_all = THIN_GW / TOT_GW
share_matched = THIN_GW / MATCH_GW
share_upper = (THIN_GW + UNMATCH_GW) / TOT_GW
print(f"  HEADLINE (share of full register)    : {share_all * 100:6.2f} per cent")
print(f"  (share of matched capacity only)     : {share_matched * 100:6.2f} per cent")
print(f"  Bounds from the unmatched residual   : "
      f"[{share_all * 100:.2f}, {share_upper * 100:.2f}] per cent "
      f"(none / all of the unmatched are thin)")

# Uncertainty. The register is a census at a date, so there is no sampling
# error in the usual sense; the material uncertainty is how concentrated the
# number is on a small number of entities. A developer-cluster bootstrap
# answers exactly that question.
vals = cur["cap_mw"].to_numpy(dtype=float)
flags = cur["thin"].to_numpy(dtype=bool)
clus = cur["norm"].fillna("__UNMATCHED__" + cur["pid"]).to_numpy()
bmean, blo, bhi = cluster_bootstrap_share(vals, flags, clus, n_rep=2000, seed=SEED)
print(f"  Developer-cluster bootstrap (2,000 reps, SEED=0): mean "
      f"{bmean * 100:.2f}, 95 per cent interval "
      f"[{blo * 100:.2f}, {bhi * 100:.2f}] per cent")

# Unweighted project-count share, with a Wilson interval, as the companion.
k = int(cur.thin.sum())
n = int(len(cur))
wlo, whi = wilson(k, n)
print(f"  Project-count share: {k}/{n} = {k / n * 100:.2f} per cent "
      f"(Wilson 95 per cent [{wlo * 100:.2f}, {whi * 100:.2f}])")

out["headline"] = {
    "register_total_gw": round(TOT_GW, 5),
    "register_projects": int(len(cur)),
    "matched_gw": round(MATCH_GW, 5),
    "unmatched_gw": round(UNMATCH_GW, 5),
    "tier_a_gw": round(TIER_A_GW, 5),
    "tier_b_gw": round(TIER_B_GW, 5),
    "thin_gw": round(THIN_GW, 5),
    "share_of_full_register": round(share_all, 5),
    "share_of_matched_capacity": round(share_matched, 5),
    "bound_lower_all_unmatched_substantive": round(share_all, 5),
    "bound_upper_all_unmatched_thin": round(share_upper, 5),
    "cluster_bootstrap": {"reps": 2000, "mean": round(bmean, 5),
                          "lo95": round(blo, 5), "hi95": round(bhi, 5)},
    "project_count_share": {"k": k, "n": n, "share": round(k / n, 5),
                            "wilson_lo95": round(wlo, 5),
                            "wilson_hi95": round(whi, 5)},
    "tier_a_only_share": round(TIER_A_GW / TOT_GW, 5),
}

# ---------------------------------------------------------------------------
# Composition of the headline
# ---------------------------------------------------------------------------
jprint("03 HEADLINE - composition")


def share_table(df: pd.DataFrame, by: str) -> pd.DataFrame:
    t = df.groupby(by, dropna=False).agg(
        projects=("pid", "size"), gw=("cap_mw", lambda s: s.sum() / 1000),
        thin_projects=("thin", "sum"),
        thin_gw=("cap_mw", lambda s: 0.0))
    thin_gw = (df[df.thin].groupby(by, dropna=False)["cap_mw"].sum() / 1000)
    t["thin_gw"] = thin_gw.reindex(t.index).fillna(0.0)
    t["thin_share"] = t.thin_gw / t.gw
    return t.sort_values("gw", ascending=False)


for by, label in [("status", "project status"), ("host_to", "transmission owner"),
                  ("agreement", "agreement type")]:
    t = share_table(cur, by)
    print(f"\n  By {label}:")
    print(t.to_string(float_format=lambda x: f"{x:,.3f}"))
    out[f"by_{by}"] = json.loads(t.reset_index().to_json(orient="records"))

# Plant type collapsed to a lead technology
def lead_tech(s: str) -> str:
    if not isinstance(s, str):
        return "Unknown"
    parts = [p.strip() for p in s.split(";")]
    for pref in ["Wind Offshore", "Nuclear", "Pump Storage", "CCGT (Combined Cycle Gas Turbine)",
                 "Wind Onshore", "Energy Storage System", "PV Array (Photo Voltaic/solar)"]:
        if pref in parts:
            return pref
    return parts[0] if parts else "Unknown"


cur["tech"] = cur["plant_type"].map(lead_tech)
t = share_table(cur, "tech")
print("\n  By lead technology:")
print(t.head(10).to_string(float_format=lambda x: f"{x:,.3f}"))
out["by_tech"] = json.loads(t.reset_index().to_json(orient="records"))

# Live pipeline (everything not already built) -- the policy-relevant denominator
live = cur[cur.status != "Built"]
live_share = float(live.loc[live.thin, "cap_mw"].sum() / live.cap_mw.sum())
print(f"\n  Live pipeline (status != Built): {live.cap_mw.sum() / 1000:.2f} GW, "
      f"zombie share {live_share * 100:.2f} per cent "
      f"({live.loc[live.thin, 'cap_mw'].sum() / 1000:.2f} GW)")
out["live_pipeline"] = {
    "gw": round(float(live.cap_mw.sum()) / 1000, 5),
    "projects": int(len(live)),
    "thin_gw": round(float(live.loc[live.thin, "cap_mw"].sum()) / 1000, 5),
    "thin_share": round(live_share, 5),
}

# Gate classification (post-November-2025 connections reform), RQ2
gate = cur.copy()
gate["gate_lbl"] = gate["gate"].map({1.0: "Gate 1", 2.0: "Gate 2"}).fillna("Unclassified")
t = share_table(gate, "gate_lbl")
print("\n  By Gate classification (reform marker, descriptive only):")
print(t.to_string(float_format=lambda x: f"{x:,.3f}"))
out["by_gate"] = json.loads(t.reset_index().to_json(orient="records"))

# Concentration of the thin capacity
thin = cur[cur.thin]
top = (thin.groupby("customer")["cap_mw"].sum().sort_values(ascending=False) / 1000)
print(f"\n  Thin capacity is held by {thin['norm'].nunique()} distinct entities; "
      f"top 10 hold {top.head(10).sum():.2f} GW of {THIN_GW:.2f} GW "
      f"({top.head(10).sum() / THIN_GW * 100:.1f} per cent)")
print(top.head(10).to_string(float_format=lambda x: f"{x:,.3f}"))
out["thin_concentration"] = {
    "distinct_entities": int(thin["norm"].nunique()),
    "top10_gw": round(float(top.head(10).sum()), 5),
    "top10_share_of_thin": round(float(top.head(10).sum() / THIN_GW), 5),
    "top10": {str(k2): round(float(v), 4) for k2, v in top.head(10).items()},
}

# ---------------------------------------------------------------------------
# Robustness of the headline to the capacity definition and the unit of count
# ---------------------------------------------------------------------------
jprint("03 HEADLINE - robustness to the capacity definition")
alt_tot = float(cur.mw_increase.sum()) / 1000
alt_thin = float(cur.loc[cur.thin, "mw_increase"].sum()) / 1000
print(f"  Capacity as the sum of MW Increase / Decrease rather than the maximum "
      f"cumulative total: {alt_tot:.2f} GW, thin {alt_thin:.2f} GW = "
      f"{alt_thin / alt_tot * 100:.2f} per cent")
devs = cur.drop_duplicates("norm")
dm = devs[devs.matched]
print(f"  Unweighted by capacity: {int(dm.thin.sum())} of {len(dm)} matched "
      f"developer entities file thin accounts = {dm.thin.mean() * 100:.2f} per cent")
out["robustness"] = {
    "alt_capacity_sum_of_increments": {
        "total_gw": round(alt_tot, 5), "thin_gw": round(alt_thin, 5),
        "share": round(alt_thin / alt_tot, 5)},
    "unweighted_developer_share": {
        "thin_developers": int(dm.thin.sum()), "matched_developers": int(len(dm)),
        "share": round(float(dm.thin.mean()), 5)},
}

with open(os.path.join(RESULTS, "headline.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nWrote {os.path.join(RESULTS, 'headline.json')}")
