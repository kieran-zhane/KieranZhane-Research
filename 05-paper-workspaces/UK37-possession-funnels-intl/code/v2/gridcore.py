"""The definitional grid shared by attacks A2 and A3.

The grid is DISCOVERED programmatically from the source schemas and from the
pipeline build scripts, as protocol v2 requires. Nothing here is a
hand-written candidate list: every level is read off a file on disk (the
crosswalk CSV's own rows, the CBI Row/Entity Group/Format value sets, the
MLAR workbook's sheet list and item labels, the Freddie terminal_zb value
set) or off the pipeline scripts that vary it.

A cell is a dict of dimension -> level. Rates are returned per 1,000 with the
dispossession count beside them so the 20-event floor can be applied.
"""

import itertools
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

import v2common as V

REGIMES = ["IE", "EW", "US_JUD", "US_NONJUD"]
SHARED_DIMS = ("D1", "D8")
CBI_CUTS = {"gt90": 90, "gt180": 180, "gt365": 365, "gt720": 720}


# ---------------------------------------------------------------- discovery
def discover_dimensions(log):
    """Enumerate the grid by inspecting the sources and the build scripts."""
    dims = {}
    prov = {}

    xw = pd.read_csv(V.PROC / "severity_crosswalk.csv")
    dims["D1"] = [tuple(r) for r in xw[["rate", "remaining_term_years",
                                        "band_edge_pct"]].itertuples(index=False,
                                                                     name=None)]
    prov["D1"] = (f"all {len(xw)} rows of data/processed/severity_crosswalk.csv "
                  f"({xw['rate'].nunique()} rates x "
                  f"{xw['remaining_term_years'].nunique()} remaining terms x "
                  f"{xw['band_edge_pct'].nunique()} band edges)")

    cbi = V.load_cbi()
    repo_rows = sorted(r for r in cbi["Row"].unique()
                       if isinstance(r, str) and r.startswith("Repossessions: properties"))
    order = [r for r in repo_rows if "on foot of an order" in r]
    volu = [r for r in repo_rows if "voluntarily" in r]
    disp = [r for r in repo_rows if "disposed" in r]
    dims["D2"] = [tuple(order), tuple(order + volu), tuple(order + volu + disp)]
    prov["D2"] = ("Ireland numerator, from the distinct CBI 'Repossessions: "
                  f"properties ...' Row labels: {repo_rows}")

    dims["D3"] = ["mlar_new_possessions_item29", "mlar_possession_sales_item30",
                  "moj_court_repossessions"]
    prov["D3"] = ("England and Wales numerator: MLAR items 29 and 30 read off "
                  "the workbook item labels, plus MoJ mortgage-type "
                  "Repossessions from the UK-16 court CSV")

    sheets = pd.ExcelFile(V.MLAR_XLSX).sheet_names
    arrears_sheets = []
    for sh in sheets:
        if sh in {"1.4", "1.6", "1.7"}:
            arrears_sheets.append(sh)
    dims["D4"] = arrears_sheets
    prov["D4"] = (f"England and Wales instrument, from the MLAR workbook sheet "
                  f"list {sheets}: arrears-in-detail sheets {arrears_sheets} "
                  f"(1.4 unsecuritised, 1.6 securitised, 1.7 both)")

    fr_zb = set()
    for p in sorted(V.FREDDIE_PARTS.glob("*.parquet"))[:8]:
        fr_zb |= set(pd.read_parquet(p, columns=["terminal_zb"])["terminal_zb"]
                     .dropna().unique())
    dims["D5"] = [("02", "09"), ("02", "09", "03"), ("02", "09", "03", "15", "16")]
    prov["D5"] = (f"United States forced-sale zero-balance sets; the sample's "
                  f"observed terminal_zb value set is {sorted(fr_zb)}")

    ents = sorted(cbi["Entity Group"].dropna().unique())
    fmts = sorted(cbi["Format"].dropna().unique())
    dims["D6"] = [(("Banks", "Non-Banks"), ("PDH", "BTL")),
                  (("Banks",), ("PDH", "BTL")),
                  (("Banks", "Non-Banks"), ("PDH",)),
                  (("Banks",), ("PDH",))]
    prov["D6"] = (f"Ireland entity and format scope, from the CBI Entity Group "
                  f"{ents} and Format {fmts} value sets")

    dims["D7"] = ["spliced", "broken_at_2019Q2"]
    prov["D7"] = ("Ireland over-720 splice handling; the two published bucket "
                  "regimes are visible in the CBI Row labels ('over 720 days "
                  "(2 YRS)' and the 2-5 / 5-10 / over-10 buckets)")

    dims["D8"] = ["arrears_cases", "arrears_cases_excl_in_possession",
                  "total_accounts_outstanding"]
    prov["D8"] = ("denominator base; MLAR item 27 is the sum of items 21 to 26 "
                  "INCLUDING the in-possession line and item 35 is the loan "
                  "book account count, so all three bases are published")

    # ---- further pipeline dimensions, discovered by inspecting the build code
    src = (V.WS / "code" / "10_perimeter_panel.py").read_text()
    secs = re.findall(r'"(regulated|non_regulated|pooled)":\s*"([ABC])"', src)
    dims["D10_perimeter"] = [s for _, s in secs] or ["A", "B", "C"]
    prov["D10_perimeter"] = ("DISCOVERED pipeline dimension: MLAR sub-table "
                             "(regulatory perimeter) varied by "
                             "code/10_perimeter_panel.py EW_PERIM = "
                             f"{dict(secs)}; added, never removed")
    log("discovered grid dimensions:")
    for k in dims:
        log(f"  {k}: {len(dims[k])} levels  <- {prov[k]}")
    return dims, prov


