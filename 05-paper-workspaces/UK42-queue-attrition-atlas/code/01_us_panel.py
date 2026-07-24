"""UK-42 G1/G2. United States leg: LBNL request-level interconnection panel.

Builds the harmonised US event panel from the LBNL complete queue file and
computes cohort attrition at three granularities that the two pre-specified
attacks need:

  A. LIFETIME status shares of the 2000-2020 Generation entry cohort (the
     Rand-et-al / Queued Up 2026 headline: ~75 percent withdrawn on capacity).
     This is the naive, horizon-unmatched number the abstract starts from.
  B. ALL-REQUEST cohort attrition at matched queue age h (Aalen-Johansen
     competing-risks CIF from the interconnection-request date), count and
     capacity bases, all regions and the date-complete ISO subset.
     -> Attack 1 (cohort-horizon matching).
  C. COMMITTED cohort attrition: among requests that reached a signed
     interconnection agreement (ia_date), withdrawal CIF measured FORWARD from
     the IA date -- the stage that is comparable to Ireland's post-offer and
     Britain's post-agreement registers. By technology too.
     -> Attack 2 (definitional / entry-stage crosswalk).

SEED=0; everything is a deterministic full count. Writes results/us_panel.json
and data/processed/us_events.parquet.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from g2_common import aj_cif, naive_share, wilson  # noqa: E402

SEED = 0
np.random.seed(SEED)

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces")
HERE = WS / "UK42-queue-attrition-atlas"
RAW = HERE / "data" / "raw"
PROC = HERE / "data" / "processed"
RES = HERE / "results"
PROC.mkdir(parents=True, exist_ok=True)
RES.mkdir(parents=True, exist_ok=True)

# Administrative censoring date: the file is the "thru 2025" edition; the last
# observed request is 2025-12-24 and the last operational date 2025-12-31.
CUTOFF = pd.Timestamp("2025-12-31")
ISO_COMPLETE = ["CAISO", "PJM", "ISO-NE", "MISO"]  # >=93 percent wd_date coverage
HORIZONS = [1.0, 2.0, 3.0, 3.1, 4.0, 5.0]
H_MATCH = 3.1  # the Irish observation horizon that everything is matched to

# ---------------------------------------------------------------- load + clean
df = pd.read_excel(RAW / "LBNL_Ix_Queue_Data_File_thru2025.xlsx",
                   sheet_name="03. Complete Queue Data", skiprows=1)
for c in ["q_date", "wd_date", "on_date", "ia_date"]:
    df[c] = pd.to_datetime(df[c], errors="coerce")
df["mw"] = df[["mw_1", "mw_2", "mw_3"]].sum(axis=1, min_count=1)
# Generation requests (drop upgrades/surplus/replacement); nan project_type kept
gen = df[df["project_type"].isin(["Generation"]) | df["project_type"].isna()].copy()

out = {"paper": "UK-42 US leg", "seed": SEED, "cutoff": str(CUTOFF.date()),
       "iso_complete_regions": ISO_COMPLETE, "h_match_years": H_MATCH}


def status_shares(sub, base):
    if base == "cap":
        g = sub.groupby("q_status")["mw"].sum()
        tot = g.sum()
        return {k: round(float(v / tot), 4) for k, v in g.items()}, round(float(tot / 1000), 1)
    g = sub["q_status"].value_counts()
    tot = len(sub)
    return {k: round(float(v / tot), 4) for k, v in g.items()}, tot


# =============================================================== A. lifetime
coh = gen[(gen["q_year"] >= 2000) & (gen["q_year"] <= 2020)].copy()
cap_shares, gw = status_shares(coh, "cap")
cnt_shares, n = status_shares(coh, "count")
out["A_lifetime_2000_2020"] = {
    "n_requests": n, "gw_requested": gw,
    "capacity_shares": cap_shares, "count_shares": cnt_shares,
    "withdrawn_cap": cap_shares.get("withdrawn"),
    "withdrawn_count": cnt_shares.get("withdrawn"),
    "operational_cap": cap_shares.get("operational"),
    "note": "reproduces Queued Up 2026 headline (13/75/10 op/wd/active on capacity)",
}
print(f"A. 2000-2020 gen cohort n={n}, {gw} GW; "
      f"lifetime withdrawn cap={cap_shares.get('withdrawn')} "
      f"count={cnt_shares.get('withdrawn')}")


# =============================================================== B. all-request CIF
def build_events(sub, start_col):
    """Return (time_years, event_code, mw) arrays measured from start_col.
    event 1 = withdrawn (dated), 2 = operational (dated), 0 = censored/undated."""
    s = sub[sub[start_col].notna()].copy()
    t = np.full(len(s), np.nan)
    ev = np.zeros(len(s), int)
    st = s["q_status"].values
    q = s[start_col].values.astype("datetime64[D]")
    wdt = s["wd_date"].values.astype("datetime64[D]")
    ont = s["on_date"].values.astype("datetime64[D]")
    for i in range(len(s)):
        if st[i] == "withdrawn" and not np.isnat(wdt[i]):
            age = (wdt[i] - q[i]).astype(int) / 365.25
            if age >= 0:
                t[i], ev[i] = age, 1
                continue
        if st[i] == "operational" and not np.isnat(ont[i]):
            age = (ont[i] - q[i]).astype(int) / 365.25
            if age >= 0:
                t[i], ev[i] = age, 2
                continue
        # censored: active/suspended/undated-exit -> observed to CUTOFF
        t[i] = (np.datetime64(CUTOFF.date()) - q[i]).astype(int) / 365.25
        ev[i] = 0
    return t, ev, s["mw"].values


def cif_table(sub, start_col, horizons):
    t, ev, mw = build_events(sub, start_col)
    res = {}
    for h in horizons:
        a_aj, c_aj, N = aj_cif(t, ev, h)
        a_nv, ka = naive_share(t, ev, N, h, 1)
        c_nv, kc = naive_share(t, ev, N, h, 2)
        res[str(h)] = {"A_wd_aj": a_aj, "C_op_aj": c_aj,
                       "A_wd_naive": a_nv, "wd_k": ka, "N": N,
                       "A_wd_wilson": wilson(ka, N)}
    return res


allr = {}
for lab, sub in [("all_regions", coh),
                 ("iso_complete", coh[coh["region"].isin(ISO_COMPLETE)])]:
    allr[lab] = cif_table(sub, "q_date", HORIZONS)
out["B_allrequest_cif_from_request"] = allr
print("B. all-request US CIF from request, ISO-complete @3.1y: "
      f"{allr['iso_complete']['3.1']['A_wd_aj']} (AJ); "
      f"all-regions @3.1y: {allr['all_regions']['3.1']['A_wd_aj']}")

# capacity-basis all-request CIF at the match horizon (ISO-complete)
sub = coh[coh["region"].isin(ISO_COMPLETE)]
t, ev, mw = build_events(sub, "q_date")
cap_tot = np.nansum(mw)
wd_cap = np.nansum(mw[(ev == 1) & (t <= H_MATCH)])
out["B_allrequest_cap_iso_h3.1"] = {"A_wd_cap": round(float(wd_cap / cap_tot), 4),
                                    "gw": round(float(cap_tot / 1000), 1)}


# =============================================================== C. committed CIF
ia = coh[coh["ia_date"].notna()].copy()
com = {}
for lab, sub in [("all_regions", ia),
                 ("iso_complete", ia[ia["region"].isin(ISO_COMPLETE)])]:
    com[lab] = cif_table(sub, "ia_date", HORIZONS)
out["C_committed_cif_from_ia"] = com
# lifetime withdrawal among IA-signers
out["C_committed_lifetime"] = {
    "n": int(len(ia)),
    "withdrawn_count": round(float((ia["q_status"] == "withdrawn").mean()), 4),
    "median_q_to_ia_years": round(float(((ia["ia_date"] - ia["q_date"]).dt.days
                                         / 365.25).median()), 2),
}
# committed CIF by technology (from IA, at the match horizon)
tech_tab = {}
for tech in ["Solar", "Wind", "Battery", "Gas", "Solar+Battery"]:
    sub = ia[ia["type_clean"] == tech]
    if len(sub) >= 30:
        t, ev, _ = build_events(sub, "ia_date")
        a, c, N = aj_cif(t, ev, H_MATCH)
        _, ka = naive_share(t, ev, N, H_MATCH, 1)
        tech_tab[tech] = {"A_wd_aj": a, "N": N, "A_wd_wilson": wilson(ka, N)}
out["C_committed_by_tech_h3.1"] = tech_tab
print("C. committed US WD@3.1y from IA: all-regions "
      f"{com['all_regions']['3.1']['A_wd_aj']}, ISO-complete "
      f"{com['iso_complete']['3.1']['A_wd_aj']}; solar "
      f"{tech_tab.get('Solar', {}).get('A_wd_aj')}, wind "
      f"{tech_tab.get('Wind', {}).get('A_wd_aj')}")

# technology mix of the 2000-2020 committed cohort (for composition context)
out["C_committed_tech_mix"] = (ia["type_clean"].str.split("+").str[0]
                               .value_counts(normalize=True).round(3)
                               .head(8).to_dict())

# wd_date coverage by region (documents why the ISO subset is the clean anchor)
wd = gen[gen["q_status"] == "withdrawn"]
out["wd_date_coverage_by_region"] = (wd.assign(has=wd["wd_date"].notna())
                                     .groupby("region")["has"].mean().round(3)
                                     .to_dict())

# ---------------------------------------------------------------- persist panel
keep = ["q_id", "entity", "region", "q_status", "q_date", "wd_date", "on_date",
        "ia_date", "q_year", "type_clean", "project_type", "mw"]
us_panel = gen[keep].copy()
for c in ["q_id", "entity", "region", "q_status", "type_clean", "project_type"]:
    us_panel[c] = us_panel[c].astype(str)
us_panel.to_parquet(PROC / "us_events.parquet")
with open(RES / "us_panel.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print("written:", RES / "us_panel.json")
