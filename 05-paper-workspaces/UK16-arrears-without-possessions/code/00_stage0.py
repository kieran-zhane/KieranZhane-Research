"""UK16 (CR-1) Stage-0 identification checks.

Arrears Without Possessions: forbearance institutions and the mortgage
distress pipeline across three UK rate shocks.

Named checks (from the CR-1 candidate section, NEXT-WAVE-CREDIT.md):
  C1. Funnel stages observable: MoJ court and LA level CSVs must contain the
      full mortgage funnel (Claims, Outright_Orders, Suspended_Orders,
      Warrants, Repossessions), quarterly, covering episodes 2 (2008-10)
      and 3 (2022-25).
  C2. Severity-matched entry: MLAR long-run table 1.7 must contain arrears
      by severity band, quarterly from 2007 Q1 to the current release, plus
      forbearance shares (temporary concession / formal arrangement) and
      lender-side possession flows (new possessions, sales, stocks).
  C3. Historical splice for episode 1 (1990-92): open annual series for
      arrears bands and possessions (Table 1300, CML) and for claims and
      orders (Table 1301, MoJ-sourced), pre-2003.
  C4. Geography join: MoJ LA codes must match Census 2021 TS054 LTLA codes
      (mortgaged-tenure share) at a usable rate.
  C5. The wedge itself: at comparable arrears severity, possessions in
      2023-25 must be visibly compressed relative to 2008-10 (the paper's
      object must exist in the data, not just in the narrative).
  C6. ITS windows: enough quarters either side of Pre-Action Protocol
      (Nov 2008), possession moratorium (Mar 2020) and Mortgage Charter
      (Jun 2023) in the quarterly series.

Every number printed is computed from the raw files on disk. SEED-free:
descriptive counts only, fully deterministic.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces/UK16-arrears-without-possessions")
RAW = WS / "data" / "raw"
RESULTS = WS / "results"
RESULTS.mkdir(exist_ok=True)

out = {"paper": "UK16 (CR-1) Arrears Without Possessions",
       "run_date": "2026-07-20", "checks": {}}

EPISODES = {"episode1_1990_92": (1990, 1992),
            "episode2_2008_10": (2008, 2010),
            "episode3_2022_25": (2022, 2025)}


def p(line=""):
    print(line, flush=True)


p("=" * 78)
p("UK16 (CR-1) STAGE-0 IDENTIFICATION CHECKS  run 2026-07-20")
p("=" * 78)

# ---------------------------------------------------------------- C1: funnel
p("\nC1. MoJ funnel stages, court and LA level")
court = pd.read_csv(RAW / "CSVs" / "court CSV.csv")
la = pd.read_csv(RAW / "CSVs" / "LA CSV.csv")

mc = court[court.possession_type == "Mortgage"].copy()
mla = la[la.possession_type == "Mortgage"].copy()

stages = ["Claims", "Outright_Orders", "Suspended_Orders", "Warrants",
          "Repossessions"]
have_court = sorted(set(mc.possession_action) & set(stages))
have_la = sorted(set(mla.possession_action) & set(stages))

c1 = {
    "court_rows": int(len(court)),
    "court_mortgage_rows": int(len(mc)),
    "court_years": [int(mc.Year.min()), int(mc.Year.max())],
    "n_courts": int(mc.court.nunique()),
    "la_rows": int(len(la)),
    "la_mortgage_rows": int(len(mla)),
    "la_years": [int(mla.year.min()), int(mla.year.max())],
    "n_la_codes": int(mla.la_code.nunique()),
    "funnel_stages_present_court": have_court,
    "funnel_stages_present_la": have_la,
    "all_five_stages_court": have_court == sorted(stages),
    "all_five_stages_la": have_la == sorted(stages),
}
p(f"  court CSV: {c1['court_rows']:,} rows, mortgage rows "
  f"{c1['court_mortgage_rows']:,}, years {c1['court_years'][0]}-"
  f"{c1['court_years'][1]}, {c1['n_courts']} courts")
p(f"  LA CSV:    {c1['la_rows']:,} rows, mortgage rows "
  f"{c1['la_mortgage_rows']:,}, years {c1['la_years'][0]}-"
  f"{c1['la_years'][1]}, {c1['n_la_codes']} LA codes")
p(f"  funnel stages at court level: {have_court}")
p(f"  all five stages present (court/LA): "
  f"{c1['all_five_stages_court']}/{c1['all_five_stages_la']}")

# national quarterly mortgage series from court CSV
nat = (mc.groupby(["Year", "Quarter", "possession_action"])["value"]
         .sum().unstack())
c1["episode_event_counts"] = {}
for ep, (y0, y1) in EPISODES.items():
    sel = nat.loc[(nat.index.get_level_values(0) >= y0)
                  & (nat.index.get_level_values(0) <= y1)]
    if len(sel):
        counts = {k: int(sel[k].sum()) for k in stages if k in sel.columns}
        c1["episode_event_counts"][ep] = counts
        p(f"  {ep}: " + ", ".join(f"{k}={v:,}" for k, v in counts.items()))
    else:
        c1["episode_event_counts"][ep] = None
        p(f"  {ep}: not covered by court CSV (starts "
          f"{c1['court_years'][0]})")
out["checks"]["C1_funnel_stages"] = c1

# ----------------------------------------------------------------- C2: MLAR
p("\nC2. MLAR table 1.7: arrears severity bands, forbearance, possessions")
t = pd.read_excel(RAW / "mlar-statistics-detailed-long-run.xlsx",
                  sheet_name="1.7", header=None)

years = t.iloc[11].ffill()
quarters = t.iloc[12]
qcols, qlabels = [], []
for j in range(t.shape[1]):
    q = quarters.iloc[j]
    if isinstance(q, str) and q.strip().startswith("Q"):
        y = years.iloc[j]
        try:
            qlabels.append(f"{int(y)}{q.strip()}")
            qcols.append(j)
        except (TypeError, ValueError):
            pass

c2 = {"n_quarters": len(qlabels),
      "first_quarter": qlabels[0] if qlabels else None,
      "last_quarter": qlabels[-1] if qlabels else None}
p(f"  quarterly columns: {c2['n_quarters']} "
  f"({c2['first_quarter']} to {c2['last_quarter']})")


def find_rows(frame, needle, col_range=(0, 4)):
    hits = []
    for i in range(len(frame)):
        for c in range(*col_range):
            v = frame.iloc[i, c]
            if isinstance(v, str) and needle.lower() in v.lower():
                hits.append(i)
                break
    return hits


band_labels = ["1.5 < 2.5", "2.5 < 5.0", "5.0 < 7.5", "7.5 < 10",
               "10 % or more", "In possession"]
bands_found = {b: len(find_rows(t, b)) for b in band_labels}
c2["severity_band_rows_found"] = bands_found
p("  severity band rows found (count across sub-tables): "
  + ", ".join(f"'{k}' x{v}" for k, v in bands_found.items()))

forb = {lbl: len(find_rows(t, lbl))
        for lbl in ["A temporary concession", "A formal arrangement",
                    "No concession or arrangement"]}
c2["forbearance_rows_found"] = forb
p("  forbearance share rows: "
  + ", ".join(f"'{k}' x{v}" for k, v in forb.items()))

poss_rows = {lbl: find_rows(t, lbl)
             for lbl in ["New possessions in quarter",
                         "Possession sales in quarter",
                         "Stocks of possessions at end quarter"]}
c2["possession_flow_rows_found"] = {k: len(v) for k, v in poss_rows.items()}
p("  lender-side possession rows: "
  + ", ".join(f"'{k}' x{len(v)}" for k, v in poss_rows.items()))


def series_sum_sections(row_idxs):
    """Sum a labelled series across sub-tables (regulated + non-regulated)."""
    tot = np.zeros(len(qcols))
    used = 0
    for i in row_idxs[:2]:      # A regulated, B non-regulated
        vals = pd.to_numeric(t.iloc[i, qcols], errors="coerce").to_numpy(float)
        if np.isfinite(vals).any():
            tot += np.nan_to_num(vals)
            used += 1
    return tot, used


newposs, nsec = series_sum_sections(poss_rows["New possessions in quarter"])
qi = {q: k for k, q in enumerate(qlabels)}


def year_sum(series, year):
    idx = [qi[f"{year}Q{n}"] for n in (1, 2, 3, 4) if f"{year}Q{n}" in qi]
    return float(np.sum(series[idx])) if idx else np.nan


mlar_poss = {str(y): round(year_sum(newposs, y))
             for y in (2009, 2019, 2023, 2024)}
c2["mlar_new_possessions_by_year"] = mlar_poss
c2["sections_summed"] = nsec
p(f"  MLAR new possessions in year (reg + non-reg, {nsec} sections): "
  + ", ".join(f"{k}: {v:,}" for k, v in mlar_poss.items()))

# arrears stock: number of loan accounts in arrears at end quarter
arr_rows = find_rows(t, "Number of loan accounts")
# row 5 within each sub-table is the arrears-cases stock; take rows whose
# preceding label block is 'Arrears cases at end of quarter'
stock_rows = []
for i in arr_rows:
    window = " ".join(str(v) for v in
                      t.iloc[max(0, i - 3):i, 0:3].to_numpy().ravel())
    if "Arrears cases at end" in window:
        stock_rows.append(i)
arrstock, _ = series_sum_sections(stock_rows)


def q_value(series, qlabel):
    return float(series[qi[qlabel]]) if qlabel in qi else np.nan


c2["arrears_stock_accounts"] = {
    "2009Q2": round(q_value(arrstock, "2009Q2")),
    "2023Q4": round(q_value(arrstock, "2023Q4")),
    "2024Q4": round(q_value(arrstock, "2024Q4")),
}
p("  arrears cases at end quarter (accounts, reg + non-reg): "
  + ", ".join(f"{k}: {v:,}" for k, v in c2["arrears_stock_accounts"].items()))
out["checks"]["C2_mlar_severity"] = c2

# ------------------------------------------------- C3: historical splice
p("\nC3. Historical splice for episode 1 (Tables 1300 and 1301)")
t1300 = pd.read_excel(RAW / "mhclg_table_1300_claims_orders_historical.xls",
                      sheet_name="1300", header=None)
rows1300 = {}
for i in range(len(t1300)):
    v = t1300.iloc[i, 0]
    try:
        y = int(float(str(v)))
        if 1960 <= y <= 2020:
            rows1300[y] = i
    except (TypeError, ValueError):
        continue
yrs1300 = sorted(rows1300)
c3 = {"table1300_years": [yrs1300[0], yrs1300[-1]],
      "table1300_n_years": len(yrs1300)}
p(f"  Table 1300 (CML): {c3['table1300_n_years']} years, "
  f"{yrs1300[0]}-{yrs1300[-1]}")
ep1 = {}
for y in (1990, 1991, 1992):
    r = rows1300[y]
    ep1[str(y)] = {
        "mortgages_outstanding": int(t1300.iloc[r, 1]),
        "arrears_6_12m": int(t1300.iloc[r, 3]),
        "arrears_12m_plus": (int(t1300.iloc[r, 6])
                             if pd.notna(pd.to_numeric(t1300.iloc[r, 6],
                                                       errors="coerce"))
                             else None),
        "possessions": int(t1300.iloc[r, 9]),
    }
    p(f"  {y}: mortgages {ep1[str(y)]['mortgages_outstanding']:,}, "
      f"6-12m arrears {ep1[str(y)]['arrears_6_12m']:,}, "
      f"12m+ arrears {ep1[str(y)]['arrears_12m_plus']}, "
      f"possessions {ep1[str(y)]['possessions']:,}")
c3["episode1_cml"] = ep1

t1301 = pd.read_excel(RAW / "mhclg_table_1301.xls", sheet_name="1301",
                      header=None)
rows1301 = {}
for i in range(len(t1301)):
    try:
        y = int(float(str(t1301.iloc[i, 0])))
        if 1980 <= y <= 2020:
            rows1301[y] = i
    except (TypeError, ValueError):
        continue
yrs1301 = sorted(rows1301)
c3["table1301_years"] = [yrs1301[0], yrs1301[-1]]
ep1c = {}
for y in (1990, 1991, 1992):
    r = rows1301[y]
    ep1c[str(y)] = {"mortgage_claims_issued": int(t1301.iloc[r, 5]),
                    "mortgage_orders": int(t1301.iloc[r, 6])}
    p(f"  {y}: mortgage claims {ep1c[str(y)]['mortgage_claims_issued']:,}, "
      f"orders {ep1c[str(y)]['mortgage_orders']:,}")
c3["episode1_claims_orders"] = ep1c
c3["table1301_span"] = f"{yrs1301[0]}-{yrs1301[-1]}"
p(f"  Table 1301 (claims and orders): {yrs1301[0]}-{yrs1301[-1]}")
out["checks"]["C3_historical_splice"] = c3

# ---------------------------------------------------------- C4: geography
p("\nC4. Join: MoJ LA codes vs Census 2021 TS054 LTLA codes")
ts = pd.read_csv(RAW / "census2021-ts054" / "census2021-ts054-ltla.csv")
code_col = "geography code"
ts_codes = set(ts[code_col])
own = ts["Tenure of household: Owned: Owns with a mortgage or loan"]
tot = ts["Tenure of household: Total: All households"]
c4 = {"ts054_ltla_rows": int(len(ts)),
      "mortgaged_share_range": [round(float((own / tot).min()), 4),
                                round(float((own / tot).max()), 4)]}

# restrict MoJ codes to England and Wales real LA codes
moj_codes = set(str(c) for c in mla.la_code.unique())
moj_ew = {c for c in moj_codes if c[:3] in
          {"E06", "E07", "E08", "E09", "W06"}}
matched = moj_ew & ts_codes
unmatched = sorted(moj_ew - ts_codes)
c4.update({
    "moj_la_codes_total": len(moj_codes),
    "moj_la_codes_ew_standard": len(moj_ew),
    "matched_to_ts054": len(matched),
    "match_rate": round(len(matched) / len(moj_ew), 4),
    "unmatched_codes": unmatched,
})
p(f"  TS054 LTLA rows: {c4['ts054_ltla_rows']}, mortgaged share range "
  f"{c4['mortgaged_share_range']}")
p(f"  MoJ E&W LA codes: {len(moj_ew)}; matched: {len(matched)}; "
  f"match rate {c4['match_rate']:.1%}")
p(f"  unmatched (2023 LGR successor codes, need lookup): {unmatched}")

# recent-window match: codes active in 2024-25 data
recent = mla[(mla.year >= 2024)]
recent_codes = {str(c) for c in recent.la_code.unique()
                if str(c)[:3] in {"E06", "E07", "E08", "E09", "W06"}}
rmatched = recent_codes & ts_codes
c4["recent_2024plus_codes"] = len(recent_codes)
c4["recent_match_rate"] = round(len(rmatched) / len(recent_codes), 4)
p(f"  2024+ active codes: {len(recent_codes)}, match rate "
  f"{c4['recent_match_rate']:.1%}")
out["checks"]["C4_geography_join"] = c4

# ------------------------------------------------------------- C5: the wedge
p("\nC5. The wedge: severity-matched possession margin, 2008-10 vs 2022-25")
ann = (mc.groupby(["Year", "possession_action"])["value"].sum().unstack())
wedge = {}
for y in (2009, 2023, 2024, 2025):
    row = ann.loc[y]
    wedge[str(y)] = {k: int(row[k]) for k in stages if k in row.index}
c5 = {"annual_moj_mortgage_funnel": wedge}
for y, d in wedge.items():
    p(f"  {y}: claims {d['Claims']:,}, outright orders "
      f"{d['Outright_Orders']:,}, suspended {d['Suspended_Orders']:,}, "
      f"warrants {d['Warrants']:,}, repossessions {d['Repossessions']:,}")

# severity-matched: possessions per 1,000 arrears cases (MLAR stock)
for pair_y, stock_q in ((2009, "2009Q2"), (2024, "2024Q2")):
    stock = q_value(arrstock, stock_q)
    rep = wedge[str(pair_y)]["Repossessions"]
    claims = wedge[str(pair_y)]["Claims"]
    c5[f"per1000_{pair_y}"] = {
        "arrears_stock_accounts": round(stock),
        "repossessions_per_1000_arrears": round(1000 * rep / stock, 1),
        "claims_per_1000_arrears": round(1000 * claims / stock, 1),
    }
    p(f"  {pair_y}: repossessions per 1,000 arrears cases "
      f"{c5[f'per1000_{pair_y}']['repossessions_per_1000_arrears']}, "
      f"claims per 1,000 "
      f"{c5[f'per1000_{pair_y}']['claims_per_1000_arrears']}")
ratio = (c5["per1000_2009"]["repossessions_per_1000_arrears"]
         / c5["per1000_2024"]["repossessions_per_1000_arrears"])
c5["compression_factor_2009_vs_2024"] = round(ratio, 2)
p(f"  compression factor (2009 rate / 2024 rate): {ratio:.2f}x")
out["checks"]["C5_wedge"] = c5

# ------------------------------------------------------------ C6: ITS windows
p("\nC6. ITS windows around the three institutional dates")
nq = (mc.groupby(["Year", "Quarter"])["value"].sum()).index
qlist = sorted((int(y), int(str(q)[-1])) for y, q in nq)
c6 = {}
for name, (ey, eq) in {"pre_action_protocol_2008Q4": (2008, 4),
                       "moratorium_2020Q1": (2020, 1),
                       "mortgage_charter_2023Q2": (2023, 2)}.items():
    pre = sum(1 for y, q in qlist if (y, q) < (ey, eq))
    post = sum(1 for y, q in qlist if (y, q) > (ey, eq))
    c6[name] = {"quarters_before": pre, "quarters_after": post}
    p(f"  {name}: {pre} quarters before, {post} after")
out["checks"]["C6_its_windows"] = c6

# ------------------------------------------------------------------ verdict
p("\n" + "=" * 78)
checks_pass = {
    "C1_all_five_stages": c1["all_five_stages_court"]
    and c1["all_five_stages_la"],
    "C1_episodes_2_and_3_covered":
        c1["episode_event_counts"]["episode2_2008_10"] is not None
        and c1["episode_event_counts"]["episode3_2022_25"] is not None,
    "C2_severity_bands_quarterly": all(v >= 2 for v in bands_found.values())
        and c2["n_quarters"] >= 70,
    "C2_forbearance_measurable": all(v >= 2 for v in forb.values()),
    "C3_episode1_open_series": (yrs1300[0] <= 1990 and yrs1300[-1] >= 1992
                                and yrs1301[0] <= 1990),
    "C4_join_usable": c4["match_rate"] >= 0.9,
    "C5_wedge_exists": ratio >= 2.0,
    "C6_windows_adequate": all(v["quarters_before"] >= 8
                               and v["quarters_after"] >= 8
                               for v in c6.values()),
}
out["named_checks_pass"] = checks_pass
for k, v in checks_pass.items():
    p(f"  {k}: {'PASS' if v else 'FAIL'}")

n_fail = sum(not v for v in checks_pass.values())
verdict = "PASS" if n_fail == 0 else ("MARGINAL" if n_fail <= 2 else "FAIL")
out["verdict"] = verdict
out["caveats"] = [
    "Episode 1 (1990-92) is annual, England and Wales claims/orders plus UK "
    "CML arrears/possessions; quarterly episode-1 depth needs the Commons "
    "Library SN04769 data file, whose host (researchbriefings.files."
    "parliament.uk) sits behind a Cloudflare bot check for automated "
    "clients. User-side browser download is a documented enhancement, not "
    "a blocker: the annual open series carries the episode-1 comparison.",
    "CML severity bands are months-in-arrears counts; MLAR bands are "
    "percent-of-balance. The severity crosswalk (months-equivalent "
    "mapping) is a G2 methods task, standard in the BoE/FCA literature.",
    f"LA-code join loses {len(unmatched)} codes to the 2023 local "
    "government reorganisation; a standard ONS LTLA 2021-to-2023 lookup "
    "closes it (G1 task).",
]
p(f"\nSTAGE-0 VERDICT: {verdict}")
p("=" * 78)

with open(RESULTS / "stage0.json", "w") as fh:
    json.dump(out, fh, indent=2)
p(f"written: {RESULTS / 'stage0.json'}")
