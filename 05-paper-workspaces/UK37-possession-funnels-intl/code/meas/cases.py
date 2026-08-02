"""One case triple per attack: CONTROL-FALSE, CONTROL-TRUE, REAL.

Controls are always built and run before the real case.
"""

import hashlib
import json
import re
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
WS = CODE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(CODE / "v2r3"))
sys.path.insert(0, str(CODE / "v2r2"))
sys.path.insert(0, str(CODE / "v2"))
import r2common as R                                             # noqa: E402
import r3controls as C3                                          # noqa: E402
import meascore as M                                             # noqa: E402
import panels as P                                               # noqa: E402
import syn as S                                                  # noqa: E402
import build as B                                                # noqa: E402
import atk_a as A                                                # noqa: E402
import atk_b as Bk                                               # noqa: E402
import atk_c as Ck                                               # noqa: E402

ATTACKS = WS / "attacks"
STRAT = WS.parent.parent / "00-strategy"
XLSX = P.UK16RAW / "mlar-statistics-detailed-long-run.xlsx"
ALLOWANCE = 18.132
PHI_REG = 280.05281
PHI_LIT = 292.76921

_C = {}


def cache(k, fn):
    if k not in _C:
        _C[k] = fn()
    return _C[k]


def adj():
    return cache("adj", lambda: json.loads(
        (ATTACKS / "v2r3_restriction.json").read_text()))


def ew():
    return cache("ew", lambda: P.ew_panel(first_year=2009))


def ew_full():
    return cache("ewf", lambda: P.ew_panel(first_year=2007))


def ew_indep():
    return cache("ewi", lambda: A.indep_panel("1.7", first_year=2009))


def syn(name, seed=0):
    return cache(("syn", name, seed), lambda: S.make(name, seed=seed))


def proc(name, seed=0, bs=False):
    def go():
        pan, ch, tr = syn(name, seed)
        return M.run_procedure(pan, ch, label=name, do_break_search=bs)
    return cache(("proc", name, seed, bs), go)


def prim(r):
    return r["variants"][r["decision"]["primary_variant"]]


def panel_stats(pan, ch=None):
    ch = ch or S.SYN_CHRONOLOGY
    r = M.run_procedure(pan, ch, do_break_search=False)
    return r, prim(r)


# ================================================================== M1
def m1_cases():
    sheets = {s: A.indep_panel(s, first_year=2009) for s in ("1.7", "1.4",
                                                             "1.6")}
    cf = B.flat_panel({"regulated": (200000.0, 0.05, 1.0),
                       "non_regulated": (100000.0, 0.05, 1.0)}, noise=False)
    ct = B.flat_panel({"regulated": (200000.0, 0.05, 1.0 / 5.6965),
                       "non_regulated": (100000.0, 0.05, 1.0)}, noise=False)
    base = dict(y0=2009, y1=2025, registered_sheet="S",
                asserted_rho=5.696531)
    return {
        "control_false": dict(base, sheets={"S": cf}),
        "control_true": dict(base, sheets={"S": ct}),
        "real": dict(y0=2009, y1=2025, registered_sheet="1.7",
                     asserted_rho=5.696531, sheets=sheets)}


# ================================================================== M2
def _own_cells(pan, years=(2009, 2015, 2018, 2025)):
    c = M.cells_for(pan, list(years), "mean4Q")
    return ({k: M.rnd(v["P"], 3) for k, v in c.items()},
            {k: M.rnd(v["A"], 3) for k, v in c.items()})


def m2_cases():
    pc = adj()["power_check"]
    aP = {k: v for k, v in pc["event_floor"]["cell_P"].items()}
    aA = {k: v for k, v in pc["denominator_floor"]["cell_A"].items()}
    out = {}

    def mk(sn):
        def go(seed):
            pan = syn(sn, seed)[0]
            p_, a_ = _own_cells(pan)
            return {"panel": pan, "years": [2009, 2015, 2018, 2025],
                    "asserted_P": p_, "asserted_A": a_}
        return go
    out["control_false"] = mk("SYN-THIN")
    out["control_true"] = mk("SYN-FAT")
    out["real"] = {"panel": ew_indep(), "years": [2009, 2015, 2018, 2025],
                   "asserted_P": aP, "asserted_A": aA}
    return out


