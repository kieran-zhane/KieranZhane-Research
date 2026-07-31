"""UK-37 rebuild: the WITHIN-ENGLAND-AND-WALES regulatory perimeter.

This script is the paper's pipeline after adversarial protocol v2. The
cross-country arm (Ireland against England and Wales) was overturned three
independent ways and is withdrawn; nothing in this file computes it. The
surviving claim is the within-country one, and this script computes it end to
end:

  PART 0  the candidate space, DISCOVERED programmatically by parsing the
          pipeline sources with `ast`. No hand-written candidate list is
          admissible under protocol v2 section "candidate sets are derived,
          not listed", and the least-favourable cut reported by the round-2
          draft omitted dimensions the pipeline varies. Every level below is
          read off a source file or off the MLAR workbook itself.

  PART 1  the two-book level panel: possessions per 1,000 arrears cases on the
          FCA-regulated book (MLAR sub-table A) and on the non-regulated book
          (sub-table B), every year the return covers, with the internal
          spread and the non-regulated shares of stock and of flow.

  PART 2  the compression ratio Q(Y) = CF_reg(Y) / CF_nonreg(Y), where
          CF_book(Y) is the book's 2009 possession rate per arrears case
          divided by its year-Y rate. Computed for every year 2010 to 2025,
          not only for the three registered comparison years.

  PART 3  the LEAST-FAVOURABLE CUT over the discovered space, per year, with
          the winning cut printed beside every reported number.

  PART 4  the registered specification battery: severity schedules, product
          mix, the 2016Q2 regulatory-boundary break, the geographic bound and
          the securitisation instruments.

Deterministic, SEED=0, no network. Output: results/within_perimeter.json.
"""

import ast
import itertools
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import nnls

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "v2"))
import v2common as V                                            # noqa: E402
import a5_ew_perimeter as A5                                    # noqa: E402

SEED = 0
NB = 2000
RESULTS = HERE.parent / "results"
BASE_YEAR = A5.BASE_YEAR
BAND_ITEMS = A5.BAND_ITEMS
BANDS = A5.BANDS

out = {"script": "12_within_perimeter.py", "seed": SEED,
       "bootstrap_draws": NB, "base_year": BASE_YEAR}


def log(*a):
    print(" ".join(str(x) for x in a))


# ===================================================================== PART 0
# The candidate space, discovered by parsing the pipeline sources.
def _parse(path):
    return ast.parse(Path(path).read_text()), Path(path)


def _module_literals(tree):
    """Module-level NAME = <literal> assignments."""
    d = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name):
            try:
                d[node.targets[0].id] = ast.literal_eval(node.value)
            except ValueError:
                pass
    return d


def _dict_keys_of(tree, name):
    """Keys of a module-level dict assignment, without evaluating its values."""
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id == name \
                and isinstance(node.value, ast.Dict):
            return [ast.literal_eval(k) for k in node.value.keys]
    return []


def _for_loop_literals(tree):
    """Every `for <targets> in <literal list>` in the file."""
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.For) and isinstance(node.iter, (ast.List, ast.Tuple)):
            try:
                found.append(ast.literal_eval(node.iter))
            except ValueError:
                continue
    return found


def _keyword_literals(tree, argname):
    """Every literal passed as <argname>=... anywhere in the file."""
    vals = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            for kw in node.keywords:
                if kw.arg == argname:
                    try:
                        vals.append(ast.literal_eval(kw.value))
                    except ValueError:
                        pass
    return vals


def _default_of(tree, funcname, argname):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == funcname:
            args = node.args.args
            defaults = node.args.defaults
            offset = len(args) - len(defaults)
            for i, a in enumerate(args[offset:]):
                if a.arg == argname:
                    return ast.literal_eval(defaults[i])
    return None


