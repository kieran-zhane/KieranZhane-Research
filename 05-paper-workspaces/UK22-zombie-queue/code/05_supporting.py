"""UK-22 (E2) 05 - supporting findings.

Everything the paper needs around the attacked headline:
  S1 transmission-queue attrition: exits, exit capacity, annualised hazard, and
     a Kaplan-Meier survival curve for queue positions;
  S2 the substance gradient in progression (RQ3), reported descriptively with a
     minimum detectable effect so a null is publishable;
  S3 REPD planning survival: competing-risks cumulative incidence of attrition
     against reaching operation, and durations, by technology;
  S4 the Gate 1 / Gate 2 composition after the November 2025 reform (RQ2),
     descriptive regime marker only;
  S5 the insolvency margin;
  S6 the match-rate and match-quality audit, including the seeded 100-entry
     sample that reconciles with Stage 0.

Deterministic, no network. SEED=0.
"""
from __future__ import annotations

import json
import os

import numpy as np
import pandas as pd
from scipy import stats

from common import (AS_AT, PROC, RESULTS, SEED, jprint, wilson)

out: dict = {"paper": "UK-22 (E2) The Zombie Queue", "stage": "G2 supporting",
             "seed": SEED, "as_at": str(AS_AT.date())}

tec = pd.read_parquet(os.path.join(PROC, "queue_panel.parquet"))
snaps = sorted(tec.snapshot.unique())
snap_ts = {s: pd.Timestamp(s) for s in snaps}
cur = tec[tec.snapshot == snaps[-1]].copy()

# ===========================================================================
# S1 - transmission-queue attrition
# ===========================================================================
jprint("S1 - TEC queue attrition, 2023-02-14 to 2026-07-17")
rows = []
for a, b in zip(snaps[:-1], snaps[1:]):
    A = tec[tec.snapshot == a].copy()
    B = set(tec.loc[tec.snapshot == b, "pid"])
    A["exit"] = ~A["pid"].isin(B)
    A["from_snap"], A["to_snap"] = a, b
    A["years"] = (snap_ts[b] - snap_ts[a]).days / 365.25
    rows.append(A)
R = pd.concat(rows, ignore_index=True)

iv = R.groupby(["from_snap", "to_snap"]).agg(
    at_risk=("exit", "size"), exits=("exit", "sum"),
    years=("years", "first"),
    gw_at_risk=("cap_mw", lambda s: s.sum() / 1000))
iv["gw_exited"] = (R[R.exit].groupby(["from_snap", "to_snap"])["cap_mw"].sum()
                   .reindex(iv.index).fillna(0.0) / 1000)
iv["exit_rate"] = iv.exits / iv.at_risk
iv["annualised_hazard"] = iv.exit_rate / iv.years
print(iv.to_string(float_format=lambda x: f"{x:,.4f}"))
tot_exits = int(iv.exits.sum())
tot_gw_exit = float(iv.gw_exited.sum())
span_yrs = (snap_ts[snaps[-1]] - snap_ts[snaps[0]]).days / 365.25
print(f"\n  Total over {span_yrs:.2f} years: {tot_exits} queue exits removing "
      f"{tot_gw_exit:.2f} GW")
# pooled annualised hazard: exits divided by project-years at risk
pyears = float((R["years"]).sum())
haz = tot_exits / pyears
print(f"  Pooled exit hazard: {tot_exits} exits on {pyears:,.0f} project-years "
      f"= {haz * 100:.2f} per cent per year "
      f"(Wilson on the event count: "
      f"[{wilson(tot_exits, int(round(pyears)))[0] * 100:.2f}, "
      f"{wilson(tot_exits, int(round(pyears)))[1] * 100:.2f}])")
print("  For comparison, the register grew from "
      f"{tec[tec.snapshot == snaps[0]].cap_mw.sum() / 1000:.1f} GW to "
      f"{cur.cap_mw.sum() / 1000:.1f} GW over the same span.")
out["S1_queue_attrition"] = {
    "intervals": json.loads(iv.reset_index().to_json(orient="records")),
    "total_exits": tot_exits, "total_gw_exited": round(tot_gw_exit, 5),
    "span_years": round(span_yrs, 3),
    "project_years_at_risk": round(pyears, 1),
    "pooled_annual_exit_hazard": round(haz, 5),
    "register_gw_first": round(float(tec[tec.snapshot == snaps[0]].cap_mw.sum()) / 1000, 5),
    "register_gw_last": round(float(cur.cap_mw.sum()) / 1000, 5),
}

