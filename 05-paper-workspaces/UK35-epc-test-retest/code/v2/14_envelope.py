#!/usr/bin/env python3
"""UK-35 envelope check: true extremes of the paper's headline statistic over
the full product space derived from the paper's own analysis code.

Run at the measurement stage after the protocol-v2 adjudication. This is not an
attack and carries no falsification condition. It measures where the true
extremes of the derived specification space sit, and compares them with the
one-at-a-time star through the paper's own base cell, which is what the
manuscript published.

The statistic is the same-dwelling band-disagreement rate on the accumulated
stock of consecutive repeat pairs, per register, which is the quantity the
abstract carries. Two spaces, both derived with
`_shared-tools/candidate_space.py`, which refuses hand-written level lists:

  S1  England and Wales: interval window x characteristics-match strength x
      transaction-type restriction x reweighting scheme.
  S2  France: interval window x characteristics-match strength x address-key
      restriction x reweighting scheme.

Every level is read off the pipeline source. The interval windows come from the
paper's own ast enumerator `enumerate_cuts.enumerate_code`, run over `code/`.
The four factorial dimensions are read from the loop targets of the pipeline's
own factorial functions with `enumerate_cuts.loop_dimensions`, restricted to the
enclosing function so that the England and Wales and French grids are not
conflated; `candidate_space.for_loop_levels` refuses these loops because their
tuple elements are runtime masks, so they enter through `data_derived`, which
flags them runtime-derived under limitation L3.

SEED = 0. Single process. Writes code/v2/_envelope.json.
"""
from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
WS = HERE.parent.parent                      # UK35-epc-test-retest
SHARED = WS.parent / "_shared-tools"
sys.path.insert(0, str(SHARED))
sys.path.insert(0, str(HERE))

from candidate_space import (CandidateSpace, Cell, SkipCell,  # noqa: E402
                             data_derived, for_loop_levels)
from enumerate_cuts import enumerate_code, loop_dimensions  # noqa: E402

SEED = 0
np.random.seed(SEED)

CODE = WS / "code"
PROC = WS / "data" / "processed"
RES = WS / "results"
A05 = CODE / "v2" / "a05_least_favourable.py"
NINEX = CODE / "9x_redteam_fixes.py"

LETTERS = np.array(list("ABCDEFG"))
MIN_NEFF, MIN_MASS = 200, 0.90               # the pipeline's own floors