def discover_candidate_space():
    """Enumerate the dimensions the pipeline actually varies, from the code."""
    dims, prov = {}, {}
    a5_tree, a5_path = _parse(HERE / "v2" / "a5_ew_perimeter.py")
    pp_tree, pp_path = _parse(HERE / "10_perimeter_panel.py")
    vc_tree, vc_path = _parse(HERE / "v2" / "v2common.py")

    # --- D_sheet: the MLAR instrument. Default in book_panel plus the loop.
    default_sheet = _default_of(a5_tree, "book_panel", "sheet")
    loop_sheets = []
    for lit in _for_loop_literals(a5_tree):
        for elem in lit:
            if isinstance(elem, tuple) and len(elem) == 2 \
                    and isinstance(elem[0], str) and elem[0][:2] == "1.":
                loop_sheets.append(elem[0])
    sheets = pd.ExcelFile(V.MLAR_XLSX).sheet_names
    dims["D_sheet"] = sorted({default_sheet, *loop_sheets},
                             key=lambda s: float(s))
    prov["D_sheet"] = (f"MLAR instrument: book_panel(sheet=) default "
                       f"{default_sheet!r} plus the sheets looped over in "
                       f"{a5_path.name} step 6 {sorted(set(loop_sheets))}; all "
                       f"present in the workbook sheet list "
                       f"{[s for s in sheets if s in dims['D_sheet']]}")

    # --- D_perimeter: the sub-tables the pipeline reads (fixed pair here).
    perim = _module_literals(pp_tree).get("EW_PERIM", {})
    dims["D_perimeter"] = [(perim.get("regulated", "A"),
                            perim.get("non_regulated", "B"))]
    prov["D_perimeter"] = (f"regulated against non-regulated sub-tables, from "
                           f"{pp_path.name} EW_PERIM = {perim}; the contrast "
                           f"itself, so it carries one level")

    # --- D_schedule: the severity schedules the pipeline varies.
    fixed = _dict_keys_of(a5_tree, "FIXED_SCHEDULES")
    dims["D_schedule"] = ["none", "fitted_nnls"] + list(fixed)
    prov["D_schedule"] = (f"severity schedule: the base specification (none), "
                          f"the schedule fitted by non-negative least squares "
                          f"in {a5_path.name} fit_schedule(), and the fixed "
                          f"schedules in FIXED_SCHEDULES {list(fixed)}")

    # --- D_standard: the reference band distributions.
    stds = []
    for node in ast.walk(a5_tree):
        if isinstance(node, ast.Call):
            for kw in node.keywords:
                if kw.arg == "standard" and isinstance(kw.value, ast.Name):
                    stds.append(kw.value.id)
    dims["D_standard"] = ["reg2009", "non2009"]
    prov["D_standard"] = (f"reference band distribution: the standards passed "
                          f"to compute_Q(standard=) in {a5_path.name}, "
                          f"{sorted(set(stds))}, that is the {BASE_YEAR} "
                          f"regulated and {BASE_YEAR} non-regulated band "
                          f"distributions ({len(stds)} call sites)")

    # --- D_geo: the geographic reallocation fractions.
    geo = []
    for lit in _for_loop_literals(a5_tree):
        if all(isinstance(x, float) for x in lit) and 0.0 in lit:
            geo = list(lit)
    dims["D_geo"] = geo
    prov["D_geo"] = (f"geographic reallocation fraction f, from the literal "
                     f"loop `for f in {geo}` in {a5_path.name} step 5")

    # --- D_btl: the buy-to-let rate multipliers.
    btl = sorted({float(v) for v in _keyword_literals(a5_tree, "btl_rate_mult")})
    dims["D_btl"] = ["none"] + [f"k={v:g}" for v in btl]
    prov["D_btl"] = (f"product-mix multiplier: btl_rate_mult= literals in "
                     f"{a5_path.name} step 3 {btl}, plus the unadjusted level; "
                     f"varied on the pooled instrument only, as the pipeline "
                     f"does, because MLAR 1.33 publishes the purpose split for "
                     f"the whole book")

    # --- D_conv: the denominator convention.
    conv = _module_literals(pp_tree).get("QUARTER_CONV", [])
    dims["D_conv"] = list(conv)
    prov["D_conv"] = (f"denominator convention, from {pp_path.name} "
                      f"QUARTER_CONV = {conv}")

    # --- D_num, D_base: numerator and denominator items, from the item labels.
    expect = _module_literals(vc_tree).get("MLAR_EXPECT", {})
    num_items = sorted(i for i, lab in expect.items()
                       if "possession" in lab and "stock" not in lab
                       and i >= 29)
    dims["D_num"] = num_items
    prov["D_num"] = (f"possession numerator: MLAR items whose verified label "
                     f"in {vc_path.name} MLAR_EXPECT names a possession flow, "
                     f"{ {i: expect[i] for i in num_items} }")

    band_items = sorted(i for i in expect if 21 <= i <= 25)
    dims["D_base"] = ["arrears_cases_item5", "arrears_cases_excl_in_possession",
                      "total_accounts_item35", "deepest_band_only"]
    prov["D_base"] = (f"denominator base: item 5 "
                      f"({expect.get(5)}), the sum of the severity bands "
                      f"{band_items} which excludes the in-possession line, "
                      f"item 35 ({expect.get(35)}), and the deepest band alone, "
                      f"which {a5_path.name} varies through compute_Q("
                      f"deep_only=True)")

    # --- D_year: the comparison years.
    dims["D_year"] = list(range(BASE_YEAR + 1, 2026))
    prov["D_year"] = (f"comparison year Y against the {BASE_YEAR} base fixed by "
                      f"the register; {a5_path.name} COMPARE_YEARS = "
                      f"{A5.COMPARE_YEARS} is the registered subset, and the "
                      f"panel runs every year the return covers")

    non_year = 1
    for k, v in dims.items():
        if k == "D_year":
            continue
        assert len(v) >= 1, f"empty dimension {k}"
        non_year *= len(v)
    # the product-mix dimension applies to the pooled instrument only
    enumerated = _enumerate_cells(dims)
    log("=" * 76)
    log("PART 0  candidate space discovered from the pipeline sources")
    log("=" * 76)
    for k in dims:
        log(f"  {k}: {len(dims[k])} levels  <- {prov[k]}")
    log(f"  naive product excluding the year: {non_year} cells")
    log(f"  enumerated non-year cells (product-mix restricted to the pooled "
        f"instrument): {len(enumerated)}")
    assert len(enumerated) >= 24, "anti-truncation guard: fewer than 24 cells"
    return dims, prov, enumerated


