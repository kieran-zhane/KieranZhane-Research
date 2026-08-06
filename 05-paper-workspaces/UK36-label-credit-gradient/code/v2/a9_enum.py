# A9's cut-space enumerator, lifted verbatim from a9_least_favourable_cut.py so
# that A11 re-uses the SAME cells with no change to the enumerator (register
# AMENDMENT 1, A11). The only difference is that each cell keeps its full fit
# object (rate ratio AND 95 per cent interval) instead of the rate ratio alone;
# the cell space, the discovery and the minimum-cell rule are byte-identical.
import ast
import re

import pandas as pd

import v2common as V

DEPRIV_RE = re.compile(r"depriv|deprivation|income|poverty|woz|simd|imd|"
                       r"rank|quintile|living", re.I)


def discover():
    src = {p.name: p.read_text() for p in
           [V.W / "code/07_g2_attack.py", V.W / "code/11_nl_g2_leg.py"]}
    rungs, windows, countries, declared = set(), set(), set(), {}
    for name, s in src.items():
        t = ast.parse(s)
        for n in ast.walk(t):
            if isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Constant) \
               and isinstance(n.slice.value, str) and isinstance(n.value, ast.Name) \
               and n.value.id in ("rungs", "cuts"):
                rungs.add(n.slice.value)
            if isinstance(n, ast.Compare) and isinstance(n.left, ast.Attribute) \
               and n.left.attr == "year":
                op = type(n.ops[0]).__name__
                v = n.comparators[0]
                if isinstance(v, ast.Constant):
                    windows.add(f"year_{ {'GtE':'ge','Lt':'lt','Eq':'eq'}.get(op, op) }"
                                f"_{v.value}".replace(" ", ""))
            if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "SPECS":
                for k, val in zip(n.value.keys, n.value.values):
                    countries.add(k.value)
                    for kw in val.keywords:
                        if kw.arg == "depriv":
                            declared[k.value] = [e.value for e in kw.value.elts]
            if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "DEP":
                declared["netherlands"] = [e.value for e in n.value.elts]
                countries.add("netherlands")
    return sorted(countries), sorted(rungs), sorted(windows), declared


COUNTRIES, PIPE_RUNGS, PIPE_WINDOWS, PIPE_DEP = discover()
RUNGS = ["S0", "A1", "A2", "S3"]


def window_defs(df):
    w = {"all_years": lambda d: d}
    for s in PIPE_WINDOWS:
        m = re.match(r"year_(ge|lt|eq)_(\d+)", s)
        if not m:
            continue
        op, yr = m.group(1), int(m.group(2))
        w[s] = (lambda d, o=op, y=yr: d[d.year >= y] if o == "ge"
                else (d[d.year < y] if o == "lt" else d[d.year == y]))
    for y in sorted(df.year.unique()):
        w[f"year_eq_{y}"] = (lambda d, y=y: d[d.year == y])
    return w


def depriv_variants(country, df):
    s = V.COUNTRIES[country]
    excl = {s["y"], s["off"], s["expo"], s["gas_expo"], "offgas_share",
            s["ncerts"], s["ngas"], "year", s["cluster"], "depriv_x_nation"}
    disc = [c for c in df.columns
            if c not in excl and DEPRIV_RE.search(c)
            and pd.api.types.is_numeric_dtype(df[c])]
    out = {"declared": list(s["depriv"])}
    for c in disc:
        out["only_" + c] = [c]
    return out


def enumerate_country(country, df, ycol, extra_dep=None):
    s = V.COUNTRIES[country]
    wins = window_defs(df)
    deps = depriv_variants(country, df)
    if extra_dep:
        deps.update(extra_dep)
    gas_opts = ["gas_off"] + (["gas_on"] if s["gas_expo"] else [])
    cells = {}
    for gk in gas_opts:
        base = df if gk == "gas_off" else V.gas_restrict(country, df)
        expo = s["expo"] if gk == "gas_off" else s["gas_expo"]
        for wk, wf in wins.items():
            d = wf(base)
            if len(d) <= 30:
                continue
            for rk in RUNGS:
                for dk, dv in deps.items():
                    if rk in ("S0", "A1") and dk != "declared":
                        continue
                    ctrl = ({"S0": [], "A1": ["offgas_share"], "A2": list(dv),
                             "S3": ["offgas_share"] + list(dv)})[rk]
                    r = V.fit_gradient(d, ycol, s["off"], expo, ctrl, s["cluster"])
                    if r is not None:
                        cells[(rk, wk, gk, dk)] = r
    arg = min(cells, key=lambda k: cells[k]["rr"])
    return {"n_cells": len(cells), "min": cells[arg]["rr"], "argmin": arg,
            "cells": cells}