# --------------------------------------------------------------------------- #
# level readers: structural, over the pipeline's own source
# --------------------------------------------------------------------------- #
def fn_loop_levels(path: Path, funcname: str, target: str) -> list:
    """Levels of loop target `target` inside function `funcname` of `path`.

    Uses the paper's own extractor `enumerate_cuts.loop_dimensions`, applied to
    the sub-tree of the named function so that two factorials in one file are
    not merged. Nothing is named by hand: the function name and the loop
    variable name are the pipeline's own vocabulary.
    """
    tree = ast.parse(path.read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == funcname:
            out = []
            for d in loop_dimensions(node):
                if d["target"] == target:
                    out.extend(d["values"])
            if not out:
                raise SystemExit(f"no loop target {target!r} in {funcname}()")
            # preserve first-appearance order, drop repeats
            seen, ordered = set(), []
            for v in out:
                if v not in seen:
                    seen.add(v)
                    ordered.append(v)
            return ordered
    raise SystemExit(f"no function {funcname}() in {path.name}")


def enumerated_windows() -> list:
    """Every interval window the pipeline names anywhere in code/, by ast."""
    e = enumerate_code(CODE)
    return [f"interval_{lo}_{hi}d" for lo, hi in e["interval_windows"]]


def window_bounds(level: str) -> tuple:
    lo, hi = level.removeprefix("interval_").removesuffix("d").split("_")
    return int(lo), int(hi)


# --------------------------------------------------------------------------- #
# the estimator
# --------------------------------------------------------------------------- #
def reweight(dis, cells, target):
    tab = pd.DataFrame({"cell": np.asarray(cells), "dis": np.asarray(dis)})
    if not len(tab):
        return None
    ps = tab["cell"].value_counts(normalize=True)
    tgt = pd.Series(target, dtype=float)
    tgt = tgt[tgt.index.isin(ps.index)]
    covered = float(tgt.sum())
    if tgt.sum() == 0:
        return None
    tgt = tgt / tgt.sum()
    w = (tgt / ps[tgt.index]).to_dict()
    ww = tab["cell"].map(w).fillna(0.0).to_numpy()
    if ww.sum() == 0:
        return None
    rate = float((ww * tab["dis"]).sum() / ww.sum())
    neff = float(ww.sum() ** 2 / (ww ** 2).sum())
    return {"rate": rate, "kish_neff": neff, "mass": covered}


class EWPanel:
    def __init__(self):
        ew = pd.read_parquet(PROC / "ew_pairs.parquet")
        b = json.loads((RES / "ew_build.json").read_text())
        self.g = ew["gap"].to_numpy()
        self.wm = (ew["same_era"] & ew["same_rt"]).to_numpy()
        self.dis = (ew["band0"].to_numpy() != ew["band1"].to_numpy())
        self.b0 = ew["band0"].to_numpy()
        self.pt0 = ew["pt0"].to_numpy()
        n = len(self.g)
        self.ch = {"fabric_strict": ew["fabric_strict"].to_numpy(),
                   "fabric_tolerant": ew["fabric_tol"].to_numpy(),
                   "coarse_geometry_only": ew["core_strict"].to_numpy(),
                   "no_characteristics_match": np.ones(n, bool)}
        txn1 = ew["txn1"].to_numpy()
        tv = {v: k for k, v in b["vocab"]["transaction_type"].items()}
        self.ptv = {v: k for k, v in b["vocab"]["property_type"].items()}
        rt_terms = ("green deal", "eco assessment", "rhi application",
                    "fit application", "grant scheme", "stock condition survey")
        codes = {c: tv[c].strip().lower() for c in np.unique(txn1)}
        retro = np.isin(txn1, [c for c, s in codes.items()
                               if any(t in s for t in rt_terms)])
        self.tx = {
            "all_transaction_types": np.ones(n, bool),
            "excl_retrofit_programme": ~retro,
            "rental_second_cert_only": np.isin(
                txn1, [c for c, s in codes.items() if "rental" in s]),
            "marketed_sale_second_cert_only": np.isin(
                txn1, [c for c, s in codes.items() if "marketed sale" in s])}
        reg = {}
        for k, v in b["register_band_property_counts"].items():
            reg[k] = reg.get(k, 0) + v
        tot = sum(reg.values())
        self.reg_bp = {k: v / tot for k, v in reg.items()}
        self.reg_b = {}
        for k, v in self.reg_bp.items():
            self.reg_b[k.split("|")[0]] = self.reg_b.get(k.split("|")[0], 0.0) + v
        del ew

    def evaluate(self, cell: Cell):
        lo, hi = window_bounds(cell["D_window"])
        m = (self.g >= lo) & (self.g <= hi) & self.wm \
            & self.ch[cell["D_characteristics"]] & self.tx[cell["D_transaction"]]
        n = int(m.sum())
        if n == 0:
            raise SkipCell("no pairs survive this cell")
        scheme = cell["D_reweight"]
        if scheme == "unweighted":
            return float(self.dis[m].mean()), {"n": n, "kish_neff": float(n),
                                               "mass": 1.0}
        cb = LETTERS[self.b0[m]]
        if scheme == "reweight_band":
            r = reweight(self.dis[m], cb, self.reg_b)
        else:
            cbp = np.char.add(np.char.add(cb, "|"),
                              pd.Series(self.pt0[m]).map(self.ptv).fillna("")
                              .to_numpy().astype(str))
            r = reweight(self.dis[m], cbp, self.reg_bp)
        if r is None:
            raise SkipCell("the register carries no mass on this cell's strata")
        return r["rate"], {"n": n, "kish_neff": r["kish_neff"], "mass": r["mass"]}


class FRPanel:
    def __init__(self):
        fr = pd.read_parquet(PROC / "fr_pairs.parquet")
        b = json.loads((RES / "fr_build.json").read_text())
        self.g = fr["gap"].to_numpy()
        self.same_era = (fr["era0"] == fr["era1"]).to_numpy()
        self.ok_key = ~fr["key_conflict"].to_numpy()
        self.dis = (fr["band0"].to_numpy() != fr["band1"].to_numpy())
        self.b0 = fr["band0"].to_numpy()
        kind = fr["kind"].to_numpy()
        n = len(self.g)
        s0, s1 = fr["surf0"].to_numpy(), fr["surf1"].to_numpy()
        s_ok = ~np.isnan(s0) & ~np.isnan(s1)
        surf_strict = s_ok & (s0 == s1)
        surf_tol = s_ok & (np.abs(s0 - s1) <= 1.0)
        chr_ok = np.ones(n, bool)
        for c in ("per", "hen"):
            c0, c1 = fr[f"{c}0"].to_numpy(), fr[f"{c}1"].to_numpy()
            chr_ok &= (c0 == c1) & (c0 != 0)
        hg0, hg1 = fr["hgen0"].to_numpy(), fr["hgen1"].to_numpy()
        hgen_soft = (hg0 == hg1) | (hg0 == 0) | (hg1 == 0)
        hgen_strict = (hg0 == hg1) & (hg0 != 0)
        ver_same = ((fr["ver0"].to_numpy() == fr["ver1"].to_numpy())
                    & (fr["ver0"].to_numpy() != 0))
        full_strict = surf_strict & chr_ok & hgen_soft
        self.ch = {"characteristics_strict": full_strict,
                   "characteristics_tolerant": surf_tol & chr_ok & hgen_soft,
                   "surface_only": surf_strict,
                   "characteristics_plus_generator": full_strict & hgen_strict,
                   "characteristics_plus_same_version": full_strict & ver_same,
                   "no_characteristics_match": np.ones(n, bool)}
        self.ky = {"all_keys": np.ones(n, bool),
                   "maison_only": kind == "maison",
                   "appartement_only": kind != "maison"}
        self.kind = kind
        reg_bt = {k: v for k, v in b["register_band_by_type"].items()
                  if not k.startswith("nan")}
        t = sum(reg_bt.values())
        self.reg_bt = {k: v / t for k, v in reg_bt.items()}
        self.reg_b = {}
        for k, v in self.reg_bt.items():
            self.reg_b[k.split("|")[0]] = self.reg_b.get(k.split("|")[0], 0.0) + v
        del fr

    def evaluate(self, cell: Cell):
        lo, hi = window_bounds(cell["D_window"])
        m = (self.g >= lo) & (self.g <= hi) & self.same_era & self.ok_key \
            & self.ch[cell["D_characteristics"]] & self.ky[cell["D_key"]]
        n = int(m.sum())
        if n == 0:
            raise SkipCell("no pairs survive this cell")
        scheme = cell["D_reweight"]
        if scheme == "unweighted":
            return float(self.dis[m].mean()), {"n": n, "kish_neff": float(n),
                                               "mass": 1.0}
        cb = LETTERS[self.b0[m]]
        if scheme == "reweight_band":
            r = reweight(self.dis[m], cb, self.reg_b)
        else:
            kd = np.where(self.kind[m] == "maison", "maison", "appartement")
            cbt = np.char.add(np.char.add(cb, "|"), kd)
            r = reweight(self.dis[m], cbt, self.reg_bt)
        if r is None:
            raise SkipCell("the register carries no mass on this cell's strata")
        return r["rate"], {"n": n, "kish_neff": r["kish_neff"], "mass": r["mass"]}


# --------------------------------------------------------------------------- #
# spaces
# --------------------------------------------------------------------------- #
def common_dismissals(sp):
    sp.dismiss("name:NL_BANDS",
               "the twelve EP-Online band labels are the Dutch outcome SCALE, "
               "not a specification choice on the England and Wales or French "
               "disagreement rate; the Dutch level is withdrawn from this "
               "paper and enters neither space")
    sp.dismiss("name:REPORTED",
               "a lookup of the figures the earlier draft published, used only "
               "to compute a shortfall; it is a record of past output, not a "
               "knob the pipeline turns")
    sp.dismiss("kw:dtype",
               "a pandas construction argument (float versus default) inside "
               "the reweighting helper; it fixes a numeric type and enters no "
               "formula of the disagreement rate")
    sp.dismiss("kw:tier",
               "the tier label separates same-estimand cuts from subgroup "
               "cuts in the earlier draft's reporting; this envelope evaluates "
               "every cell of the product regardless of tier, so it is a "
               "reporting partition rather than a dimension")
    sp.dismiss("levels:8986b3ab84",
               "the two French characteristic columns period and heating "
               "carrier are looped over to build ONE conjunctive mask; they are "
               "components of a single restriction level, not alternatives")
    sp.dismiss("levels:c5ca0ea268",
               "the 4,000 bootstrap replicate indices of the seeded Dutch "
               "cluster bootstrap; a replicate index is a draw, not a "
               "specification")
    sp.dismiss("levels:d2a8074b4d",
               "the minimum-pairs-per-month filter of the variance "
               "decomposition; it enters no formula of the stock-basis "
               "disagreement rate, which is not computed month by month")
    sp.dismiss("levels:f431c87d95",
               "the register and its minimum-pairs filter paired together for "
               "the monthly series; register is the space axis, one space per "
               "register, and the filter is dismissed immediately above")
    sp.dismiss("levels:6ea22cf2fe",
               "the matched one-month-inflow observation windows; every "
               "matched-basis level is withdrawn from this paper, so the "
               "envelope is built on the stock basis only")
    sp.dismiss("levels:66bd83e0fa",
               "the French matched one-month-inflow observation windows, "
               "withdrawn with the rest of the matched basis")


def build_ew(a05_src, ninex_src):
    sp = CandidateSpace(paper="UK-35",
                        claim="England and Wales stock-basis band-disagreement rate")
    sp.add_source(A05, alias="a05", audit=True)
    sp.add_source(NINEX, alias="9x", audit=True)
    anchor = for_loop_levels(a05_src, target="win")
    sp.add_dimension("D_window", data_derived(
        enumerated_windows, anchor,
        "every interval window named anywhere in code/, read by the paper's "
        "own ast enumerator enumerate_cuts.enumerate_code"))
    sp.add_dimension("D_characteristics", data_derived(
        lambda: fn_loop_levels(A05, "ew_fact", "ch_name"), anchor,
        "the characteristics-match levels of the ch_name loop inside "
        "ew_fact() of a05_least_favourable.py, read by ast"))
    sp.add_dimension("D_transaction", data_derived(
        lambda: fn_loop_levels(A05, "ew_fact", "tx_name"), anchor,
        "the transaction-type restriction levels of the tx_name loop inside "
        "ew_fact() of a05_least_favourable.py, read by ast"))
    sp.add_dimension("D_reweight", data_derived(
        lambda: fn_loop_levels(A05, "ew_fact", "rw_name"), anchor,
        "the reweighting-scheme levels of the rw_name loop inside ew_fact() "
        "of a05_least_favourable.py, read by ast"))
    common_dismissals(sp)
    return sp.build()


def build_fr(a05_src, ninex_src):
    sp = CandidateSpace(paper="UK-35",
                        claim="France stock-basis band-disagreement rate")
    sp.add_source(A05, alias="a05", audit=True)
    sp.add_source(NINEX, alias="9x", audit=True)
    anchor = for_loop_levels(a05_src, target="win")
    sp.add_dimension("D_window", data_derived(
        enumerated_windows, anchor,
        "every interval window named anywhere in code/, read by the paper's "
        "own ast enumerator enumerate_cuts.enumerate_code"))
    sp.add_dimension("D_characteristics", data_derived(
        lambda: fn_loop_levels(A05, "fr_fact", "ch_name"), anchor,
        "the characteristics-match levels of the ch_name loop inside "
        "fr_fact() of a05_least_favourable.py, read by ast"))
    sp.add_dimension("D_key", data_derived(
        lambda: fn_loop_levels(A05, "fr_fact", "ky_name"), anchor,
        "the address-key restriction levels of the ky_name loop inside "
        "fr_fact() of a05_least_favourable.py, read by ast"))
    sp.add_dimension("D_reweight", data_derived(
        lambda: fn_loop_levels(A05, "fr_fact", "rw_name"), anchor,
        "the reweighting-scheme levels of the rw_name loop inside fr_fact() "
        "of a05_least_favourable.py, read by ast"))
    common_dismissals(sp)
    return sp.build()


def floored(space, values, meta):
    """Extremes over the cells that also clear the pipeline's own defensibility
    floors. A floor is a judgement about what is defensible, never about what is
    possible, so it is applied here and NOT as an inadmissibility rule."""
    live = {c: v for c, v in values.items()
            if meta[c]["kish_neff"] >= MIN_NEFF and meta[c]["mass"] >= MIN_MASS}
    if not live:
        return None
    lo = min(live, key=lambda c: live[c])
    hi = max(live, key=lambda c: live[c])
    return {"n_cells": len(live),
            "min": {"value": live[lo], "cell": lo.label(),
                    "n": meta[lo]["n"], "kish_neff": round(meta[lo]["kish_neff"], 1)},
            "max": {"value": live[hi], "cell": hi.label(),
                    "n": meta[hi]["n"], "kish_neff": round(meta[hi]["kish_neff"], 1)}}


def run(space, panel, base_cell):
    meta = {}

    def stat(cell):
        v, m = panel.evaluate(cell)
        meta[cell] = m
        return v

    res = space.extremes(stat)
    base = Cell(base_cell)
    out = res.to_json(base_cell=base)
    out["counts"] = space.counts()
    out["summary"] = space.summary()
    out["limitations"] = space.limitations()
    out["report"] = res.report(direction="min", base_cell=base)
    out["base_cell_value"] = res.values[base]
    out["min_cell_n"] = meta[res.min_cell]["n"]
    out["max_cell_n"] = meta[res.max_cell]["n"]
    out["min_cell_kish_neff"] = round(meta[res.min_cell]["kish_neff"], 1)
    out["max_cell_kish_neff"] = round(meta[res.max_cell]["kish_neff"], 1)
    out["floored"] = floored(space, res.values, meta)
    out["all_values"] = sorted(
        ({"cell": c.label(), "value": v, "n": meta[c]["n"]}
         for c, v in res.values.items()), key=lambda r: r["value"])
    return out


def main():
    from candidate_space import Source
    a05_src = Source(A05, alias="a05")
    ninex_src = Source(NINEX, alias="9x")

    out = {"paper": "UK-35", "seed": SEED,
           "statistic": "same-dwelling band-disagreement rate, accumulated "
                        "stock of consecutive repeat pairs",
           "windows_enumerated": enumerated_windows()}

    ew_space = build_ew(a05_src, ninex_src)
    print(ew_space.summary())
    ew = run(ew_space, EWPanel(),
             {"D_window": "interval_1_730d",
              "D_characteristics": "fabric_strict",
              "D_transaction": "all_transaction_types",
              "D_reweight": "unweighted"})
    print(ew["report"])
    out["S1_england_wales"] = ew

    fr_space = build_fr(a05_src, ninex_src)
    print(fr_space.summary())
    fr = run(fr_space, FRPanel(),
             {"D_window": "interval_1_730d",
              "D_characteristics": "characteristics_strict",
              "D_key": "all_keys",
              "D_reweight": "unweighted"})
    print(fr["report"])
    out["S2_france"] = fr

    (HERE / "_envelope.json").write_text(json.dumps(out, indent=1))
    print("\nwrote", HERE / "_envelope.json")


if __name__ == "__main__":
    main()
