"""UK-22 (E2) 01 - ingest and clean the real downloaded registers.

Reads every TEC snapshot and every REPD vintage on disk, reconciles the known
schema drift, collapses TEC to one row per project per snapshot, and writes
processed parquets. All counts printed and written to results/ingest.json.

Schema reconciliations applied (each documented at Stage 0):
  TEC  - Project ID is a Salesforce record id, 15-char in the 2023 snapshots and
         18-char (15 + checksum) from 2024 on; truncated to 15 characters.
       - the project-number column is absent in 2023-02, "Project No" in
         2023-12/2024-06 and "Project Number" from 2024-10.
       - "Gate" exists only in the current register (introduced Nov 2025).
  REPD - the header "Planning Permission  Granted" carries a double space in the
         2025/2026 vintages and a single space in Sep 2021; whitespace normalised.
       - the Sep-2021 identifier column is "Ref", later "Ref ID".
       - latin-1 encoding (non-breaking spaces in the source).

Deterministic, no network. SEED=0.
"""
from __future__ import annotations

import hashlib
import json
import os
import re

import pandas as pd

from common import (AS_AT, PROC, RAW, REPD_VINTAGES, RESULTS, SEED,
                    TEC_SNAPSHOTS, jprint, parse_uk_date)

out: dict = {"paper": "UK-22 (E2) The Zombie Queue", "stage": "G1 ingest",
             "seed": SEED, "as_at": str(AS_AT.date()), "tec": [], "repd": []}


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ===========================================================================
# TEC Register
# ===========================================================================
jprint("01 INGEST - TEC Register snapshots (NESO)")
tec_rows = []
for snap, fname in TEC_SNAPSHOTS:
    path = os.path.join(RAW, fname)
    df = pd.read_csv(path, low_memory=False)
    df.columns = [c.replace("﻿", "").strip() for c in df.columns]
    n_raw = len(df)
    df["pid"] = df["Project ID"].astype(str).str.slice(0, 15)
    if "Project Number" in df.columns:
        pno = "Project Number"
    elif "Project No" in df.columns:
        pno = "Project No"
    else:
        pno = None
    df["proj_no"] = df[pno] if pno else pd.NA
    df["gate"] = df["Gate"] if "Gate" in df.columns else pd.NA
    # One row per project: capacity is the maximum of the cumulative-total
    # column, i.e. the full transmission entry capacity the project holds once
    # every staged increment has taken effect. Project status is taken from the
    # last-effective row (the project's furthest-advanced stage).
    df = df.sort_values(["pid", "MW Effective From"], na_position="first")
    g = df.groupby("pid", as_index=False).agg(
        cap_mw=("Cumulative Total Capacity (MW)", "max"),
        mw_connected=("MW Connected", "max"),
        mw_increase=("MW Increase / Decrease", "sum"),
        customer=("Customer Name", "first"),
        project_name=("Project Name", "first"),
        connection_site=("Connection Site", "first"),
        plant_type=("Plant Type", "first"),
        agreement=("Agreement Type", "first"),
        host_to=("HOST TO", "first"),
        status=("Project Status", "last"),
        proj_no=("proj_no", "first"),
        gate=("gate", "max"),
        n_rows=("pid", "size"),
    )
    # Two projects in the 2026-07-17 register carry a blank cumulative-total
    # cell (Care Erskine BEGA, Danks Way BESS). Documented fallback: use the
    # larger of MW Connected and summed MW Increase/Decrease for those rows.
    g["cap_fallback"] = g["cap_mw"].isna()
    n_fallback = int(g["cap_fallback"].sum())
    fb = g[["mw_connected", "mw_increase"]].max(axis=1)
    g["cap_mw"] = g["cap_mw"].fillna(fb).fillna(0.0)
    g["snapshot"] = snap
    tec_rows.append(g)
    rec = {"snapshot": snap, "file": fname, "bytes": os.path.getsize(path),
           "sha256": sha256(path), "raw_rows": int(n_raw),
           "projects": int(len(g)), "capacity_gw": round(float(g.cap_mw.sum()) / 1000, 5),
           "has_gate": bool("Gate" in pd.read_csv(path, nrows=0).columns),
           "project_number_col": pno,
           "capacity_fallback_projects": n_fallback}
    out["tec"].append(rec)
    print(f"  {snap}: raw_rows={n_raw:5d}  projects={len(g):5d}  "
          f"capacity={rec['capacity_gw']:8.2f} GW  proj_no_col={pno}  "
          f"cap_fallback={n_fallback}")

