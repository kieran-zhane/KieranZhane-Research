#!/usr/bin/env python3
"""02_clean.py — build the processed analysis tables from the raw downloads.

Inputs  (data/raw/):  ofgem_*.csv, supplier_failures.csv, supplier_census_named.csv
Outputs (data/processed/):
  wholesale_monthly.csv   month; elec GBP/MWh; gas p/therm; gas GBP/MWh; spike flags
  cap_periods.csv         price-cap period start/end; total cap; wholesale allowance (GBP/yr, typical dual fuel, Direct Debit)
  monthly_panel.csv       month-level joined panel: wholesale, cap, squeeze, failures
  census_quarterly.csv    quarter; active suppliers; entries; exits; domestic failures
  cox_panel.csv           supplier-month start/stop rows for the time-varying Cox model
  km_spells.csv           one row per named supplier spell (durations on the age timescale)

Unit conventions:
  gas day-ahead is published in p/therm; converted to GBP/MWh with 1 therm = 29.3071 kWh
  cap 'wholesale allowance' and 'total' are GBP/year for a typical dual-fuel DD customer
  market wholesale cost proxy = ELEC_TDCV MWh elec + GAS_TDCV MWh gas per year, on the
  CURRENT-TDCV basis (2.7 / 11.5 MWh) — this matches the Ofgem data-portal cap series,
  which restates every cap period at current TDCVs (audit correction C2; see the constant
  definition below for the verification against published cap levels).

Rev 3 (post-red-team) additions:
  - momentum_gap_gbp: market wholesale cost minus its strictly-backward trailing average
    (6- and 12-month windows) — a CAP-FREE price-momentum analogue of the squeeze, defined
    over the whole 2016-2025 sample, for the momentum horse race (referees 1 and 3).
  - census_quarterly gains market_wholesale_cost_gbp / cap_wholesale_gbp (for the
    cost-vs-allowance reparameterisation and the margin-restriction test) and
    entrant_pool (an exact function of the exposure count; see the note below).
"""
import pathlib
import re

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
PROC.mkdir(parents=True, exist_ok=True)

THERM_MWH = 29.3071 / 1000.0          # MWh per therm
# Typical Domestic Consumption Values, MWh/year. The Ofgem data-portal cap
# series restates ALL cap periods at the CURRENT TDCVs (2,700 kWh electricity,
# 11,500 kWh gas) — verified in the 2026-07 audit against published cap levels
# (e.g. Apr-2019 published GBP 1,254 at then-TDCVs vs portal GBP 1,159 restated).
# The market-cost side of the squeeze must therefore use the same basis.
ELEC_TDCV, GAS_TDCV = 2.7, 11.5       # MWh/year, current TDCV basis (matches portal cap series)

# ---------------------------------------------------------------- wholesale
elec = pd.read_csv(RAW / "ofgem_elec_day_ahead_monthly.csv")
elec.columns = ["date", "elec_gbp_mwh"]
elec["month"] = pd.to_datetime(elec["date"], format="%m/%d/%Y").dt.to_period("M")
gas = pd.read_csv(RAW / "ofgem_gas_day_ahead_monthly.csv")
gas.columns = ["date", "gas_p_therm"]
gas["month"] = pd.to_datetime(gas["date"], format="%m/%d/%Y").dt.to_period("M")

w = pd.merge(elec[["month", "elec_gbp_mwh"]], gas[["month", "gas_p_therm"]],
             on="month", how="outer").sort_values("month").reset_index(drop=True)
w["gas_gbp_mwh"] = w["gas_p_therm"] / 100.0 / THERM_MWH  # p/therm -> GBP/therm -> GBP/MWh

# spike definition: price relative to trailing 24-month median (min 12 obs)
for c in ["elec_gbp_mwh", "gas_gbp_mwh"]:
    w[c + "_rel24"] = w[c] / w[c].rolling(24, min_periods=12).median().shift(1)
w["spike_month"] = (w["gas_gbp_mwh_rel24"] > 2.0) | (w["elec_gbp_mwh_rel24"] > 2.0)

# pre-crisis z-scores (2015-2020 baseline, the pre-cap-crisis regime)
base = w[(w["month"] >= "2015-01") & (w["month"] <= "2020-12")]
for c in ["elec_gbp_mwh", "gas_gbp_mwh"]:
    mu, sd = base[c].mean(), base[c].std(ddof=1)
    w[c + "_z1520"] = (w[c] - mu) / sd