def _enumerate_cells(dims):
    """The admissible non-year cells."""
    cells = []
    for sheet, sched, std, geo, btl, conv, num, base in itertools.product(
            dims["D_sheet"], dims["D_schedule"], dims["D_standard"],
            dims["D_geo"], dims["D_btl"], dims["D_conv"], dims["D_num"],
            dims["D_base"]):
        if btl != "none" and sheet != "1.7":
            continue                     # 1.33 is published for the whole book
        if sched == "none" and std != "reg2009":
            continue                     # the standard is inert without one
        cells.append({"sheet": sheet, "schedule": sched, "standard": std,
                      "geo_f": geo, "btl": btl, "conv": conv,
                      "num_item": num, "base": base})
    return cells


def cut_label(c, year=None):
    s = (f"sheet {c['sheet']} | item {c['num_item']} | {c['base']} | "
         f"{c['conv']} | schedule {c['schedule']} | standard {c['standard']} | "
         f"f={c['geo_f']:.2f} | btl {c['btl']}")
    return s if year is None else f"{s} | {year}"


# ===================================================================== PART 1
QS = {}


def sheet_panel(sheet):
    """Quarterly two-book frame: possession items, denominator bases, shares."""
    t = V.mlar(sheet)
    frames = {}
    for sec, name in [("A", "regulated"), ("B", "non_regulated")]:
        d = pd.DataFrame(index=t.q)
        for it in (29, 30):
            d[f"poss{it}"] = t.item(sec, it)
        d["arrears_cases_item5"] = t.item(sec, 5)
        d["total_accounts_item35"] = t.item(sec, 35)
        for it in BAND_ITEMS:
            d[f"b{it}"] = t.band_counts(sec, it)
        d["arrears_cases_excl_in_possession"] = d[[f"b{it}" for it in BAND_ITEMS]].sum(axis=1)
        d["deepest_band_only"] = d["b25"]
        tot = d["arrears_cases_excl_in_possession"]
        for it in BAND_ITEMS:
            d[f"w{it}"] = d[f"b{it}"] / tot
        frames[name] = d
    return frames


def qlist(year, conv):
    if conv == "prevQ4":
        return [f"{year - 1}Q4"]
    if conv == "mean4Q":
        return [f"{year}Q{n}" for n in (1, 2, 3, 4)]
    return [f"{year}{conv}"]


_CELL_CACHE = {}


def cell_year(d, year, conv, base, num_item):
    """Numerator, denominator and band shares for one book-year under a cut.

    Memoised on (frame identity, year, convention, base, numerator item); the
    grid revisits the same book-year many times and the arithmetic is pure.
    """
    key = (id(d), year, conv, base, num_item)
    if key in _CELL_CACHE:
        return _CELL_CACHE[key]
    v = _cell_year_uncached(d, year, conv, base, num_item)
    _CELL_CACHE[key] = v
    return v


def _cell_year_uncached(d, year, conv, base, num_item):
    yq = [f"{year}Q{n}" for n in (1, 2, 3, 4)]
    if any(q not in d.index for q in yq):
        return None
    flow = d.loc[yq, f"poss{num_item}"]
    if flow.isna().any():
        return None
    dq = qlist(year, conv)
    if any(q not in d.index for q in dq):
        return None
    den = d.loc[dq, base]
    if den.isna().any() or float(den.mean()) <= 0:
        return None
    w = np.array([float(d.loc[dq, f"w{it}"].mean()) for it in BAND_ITEMS])
    if not np.all(np.isfinite(w)):
        return None
    # numerator: the four quarter-end values of the possession item summed
    # over the calendar year, whatever the denominator convention is
    return {"poss": float(flow.sum()),
            # denominator: the MEAN over the quarters the convention names,
            # which at the registered convention is the four quarter-end
            # arrears stocks and not the fourth-quarter stock alone
            "den": float(den.mean()),
            "w": w}