tec = pd.concat(tec_rows, ignore_index=True)
tec["cap_mw"] = tec["cap_mw"].astype(float)
tec.to_parquet(os.path.join(PROC, "tec_panel.parquet"), index=False)
print(f"  TEC panel rows (project x snapshot) = {len(tec)}  "
      f"unique projects ever = {tec.pid.nunique()}")
out["tec_panel_rows"] = int(len(tec))
out["tec_unique_projects_ever"] = int(tec.pid.nunique())

# Sanity: capacity should be non-negative and finite
assert tec["cap_mw"].notna().all() and (tec["cap_mw"] >= 0).all()

# ===========================================================================
# REPD
# ===========================================================================
jprint("01 INGEST - REPD vintages (DESNZ)")
DATE_COLS = ["Planning Application Submitted", "Planning Application Withdrawn",
             "Planning Permission Refused", "Appeal Lodged", "Appeal Withdrawn",
             "Appeal Refused", "Appeal Granted", "Planning Permission Granted",
             "Planning Permission Expired", "Under Construction", "Operational"]
KEEP = ["ref_id", "vintage", "operator", "site_name", "technology", "capacity_mw",
        "status", "country", "region", "planning_authority"] + \
       [f"d_{re.sub(r'[^a-z]+', '_', c.lower()).strip('_')}" for c in DATE_COLS]

repd_frames = []
for vintage, fname in REPD_VINTAGES:
    path = os.path.join(RAW, fname)
    df = pd.read_csv(path, encoding="latin-1", low_memory=False)
    df = df.rename(columns={c: re.sub(r"\s+", " ", c).strip() for c in df.columns})
    idc = "Ref ID" if "Ref ID" in df.columns else "Ref"
    o = pd.DataFrame({
        "ref_id": df[idc].astype(str),
        "vintage": vintage,
        "operator": df.get("Operator (or Applicant)"),
        "site_name": df.get("Site Name"),
        "technology": df.get("Technology Type"),
        "capacity_mw": pd.to_numeric(df.get("Installed Capacity (MWelec)"),
                                     errors="coerce"),
        "status": df.get("Development Status (short)"),
        "country": df.get("Country").astype("string").str.strip()
                   if "Country" in df.columns else pd.NA,
        "region": df.get("Region"),
        "planning_authority": df.get("Planning Authority"),
    })
    for c in DATE_COLS:
        key = "d_" + re.sub(r"[^a-z]+", "_", c.lower()).strip("_")
        o[key] = parse_uk_date(df[c]) if c in df.columns else pd.NaT
    repd_frames.append(o[KEEP])
    rec = {"vintage": vintage, "file": fname, "bytes": os.path.getsize(path),
           "sha256": sha256(path), "rows": int(len(df)),
           "id_col": idc,
           "date_cols_present": int(sum(c in df.columns for c in DATE_COLS)),
           "date_cols_tested": len(DATE_COLS),
           "capacity_mw_sum": round(float(o.capacity_mw.sum(skipna=True)), 2)}
    out["repd"].append(rec)
    print(f"  {vintage}: rows={len(df):6d}  id_col={idc:6s}  "
          f"date_cols={rec['date_cols_present']}/{len(DATE_COLS)}  "
          f"capacity={rec['capacity_mw_sum']/1000:8.2f} GW")

repd = pd.concat(repd_frames, ignore_index=True)
repd.to_parquet(os.path.join(PROC, "repd_panel.parquet"), index=False)
print(f"  REPD stacked rows = {len(repd)} across {repd.vintage.nunique()} vintages")
out["repd_stacked_rows"] = int(len(repd))

latest = repd[repd.vintage == "2026-Q1"]
sc = latest["status"].value_counts(dropna=False)
out["repd_latest_status_counts"] = {str(k): int(v) for k, v in sc.items()}
print("  Latest vintage status counts:",
      {str(k): int(v) for k, v in sc.head(6).items()}, "...")

with open(os.path.join(RESULTS, "ingest.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nWrote {os.path.join(RESULTS, 'ingest.json')}")
print(f"Wrote {os.path.join(PROC, 'tec_panel.parquet')}")
print(f"Wrote {os.path.join(PROC, 'repd_panel.parquet')}")