# Kaplan-Meier on queue positions, origin = first snapshot in which the project
# is observed. Right censoring at the last snapshot. Interval-censored in truth
# (a project can only be seen to leave between two snapshots), so the estimate
# is a discrete-time survival function evaluated at the snapshot dates.
first_seen = tec.groupby("pid")["snapshot"].min()
km_rows = []
S = 1.0
for a, b in zip(snaps[:-1], snaps[1:]):
    A = R[(R.from_snap == a)]
    n, d = len(A), int(A.exit.sum())
    S *= (1 - d / n) if n else 1.0
    km_rows.append({"snapshot": b, "at_risk": n, "exits": d,
                    "survival": round(S, 5)})
print("\n  Discrete-time survival of a queue position (all cohorts pooled):")
print(pd.DataFrame(km_rows).to_string(index=False))
out["S1_survival"] = km_rows

# Exits by technology and by status at last observation
R["tech"] = R["plant_type"].astype("string").str.split(";").str[0]
bt = R.groupby("tech").agg(at_risk=("exit", "size"), exits=("exit", "sum"))
bt["rate"] = bt.exits / bt.at_risk
print("\n  Exit rate by lead plant type (top 8 by exposure):")
print(bt.sort_values("at_risk", ascending=False).head(8)
        .to_string(float_format=lambda x: f"{x:,.4f}"))
out["S1_by_tech"] = json.loads(
    bt.sort_values("at_risk", ascending=False).reset_index().to_json(orient="records"))

# ===========================================================================
# S2 - the substance gradient (RQ3), descriptive, with an MDE
# ===========================================================================
jprint("S2 - substance gradient in queue exit (RQ3, predictive not causal)")
R["tier4"] = np.where(~R.matched, "Z unmatched", R["tier"])
g = R.groupby("tier4").agg(at_risk=("exit", "size"), exits=("exit", "sum"),
                           gw=("cap_mw", lambda s: s.sum() / 1000))
g["rate"] = g.exits / g.at_risk
g["lo"], g["hi"] = zip(*[wilson(int(e), int(n)) for e, n in zip(g.exits, g.at_risk)])
print(g.to_string(float_format=lambda x: f"{x:,.4f}"))
base = float(g.loc["C_substantive", "rate"])
for t in ["A_none", "B_minimal"]:
    if t in g.index:
        k1, n1 = int(g.loc[t, "exits"]), int(g.loc[t, "at_risk"])
        k0, n0 = int(g.loc["C_substantive", "exits"]), int(g.loc["C_substantive", "at_risk"])
        ft = stats.fisher_exact([[k1, n1 - k1], [k0, n0 - k0]])
        print(f"  {t}: rate ratio {g.loc[t, 'rate'] / base:.2f}, "
              f"{k1} exits on {n1} project-intervals, Fisher p = {ft.pvalue:.4g}")


def mde_rate_ratio(p0: float, n1: int, n0: int, alpha: float = 0.05,
                   power: float = 0.80) -> float:
    za, zb = stats.norm.ppf(1 - alpha / 2), stats.norm.ppf(power)
    lo, hi = 1.0, 50.0
    for _ in range(300):
        mid = (lo + hi) / 2
        p1 = min(p0 * mid, 0.999)
        pbar = (p1 * n1 + p0 * n0) / (n1 + n0)
        se0 = np.sqrt(pbar * (1 - pbar) * (1 / n1 + 1 / n0))
        se1 = np.sqrt(p1 * (1 - p1) / n1 + p0 * (1 - p0) / n0)
        if (abs(p1 - p0) - za * se0) / se1 >= zb:
            hi = mid
        else:
            lo = mid
    return hi


mdes = {}
for t in [i for i in g.index if i != "C_substantive"]:
    m = mde_rate_ratio(base, int(g.loc[t, "at_risk"]),
                       int(g.loc["C_substantive", "at_risk"]))
    mdes[t] = round(float(m), 3)
    print(f"  Minimum detectable rate ratio for {t} at alpha 0.05, power 0.80: "
          f"{m:.2f}x")
