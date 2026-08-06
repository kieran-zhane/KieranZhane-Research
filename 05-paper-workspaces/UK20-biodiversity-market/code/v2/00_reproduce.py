"""UK-20 v2, step 0: prove the v2 library reproduces the paper's estimator.

Runs lib_ladder.estimate at the paper's defaults on the real register and
compares against results/ladder.json.  If this does not match exactly, nothing
downstream is a test of the paper as it stands.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_ladder as L  # noqa: E402

full = L.load_real()
A = L.register_tables(full, modules=("areas",))
A, S, g_of = L.estimate(A)
res = A[A.m.notna()].copy()

ref = json.loads((L.RES / "ladder.json").read_text())
got = {
    "stageA_single_parcel_allocations": len(S),
    "stageA_parcels": int(S.parcel.nunique()),
    "stageA_parcels_with_g": len(g_of),
    "stageA2_extra_parcels": int(A.attrs["a2_added"]),
    "stageA_exact_reproduction_rate": round(float(S.covered.mean()), 4),
    "stageA_parcels_with_2plus_buyers": int((S.groupby("parcel").size() >= 2).sum()),
    "resolved_allocations": len(res),
    "resolved_area_units": round(float(res.area_units.sum()), 4),
    "unresolved_area_units": round(float(A.loc[A.m.isna(), "area_units"].sum()), 4),
    "resolved_ambiguous": int((res.m_status != "ok").sum()),
    "headline_H": round(L.H_of(res), 6),
    "headline_premium": round(L.P_of(res), 6),
    "informative_allocations": int(res.informative.sum()),
    "informative_H": round(L.H_of(res[res.informative]), 6),
}
bad = []
for k, v in got.items():
    if ref.get(k) != v:
        bad.append((k, ref.get(k), v))
print("v2 library vs results/ladder.json")
for k, v in got.items():
    mark = "OK " if ref.get(k) == v else "XX "
    print(f"  {mark}{k:38s} paper={ref.get(k)!r:>12} v2={v!r}")
print("\nunresolved reasons:", A.loc[A.m.isna(), "m_status"].value_counts().to_dict())
print("paper           :", ref["unresolved_reasons"])
if bad:
    print("\nMISMATCH:", bad)
    sys.exit(1)
print("\nEXACT REPRODUCTION CONFIRMED")