# ================================================================== M3
def _pairs(T=2025):
    return {"pre_primary": (2009, 2015), "post_primary": (2018, T),
            "full": (2009, T), "pre_fallback": (2009, 2013),
            "post_alt": (2019, T)}


def m3_cases():
    out = {}

    def mk(builder):
        def go(seed):
            pan = builder(seed)
            bl = M.books_of(pan)
            c = M.cells_for(pan, [2009, 2015, 2018, 2025], "mean4Q")
            return {"panel": pan, "pairs": _pairs(),
                    "asserted_pre": M.rho_of(c, bl, 2009, 2015),
                    "asserted_post": M.rho_of(c, bl, 2018, 2025)}
        return go
    out["control_false"] = mk(lambda s: B.geom_panel(2.5, seed=s))
    out["control_true"] = mk(lambda s: syn("SYN-A", s)[0])
    out["real"] = {"panel": ew_indep(), "pairs": _pairs(),
                   "asserted_pre": 1.687458, "asserted_post": 1.684499}
    return out


# ================================================================== M4
def m4_cases():
    pan = ew()
    base = dict(panel=pan, pre=(2009, 2015), post=(2018, 2025), T=2025)
    return {
        "control_false": dict(base, run_fixity=False,
                              non_fixity=["interior_cell_perturbation"]),
        "control_true": dict(base, run_fixity=True,
                             non_fixity=["mixed_convention"]),
        "real": dict(base, run_fixity=True,
                     non_fixity=["mixed_convention",
                                 "interior_cell_perturbation"])}


# ================================================================== M5
def m5_cases():
    ev = B.quarter_convention_evidence(XLSX, "2016Q1")
    real = {"notes_rows": B.notes_rows(XLSX), "asserted_quarter": "2016Q1",
            "statutory_date": "2016-03-21", "convention_evidence": ev}
    cf = {"notes_rows": [
        {"row": 20, "text": "most 2nd charge loans go into a separate "
                            "reporting category (non-regulated) up to Q2 2016."},
        {"row": 21, "text": "From Q3 2016 2nd charge lending is included in "
                            "the regulated section."}],
          "asserted_quarter": "2016Q1", "statutory_date": "2016-03-21",
          "convention_evidence": dict(ev)}
    ct_ev = {"established": True,
             "pattern_hits": {"declared": [{"sheet": "Notes", "row": 3,
                                            "text": "Quarters are reporting "
                                                    "periods beginning 1 "
                                                    "April; 2016Q1 is the "
                                                    "quarter beginning 1 "
                                                    "April 2016"}]},
             "assumed_convention": "declared in the workbook",
             "interval_for_asserted_quarter": ["2016-04-01", "2016-06-30"]}
    ct = {"notes_rows": [
        {"row": 3, "text": "Quarters are reporting periods beginning 1 April; "
                           "2016Q1 is the quarter beginning 1 April 2016."},
        {"row": 21, "text": "From Q1 2016 2nd charge lending is included in "
                            "the regulated section."}],
          "asserted_quarter": "2016Q1", "statutory_date": "2016-03-21",
          "convention_evidence": ct_ev}
    return {"control_false": cf, "control_true": ct, "real": real}


# ================================================================== M6
def m6_cases():
    cells = B.workbook_text_cells(XLSX)
    real = {"cells": cells, "headline_sheets": ["1.7", "Notes"],
            "endpoint_years": [2009, 2015, 2018, 2025]}
    cf_cells = []
    for i in range(9):
        cf_cells.append({"sheet": "N", "row": i,
                         "text": f"Due to reporting improvements number {i}, "
                                 f"some data have moved category in "
                                 f"20{10+i} Q2."})
    for i in range(11):
        cf_cells.append({"sheet": "N", "row": 100 + i,
                         "text": f"Due to reporting improvements number "
                                 f"{i+9}, some data have moved category in "
                                 f"Q3 20{10+i}."})
    cf = {"cells": cf_cells, "headline_sheets": ["N"],
          "endpoint_years": [2010, 2015, 2018, 2020]}
    ct_cells = []
    for i in range(9):
        y = 2010 + i
        ct_cells.append({"sheet": "1.7" if i < 2 else "X", "row": i,
                         "text": f"Due to reporting improvements {i}, some "
                                 f"data have moved category in {y} Q2, "
                                 f"Q2 {y}, June {y}."})
    ct = {"cells": ct_cells, "headline_sheets": ["1.7"],
          "endpoint_years": [2010, 2011, 2018, 2025]}
    return {"control_false": cf, "control_true": ct, "real": real}