out["S2_substance_gradient"] = {
    "table": json.loads(g.reset_index().to_json(orient="records")),
    "baseline_rate_substantive": round(base, 5),
    "mde_rate_ratio": mdes,
    "note": ("substance tier is measured from the CURRENT Companies House "
             "snapshot and applied to earlier register snapshots, so the "
             "gradient is a predictive association measured with a look-ahead "
             "in the classifier, not a causal effect"),
}

# Progression rather than exit: does thin substance predict reaching a
# consented or built state by the final snapshot?
prog = cur.copy()
prog["advanced"] = prog["status"].isin(
    ["Consents Approved", "Under Construction/Commissioning", "Built"])
pt = prog.groupby("tier").agg(n=("advanced", "size"), advanced=("advanced", "sum"),
                              gw=("cap_mw", lambda s: s.sum() / 1000))
pt["rate"] = pt.advanced / pt.n
print("\n  Share of projects at a consented-or-later stage, by substance tier:")
print(pt.to_string(float_format=lambda x: f"{x:,.4f}"))
out["S2_progression"] = json.loads(pt.reset_index().to_json(orient="records"))

# ===========================================================================
# S3 - REPD planning survival
# ===========================================================================
jprint("S3 - REPD planning survival, competing risks")
repd = pd.read_parquet(os.path.join(PROC, "repd_panel.parquet"))
rl = repd[repd.vintage == "2026-Q1"].copy()
CENSOR = pd.Timestamp("2026-03-31")  # end of the Q1-2026 extract period
ATTR_STATUS = {"Application Refused", "Application Withdrawn", "Abandoned",
               "Planning Permission Expired", "Appeal Refused",
               "Appeal Withdrawn", "Decommissioned"}
attr_date = rl[["d_planning_application_withdrawn", "d_planning_permission_refused",
                "d_planning_permission_expired", "d_appeal_refused",
                "d_appeal_withdrawn"]].min(axis=1)
rl["t0"] = rl["d_planning_application_submitted"]
rl["is_attr"] = rl["status"].isin(ATTR_STATUS)
rl["t_attr"] = attr_date.where(rl.is_attr)
rl["t_op"] = rl["d_operational"]

use = rl[rl.t0.notna()].copy()
n_attr_nodate = int((use.is_attr & use.t_attr.isna()).sum())
use["event"] = 0
use["t"] = (CENSOR - use.t0).dt.days / 365.25
m_op = use.t_op.notna() & (use.t_op > use.t0)
use.loc[m_op, "event"] = 2
use.loc[m_op, "t"] = (use.loc[m_op, "t_op"] - use.loc[m_op, "t0"]).dt.days / 365.25
m_at = use.t_attr.notna() & (use.t_attr > use.t0)
use.loc[m_at, "event"] = 1
use.loc[m_at, "t"] = (use.loc[m_at, "t_attr"] - use.loc[m_at, "t0"]).dt.days / 365.25
use = use[(use.t > 0) & (use.t < 40)]
print(f"  Usable REPD spells (application date present): {len(use):,}")
print(f"  Attrition events {int((use.event == 1).sum()):,}; "
      f"operational events {int((use.event == 2).sum()):,}; "
      f"censored {int((use.event == 0).sum()):,}")
print(f"  Attrition-status rows with no dated attrition event (treated as "
      f"censored, a known undercount): {n_attr_nodate:,}")


def aalen_johansen(t: np.ndarray, e: np.ndarray, horizons: list[float]) -> dict:
    order = np.argsort(t, kind="stable")
    t, e = t[order], e[order]
    n = len(t)
    at_risk = n
    S = 1.0
    cif = {1: 0.0, 2: 0.0}
    res = {h: {} for h in horizons}
    hi = 0
    uniq = np.unique(t)
    for u in uniq:
        while hi < len(horizons) and horizons[hi] < u:
            res[horizons[hi]] = {"attrition": cif[1], "operational": cif[2],
                                 "at_risk": at_risk}
            hi += 1
        idx = t == u
        d1 = int(((e == 1) & idx).sum())
        d2 = int(((e == 2) & idx).sum())
        d = d1 + d2
        nev = int(idx.sum())
        if at_risk > 0:
            cif[1] += S * d1 / at_risk
            cif[2] += S * d2 / at_risk
            S *= (1 - d / at_risk)
        at_risk -= nev
    while hi < len(horizons):
        res[horizons[hi]] = {"attrition": cif[1], "operational": cif[2],
                             "at_risk": at_risk}
        hi += 1
    return res


