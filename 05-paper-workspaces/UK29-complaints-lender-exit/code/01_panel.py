"""UK29 G1: assemble the analysis panel from the raw workbooks.

Builds the FCA consumer-credit firm-period panel with (i) the exposure
normalisation Stage-0 check C7 required (every row carries its own window
length in months; volumes are converted to a six-month-equivalent intensity),
(ii) the uphold-rate harmonisation across vintages (fraction form in most,
count form in 2021 H2 to 2022 H2), (iii) the FCA per-1,000-accounts context
metric joined where the firm appears on the main return, and (iv) the FOS
Banking and Credit panel (new cases, PPI column kept separate, ombudsman
uphold rate) joined by normalised name.

Writes data/processed/cc_panel.csv, data/processed/fos_panel.csv and
results/panel.json. Deterministic, SEED=0, no randomness.
"""

import glob
import json
import os
import warnings

import numpy as np
import pandas as pd

import uk29lib as L

warnings.filterwarnings("ignore")
np.random.seed(L.SEED)

os.makedirs(L.PROCESSED, exist_ok=True)
os.makedirs(L.RESULTS, exist_ok=True)


def p(line=""):
    print(line, flush=True)


p("=" * 78)
p("UK29 G1: panel assembly")
p("=" * 78)

# ------------------------------------------------------------------ FCA panel
fca_files = sorted(glob.glob(os.path.join(L.RAW_FCA, "fca_firm_*.xlsx")))
frames = []
ctx_frames = []
for f in fca_files:
    per = os.path.basename(f).replace("fca_firm_", "").replace(".xlsx", "")
    d = L.load_fca_cc(f)
    if d is not None and len(d):
        d = d.copy()
        d["period"] = per
        frames.append(d)
    c = L.load_fca_context_bankcards(f)
    if c is not None and len(c):
        c = c.copy()
        c["period"] = per
        ctx_frames.append(c)

cc = pd.concat(frames, ignore_index=True)
cc["pidx"] = cc["period"].map(L.pidx)
cc["nk"] = cc["firm_name"].map(L.normkey)
cc = cc[cc["nk"] != ""].reset_index(drop=True)

# A handful of rows are the same firm twice in one period (name repeated with
# a different window). Aggregate to one row per (firm, period): received and
# closed summed, months exposure-weighted by received, uphold pooled by
# closed weights.
dups = int(cc.duplicated(["nk", "period"]).sum())


def agg_group(g):
    rec = g["received"].sum()
    clo = g["closed"].sum()
    w = g["received"].clip(lower=1.0)
    months = float((g["months"] * w).sum() / w.sum())
    up_w = g["closed"].where(g["upheld_rate"].notna(), 0.0).fillna(0.0)
    if up_w.sum() > 0:
        up = float((g["upheld_rate"].fillna(0.0) * up_w).sum() / up_w.sum())
        up_n = float(up_w.sum())
    else:
        up = np.nan
        up_n = 0.0
    ends = g[["end_year", "end_month"]].dropna()
    if len(ends):
        ey, em = ends.sort_values(["end_year", "end_month"]).iloc[-1]
    else:
        ey, em = np.nan, np.nan
    return pd.Series({
        "firm_name": g["firm_name"].iloc[0],
        "firm_group": g["firm_group"].iloc[0],
        "received": rec, "closed": clo, "months": months,
        "upheld_rate": up, "upheld_n": up_n,
        "upheld_src": g["upheld_src"].iloc[0],
        "exposure_src": g["exposure_src"].iloc[0],
        "end_year": ey, "end_month": em,
    })


cc = (cc.groupby(["nk", "period", "pidx"], as_index=False)
        .apply(agg_group, include_groups=False))

# Fill unparsed window ends with the nominal period end.
nom = cc["period"].map(L.nominal_end)
cc["end_year"] = cc["end_year"].where(cc["end_year"].notna(),
                                      nom.map(lambda t: t[0]))
cc["end_month"] = cc["end_month"].where(cc["end_month"].notna(),
                                        nom.map(lambda t: t[1]))
cc["end_year"] = cc["end_year"].astype(int)
cc["end_month"] = cc["end_month"].astype(int)

# Exposure-adjusted intensity: complaints per six months of reporting window.
cc["intensity"] = cc["received"] * 6.0 / cc["months"]
cc["log_int"] = np.log1p(cc["intensity"])

# Within-period standardisation and percentile.
cc["z"] = (cc.groupby("period")["log_int"]
             .transform(lambda s: (s - s.mean()) / s.std(ddof=0)))
