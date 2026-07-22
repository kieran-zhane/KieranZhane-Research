"""UK29 shared library: loaders, normalisation, period arithmetic, the
verified-exit roster, and small statistics helpers (Wilson interval, MDE).

Everything is deterministic. Loader logic extends code/00_stage0.py (the
Stage-0 gate): the Consumer Credit sheet is located by NAME, the uphold
column is harmonised across vintages (fraction form in most, count form in
the 2021 H2 to 2022 H2 files), and every row carries an exposure length in
months parsed from its own reporting window so that volumes are comparable
across staggered firm-specific windows (Stage-0 check C7).
"""

import glob
import math
import os
import re

import numpy as np
import pandas as pd

WS_ROOT = ("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
           "Portfolio/Summer 2026 Research/05-paper-workspaces/"
           "UK29-complaints-lender-exit")

RAW_FCA = os.path.join(WS_ROOT, "data", "raw", "fca_firm")
RAW_FOS = os.path.join(WS_ROOT, "data", "raw", "fos_business")
PROCESSED = os.path.join(WS_ROOT, "data", "processed")
RESULTS = os.path.join(WS_ROOT, "results")

SEED = 0

PERIOD_ORDER = [f"{y}_{h}" for y in range(2009, 2027) for h in ("h1", "h2")]

# ---------------------------------------------------------------- period utils


def canon(per):
    m = re.match(r"^(h[12])_(\d{4})$", per)
    if m:
        return f"{m.group(2)}_{m.group(1)}"
    return per


def pidx(per):
    per = canon(per)
    return PERIOD_ORDER.index(per) if per in PERIOD_ORDER else -1


def period_label(per):
    return per.replace("_h", " H").upper()


def nominal_end(per):
    """Nominal (year, month) end of a canonical period label."""
    y, h = per.split("_")
    return (int(y), 6 if h == "h1" else 12)


# ---------------------------------------------------------------- name utils


def norm(s):
    return re.sub(r"\s+", " ", str(s)).strip()