w.to_csv(PROC / "wholesale_monthly.csv", index=False)

# ---------------------------------------------------------------- cap periods
cap_raw = pd.read_csv(RAW / "ofgem_cap_costs_direct_debit.csv")
cap_raw = cap_raw.rename(columns={cap_raw.columns[0]: "label"})

MONTHS = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6, "june": 6,
          "jul": 7, "july": 7, "aug": 8, "sep": 9, "sept": 9, "oct": 10,
          "nov": 11, "dec": 12}


def parse_period(label: str):
    """Return (start, end) Periods for an Ofgem cap-period label."""
    s = label.strip().lower()
    m = re.match(r"(\d{4})/(\d{2})\s*winter", s)
    if m:  # '2018/19 winter' = Jan-Mar 2019 (first period); later winters = Oct-Mar
        y1, y2 = int(m.group(1)), int("20" + m.group(2))
        if y1 == 2018:
            return pd.Period(f"{y2}-01", "M"), pd.Period(f"{y2}-03", "M")
        return pd.Period(f"{y1}-10", "M"), pd.Period(f"{y2}-03", "M")
    m = re.match(r"(\d{4})\s*summer", s)
    if m:  # Apr-Sep
        y = int(m.group(1))
        return pd.Period(f"{y}-04", "M"), pd.Period(f"{y}-09", "M")
    m = re.match(r"([a-z]+)\s*-\s*([a-z]+)\s*(\d{2,4})", s)
    if m:  # quarterly labels e.g. 'Oct - Dec 22', 'Apr-June 2023'
        m1, m2, y = MONTHS[m.group(1)], MONTHS[m.group(2)], int(m.group(3))
        y = y + 2000 if y < 100 else y
        y1 = y if m1 <= m2 else y - 1  # not expected, safety
        return pd.Period(f"{y1}-{m1:02d}", "M"), pd.Period(f"{y}-{m2:02d}", "M")
    raise ValueError(f"cannot parse cap period label: {label!r}")


rows = []
for _, r in cap_raw.iterrows():
    start, end = parse_period(r["label"])
    rows.append({"label": r["label"], "start": start, "end": end,
                 "cap_total_gbp": r["Total"], "cap_wholesale_gbp": r["Wholesale costs"]})
cap = pd.DataFrame(rows)
assert (cap["start"].iloc[1:].values > cap["start"].iloc[:-1].values).all(), "cap periods out of order"
cap.to_csv(PROC / "cap_periods.csv", index=False)

# expand to monthly
cap_m = []
for _, r in cap.iterrows():
    for p in pd.period_range(r["start"], r["end"], freq="M"):
        cap_m.append({"month": p, "cap_total_gbp": r["cap_total_gbp"],
                      "cap_wholesale_gbp": r["cap_wholesale_gbp"], "cap_label": r["label"]})
cap_m = pd.DataFrame(cap_m)

# ---------------------------------------------------------------- failures
ev = pd.read_csv(RAW / "supplier_failures.csv", parse_dates=["failure_date"])
ev_dom = ev[ev["domestic_supplier"]].copy()
ev_dom["month"] = ev_dom["failure_date"].dt.to_period("M")
fail_m = (ev_dom.groupby("month")
          .agg(n_failures=("supplier", "count"),
               customers=("customers_domestic_approx", "sum"))
          .reset_index())

# ---------------------------------------------------------------- monthly panel
panel = w[["month", "elec_gbp_mwh", "gas_p_therm", "gas_gbp_mwh",
           "elec_gbp_mwh_rel24", "gas_gbp_mwh_rel24", "spike_month",
           "elec_gbp_mwh_z1520", "gas_gbp_mwh_z1520"]].copy()
panel = panel.merge(cap_m, on="month", how="left")
panel["cap_in_force"] = panel["cap_total_gbp"].notna()
panel["market_wholesale_cost_gbp"] = (panel["elec_gbp_mwh"] * ELEC_TDCV
                                      + panel["gas_gbp_mwh"] * GAS_TDCV)
panel["cap_squeeze_gbp"] = panel["cap_wholesale_gbp"] - panel["market_wholesale_cost_gbp"]
panel = panel.merge(fail_m, on="month", how="left")
panel["n_failures"] = panel["n_failures"].fillna(0).astype(int)

