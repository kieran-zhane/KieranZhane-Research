# A9 on C9: the least favourable cut, mechanically enumerated.
# NOTE: the device this attack repairs is WITHDRAWN; see attacks/ENVELOPE-CHECK.md.
# Register section 4, A9. The candidate space is DERIVED by inspecting the
# pipeline modules, never written out by hand.
import ast
import re

import numpy as np
import pandas as pd

import v2common as V

AID = "A9"
THRESH = ("OVERTURNED if for any country the enumerated minimum is more than "
          "0.02 below the printed least-favourable value, or the argmin cell "
          "is not the printed one; else SURVIVES")

PRINTED = {                       # results/attack.json and results/nl_g2_leg.json
    "england_wales": (1.02357633361405, ("S3", "year_ge_2022", "gas_off", "declared")),
    "scotland": (0.6743639838778847, ("S3", "all_years", "gas_on", "declared")),
    "france": (1.047348402322862, ("S3", "year_eq_2024", "gas_off", "declared")),
    "netherlands": (0.9413, ("S3", "year_ge_2022", "gas_off", "declared")),
}
DEPRIV_RE = re.compile(r"depriv|deprivation|income|poverty|woz|simd|imd|"
                       r"rank|quintile|living", re.I)


# ---------------------------------------------- dimension discovery (ast) ----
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
                        cells[(rk, wk, gk, dk)] = r["rr"]
    arg = min(cells, key=lambda k: cells[k])
    return {"n_cells": len(cells), "min": cells[arg], "argmin": arg, "cells": cells}


def verdict(res):
    v = "SURVIVES"
    for c, (pv, pc) in PRINTED.items():
        if c not in res:
            continue
        if res[c]["min"] < pv - 0.02 or tuple(res[c]["argmin"]) != pc:
            v = "OVERTURNED"
    return v


real = {c: enumerate_country(c, V.load(c), V.COUNTRIES[c]["y"]) for c in PRINTED}
real_v = verdict(real)

# ------------------------------------------------------------- CONTROL-FALSE -
# One extra cell in the deprivation-measure dimension, generated at a gradient
# 0.20 below the printed England and Wales minimum.
EW = V.COUNTRIES["england_wales"]
ew = V.load("england_wales")
g = V.rng()
x10 = ew[EW["expo"]].values * V.EXPO_MULT
zx = (x10 - x10.mean()) / x10.std()
ew["depriv_injected"] = 0.7 * zx + np.sqrt(1 - 0.49) * g.normal(size=len(ew))
k = np.log(PRINTED["england_wales"][0] - 0.20)
rate0 = V.year_effects(ew, EW["y"], EW["off"])
ew["y_syn"] = V.poisson_draw(
    ew[EW["off"]].values * rate0 * np.exp(k * x10 + 0.5 * ew.depriv_injected.values),
    V.rng())
ew.to_csv(V.CTRL / "a9_control_false_ew.csv", index=False)
cf = {"england_wales": enumerate_country(
    "england_wales", ew, "y_syn", {"only_depriv_injected": ["depriv_injected"]})}
cf_v = verdict(cf)

# -------------------------------------------------------------- CONTROL-TRUE -
ct, ct_res = {}, {}
for c, (pv, _) in PRINTED.items():
    s = V.COUNTRIES[c]
    d = V.load(c)
    r0 = V.year_effects(d, s["y"], s["off"])
    xx = d[s["expo"]].values * V.EXPO_MULT
    d["y_syn"] = V.poisson_draw(d[s["off"]].values * r0 * np.exp(np.log(pv) * xx),
                                V.rng())
    d.to_csv(V.CTRL / f"a9_control_true_{c}.csv", index=False)
    ct_res[c] = enumerate_country(c, d, "y_syn")
ct_v = verdict(ct_res)


def brief(res):
    return {c: {"n_cells": r["n_cells"], "min": round(r["min"], 4),
                "argmin": list(r["argmin"]),
                "printed": round(PRINTED[c][0], 4) if c in PRINTED else None,
                "printed_cell": list(PRINTED[c][1]) if c in PRINTED else None}
            for c, r in res.items()}


V.write_part(AID, V.verdict_obj(
    AID, "C9", brief(real), THRESH, real_v, cf_v, ct_v,
    {"discovered_countries": COUNTRIES, "discovered_pipeline_rungs": PIPE_RUNGS,
     "discovered_windows": PIPE_WINDOWS, "discovered_declared_depriv": PIPE_DEP,
     "control_false": brief(cf),
     "control_false_argmin_in_injected_dimension":
         bool(cf["england_wales"]["argmin"][3] == "only_depriv_injected"),
     "control_true": brief(ct_res)}))
