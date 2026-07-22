"""UK-22 (E2) 02 - build the analysis panel.

Joins the TEC queue panel and the REPD planning panel to Companies House,
classifies balance-sheet substance, and builds every covariate the headline and
its two attacks need:

  * exact-normalised developer -> Companies House match (conservative; a lower
    bound on the achievable match rate) with an ambiguity audit;
  * substance tier from accounts_category (Tier A none / B minimal / C
    substantive / Z unmatched);
  * company age at the register snapshot date;
  * registered-office concentration for every developer, with the UK-1a
    registered-office concentration filter recorded so no address-based
    statistic is reported without it;
  * three group-affiliation signals used by attack 1 (co-located capitalised
    filer under the concentration filter; shared name stem with a capitalised
    filer; and a deliberately over-inclusive co-location signal with the
    concentration filter switched off);
  * insolvency / strike-off flags from company_status and the Gazette feed.

Outputs data/processed/queue_panel.parquet (project x snapshot with developer
attributes), data/processed/developers.parquet, data/processed/repd_matched.parquet
and results/panel.json. Deterministic, no network. SEED=0.
"""
from __future__ import annotations

import json
import os

import numpy as np
import pandas as pd

from common import (AS_AT, BIG_ACCOUNTS, CH_PARQUET, GAZETTE_PARQUET, PROC,
                    RESULTS, SEED, THIN, addr_key, jprint, norm_series,
                    substance_tier)

out: dict = {"paper": "UK-22 (E2) The Zombie Queue", "stage": "G1 panel",
             "seed": SEED, "as_at": str(AS_AT.date())}

# ===========================================================================
# Companies House reference tables
# ===========================================================================
jprint("02 PANEL - Companies House reference tables")
ch = pd.read_parquet(CH_PARQUET, columns=[
    "company_name", "company_number", "company_status", "company_category",
    "incorporation_date", "dissolution_date", "address_line1", "postcode",
    "accounts_category", "sic_code_1", "sic_text_1"])
ch["norm"] = norm_series(ch["company_name"])
ch = ch.dropna(subset=["norm"]).copy()
ch["addr_key"] = addr_key(ch)
ch["is_big_filer"] = (ch["accounts_category"].isin(BIG_ACCOUNTS) |
                      ch["company_category"].astype("string")
                        .str.contains("Public Limited", case=False, na=False))
ch["is_group_evidence"] = ch["accounts_category"].isin(
    {"GROUP", "AUDIT EXEMPTION SUBSIDIARY"})
print(f"  Companies House rows with a usable normalised name: {len(ch):,}")

# Registered-office concentration over the WHOLE register (the UK-1a artefact:
# a shared address is only informative when the address is not a mass
# registration hub, so the count is carried alongside every address signal).
addr_n = ch["addr_key"].value_counts()
addr_big = ch.groupby("addr_key")["is_big_filer"].sum()
addr_grp = ch.groupby("addr_key")["is_group_evidence"].sum()
print(f"  Distinct registered-office keys: {len(addr_n):,}; "
      f"largest holds {int(addr_n.iloc[0]):,} companies "
      f"({addr_n.index[0]})")
out["ch_rows"] = int(len(ch))
out["ch_addr_keys"] = int(len(addr_n))
out["ch_addr_max_companies"] = int(addr_n.iloc[0])
out["ch_addr_p50_companies"] = float(addr_n.median())

# Name stems for the group-by-name signal. Two stems are tried: the first token
# and the first two tokens. A stem only counts when its register-wide frequency
# sits in [2, 500]: a stem held by one company cannot evidence a group, and a
# stem held by hundreds (GREEN, NEW, THE, SOUTH) is a generic word rather than a
# corporate family. The window is deliberately wide, because for an adversarial
# attack an over-inclusive group detector errs in the safe direction.
STEM_MIN, STEM_MAX = 2, 500
_toks = ch["norm"].str.split(" ")
s1 = _toks.str[0]
ch["stem1"] = s1.where(s1.str.len() >= 3)
s2 = _toks.str[:2].str.join(" ")
ch["stem2"] = s2.where(s2.str.len() >= 8)
stem1_n = ch["stem1"].value_counts()
stem1_big = ch.groupby("stem1")["is_big_filer"].sum()
stem2_n = ch["stem2"].value_counts()
stem2_big = ch.groupby("stem2")["is_big_filer"].sum()

