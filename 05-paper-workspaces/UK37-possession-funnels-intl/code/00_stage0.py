"""UK-37 Stage-0 gate: default without dispossession, four legal systems.

Runs the five named identification checks on real downloaded data:

  1. Ireland: CBI Residential Mortgage Arrears and Repossessions open CSV
     (including the over-720-day buckets and their 2019Q3 re-bucketing) and
     Courts Service possession-proceedings counts; coverage and definitional
     continuity.
  2. Spain: INE Estadistica sobre Ejecuciones Hipotecarias and the CGPJ
     crisis-series workbook (ejecuciones presented from 2007T1, lanzamientos
     by originating procedure from 2013T1); the 2013-2014 definitional
     breaks located in the data.
  3. US: judicial versus non-judicial state classification joined to the
     on-disk Freddie SFLLD sample's severe-delinquency and disposition
     fields; FHFA Foreclosure Prevention aggregates (PDF) probed.
  4. England and Wales anchor: UK-16's computed outputs and raw series.
  5. The four-system annual funnel table (arrears stock, enforcement start,
     completed dispossession) at the common annual grain, scope caveats
     recorded beside every cell family.

Every number printed below is computed from files on disk. SEED=0 (no
stochastic steps in this gate). Output: results/stage0.json and the funnel
table data/processed/stage0_funnel_annual.csv.
"""

import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces/UK37-possession-funnels-intl")
RAW = WS / "data" / "raw"
PROC = WS / "data" / "processed"
RESULTS = WS / "results"
SHARED = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
              "Summer 2026 Research/05-paper-workspaces/_shared-credit-data")
FREDDIE_PARTS = SHARED / "data" / "processed" / "freddie_sample_parts"
UK16 = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
            "Summer 2026 Research/05-paper-workspaces/UK16-arrears-without-possessions")

OUT = {"script": "00_stage0.py", "seed": SEED, "run_date": "2026-07-23",
       "checks": {}}