def normkey(s):
    s = str(s).lower()
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = re.sub(r"\b(limited|ltd|plc|llc|llp|uk|group|holdings|company|"
               r"the|and|co)\b", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


# ------------------------------------------------- reporting-window parsing

MONTHS = ("january february march april may june july august september "
          "october november december").split()
MON_IX = {m: i + 1 for i, m in enumerate(MONTHS)}


def parse_window(text):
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
        m = re.match(r"^(\d{4})[-/](\d{1,2})[-/](\d{1,2})$", s)
        if m:
            return (int(m.group(1)), int(m.group(2)))
        return None

    sa, sb = one(a), one(b)
    if sa is None or sb is None:
        return None
    return sa, sb


def window_months(text):
    w = parse_window(text)
    if w is None:
        return None
    (y1, m1), (y2, m2) = w
    return (y2 - y1) * 12 + (m2 - m1) + 1


def row_exposure(freq_raw, window_raw):
    """(months, end_year, end_month, source). Precedence: parsed window in the
    window column, parsed window in the frequency column (some vintages swap
    them), the frequency label, then the 6-month default."""
    for src in (window_raw, freq_raw):
        w = parse_window(src)
        if w is not None:
            (y1, m1), (y2, m2) = w
            months = (y2 - y1) * 12 + (m2 - m1) + 1
            if 1 <= months <= 24:
                return months, y2, m2, "window"
    f = str(freq_raw).lower()
    if "year" in f and "half" not in f and "bi" not in f:
        return 12, None, None, "freq_label"
    if "half" in f or "bi" in f or "semi" in f:
        return 6, None, None, "freq_label"
    return 6, None, None, "default"


# ----------------------------------------------------------------- FCA loader


def find_cc_sheet(sheet_names):
    cands = [s for s in sheet_names
             if "consumer credit" in s.lower() and "joint" not in s.lower()]
    return cands[0] if cands else None


def load_fca_cc(path):
    """FCA Consumer Credit sheet with harmonised uphold rate.

    Returns firm_name, firm_group, received, closed, upheld_rate (fraction in
    [0,1]), upheld_src ('fraction' | 'from_counts' | 'missing'), months,
    end_year, end_month, exposure_src.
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
        "firm_name": df[name_c].map(norm),
        "firm_group": df[grp_c].map(norm) if grp_c else "",
        "received": pd.to_numeric(df[rec_c], errors="coerce"),
        "closed": (pd.to_numeric(df[clo_c], errors="coerce")
                   if clo_c else np.nan),
        "freq_raw": (df[freq_c].map(lambda x: norm(x).lower())
                     if freq_c else ""),
        "window_raw": (df[win_c].map(lambda x: norm(x).lower())
                       if win_c else ""),
    })
    # Uphold harmonisation. Fraction-form vintages carry values in [0,1];
    # the 2021 H2 to 2022 H2 vintages carry a raw upheld COUNT, converted to
    # a rate against closed complaints where closed > 0.
    if up_c is not None:
        upv = pd.to_numeric(df[up_c], errors="coerce")
        share_le1 = upv.dropna().le(1).mean() if upv.notna().any() else 0.0
        is_frac = ("%" in up_c) or ("percent" in up_c) or share_le1 > 0.9
        if is_frac:
            out["upheld_rate"] = upv.clip(0, 1)
            out["upheld_src"] = np.where(upv.notna(), "fraction", "missing")
        else:
            with np.errstate(divide="ignore", invalid="ignore"):
                rate = upv / out["closed"]
            rate = rate.where((out["closed"] > 0) & upv.notna())
            out["upheld_rate"] = rate.clip(0, 1)
            out["upheld_src"] = np.where(rate.notna(), "from_counts",
                                         "missing")
    else:
        out["upheld_rate"] = np.nan
        out["upheld_src"] = "missing"
    out = out[out["firm_name"].notna() & (out["firm_name"] != "nan")
              & (out["firm_name"].str.strip() != "")]
    out = out[out["received"].notna()]
    expo = out.apply(lambda r: row_exposure(r["freq_raw"], r["window_raw"]),
                     axis=1, result_type="expand")
    expo.columns = ["months", "end_year", "end_month", "exposure_src"]
    out = pd.concat([out.reset_index(drop=True),
                     expo.reset_index(drop=True)], axis=1)
    return out.reset_index(drop=True)


def load_fca_context_bankcards(path):
    """Context (Provision) sheet: the FCA's own per-1,000-accounts metric for
    the banking-and-credit-cards product group. Returns firm_name, per1000, or
    None when the vintage has no such sheet (2016 H1 and earlier layouts)."""
    xl = pd.ExcelFile(path)
    ctx = [s for s in xl.sheet_names if "provision" in s.lower()]
    if not ctx:
        return None
    rawdf = pd.read_excel(path, sheet_name=ctx[0], header=None)
    hdr = None
    for i in range(min(14, len(rawdf))):
        cells = [norm(v).lower() for v in rawdf.iloc[i].tolist()]
        if any(c.startswith("firm name") for c in cells):
            hdr = i
            break
    if hdr is None:
        return None
    df = pd.read_excel(path, sheet_name=ctx[0], header=hdr)
    cols = [norm(c).lower() for c in df.columns]
    df.columns = [f"c{i}_{c}" for i, c in enumerate(cols)]
    name_cands = [c for c in df.columns if "firm name" in c]
    bc_c = next((c for c in df.columns if "banking" in c), None)
    if not name_cands or bc_c is None:
        return None
    # Some vintages carry two 'Firm Name' columns, the first holding the FRN;
    # choose the candidate with the most non-numeric values.
    def nonnum_share(col):
        v = df[col].dropna().astype(str)
        if not len(v):
            return 0.0
        return (~v.str.fullmatch(r"[\d.]+")).mean()
    name_c = max(name_cands, key=nonnum_share)
    out = pd.DataFrame({
        "firm_name": df[name_c].map(norm),
        "per1000_bankcards": pd.to_numeric(df[bc_c], errors="coerce"),
    })
    out = out[out["firm_name"].notna() & (out["firm_name"] != "nan")
              & (out["firm_name"].str.strip() != "")]
    return out.reset_index(drop=True)


# ----------------------------------------------------------------- FOS loader

FOS_STOP = {"business name", "nan", "", "average", "banking & credit",
            "mortgages & home finance"}


def _find_hdr(rawdf, maxr=6):
    for i in range(min(maxr, len(rawdf))):
        if any(str(v).strip().lower() == "business name"
               for v in rawdf.iloc[i].tolist()):
            return i
    return None


def load_fos(path):
    """FOS business file: business, group, total_new, bankcredit_new,
    ppi_new, total_upheld, bankcredit_upheld. Product columns located by their
    sub-label row (or embedded header in the 2025 layout), never by fixed
    position."""
    xl = pd.ExcelFile(path)
    news = next((s for s in xl.sheet_names if "new" in s.lower()), None)
    res = next((s for s in xl.sheet_names if "resolv" in s.lower()), None)
    if news is None:
        return None
    dn = pd.read_excel(path, sheet_name=news, header=None)
    hn = _find_hdr(dn)
    if hn is None:
        return None

    def product_col(rawdf, hi, token):
        hdr_cells = [str(v).strip().lower() for v in rawdf.iloc[hi].tolist()]
        for j, c in enumerate(hdr_cells):
            if token in c:
                return j, hi + 1
        if hi + 1 < len(rawdf):
            lab_cells = [str(v).strip().lower()
                         for v in rawdf.iloc[hi + 1].tolist()]
            for j, c in enumerate(lab_cells):
                if token in c:
                    return j, hi + 2
        return None, hi + 1

    bc_j, body_start = product_col(dn, hn, "banking")
    ppi_j, _ = product_col(dn, hn, "ppi")
    body = dn.iloc[body_start:].copy()
    body["business"] = body.iloc[:, 0].map(norm)
    body["group"] = body.iloc[:, 1].map(norm)
    body["total_new"] = pd.to_numeric(body.iloc[:, 2], errors="coerce")
    body["bankcredit_new"] = (pd.to_numeric(body.iloc[:, bc_j],
                                            errors="coerce")
                              if bc_j is not None else np.nan)
    body["ppi_new"] = (pd.to_numeric(body.iloc[:, ppi_j], errors="coerce")
                       if ppi_j is not None else np.nan)
    body = body[~body["business"].str.lower().isin(FOS_STOP)]
    body = body[body["business"].str.len() > 1]
    body = body[body["total_new"].notna()]
    newdf = body[["business", "group", "total_new", "bankcredit_new",
                  "ppi_new"]].reset_index(drop=True)

    up_map, bc_up_map = {}, {}
    if res is not None:
        dr = pd.read_excel(path, sheet_name=res, header=None)
        hr = _find_hdr(dr)
        if hr is not None:
            hdr_cells = [str(v).strip().lower() for v in dr.iloc[hr].tolist()]
            tot_j = next((j for j, c in enumerate(hdr_cells)
                          if "total %" in c), None)
            bc_j2, body_start2 = product_col(dr, hr, "banking")
            rb = dr.iloc[body_start2:].copy()
            rb["business"] = rb.iloc[:, 0].map(norm)
            rb = rb[~rb["business"].str.lower().isin(FOS_STOP)]
            rb = rb[rb["business"].str.len() > 1]
            for _, r in rb.iterrows():
                k = normkey(r["business"])
                if tot_j is not None:
                    v = pd.to_numeric(pd.Series([r.iloc[tot_j]]),
                                      errors="coerce").iloc[0]
                    if pd.notna(v):
                        up_map[k] = float(v)
                if bc_j2 is not None:
                    v = pd.to_numeric(pd.Series([r.iloc[bc_j2]]),
                                      errors="coerce").iloc[0]
                    if pd.notna(v):
                        bc_up_map[k] = float(v)
    newdf["total_upheld"] = newdf["business"].map(
        lambda b: up_map.get(normkey(b), np.nan))
    newdf["bankcredit_upheld"] = newdf["business"].map(
        lambda b: bc_up_map.get(normkey(b), np.nan))
    return newdf


# --------------------------------------------------------- verified exit roster
# The 13 named failed or wound-down lenders from the Stage-0 gate
# (code/00_stage0.py, results/STAGE0.md C5), with their publicly stated exit
# years. Exit is verifiable public record at year granularity: administration
# or liquidation filings at Companies House and Gazette notices (Wonga 2018;
# CashEuroNet 2019; CURO Transatlantic 2019; Instant Cash Loans 2019, CVA and
# wind-down; Elevate Credit International 2020; MYJAR 2020; Morses Club 2023),
# scheme of arrangement and closure of the home-collected credit division
# (Provident Personal Credit 2021; Greenwood Personal Credit 2021), announced
# managed wind-down (Amigo 2023), and cessation or authorisation lapse
# (Active Securities 2022; Oakam 2023; Bamboo 2025). Half-year-precise exit
# dating needs the FCA Register layer, which is a user-side unblock; this
# pipeline therefore uses YEAR granularity only and measures complaints
# strictly BEFORE the exit year, which is the conservative direction for the
# reverse-causality attack.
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
    "active securities": ("Active Securities / 247Moneybox", 2022,
                          ["active securities"]),
    "amigo": ("Amigo Loans (guarantor)", 2023, ["amigo"]),
    "morses club": ("Morses Club (home collected credit)", 2023,
                    ["morses club"]),
    "oakam": ("Oakam", 2023, ["oakam"]),
    "bamboo": ("Bamboo (near-prime)", 2025, ["bamboo limited"]),
}


def alias_mask(series_lower, aliases):
    mask = pd.Series(False, index=series_lower.index)
    for a in aliases:
        mask = mask | series_lower.str.contains(a, regex=False)
    return mask


# ------------------------------------------------------------------ statistics


def wilson(k, n, z=1.959963985):
    """Wilson score interval for a binomial proportion."""
    if n <= 0:
        return None, None, None
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return p, max(0.0, centre - half), min(1.0, centre + half)


def mde_hazard_ratio(n_ev, alpha_z=1.959963985, power_z=0.841621234):
    """Schoenfeld: smallest detectable hazard ratio for a standardised
    covariate at alpha 0.05 two-sided and 80 per cent power."""
    if n_ev <= 0:
        return None
    return float(math.exp((alpha_z + power_z) / math.sqrt(n_ev)))