cc["pctl"] = (cc.groupby("period")["intensity"]
                .transform(lambda s: s.rank(pct=True)))

# Context metric join.
if ctx_frames:
    ctx = pd.concat(ctx_frames, ignore_index=True)
    ctx["nk"] = ctx["firm_name"].map(L.normkey)
    ctx = (ctx[ctx["per1000_bankcards"].notna() & (ctx["nk"] != "")]
           .drop_duplicates(["nk", "period"]))
    cc = cc.merge(ctx[["nk", "period", "per1000_bankcards"]],
                  on=["nk", "period"], how="left")
else:
    cc["per1000_bankcards"] = np.nan

# ------------------------------------------------------------------ FOS panel
fos_files = sorted(glob.glob(os.path.join(L.RAW_FOS, "fos_business_*.xlsx")))
fos_frames = []
for f in fos_files:
    per = L.canon(os.path.basename(f).replace("fos_business_", "")
                  .replace(".xlsx", ""))
    d = L.load_fos(f)
    if d is not None and len(d):
        d = d.copy()
        d["period"] = per
        fos_frames.append(d)
fos = pd.concat(fos_frames, ignore_index=True)
fos["pidx"] = fos["period"].map(L.pidx)
fos["nk"] = fos["business"].map(L.normkey)
fos = fos[fos["nk"] != ""].reset_index(drop=True)
fos = fos.drop_duplicates(["nk", "period"], keep="first")

# FOS -> FCA join by (period, normalised name).
fos_j = fos[["nk", "period", "bankcredit_new", "ppi_new", "total_new",
             "bankcredit_upheld", "total_upheld"]].rename(
    columns={"bankcredit_new": "fos_bc_new", "ppi_new": "fos_ppi_new",
             "total_new": "fos_total_new",
             "bankcredit_upheld": "fos_bc_upheld",
             "total_upheld": "fos_total_upheld"})
cc = cc.merge(fos_j, on=["nk", "period"], how="left")

# ------------------------------------------------------------------ QA counts
periods = sorted(cc["period"].unique(), key=L.pidx)
qa = {
    "fca_files": len(fca_files),
    "cc_rows": int(len(cc)),
    "cc_rows_before_dedup": int(len(cc) + dups),
    "duplicate_firm_period_rows_aggregated": dups,
    "cc_firms": int(cc["nk"].nunique()),
    "cc_periods": len(periods),
    "cc_period_span": [periods[0], periods[-1]],
    "exposure": {
        "months_6": int((cc["months"] == 6).sum()),
        "months_12": int((cc["months"] == 12).sum()),
        "months_other": int((~cc["months"].isin([6, 12])).sum()),
        "months_min": float(cc["months"].min()),
        "months_max": float(cc["months"].max()),
        "source_window": int((cc["exposure_src"] == "window").sum()),
        "source_freq_label": int((cc["exposure_src"] == "freq_label").sum()),
        "source_default": int((cc["exposure_src"] == "default").sum()),
    },
    "uphold": {
        "rows_with_rate": int(cc["upheld_rate"].notna().sum()),
        "rows_fraction_form": int((cc["upheld_src"] == "fraction").sum()),
        "rows_from_counts": int((cc["upheld_src"] == "from_counts").sum()),
        "rows_missing": int((cc["upheld_src"] == "missing").sum()),
        "rate_outside_01": int(((cc["upheld_rate"] < 0)
                                | (cc["upheld_rate"] > 1)).sum()),
        "periods_by_src": {k: sorted(set(cc.loc[cc["upheld_src"] == k,
                                                "period"]), key=L.pidx)
                           for k in ("from_counts",)},
    },
    "context_per1000": {
        "rows_covered": int(cc["per1000_bankcards"].notna().sum()),
        "share_covered": round(float(cc["per1000_bankcards"].notna().mean()),
                               4),
        "firms_ever_covered": int(cc.loc[cc["per1000_bankcards"].notna(),
                                         "nk"].nunique()),
    },
    "fos": {
        "files": len(fos_files),
        "rows": int(len(fos)),
        "businesses": int(fos["nk"].nunique()),
        "periods": int(fos["period"].nunique()),
        "bc_uphold_rows": int(fos["bankcredit_upheld"].notna().sum()),
    },
    "fos_join": {
        "cc_rows_with_fos_bc_new": int(cc["fos_bc_new"].notna().sum()),
        "cc_rows_with_fos_bc_upheld": int(cc["fos_bc_upheld"].notna().sum()),
        "join_periods": sorted(set(cc["period"]) & set(fos["period"]),
                               key=L.pidx),
    },
}