# ================================================================== M7
def m7_cases():
    note = None
    for h in adj()["mlar_note_changes"]:
        if h["sheet"] == "1.7":
            note = {"quarter": h["quarters"][0], "text": h["text"]}
    real = {"note": note, "panel": ew(), "base": 2009, "T": 2025,
            "T_alt": 2024, "post_base": 2018}
    cf = {"note": {"quarter": "2025Q2",
                   "text": "Due to improvements in reporting, some balances "
                           "outstanding have been moved between sub-tables "
                           "in 2025 Q2."},
          "panel": ew(), "base": 2009, "T": 2025, "T_alt": 2024,
          "post_base": 2018}
    ct = lambda seed: {"note": {"quarter": "2025Q2",
                   "text": "Due to improvements in reporting, some arrears "
                           "cases have been reclassified as new possessions "
                           "in the quarter in 2025 Q2."},
          "panel": B.step_panel("2025Q1", "2025Q4", 0.30, seed=seed),
          "base": 2009, "T": 2025, "T_alt": 2024, "post_base": 2018}
    return {"control_false": cf, "control_true": ct, "real": real}


# ================================================================== M8
def _breaksets(chron, cells):
    inside = sorted({q for h in cells for q in h["quarters"]
                     if 2009 <= int(q[:4]) <= 2025}, key=M.qidx)
    b2 = ["2014Q2", "2016Q2", "2020Q1"]
    b3 = sorted(set(b2 + inside), key=M.qidx)
    prov = {
        "B1": "the single tested break alone, no other break in the design",
        "B2": "the registered set {2014Q2, 2016Q2, 2020Q1}",
        "B3": ("the registered set {2014Q2, 2016Q2, 2020Q1} plus every quarter "
               "the M6 union enumeration returns that lies inside 2009 to "
               f"2025, which is {len(inside)} quarters ("
               + ", ".join(inside) + f"), giving {len(b3)} distinct quarters")}
    return {"B1": [], "B2": b2, "B3": b3}, prov, inside


def m8_cases():
    cells = B.workbook_text_cells(XLSX)
    bs, prov, inside = _breaksets(P.EW_CHRONOLOGY,
                                  A.enumerate_notes(cells, "union"))
    base = dict(dates=["2016Q1", "2016Q2"], registered_breakset="B2")
    syn_bs = {"B1": [], "B2": ["2014Q2", "2016Q2", "2020Q1"],
              "B3": ["2014Q2", "2015Q2", "2016Q2", "2020Q1"]}
    # the synthetic controls carry no workbook and therefore no M6
    # enumeration; their B3 is a constructed stand-in and must not be
    # described as the enumerated set.
    syn_prov = {
        "B1": "the single tested break alone, no other break in the design",
        "B2": "the registered set {2014Q2, 2016Q2, 2020Q1}",
        "B3": ("the registered set plus one constructed extra quarter 2015Q2. "
               "The control carries no workbook, so no M6 enumeration exists "
               "for it and 2015Q2 is NOT an enumerated quarter")}
    return {
        "control_false": lambda s: dict(base, panel=syn("SYN-A0", s)[0],
                                        breaksets=syn_bs,
                                        breakset_provenance=syn_prov,
                                        m6_quarters_inside_span=[]),
        "control_true": lambda s: dict(base, panel=syn("SYN-A", s)[0],
                                       breaksets=syn_bs,
                                       breakset_provenance=syn_prov,
                                       m6_quarters_inside_span=[]),
        "real": dict(base, panel=ew_full(), breaksets=bs,
                     breakset_provenance=prov,
                     m6_quarters_inside_span=inside)}