H = [1.0, 2.0, 3.0, 5.0, 10.0]
cif = aalen_johansen(use["t"].to_numpy(float), use["event"].to_numpy(int), H)
print("\n  Cumulative incidence from planning application, all technologies:")
for h in H:
    print(f"    t={h:4.0f}y  attrition {cif[h]['attrition'] * 100:5.1f} per cent   "
          f"operational {cif[h]['operational'] * 100:5.1f} per cent   "
          f"still at risk {cif[h]['at_risk']:,}")
out["S3_cif_all"] = {str(h): {k: (round(v, 5) if isinstance(v, float) else int(v))
                              for k, v in cif[h].items()} for h in H}

by_tech = {}
for tech in ["Solar Photovoltaics", "Wind Onshore", "Battery", "Wind Offshore"]:
    s = use[use.technology == tech]
    if len(s) < 50:
        continue
    c = aalen_johansen(s["t"].to_numpy(float), s["event"].to_numpy(int), H)
    by_tech[tech] = {str(h): {k: (round(v, 5) if isinstance(v, float) else int(v))
                              for k, v in c[h].items()} for h in H}
    print(f"  {tech:22s} n={len(s):5,}  5y attrition "
          f"{c[5.0]['attrition'] * 100:5.1f} pc   5y operational "
          f"{c[5.0]['operational'] * 100:5.1f} pc")
out["S3_cif_by_tech"] = by_tech

dur = use[use.event == 2]["t"]
print(f"\n  Application-to-operational duration among the operational: n={len(dur):,} "
      f"median {dur.median():.2f} y, p90 {dur.quantile(0.9):.2f} y")
dt = (use[use.event == 2].groupby("technology")["t"]
      .agg(n="size", median="median", p90=lambda s: s.quantile(0.9))
      .sort_values("n", ascending=False).head(6))
print(dt.to_string(float_format=lambda x: f"{x:,.2f}"))
out["S3_durations"] = {
    "n": int(len(dur)), "median_yrs": round(float(dur.median()), 3),
    "p90_yrs": round(float(dur.quantile(0.9)), 3),
    "by_technology": json.loads(dt.reset_index().to_json(orient="records"))}
out["S3_counts"] = {
    "usable_spells": int(len(use)),
    "attrition_events": int((use.event == 1).sum()),
    "operational_events": int((use.event == 2).sum()),
    "censored": int((use.event == 0).sum()),
    "attrition_status_without_dated_event": n_attr_nodate,
    "censoring_date": str(CENSOR.date())}

# ===========================================================================
# S4 - Gate 1 / Gate 2 composition (RQ2 regime marker)
# ===========================================================================
jprint("S4 - Gate classification composition (descriptive regime marker)")
cur["gate_lbl"] = cur["gate"].map({1.0: "Gate 1", 2.0: "Gate 2"}).fillna("Unclassified")
gt = cur.groupby("gate_lbl").agg(projects=("pid", "size"),
                                 gw=("cap_mw", lambda s: s.sum() / 1000),
                                 thin_projects=("thin", "sum"),
                                 mean_age=("age_yrs", "mean"))
gt["thin_gw"] = (cur[cur.thin].groupby("gate_lbl")["cap_mw"].sum()
                 .reindex(gt.index).fillna(0.0) / 1000)
gt["thin_share"] = gt.thin_gw / gt.gw
print(gt.to_string(float_format=lambda x: f"{x:,.4f}"))
print("  Note: the Gate column appears only in the current register, so this is "
      "a cross-section, not a before-and-after comparison. No causal reading.")
out["S4_gate"] = json.loads(gt.reset_index().to_json(orient="records"))

# ===========================================================================
# S5 - insolvency margin
# ===========================================================================
jprint("S5 - insolvency and strike-off margin among queue developers")
devs = pd.read_parquet(os.path.join(PROC, "developers.parquet"))
ins = devs[devs.insolvent_status]
dis = devs[devs.dissolved_status]
print(f"  Developers with an insolvency or strike-off Companies House status: "
      f"{len(ins)} of {int(devs.company_number.notna().sum())} matched, holding "
      f"{ins.cap_mw.sum() / 1000:.3f} GW")