def sha16(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def hdr(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ========================================================================= #
# CHECK 1 - IRELAND                                                         #
# ========================================================================= #
hdr("CHECK 1a  Ireland: CBI Residential Mortgage Arrears and Repossessions")

cbi_path = RAW / "moa-open-data.csv"
cbi = pd.read_csv(cbi_path, encoding="cp1252")
cbi.columns = [c.strip() for c in cbi.columns]
cbi["date"] = pd.to_datetime(cbi["Reporting Date"], dayfirst=True)


def _num(col: pd.Series) -> pd.Series:
    """CBI publishes later vintages with comma thousands separators."""
    return pd.to_numeric(col.astype(str).str.replace(",", "", regex=False)
                         .str.strip(), errors="coerce")


# value: count rows carry Number of Accounts; monetary rows carry Observation
cbi["n_accounts"] = _num(cbi["Number of Accounts"])
cbi["obs"] = _num(cbi["Observation"])
cbi["quarter"] = cbi["date"].dt.to_period("Q").astype(str)

q_all = sorted(cbi["quarter"].unique())
print(f"file: {cbi_path.name}  bytes={cbi_path.stat().st_size:,}  sha256[:16]={sha16(cbi_path)}")
print(f"rows={len(cbi):,}  quarters={len(q_all)}  {q_all[0]} -> {q_all[-1]}")
print(f"entity groups: {sorted(cbi['Entity Group'].unique())}  "
      f"formats: {sorted(cbi['Format'].unique())}")

# quarterly gap check
periods = pd.PeriodIndex(sorted(cbi["date"].dt.to_period("Q").unique()), freq="Q")
expected = pd.period_range(periods[0], periods[-1], freq="Q")
gaps = [str(p) for p in expected if p not in set(periods)]
print(f"gap quarters in coverage: {gaps if gaps else 'none'}")


def cbi_series(row_label: str, formats=("PDH", "BTL")) -> pd.Series:
    """Sum of Number-of-Accounts across Banks+Non-Banks and given formats."""
    m = (cbi["Row"] == row_label) & (cbi["Format"].isin(formats)) \
        & cbi["n_accounts"].notna()
    sub = cbi[m]
    return sub.groupby("quarter")["n_accounts"].sum(min_count=1)


# cell-contribution audit (Banks/Non-Banks x PDH/BTL = 4 cells when complete)
_m = (cbi["Row"] == "Arrears: Total mortgage accounts in arrears") \
     & cbi["n_accounts"].notna()
_cells = cbi[_m].groupby("quarter").size()
partial_quarters = [q for q, n in _cells.items() if n < 4]
latest_complete = max(q for q, n in _cells.items() if n == 4)
print(f"arrears-total cell audit: quarters with fewer than 4 reporting cells: "
      f"{partial_quarters if partial_quarters else 'none'}")
print(f"latest complete quarter: {latest_complete} "
      f"(2026Q1 is a partial vintage in the open CSV: Banks PDH block absent)")


LBL = {
    "arrears_total": "Arrears: Total mortgage accounts in arrears",
    "arrears_le90": "Arrears: Total mortgage accounts in arrears - up to 90 days",
    "arrears_91_180": "Arrears: Total mortgage accounts in arrears - 91 to 180 days",
    "arrears_gt180": "Arrears: Total mortgage accounts in arrears - over 180 days",
    "arrears_gt720_old": "Arrears: Total mortgage accounts in arrears - over 720 days (2 YRS)",
    "arrears_2_5": "Arrears: Total mortgage accounts in arrears - 2 to 5 yrs",
    "arrears_5_10": "Arrears: Total mortgage accounts in arrears - 5 to 10 yrs",
    "arrears_gt10": "Arrears: Total mortgage accounts in arrears - over 10 yrs",
    "legal_in_progress": "Legal Proceedings In Progress",
    "repo_on_order": "Repossessions: properties repossessed on foot of an order",
    "repo_voluntary": "Repossessions: properties voluntarily surrendered/abandoned",
    "repo_disposed": "Repossessions: properties disposed",
    "outstanding": "Outstanding Mortgages: Total mortgage loan accounts outstanding",
}
S = {k: cbi_series(v) for k, v in LBL.items()}

# field-population history (the section 3m discipline): first/last quarter per field
print("\nfield-population history (first -> last quarter with data):")
fp = {}
for k, s in S.items():
    s2 = s.dropna()
    fp[k] = {"first": s2.index.min() if len(s2) else None,
             "last": s2.index.max() if len(s2) else None,
             "n_quarters": int(len(s2))}
    print(f"  {k:22s} {fp[k]['first']} -> {fp[k]['last']}  ({fp[k]['n_quarters']} q)")

# over-720-day continuity: direct bucket 2012Q3-2019Q2, then 2-5 + 5-10 + >10
gt720_new = (S["arrears_2_5"].add(S["arrears_5_10"], fill_value=np.nan)
             .add(S["arrears_gt10"], fill_value=np.nan))
splice_old_last = S["arrears_gt720_old"].dropna()
splice_new_first = gt720_new.dropna()
old_end, new_start = splice_old_last.index.max(), splice_new_first.index.min()
v_old = float(splice_old_last.loc[old_end])
v_new = float(splice_new_first.loc[new_start])
jump_pct = 100.0 * (v_new - v_old) / v_old
print(f"\nover-720-day continuity: direct bucket ends {old_end} at {v_old:,.0f} accounts;")
print(f"  finer-bucket sum starts {new_start} at {v_new:,.0f}; step = {jump_pct:+.1f}% across the boundary")

gt720 = pd.concat([S["arrears_gt720_old"].dropna(),
                   gt720_new.dropna()]).sort_index()
gt720 = gt720[~gt720.index.duplicated(keep="first")]
gt90 = (S["arrears_total"] - S["arrears_le90"]).dropna()

latest = latest_complete
ie_latest = {
    "quarter": latest,
    "outstanding": float(S["outstanding"].get(latest, np.nan)),
    "arrears_total": float(S["arrears_total"].get(latest, np.nan)),
    "arrears_gt90": float(gt90.get(latest, np.nan)),
    "arrears_gt720": float(gt720.get(latest, np.nan)),
    "legal_in_progress": float(S["legal_in_progress"].get(latest, np.nan)),
}
print(f"\nlatest complete quarter {latest} (PDH+BTL, banks+non-banks):")
for k, v in ie_latest.items():
    if k != "quarter":
        print(f"  {k:20s} {v:,.0f}")

# annual flows: repossessions
ie_annual = pd.DataFrame({
    "repo_on_order": S["repo_on_order"], "repo_voluntary": S["repo_voluntary"]})
ie_annual["year"] = ie_annual.index.str[:4].astype(int)
ie_flow = ie_annual.groupby("year").sum(min_count=4)  # require full 4 quarters
ie_stock = pd.DataFrame({"gt90": gt90, "gt720": gt720,
                         "legal": S["legal_in_progress"]})
ie_stock = ie_stock[ie_stock.index.str.endswith("Q4")]
ie_stock.index = ie_stock.index.str[:4].astype(int)

print("\nIreland annual funnel slice (PDH+BTL):")
print(f"  {'year':>5} {'gt90 stock Q4':>14} {'gt720 stock Q4':>15} "
      f"{'legal stock Q4':>15} {'repo order':>11} {'repo total':>11}")
for y in range(2010, 2026):
    g9 = ie_stock["gt90"].get(y, np.nan)
    g7 = ie_stock["gt720"].get(y, np.nan)
    lg = ie_stock["legal"].get(y, np.nan)
    ro = ie_flow["repo_on_order"].get(y, np.nan)
    rt = (ie_flow["repo_on_order"].get(y, np.nan)
          + ie_flow["repo_voluntary"].get(y, np.nan))
    print(f"  {y:>5} {g9:>14,.0f} {g7:>15,.0f} {lg:>15,.0f} {ro:>11,.0f} {rt:>11,.0f}")

OUT["checks"]["ireland_cbi"] = {
    "file": cbi_path.name, "bytes": cbi_path.stat().st_size,
    "sha256_16": sha16(cbi_path), "rows": int(len(cbi)),
    "coverage": [q_all[0], q_all[-1]], "n_quarters": len(q_all),
    "gap_quarters": gaps,
    "field_population": fp,
    "gt720_splice": {"old_bucket_last": str(old_end), "old_value": v_old,
                     "new_sum_first": str(new_start), "new_value": v_new,
                     "boundary_step_pct": round(jump_pct, 2)},
    "partial_quarters": partial_quarters,
    "latest_complete_quarter": latest_complete,
    "repossession_cell_sparsity": "some quarters carry fewer than 4 "
        "entity-format cells on repossession rows; absent cells are treated "
        "as zero pending G1 reconciliation against the published CBI "
        "release tables (zero-omission vs suppression)",
    "latest": ie_latest,
    "pass": bool(len(q_all) >= 60 and not gaps and
                 np.isfinite(ie_latest["arrears_gt720"])),
}

# ------------------------------------------------------------------------- #
hdr("CHECK 1b  Ireland: Courts Service possession proceedings (data.courts.ie)")

ie_courts = []
for y in range(2017, 2025):
    p = RAW / f"courts_ie_annual_report_{y}.csv"
    d = pd.read_csv(p)
    d.columns = [c.strip().upper() for c in d.columns]
    m = (d["AREA_OF_LAW"].str.strip() == "Civil") & \
        (d["CATEGORY"].str.contains("Possession", case=False, na=False))
    sub = d[m][["JURISDICTION", "YEAR", "CATEGORY", "INCOMING", "RESOLVED"]]
    ie_courts.append(sub)
ie_courts = pd.concat(ie_courts, ignore_index=True)
piv = ie_courts.pivot_table(index="YEAR", columns="JURISDICTION",
                            values=["INCOMING", "RESOLVED"], aggfunc="sum")
piv.columns = [f"{a.lower()}_{b.split()[0].lower()}" for a, b in piv.columns]
piv["incoming_total"] = piv.filter(like="incoming").sum(axis=1)
piv["resolved_total"] = piv.filter(like="resolved").sum(axis=1)
print(piv.to_string())
print("\nNOTE scope: INCOMING = new possession proceedings lodged (Circuit +")
print("High Court); RESOLVED = cases resolved by any route (order granted,")
print("struck out, dismissed). Orders-granted detail is annual-report PDF")
print("grade, not in the open CSV; recorded as a granularity limit, not a wall.")

OUT["checks"]["ireland_courts"] = {
    "files": [f"courts_ie_annual_report_{y}.csv" for y in range(2017, 2025)],
    "years": [int(y) for y in piv.index],
    "possession_incoming_by_year": {str(int(y)): int(piv.loc[y, "incoming_total"])
                                    for y in piv.index},
    "possession_resolved_by_year": {str(int(y)): int(piv.loc[y, "resolved_total"])
                                    for y in piv.index},
    "granularity_limit": "orders granted only in annual-report PDFs; open CSV "
                         "carries incoming and resolved 2017-2024",
    "pass": bool(len(piv) == 8 and piv["incoming_total"].min() > 0),
}

# ========================================================================= #
# CHECK 2 - SPAIN                                                           #
# ========================================================================= #
hdr("CHECK 2a  Spain: INE Estadistica sobre Ejecuciones Hipotecarias")


def read_ine(path: Path) -> pd.DataFrame:
    d = pd.read_csv(path, sep=";", encoding="utf-8-sig", dtype=str)
    d["Total"] = (d["Total"].str.replace(".", "", regex=False)
                  .str.replace(",", ".", regex=False))
    d["Total"] = pd.to_numeric(d["Total"], errors="coerce")
    return d


ine_hab = read_ine(RAW / "ine_eh_24468.csv")
ine_hab = ine_hab[ine_hab["Tipo de vivienda"] == "Vivienda principal"]
ine_hab = ine_hab.set_index("Periodo")["Total"].sort_index()

ine_fincas = read_ine(RAW / "ine_eh_7709.csv")
nat = ine_fincas[(ine_fincas["Comunidades y Ciudades Autónomas"].isna()
                  | (ine_fincas["Comunidades y Ciudades Autónomas"] == ""))
                 & (ine_fincas["Naturaleza de la finca"] == "Total fincas")]
ine_total = nat.set_index("Periodo")["Total"].sort_index()

for name, s in [("viviendas habituales (personas fisicas), table 24468", ine_hab),
                ("total fincas, table 7709", ine_total)]:
    print(f"{name}: {s.index.min()} -> {s.index.max()}  ({len(s)} quarters)  "
          f"latest {s.index.max()} = {s.iloc[-1]:,.0f}")

ine_hab_y = ine_hab.groupby(ine_hab.index.str[:4]).sum()
print("\nannual EH initiations, habitual dwellings of natural persons:")
print("  " + "  ".join(f"{y}:{v:,.0f}" for y, v in
                       ine_hab_y.loc["2014":"2025"].items()))

hdr("CHECK 2b  Spain: CGPJ crisis series (filings 2007T1-, lanzamientos 2013T1-)")


def cgpj_sheet(wb, sheet: str):
    """Parse a CGPJ TSJ series sheet.

    Layout (verified by inspection of the 1T-2026 workbook): one header row
    of YY-TQ labels; beneath it the 17 TSJ region rows, all literal numbers;
    then a TOTAL row whose middle cells are uncached formula strings (the
    reason the TOTAL row cannot be used directly); then a separate Evolucion
    block of growth rates (excluded). National series = sum of the 17 region
    rows; the TOTAL row's numeric cells are used as a cross-check.
    """
    ws = wb[sheet]
    rows = [list(r) for r in ws.iter_rows(values_only=True)]
    head_i, head = None, None
    for i, r in enumerate(rows):
        labs = [str(v).strip() for v in r if isinstance(v, str)]
        if sum(bool(re.fullmatch(r"\d{2}-T\d", s)) for s in labs) > 10:
            head_i, head = i, r
            break
    assert head_i is not None, f"no quarter header found in {sheet}"
    qcols = {j: f"20{v.strip()[:2]}Q{v.strip()[-1]}"
             for j, v in enumerate(head)
             if isinstance(v, str) and re.fullmatch(r"\d{2}-T\d", v.strip())}
    region_rows, total_row = [], None
    for r in rows[head_i + 1:]:
        label = next((str(v).strip() for v in r[:3]
                      if isinstance(v, str) and str(v).strip()), None)
        if not label:
            continue
        if label.upper().startswith("TOTAL"):
            total_row = r
            break                      # everything after TOTAL is Evolucion
        region_rows.append((label, r))
    assert len(region_rows) == 17, \
        f"{sheet}: expected 17 TSJ rows, got {len(region_rows)}"
    df = pd.DataFrame(
        {q: [pd.to_numeric(r[j], errors="coerce") if not isinstance(r[j], str)
             else np.nan for _, r in region_rows]
         for j, q in qcols.items()},
        index=[lab for lab, _ in region_rows])
    national = df.sum(axis=0, min_count=17).dropna().sort_index()
    # cross-check against the numeric cells of the published TOTAL row
    max_diff, n_checked = 0.0, 0
    if total_row is not None:
        for j, q in qcols.items():
            v = total_row[j]
            if isinstance(v, (int, float)) and q in national.index:
                max_diff = max(max_diff, abs(float(v) - float(national[q])))
                n_checked += 1
    return national, df, {"total_cells_checked": n_checked,
                          "max_abs_diff_vs_total_row": max_diff}


import openpyxl  # noqa: E402

cgpj_path = RAW / "cgpj_series_crisis_tsj_2026T1.xlsx"
wb = openpyxl.load_workbook(cgpj_path, read_only=True)
eh_pres_nat, eh_pres_df, chk1 = cgpj_sheet(wb, "Ej. Hipot. presentados TSJ ")
lanz_eh_nat, lanz_eh_df, chk2 = cgpj_sheet(wb, "Lanzamientos E.hipotecaria TSJ")
lanz_tot_nat, _, chk3 = cgpj_sheet(wb, "Lanzamientos practic. total TSJ")

print(f"file: {cgpj_path.name}  bytes={cgpj_path.stat().st_size:,}  "
      f"sha256[:16]={sha16(cgpj_path)}")
for nm, s, ck in [("EH presentadas (filings)", eh_pres_nat, chk1),
                  ("lanzamientos from mortgage EH", lanz_eh_nat, chk2),
                  ("lanzamientos total", lanz_tot_nat, chk3)]:
    print(f"  {nm:32s} {s.index.min()} -> {s.index.max()} ({len(s)} q)  "
          f"[sum of 17 TSJ rows; TOTAL-row cross-check: "
          f"{ck['total_cells_checked']} cells, max diff "
          f"{ck['max_abs_diff_vs_total_row']:.0f}]")


def annual_full(s: pd.Series) -> pd.Series:
    """Annual sums, only for years with all four quarters present."""
    y = s.groupby(s.index.str[:4]).agg(["sum", "count"])
    return y.loc[y["count"] == 4, "sum"]


eh_pres_y = annual_full(eh_pres_nat)
lanz_eh_y = annual_full(lanz_eh_nat)

print("\nannual EH filings (CGPJ), 2007-2025:")
print("  " + "  ".join(f"{y}:{v:,.0f}" for y, v in eh_pres_y.items()
                       if "2007" <= y <= "2025"))
print("annual lanzamientos from mortgage foreclosure (CGPJ), 2013-2025:")
print("  " + "  ".join(f"{y}:{v:,.0f}" for y, v in lanz_eh_y.items()
                       if y <= "2025"))

# the located definitional breaks
peak_year = eh_pres_y.loc["2007":"2025"].idxmax()
b2012 = float(eh_pres_y.loc["2012"])
b2013 = float(eh_pres_y.loc["2013"])
b2014 = float(eh_pres_y.loc["2014"])
print(f"\nbreaks located: filings peak {peak_year} "
      f"({eh_pres_y[peak_year]:,.0f}); 2012 {b2012:,.0f} -> 2013 {b2013:,.0f} "
      f"({100*(b2013/b2012-1):+.1f}%) -> 2014 {b2014:,.0f} "
      f"({100*(b2014/b2013-1):+.1f}%)")
print("  statutory dates: RDL 27/2012 (15 Nov 2012, launch moratorium for")
print("  vulnerable households), Aziz CJEU C-415/11 (14 Mar 2013),")
print("  Ley 1/2013 (14 May 2013, procedure reform). CGPJ lanzamientos split")
print("  by originating procedure exists only from 2013T1 (series design);")
print("  INE registrar-certificate series exists only from 2014T1. Both")
print("  starts are themselves the documented breaks; pre-2013 completions")
print("  have no procedure-split public measure.")

OUT["checks"]["spain"] = {
    "ine": {
        "table_24468_hab_dwellings": {
            "coverage": [ine_hab.index.min(), ine_hab.index.max()],
            "n_quarters": int(len(ine_hab)),
            "annual": {y: float(v) for y, v in ine_hab_y.items()},
        },
        "table_7709_total_fincas": {
            "coverage": [ine_total.index.min(), ine_total.index.max()],
            "n_quarters": int(len(ine_total)),
            "latest_value": float(ine_total.iloc[-1]),
        },
    },
    "cgpj": {
        "file": cgpj_path.name, "bytes": cgpj_path.stat().st_size,
        "sha256_16": sha16(cgpj_path),
        "eh_filings": {"coverage": [eh_pres_nat.index.min(),
                                    eh_pres_nat.index.max()],
                       "annual": {y: float(v) for y, v in eh_pres_y.items()}},
        "lanzamientos_mortgage": {"coverage": [lanz_eh_nat.index.min(),
                                               lanz_eh_nat.index.max()],
                                  "annual": {y: float(v) for y, v in lanz_eh_y.items()}},
    },
    "breaks": {
        "cgpj_lanzamiento_split_starts": "2013Q1",
        "ine_series_starts": "2014Q1",
        "statutes": ["RDL 6/2012 (Code of Good Practice, 9 Mar 2012)",
                     "RDL 27/2012 (launch moratorium, 15 Nov 2012)",
                     "CJEU Aziz C-415/11 (14 Mar 2013)",
                     "Ley 1/2013 (14 May 2013)"],
        "filings_2012_to_2013_pct": round(100 * (b2013 / b2012 - 1), 1),
        "filings_2013_to_2014_pct": round(100 * (b2014 / b2013 - 1), 1),
    },
    "scope_caveat": "no public account-level arrears-stock series for Spain; "
                    "funnel runs initiation -> completion (eviction), plus BdE "
                    "household NPL ratios as the G1 stock proxy",
    "pass": bool(len(eh_pres_nat) >= 70 and len(lanz_eh_nat) >= 45
                 and len(ine_hab) >= 45),
}

# ========================================================================= #
# CHECK 3 - UNITED STATES                                                   #
# ========================================================================= #
hdr("CHECK 3  US: judicial/non-judicial classification x Freddie SFLLD sample")

# Judicial-foreclosure states per Ghent and Kudlyak (2011, RFS 24(9)) Table 1.
# Ambiguous or mixed-practice states flagged separately and excluded in the
# sensitivity cut; territories excluded from the two-way contrast.
JUDICIAL = {"CT", "DE", "FL", "IL", "IN", "IA", "KS", "KY", "LA", "ME",
            "NJ", "NM", "NY", "ND", "OH", "OK", "PA", "SC", "SD", "VT", "WI"}
AMBIGUOUS = {"HI", "MA", "MD", "NE", "RI"}   # pinned against primary sources at G1
TERRITORY = {"PR", "VI", "GU"}

parts = sorted(FREDDIE_PARTS.glob("*.parquet"))
print(f"freddie sample parts on disk: {len(parts)}  "
      f"({parts[0].stem} -> {parts[-1].stem})")

cols = ["property_state", "ever_d180", "terminal_zb", "default_period",
        "last_reporting", "first_reporting"]
acc = []
for p in parts:
    d = pd.read_parquet(p, columns=cols)
    acc.append(d)
fr = pd.concat(acc, ignore_index=True)
del acc
n_total = len(fr)


def regime(st: str) -> str:
    if st in JUDICIAL:
        return "judicial"
    if st in AMBIGUOUS:
        return "ambiguous"
    if st in TERRITORY:
        return "territory"
    return "non_judicial"


fr["regime"] = fr["property_state"].map(regime)
match_rate = float((fr["regime"] != "unmapped").mean())
print(f"loans loaded: {n_total:,}; state field populated: "
      f"{fr['property_state'].notna().mean()*100:.2f}%")
print(fr["regime"].value_counts().to_string())

fr["completion"] = fr["terminal_zb"].isin(["02", "09"])   # 3rd-party sale, REO
fr["short_sale"] = fr["terminal_zb"] == "03"

us_tab = {}
print(f"\n{'regime':>13} {'loans':>10} {'everD180':>9} {'P(D180)':>8} "
      f"{'P(compl|D180)':>14} {'P(ss|D180)':>11} {'med mo to compl':>16}")
for rg in ["judicial", "non_judicial", "ambiguous"]:
    g = fr[fr["regime"] == rg]
    d = g[g["ever_d180"]]
    n, nd = len(g), len(d)
    p_d = nd / n
    p_c = float(d["completion"].mean())
    p_s = float(d["short_sale"].mean())
    comp = d[d["completion"] & d["default_period"].notna()]
    mo = ((comp["last_reporting"] // 100 * 12 + comp["last_reporting"] % 100)
          - (comp["default_period"] // 100 * 12 + comp["default_period"] % 100))
    med_mo = float(mo.median())
    us_tab[rg] = {"loans": int(n), "ever_d180": int(nd),
                  "p_d180": round(p_d, 4),
                  "p_completion_given_d180": round(p_c, 4),
                  "p_shortsale_given_d180": round(p_s, 4),
                  "median_months_d180_to_completion": med_mo,
                  "n_completions": int(d["completion"].sum())}
    print(f"{rg:>13} {n:>10,} {nd:>9,} {p_d:>8.4f} {p_c:>14.4f} "
          f"{p_s:>11.4f} {med_mo:>16.1f}")

ratio_speed = (us_tab["judicial"]["median_months_d180_to_completion"]
               / us_tab["non_judicial"]["median_months_d180_to_completion"])
diff_level = (us_tab["judicial"]["p_completion_given_d180"]
              - us_tab["non_judicial"]["p_completion_given_d180"])
print(f"\njudicial vs non-judicial: completion-rate difference "
      f"{diff_level:+.4f} (level), resolution-time ratio {ratio_speed:.2f}x "
      f"(delay). The design's predicted signature (delay without matched")
print("level compression) is directly computable on this panel.")

# annual completion flows by regime (sample counts, uniform 50k per
# origination quarter; within-year composition valid, level is sample-scaled)
fr["compl_year"] = np.where(fr["completion"],
                            fr["last_reporting"] // 100, np.nan)
us_flow = (fr[fr["completion"]]
           .groupby([fr["compl_year"].astype("Int64"), "regime"])
           .size().unstack(fill_value=0))
us_flow = us_flow[[c for c in ["judicial", "non_judicial", "ambiguous"]
                   if c in us_flow.columns]]

fr["d180_year"] = np.where(fr["ever_d180"] & fr["default_period"].notna(),
                           fr["default_period"] // 100, np.nan)
us_d180_flow = (fr[fr["d180_year"].notna()]
                .groupby([fr["d180_year"].astype("Int64"), "regime"])
                .size().unstack(fill_value=0))

# FHFA aggregates (PDF) probe
fhfa_path = RAW / "fhfa_fpr_1q2026.pdf"
fhfa_note = {"file": fhfa_path.name, "bytes": fhfa_path.stat().st_size,
             "sha256_16": sha16(fhfa_path)}
try:
    import fitz
    doc = fitz.open(fhfa_path)
    text = "\n".join(doc[i].get_text() for i in range(min(12, doc.page_count)))
    m1 = re.search(r"foreclosure starts[^.\n]*?([\d,]{4,})", text, re.I)
    m2 = re.search(r"(third-party (and|&) foreclosure sales)[^.\n]*?([\d,]{3,})",
                   text, re.I)
    fhfa_note["pages"] = doc.page_count
    fhfa_note["foreclosure_starts_snippet"] = (m1.group(0)[:120] if m1 else None)
    fhfa_note["third_party_sales_snippet"] = (m2.group(0)[:120] if m2 else None)
    print(f"\nFHFA 1Q2026 report: {fhfa_note['bytes']:,} bytes, "
          f"{doc.page_count} pages (open PDF, no registration)")
    if m1:
        print(f"  starts snippet: {m1.group(0)[:110]}")
    if m2:
        print(f"  sales snippet:  {m2.group(0)[:110]}")
    print("  PDF-grade tables; machine extraction scheduled at G1.")
except Exception as e:  # pragma: no cover
    fhfa_note["extract_error"] = str(e)
    print(f"FHFA PDF text extraction failed ({e}); file recorded, "
          f"extraction deferred to G1.")

OUT["checks"]["us_freddie"] = {
    "sample_parts": len(parts), "loans": int(n_total),
    "classification_source": "Ghent and Kudlyak (2011, RFS) judicial list; "
                             "ambiguous {HI,MA,MD,NE,RI} held out; pinned at G1",
    "regime_counts": fr["regime"].value_counts().to_dict(),
    "conditional_funnel": us_tab,
    "signature": {"completion_rate_diff_level": round(diff_level, 4),
                  "resolution_time_ratio": round(ratio_speed, 2)},
    "fhfa": fhfa_note,
    "pass": bool(n_total > 5_000_000 and
                 us_tab["judicial"]["n_completions"] > 10_000 and
                 us_tab["non_judicial"]["n_completions"] > 10_000),
}

# ========================================================================= #
# CHECK 4 - ENGLAND AND WALES ANCHOR (UK-16)                                #
# ========================================================================= #
hdr("CHECK 4  England and Wales anchor: UK-16 outputs on disk")

hl = json.load(open(UK16 / "results" / "headline.json"))
named = hl["named_statistic"]
print("UK-16 named statistic (scope-consistent MLAR compression factor):")
for y in ["2023", "2024", "2025"]:
    print(f"  {y}: factor {named['compression'][y]}  "
          f"(rate {named['rates_per_1000'][y]}/1000 vs 2009 "
          f"{named['rates_per_1000']['2009']}/1000)")

# MoJ court CSV: E&W mortgage funnel annual
moj = pd.read_csv(UK16 / "data" / "raw" / "CSVs" / "court CSV.csv")
moj.columns = [c.strip().lower() for c in moj.columns]
mo = moj[moj["possession_type"] == "Mortgage"]
ew = (mo.groupby(["year", "possession_action"])["value"].sum()
      .unstack(fill_value=0))
ew.columns = [c.lower().replace(" ", "_") for c in ew.columns]
print("\nMoJ England and Wales mortgage funnel (annual, from court CSV):")
print(f"  years {ew.index.min()}-{ew.index.max()}; actions: {list(ew.columns)}")
for y in [2009, 2019, 2023, 2024, 2025]:
    if y in ew.index:
        r = ew.loc[y]
        claims = r.get("claims_issued", r.get("claims", np.nan))
        print(f"  {y}: claims {claims:,.0f}  orders "
              f"{r.filter(like='order').sum():,.0f}  repossessions "
              f"{r.get('repossessions', np.nan):,.0f}")

# MLAR arrears stock via UK-16's own parser
sys.path.insert(0, str(UK16 / "code"))
import mlar  # noqa: E402

t17 = mlar.load()
arrears_stock = t17.item("C", 5)    # arrears cases at end quarter, UK, all
new_poss = t17.item("C", 29)        # new possessions in quarter
mlar_df = pd.DataFrame({"quarter": t17.q,
                        "arrears_stock": arrears_stock.values,
                        "new_possessions": new_poss.values})
mlar_df["year"] = mlar_df["quarter"].str[:4].astype(int)
ew_stock = mlar_df[mlar_df["quarter"].str.endswith("Q4")].set_index("year")["arrears_stock"]
ew_poss_y = mlar_df.groupby("year")["new_possessions"].sum(min_count=4)
print(f"\nMLAR table 1.7 loaded via UK-16 parser: {len(mlar_df)} quarters "
      f"({mlar_df['quarter'].iloc[0]} -> {mlar_df['quarter'].iloc[-1]})")
print(f"  arrears stock 2024Q4: {ew_stock.get(2024, np.nan):,.0f}; "
      f"new possessions 2024: {ew_poss_y.get(2024, np.nan):,.0f}")

OUT["checks"]["ew_anchor"] = {
    "uk16_headline_compression": named["compression"],
    "uk16_rates_per_1000": named["rates_per_1000"],
    "moj_years": [int(ew.index.min()), int(ew.index.max())],
    "mlar_quarters": int(len(mlar_df)),
    "arrears_stock_2024Q4": float(ew_stock.get(2024, np.nan)),
    "new_possessions_2024": float(ew_poss_y.get(2024, np.nan)),
    "pass": bool(len(mlar_df) >= 70 and 2025 in ew.index),
}

# ========================================================================= #
# CHECK 5 - FOUR-SYSTEM ANNUAL FUNNEL TABLE                                 #
# ========================================================================= #
hdr("CHECK 5  Four-system annual funnel table (common grain: calendar year)")

years = list(range(2007, 2026))
tab = pd.DataFrame(index=years)
tab.index.name = "year"

# Ireland (PDH+BTL, banks+non-banks; stocks at Q4, flows summed over quarters)
tab["IE_arrears_gt90_stock"] = ie_stock["gt90"]
tab["IE_arrears_gt720_stock"] = ie_stock["gt720"]
tab["IE_legal_proceedings_stock"] = ie_stock["legal"]
tab["IE_court_possession_incoming"] = piv["incoming_total"]
tab["IE_repossessions_on_order"] = ie_flow["repo_on_order"]
tab["IE_repossessions_total"] = (ie_flow["repo_on_order"]
                                 + ie_flow["repo_voluntary"])

# England and Wales / UK
tab["EW_arrears_stock_MLAR_UK"] = ew_stock
claims_col = "claims_issued" if "claims_issued" in ew.columns else "claims"
tab["EW_moj_claims"] = ew[claims_col]
tab["EW_moj_repossessions"] = ew.get("repossessions")
tab["EW_mlar_new_possessions_UK"] = ew_poss_y

# Spain
eh_y_num = {int(y): float(v) for y, v in eh_pres_y.items()}
lz_y_num = {int(y): float(v) for y, v in lanz_eh_y.items()}
ine_y_num = {int(y): float(v) for y, v in ine_hab_y.items()}
tab["ES_cgpj_eh_filings"] = pd.Series(eh_y_num)
tab["ES_ine_eh_initiations_hab"] = pd.Series(ine_y_num)
tab["ES_cgpj_lanzamientos_mortgage"] = pd.Series(lz_y_num)

# US (Freddie sample; counts are within-sample, uniform 50k per origination
# quarter; composition and ratios valid, levels are sample-scaled)
usf = us_flow.copy()
usf.index = usf.index.astype(int)
usd = us_d180_flow.copy()
usd.index = usd.index.astype(int)
tab["US_smp_new_D180_jud"] = usd.get("judicial")
tab["US_smp_new_D180_nonjud"] = usd.get("non_judicial")
tab["US_smp_completions_jud"] = usf.get("judicial")
tab["US_smp_completions_nonjud"] = usf.get("non_judicial")

# funnel ratios where a stock exists
tab["IE_repo_per_1000_gt90"] = (1000 * tab["IE_repossessions_total"]
                                / tab["IE_arrears_gt90_stock"])
tab["EW_poss_per_1000_arrears"] = (1000 * tab["EW_mlar_new_possessions_UK"]
                                   / tab["EW_arrears_stock_MLAR_UK"])
tab["ES_lanz_per_filing"] = (tab["ES_cgpj_lanzamientos_mortgage"]
                             / tab["ES_cgpj_eh_filings"])
tab["US_smp_compl_per_new_D180_jud"] = (tab["US_smp_completions_jud"]
                                        / tab["US_smp_new_D180_jud"])
tab["US_smp_compl_per_new_D180_nonjud"] = (tab["US_smp_completions_nonjud"]
                                           / tab["US_smp_new_D180_nonjud"])

PROC.mkdir(parents=True, exist_ok=True)
tab.round(3).to_csv(PROC / "stage0_funnel_annual.csv")
print(f"written: {PROC / 'stage0_funnel_annual.csv'}  shape={tab.shape}")

show = tab.loc[2014:2024, ["IE_arrears_gt90_stock", "IE_repossessions_total",
                           "IE_repo_per_1000_gt90",
                           "EW_arrears_stock_MLAR_UK",
                           "EW_mlar_new_possessions_UK",
                           "EW_poss_per_1000_arrears",
                           "ES_cgpj_eh_filings",
                           "ES_cgpj_lanzamientos_mortgage",
                           "US_smp_completions_jud",
                           "US_smp_completions_nonjud"]]
print("\n2014-2024 slice:")
print(show.round(2).to_string())

# the cross-system contrast the paper is about (2024, matched as far as the
# public grain allows; scope caveats printed beside the numbers)
ie24 = float(tab.loc[2024, "IE_repo_per_1000_gt90"])
ew24 = float(tab.loc[2024, "EW_poss_per_1000_arrears"])
ie24_720 = float(1000 * tab.loc[2024, "IE_repossessions_total"]
                 / tab.loc[2024, "IE_arrears_gt720_stock"])
us_life_j = us_tab["judicial"]["p_completion_given_d180"]
us_life_n = us_tab["non_judicial"]["p_completion_given_d180"]
print(f"\n2024 dispossession intensity, per 1000 deep-arrears cases (grain differs by system):")
print(f"  Ireland  : {ie24:6.1f} per 1000 accounts >90dpd  "
      f"({ie24_720:5.1f} per 1000 accounts >720dpd; incl voluntary surrender)")
print(f"  E&W (UK) : {ew24:6.1f} per 1000 MLAR arrears cases (>=1.5% of balance)")
print(f"  US       : lifetime P(forced sale | ever D180) = "
      f"{us_life_j:.3f} judicial, {us_life_n:.3f} non-judicial "
      f"(loan-level, not an annual stock rate)")
print(f"  Spain    : {float(tab.loc[2024, 'ES_lanz_per_filing']):.3f} "
      f"evictions per filing same-year (no public arrears stock; flow ratio only)")

caveats = {
    "IE": "accounts, PDH+BTL, banks+non-banks; repossession flow includes "
          "voluntary surrender/abandonment; stock at Q4",
    "EW": "MLAR arrears cases are >=1.5% of balance (balance metric, not "
          "days); MLAR is UK scope while MoJ claims are England and Wales",
    "ES": "initiations and evictions only; no public account-level arrears "
          "stock; lanzamientos include occupied-at-eviction cases only",
    "US": "Freddie 30y fixed-rate standard book sample, 50k per origination "
          "quarter; counts sample-scaled; completions = ZB 02 third-party "
          "sale + 09 REO; short sales reported separately",
}
for k, v in caveats.items():
    print(f"  caveat {k}: {v}")

common = tab.loc[2017:2024,
                 ["IE_arrears_gt90_stock", "IE_court_possession_incoming",
                  "IE_repossessions_total", "EW_arrears_stock_MLAR_UK",
                  "EW_moj_claims", "EW_mlar_new_possessions_UK",
                  "ES_cgpj_eh_filings", "ES_cgpj_lanzamientos_mortgage",
                  "US_smp_new_D180_jud", "US_smp_completions_jud",
                  "US_smp_completions_nonjud"]]
complete_rows = int(common.notna().all(axis=1).sum())
print(f"\ncommon annual grain: {complete_rows} years (2017-2024) with every "
      f"funnel stage populated in all four systems")

OUT["checks"]["funnel_table"] = {
    "csv": "data/processed/stage0_funnel_annual.csv",
    "years_all_stages_all_systems": complete_rows,
    "common_window": "2017-2024 (full four-system, all three stages); "
                     "2013/2014-2025 for three systems; 2007-2025 two systems",
    "ratios_2024": {
        "IE_repo_per_1000_gt90dpd": round(ie24, 2),
        "IE_repo_per_1000_gt720dpd": round(ie24_720, 2),
        "EW_poss_per_1000_arrears_cases": round(ew24, 2),
        "US_lifetime_p_completion_d180_judicial": us_life_j,
        "US_lifetime_p_completion_d180_nonjudicial": us_life_n,
        "ES_lanz_per_filing": round(float(tab.loc[2024, "ES_lanz_per_filing"]), 3),
    },
    "scope_caveats": caveats,
    "pass": bool(complete_rows >= 6),
}

# ========================================================================= #
# VERDICT                                                                   #
# ========================================================================= #
hdr("STAGE-0 VERDICT")
passes = {k: v.get("pass") for k, v in OUT["checks"].items()}
print(json.dumps(passes, indent=1))
all_pass = all(passes.values())
OUT["verdict"] = "PASS" if all_pass else "SEE STAGE0.md"
OUT["check_passes"] = passes
print(f"\nall checks pass: {all_pass}")

RESULTS.mkdir(parents=True, exist_ok=True)


def _clean(o):
    if isinstance(o, dict):
        return {str(k): _clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_clean(v) for v in o]
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return None if np.isnan(o) else float(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    return o


with open(RESULTS / "stage0.json", "w") as f:
    json.dump(_clean(OUT), f, indent=1)
print(f"written: {RESULTS / 'stage0.json'}")