# --- Rev 3: cap-free price-momentum analogue of the squeeze (referees 1 & 3).
# The cap allowance is itself ~a lagged moving average of past wholesale prices, so
# the squeeze is approximately (current cost - trailing average cost). Replacing the
# regulatory allowance with a MECHANICAL strictly-backward trailing average of the same
# market cost gives a covariate on the identical GBP/yr basis that exists for the whole
# 2016-2025 sample (including the pre-cap years, where the squeeze is 0 by construction).
# Sign convention matches squeeze_500: positive = current cost ABOVE the backward average
# = margin under pressure.
panel = panel.sort_values("month").reset_index(drop=True)
for win in (6, 12):
    trail = panel["market_wholesale_cost_gbp"].shift(1).rolling(win, min_periods=win).mean()
    panel[f"trail{win}_cost_gbp"] = trail
    panel[f"momentum_gap{win}_gbp"] = panel["market_wholesale_cost_gbp"] - trail
panel.to_csv(PROC / "monthly_panel.csv", index=False)

# ---------------------------------------------------------------- census quarterly
act = pd.read_csv(RAW / "ofgem_active_domestic_suppliers.csv")
act.columns = ["label", "gas_only", "elec_only", "dual", "total"]
act["month"] = pd.to_datetime(act["label"], format="%b-%y")
act["quarter"] = act["month"].dt.to_period("Q")
act_q = act[act["month"] >= "2014-06-01"][["quarter", "total"]].rename(columns={"total": "active_suppliers"})
act_q = act_q.sort_values("quarter").reset_index(drop=True)
# CONVENTION (disclosed after audit): the portal snapshot labelled e.g. Dec-21
# is the END-of-quarter survivor count for 2021Q4 (taken after that quarter's
# failures). 'active_suppliers' keeps that convention (as first published);
# 'active_suppliers_soq' is the START-of-quarter count (= previous quarter's
# end snapshot), the look-ahead-free exposure used in the sensitivity analyses.
act_q["active_suppliers_soq"] = act_q["active_suppliers"].shift(1)

ee = pd.read_csv(RAW / "ofgem_supplier_entries_exits.csv")
ee.columns = ["label", "entries", "exits", "continuing"]
ee["quarter"] = pd.PeriodIndex(ee["label"].str.replace(" ", ""), freq="Q")

ev_dom["quarter"] = ev_dom["failure_date"].dt.to_period("Q")
fail_q = ev_dom.groupby("quarter").size().rename("failures_domestic").reset_index()

# spark spread (central efficiency), quarterly mean, GBP/MWh — the generation
# margin, used as a robustness covariate alongside the retail margin
spk = pd.read_csv(RAW / "ofgem_spark_dark_spreads.csv")
spk = spk.rename(columns={spk.columns[0]: "date",
                          "Spark (central efficiency)": "spark_central"})
spk["month"] = pd.to_datetime(spk["date"], format="%d/%m/%Y").dt.to_period("M")
spk["quarter"] = spk["month"].dt.asfreq("Q")
spk_q = spk.groupby("quarter")["spark_central"].mean().rename("spark_central_gbp_mwh").reset_index()

cq = act_q.merge(ee[["quarter", "entries", "exits", "continuing"]], on="quarter", how="outer")
cq = cq.merge(spk_q, on="quarter", how="left")
cq = cq.merge(fail_q, on="quarter", how="left")
cq["failures_domestic"] = cq["failures_domestic"].fillna(0).astype(int)
cq = cq.sort_values("quarter").reset_index(drop=True)

# quarterly covariates
pq = panel.copy()
pq["quarter"] = pq["month"].dt.asfreq("Q")
agg = pq.groupby("quarter").agg(gas_gbp_mwh=("gas_gbp_mwh", "mean"),
                                elec_gbp_mwh=("elec_gbp_mwh", "mean"),
                                cap_squeeze_gbp=("cap_squeeze_gbp", "mean"),
                                cap_in_force=("cap_in_force", "max"),
                                spike_any=("spike_month", "max"),
                                # Rev 3: components of the squeeze identity, kept separately
                                # so the margin restriction (beta_cost = -beta_allowance) is testable
                                market_wholesale_cost_gbp=("market_wholesale_cost_gbp", "mean"),
                                cap_wholesale_gbp=("cap_wholesale_gbp", "mean"),
                                # Rev 3: cap-free momentum analogues for the horse race
                                momentum_gap6_gbp=("momentum_gap6_gbp", "mean"),
                                momentum_gap12_gbp=("momentum_gap12_gbp", "mean")).reset_index()