# One row per normalised name, preferring an Active company, then the earliest
# incorporation. Ambiguity (a name resolving to more than one company) is
# audited rather than silently dropped.
ch["_active"] = (ch["company_status"] == "Active").astype(int)
ch["_inc"] = pd.to_datetime(ch["incorporation_date"], format="%d/%m/%Y",
                            errors="coerce")
n_ambig = int((ch["norm"].value_counts() > 1).sum())
lookup = (ch.sort_values(["norm", "_active", "_inc"],
                         ascending=[True, False, True])
            .drop_duplicates("norm").set_index("norm"))
print(f"  Normalised names resolving to >1 company: {n_ambig:,} "
      f"({n_ambig / len(lookup) * 100:.3f} per cent of names)")
out["ch_ambiguous_names"] = n_ambig

# Gazette insolvency feed (partial sample on disk; recorded honestly).
gz = pd.read_parquet(GAZETTE_PARQUET, columns=["company_number", "event_type",
                                               "published_date"])
gz_numbers = set(gz["company_number"].dropna().astype(str))
out["gazette_feed_rows"] = int(len(gz))
out["gazette_feed_unique_companies"] = int(len(gz_numbers))
print(f"  Gazette event feed (PARTIAL sample on disk): {len(gz):,} rows, "
      f"{len(gz_numbers):,} companies")


def attach_ch(df: pd.DataFrame, name_col: str) -> pd.DataFrame:
    """Attach Companies House attributes on the exact-normalised name."""
    d = df.copy()
    d["norm"] = norm_series(d[name_col])
    cols = ["company_number", "company_name", "company_status",
            "company_category", "accounts_category", "addr_key", "stem1",
            "stem2", "sic_code_1", "sic_text_1", "_inc"]
    d = d.merge(lookup[cols], left_on="norm", right_index=True, how="left")
    d = d.rename(columns={"_inc": "incorporation_date"})
    d["matched"] = d["company_number"].notna()
    d["tier"] = substance_tier(d["accounts_category"])
    d["thin"] = d["accounts_category"].isin(THIN)
    d["age_yrs"] = (AS_AT - d["incorporation_date"]).dt.days / 365.25
    d["n_at_addr"] = d["addr_key"].map(addr_n).astype("Float64")
    d["big_at_addr"] = d["addr_key"].map(addr_big).astype("Float64")
    d["group_at_addr"] = d["addr_key"].map(addr_grp).astype("Float64")
    d["n_at_stem1"] = d["stem1"].map(stem1_n).astype("Float64")
    d["big_at_stem1"] = d["stem1"].map(stem1_big).astype("Float64")
    d["n_at_stem2"] = d["stem2"].map(stem2_n).astype("Float64")
    d["big_at_stem2"] = d["stem2"].map(stem2_big).astype("Float64")
    # the developer itself counts once in each of the above; net it out
    self_big = d["accounts_category"].isin(BIG_ACCOUNTS).astype(int)
    d["big_at_stem1_ex_self"] = d["big_at_stem1"].fillna(0) - self_big
    d["big_at_stem2_ex_self"] = d["big_at_stem2"].fillna(0) - self_big
    d["insolvent_status"] = (d["company_status"].astype("string")
        .str.contains("Liquidation|Administration|Receiver|Voluntary Arrangement|"
                      "Strike off|Insolvency", case=False, regex=True, na=False))
    d["dissolved_status"] = d["company_status"].astype("string").eq("Dissolved")
    d["in_gazette"] = d["company_number"].astype("string").isin(gz_numbers)
    return d


# ===========================================================================
# TEC queue panel
# ===========================================================================
jprint("02 PANEL - TEC queue panel joined to Companies House")
tec = pd.read_parquet(os.path.join(PROC, "tec_panel.parquet"))
tec = attach_ch(tec, "customer")

cur = tec[tec.snapshot == "2026-07-17"].copy()
print(f"  Current register: {len(cur):,} projects, "
      f"{cur.cap_mw.sum() / 1000:.2f} GW, "
      f"{cur['norm'].nunique():,} distinct developer names")
print(f"  Matched to Companies House: {int(cur.matched.sum()):,} projects "
      f"({cur.matched.mean() * 100:.1f} per cent), "
      f"{cur.loc[cur.matched, 'cap_mw'].sum() / 1000:.2f} GW "
      f"({cur.loc[cur.matched, 'cap_mw'].sum() / cur.cap_mw.sum() * 100:.1f} "
      f"per cent of capacity)")