# Sanity assertions against the Stage-0 record (results/stage0.json):
# 2,668 raw firm-period rows over 20 periods, 315 firms.
assert qa["cc_rows_before_dedup"] == 2668, qa["cc_rows_before_dedup"]
assert qa["cc_periods"] == 20
assert qa["cc_firms"] == 315
assert qa["uphold"]["rate_outside_01"] == 0

# ------------------------------------------------- verified-exit roster table
roster = {}
for key, (label, exit_year, aliases) in L.FAILED_LENDERS.items():
    sub = cc[L.alias_mask(cc["firm_name"].str.lower(), aliases)]
    obs = sub.sort_values("pidx")
    pre = obs[obs["end_year"] < exit_year]
    roster[key] = {
        "label": label,
        "exit_year": exit_year,
        "fca_periods_observed": int(len(obs)),
        "fca_first": obs["period"].iloc[0] if len(obs) else None,
        "fca_last": obs["period"].iloc[-1] if len(obs) else None,
        "pre_exit_periods": int(len(pre)),
        "event_period": pre["period"].iloc[-1] if len(pre) else None,
        "post_onset_rows_excluded": int(len(obs) - len(pre)),
        "nks": sorted(obs["nk"].unique().tolist()),
    }
qa["roster"] = roster
qa["roster_events_with_pre_exit_obs"] = int(
    sum(1 for r in roster.values() if r["event_period"] is not None))

cc.to_csv(os.path.join(L.PROCESSED, "cc_panel.csv"), index=False)
fos.to_csv(os.path.join(L.PROCESSED, "fos_panel.csv"), index=False)

with open(os.path.join(L.RESULTS, "panel.json"), "w") as fh:
    json.dump(qa, fh, indent=2, default=str)

p(f"FCA CC panel: {qa['cc_rows']} firm-period rows "
  f"({qa['duplicate_firm_period_rows_aggregated']} duplicate rows aggregated),"
  f" {qa['cc_firms']} firms, {qa['cc_periods']} periods "
  f"{qa['cc_period_span']}")
p(f"Exposure: {qa['exposure']['months_6']} six-month rows, "
  f"{qa['exposure']['months_12']} twelve-month, "
  f"{qa['exposure']['months_other']} other "
  f"(min {qa['exposure']['months_min']}, max {qa['exposure']['months_max']});"
  f" window-parsed {qa['exposure']['source_window']}, freq-label "
  f"{qa['exposure']['source_freq_label']}, default "
  f"{qa['exposure']['source_default']}")
p(f"Uphold rate: {qa['uphold']['rows_with_rate']} rows with a rate "
  f"({qa['uphold']['rows_fraction_form']} fraction-form, "
  f"{qa['uphold']['rows_from_counts']} derived from counts, "
  f"{qa['uphold']['rows_missing']} missing); values outside [0,1]: "
  f"{qa['uphold']['rate_outside_01']}")
p(f"Count-form vintages: {qa['uphold']['periods_by_src']['from_counts']}")
p(f"Context per-1,000 metric: {qa['context_per1000']['rows_covered']} rows "
  f"({qa['context_per1000']['share_covered']:.1%}), "
  f"{qa['context_per1000']['firms_ever_covered']} firms ever covered")
p(f"FOS: {qa['fos']['rows']} rows, {qa['fos']['businesses']} businesses, "
  f"{qa['fos']['periods']} periods; joined to FCA rows: "
  f"{qa['fos_join']['cc_rows_with_fos_bc_new']} with new cases, "
  f"{qa['fos_join']['cc_rows_with_fos_bc_upheld']} with ombudsman uphold")
p("\nVerified-exit roster (event period = last FCA observation whose window "
  "ends before the exit year):")
for k, r in sorted(roster.items(), key=lambda kv: kv[1]["exit_year"]):
    p(f"  {r['label'][:44]:44s} exit {r['exit_year']} | obs "
      f"{r['fca_periods_observed']:2d} | event @ {r['event_period']} | "
      f"post-onset rows excluded {r['post_onset_rows_excluded']}")
p(f"\nEvents with a usable pre-exit observation: "
  f"{qa['roster_events_with_pre_exit_obs']} of {len(roster)}")
p(f"Wrote {os.path.join(L.PROCESSED, 'cc_panel.csv')}")
p(f"Wrote {os.path.join(L.PROCESSED, 'fos_panel.csv')}")
p(f"Wrote {os.path.join(L.RESULTS, 'panel.json')}")