# ================================================================== M9
def m9_cases():
    base = dict(dates=["2014Q2", "2015Q2"], breakset=["2016Q2", "2020Q1"])
    return {
        "control_false": lambda s: dict(base, panel=B_planted(s)[0]),
        "control_true": lambda s: dict(base, panel=B_scaled_up(s)),
        "real": dict(base, panel=ew_full())}


def B_planted(seed=0):
    fr, tr = S.core("B_planted", r_fall=3.0, planted=[("2014Q2", 0.50)],
                    seed=seed)
    return S.to_panel(fr), tr


def B_scaled_up(seed=0):
    fr, _ = S.core("B_fat", r_fall=3.0, stock_scale=400.0, seed=seed)
    return S.to_panel(fr)


# ================================================================== M10
def m10_cases():
    base = dict(dates=["2016Q1", "2016Q2"], registered_date="2016Q2")
    return {
        "control_false": lambda s: dict(base, panel=syn("SYN-A0", s)[0],
                                        documented_date="2016Q2",
                                        asserted_gain=20414.5),
        "control_true": lambda s: dict(base, panel=syn("SYN-A", s)[0],
                                       documented_date="2016Q2",
                                       asserted_gain=_syn_a_gain()),
        "real": dict(base, panel=ew(), documented_date="2016Q1",
                     asserted_gain=20414.5)}


def _syn_a_gain():
    pan = syn("SYN-A")[0]
    idx = list(pan["regulated"].index)
    i = idx.index("2016Q2")
    v = float(pan["regulated"].loc["2016Q2", "den"])
    m = float(pan["regulated"].loc[idx[i - 4:i], "den"].mean())
    return v - m


# ================================================================== M11
def m11_cases():
    return {
        "control_false": lambda s: {
            "panel": B.bridge_only_panel(rho=3.00, A0=250000.0, i0=0.02,
                                         seed=s),
            "bridge": (2015, 2018), "phi_registered": 1.0},
        "control_true": lambda s: {
            "panel": S.to_panel(S.core("A_NB", r_fall=1.0, noise="nb",
                                       nb_phi=280.0, seed=s)[0]),
            "bridge": (2015, 2018), "phi_registered": 280.0},
        "real": {"panel": ew(), "bridge": (2015, 2018),
                 "phi_registered": PHI_REG}}


# ================================================================== M12
def _m12_case(pan, nrep=2000):
    r, V = panel_stats(pan)
    return {"panel": pan, "pre": (2009, 2015), "post": (2018, 2025),
            "k": V["k"], "phi_quarterly": r["phi"]["used"],
            "rho_stable": V["rho_stable"], "n_rep": nrep}


def m12_cases():
    return {"control_false": lambda s: _m12_case(syn("SYN-SEAS", s)[0]),
            "control_true": lambda s: _m12_case(syn("SYN-NB(280)", s)[0]),
            "real": {"panel": ew(), "pre": (2009, 2015), "post": (2018, 2025),
                     "k": 1.230769, "phi_quarterly": PHI_REG,
                     "rho_stable": 3.617469, "n_rep": 2000}}


# ================================================================== M13
def m13_cases():
    y = [2009, 2015, 2018, 2025]
    return {"control_false": lambda s: {"panel": syn("SYN-THIN", s)[0],
                                        "years": y, "k": 1.230769},
            "control_true": lambda s: {"panel": syn("SYN-FAT", s)[0],
                                       "years": y, "k": 1.230769},
            "real": {"panel": ew(), "years": y, "k": 1.230769}}


# ================================================================== M14/M15
def _qs(pan, y0, y1):
    return [q for q in M.qlabels(y0, y1) if q in M.common_quarters(pan)]


def m14_cases():
    def mk(pan):
        return {"panel": pan, "pre_qs": _qs(pan, 2009, 2015),
                "post_qs": _qs(pan, 2018, 2025), "phi_allowance": ALLOWANCE}
    return {"control_false": lambda s: mk(syn("SYN-THIN", s)[0]),
            "control_true": lambda s: mk(syn("SYN-NB(280)", s)[0]),
            "real": mk(ew())}