uniq_dev = cur.drop_duplicates("norm")
print(f"  Unique-developer match rate: "
      f"{uniq_dev.matched.mean() * 100:.1f} per cent "
      f"({int(uniq_dev.matched.sum())}/{len(uniq_dev)})")

out["tec_current"] = {
    "projects": int(len(cur)),
    "capacity_gw": round(float(cur.cap_mw.sum()) / 1000, 5),
    "distinct_developers": int(cur["norm"].nunique()),
    "matched_projects": int(cur.matched.sum()),
    "matched_project_rate": round(float(cur.matched.mean()), 4),
    "matched_capacity_gw": round(float(cur.loc[cur.matched, "cap_mw"].sum()) / 1000, 5),
    "matched_capacity_rate": round(float(cur.loc[cur.matched, "cap_mw"].sum() /
                                         cur.cap_mw.sum()), 4),
    "unique_developer_match_rate": round(float(uniq_dev.matched.mean()), 4),
    "unique_developers_matched": int(uniq_dev.matched.sum()),
}

# --- Group-affiliation signals used by attack 1 --------------------------
# ADDR_FILTER is the UK-1a registered-office concentration filter: an address
# shared by more than this many companies is a mass-registration hub and its
# co-tenancy carries no information about ownership.
ADDR_FILTER = 50


def add_group_signals(df: pd.DataFrame) -> None:
    self_big = df["accounts_category"].isin(BIG_ACCOUNTS).astype(int)
    big_ex_self = df["big_at_addr"].fillna(0) - self_big
    grp_ev = df["group_at_addr"].fillna(0)
    small_addr = df["n_at_addr"].fillna(1e9) <= ADDR_FILTER
    df["grp_addr"] = small_addr & ((big_ex_self >= 1) | (grp_ev >= 1))
    df["grp_addr_open"] = (big_ex_self >= 1) | (grp_ev >= 1)  # filter OFF
    in_win1 = (df["n_at_stem1"].fillna(0).between(STEM_MIN, STEM_MAX))
    in_win2 = (df["n_at_stem2"].fillna(0).between(STEM_MIN, STEM_MAX))
    df["grp_stem"] = ((in_win1 & (df["big_at_stem1_ex_self"] >= 1)) |
                      (in_win2 & (df["big_at_stem2_ex_self"] >= 1)))
    df["grp_any"] = df["grp_addr"] | df["grp_stem"]
    df["grp_any_open"] = df["grp_addr_open"] | df["grp_stem"]


add_group_signals(tec)

cur = tec[tec.snapshot == "2026-07-17"].copy()
thin_cur = cur[cur.thin]
print(f"  Thin (Tier A+B) projects in current register: {len(thin_cur)} "
      f"({thin_cur.cap_mw.sum() / 1000:.2f} GW)")
print(f"    of which group-affiliated (address, filter<= {ADDR_FILTER}): "
      f"{int(thin_cur.grp_addr.sum())} ({thin_cur.loc[thin_cur.grp_addr, 'cap_mw'].sum() / 1000:.2f} GW)")
print(f"    of which group-affiliated (name stem):            "
      f"{int(thin_cur.grp_stem.sum())} ({thin_cur.loc[thin_cur.grp_stem, 'cap_mw'].sum() / 1000:.2f} GW)")
print(f"    union of the two:                                 "
      f"{int(thin_cur.grp_any.sum())} ({thin_cur.loc[thin_cur.grp_any, 'cap_mw'].sum() / 1000:.2f} GW)")
print(f"    over-inclusive union (no concentration filter):   "
      f"{int(thin_cur.grp_any_open.sum())} ({thin_cur.loc[thin_cur.grp_any_open, 'cap_mw'].sum() / 1000:.2f} GW)")
out["addr_concentration_filter"] = ADDR_FILTER
out["group_signals_thin_current"] = {
    "thin_projects": int(len(thin_cur)),
    "thin_capacity_gw": round(float(thin_cur.cap_mw.sum()) / 1000, 5),
    "grp_addr_projects": int(thin_cur.grp_addr.sum()),
    "grp_addr_gw": round(float(thin_cur.loc[thin_cur.grp_addr, "cap_mw"].sum()) / 1000, 5),
    "grp_stem_projects": int(thin_cur.grp_stem.sum()),
    "grp_stem_gw": round(float(thin_cur.loc[thin_cur.grp_stem, "cap_mw"].sum()) / 1000, 5),
    "grp_any_projects": int(thin_cur.grp_any.sum()),
    "grp_any_gw": round(float(thin_cur.loc[thin_cur.grp_any, "cap_mw"].sum()) / 1000, 5),
    "grp_any_open_projects": int(thin_cur.grp_any_open.sum()),
    "grp_any_open_gw": round(float(thin_cur.loc[thin_cur.grp_any_open, "cap_mw"].sum()) / 1000, 5),
}

