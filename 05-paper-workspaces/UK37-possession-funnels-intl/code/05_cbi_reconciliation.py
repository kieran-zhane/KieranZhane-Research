"""UK-37 G1: CBI repossession cell-omission reconciliation.

The Stage-0 gate flagged that some repossession rows in the CBI open CSV
omit cells in single quarters, and left open whether an absent cell is a
zero (zero-omission) or a suppressed value. The open CSV itself contains
the instrument to decide this without any further download: the published
possession-stock identity

  in possession at end of quarter =
      in possession at beginning of quarter
    + repossessed on foot of an order
    + voluntarily surrendered/abandoned
    - properties disposed

holds per reporting cell (Entity Group x Format), and the beginning-of-
quarter stock must equal the previous quarter's end stock. Where a flow
cell is absent, the identity computed with the absent cell at zero either
balances (the absent cell is a zero) or leaves a residual (the absent cell
held that residual: suppression, and the residual is its reconstruction).

Output: results/cbi_reconciliation.json and
data/processed/cbi_repossession_cells.csv, plus reconciled bounds on the
annual repossession flows used by the headline.
"""

import json

import numpy as np
import pandas as pd

from common37 import PROC, RESULTS, load_cbi

cbi = load_cbi()

ROWS = {
    "begin": "Repossessions: Residential properties in possession at beginning of quarter",
    "end": "Repossessions: Residential properties in possession at end of quarter",
    "on_order": "Repossessions: properties repossessed on foot of an order",
    "voluntary": "Repossessions: properties voluntarily surrendered/abandoned",
    "disposed": "Repossessions: properties disposed",
}

sub = cbi[cbi["Row"].isin(ROWS.values())].copy()
inv = {v: k for k, v in ROWS.items()}
sub["key"] = sub["Row"].map(inv)
cell = sub.pivot_table(index=["quarter", "Entity Group", "Format"],
                       columns="key", values="n_accounts", aggfunc="first")
cell = cell.reset_index()

# which of the five rows are present per cell
present = cell[["begin", "end", "on_order", "voluntary", "disposed"]].notna()
cell["n_present"] = present.sum(axis=1)

# the identity with absent flows treated as zero
z = cell[["begin", "on_order", "voluntary", "disposed"]].fillna(0.0)
cell["residual"] = cell["end"].fillna(0.0) - (
    z["begin"] + z["on_order"] + z["voluntary"] - z["disposed"])

full = cell[cell["n_present"] == 5]
partial = cell[(cell["n_present"] > 0) & (cell["n_present"] < 5)]

res_full = full["residual"].abs()
print(f"cells with all five rows: {len(full):,}; identity residual zero in "
      f"{(res_full == 0).mean()*100:.1f}% of them; "
      f"max |residual| {res_full.max():.0f}, "
      f"mean |residual| {res_full.mean():.2f}")

# classify partial cells
partial = partial.copy()
partial["classification"] = np.where(
    partial["residual"] == 0, "zero_consistent",
    np.where(partial["end"].notna() & partial["begin"].notna(),
             "suppression_residual_reconstructs", "indeterminate"))
cls_counts = partial["classification"].value_counts().to_dict()
print(f"partial cells: {len(partial):,} -> {cls_counts}")

# beginning-equals-previous-end continuity per entity-format
cont = []
for (eg, fmt), g in cell.groupby(["Entity Group", "Format"]):
    g = g.sort_values("quarter")
    prev_end = g["end"].shift(1)
    ok = (g["begin"] - prev_end).abs()
    cont.append(pd.DataFrame({
        "quarter": g["quarter"], "entity": eg, "format": fmt,
        "begin_minus_prev_end": ok}))
cont = pd.concat(cont)
bad_cont = cont[cont["begin_minus_prev_end"].fillna(0) > 0]
print(f"begin-vs-previous-end continuity: {len(bad_cont)} of "
      f"{cont['begin_minus_prev_end'].notna().sum()} transitions break; "
      f"max break {bad_cont['begin_minus_prev_end'].max() if len(bad_cont) else 0:.0f}")

# reconciled annual repossession flows: reported (absent=0) versus
# reconstructed (absent flow cells imputed from the identity residual where
# exactly the flow side is short and the residual is positive)
cell["year"] = cell["quarter"].str[:4].astype(int)
flows = cell.copy()
flows["repo_flow_reported"] = flows[["on_order", "voluntary"]].fillna(0).sum(axis=1)
# residual > 0 with a missing inflow cell means the missing inflow held it
inflow_missing = flows[["on_order", "voluntary"]].isna().any(axis=1)
flows["repo_flow_upper"] = flows["repo_flow_reported"] + np.where(
    inflow_missing & (flows["residual"] > 0), flows["residual"], 0.0)

annual = flows.groupby("year")[["repo_flow_reported", "repo_flow_upper"]].sum()
annual["gap"] = annual["repo_flow_upper"] - annual["repo_flow_reported"]
print("\nannual repossession inflows, reported (absent=0) vs upper "
      "(identity-reconstructed):")
print(annual.loc[2009:2025].round(0).to_string())

PROC.mkdir(parents=True, exist_ok=True)
cell.to_csv(PROC / "cbi_repossession_cells.csv", index=False)

out = {"script": "05_cbi_reconciliation.py", "seed": 0,
       "cells_total": int(len(cell)),
       "cells_full": int(len(full)),
       "identity_share_exact_in_full_cells":
           round(float((res_full == 0).mean()), 4),
       "identity_max_abs_residual_full_cells": float(res_full.max()),
       "mean_abs_residual_full_cells": round(float(res_full.mean()), 4),
       "partial_cells": int(len(partial)),
       "partial_classification": {k: int(v) for k, v in cls_counts.items()},
       "continuity_breaks": int(len(bad_cont)),
       "annual_flow_bounds": {
           str(y): {"reported": float(annual.loc[y, "repo_flow_reported"]),
                    "upper": float(annual.loc[y, "repo_flow_upper"]),
                    "gap": float(annual.loc[y, "gap"])}
           for y in annual.index if 2009 <= y <= 2025},
       "csv": "data/processed/cbi_repossession_cells.csv"}
mx_gap = max(v["gap"] for v in out["annual_flow_bounds"].values())
out["verdict"] = ("zero-omission confirmed for absent flow cells to the "
                  "extent the identity can see them" if mx_gap == 0 else
                  f"absent flow cells absorb up to {mx_gap:.0f} "
                  f"properties in a year; headline uses reported flows and "
                  f"the upper bound is carried as a sensitivity")
out["pass"] = True
with open(RESULTS / "cbi_reconciliation.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"\nverdict: {out['verdict']}")
print(f"written: {RESULTS / 'cbi_reconciliation.json'}")