def m15_cases():
    def mk(pan, y1=2025):
        pre = _qs(pan, 2009, 2015)
        post = [q for q in _qs(pan, 2018, y1) if q[:4] not in ("2020", "2021")]
        w = {"pre_2009_2015": pre}
        if post:
            w["post_ex_covid"] = post
        return {"panel": pan, "windows": w, "phi_allowance": ALLOWANCE}
    def cfb(seed):
        cf = B.nonlinear_trend_panel(seed=seed)
        return {"panel": cf, "windows": {"pre_2009_2015": _qs(cf, 2009, 2015)},
                "phi_allowance": ALLOWANCE}

    def ctb(seed):
        nb = S.to_panel(S.core("NB150", r_fall=3.0, noise="nb", nb_phi=150.0,
                               seed=seed)[0])
        return {"panel": nb, "windows": {"pre_2009_2015": _qs(nb, 2009, 2015)},
                "phi_allowance": ALLOWANCE}
    return {"control_false": cfb, "control_true": ctb,
            "real": mk(ew())}


# ================================================================== M16
def m16_cases():
    def mk(pan, ch):
        return {"panel": pan, "chronology": ch, "pre_qs": _qs(pan, 2009, 2015),
                "post_qs": _qs(pan, 2018, 2025)}
    return {"control_false": lambda s: mk(syn("SYN-FAT", s)[0],
                                          S.SYN_CHRONOLOGY),
            "control_true": lambda s: mk(syn("SYN-NB(280)", s)[0],
                                         S.SYN_CHRONOLOGY),
            "real": mk(ew(), P.EW_CHRONOLOGY)}


# ================================================================== M17
def m17_cases():
    reg = (ATTACKS / "RESTRICTION-TEST-REGISTER.md").read_text()
    mt_r = (ATTACKS / "RESTRICTION-TEST-REGISTER.md").stat().st_mtime
    mt_j = (ATTACKS / "v2r3_restriction.json").stat().st_mtime

    def mk(pan, specs):
        return {"panel": pan, "pre": (2009, 2015), "post": (2018, 2025),
                "phi_specs": specs, "register_text": reg,
                "register_mtime": mt_r, "results_mtime": mt_j}
    def sc(sn):
        def go(seed):
            pan = syn(sn, seed)[0]
            r, _ = panel_stats(pan)
            return mk(pan, {"segment_dummy": r["phi"]["used"],
                            "literal": r["phi"]["detail"]["literal"]["phi"]})
        return go
    return {"control_false": sc("SYN-FAT"), "control_true": sc("SYN-C1"),
            "real": mk(ew(), {"segment_dummy": PHI_REG, "literal": PHI_LIT})}


# ============================================================== M18 to M20
SEEDS = list(range(21))


def sweep(name):
    return cache(("sweep", name), lambda: Bk.seed_sweep(
        lambda s: S.make(name, seed=s), SEEDS, None))


def noiseless_audit(kind):
    pan, ch, _ = S.noiseless(kind)
    bl = M.books_of(pan)
    c = M.cells_for(pan, [2009, 2015, 2018, 2025], "mean4Q")
    rp = M.rho_of(c, bl, 2009, 2015)
    rb = M.rho_of(c, bl, 2015, 2018)
    rq = M.rho_of(c, bl, 2018, 2025)
    rf = M.rho_of(c, bl, 2009, 2025)
    rs = float(np.exp((16 / 13.0) * (np.log(rp) + np.log(rq))))
    reg = ({"rho_pre": 1.000, "rho_post": 1.000, "rho_bridge": 2.9904,
            "rho_full": 2.9904, "rho_stable": 1.000} if kind == "SYN-A"
           else {"rho_pre": 1.5098, "rho_post": 1.5177, "rho_bridge": 3.4947,
                 "rho_full": 8.0079, "rho_stable": 2.7747})
    got = {"rho_pre": rp, "rho_post": rq, "rho_bridge": rb, "rho_full": rf,
           "rho_stable": rs}
    mx = max(abs(100 * (got[k] - reg[k]) / reg[k]) for k in reg)
    return {"computed": {k: M.rnd(v, 5) for k, v in got.items()},
            "register_states": reg, "max_abs_rel_diff_pct": M.rnd(mx, 4),
            "rho_stable_rel_diff_pct": M.rnd(
                abs(100 * (rs - reg["rho_stable"]) / reg["rho_stable"]), 4)}