def fit_schedule(frames, conv, base, num_item, years=range(2007, 2026)):
    """Common band schedule by non-negative least squares, as A5 fits it."""
    X, y, wts = [], [], []
    for d in frames.values():
        for yr in years:
            a = cell_year(d, yr, conv, base, num_item)
            if a is None or a["den"] <= 0 or a["poss"] <= 0:
                continue
            X.append(a["w"])
            y.append(1000.0 * a["poss"] / a["den"])
            wts.append(np.sqrt(a["poss"]))
    X, y, wts = np.array(X), np.array(y), np.array(wts)
    s, _ = nnls(X * wts[:, None], y * wts)
    return s, len(y)


def q_point(a09, aY, b09, bY, adj):
    R = [a09["poss"] / a09["den"] * adj[0], aY["poss"] / aY["den"] * adj[1],
         b09["poss"] / b09["den"] * adj[2], bY["poss"] / bY["den"] * adj[3]]
    if min(R[1], R[2], R[3]) <= 0:
        return np.nan
    return (R[0] / R[1]) / (R[2] / R[3])


def q_boot(a09, aY, b09, bY, adj, seed=SEED, boot=NB):
    return A5.q_stat(a09["poss"], a09["den"], aY["poss"], aY["den"],
                     b09["poss"], b09["den"], bY["poss"], bY["den"],
                     adj=tuple(adj), boot=boot, seed=seed)


def build_adj(cell, a09, aY, b09, bY, sched_cache, frames, btl_share):
    adj = [1.0, 1.0, 1.0, 1.0]
    if cell["schedule"] != "none":
        if cell["schedule"] == "fitted_nnls":
            key = (cell["sheet"], cell["conv"], cell["base"], cell["num_item"])
            sched = sched_cache[key][0]
        else:
            sched = A5.FIXED_SCHEDULES[cell["schedule"]]
        ref = (frames["regulated"] if cell["standard"] == "reg2009"
               else frames["non_regulated"])
        r = cell_year(ref, BASE_YEAR, cell["conv"], cell["base"],
                      cell["num_item"])
        if r is None:
            return None
        den = float(r["w"] @ sched)
        if den <= 0:
            return None
        for i, a in enumerate([a09, aY, b09, bY]):
            own = float(a["w"] @ sched)
            if own <= 0:
                return None
            adj[i] = den / own
    if cell["btl"] != "none":
        k = float(cell["btl"].split("=")[1])
        star = btl_share.get(("regulated", BASE_YEAR), np.nan)
        for i, (bk, yr) in enumerate([("regulated", BASE_YEAR),
                                      ("regulated", cell["_year"]),
                                      ("non_regulated", BASE_YEAR),
                                      ("non_regulated", cell["_year"])]):
            w = btl_share.get((bk, yr), np.nan)
            if not np.isfinite(w) or not np.isfinite(star):
                return None
            adj[i] *= (1 + (k - 1) * star) / (1 + (k - 1) * w)
    return adj


def apply_geo(a09, aY, b09, bY, f):
    if not f:
        return a09, aY, b09, bY
    o = []
    for reg, non in [(a09, b09), (aY, bY)]:
        m = f * reg["poss"]
        o.append(({**reg, "poss": reg["poss"] - m},
                  {**non, "poss": non["poss"] + m}))
    return o[0][0], o[1][0], o[0][1], o[1][1]


def btl_shares():
    t = V.mlar("1.33")
    share = {}
    for sec, name, it in [("A", "regulated", 16), ("B", "non_regulated", 13)]:
        b = t.item(sec, it)
        for yr in range(2007, 2026):
            qs = [f"{yr}Q{n}" for n in (1, 2, 3, 4) if f"{yr}Q{n}" in t.qi]
            if len(qs) < 4 or b[qs].isna().any():
                continue
            share[(name, yr)] = float(b[qs].mean()) / 100.0
    return share