cq = cq.merge(agg, on="quarter", how="left")

# --- Rev 3: entrant-pool covariate (referee 1 MAJOR 2). NOTE: this equals
# max(0, active_suppliers - 40) exactly on every row, so as a share it is
# max(0, 1 - 40/N) -- a deterministic function of the exposure count N that
# already enters the models as the offset log N. It carries NO cohort content.
# The portal's entries/exits series does not name the firms, so we cannot know which
# exits were entrants. PROXY: cumulative net entries since 2016Q1 (entries are positive,
# exits negative in the portal series), floored at 0 = the stock of post-2015 net
# entrants still active. Charged against the *start-of-quarter* stock so it is
# look-ahead-free. This is an approximation and is labelled as such in RESULTS.
cq["net_entry"] = cq["entries"].fillna(0) + cq["exits"].fillna(0)
mask = cq["quarter"] >= pd.Period("2016Q1", "Q")
pool = cq.loc[mask, "net_entry"].cumsum().clip(lower=0)
cq.loc[mask, "entrant_pool"] = pool
cq["entrant_pool_soq"] = cq["entrant_pool"].shift(1)
cq.to_csv(PROC / "census_quarterly.csv", index=False)

# ---------------------------------------------------------------- named spells / Cox panel
sp = pd.read_csv(RAW / "supplier_census_named.csv", parse_dates=["end_date"])
sp_known = sp[sp["entry_year"].notna()].copy()
sp_known["entry_year"] = sp_known["entry_year"].astype(int)
# year-precision founding -> mid-year entry convention
sp_known["entry_date"] = pd.to_datetime(sp_known["entry_year"].astype(str) + "-07-01")
sp_known = sp_known[sp_known["end_date"] > sp_known["entry_date"]]
sp_known["event"] = (sp_known["end_type"] == "failure").astype(int)
sp_known["duration_years"] = (sp_known["end_date"] - sp_known["entry_date"]).dt.days / 365.25


def cohort(y):
    if y < 2010:
        return "pre-2010 incumbent"
    if y < 2015:
        return "2010-2014 entrant"
    return "2015+ entrant"


sp_known["cohort"] = sp_known["entry_year"].map(cohort)
sp_known.to_csv(PROC / "km_spells.csv", index=False)

# Cox start/stop panel on calendar months 2016-01 .. 2025-12
months = pd.period_range("2016-01", "2025-12", freq="M")
wm = panel.set_index("month")
rows = []
for _, s in sp_known.iterrows():
    entry_m = pd.Period(s["entry_date"], "M")
    end_m = pd.Period(s["end_date"], "M")
    for m in months:
        if m < entry_m or m > end_m:
            continue
        if m not in wm.index:
            continue
        x = wm.loc[m]
        t0 = (m.to_timestamp() - pd.Timestamp("2016-01-01")).days / 30.4375
        rows.append({
            "supplier": s["supplier"],
            "start": t0, "stop": t0 + 1.0,
            "event": int(s["event"] == 1 and m == end_m),
            "gas_gbp_mwh": x["gas_gbp_mwh"],
            "elec_gbp_mwh": x["elec_gbp_mwh"],
            "cap_squeeze_100": (x["cap_squeeze_gbp"] / 100.0) if pd.notna(x["cap_squeeze_gbp"]) else 0.0,
            "cap_in_force": int(bool(x["cap_in_force"])),
            "age_years": (m.to_timestamp(how="end") - s["entry_date"]).days / 365.25,
        })
cox = pd.DataFrame(rows)
cox["gas_10gbp"] = cox["gas_gbp_mwh"] / 10.0
cox.to_csv(PROC / "cox_panel.csv", index=False)

print("wholesale_monthly:", len(w), "months", w["month"].min(), "-", w["month"].max())
print("cap periods:", len(cap), cap["start"].min(), "-", cap["end"].max())
print("monthly_panel:", len(panel), "| failure months:", (panel["n_failures"] > 0).sum(),
      "| total domestic failures in panel:", panel["n_failures"].sum())
print("census_quarterly:", len(cq), "| active range:",
      cq["active_suppliers"].min(), "-", cq["active_suppliers"].max())
print("km_spells:", len(sp_known), "spells |", sp_known["event"].sum(), "failure events | cohorts:",
      dict(sp_known["cohort"].value_counts()))
print("cox_panel:", len(cox), "supplier-months |", cox["event"].sum(), "events")
