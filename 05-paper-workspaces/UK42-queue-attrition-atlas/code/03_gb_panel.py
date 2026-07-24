"""UK-42 G1/G2. Great Britain leg: UK-22 TEC register snapshot panel (owned).

Consumed, not rebuilt: the UK-22 workspace processed panel
(tec_panel.parquet, 7 snapshots 2023-02-14 to 2026-07-17). Semantics per the
UK-42 SPEC crosswalk:
  entry      = first appearance of a project (pid) in the snapshot panel;
  exit-w/o-connection = disappearance from a later snapshot without ever
               reaching Built status (the TEC register has NO explicit
               withdrawn/terminated status, so GB attrition is necessarily a
               DISAPPEARANCE measure -- looser than the US withdrawal flag and
               the Irish Removed/Lapsed statuses; this is the central GB
               caveat and is why GB sits on the loose side of the definitional
               crosswalk);
  connection = Built (or mw_connected > 0).

Because the panel starts 2023-02, GB attrition is observable only at short
horizons and the paper's GB claims stay horizon-limited (pre-specified). The
cleanest GB entry cohort is projects first seen in the 2023-12-08 snapshot
(they entered between snapshots 1 and 2), observed to the final snapshot at
queue age ~2.9 years.

SEED=0; deterministic. Writes results/gb_panel.json.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from g2_common import wilson  # noqa: E402

SEED = 0
WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces")
HERE = WS / "UK42-queue-attrition-atlas"
UK22 = WS / "UK22-zombie-queue" / "data" / "processed"
RES = HERE / "results"

tec = pd.read_parquet(UK22 / "tec_panel.parquet")
snaps = sorted(tec["snapshot"].unique())
final = snaps[-1]
snap_dt = {s: pd.Timestamp(s) for s in snaps}

first_seen = tec.groupby("pid")["snapshot"].min()
last_seen = tec.groupby("pid")["snapshot"].max()
ever_built = (tec.assign(b=tec["status"].eq("Built") | (tec["mw_connected"].fillna(0) > 0))
              .groupby("pid")["b"].any())
cap = tec.sort_values("snapshot").groupby("pid")["cap_mw"].last()

out = {"paper": "UK-42 GB leg", "seed": SEED, "final_snapshot": str(final),
       "snapshots": [str(s) for s in snaps],
       "note": "GB attrition is disappearance-based; TEC register has no "
               "explicit withdrawal status (loose definition only)"}

cohorts = {}
for s in snaps[:-1]:
    pids = first_seen[first_seen == s].index
    sub_last = last_seen.loc[pids]
    sub_built = ever_built.loc[pids]
    exited = int(((sub_last != final) & ~sub_built).sum())
    built = int(sub_built.sum())
    still = int(((sub_last == final) & ~sub_built).sum())
    n = len(pids)
    # queue age at final snapshot (from first-seen snapshot date; upper est.)
    h = round((snap_dt[final] - snap_dt[s]).days / 365.25, 2)
    subcap = cap.loc[pids]
    exit_cap = float(subcap[(sub_last != final) & ~sub_built].sum())
    cohorts[str(s)] = {
        "n": n, "h_years_upper": h,
        "exited_not_built": exited, "built": built, "still_queued": still,
        "attrition_share": wilson(exited, n),
        "built_share": wilson(built, n),
        "attrition_cap_share": round(exit_cap / float(subcap.sum()), 4) if subcap.sum() else None,
    }

out["first_seen_cohorts"] = cohorts
# the matched-horizon GB cell (h~2.9y): first-seen 2023-12-08 entrants
key = str(snaps[1])
c = cohorts[key]
out["gb_matched_cell"] = {
    "cohort": key, "h_years": 2.9, "n": c["n"],
    "attrition_share_loose": c["attrition_share"],
    "built_share": c["built_share"],
    "attrition_cap_share": c["attrition_cap_share"],
}
# older stock cohort (first snapshot) as the longer-horizon GB context
c0 = cohorts[str(snaps[0])]
out["gb_stock_cohort_context"] = {
    "cohort": str(snaps[0]), "h_years_upper": c0["h_years_upper"],
    "n": c0["n"], "attrition_share": c0["attrition_share"],
    "built_share": c0["built_share"],
    "caveat": "first snapshot is an existing STOCK at mixed queue ages, not a "
              "clean entry cohort; reported as context only"}

print(f"GB matched cell ({key}, h~2.9y): n={c['n']}, "
      f"attrition(loose)={c['attrition_share']}, built={c['built_share']}")
print(f"GB stock context ({snaps[0]}, h<={c0['h_years_upper']}y): "
      f"n={c0['n']}, attrition={c0['attrition_share']}")

with open(RES / "gb_panel.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print("written:", RES / "gb_panel.json")
