"""Minimal ODS reader for the MoJ possession statistics workbook.

The shared venv has no odfpy and the programme forbids installing one, so the
national tables are read straight out of the OpenDocument zip with the standard
library. Only what UK16 needs is implemented: a sheet as a list of rows of
strings, with repeat counts expanded.

Two MoJ tables matter here.

  Table_1  Mortgage possession workload in the county courts of England and
           Wales, 1987 to 2026 Q1, annual to 2008 and quarterly from 2009 Q1.
           Its last column is "Properties taken into possession in UK", the
           UK Finance (formerly CML) lender series. That column is the only
           UK-scope possession count in the MoJ publication and it is what
           lets UK16 put a third, independent numerator against the UK MLAR
           arrears denominator.

  Data_3   Mean and median weeks from mortgage possession claim to order, to
           warrant and to repossession, quarterly from 2005 Q1. The court
           throughput and backlog measure.
"""

import re
import xml.etree.ElementTree as ET
import zipfile

import numpy as np
import pandas as pd

T = "urn:oasis:names:tc:opendocument:xmlns:table:1.0"


def ods_grid(path, sheet, max_repeat=50):
    z = zipfile.ZipFile(path)
    root = ET.fromstring(z.read("content.xml"))
    for tbl in root.iter(f"{{{T}}}table"):
        if tbl.get(f"{{{T}}}name") != sheet:
            continue
        grid = []
        for r in tbl.iter(f"{{{T}}}table-row"):
            rr = int(r.get(f"{{{T}}}number-rows-repeated", 1))
            rr = 1 if rr > max_repeat else rr
            cells = []
            for c in r.iter(f"{{{T}}}table-cell"):
                txt = "".join(c.itertext()).strip()
                rep = int(c.get(f"{{{T}}}number-columns-repeated", 1))
                rep = 1 if rep > max_repeat else rep
                cells.extend([txt] * rep)
            for _ in range(rr):
                grid.append(cells)
        return grid
    raise KeyError(f"sheet {sheet} not in {path}")


def _num(x):
    if x is None:
        return np.nan
    s = re.sub(r"^\s*\((?:[a-z]|r|p)\)\s*", "", str(x).strip()).replace(",", "")
    if s in {"", "..", "-", ":"}:
        return np.nan
    v = pd.to_numeric(s, errors="coerce")
    return float(v) if pd.notna(v) else np.nan


COLS_T1 = ["claims", "orders_outright", "orders_suspended", "orders_total",
           "warrants", "repossessions_bailiff", "_blank",
           "possessions_uk_lenders"]


def moj_table1(path):
    """Table 1 as annual and quarterly frames.

    Layout, verified on the 2026 Q1 vintage: column 0 year, column 1 quarter
    (blank on annual rows), column 2 a revision marker, columns 3 onwards the
    counts. Annual rows run 1987 to 2025 and quarterly rows 2009 Q1 onwards.
    """
    g = ods_grid(path, "Table_1")
    ann, qtr = [], []
    for row in g:
        if not row or not re.fullmatch(r"\d{4}", str(row[0]).strip()):
            continue
        year = int(row[0])
        q = str(row[1]).strip() if len(row) > 1 else ""
        vals = [_num(row[j]) if j < len(row) else np.nan
                for j in range(3, 3 + len(COLS_T1))]
        rec = {"year": year, **dict(zip(COLS_T1, vals))}
        rec.pop("_blank", None)
        if re.fullmatch(r"Q[1-4]", q):
            rec["quarter"] = f"{year}{q}"
            qtr.append(rec)
        elif q == "":
            ann.append(rec)
    a = pd.DataFrame(ann).drop_duplicates("year").set_index("year").sort_index()
    qq = (pd.DataFrame(qtr).drop_duplicates("quarter")
          .set_index("quarter").sort_index())
    return a, qq


def moj_timeliness(path):
    """Data_3 quarterly, all order types combined.

    The published header repeats MeanTime_WarrantPoss and MedTime_WarrantPoss
    twice. In the early rows the second pair is a stray copy of another row's
    values and in the later rows it is absent entirely, so keying on the name
    without deduplication overwrites the real warrant-to-possession column
    with a blank and silently drops 62 of 85 quarters. Only the first
    occurrence of each header name is taken.
    """
    g = ods_grid(path, "Data_3")
    hdr = g[0]
    cols, seen = [], set()
    for j, name in enumerate(hdr):
        if j == 0 or not name or name in seen:
            continue
        seen.add(name)
        cols.append((j, name))
    recs = []
    for row in g[1:]:
        if not row or not row[0] or row[0].count("|") != 2:
            continue
        year, q, order_type = row[0].split("|")
        if not q or order_type != "All":
            continue
        rec = {"quarter": f"{year}{q}"}
        for j, name in cols:
            rec[name] = _num(row[j]) if j < len(row) else np.nan
        recs.append(rec)
    return pd.DataFrame(recs).set_index("quarter").sort_index()