# --- Match-quality audit: SIC plausibility -------------------------------
ENERGY_SIC = {"35110", "35120", "35130", "35140", "35210", "35220", "35230",
              "42220", "27900", "71122", "70100", "70229", "64205", "64209",
              "68209", "82990", "43210"}
cur_m = cur[cur.matched]
sic_energy = cur_m["sic_code_1"].astype("string").str.slice(0, 5).isin(ENERGY_SIC)
print(f"  Matched developers whose primary SIC is an energy / holding / "
      f"construction code: {sic_energy.mean() * 100:.1f} per cent")
out["matched_sic_plausible_rate"] = round(float(sic_energy.mean()), 4)
sic_top = (cur_m["sic_text_1"].astype("string").value_counts().head(8))
out["matched_sic_top"] = {str(k): int(v) for k, v in sic_top.items()}

tec.to_parquet(os.path.join(PROC, "queue_panel.parquet"), index=False)

devs = (cur.sort_values("cap_mw", ascending=False)
          .groupby("norm", as_index=False)
          .agg(customer=("customer", "first"),
               company_number=("company_number", "first"),
               company_status=("company_status", "first"),
               accounts_category=("accounts_category", "first"),
               tier=("tier", "first"), thin=("thin", "first"),
               age_yrs=("age_yrs", "first"),
               n_at_addr=("n_at_addr", "first"),
               grp_addr=("grp_addr", "first"), grp_stem=("grp_stem", "first"),
               grp_any=("grp_any", "first"),
               grp_any_open=("grp_any_open", "first"),
               insolvent_status=("insolvent_status", "first"),
               dissolved_status=("dissolved_status", "first"),
               in_gazette=("in_gazette", "first"),
               n_projects=("pid", "size"), cap_mw=("cap_mw", "sum")))
devs.to_parquet(os.path.join(PROC, "developers.parquet"), index=False)
print(f"  Developer table: {len(devs):,} entities holding "
      f"{devs.cap_mw.sum() / 1000:.2f} GW")

# ===========================================================================
# REPD planning panel (independent second register)
# ===========================================================================
jprint("02 PANEL - REPD planning panel joined to Companies House")
repd = pd.read_parquet(os.path.join(PROC, "repd_panel.parquet"))
rl = repd[repd.vintage == "2026-Q1"].copy()
rl = attach_ch(rl, "operator")
print(f"  REPD 2026-Q1: {len(rl):,} projects, "
      f"{rl.capacity_mw.sum(skipna=True) / 1000:.2f} GW, "
      f"{rl['norm'].nunique():,} distinct operators")
print(f"  Matched to Companies House: {rl.matched.mean() * 100:.1f} per cent of "
      f"projects, {rl.loc[rl.matched, 'capacity_mw'].sum(skipna=True) / rl.capacity_mw.sum(skipna=True) * 100:.1f} "
      f"per cent of capacity")
out["repd_latest"] = {
    "projects": int(len(rl)),
    "capacity_gw": round(float(rl.capacity_mw.sum(skipna=True)) / 1000, 5),
    "distinct_operators": int(rl["norm"].nunique()),
    "matched_project_rate": round(float(rl.matched.mean()), 4),
    "matched_capacity_rate": round(float(
        rl.loc[rl.matched, "capacity_mw"].sum(skipna=True) /
        rl.capacity_mw.sum(skipna=True)), 4),
}
rl.to_parquet(os.path.join(PROC, "repd_matched.parquet"), index=False)

with open(os.path.join(RESULTS, "panel.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nWrote {os.path.join(RESULTS, 'panel.json')}")
print(f"Wrote {os.path.join(PROC, 'queue_panel.parquet')}")
print(f"Wrote {os.path.join(PROC, 'developers.parquet')}")
print(f"Wrote {os.path.join(PROC, 'repd_matched.parquet')}")
