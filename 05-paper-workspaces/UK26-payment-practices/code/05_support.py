"""UK-26 G2 supporting findings.

S1. Level against change: are failed reporters slower payers in LEVEL terms
    (final and baseline) even though they do not deteriorate more than matched
    survivors within firm?
S2. Nil returns and last observed state before failure.
S3. Named autopsies: the ISG group and Buckingham Group paths, and the
    computed fact that Carillion is absent by construction.
S4. The least-favourable-cut table across every full-sample variant of the
    headline (standing rule: the abstract quotes the least favourable cut).

Writes results/support.json.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (MIN_CONTROLS, OUT, RAW, build_matched_sets, firm_paths,
                    jdump, load_firms, load_panel, sign_mde, wilson)

panel = load_panel()
firms = load_firms()
paths = firm_paths(panel)
failed = firms[firms["failed"]].sort_values("num_norm")
sets = build_matched_sets(firms, paths, cutoff_mode="last_filing")
elig = [s for s in sets if s["failed_stats"] is not None
        and len(s["controls"]) >= MIN_CONTROLS]
res = {}

# ------------------------------------------------------- S1 level versus change
print("=" * 72)
print("S1  Levels: were failed reporters slower payers all along?")
print("=" * 72)
res["levels"] = {}
for key, label in [("final_avg_days", "final level, avg days"),
                   ("base_avg_days", "baseline level, avg days"),
                   ("final_pct_late", "final level, late share"),
                   ("base_pct_late", "baseline level, late share")]:
    k = 0
    vals_f, vals_c = [], []
    for s in elig:
        lf = s["failed_stats"][key]
        lc = np.median([c[key] for c in s["controls"].values()])
        vals_f.append(lf)
        vals_c.append(lc)
        if lf > lc:
            k += 1
    n = len(elig)
    p, lo, hi = wilson(k, n)
    res["levels"][key] = {
        "k": k, "n": n, "share": p, "wilson": [lo, hi],
        "median_failed": float(np.median(vals_f)),
        "median_control_median": float(np.median(vals_c)),
    }
    print(f"{label:28s}: {k}/{n} = {p:.3f} (Wilson {lo:.3f}-{hi:.3f}); "
          f"failed median {np.median(vals_f):.1f} vs control {np.median(vals_c):.1f}")

# ---------------------------------------------------------- S2 last filed state
print()
print("=" * 72)
print("S2  Nil returns as the last observed state")
print("=" * 72)
all_reports = panel.sort_values(["num_norm", "end"])
k_nil = 0
n_nil = 0
ctl_shares = []
for s in elig:
    e = s["event_date"]
    g = all_reports[(all_reports["num_norm"] == s["num_norm"])
                    & (all_reports["filing"] < e)]
    if g.empty:
        continue
    n_nil += 1
    if bool(g["nil"].iloc[-1]):
        k_nil += 1
    cs = []
    for num in s["controls"]:
        gc = all_reports[(all_reports["num_norm"] == num)
                         & (all_reports["filing"] <= s["cutoff"])]
        if len(gc):
            cs.append(bool(gc["nil"].iloc[-1]))
    ctl_shares.append(float(np.mean(cs)) if cs else np.nan)
p, lo, hi = wilson(k_nil, n_nil)
res["last_report_nil"] = {"k": k_nil, "n": n_nil, "share": p, "wilson": [lo, hi],
                          "control_mean_share": float(np.nanmean(ctl_shares))}
print(f"failed: last pre-event filed report is a nil return: {k_nil}/{n_nil} = {p:.3f} "
      f"(Wilson {lo:.3f}-{hi:.3f}); control mean {np.nanmean(ctl_shares):.3f}")

# ---------------------------------------------------------------- S3 autopsies
print()
print("=" * 72)
print("S3  Autopsies: ISG group, Buckingham Group, Carillion absence")
print("=" * 72)
raw_names = pd.read_csv(RAW, dtype=str, low_memory=False, usecols=["Company"])
n_carillion = int(raw_names["Company"].str.upper()
                  .str.contains("CARILLION", na=False).sum())
res["carillion_reports_in_export"] = n_carillion
print(f"Carillion reports in the export: {n_carillion} "
      f"(collapsed January 2018, before its first report fell due)")

AUTOPSY = {
    "00450103": "ISG CONSTRUCTION LIMITED",
    "02721627": "ISG RETAIL LIMITED",
    "02989004": "ISG INTERIOR SERVICES GROUP UK LIMITED",
    "02997684": "ISG CENTRAL SERVICES LIMITED",
    "06954059": "ISG FIT OUT LIMITED",       # name check against data below
    "10289327": "ISG ENGINEERING SERVICES LIMITED",
    "02181671": "BUCKINGHAM GROUP CONTRACTING LIMITED",
}
gazette_linked = set(failed["num_norm"])
res["autopsies"] = {}
for num in sorted(AUTOPSY):
    g = all_reports[all_reports["num_norm"] == num]
    if g.empty:
        continue
    name = g["name"].iloc[-1]
    path = [{"end": str(r["end"].date()),
             "avg_days": None if pd.isna(r["avg_days"]) else float(r["avg_days"]),
             "pct_late": None if pd.isna(r["pct_late"]) else float(r["pct_late"]),
             "pct_61plus": None if pd.isna(r["pct_61plus"]) else float(r["pct_61plus"]),
             "nil": bool(r["nil"])} for _, r in g.iterrows()]
    v = g[g["valid"]]
    first2 = v["avg_days"].iloc[:2].mean() if len(v) >= 2 else np.nan
    lastv = v["avg_days"].iloc[-1] if len(v) else np.nan
    first2_l = v["pct_late"].iloc[:2].mean() if len(v) >= 2 else np.nan
    lastv_l = v["pct_late"].iloc[-1] if len(v) else np.nan
    res["autopsies"][num] = {
        "name": name, "n_reports": int(len(g)),
        "gazette_linked": num in gazette_linked,
        "first_end": str(g["end"].iloc[0].date()),
        "last_end": str(g["end"].iloc[-1].date()),
        "baseline_avg_days": None if pd.isna(first2) else float(first2),
        "final_avg_days": None if pd.isna(lastv) else float(lastv),
        "baseline_pct_late": None if pd.isna(first2_l) else float(first2_l),
        "final_pct_late": None if pd.isna(lastv_l) else float(lastv_l),
        "path": path,
    }
    print(f"{name} ({num}){' [Gazette-linked]' if num in gazette_linked else ''}: "
          f"{len(g)} reports {g['end'].iloc[0].date()} -> {g['end'].iloc[-1].date()}; "
          f"avg days {first2:.0f} -> {lastv:.0f}; late share {first2_l:.0f} -> {lastv_l:.0f}")

# ------------------------------------------------- S4 least-favourable-cut table
print()
print("=" * 72)
print("S4  Least-favourable-cut table for the deterioration null")
print("=" * 72)
with open(OUT / "headline.json") as f:
    H = json.load(f)
with open(OUT / "attack_cessation.json") as f:
    A1 = json.load(f)
with open(OUT / "attack_composition.json") as f:
    A2 = json.load(f)
cuts = {
    "primary avg_days": H["metrics"]["avg_days"]["headline"],
    "primary pct_late": H["metrics"]["pct_late"]["headline"],
    "naive event cutoff avg_days": A1["naive_event_cutoff"]["avg_days"],
    "naive event cutoff pct_late": A1["naive_event_cutoff"]["pct_late"],
    "demeaned avg_days": A2["demeaned"]["avg_days"],
    "demeaned pct_late": A2["demeaned"]["pct_late"],
    "sector-matched only": A2["sector_matched_only"],
    "active controls avg_days": A2["active_controls"]["avg_days"],
    "active controls pct_late": A2["active_controls"]["pct_late"],
}
table = {}
for name, h in cuts.items():
    table[name] = {"k": h["k_exceed"], "n": h["n_events"], "share": h["share"],
                   "wilson": [h["wilson_lo"], h["wilson_hi"]],
                   "binom_p": h["binom_p"]}
    print(f"{name:32s}: {h['k_exceed']}/{h['n_events']} = {h['share']:.3f} "
          f"(Wilson {h['wilson_lo']:.3f}-{h['wilson_hi']:.3f}), p {h['binom_p']:.3f}")
shares = [v["share"] for v in table.values()]
least_fav = max(table.items(), key=lambda kv: kv[1]["share"])
res["cut_table"] = table
res["cut_range"] = [float(min(shares)), float(max(shares))]
res["least_favourable_cut_for_null"] = {"name": least_fav[0], **least_fav[1]}
res["mde_share_n55"] = 0.5 + sign_mde(55)
print(f"\ncut range: {min(shares):.3f} to {max(shares):.3f}; least favourable "
      f"for the null claim: {least_fav[0]} at {least_fav[1]['share']:.3f}")
print(f"MDE for the sign statistic at n=55: {0.5 + sign_mde(55):.3f}")

jdump(res, OUT / "support.json")
