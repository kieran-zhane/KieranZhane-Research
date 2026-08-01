"""Real published panels and screening series.

Series specific by design. Nothing in this file is the procedure; the
procedure is meascore.py and it never imports this module.
"""

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
WS = CODE.parent
sys.path.insert(0, str(CODE / "v2r2"))
sys.path.insert(0, str(CODE / "v2"))
import r2common as R                                             # noqa: E402
import v2common as V                                             # noqa: E402

import meascore as M                                             # noqa: E402

RAW = WS / "data" / "raw"
UK16RAW = V.UK16 / "data" / "raw"

# ---------------------------------------------------------------- E&W, FCA
EW_CHRONOLOGY = {
    "publisher": "FCA and Bank of England, Mortgage Lenders and "
                 "Administrators Return",
    "moves": [
        {"quarter": "2016Q1", "moves_window": True,
         "event": "second charge lending included in the regulated section",
         "provenance": "workbook Notes sheet, row carrying 'From Q1 2016 2nd "
                       "charge lending is included in the regulated section'"},
        {"quarter": "2016Q2", "moves_window": True,
         "event": "Mortgage Credit Directive implementation, 21 March 2016",
         "provenance": "Directive 2014/17/EU; SI 2015/910"},
        {"quarter": "2016Q3", "moves_window": True,
         "event": "smearing tail of the same move",
         "provenance": "restriction-test register, smeared 2016Q1 to 2016Q3"},
    ],
    "integrity_candidates": [
        {"quarter": "2014Q2", "event": "consumer credit regulation transfers "
                                       "to the FCA"},
        {"quarter": "2015Q2", "event": "MCD early adoption period opens"}],
    "excluded_endpoint_years": [2016, 2017, 2020, 2021],
    "buffer_quarters": 6,
    "break_set": ["2014Q2", "2016Q2", "2020Q1"],
    # every quarter the restriction-test register dated from documentation,
    # so that an undocumented break scan cannot re-report a documented one
    "documented_quarters": ["2004Q4", "2014Q2", "2015Q2", "2016Q1", "2016Q2",
                            "2016Q3", "2017Q2", "2020Q1", "2020Q2", "2021Q2",
                            "2023Q2", "2023Q3"],
}


def ew_panel(first_year=2009, sheet="1.7", num="poss29", den="item5"):
    """Two-book quarterly panel, assembled by the headline's own loader."""
    fr = R.mlar_panel(sheet)
    out = {}
    for b in ("regulated", "non_regulated"):
        d = fr[b]
        keep = [q for q in d.index if int(q[:4]) >= first_year]
        f = pd.DataFrame(index=pd.Index(keep, name="quarter"))
        f["num"] = d.loc[keep, num].astype(float)
        f["den"] = d.loc[keep, den].astype(float)
        out[b] = f
    return out


def ew_raw_sheet(sheet="1.7"):
    return V.mlar(sheet)


# ------------------------------------------------------------ E&W, MoJ
_MOJ = {}


def moj_frame():
    if "df" not in _MOJ:
        df = pd.read_csv(UK16RAW / "CSVs" / "court CSV.csv", low_memory=False)
        df["quarter"] = df["Year"].astype(str) + df["Quarter"].astype(str)
        _MOJ["df"] = df
    return _MOJ["df"]


def moj_series(action, ptype="Mortgage", court=None):
    df = moj_frame()
    m = (df["possession_type"] == ptype)
    if action == "Orders":
        m &= df["possession_action"].isin(["Outright_Orders",
                                           "Suspended_Orders"])
    else:
        m &= (df["possession_action"] == action)
    if court is not None:
        m &= (df["court"] == court)
    s = df[m].groupby("quarter")["value"].sum(min_count=1)
    return s.sort_index(key=lambda ix: [M.qidx(q) for q in ix])


# ----------------------------------------------------------- Ireland, CBI
IE_NUM_ROWS = ["Repossessions: properties repossessed on foot of an order",
               "Repossessions: properties voluntarily surrendered/abandoned"]
IE_DEN_ROW = "Arrears: Total mortgage accounts in arrears"

_IE = {}


def ie_raw():
    if "df" not in _IE:
        d = V.load_cbi()
        _IE["df"] = d
    return _IE["df"]


def ie_series(rows, entities=("Banks", "Non-Banks"), formats=("PDH", "BTL")):
    d = ie_raw()
    m = (d["Row"].isin(rows) & d["Entity Group"].isin(entities)
         & d["Format"].isin(formats) & (d["Observation Type"] == "Number")
         & d["n_accounts"].notna())
    s = d[m].groupby("quarter")["n_accounts"].sum(min_count=1)
    return s.sort_index(key=lambda ix: [M.qidx(q) for q in ix])


def ie_panel(formats=("PDH", "BTL")):
    out = {}
    for b in ("Banks", "Non-Banks"):
        num = ie_series(IE_NUM_ROWS, entities=(b,), formats=formats)
        den = ie_series([IE_DEN_ROW], entities=(b,), formats=formats)
        idx = sorted(set(num.index) | set(den.index),
                     key=lambda q: M.qidx(q))
        f = pd.DataFrame(index=pd.Index(idx, name="quarter"))
        f["num"] = num.reindex(idx).astype(float)
        f["den"] = den.reindex(idx).astype(float)
        out[b] = f
    return out


# ------------------------------------------------------------- Spain, CGPJ
def cgpj_sheet(sheet):
    p = RAW / "cgpj_series_crisis_tsj_2026T1.xlsx"
    t = pd.read_excel(p, sheet_name=sheet, header=None)
    hdr = None
    for i in range(min(20, len(t))):
        row = t.iloc[i].astype(str)
        if row.str.match(r"^\d\d-T[1-4]$").sum() >= 4:
            hdr = i
            break
    if hdr is None:
        raise RuntimeError(f"no quarter header row in {sheet}")
    cols, labs = [], []
    for j in range(t.shape[1]):
        v = str(t.iloc[hdr, j]).strip()
        if re.match(r"^\d\d-T[1-4]$", v):
            cols.append(j)
            labs.append(f"20{v[:2]}Q{v[-1]}")
    rows = {}
    for i in range(hdr + 1, len(t)):
        nm = t.iloc[i, 1]
        if not isinstance(nm, str) or not nm.strip():
            continue
        vals = pd.to_numeric(t.iloc[i, cols], errors="coerce").values
        key = nm.strip()
        if key in rows:
            continue
        rows[key] = pd.Series(vals.astype(float), index=labs)
    return rows


# ------------------------------------------------------------- Spain, INE
def ine_series():
    p = RAW / "ine_eh_24468.csv"
    t = pd.read_csv(p, sep=";", encoding="utf-8-sig")
    t.columns = [c.strip() for c in t.columns]
    t = t[t[t.columns[0]].astype(str).str.contains("principal", case=False)]
    q = t["Periodo"].astype(str).str.replace("T", "Q", regex=False)
    v = pd.to_numeric(t["Total"].astype(str).str.replace(".", "", regex=False)
                      .str.replace(",", ".", regex=False), errors="coerce")
    s = pd.Series(v.values, index=q.values).dropna()
    s = s[~s.index.duplicated()]
    return s.sort_index(key=lambda ix: [M.qidx(x) for x in ix])