def m18_cases():
    return {"control_false": {"rows": sweep("SYN-B"),
                              "audit": noiseless_audit("SYN-B")},
            "control_true": {"rows": sweep("SYN-A"),
                             "audit": noiseless_audit("SYN-A")},
            "real": {"rows": sweep("SYN-A"), "audit": noiseless_audit("SYN-A")}}


def m19_cases():
    return {"control_false": {"rows": sweep("SYN-A"),
                              "audit": noiseless_audit("SYN-A")},
            "control_true": {"rows": sweep("SYN-B"),
                             "audit": noiseless_audit("SYN-B")},
            "real": {"rows": sweep("SYN-B"), "audit": noiseless_audit("SYN-B")}}


def m20_cases():
    return {"control_false": {"rows_c1": sweep("SYN-B"),
                              "rows_c2": sweep("SYN-B")},
            "control_true": {"rows_c1": sweep("SYN-C1"),
                             "rows_c2": sweep("SYN-C2")},
            "real": {"rows_c1": sweep("SYN-C1"), "rows_c2": sweep("SYN-C2")}}


# ================================================================== M21
def prior_search():
    pats = [re.compile(r"\b\d\.\d\s*(to|and|-|–)\s*\d\.\d\b"),
            re.compile(r"prior|expect|predict|disclosed", re.I)]
    hits = []
    for nm in ("SPEC.md", "STAGE0.md"):
        p = WS / nm
        if not p.exists():
            continue
        for i, line in enumerate(p.read_text().splitlines(), start=1):
            if pats[0].search(line) and pats[1].search(line):
                hits.append({"file": nm, "line": i, "text": line.strip()[:200]})
    return hits


def control_a_grid():
    grid, rev = [], []
    for stock in (20_000, 40_000, 80_000, 160_000):
        for inten in (0.002, 0.004, 0.008, 0.016, 0.032):
            for q in ("2016Q1", "2016Q2", "2016Q3"):
                fr, _ = S.core("gridA", r_fall=1.0, sc_a0=stock, i_sc=inten,
                               move_q=q)
                pan = S.to_panel(fr)
                bl = M.books_of(pan)
                c = M.cells_for(pan, [2009, 2015, 2018, 2025], "mean4Q")
                rf = M.rho_of(c, bl, 2009, 2025)
                rp = M.rho_of(c, bl, 2009, 2015)
                rq = M.rho_of(c, bl, 2018, 2025)
                rs = float(np.exp((16 / 13.0) * (np.log(rp) + np.log(rq))))
                grid.append({"sc_stock": stock, "sc_intensity": inten,
                             "move_quarter": q, "rho_full": M.rnd(rf, 6),
                             "rho_stable": M.rnd(rs, 6)})
    for stock in (20_000, 40_000, 80_000, 160_000):
        for q in ("2016Q1", "2016Q2", "2016Q3"):
            fr, _ = S.core("gridArev", r_fall=1.0, sc_a0=stock, i_sc=0.10,
                           move_q=q)
            pan = S.to_panel(fr)
            bl = M.books_of(pan)
            c = M.cells_for(pan, [2009, 2015, 2018, 2025], "mean4Q")
            rev.append({"sc_stock": stock, "sc_intensity": 0.10,
                        "move_quarter": q,
                        "rho_full": M.rnd(M.rho_of(c, bl, 2009, 2025), 6)})
    return grid, rev


