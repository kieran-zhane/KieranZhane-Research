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

O4.8 gate additions (2026-07-22), attacking the checks above rather than
restating them:
  C7. Scope robustness of the wedge. The C5 headline divides an England and
      Wales court numerator by a UK MLAR denominator. C7 recomputes the
      compression factor over every defensible numerator (MoJ court
      repossessions, MLAR lender new possessions), denominator (Q2 stock,
      mean of four quarters) and comparison year, and reports the range.
  C8. Power for RQ2. The Charter ITS post-window is the thinnest in the
      design, so C8 reports the minimum detectable level shift in the
      claims-to-arrears ratio on the quarters actually available.
  C9. Join closure. C4 measures the raw match rate; C9 asks whether the
      residual is actually closable, and what a naive join would cost.
  C10. Court-panel thinness for RQ3 small-count inference.

Every number printed is computed from the raw files on disk. No sampling is
used anywhere, so the run is fully deterministic; SEED is set for form.
"""

import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces/UK16-arrears-without-possessions")
RAW = WS / "data" / "raw"
RESULTS = WS / "results"
RESULTS.mkdir(exist_ok=True)

out = {"paper": "UK16 (CR-1) Arrears Without Possessions",
       "run_date": "2026-07-22",
       "first_run_date": "2026-07-20",
       "provenance": "C1-C6 first run 2026-07-20; re-run and reproduced "
                     "bit-identical by the O4.8 gate on 2026-07-22, which "
                     "added C7-C10 and corrected the headline compression "
                     "figure to a scope-explicit range.",
       "seed": SEED,
       "checks": {}}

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


_FOOTNOTE = re.compile(r"^\s*\([a-z]\)\s*")
_recovered_cells = []


def mlar_row(i):
    """Quarterly values of MLAR row i as floats.

    FCA publishes some cells with a footnote marker glued to the number, e.g.
    '(a)      131507' at 2015 Q1 in the regulated arrears-stock row. A plain
    pd.to_numeric turns those into NaN, and a nan_to_num sum then silently
    reports the cell as zero, which understated the 2015 Q1 arrears stock by
    62%. Strip the marker and keep the number; record every recovery.
    """
    out_vals = np.zeros(len(qcols))
    for k, c in enumerate(qcols):
        v = t.iloc[i, c]
        if isinstance(v, str):
            stripped = _FOOTNOTE.sub("", v.strip()).replace(",", "")
            num = pd.to_numeric(stripped, errors="coerce")
            if pd.notna(num):
                _recovered_cells.append((int(i), qlabels[k], v.strip()))
                out_vals[k] = float(num)
        else:
            num = pd.to_numeric(v, errors="coerce")
            if pd.notna(num):
                out_vals[k] = float(num)
    return out_vals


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
    """Total UK series for a labelled MLAR row.

    Table 1.7 repeats every series three times: A regulated, B non-regulated,
    C the published total. Prefer C, and cross-check it against A + B so a
    parsing fault in either section cannot pass unnoticed.
    """
    a = mlar_row(row_idxs[0])
    b = mlar_row(row_idxs[1])
    used = 2
    if len(row_idxs) >= 3:
        published = mlar_row(row_idxs[2])
        if not np.allclose(a + b, published, atol=0.5):
            bad = [qlabels[k] for k in range(len(qcols))
                   if abs((a + b)[k] - published[k]) > 0.5]
            p(f"    WARNING rows {row_idxs[:3]}: A+B != published total at "
              f"{bad}")
        return published, 3
    return a + b, used


newposs, nsec = series_sum_sections(poss_rows["New possessions in quarter"])
qi = {q: k for k, q in enumerate(qlabels)}


def year_sum(series, year):
    idx = [qi[f"{year}Q{n}"] for n in (1, 2, 3, 4) if f"{year}Q{n}" in qi]
    return float(np.sum(series[idx])) if idx else np.nan


mlar_poss = {str(y): round(year_sum(newposs, y))
             for y in (2009, 2019, 2023, 2024, 2025)}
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

# -------------------------------------------- C7: scope robustness of C5
p("\nC7. Scope robustness: the compression factor under every reasonable "
  "numerator, denominator and comparison year")

# First, prove the section arithmetic used throughout C2/C5 is not double
# counting: MLAR table 1.7 repeats each series three times (A regulated,
# B non-regulated, C total). Summing the first two must equal the third.
_row_vals = mlar_row

npr = poss_rows["New possessions in quarter"]
sec_a, sec_b, sec_tot = (_row_vals(npr[0]), _row_vals(npr[1]),
                         _row_vals(npr[2]))
section_check = bool(np.allclose(sec_a + sec_b, sec_tot, atol=1e-6))
p(f"  MLAR section arithmetic (A + B == published total): {section_check}")

stock_tot = _row_vals(stock_rows[2])
stock_check = bool(np.allclose(_row_vals(stock_rows[0])
                               + _row_vals(stock_rows[1]),
                               stock_tot, atol=1e-6))
p(f"  same check on the arrears-stock rows: {stock_check}")


def mean4(series, year):
    idx = [qi[f"{year}Q{n}"] for n in (1, 2, 3, 4) if f"{year}Q{n}" in qi]
    return float(np.mean([series[k] for k in idx])) if idx else np.nan


uniq_recovered = sorted(set(_recovered_cells))
c7 = {"mlar_section_arithmetic_ok": section_check,
      "stock_section_arithmetic_ok": stock_check,
      "footnoted_cells_recovered": [{"row": r, "quarter": q, "raw": v}
                                    for r, q, v in uniq_recovered],
      "n_footnoted_cells_recovered": len(uniq_recovered),
      "cells": {}, "rates": {}}
p(f"  footnote-marked numeric cells recovered by the parser: "
  f"{len(uniq_recovered)} -> {[(q, v) for _, q, v in uniq_recovered]}")
NUMERATORS = {
    "MoJ_court_repossessions_EW": lambda y: float(ann.loc[y, "Repossessions"]),
    "MLAR_lender_new_possessions_UK": lambda y: year_sum(newposs, y),
}
DENOMINATORS = {
    "Q2_stock": lambda y: q_value(arrstock, f"{y}Q2"),
    "mean_4Q_stock": lambda y: mean4(arrstock, y),
}
COMPARE_YEARS = (2023, 2024, 2025)
for nname, nfn in NUMERATORS.items():
    for dname, dfn in DENOMINATORS.items():
        rates = {y: 1000 * nfn(y) / dfn(y) for y in (2009,) + COMPARE_YEARS}
        c7["rates"][f"{nname}|{dname}"] = {str(y): round(v, 1)
                                           for y, v in rates.items()}
        for y in COMPARE_YEARS:
            c7["cells"][f"{nname}|{dname}|2009_vs_{y}"] = round(
                rates[2009] / rates[y], 2)
        p(f"  {nname} / {dname}: "
          + ", ".join(f"{y}={rates[y]:.1f}/1000" for y in (2009,) + COMPARE_YEARS))
        p("      ratios vs 2009: "
          + ", ".join(f"{y}={rates[2009]/rates[y]:.2f}x" for y in COMPARE_YEARS))

cellvals = list(c7["cells"].values())
c7["compression_min"] = min(cellvals)
c7["compression_max"] = max(cellvals)
c7["headline_published_2026_07_20"] = c5["compression_factor_2009_vs_2024"]
c7["scope_consistent_preferred"] = c7["cells"][
    "MLAR_lender_new_possessions_UK|Q2_stock|2009_vs_2024"]
c7["latest_year_scope_consistent"] = c7["cells"][
    "MLAR_lender_new_possessions_UK|Q2_stock|2009_vs_2025"]
c7["all_cells_exceed_2x"] = bool(min(cellvals) >= 2.0)
p(f"  compression factor RANGE across {len(cellvals)} cells: "
  f"{c7['compression_min']:.2f}x to {c7['compression_max']:.2f}x")
p(f"  scope-consistent (MLAR over MLAR, 2024): "
  f"{c7['scope_consistent_preferred']:.2f}x; same for 2025: "
  f"{c7['latest_year_scope_consistent']:.2f}x")
p(f"  every cell exceeds 2x (the wedge is not an artefact of scope choice): "
  f"{c7['all_cells_exceed_2x']}")
out["checks"]["C7_scope_robustness"] = c7

# ------------------------------------------------- C8: RQ2 power (Charter)
p("\nC8. RQ2 power: minimum detectable Charter effect on claims per 1,000 "
  "arrears cases")
qlab_court = [f"{int(y)}{qq}" for y, qq in
              mc.groupby(["Year", "Quarter"])["value"].sum().index]
claims_q = pd.Series(nat["Claims"].to_numpy(), index=qlab_court)
ratio_q = pd.Series({k: 1000 * claims_q[k] / q_value(arrstock, k)
                     for k in claims_q.index if k in qi})
COVID_Q = ["2020Q2", "2020Q3", "2020Q4", "2021Q1", "2021Q2"]
pre_q = [k for k in ratio_q.index
         if "2013Q1" <= k <= "2023Q1" and k not in COVID_Q]
post_q = [k for k in ratio_q.index if k >= "2023Q3"]
xx = np.arange(len(pre_q), dtype=float)
slope, intercept = np.polyfit(xx, ratio_q[pre_q].to_numpy(), 1)
resid_sd = float((ratio_q[pre_q].to_numpy()
                  - (intercept + slope * xx)).std(ddof=2))
n_post = len(post_q)
mde = 2.802 * resid_sd / np.sqrt(n_post)     # 80% power, two-sided 5%
pre_mean = float(ratio_q[pre_q].mean())
c8 = {
    "outcome": "MoJ mortgage claims per 1,000 MLAR arrears cases, quarterly",
    "pre_window": [pre_q[0], pre_q[-1]],
    "pre_quarters_used": len(pre_q),
    "covid_quarters_excluded": COVID_Q,
    "pre_mean": round(pre_mean, 1),
    "pre_trend_per_quarter": round(float(slope), 3),
    "detrended_residual_sd": round(resid_sd, 2),
    "post_window": [post_q[0], post_q[-1]],
    "post_quarters": n_post,
    "post_mean": round(float(ratio_q[post_q].mean()), 1),
    "mde_level_shift_abs": round(float(mde), 2),
    "mde_level_shift_pct_of_pre_mean": round(float(100 * mde / pre_mean), 1),
}
p(f"  pre-window {pre_q[0]}-{pre_q[-1]} ({len(pre_q)} quarters, COVID "
  f"dropped): mean {pre_mean:.1f}, trend {slope:+.2f}/qtr, detrended sd "
  f"{resid_sd:.2f}")
p(f"  post-Charter {post_q[0]}-{post_q[-1]} ({n_post} quarters): mean "
  f"{c8['post_mean']:.1f}")
p(f"  MDE (80% power, two-sided 5%, level shift): {mde:.2f} claims per 1,000 "
  f"arrears cases = {c8['mde_level_shift_pct_of_pre_mean']:.1f}% of the "
  f"pre-Charter mean")
out["checks"]["C8_rq2_power"] = c8

# ------------------------------------------------------- C9: join closure
p("\nC9. Join closure: is the C4 residual actually closable, and what does a "
  "naive join cost?")
LGR_2023 = {   # 2023 local government reorganisation, successor: predecessors
    "E06000063": ["E07000026", "E07000028", "E07000029"],
    "E06000064": ["E07000027", "E07000030", "E07000031"],
    "E06000065": ["E07000163", "E07000164", "E07000165", "E07000166",
                  "E07000167", "E07000168", "E07000169"],
    "E06000066": ["E07000187", "E07000188", "E07000189", "E07000246"],
}
RECODE_2025 = {"E08000038": "E08000016",     # Barnsley
               "E08000039": "E08000019"}     # Sheffield
orphan_ts = sorted(ts_codes - recent_codes)
lgr_ok = {s: all(pcode in ts_codes for pcode in ps)
          for s, ps in LGR_2023.items()}
recode_ok = {s: d in ts_codes for s, d in RECODE_2025.items()}
consumed = {pcode for ps in LGR_2023.values() for pcode in ps}
c9 = {
    "orphan_ts054_codes_absent_from_moj_2024plus": orphan_ts,
    "n_orphan_ts054": len(orphan_ts),
    "lgr_successors_closable": lgr_ok,
    "recode_successors_closable": recode_ok,
    "orphans_consumed_exactly_by_lgr_crosswalk":
        bool(consumed == set(orphan_ts)),
}
closed = sum(lgr_ok.values()) + sum(recode_ok.values())
c9["codes_closed"] = closed
c9["effective_2024plus_join_rate"] = round(
    (len(recent_codes & ts_codes) + closed) / len(recent_codes), 4)
p(f"  TS054 LTLAs absent from MoJ 2024+: {len(orphan_ts)}")
p(f"  the 4 LGR successors' predecessor sets consume those orphans exactly: "
  f"{c9['orphans_consumed_exactly_by_lgr_crosswalk']}")
p(f"  2025 re-codings resolvable (Barnsley, Sheffield): {recode_ok}")
p(f"  effective 2024+ join rate after the crosswalk: "
  f"{c9['effective_2024plus_join_rate']:.1%}")

# cost of a naive join: the 2025 re-coded rows are silently dropped
naive_cost = {}
for newc, oldc in RECODE_2025.items():
    a = float(mla[(mla.la_code == newc) & (mla.year == 2025)
                  & (mla.possession_action == "Claims")].value.sum())
    b = float(mla[(mla.la_code == oldc) & (mla.year == 2025)
                  & (mla.possession_action == "Claims")].value.sum())
    naive_cost[newc] = {"successor_code_claims_2025": round(a),
                        "legacy_code_claims_2025": round(b),
                        "authority_total_2025": round(a + b),
                        "pct_lost_by_naive_join": round(100 * a / (a + b), 1)}
    p(f"  {newc}: 2025 claims split {b:,.0f} on the legacy code and "
      f"{a:,.0f} on the successor; a naive join undercounts that authority "
      f"by {100 * a / (a + b):.1f}% in 2025")
c9["naive_join_cost_2025_recodes"] = naive_cost
tot24 = float(mla[(mla.year >= 2024)
                  & (mla.possession_action == "Claims")].value.sum())
lost24 = float(mla[(mla.year >= 2024)
                   & (mla.la_code.isin(RECODE_2025))
                   & (mla.possession_action == "Claims")].value.sum())
c9["naive_join_national_claims_loss_pct_2024plus"] = round(
    100 * lost24 / tot24, 2)
p(f"  nationally that is {lost24:,.0f} of {tot24:,.0f} 2024+ mortgage claims "
  f"({100 * lost24 / tot24:.2f}%): immaterial in aggregate, material for "
  f"two authorities")
out["checks"]["C9_join_closure"] = c9

# --------------------------------------------- C10: court-panel thinness
p("\nC10. Court-panel thinness for RQ3")
ep3 = mc[(mc.Year >= 2022) & (mc.Year <= 2025)
         & (mc.possession_action == "Repossessions")]
byc = ep3.groupby("court")["value"].sum()
active = byc[byc > 0]
c10 = {
    "courts_total": int(mc.court.nunique()),
    "courts_with_any_repossession_2022_25": int((byc > 0).sum()),
    "median_repossessions_per_active_court": float(active.median()),
    "q1_repossessions_per_active_court": float(active.quantile(0.25)),
    "q3_repossessions_per_active_court": float(active.quantile(0.75)),
    "active_courts_under_10_events": int((active < 10).sum()),
}
p(f"  {c10['courts_with_any_repossession_2022_25']} of "
  f"{c10['courts_total']} courts record a mortgage repossession in 2022-25")
p(f"  per active court: median {c10['median_repossessions_per_active_court']:.0f}, "
  f"IQR {c10['q1_repossessions_per_active_court']:.0f}-"
  f"{c10['q3_repossessions_per_active_court']:.0f}; "
  f"{c10['active_courts_under_10_events']} active courts under 10 events")
out["checks"]["C10_court_panel"] = c10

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
    "C7_wedge_survives_every_scope_choice": c7["all_cells_exceed_2x"]
    and section_check and stock_check,
    "C9_join_closable": c9["effective_2024plus_join_rate"] >= 0.99,
    "C10_court_panel_usable":
        c10["courts_with_any_repossession_2022_25"] >= 100,
}
# C8 is a power measurement, not a pass/fail gate: it is reported, and it
# sets RQ2's marginal status rather than the paper's verdict.
marginal_flags = {
    "C8_rq2_underpowered_for_small_effects":
        c8["mde_level_shift_pct_of_pre_mean"] > 15.0,
    "C5_headline_was_scope_inconsistent": True,
    "C7_compression_factor_is_a_range_not_a_point":
        (c7["compression_max"] - c7["compression_min"]) > 1.0,
    "C7_wedge_narrowing_in_latest_year":
        c7["latest_year_scope_consistent"] < c7["scope_consistent_preferred"],
}
out["marginal_flags"] = marginal_flags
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
    f"LA-code join loses {len(unmatched)} codes across the full window to "
    "the 2023 local government reorganisation and the 2025 Barnsley and "
    "Sheffield re-codings. C9 shows the 2024+ residual closes to "
    f"{c9['effective_2024plus_join_rate']:.1%} with a standard ONS "
    "crosswalk, and quantifies what a naive join would cost.",
    "CORRECTION to the 2026-07-20 run: the retired 4.49x headline compression "
    "factor divides England and Wales court repossessions by UK MLAR "
    "arrears cases. C7 recomputes it across scopes and years: the factor "
    f"ranges {c7['compression_min']:.2f}x to {c7['compression_max']:.2f}x, "
    "and the scope-consistent MLAR-over-MLAR figure is "
    f"{c7['scope_consistent_preferred']:.2f}x for 2024. The wedge is real "
    "in every cell, but it must be quoted as a range with its scope named, "
    "never as a bare 4.49x, which is retired.",
    f"The wedge is narrowing: the scope-consistent factor falls from "
    f"{c7['scope_consistent_preferred']:.2f}x (2024) to "
    f"{c7['latest_year_scope_consistent']:.2f}x (2025). The paper must "
    "date its headline, because the phenomenon is still moving.",
    f"RQ2 is the weak arm. On {c8['post_quarters']} post-Charter quarters "
    f"the ITS can only detect a level shift of "
    f"{c8['mde_level_shift_pct_of_pre_mean']:.1f}% of the pre-Charter "
    "claims-to-arrears mean or larger. A modest genuine diversion would "
    "return a null, so RQ2 must be reported with this MDE attached.",
]
p("\nMarginal flags (reported, not verdict-changing):")
for k, v in marginal_flags.items():
    p(f"  {k}: {v}")
p(f"\nSTAGE-0 VERDICT: {verdict}")
p("=" * 78)

with open(RESULTS / "stage0.json", "w") as fh:
    json.dump(out, fh, indent=2)
p(f"written: {RESULTS / 'stage0.json'}")
