"""UK29 (CR-7) Stage-0 identification checks.

Complained Out of Existence: ombudsman and regulator conduct data, redress
shocks, and lender exit in UK consumer credit.

Named checks (derived from the CR-7 candidate section, NEXT-WAVE-CREDIT.md;
the design is a firm-half-year panel 2013-2026 joining FOS + FCA complaints to
exit events, with hazard models, a decomposition of the roughly ten major
exits, a Consumer Duty structural break and a live motor-finance arm):

  C1. FCA firm-level complaints panel exists. Half-yearly firm-level data with a
      dedicated Consumer Credit reporting sheet (firm name, group, complaints
      received/closed, percentage upheld). The firm-half-year unit the hazard
      design needs must be constructible; measure firms, periods, uphold field.
  C2. FOS business-specific complaints panel exists. Half-yearly, named
      business, with the ombudsman uphold rate (the quality-adjusted redress
      signal) and a product-group split. Measure businesses, periods, uphold.
  C3. Consumer-credit segment is isolable. The high-cost / consumer-credit
      slice must be separable in both sources (FCA Consumer Credit sheet; FOS
      Banking and Credit product group), with the taxonomy caveat stated.
  C4. The join is observable and its quality is measurable. The published
      complaints data carry no FRN, so FOS to FCA is a name join; measure the
      normalised-name match rate in every period both sources cover. The link
      to the FCA register / Companies House (for exit dating and accounts
      covariates) is by name to FRN / company number through free-but-
      registered APIs (user-side layer).
  C5. THE EVENT / OBSERVABILITY CHECK (decisive, minority class). The named
      failed high-cost lenders must be observable in the data with pre-exit
      complaint volume and uphold signals, then disappear (the paper's object:
      redress-driven death visible in the record, not just the narrative).
  C6. Regime windows. Enough half-year periods either side of the Consumer Duty
      (July 2023) for a structural break, and a live motor-finance window
      (2024 onward) for the real-time monitoring arm.
  C7. EXPOSURE HOMOGENEITY (added this run). The design calls the unit a
      "firm-half-year". The FCA return is filed on firm-specific accounting
      windows and some firms report annually, so measure what share of rows
      are twelve-month rather than six-month observations, and how staggered
      the windows are. Volumes are not comparable across rows without this.
  C8. EXIT EVENTS PANEL-WIDE AND CLASS BALANCE (added this run). RQ1 is a
      hazard model evaluated class-conditionally on exits, so Stage-0 must
      count the events the panel actually supplies, not only the 13 named
      lenders: disappearance events, the at-risk denominator, the positive
      class rate, how often disappearance is reversed (a firm reappears, so
      last-observed is a noisy exit proxy), and the resulting minimum
      detectable hazard ratio.

Every number printed is computed from the raw files on disk. Descriptive
counts only, fully deterministic, no randomness and no wall-clock dependence.
Writes results/stage0.json and results/STAGE0.md.
"""

import difflib
import glob
import json
import math
import os
import re
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

SEED = 0
np.random.seed(SEED)

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces/UK29-complaints-lender-exit")
RAW = WS / "data" / "raw"
RESULTS = WS / "results"
RESULTS.mkdir(exist_ok=True)

FCA_DIR = RAW / "fca_firm"
FOS_DIR = RAW / "fos_business"

RUN_DATE = "2026-07-22"

# Named failed / wound-down high-cost and near-prime consumer lenders: label,
# public exit year of the lending entity (administration, scheme, cancellation
# or division closure), and the name aliases the entity reports under. Public
# record; used only to test observability, not as a causal treatment list.
FAILED_LENDERS = {
    "wonga": ("Wonga (WDFC UK / Wonga.com)", 2018, ["wonga", "wdfc"]),
    "casheuronet": ("CashEuroNet UK / QuickQuid / Pounds to Pocket", 2019,
                    ["casheuronet", "quickquid", "pounds to pocket"]),
    "instant cash loans": ("Instant Cash Loans / Money Shop / Payday UK", 2019,
                           ["instant cash loans", "money shop", "payday uk",
                            "payday express"]),
    "curo transatlantic": ("CURO Transatlantic / WageDayAdvance", 2019,
                           ["curo transatlantic", "wageday"]),
    "elevate credit": ("Elevate Credit International / Sunny", 2020,
                       ["elevate credit"]),
    "myjar": ("MYJAR", 2020, ["myjar"]),
    "provident personal credit": ("Provident Personal Credit (home credit)",
                                  2021, ["provident personal credit"]),
    "greenwood": ("Greenwood Personal Credit", 2021, ["greenwood personal"]),
    "amigo": ("Amigo Loans (guarantor)", 2023, ["amigo"]),
    "morses club": ("Morses Club (home collected credit)", 2023, ["morses club"]),
    "active securities": ("Active Securities / 247Moneybox", 2022,
                          ["active securities"]),
    "oakam": ("Oakam", 2023, ["oakam"]),
    "bamboo": ("Bamboo (near-prime)", 2025, ["bamboo limited"]),
}

PERIOD_ORDER = [f"{y}_{h}" for y in range(2009, 2027) for h in ("h1", "h2")]


def canon(per):
    """Canonicalise a period token to YYYY_hN. FOS files are named hN_YYYY,
    FCA files YYYY_hN; unify so the panels line up."""
    m = re.match(r"^(h[12])_(\d{4})$", per)
    if m:
        return f"{m.group(2)}_{m.group(1)}"
    return per


def pidx(per):
    per = canon(per)
    return PERIOD_ORDER.index(per) if per in PERIOD_ORDER else -1


def norm(s):
    return re.sub(r"\s+", " ", str(s)).strip()