def m21_cases():
    grid, rev = cache("m21grid", control_a_grid)
    hits = prior_search()
    fake_hits = [{"file": "synthetic", "line": 1,
                  "text": "the prior range is 2.6 to 3.9"}]
    cf_grid = [{"sc_stock": 0, "sc_intensity": 0, "move_quarter": "x",
                "rho_full": (3.0 if i == 0 else 1.2)} for i in range(60)]
    ct_grid = [{"sc_stock": 0, "sc_intensity": 0, "move_quarter": "x",
                "rho_full": 3.0} for _ in range(60)]
    good_rev = [{"rho_full": 0.5}]
    return {"control_false": {"prior_hits": fake_hits, "grid": cf_grid,
                              "reversal": good_rev},
            "control_true": {"prior_hits": fake_hits, "grid": ct_grid,
                             "reversal": good_rev},
            "real": {"prior_hits": hits, "grid": grid, "reversal": rev}}


# ================================================================== M22
def _four_ses(pan, k, phi_reg, nrep=2000):
    ph_a, _ = A.annual_phi(pan, (2009, 2015), (2018, 2025))
    se_bs, _, _ = A.block_bootstrap_se(pan, (2009, 2015), (2018, 2025), k,
                                       n_rep=nrep)
    g = M.phi_grid(pan, _qs(pan, 2009, 2015), _qs(pan, 2018, 2025))
    c = M.cells_for(pan, [2009, 2015, 2018, 2025], "mean4Q")
    si = float(np.sum([1.0 / v["P"] for v in c.values()]))
    return {"registered": k * float(np.sqrt(phi_reg * si)),
            "phi_annual": k * float(np.sqrt(ph_a * si)),
            "block_bootstrap": se_bs,
            "phi_min_grid": k * float(np.sqrt(max(1.0, g["min"]) * si))}


def m22_cases():
    out = {}

    def sc(sn):
        def go(seed):
            pan = syn(sn, seed)[0]
            r, V = panel_stats(pan)
            return {"rho_stable": V["rho_stable"],
                    "ses": _four_ses(pan, V["k"], r["phi"]["used"])}
        return go
    out["control_false"] = sc("SYN-B")
    out["control_true"] = sc("SYN-C1")
    out["real"] = {"rho_stable": 3.617469,
                   "ses": _four_ses(ew(), 1.230769, PHI_REG)}
    return out


# ================================================================== M23
def m23_cases():
    def mk(builder):
        def go(seed):
            pan = builder(seed)
            r, V = panel_stats(pan)
            return {"bridge_by_dispersion": {
                        "registered": V["rho_bridge_ci95"]},
                    "band_at_step_3": V["band"], "rho_full": V["rho_full"],
                    "rho_bridge": V["rho_bridge"],
                    "min_segment_rho": V["min_segment_rho"]}
        return go
    return {"control_false": mk(lambda s: B.bridge_only_panel(
                rho=5.70, A0=4_000_000.0, i0=0.02, seed=s)),
            "control_true": mk(lambda s: S.to_panel(S.core(
                "A_NB", r_fall=1.0, noise="nb", nb_phi=280.0, seed=s)[0])),
            "real": None}


# ================================================================== M25
def m25_cases():
    cands = adj()["real"]["undocumented_break_scan"]["candidates_scanned"]
    base = ["2016Q2", "2020Q1"]
    mm = ["2014Q2", "2016Q2", "2020Q1"]
    plant = [(q, 0.5) for q in
             ["2010Q2", "2011Q3", "2012Q4", "2013Q2", "2014Q4",
              "2019Q2", "2022Q3", "2023Q4", "2024Q2"]]

    def cf(seed):
        pan = S.to_panel(S.core("A0_NB", r_fall=1.0, relabel=False,
                                noise="nb", nb_phi=280.0, seed=seed)[0])
        return {"panel": pan,
                "candidates": [q for q in cands
                               if q in M.common_quarters(pan)],
                "base_breaks": base, "mean_model_breaks": mm, "n_rep": 2000}

    def ct(seed):
        pan = S.to_panel(S.core("A0_plant", r_fall=1.0, relabel=False,
                                planted=plant, seed=seed)[0])
        return {"panel": pan,
                "candidates": [q for q in cands
                               if q in M.common_quarters(pan)],
                "base_breaks": base, "mean_model_breaks": mm, "n_rep": 2000}
    return {"control_false": cf, "control_true": ct,
            "real": {"panel": ew_full(), "candidates": cands,
                     "base_breaks": base, "mean_model_breaks": mm,
                     "n_rep": 2000}}