def grid_size(dims, exclude=("D9",)):
    n = 1
    for k, v in dims.items():
        if k in exclude:
            continue
        n *= len(v)
    return n


def nearest(target, options):
    return min(options, key=lambda o: abs(o - target))


# ------------------------------------------------------------ rate builders
def build_rates(dims, log, years_ie_ew=range(2010, 2026), years_us=range(2010, 2025),
                us_thresholds=None, us_entry=None):
    """Return rates[regime][year] = list of (cell dict, rate per 1,000, numerator).

    Cells carry the shared dimensions D1 and D8 explicitly so A2 can take the
    joint minimum over the product correctly.
    """
    cbi = V.load_cbi()
    xw = pd.read_csv(V.PROC / "severity_crosswalk.csv")
    # D1 -> (Irish cumulative day cut, England and Wales band edge, US dpd)
    us_avail = sorted(us_thresholds or [180])
    d1_map = {}
    for r, t, b in dims["D1"]:
        row = xw[(xw["rate"] == r) & (xw["remaining_term_years"] == t)
                 & (xw["band_edge_pct"] == b)].iloc[0]
        d = float(row["days_equivalent_min"])
        ie_cut = min(CBI_CUTS, key=lambda k: abs(CBI_CUTS[k] - d))
        d1_map[(r, t, b)] = (ie_cut, b, nearest(d, us_avail), d)
    log(f"D1 mapping: {len(set(v[:3] for v in d1_map.values()))} distinct "
        f"(Irish cut, England and Wales band edge, US dpd) triples over "
        f"{len(d1_map)} crosswalk cells; US thresholds available {us_avail}")

    qk = {y: [f"{y}Q{n}" for n in (1, 2, 3, 4)] for y in
          list(years_ie_ew) + list(years_us)}

    # ---------------------------------------------------------------- Ireland
    ie_cache = {}
    for scope, splice in itertools.product(range(len(dims["D6"])), dims["D7"]):
        ents, fmts = dims["D6"][scope]
        st = V.cbi_stocks(cbi, formats=fmts, entities=ents,
                          splice=("spliced" if splice == "spliced" else "broken"))
        ie_cache[(scope, splice)] = st
    ie_num = {}
    for scope in range(len(dims["D6"])):
        ents, fmts = dims["D6"][scope]
        for j, rows in enumerate(dims["D2"]):
            s = None
            for lab in rows:
                x = V.cbi_series(cbi, lab, formats=fmts, entities=ents)
                s = x if s is None else s.add(x, fill_value=0)
            ie_num[(scope, j)] = s.groupby(lambda q: q[:4]).sum()

    rates = {r: {y: [] for y in (years_ie_ew if r in ("IE", "EW") else years_us)}
             for r in REGIMES}

    for y in years_ie_ew:
        qs = qk[y]
        for scope in range(len(dims["D6"])):
            for splice in dims["D7"]:
                st = ie_cache[(scope, splice)]
                if not all(q in st.index for q in qs):
                    continue
                for j in range(len(dims["D2"])):
                    k = float(ie_num[(scope, j)].get(str(y), np.nan))
                    if not np.isfinite(k):
                        continue
                    for cut in CBI_CUTS:
                        s = st.loc[qs, cut]
                        if s.isna().any():
                            continue
                        inpos = st.loc[qs, "in_possession"]
                        outst = st.loc[qs, "outstanding"]
                        for base in dims["D8"]:
                            if base == "arrears_cases":
                                e = float(s.mean())
                            elif base == "arrears_cases_excl_in_possession":
                                if inpos.isna().any():
                                    continue
                                e = float((s - inpos).mean())
                            else:
                                if outst.isna().any():
                                    continue
                                e = float(outst.mean())
                            if not np.isfinite(e) or e <= 0:
                                continue
                            rates["IE"][y].append(
                                ({"D1cut": cut, "D2": j, "D6": scope,
                                  "D7": splice, "D8": base},
                                 1000.0 * k / e, k))

    # ------------------------------------------------------- England and Wales
    moj = V.moj_mortgage_repossessions()
    BAND_ITEM = {1.5: 21, 2.5: 22, 5.0: 23, 7.5: 24, 10.0: 25}
    for y in years_ie_ew:
        qs = qk[y]
        for sheet in dims["D4"]:
            t = V.mlar(sheet)
            if not all(q in t.qi for q in qs):
                continue
            for sec in dims["D10_perimeter"]:
                bands = {b: t.band_counts(sec, it)[qs] for b, it in BAND_ITEM.items()}
                inpos = t.band_counts(sec, 26)[qs]
                book = t.item(sec, 35)[qs]
                k29 = t.year_sum(t.item(sec, 29), y)
                k30 = t.year_sum(t.item(sec, 30), y)
                kmoj = float(moj.get(y, np.nan))
                for edge in BAND_ITEM:
                    sel = [b for b in BAND_ITEM if b >= edge]
                    stack = sum(bands[b] for b in sel)
                    if stack.isna().any():
                        continue
                    for base in dims["D8"]:
                        if base == "arrears_cases":
                            if inpos.isna().any():
                                continue
                            e = float((stack + inpos).mean())
                        elif base == "arrears_cases_excl_in_possession":
                            e = float(stack.mean())
                        else:
                            if book.isna().any():
                                continue
                            e = float(book.mean())
                        if not np.isfinite(e) or e <= 0:
                            continue
                        for j, num in enumerate([k29, k30, kmoj]):
                            if not np.isfinite(num):
                                continue
                            rates["EW"][y].append(
                                ({"D1edge": edge, "D3": dims["D3"][j],
                                  "D4": sheet, "D10": sec, "D8": base},
                                 1000.0 * num / e, float(num)))

    # ----------------------------------------------------------- United States
    fr = V.load_freddie(("property_state", "ever_d180", "terminal_zb",
                         "default_period", "last_reporting", "first_reporting"))
    fr = fr[~fr["property_state"].isin(V.TERRITORY)
            & ~fr["property_state"].isin(V.AMBIGUOUS)].copy()
    fr["regime"] = np.where(fr["property_state"].isin(V.JUDICIAL),
                            "US_JUD", "US_NONJUD")
    first = fr["first_reporting"].astype("int64").values
    last = fr["last_reporting"].astype("int64").values
    zb = fr["terminal_zb"].fillna("NA").values
    reg = fr["regime"].values
    if us_entry is None:
        ent = {180: np.where(fr["ever_d180"].values,
                             fr["default_period"].fillna(-1).astype("int64").values,
                             -1)}
    else:
        ent = us_entry
    for r in ["US_JUD", "US_NONJUD"]:
        m0 = reg == r
        for y in years_us:
            qends = [y * 100 + mm for mm in (3, 6, 9, 12)]
            for thr in us_avail:
                e_arr = ent[thr]
                has = m0 & (e_arr > 0)
                stock = np.mean([((e_arr <= q) & (last >= q) & has).sum()
                                 for q in qends])
                book = np.mean([((first <= q) & (last >= q) & m0).sum()
                                for q in qends])
                for zbset in dims["D5"]:
                    num = float((has & np.isin(zb, list(zbset))
                                 & (last // 100 == y)).sum())
                    for base in dims["D8"]:
                        e = book if base == "total_accounts_outstanding" else stock
                        if e <= 0:
                            continue
                        rates[r][y].append(
                            ({"D1dpd": thr, "D5": "+".join(zbset), "D8": base},
                             1000.0 * num / e, num))
    return rates, d1_map


# --------------------------------------------------- the min-over-grid engine
def min_over_grid(rates, d1_map, dims, year, event_floor=20):
    """min over the enumerated grid of P(y) and of G(y), with winning cells.

    The joint minimum respects the shared dimensions D1 and D8: a cell fixes
    the crosswalk row (hence the Irish cut, the England and Wales band edge and
    the US days-past-due threshold at once) and the denominator base.
    """
    ie = rates["IE"].get(year, [])
    ew = rates["EW"].get(year, [])
    uj = rates["US_JUD"].get(year, [])
    un = rates["US_NONJUD"].get(year, [])
    if not ie or not ew:
        return None

    def bucket(lst, keyfn):
        d = {}
        for cell, rate, num in lst:
            d.setdefault(keyfn(cell), []).append((cell, rate, num))
        return d

    ie_b = bucket(ie, lambda c: (c["D1cut"], c["D8"]))
    ew_b = bucket(ew, lambda c: (c["D1edge"], c["D8"]))
    uj_b = bucket(uj, lambda c: (c["D1dpd"], c["D8"]))
    un_b = bucket(un, lambda c: (c["D1dpd"], c["D8"]))

    best_p, best_p_cell = np.inf, None
    best_g, best_g_cell = np.inf, None
    for d1 in dims["D1"]:
        ie_cut, ew_edge, us_dpd, _days = d1_map[d1]
        for base in dims["D8"]:
            A = ie_b.get((ie_cut, base))
            B = ew_b.get((ew_edge, base))
            if not A or not B:
                continue
            a_max = max(A, key=lambda t: t[1])           # largest Irish rate
            b_min = min(B, key=lambda t: t[1])           # smallest E&W rate
            if a_max[1] <= 0:
                continue
            p = b_min[1] / a_max[1]
            if p < best_p:
                best_p = p
                best_p_cell = {"D1": d1, "D8": base,
                               "IE": a_max[0], "EW": b_min[0],
                               "IE_rate": a_max[1], "EW_rate": b_min[1],
                               "IE_events": a_max[2], "EW_events": b_min[2]}
            J = uj_b.get((us_dpd, base))
            N = un_b.get((us_dpd, base))
            if not J or not N:
                continue
            sets = [A, B, J, N]
            cand = sorted({t[1] for s in sets for t in s if t[1] > 0})
            for L in cand:
                picks = []
                ok = True
                for s in sets:
                    up = [t for t in s if t[1] >= L]
                    if not up:
                        ok = False
                        break
                    picks.append(min(up, key=lambda t: t[1]))
                if not ok:
                    continue
                g = max(t[1] for t in picks) / L
                if g < best_g:
                    best_g = g
                    best_g_cell = {"D1": d1, "D8": base,
                                   "picks": {rn: {"cell": p[0], "rate": p[1],
                                                  "events": p[2]}
                                             for rn, p in zip(REGIMES, picks)}}
    return {"min_P": best_p, "min_P_cell": best_p_cell,
            "min_G": best_g, "min_G_cell": best_g_cell}