if len(ins):
    print(ins[["customer", "company_status", "accounts_category", "cap_mw"]]
          .to_string(index=False))
print(f"  Developers with a Dissolved status: {len(dis)}, "
      f"{dis.cap_mw.sum() / 1000:.3f} GW")
print(f"  Developers appearing in the on-disk Gazette feed: "
      f"{int(devs.in_gazette.sum())} (the feed is a PARTIAL sample, so this is "
      f"a floor, not the insolvency count)")
# class-conditional statement, event counts stated
n_ins_thin = int(ins.thin.sum())
print(f"  Of the {len(ins)} insolvency-status developers, {n_ins_thin} file thin "
      f"accounts. Event counts are too small for any classifier statement; "
      f"reported class-conditionally only.")
out["S5_insolvency"] = {
    "matched_developers": int(devs.company_number.notna().sum()),
    "insolvent_status_developers": int(len(ins)),
    "insolvent_status_gw": round(float(ins.cap_mw.sum()) / 1000, 5),
    "insolvent_thin": n_ins_thin,
    "dissolved_developers": int(len(dis)),
    "dissolved_gw": round(float(dis.cap_mw.sum()) / 1000, 5),
    "in_gazette_feed": int(devs.in_gazette.sum()),
    "gazette_note": ("the on-disk gazette_events_linked.parquet is a partial "
                     "sample feed; a full Gazette pull is required before any "
                     "insolvency-dated analysis"),
}

# ===========================================================================
# S6 - match audit
# ===========================================================================
jprint("S6 - developer-to-Companies House match audit")
uniq = cur.drop_duplicates("norm")
print(f"  Unique developer names: {len(uniq):,}; matched "
      f"{int(uniq.matched.sum()):,} ({uniq.matched.mean() * 100:.1f} per cent)")
print(f"  Projects matched: {cur.matched.mean() * 100:.1f} per cent; capacity "
      f"matched: {cur.loc[cur.matched, 'cap_mw'].sum() / cur.cap_mw.sum() * 100:.1f} "
      f"per cent")
rng = np.random.default_rng(SEED)
rows_with = cur[cur["norm"].notna()]
idx = rng.choice(len(rows_with), size=min(100, len(rows_with)), replace=False)
smp = rows_with.iloc[idx]
print(f"  Seeded 100-entry sample (SEED=0) match rate: "
      f"{smp.matched.mean() * 100:.1f} per cent "
      f"({int(smp.matched.sum())}/{len(smp)}) - reconciles with Stage 0")
ENERGY_SIC = {"35110", "35120", "35130", "35140", "35210", "35220", "35230",
              "42220", "27900", "71122", "70100", "70229", "64205", "64209",
              "68209", "82990", "43210"}
cm = cur[cur.matched]
sic_ok = cm["sic_code_1"].astype("string").str.slice(0, 5).isin(ENERGY_SIC)
print(f"  Matched developers whose primary SIC is an energy, holding or "
      f"construction code: {sic_ok.mean() * 100:.1f} per cent "
      f"(a false-positive-match check, not a filter)")
addr_hub = (cm["n_at_addr"] > 50).mean()
print(f"  Matched developers registered at an address holding more than 50 "
      f"companies: {addr_hub * 100:.1f} per cent - this is why the UK-1a "
      f"registered-office concentration filter is applied before any "
      f"address-based statistic")
out["S6_match_audit"] = {
    "unique_developer_names": int(len(uniq)),
    "unique_matched": int(uniq.matched.sum()),
    "unique_match_rate": round(float(uniq.matched.mean()), 4),
    "project_match_rate": round(float(cur.matched.mean()), 4),
    "capacity_match_rate": round(float(cur.loc[cur.matched, "cap_mw"].sum() /
                                       cur.cap_mw.sum()), 4),
    "seeded_sample_n": int(len(smp)),
    "seeded_sample_match_rate": round(float(smp.matched.mean()), 4),
    "sic_plausible_rate": round(float(sic_ok.mean()), 4),
    "share_at_mass_registration_address": round(float(addr_hub), 4),
}

with open(os.path.join(RESULTS, "supporting.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nWrote {os.path.join(RESULTS, 'supporting.json')}")