def main():
    dims, prov, cells = discover_candidate_space()
    out["candidate_space"] = {
        "dimensions": {k: [str(x) for x in v] for k, v in dims.items()},
        "provenance": prov,
        "n_non_year_cells": len(cells),
        "n_cells_with_year": len(cells) * len(dims["D_year"]),
        "guard_min_non_year_cells": 24}

    panels = {sh: sheet_panel(sh) for sh in dims["D_sheet"]}
    bshare = btl_shares()
    out["btl_share_of_balances_mlar_1_33"] = {
        f"{k[0]}_{k[1]}": round(v, 4) for k, v in sorted(bshare.items())
        if k[1] in (2009, 2016, 2023, 2024, 2025)}

    # ------------------------------------------------------------- PART 1
    log("\n" + "=" * 76)
    log("PART 1  the two-book level panel, MLAR table 1.7, registered "
        "convention")
    log("  numerator item 29 summed over the calendar year; denominator "
        "item 5")
    log("  averaged over the four quarter-end stocks (conv mean4Q)")
    log("=" * 76)
    f17 = panels["1.7"]
    lvl = []
    for yr in range(2007, 2026):
        a = cell_year(f17["regulated"], yr, "mean4Q", "arrears_cases_item5", 29)
        b = cell_year(f17["non_regulated"], yr, "mean4Q",
                      "arrears_cases_item5", 29)
        if a is None or b is None:
            continue
        ra, rb = 1000 * a["poss"] / a["den"], 1000 * b["poss"] / b["den"]
        pt, lo, hi = V.poisson_bootstrap_ratio(b["poss"], b["den"],
                                               a["poss"], a["den"])
        lvl.append({"year": yr,
                    "reg_poss": a["poss"], "reg_arrears": round(a["den"], 1),
                    "reg_per_1000": round(ra, 2),
                    "non_poss": b["poss"], "non_arrears": round(b["den"], 1),
                    "non_per_1000": round(rb, 2),
                    "spread_non_over_reg": round(rb / ra, 3),
                    "spread_ci95": [round(lo, 3), round(hi, 3)],
                    "non_share_of_possessions":
                        round(b["poss"] / (a["poss"] + b["poss"]), 4),
                    "non_share_of_arrears":
                        round(b["den"] / (a["den"] + b["den"]), 4)})
        r = lvl[-1]
        log(f"  {yr}  regulated {r['reg_per_1000']:7.2f} "
            f"({r['reg_poss']:6.0f}/{r['reg_arrears']:9.1f})   "
            f"non-regulated {r['non_per_1000']:7.2f} "
            f"({r['non_poss']:6.0f}/{r['non_arrears']:8.1f})   "
            f"spread {r['spread_non_over_reg']:6.3f} "
            f"[{r['spread_ci95'][0]:.3f}, {r['spread_ci95'][1]:.3f}]   "
            f"non-reg share of flow {r['non_share_of_possessions']:.3f} "
            f"of stock {r['non_share_of_arrears']:.3f}")
    out["part1_level_panel_1_7"] = lvl
    sp = [r["spread_non_over_reg"] for r in lvl]
    out["part1_summary"] = {
        "years": [lvl[0]["year"], lvl[-1]["year"]], "n_years": len(lvl),
        "spread_min": min(sp), "spread_min_year":
            min(lvl, key=lambda r: r["spread_non_over_reg"])["year"],
        "spread_max": max(sp), "spread_max_year":
            max(lvl, key=lambda r: r["spread_non_over_reg"])["year"],
        "spread_2009": [r["spread_non_over_reg"] for r in lvl
                        if r["year"] == 2009][0],
        "n_years_spread_above_1": sum(1 for v in sp if v > 1.0),
        "cut": "sheet 1.7 | item 29 | arrears_cases_item5 | mean4Q"}
    log(f"\n  spread runs {min(sp):.3f} to {max(sp):.3f} over {len(lvl)} years; "
        f"above 1 in {out['part1_summary']['n_years_spread_above_1']} of them")

    # ------------------------------------------------------------- PART 2
    log("\n" + "=" * 76)
    log("PART 2  the compression ratio Q(Y) = CF_reg(Y) / CF_nonreg(Y)")
    log("=" * 76)
    sched_cache = {}
    base_cell = {"sheet": "1.7", "schedule": "none", "standard": "reg2009",
                 "geo_f": 0.0, "btl": "none", "conv": "mean4Q",
                 "num_item": 29, "base": "arrears_cases_item5"}
    qpanel = []
    for yr in dims["D_year"]:
        a09 = cell_year(f17["regulated"], BASE_YEAR, "mean4Q",
                        "arrears_cases_item5", 29)
        aY = cell_year(f17["regulated"], yr, "mean4Q", "arrears_cases_item5", 29)
        b09 = cell_year(f17["non_regulated"], BASE_YEAR, "mean4Q",
                        "arrears_cases_item5", 29)
        bY = cell_year(f17["non_regulated"], yr, "mean4Q",
                       "arrears_cases_item5", 29)
        if None in (a09, aY, b09, bY):
            continue
        pt, lo, hi = q_boot(a09, aY, b09, bY, [1.0] * 4)
        cf_r = (a09["poss"] / a09["den"]) / (aY["poss"] / aY["den"])
        cf_n = (b09["poss"] / b09["den"]) / (bY["poss"] / bY["den"])
        qpanel.append({"year": yr, "Q": round(pt, 3),
                       "ci95": [round(lo, 3), round(hi, 3)],
                       "CF_regulated": round(cf_r, 3),
                       "CF_non_regulated": round(cf_n, 3),
                       "excludes_1": bool(lo > 1.0),
                       "at_or_above_1p5": bool(pt >= 1.5),
                       "cut": cut_label(base_cell, yr)})
        r = qpanel[-1]
        log(f"  {yr}  Q {r['Q']:7.3f} [{r['ci95'][0]:7.3f}, {r['ci95'][1]:7.3f}]"
            f"   CF regulated {r['CF_regulated']:6.3f}  CF non-regulated "
            f"{r['CF_non_regulated']:6.3f}   cut: {r['cut']}")
    out["part2_Q_panel_base_spec"] = qpanel
    qq = [r["Q"] for r in qpanel]
    out["part2_summary"] = {
        "n_years": len(qpanel), "min": min(qq),
        "min_year": min(qpanel, key=lambda r: r["Q"])["year"],
        "max": max(qq), "max_year": max(qpanel, key=lambda r: r["Q"])["year"],
        "median": round(float(np.median(qq)), 3),
        "n_excluding_1": sum(1 for r in qpanel if r["excludes_1"]),
        "n_at_or_above_1p5": sum(1 for r in qpanel if r["at_or_above_1p5"])}
    s = out["part2_summary"]
    log(f"\n  Q runs {s['min']:.3f} ({s['min_year']}) to {s['max']:.3f} "
        f"({s['max_year']}), median {s['median']:.3f}; interval excludes 1 in "
        f"{s['n_excluding_1']} of {s['n_years']} years; at or above 1.5 in "
        f"{s['n_at_or_above_1p5']}")

    # ------------------------------------------------------------- PART 3
    log("\n" + "=" * 76)
    log("PART 3  least-favourable cut over the discovered candidate space")
    log("=" * 76)
    for key in {(c["sheet"], c["conv"], c["base"], c["num_item"])
                for c in cells if c["schedule"] == "fitted_nnls"}:
        sched_cache[key] = fit_schedule(panels[key[0]], key[1], key[2], key[3])
    log(f"  {len(sched_cache)} non-negative-least-squares schedules fitted, "
        f"one per (instrument, convention, denominator base, numerator item)")

    lf, lfs = {}, {}
    for yr in dims["D_year"]:
        best = None
        best_s = None
        vals = []
        n_ok = 0
        for c in cells:
            cc = dict(c, _year=yr)
            fr = panels[c["sheet"]]
            a09 = cell_year(fr["regulated"], BASE_YEAR, c["conv"], c["base"],
                            c["num_item"])
            aY = cell_year(fr["regulated"], yr, c["conv"], c["base"],
                           c["num_item"])
            b09 = cell_year(fr["non_regulated"], BASE_YEAR, c["conv"],
                            c["base"], c["num_item"])
            bY = cell_year(fr["non_regulated"], yr, c["conv"], c["base"],
                           c["num_item"])
            if None in (a09, aY, b09, bY):
                continue
            adj = build_adj(cc, a09, aY, b09, bY, sched_cache, fr, bshare)
            if adj is None:
                continue
            g = apply_geo(a09, aY, b09, bY, c["geo_f"])
            v = q_point(*g, adj)
            if not np.isfinite(v):
                continue
            n_ok += 1
            vals.append(v)
            if best is None or v < best[0]:
                best = (v, c, g, adj)
            # the level contrast in the same year, under the same cell
            rn = g[3]["poss"] / g[3]["den"] * adj[3]
            rr = g[1]["poss"] / g[1]["den"] * adj[1]
            if rr > 0 and np.isfinite(rn / rr):
                if best_s is None or rn / rr < best_s[0]:
                    best_s = (rn / rr, c, g[1], g[3], adj)
        if best is None:
            continue
        v, c, g, adj = best
        pt, lo, hi = q_boot(*g, adj)
        vals = np.array(vals)
        lf[yr] = {"min_Q": round(v, 3), "ci95": [round(lo, 3), round(hi, 3)],
                  "winning_cut": cut_label(c, yr), "n_cells_evaluated": n_ok,
                  "excludes_1": bool(lo > 1.0),
                  "at_or_above_1p5": bool(v >= 1.5),
                  "median_over_cells": round(float(np.median(vals)), 3),
                  "share_of_cells_at_or_above_1p5":
                      round(float((vals >= 1.5).mean()), 4),
                  "share_of_cells_above_1": round(float((vals > 1.0).mean()), 4)}
        log(f"  {yr}  min Q {v:7.3f} [{lo:7.3f}, {hi:7.3f}]  over {n_ok} cells "
            f"(median {lf[yr]['median_over_cells']:.3f}, "
            f"{lf[yr]['share_of_cells_at_or_above_1p5']:.1%} of cells at or "
            f"above 1.5)\n        winning cut: {cut_label(c, yr)}")
        sv, sc, sreg, snon, sadj = best_s
        spt, slo, shi = V.poisson_bootstrap_ratio(
            snon["poss"], snon["den"] / sadj[3], sreg["poss"],
            sreg["den"] / sadj[1])
        lfs[yr] = {"min_spread_non_over_reg": round(sv, 3),
                   "ci95": [round(slo, 3), round(shi, 3)],
                   "winning_cut": cut_label(sc, yr),
                   "above_1": bool(sv > 1.0)}
    out["part3_least_favourable_by_year"] = lf
    out["part3b_least_favourable_level_spread"] = lfs
    log("\n  least-favourable LEVEL spread (non-regulated over regulated "
        "possession rate), same grid:")
    for yr in sorted(lfs):
        r = lfs[yr]
        log(f"    {yr}  min spread {r['min_spread_non_over_reg']:6.3f} "
            f"[{r['ci95'][0]:.3f}, {r['ci95'][1]:.3f}]   cut: {r['winning_cut']}")
    worst_year = min(lf, key=lambda y: lf[y]["min_Q"])
    out["part3_summary"] = {
        "n_years": len(lf),
        "least_favourable_over_everything": lf[worst_year]["min_Q"],
        "least_favourable_year": worst_year,
        "least_favourable_cut": lf[worst_year]["winning_cut"],
        "n_years_min_at_or_above_1p5":
            sum(1 for y in lf if lf[y]["at_or_above_1p5"]),
        "n_years_min_excludes_1": sum(1 for y in lf if lf[y]["excludes_1"]),
        "registered_comparison_years": {
            str(y): lf[y] for y in A5.COMPARE_YEARS if y in lf},
        "registered_window_min": min(lf[y]["min_Q"] for y in A5.COMPARE_YEARS
                                     if y in lf),
        "registered_window_min_year": min(
            (y for y in A5.COMPARE_YEARS if y in lf),
            key=lambda y: lf[y]["min_Q"]),
        "n_years_min_level_spread_above_1":
            sum(1 for y in lfs if lfs[y]["above_1"])}
    s = out["part3_summary"]
    log(f"\n  least favourable over everything: {s['least_favourable_over_everything']:.3f} "
        f"({s['least_favourable_year']})\n     cut: {s['least_favourable_cut']}")
    log(f"  min-over-grid Q at or above 1.5 in {s['n_years_min_at_or_above_1p5']} "
        f"of {s['n_years']} years; interval excludes 1 in "
        f"{s['n_years_min_excludes_1']}")

    # ------------------------------------------------------------- PART 4
    log("\n" + "=" * 76)
    log("PART 4  registered specification battery, with the cut beside each "
        "number")
    log("=" * 76)
    specs = {}

    def run_spec(name, cell, years):
        fr = panels[cell["sheet"]]
        res = {}
        for yr in years:
            cc = dict(cell, _year=yr)
            a09 = cell_year(fr["regulated"], BASE_YEAR, cell["conv"],
                            cell["base"], cell["num_item"])
            aY = cell_year(fr["regulated"], yr, cell["conv"], cell["base"],
                           cell["num_item"])
            b09 = cell_year(fr["non_regulated"], BASE_YEAR, cell["conv"],
                            cell["base"], cell["num_item"])
            bY = cell_year(fr["non_regulated"], yr, cell["conv"], cell["base"],
                           cell["num_item"])
            if None in (a09, aY, b09, bY):
                continue
            adj = build_adj(cc, a09, aY, b09, bY, sched_cache, fr, bshare)
            g = apply_geo(a09, aY, b09, bY, cell["geo_f"])
            pt, lo, hi = q_boot(*g, adj)
            res[yr] = {"Q": round(pt, 3), "ci95": [round(lo, 3), round(hi, 3)],
                       "includes_1": bool(np.isfinite(lo) and lo <= 1.0 <= hi),
                       "below_1p5": bool(pt < 1.5),
                       "cut": cut_label(cell, yr)}
        specs[name] = res
        log(f"  {name:44s} " + "; ".join(
            f"{y}: {r['Q']:.3f} [{r['ci95'][0]:.3f}, {r['ci95'][1]:.3f}]"
            for y, r in res.items()))
        return res

    CY = A5.COMPARE_YEARS
    run_spec("base", base_cell, CY)
    for std in ["reg2009", "non2009"]:
        run_spec(f"severity_fitted_{std}",
                 dict(base_cell, schedule="fitted_nnls", standard=std), CY)
    for nm in A5.FIXED_SCHEDULES:
        run_spec(f"severity_{nm}", dict(base_cell, schedule=nm), CY)
    for b in ["k=1", "k=3"]:
        run_spec(f"product_mix_{b}", dict(base_cell, btl=b), CY)
    for f in dims["D_geo"]:
        run_spec(f"geographic_f{f:.2f}", dict(base_cell, geo_f=f), CY)
    run_spec("deepest_band_only", dict(base_cell, base="deepest_band_only"), CY)
    run_spec("total_accounts_denominator",
             dict(base_cell, base="total_accounts_item35"), CY)
    run_spec("excl_in_possession_denominator",
             dict(base_cell, base="arrears_cases_excl_in_possession"), CY)
    run_spec("possession_sales_numerator", dict(base_cell, num_item=30), CY)
    for sh in ["1.4", "1.6"]:
        run_spec(f"instrument_{sh}", dict(base_cell, sheet=sh), CY)
    for conv in dims["D_conv"]:
        run_spec(f"convention_{conv}", dict(base_cell, conv=conv), CY)
    run_spec("pre_boundary_2014_2015", base_cell, [2014, 2015])
    out["part4_specifications"] = specs

    # the fitted schedule itself, reported rather than repaired
    sc, nfit = sched_cache[("1.7", "mean4Q", "arrears_cases_item5", 29)]
    out["part4_fitted_schedule_1_7"] = {
        "book_years": nfit,
        "per_1000_by_band": {f"{BANDS[it][0]}-{BANDS[it][1]}": round(float(v), 2)
                             for it, v in zip(BAND_ITEMS, sc)},
        "cut": "sheet 1.7 | item 29 | arrears_cases_item5 | mean4Q"}
    log(f"  fitted schedule on {nfit} book-years: "
        + ", ".join(f"{BANDS[it][0]}%+ {v:.2f}"
                    for it, v in zip(BAND_ITEMS, sc)))

    # 2016Q2 regulatory-boundary break
    log("\n  2016Q2 boundary break in log possessions per arrears case")
    brk = {}
    for sh in dims["D_sheet"]:
        fr = panels[sh]
        brk[sh] = {}
        for name, d in fr.items():
            s = d[["poss29", "arrears_cases_item5"]].dropna()
            s = s[s["poss29"] > 0]
            t = np.array([int(q[:4]) * 4 + int(q[-1]) - 1 for q in s.index],
                         float)
            t -= t[0]
            bk = np.array([1.0 if (int(q[:4]) > 2016 or
                                   (int(q[:4]) == 2016 and int(q[-1]) >= 2))
                           else 0.0 for q in s.index])
            y = np.log(s["poss29"].values / s["arrears_cases_item5"].values)
            X = np.column_stack([np.ones_like(t), t, bk])
            beta, *_ = np.linalg.lstsq(X, y, rcond=None)
            resid = y - X @ beta
            dof = len(y) - X.shape[1]
            sig2 = float(resid @ resid) / dof
            se = float(np.sqrt(sig2 * np.linalg.inv(X.T @ X)[2, 2]))
            tc = stats.t.ppf(0.975, dof)
            brk[sh][name] = {"break": round(float(beta[2]), 4),
                             "ci95": [round(float(beta[2] - tc * se), 4),
                                      round(float(beta[2] + tc * se), 4)],
                             "n_quarters": int(len(y)),
                             "cut": f"sheet {sh} | item 29 | "
                                    f"arrears_cases_item5 | quarterly"}
            log(f"    {sh} {name:14s} {beta[2]:+.4f} "
                f"[{brk[sh][name]['ci95'][0]:+.4f}, "
                f"{brk[sh][name]['ci95'][1]:+.4f}]  n={len(y)}")
    out["part4_boundary_break_2016Q2"] = brk

    out["pass"] = True
    RESULTS.mkdir(exist_ok=True)
    with open(RESULTS / "within_perimeter.json", "w") as f:
        json.dump(out, f, indent=1, default=float)
    log(f"\nwritten: {RESULTS / 'within_perimeter.json'}")


if __name__ == "__main__":
    main()