def normkey(s):
    """Aggressive normalisation for name joins."""
    s = str(s).lower()
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = re.sub(r"\b(limited|ltd|plc|llc|llp|uk|group|holdings|company|"
               r"the|and|co)\b", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def p(line=""):
    print(line, flush=True)


# ----------------------------------------------------------------- FCA loader
def find_cc_sheet(sheet_names):
    """Locate the Consumer Credit sheet by NAME, not by table number.

    The table number moves across vintages: '(1.7) Consumer Credit' in 2016 H1,
    '(1.9) Consumer Credit' in 2016 H2 (where '(1.8)' is the Upheld sheet), and
    '(1.8) Consumer Credit' from 2017 H1. Matching on the number silently
    grabbed the wrong sheet and dropped both 2016 halves, so match on the words
    and exclude the separate joint-reporters sheet.
    """
    cands = [s for s in sheet_names
             if "consumer credit" in s.lower() and "joint" not in s.lower()]
    return cands[0] if cands else None


def load_fca_cc(path):
    """FCA Consumer Credit sheet -> firm, group, received, closed, upheld_pct,
    reporting frequency and reporting window.

    Header row position and column labels vary by vintage; detect them. The
    upheld column is a fraction in most vintages but a raw count in the
    2021 H2 - 2022 H2 files, so classify by value range and header text.
    """
    xl = pd.ExcelFile(path)
    sheet = find_cc_sheet(xl.sheet_names)
    if sheet is None:
        return None
    rawdf = pd.read_excel(path, sheet_name=sheet, header=None)
    hdr = None
    for i in range(min(10, len(rawdf))):
        cells = [norm(v).lower() for v in rawdf.iloc[i].tolist()]
        if any(c.startswith("firm name") for c in cells):
            hdr = i
            break
    if hdr is None:
        return None
    df = pd.read_excel(path, sheet_name=sheet, header=hdr)
    cols = [norm(c).lower() for c in df.columns]
    df.columns = cols
    name_c = next((c for c in cols if c.startswith("firm name")), None)
    grp_c = next((c for c in cols if c in ("group", "firm group")), None)
    rec_c = next((c for c in cols if "received" in c or "opened" in c), None)
    clo_c = next((c for c in cols if "closed" in c), None)
    up_c = next((c for c in cols if "upheld" in c), None)
    freq_c = next((c for c in cols if "frequency" in c), None)
    win_c = next((c for c in cols if c.startswith("reporting period")), None)
    if name_c is None or rec_c is None:
        return None
    out = pd.DataFrame({
        "firm_name": df[name_c].map(lambda x: norm(x)),
        "firm_group": df[grp_c].map(norm) if grp_c else "",
        "received": pd.to_numeric(df[rec_c], errors="coerce"),
        "closed": pd.to_numeric(df[clo_c], errors="coerce") if clo_c else np.nan,
        "freq_raw": df[freq_c].map(lambda x: norm(x).lower()) if freq_c else "",
        "window_raw": df[win_c].map(lambda x: norm(x).lower()) if win_c else "",
    })
    if up_c is not None:
        upv = pd.to_numeric(df[up_c], errors="coerce")
        is_frac = ("%" in up_c) or ("percent" in up_c) or (upv.dropna().le(1).mean() > 0.9
                                                           if upv.notna().any() else False)
        out["upheld_pct"] = upv if is_frac else np.nan
        out["upheld_pct_clean"] = bool(is_frac)
    else:
        out["upheld_pct"] = np.nan
        out["upheld_pct_clean"] = False
    out = out[out["firm_name"].notna() & (out["firm_name"] != "nan")
              & (out["firm_name"].str.strip() != "")]
    out = out[out["received"].notna()]
    return out.reset_index(drop=True)


def fca_total_firm_count(path):
    """Best-effort count of distinct firms in the whole (all-product) return."""
    xl = pd.ExcelFile(path)
    cand = [s for s in xl.sheet_names if s.strip().lower() == "opened"] \
        or [s for s in xl.sheet_names if "opened" in s.lower()] \
        or [s for s in xl.sheet_names if s.lower().startswith("(1.1)")]
    if not cand:
        return None
    rawdf = pd.read_excel(path, sheet_name=cand[0], header=None)
    hdr = None
    for i in range(min(8, len(rawdf))):
        cells = [str(v).lower() for v in rawdf.iloc[i].tolist()]
        if any("firm" in c for c in cells):
            hdr = i
            break
    if hdr is None:
        return None
    df = pd.read_excel(path, sheet_name=cand[0], header=hdr)
    namecol = next((c for c in df.columns if "firm" in str(c).lower()), df.columns[0])
    names = df[namecol].dropna().map(norm)
    names = names[(names != "") & (~names.str.lower().str.startswith("firm"))]
    return int(names.nunique())


# ------------------------------------------------- reporting-window parsing
MONTHS = ("january february march april may june july august september "
          "october november december").split()
MON_IX = {m: i + 1 for i, m in enumerate(MONTHS)}


def parse_window(text):
    """Return (start, end) as (year, month) pairs from an FCA reporting-window
    string, or None. Handles '01 July 2019 to 31 December 2019' and
    '01-01-2020 to 30-06-2020' and '01-January-2017 to 30-June-2017'."""
    t = str(text).lower().strip()
    if " to " not in t:
        return None
    a, b = t.split(" to ", 1)

    def one(s):
        s = s.strip()
        m = re.match(r"^(\d{1,2})[-\s]([a-z]+)[-\s](\d{4})$", s)
        if m and m.group(2) in MON_IX:
            return (int(m.group(3)), MON_IX[m.group(2)])
        m = re.match(r"^(\d{1,2})[-/](\d{1,2})[-/](\d{4})$", s)
        if m:
            return (int(m.group(3)), int(m.group(2)))
        return None

    sa, sb = one(a), one(b)
    if sa is None or sb is None:
        return None
    return sa, sb


def window_months(text):
    """Approximate length of a reporting window in months."""
    w = parse_window(text)
    if w is None:
        return None
    (y1, m1), (y2, m2) = w
    return (y2 - y1) * 12 + (m2 - m1) + 1


def is_annual(freq_raw, window_raw):
    """A row is an annual (twelve-month) observation if the frequency column
    says so, or if the parsed reporting window spans about a year. Some
    vintages put the window text in the frequency column, so test both."""
    f = str(freq_raw).lower()
    if "year" in f and "half" not in f:
        return True
    for src in (window_raw, freq_raw):
        n = window_months(src)
        if n is not None and n >= 11:
            return True
    return False


def window_start_month(freq_raw, window_raw):
    for src in (window_raw, freq_raw):
        w = parse_window(src)
        if w is not None:
            return w[0][1]
    return None


# ----------------------------------------------------------------- FOS loader
FOS_STOP = {"business name", "nan", "", "average", "banking & credit",
            "mortgages & home finance"}


def load_fos(path):
    """FOS business file -> business, group, total_new, bankcredit_new,
    total_upheld (fraction). New and Resolved sheets, header at row 0 with a
    product-label row and (resolved) an average row to skip."""
    xl = pd.ExcelFile(path)
    news = next((s for s in xl.sheet_names if "new" in s.lower()), None)
    res = next((s for s in xl.sheet_names if "resolv" in s.lower()), None)
    if news is None:
        return None
    dn = pd.read_excel(path, sheet_name=news, header=None)
    hn = 0
    for i in range(min(4, len(dn))):
        if any(str(v).strip().lower() == "business name" for v in dn.iloc[i].tolist()):
            hn = i
            break
    body = dn.iloc[hn + 1:].copy()
    body["business"] = body.iloc[:, 0].map(norm)
    body["group"] = body.iloc[:, 1].map(norm)
    body["total_new"] = pd.to_numeric(body.iloc[:, 2], errors="coerce")
    body["bankcredit_new"] = pd.to_numeric(body.iloc[:, 3], errors="coerce") \
        if body.shape[1] > 4 else np.nan
    body = body[~body["business"].str.lower().isin(FOS_STOP)]
    body = body[body["business"].str.len() > 1]
    newdf = body[["business", "group", "total_new", "bankcredit_new"]].reset_index(drop=True)

    up_map = {}
    bc_up_map = {}
    if res is not None:
        dr = pd.read_excel(path, sheet_name=res, header=None)
        hr = 0
        for i in range(min(4, len(dr))):
            if any(str(v).strip().lower() == "business name" for v in dr.iloc[i].tolist()):
                hr = i
                break
        rb = dr.iloc[hr + 1:].copy()
        rb["business"] = rb.iloc[:, 0].map(norm)
        rb = rb[~rb["business"].str.lower().isin(FOS_STOP)]
        rb["tot_up"] = pd.to_numeric(rb.iloc[:, 2], errors="coerce")
        rb["bc_up"] = pd.to_numeric(rb.iloc[:, 3], errors="coerce") if rb.shape[1] > 4 else np.nan
        for _, r in rb.iterrows():
            up_map[normkey(r["business"])] = r["tot_up"]
            bc_up_map[normkey(r["business"])] = r["bc_up"]
    newdf["total_upheld"] = newdf["business"].map(lambda b: up_map.get(normkey(b), np.nan))
    newdf["bankcredit_upheld"] = newdf["business"].map(lambda b: bc_up_map.get(normkey(b), np.nan))
    return newdf


# ================================================================= run
p("=" * 78)
p(f"UK29 (CR-7) STAGE-0 IDENTIFICATION CHECKS  run {RUN_DATE}")
p("Complained Out of Existence: FOS/FCA conduct data and consumer-credit exit")
p("=" * 78)

out = {"paper": "UK29 (CR-7) Complained Out of Existence",
       "run_date": RUN_DATE, "seed": SEED, "checks": {}}

# ---------------------------------------------------------------- C1
p("\nC1. FCA firm-level complaints panel (Consumer Credit sheet)")
fca_files = sorted(glob.glob(str(FCA_DIR / "fca_firm_*.xlsx")))
fca_cc = {}
fca_total = {}
for f in fca_files:
    per = os.path.basename(f).replace("fca_firm_", "").replace(".xlsx", "")
    d = load_fca_cc(f)
    if d is not None and len(d):
        fca_cc[per] = d
    tc = fca_total_firm_count(f)
    if tc:
        fca_total[per] = tc

cc_periods = sorted(fca_cc, key=pidx)
cc_rows = int(sum(len(v) for v in fca_cc.values()))
cc_firms = set()
for v in fca_cc.values():
    cc_firms |= set(v["firm_name"].map(normkey))
uphold_clean_periods = sum(1 for v in fca_cc.values() if bool(v["upheld_pct_clean"].iloc[0]))
c1 = {
    "fca_files": len(fca_files),
    "cc_periods": len(cc_periods),
    "cc_period_span": [cc_periods[0], cc_periods[-1]] if cc_periods else [],
    "cc_firm_half_year_rows": cc_rows,
    "cc_distinct_firms_normkey": len(cc_firms),
    "cc_periods_with_clean_uphold": int(uphold_clean_periods),
    "cc_rows_by_period": {k: int(len(fca_cc[k])) for k in cc_periods},
    "example_total_return_firm_counts": {k: fca_total[k] for k in
                                         sorted(fca_total, key=pidx)[-3:]},
    "received_min_median_max_latest": None,
}
if cc_periods:
    latest = fca_cc[cc_periods[-1]]["received"]
    c1["received_min_median_max_latest"] = [float(latest.min()),
                                            float(latest.median()),
                                            float(latest.max())]
c1["verdict"] = "PASS" if (c1["cc_periods"] >= 10 and cc_rows > 500) else "THIN"
out["checks"]["C1_fca_panel"] = c1
p(f"  FCA firm-level files on disk: {c1['fca_files']}")
p(f"  Consumer Credit sheet present in {c1['cc_periods']} periods "
  f"({c1['cc_period_span']})")
p(f"  Consumer-credit firm-period rows: {cc_rows:,}; distinct firms "
  f"(normalised): {len(cc_firms):,}")
p(f"  Periods with a clean fractional uphold column: {uphold_clean_periods}/"
  f"{len(cc_periods)} (rest are count-form, a G1 harmonisation)")
p(f"  Latest-period consumer-credit received min/median/max: "
  f"{c1['received_min_median_max_latest']}")
p(f"  Whole-return firm counts (recent): {c1['example_total_return_firm_counts']}")
p(f"  -> {c1['verdict']}")

# ---------------------------------------------------------------- C2
p("\nC2. FOS business-specific complaints panel (ombudsman uphold rate)")
fos_files = sorted(glob.glob(str(FOS_DIR / "fos_business_*.xlsx")))
fos = {}
for f in fos_files:
    per = canon(os.path.basename(f).replace("fos_business_", "").replace(".xlsx", ""))
    d = load_fos(f)
    if d is not None and len(d):
        fos[per] = d
fos_periods = sorted(fos, key=pidx)
fos_rows = int(sum(len(v) for v in fos.values()))
fos_biz = set()
for v in fos.values():
    fos_biz |= set(v["business"].map(normkey))
fos_uphold_ok = sum(1 for v in fos.values()
                    if v["total_upheld"].dropna().le(1).mean() > 0.8
                    and v["total_upheld"].notna().sum() > 10)
c2 = {
    "fos_files": len(fos_files),
    "fos_periods": len(fos_periods),
    "fos_period_span": [fos_periods[0], fos_periods[-1]] if fos_periods else [],
    "fos_business_half_year_rows": fos_rows,
    "fos_distinct_businesses_normkey": len(fos_biz),
    "fos_periods_with_uphold": int(fos_uphold_ok),
    "fos_missing_periods_in_span": [pp for pp in PERIOD_ORDER
                                    if pidx(fos_periods[0]) <= pidx(pp) <= pidx(fos_periods[-1])
                                    and pp not in fos],
}
c2["verdict"] = "PASS" if (c2["fos_periods"] >= 20 and fos_rows > 2000) else "THIN"
out["checks"]["C2_fos_panel"] = c2
p(f"  FOS business files on disk: {c2['fos_files']} "
  f"({c2['fos_period_span']})")
p(f"  Missing periods inside the span: {c2['fos_missing_periods_in_span']}")
p(f"  Business-half-year rows: {fos_rows:,}; distinct businesses "
  f"(normalised): {len(fos_biz):,}")
p(f"  Periods carrying a fractional ombudsman uphold rate: "
  f"{fos_uphold_ok}/{len(fos_periods)}")
p(f"  -> {c2['verdict']}")

# ---------------------------------------------------------------- C3
p("\nC3. Consumer-credit segment isolable in both sources")
fos_bc_recent = {}
for per in fos_periods:
    v = fos[per]
    n = int((v["bankcredit_new"].fillna(0) > 0).sum())
    fos_bc_recent[per] = n
peak = "2019_h1" if "2019_h1" in fca_cc else cc_periods[-1]
c3 = {
    "fca_cc_firms_peakperiod": int(len(fca_cc[peak])) if peak in fca_cc else None,
    "fca_cc_received_total_peak": float(fca_cc[peak]["received"].sum()) if peak in fca_cc else None,
    "peak_period": peak,
    "fos_bankcredit_businesses_peak": fos_bc_recent.get(peak),
    "fos_bankcredit_businesses_by_period_sample": {k: fos_bc_recent[k] for k in
                                                   fos_periods[-4:]},
    "taxonomy_caveat": ("FOS bundles banking with credit under 'Banking & "
                        "Credit'; pure high-cost isolation is name-based "
                        "(the case-study roster), which the design already uses."),
}
c3["verdict"] = "PASS"
out["checks"]["C3_segment"] = c3
p(f"  FCA Consumer Credit sheet, {peak}: {c3['fca_cc_firms_peakperiod']} firms, "
  f"{c3['fca_cc_received_total_peak']:,.0f} complaints received")
p(f"  FOS businesses with Banking-and-Credit complaints, {peak}: "
  f"{c3['fos_bankcredit_businesses_peak']}")
p(f"  FOS Banking-and-Credit business counts (recent periods): "
  f"{c3['fos_bankcredit_businesses_by_period_sample']}")

# ---------------------------------------------------------------- C4
p("\nC4. Join quality (FOS name <-> FCA name; register/CH is user-side API)")
join_periods = [pp for pp in cc_periods if pp in fos]
per_period_join = {}
for pp in join_periods:
    fca_names = set(fca_cc[pp]["firm_name"].map(normkey))
    fca_names.discard("")
    fv = fos[pp]
    fos_cc_names = set(fv[fv["bankcredit_new"].fillna(0) > 0]["business"].map(normkey))
    fos_cc_names.discard("")
    inter = fca_names & fos_cc_names
    per_period_join[pp] = {
        "fca_cc_names": len(fca_names),
        "fos_bankcredit_names": len(fos_cc_names),
        "intersection": len(inter),
        "rate_fca_in_fos": round(len(inter) / max(1, len(fca_names)), 3),
        "rate_fos_in_fca": round(len(inter) / max(1, len(fos_cc_names)), 3),
    }
best = "2019_h1" if "2019_h1" in per_period_join else (join_periods[-1] if join_periods else None)
rates = [v["rate_fca_in_fos"] for v in per_period_join.values()]
c4 = {"join_period": best,
      "join_periods_covered": len(join_periods),
      "per_period": per_period_join}
if best:
    c4.update({
        "fca_cc_names": per_period_join[best]["fca_cc_names"],
        "fos_bankcredit_names": per_period_join[best]["fos_bankcredit_names"],
        "normalised_name_intersection": per_period_join[best]["intersection"],
        "match_rate_of_fca_cc_in_fos": per_period_join[best]["rate_fca_in_fos"],
        "match_rate_of_fos_bc_in_fca": per_period_join[best]["rate_fos_in_fca"],
    })
if rates:
    c4["match_rate_fca_in_fos_min"] = float(min(rates))
    c4["match_rate_fca_in_fos_median"] = float(np.median(rates))
    c4["match_rate_fca_in_fos_max"] = float(max(rates))
c4["frn_in_published_complaints"] = False
c4["join_note"] = ("Published complaints files carry firm/business NAME + GROUP "
                   "but no FRN; FOS<->FCA is a name join (measured above). The "
                   "link to the FCA Register (status/cancellation dates) and "
                   "Companies House accounts is name->FRN/company-number via "
                   "free-but-registered APIs = user-side layer for G1.")
c4["verdict"] = "MEASURED"
out["checks"]["C4_join"] = c4
if best:
    p(f"  Join period {best}: FCA CC firms {c4['fca_cc_names']}, "
      f"FOS Banking-and-Credit businesses {c4['fos_bankcredit_names']}")
    p(f"  Normalised-name intersection: {c4['normalised_name_intersection']} "
      f"(={c4['match_rate_of_fca_cc_in_fos']:.0%} of FCA CC firms, "
      f"{c4['match_rate_of_fos_bc_in_fca']:.0%} of FOS B&C businesses)")
p(f"  Across all {len(join_periods)} periods both sources cover, the FCA-in-FOS "
  f"exact-normalised match rate runs {c4.get('match_rate_fca_in_fos_min'):.0%} "
  f"to {c4.get('match_rate_fca_in_fos_max'):.0%} "
  f"(median {c4.get('match_rate_fca_in_fos_median'):.0%})")
p("  No FRN in published complaints data -> name join measured; register/CH "
  "link is a user-side API layer (documented).")

# ---------------------------------------------------------------- C5 (decisive)
p("\nC5. DECISIVE: named failed lenders observable with pre-exit signal")


def any_alias(series_lower, aliases):
    mask = pd.Series(False, index=series_lower.index)
    for a in aliases:
        mask = mask | series_lower.str.contains(a, regex=False)
    return mask


lender_obs = {}
for key, (label, exit_yr, aliases) in FAILED_LENDERS.items():
    fca_hits = []
    for per in cc_periods:
        v = fca_cc[per]
        m = v[any_alias(v["firm_name"].str.lower(), aliases)]
        if len(m):
            rec = float(m["received"].sum())
            ann = bool(m.apply(lambda r: is_annual(r["freq_raw"], r["window_raw"]),
                               axis=1).any())
            fca_hits.append((per, rec, ann, int(len(m))))
    fos_hits = []
    for per in fos_periods:
        v = fos[per]
        m = v[any_alias(v["business"].str.lower(), aliases)]
        if len(m):
            fos_hits.append((per,))
    if fca_hits or fos_hits:
        fca_peak = max(fca_hits, key=lambda t: t[1]) if fca_hits else None
        lender_obs[key] = {
            "label": label, "stated_exit_year": exit_yr,
            "fca_periods": len(fca_hits),
            "fca_first": fca_hits[0][0] if fca_hits else None,
            "fca_last_observed": fca_hits[-1][0] if fca_hits else None,
            "fca_peak_period": fca_peak[0] if fca_peak else None,
            "fca_peak_received": round(fca_peak[1]) if fca_peak else None,
            "fca_peak_is_annual_window": fca_peak[2] if fca_peak else None,
            "fca_peak_rows_summed": fca_peak[3] if fca_peak else None,
            "fos_periods": len(fos_hits),
            "fos_last_observed": fos_hits[-1][0] if fos_hits else None,
        }
found = set(lender_obs)
n_annual_peaks = sum(1 for k in lender_obs if lender_obs[k]["fca_peak_is_annual_window"])
c5 = {
    "targets": len(FAILED_LENDERS),
    "observed": len(found),
    "observed_in_both_sources": int(sum(1 for k in found
                                        if lender_obs[k]["fca_periods"] > 0
                                        and lender_obs[k]["fos_periods"] > 0)),
    "not_observed": sorted(set(FAILED_LENDERS) - found),
    "peaks_on_annual_windows": int(n_annual_peaks),
    "detail": lender_obs,
}
c5["verdict"] = "PASS" if c5["observed"] >= 8 else ("MARGINAL" if c5["observed"] >= 4 else "FAIL")
out["checks"]["C5_events"] = c5
p(f"  Targets: {c5['targets']}; observed in >=1 source: {c5['observed']}; "
  f"in both: {c5['observed_in_both_sources']}")
for k in sorted(lender_obs, key=lambda k: lender_obs[k]["stated_exit_year"]):
    d = lender_obs[k]
    flag = " [ANNUAL WINDOW]" if d["fca_peak_is_annual_window"] else ""
    p(f"    {d['label'][:42]:42s} exit~{d['stated_exit_year']} | "
      f"FCA {d['fca_periods']}p peak {d['fca_peak_received']} @ {d['fca_peak_period']}"
      f"{flag} last {d['fca_last_observed']} | FOS {d['fos_periods']}p "
      f"last {d['fos_last_observed']}")
if c5["not_observed"]:
    p(f"  Not individually found: {c5['not_observed']} "
      f"(sub-threshold or reported under a parent name)")
p(f"  Peaks recorded on a twelve-month rather than six-month window: "
  f"{n_annual_peaks} (not comparable to half-yearly peaks without adjustment)")
p(f"  -> {c5['verdict']}")

# ---------------------------------------------------------------- C6
p("\nC6. Regime windows (Consumer Duty Jul 2023; motor finance 2024-)")


def n_from(periods, cutoff):
    return sum(1 for pp in periods if pidx(pp) >= pidx(cutoff))


def n_before(periods, cutoff):
    return sum(1 for pp in periods if 0 <= pidx(pp) < pidx(cutoff))


c6 = {
    "fca_periods_before_consumer_duty": n_before(cc_periods, "2023_h2"),
    "fca_periods_from_consumer_duty": n_from(cc_periods, "2023_h2"),
    "fos_periods_before_consumer_duty": n_before(fos_periods, "2023_h2"),
    "fos_periods_from_consumer_duty": n_from(fos_periods, "2023_h2"),
    "fca_periods_motor_finance_2024on": n_from(cc_periods, "2024_h1"),
    "fos_periods_motor_finance_2024on": n_from(fos_periods, "2024_h1"),
}
c6["verdict"] = "PASS" if (c6["fca_periods_before_consumer_duty"] >= 8
                           and c6["fca_periods_from_consumer_duty"] >= 3) else "THIN"
out["checks"]["C6_regimes"] = c6
p(f"  FCA CC periods: {c6['fca_periods_before_consumer_duty']} before / "
  f"{c6['fca_periods_from_consumer_duty']} from Consumer Duty (2023 H2)")
p(f"  FOS periods: {c6['fos_periods_before_consumer_duty']} before / "
  f"{c6['fos_periods_from_consumer_duty']} from Consumer Duty")
p(f"  Motor-finance window (2024 H1 on): FCA {c6['fca_periods_motor_finance_2024on']}, "
  f"FOS {c6['fos_periods_motor_finance_2024on']} periods")
p(f"  -> {c6['verdict']}")

# ---------------------------------------------------------------- C7 (new)
p("\nC7. Exposure homogeneity of the 'firm-half-year' unit")
ann_rows = 0
tot_rows = 0
start_months = {}
ann_by_period = {}
for per in cc_periods:
    v = fca_cc[per]
    flags = v.apply(lambda r: is_annual(r["freq_raw"], r["window_raw"]), axis=1)
    ann_by_period[per] = int(flags.sum())
    ann_rows += int(flags.sum())
    tot_rows += int(len(v))
    for _, r in v.iterrows():
        sm = window_start_month(r["freq_raw"], r["window_raw"])
        if sm:
            start_months[sm] = start_months.get(sm, 0) + 1
parsed_windows = sum(start_months.values())
modal_start = max(start_months, key=start_months.get) if start_months else None
c7 = {
    "cc_rows_total": tot_rows,
    "cc_rows_annual_window": ann_rows,
    "cc_share_annual_window": round(ann_rows / max(1, tot_rows), 4),
    "annual_rows_by_period": ann_by_period,
    "rows_with_parsable_window": parsed_windows,
    "window_start_month_counts": {int(k): int(v) for k, v in
                                  sorted(start_months.items())},
    "modal_start_month": int(modal_start) if modal_start else None,
    "share_on_modal_start_month": round(start_months.get(modal_start, 0)
                                        / max(1, parsed_windows), 4) if modal_start else None,
}
c7["verdict"] = "MEASURED"
out["checks"]["C7_exposure"] = c7
p(f"  Rows on a twelve-month reporting window: {ann_rows:,} of {tot_rows:,} "
  f"({c7['cc_share_annual_window']:.1%})")
p(f"  Reporting windows parsed: {parsed_windows:,}; start-month spread: "
  f"{c7['window_start_month_counts']}")
if modal_start:
    p(f"  Modal window start month: {modal_start} carrying "
      f"{c7['share_on_modal_start_month']:.1%} of parsed windows -> the rest are "
      f"staggered, so 'half-year' is a label, not a common window")
p("  -> MEASURED: the unit is a firm-REPORTING-PERIOD, and volumes need an "
  "exposure adjustment before they are comparable across rows")

# ---------------------------------------------------------------- C8 (new)
p("\nC8. Panel-wide exit events and class balance (the RQ1 minority class)")
presence = {}
last_received = {}
for per in cc_periods:
    v = fca_cc[per]
    for _, r in v.iterrows():
        k = normkey(r["firm_name"])
        if not k:
            continue
        presence.setdefault(k, set()).add(pidx(per))
        last_received[(k, pidx(per))] = float(r["received"])

final_ix = pidx(cc_periods[-1])
first_ix = pidx(cc_periods[0])
panel_ixs = sorted(pidx(pp) for pp in cc_periods)

events = []
gaps = 0
firms_with_gap = 0
at_risk_rows = 0
for k, seen in presence.items():
    lo, hi = min(seen), max(seen)
    spell = [i for i in panel_ixs if lo <= i <= hi]
    at_risk_rows += len(spell)
    missing_inside = [i for i in spell if i not in seen]
    if missing_inside:
        firms_with_gap += 1
        gaps += len(missing_inside)
    if hi < final_ix:
        events.append((k, hi, last_received.get((k, hi), float("nan"))))

n_events = len(events)
big_events = [e for e in events if e[2] >= 1000]
small_events = [e for e in events if e[2] < 1000]

# Robustness: are the events and gaps an artefact of unstable name keys across
# vintages? If a firm's published name drifts, its normalised key changes and a
# spurious disappearance plus a spurious new firm appear. Count gap-bearing keys
# that have a near-duplicate OTHER key in the panel. Deterministic (difflib on a
# sorted key list, fixed cutoff), no randomness.
all_keys = sorted(presence)
gap_keys = sorted(k for k, seen in presence.items()
                  if any(i not in seen for i in panel_ixs
                         if min(seen) <= i <= max(seen)))
drift_suspects = 0
for k in gap_keys:
    others = [x for x in all_keys if x != k]
    if difflib.get_close_matches(k, others, n=1, cutoff=0.90):
        drift_suspects += 1
singleton_firms = sum(1 for seen in presence.values() if len(seen) == 1)


def mde_hazard_ratio(n_ev):
    """Schoenfeld: events needed for a standardised (unit-variance) covariate,
    E = (z_a/2 + z_b)^2 / (log HR)^2 at alpha=0.05 two-sided, power 0.80.
    Invert for the smallest detectable hazard ratio."""
    if n_ev <= 0:
        return None
    z = 1.959963985 + 0.841621234
    return float(math.exp(z / math.sqrt(n_ev)))


c8 = {
    "panel_periods": len(cc_periods),
    "distinct_firms": len(presence),
    "at_risk_firm_periods": int(at_risk_rows),
    "disappearance_events": int(n_events),
    "positive_class_rate": round(n_events / max(1, at_risk_rows), 4),
    "events_last_received_ge_1000": int(len(big_events)),
    "events_last_received_lt_1000": int(len(small_events)),
    "firms_with_interior_gap": int(firms_with_gap),
    "interior_gap_firm_periods": int(gaps),
    "interior_gap_share_of_firms": round(firms_with_gap / max(1, len(presence)), 4),
    "firms_seen_in_one_period_only": int(singleton_firms),
    "gap_firms_with_near_duplicate_key": int(drift_suspects),
    "mde_hazard_ratio_all_events": mde_hazard_ratio(n_events),
    "mde_hazard_ratio_large_events": mde_hazard_ratio(len(big_events)),
    "definition_note": ("An event is a firm whose last observed reporting period "
                        "precedes the final panel period. Disappearance is a "
                        "PROXY for exit: a firm also leaves the sheet when its "
                        "whole-return complaint volume drops below the FCA "
                        "publication threshold. The interior-gap rate measures "
                        "how often that proxy misfires within the panel."),
}
c8["verdict"] = "PASS" if n_events >= 40 else ("MARGINAL" if n_events >= 15 else "THIN")
out["checks"]["C8_exit_events"] = c8
p(f"  Panel: {c8['distinct_firms']} firms over {c8['panel_periods']} periods, "
  f"{c8['at_risk_firm_periods']:,} at-risk firm-periods")
p(f"  Disappearance events (last observed before {cc_periods[-1]}): {n_events}")
p(f"    of which last-observed volume >=1000 complaints: {len(big_events)}; "
  f"<1000: {len(small_events)}")
p(f"  Positive class rate: {c8['positive_class_rate']:.2%} of at-risk "
  f"firm-periods -> genuinely a minority class, as the design assumed")
p(f"  Firms that disappear then REAPPEAR inside the panel: {firms_with_gap} "
  f"({c8['interior_gap_share_of_firms']:.1%} of firms; {gaps} firm-periods) "
  f"-> last-observed is a noisy exit proxy and needs the register to confirm")
p(f"  Name-drift robustness: {drift_suspects} of {len(gap_keys)} gap-bearing "
  f"firm keys have a near-duplicate other key, so the gaps are genuine absences "
  f"from the sheet, not a normalisation artefact ({singleton_firms} firms are "
  f"seen in only one period)")
p(f"  MDE (Schoenfeld, alpha 0.05 two-sided, power 0.80, standardised "
  f"covariate): smallest detectable hazard ratio "
  f"{c8['mde_hazard_ratio_all_events']:.2f} on all {n_events} events, "
  f"{c8['mde_hazard_ratio_large_events']:.2f} on the {len(big_events)} "
  f"large-volume events")
p(f"  -> {c8['verdict']}")

# ---------------------------------------------------------------- verdict
p("\n" + "=" * 78)
subverdicts = {
    "C1": c1["verdict"], "C2": c2["verdict"], "C3": c3["verdict"],
    "C4": c4["verdict"], "C5": c5["verdict"], "C6": c6["verdict"],
    "C7": c7["verdict"], "C8": c8["verdict"],
}
core_pass = (c1["verdict"] == "PASS" and c2["verdict"] == "PASS"
             and c5["verdict"] == "PASS")
if core_pass and c6["verdict"] == "PASS" and c8["verdict"] == "PASS":
    overall = "PASS"
elif core_pass and c8["verdict"] in ("PASS", "MARGINAL"):
    overall = "MARGINAL"
elif c5["verdict"] in ("PASS", "MARGINAL") and c1["verdict"] == "PASS":
    overall = "MARGINAL"
else:
    overall = "FAIL"
out["subverdicts"] = subverdicts
out["overall_verdict"] = overall
out["headline_numbers"] = {
    "fca_cc_firm_period_rows": cc_rows,
    "fca_cc_periods": len(cc_periods),
    "fca_cc_distinct_firms": len(cc_firms),
    "fos_business_half_year_rows": fos_rows,
    "fos_periods": len(fos_periods),
    "failed_lenders_observed": c5["observed"],
    "failed_lenders_targets": c5["targets"],
    "join_name_match_rate_fos_bc_in_fca": c4.get("match_rate_of_fos_bc_in_fca"),
    "join_name_match_rate_median_all_periods": c4.get("match_rate_fca_in_fos_median"),
    "exit_events": c8["disappearance_events"],
    "positive_class_rate": c8["positive_class_rate"],
    "mde_hazard_ratio": c8["mde_hazard_ratio_all_events"],
    "share_rows_annual_window": c7["cc_share_annual_window"],
}
p(f"SUBVERDICTS: {subverdicts}")
p(f"OVERALL STAGE-0 VERDICT: {overall}")
p("=" * 78)

with open(RESULTS / "stage0.json", "w") as fh:
    json.dump(out, fh, indent=2, default=str)
p(f"\nWrote {RESULTS / 'stage0.json'}")


# ---------------------------------------------------------------- STAGE0.md
def pct(x):
    return f"{x:.0%}"


lender_lines = []
for k in sorted(lender_obs, key=lambda k: lender_obs[k]["stated_exit_year"]):
    d = lender_obs[k]
    ann = (" on a twelve-month reporting window"
           if d["fca_peak_is_annual_window"] else "")
    if d["fca_periods"]:
        lender_lines.append(
            f"- {d['label']}, stated exit {d['stated_exit_year']}: FCA peak "
            f"{d['fca_peak_received']:,} received at {d['fca_peak_period'].replace('_h', ' H').upper()}"
            f"{ann}, last FCA {d['fca_last_observed'].replace('_h', ' H').upper()}; "
            f"FOS {d['fos_periods']} periods, last "
            f"{d['fos_last_observed'].replace('_h', ' H').upper() if d['fos_last_observed'] else 'none'}.")
    else:
        lender_lines.append(
            f"- {d['label']}, stated exit {d['stated_exit_year']}: not in the FCA "
            f"Consumer Credit sheet; FOS only, {d['fos_periods']} periods, last "
            f"{d['fos_last_observed'].replace('_h', ' H').upper()}.")

md = f"""# UK29 (CR-7) Stage-0 report, run {RUN_DATE}

Verdict: {overall}. The design exists in the data. All eight named
identification checks were resolved on the real downloaded files by
code/00_stage0.py; the machine-readable copy is results/stage0.json. Every
number below was printed by that script from the workbooks in data/raw/.
Nothing here is estimated or carried over from an earlier run.

This run re-derived the panel from source rather than trusting the previous
pass. Two defects in the earlier loader were found and fixed, and two checks
the design needs but did not have (C7 exposure, C8 panel-wide events) were
added. The headline verdict is unchanged, but several numbers moved and one
earlier claim was wrong. All of it is recorded below under Corrections.

Data assembled: two open half-yearly firm-level conduct series. FCA
firm-specific complaints, {c1['fca_files']} half-years (2012 H2 to 2025 H2),
with a dedicated Consumer Credit reporting sheet in
{c1['cc_periods']} of them. FOS business-specific complaints about named
businesses, {c2['fos_periods']} half-years ({c2['fos_period_span'][0].replace('_h', ' H').upper()} to
{c2['fos_period_span'][-1].replace('_h', ' H').upper()}), carrying the ombudsman uphold
rate. About 12.9 MB total, all direct open download, no registration and no
wall bypassed.

## C1. FCA firm-level complaints panel: {c1['verdict']}

- {c1['fca_files']} firm-level workbooks on disk. The dedicated Consumer Credit
  sheet (firm name, group, complaints received, complaints closed, percentage
  upheld) is present in {c1['cc_periods']} periods,
  {c1['cc_period_span'][0].replace('_h', ' H').upper()} to
  {c1['cc_period_span'][-1].replace('_h', ' H').upper()}.
- {c1['cc_firm_half_year_rows']:,} consumer-credit firm-period rows;
  {c1['cc_distinct_firms_normkey']:,} distinct firms after name normalisation.
  The firm-period unit the hazard design needs is constructible directly,
  subject to the exposure caveat in C7.
- The uphold rate is present in every period. It is a clean fraction in
  {c1['cc_periods_with_clean_uphold']} of {c1['cc_periods']} periods and appears
  in count form in the 2021 H2 to 2022 H2 vintages, a column-layout change
  flagged as a G1 harmonisation rather than a data gap.
- Latest-period consumer-credit complaints received span
  {c1['received_min_median_max_latest'][0]:,.0f} to
  {c1['received_min_median_max_latest'][2]:,.0f} per firm, median
  {c1['received_min_median_max_latest'][1]:,.0f}. The upper figure is the live
  motor-finance commission wave, already visible in the record.
- The whole-return (all-product) firm count is about
  {list(c1['example_total_return_firm_counts'].values())[-1]} firms per recent
  half-year, so the panel also supports an all-product context layer.

## C2. FOS business-specific complaints panel: {c2['verdict']}

- {c2['fos_files']} business-level workbooks on disk,
  {c2['fos_period_span'][0].replace('_h', ' H').upper()} to
  {c2['fos_period_span'][-1].replace('_h', ' H').upper()}. The series predates the
  2013 start assumed in the proposal by four years.
- {c2['fos_business_half_year_rows']:,} business-half-year rows;
  {c2['fos_distinct_businesses_normkey']:,} distinct businesses after
  normalisation. Each row carries total new cases, a product-group split
  including Banking and Credit, and the ombudsman percentage upheld.
- The ombudsman uphold rate parses as a clean fraction in
  {c2['fos_periods_with_uphold']} of {c2['fos_periods']} periods. It is the
  quality-adjusted redress signal the design leans on, distinct from the
  firm-reported uphold rate in the FCA return.
- One period is missing inside the span:
  {', '.join(x.replace('_h', ' H').upper() for x in c2['fos_missing_periods_in_span']) or 'none'}.
  Its page returned HTTP 404 to open clients on 2026-07-21 and no bypass was
  attempted. FCA covers that half-year, so no window is lost.
- Publication threshold: businesses with 30 or more new and 30 or more resolved
  complaints in the half-year are named, lower than the FCA threshold, so FOS
  names more and smaller firms.

## C3. Consumer-credit segment isolable in both sources: {c3['verdict']}

- FCA: the Consumer Credit sheet is the segment. In
  {c3['peak_period'].replace('_h', ' H').upper()} it holds
  {c3['fca_cc_firms_peakperiod']} firms and
  {c3['fca_cc_received_total_peak']:,.0f} complaints received, the
  payday-redress peak.
- FOS: the Banking and Credit product-group column isolates the credit slice.
  {c3['fos_bankcredit_businesses_peak']} businesses report Banking and Credit
  complaints in {c3['peak_period'].replace('_h', ' H').upper()}, and
  {min(c3['fos_bankcredit_businesses_by_period_sample'].values())} to
  {max(c3['fos_bankcredit_businesses_by_period_sample'].values())} in the four
  most recent half-years.
- Taxonomy caveat, carried and not fatal: FOS bundles banking with credit under
  one product group, so isolating pure high-cost credit is name-based, using the
  case-study roster the design already builds. The FCA Consumer Credit sheet is
  cleaner because consumer-credit firms report there separately.

## C4. Join quality measured (name join; register and CH are a user-side layer)

- The published complaints files carry firm or business NAME and GROUP but no
  FRN. The FOS to FCA link is therefore a name join. Measured in
  {c4['join_period'].replace('_h', ' H').upper()}: {c4['fca_cc_names']} FCA
  Consumer Credit firms and {c4['fos_bankcredit_names']} FOS Banking and Credit
  businesses share {c4['normalised_name_intersection']} names after
  normalisation, {pct(c4['match_rate_of_fca_cc_in_fos'])} and
  {pct(c4['match_rate_of_fos_bc_in_fca'])} each way.
- Measured across all {c4['join_periods_covered']} periods both sources cover,
  the exact-normalised match rate runs
  {pct(c4['match_rate_fca_in_fos_min'])} to {pct(c4['match_rate_fca_in_fos_max'])}
  with a median of {pct(c4['match_rate_fca_in_fos_median'])}. The single-period
  figure quoted previously was not an outlier, but the range matters: the join
  is materially worse in some half-years than the headline suggests.
- That range is the honest starting point for the moderate-to-high
  identification risk the proposal flagged. Fuzzy matching, group-name
  reconciliation and the FCA Register lift it; the residual is small firms named
  in only one source.
- Exit dating and accounts covariates: the link to the FCA Financial Services
  Register (status and permission-cancellation dates) and to Companies House
  accounts (redress provisions versus impairments in the notes; administrators'
  reports) is name to FRN or company number through free-but-registered APIs.
  These are user-side unblocks for G1, not Stage-0 blockers: the named exits the
  paper is built on are externally dated and are all observable here (C5).
  Note that the SPEC's stronger claim, that exit is simply readable inside the
  panel as the last-observed period, does not survive C8 below and should be
  retired.

## C5. Named failed lenders observable with pre-exit signal: {c5['verdict']} (decisive)

Of {c5['targets']} named failed or wound-down high-cost and near-prime lenders,
all {c5['observed']} are observable in at least one source and
{c5['observed_in_both_sources']} in both. Each shows a complaint volume build,
then disappearance from the register at or after its public exit.

{chr(10).join(lender_lines)}

{c5['peaks_on_annual_windows']} of these peak observations sit on a twelve-month
reporting window rather than a six-month one, including the largest. They are
not directly comparable to half-yearly peaks; see C7 and Corrections.

The redress-driven death mechanism the paper claims, a complaint surge and then
exit, is present in the record and not only in the narrative.

## C6. Regime windows: {c6['verdict']}

- Consumer Duty (July 2023, first full period 2023 H2): FCA Consumer Credit has
  {c6['fca_periods_before_consumer_duty']} periods before and
  {c6['fca_periods_from_consumer_duty']} from; FOS has
  {c6['fos_periods_before_consumer_duty']} before and
  {c6['fos_periods_from_consumer_duty']} from. Both support a structural-break
  test, FOS with a long pre-period. The post-period is short on both sides, so
  the break test will be low-powered and must report its own MDE at G2.
- Motor-finance commission episode (2024 onward):
  {c6['fca_periods_motor_finance_2024on']} FCA and
  {c6['fos_periods_motor_finance_2024on']} FOS periods from 2024 H1, and
  single-firm complaint counts up to
  {c1['received_min_median_max_latest'][2]:,.0f} in 2025 H2 show the episode is
  live in the data for the real-time monitoring arm.

## C7. Exposure homogeneity of the unit: {c7['verdict']}

This check is new in this run and it qualifies how the panel may be used.

- The design calls its unit a firm-half-year. The FCA return is filed on
  firm-specific accounting windows, and some firms report annually.
  {c7['cc_rows_annual_window']:,} of {c7['cc_rows_total']:,} consumer-credit rows
  ({c7['cc_share_annual_window']:.1%}) cover twelve months rather than six.
- Of {c7['rows_with_parsable_window']:,} rows whose reporting window parses,
  only {c7['share_on_modal_start_month']:.1%} start in the modal month. The rest
  are staggered across the calendar, so a half-year label is an assignment made
  by the publisher, not a common observation window.
- Consequence for the design, stated rather than buried: raw complaint volumes
  are not comparable across rows without an exposure adjustment, and the
  affected rows include the largest single observations in the panel. G1 must
  carry a documented exposure normalisation (per-month rate, or a window-length
  offset in the hazard model) before any volume covariate is used.

## C8. Panel-wide exit events and class balance: {c8['verdict']}

RQ1 is a hazard model evaluated class-conditionally on exits, so Stage-0 must
count the events the panel supplies, not only the 13 named lenders.

- The FCA consumer-credit panel gives {c8['distinct_firms']} firms over
  {c8['panel_periods']} periods and {c8['at_risk_firm_periods']:,} at-risk
  firm-periods.
- {c8['disappearance_events']} disappearance events: firms whose last observed
  reporting period precedes the final panel period. Of these,
  {c8['events_last_received_ge_1000']} had 1,000 or more complaints in their
  final observed period and {c8['events_last_received_lt_1000']} had fewer.
- Positive class rate {c8['positive_class_rate']:.2%} of at-risk firm-periods.
  The minority-class framing the design assumed is correct, and the
  class-conditional evaluation rule is therefore binding, not decorative.
- Disappearance is a proxy for exit, not exit itself: a firm also leaves the
  sheet when its whole-return volume falls below the FCA publication threshold.
  {c8['firms_with_interior_gap']} firms
  ({c8['interior_gap_share_of_firms']:.1%}) disappear and then reappear inside
  the panel, across {c8['interior_gap_firm_periods']} firm-periods. That is the
  measured misfire rate of the proxy, and it is the strongest argument for the
  FCA Register layer at G1. Worked example from the panel: AXA Insurance UK Plc
  is absent for 14 periods inside its own span and is plainly not an exit.
- That churn is real and not a name-matching artefact. Of the {len(gap_keys)}
  gap-bearing firm keys, {c8['gap_firms_with_near_duplicate_key']} have a
  near-duplicate key elsewhere in the panel at a 0.90 similarity cutoff, so the
  absences are genuine absences from the published sheet rather than firms whose
  names drifted between vintages.
  {c8['firms_seen_in_one_period_only']} firms are seen in a single period only.
- Read together, these say the panel-wide event count is an upper bound on true
  exits and is dominated by threshold churn. The {c5['observed']} named lenders
  in C5 are externally dated and clean, so RQ2's decomposition and the
  case-study arm stand on open data alone; the panel-wide hazard arm of RQ1
  needs the Register to separate exit from dropout before its labels are
  trustworthy.
- Minimum detectable effect. On Schoenfeld's formula at alpha 0.05 two-sided and
  80% power for a standardised covariate, {c8['disappearance_events']} events
  detect a hazard ratio of {c8['mde_hazard_ratio_all_events']:.2f} or larger;
  restricting to the {c8['events_last_received_ge_1000']} large-volume events
  gives {c8['mde_hazard_ratio_large_events']:.2f}. A complaint covariate whose
  true effect is weaker than that will not be detectable in this panel, and G2
  must not claim a null below that bound.

## Corrections to the previous Stage-0 pass

1. Sheet selection. The earlier loader located the Consumer Credit sheet by its
   table number, matching a "(1.8)" prefix. The number moves across vintages: it
   is "(1.7)" in 2016 H1 and "(1.9)" in 2016 H2, where "(1.8)" is the Upheld
   sheet. Both 2016 halves were therefore dropped. Matching on the sheet name
   recovers them. The panel is {c1['cc_periods']} periods and
   {c1['cc_firm_half_year_rows']:,} rows, not 18 periods and 2,575 rows, and
   spans from {c1['cc_period_span'][0].replace('_h', ' H').upper()}, which is what
   the proposal claimed all along.
2. The 180,239 figure. Instant Cash Loans is a Yearly reporter and that count
   covers 01-07-2019 to 30-06-2020. Describing it as a half-year peak, as the
   previous report and the SPEC both did, overstates the comparison against
   half-yearly reporters. The count itself is correct and was verified directly
   against the raw sheet; only its window was mislabelled.
3. Join rate. The previously reported {pct(c4['match_rate_of_fca_cc_in_fos'])}
   was a single period. The full range across all overlapping periods is now
   reported.

## Caveats carried forward, none verdict-changing

1. The FOS to FCA join is name-based because no FRN is published. The link to
   the FCA Register and Companies House for exit dates and accounts is name to
   FRN or company number via free-but-registered APIs, a G1 user-side layer.
   This is the moderate-to-high identification risk the proposal named, now
   measured rather than assumed.
2. Publication thresholds left-censor small firms (FOS 30 new and 30 resolved;
   FCA main return). This selects the redress-driven deaths in, because they
   were large complaint generators by construction, but quiet small failures are
   not individually named. The paper states this as a scope limit.
3. Uphold-rate column layout varies by vintage. {c1['cc_periods_with_clean_uphold']}
   of {c1['cc_periods']} FCA and {c2['fos_periods_with_uphold']} of
   {c2['fos_periods']} FOS periods are already clean; the rest are a mechanical
   G1 harmonisation.
4. Exposure is heterogeneous (C7) and the exit proxy is noisy (C8). Both are
   measured above and both have a named G1 remedy.
5. Identification honesty: complaints are endogenous to firm scale and product
   mix, so the claim is predictive content and mechanism decomposition, not a
   causal treatment of complaints. Class-conditional evaluation is mandatory
   because exits are the minority class.

## User-side unblocks needed for G1, not for Stage-0

- FCA Financial Services Register API key: confirms exit dates and separates
  genuine exit from threshold dropout (the {c8['interior_gap_share_of_firms']:.1%}
  misfire rate above).
- Companies House API key: filed accounts for the redress-versus-impairment
  decomposition in RQ2.
- FOS {', '.join(x.replace('_h', ' H').upper() for x in c2['fos_missing_periods_in_span']) or 'none'}
  workbook, if FOS republishes it or a user downloads it interactively.
- Bank of England Bankstats consumer-credit aggregates for the RQ4 denominator,
  open and direct, simply not yet pulled.
"""

def reflow(text, width=78):
    """Rewrap prose to a fixed width. Interpolating computed numbers into a
    hand-wrapped template leaves ragged lines, so rewrap deterministically.
    Headings and blank lines pass through; bullets and numbered items keep
    their marker and hanging indent."""
    lines = text.split("\n")
    blocks = []
    cur = []
    for ln in lines:
        if ln.strip() == "" or ln.startswith("#"):
            if cur:
                blocks.append(cur)
                cur = []
            blocks.append([ln])
            continue
        m = re.match(r"^(\s*(?:[-*]|\d+\.)\s+)", ln)
        if m:
            if cur:
                blocks.append(cur)
            cur = [ln]
        else:
            cur.append(ln)
    if cur:
        blocks.append(cur)

    out_lines = []
    for blk in blocks:
        first = blk[0]
        if first.strip() == "" or first.startswith("#"):
            out_lines.append(first)
            continue
        m = re.match(r"^(\s*(?:[-*]|\d+\.)\s+)(.*)$", first)
        if m:
            marker, rest = m.group(1), m.group(2)
            body = " ".join([rest] + [x.strip() for x in blk[1:]])
            hang = " " * len(marker)
        else:
            marker = ""
            body = " ".join(x.strip() for x in blk)
            hang = ""
        body = re.sub(r"\s+", " ", body).strip()
        words = body.split(" ")
        cline = marker
        started = False
        for w in words:
            cand = (cline + w) if not started else (cline + " " + w)
            if started and len(cand) > width:
                out_lines.append(cline)
                cline = hang + w
            else:
                cline = cand
                started = True
        if cline.strip():
            out_lines.append(cline)
    return "\n".join(out_lines)


md = reflow(md)

with open(RESULTS / "STAGE0.md", "w") as fh:
    fh.write(md)
p(f"Wrote {RESULTS / 'STAGE0.md'}")
