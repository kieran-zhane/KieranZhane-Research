"""UK-17 envelope check, step 1: the FULL PRODUCT SPACE of specifications.

Uses the shared, validated tool _shared-tools/candidate_space.py. Levels are
read off the paper's own analysis code (03_attack.py, 9x_redteam_fixes.py,
common.py) by AST extractors; nothing is hand-listed. The statistic evaluated
on every admissible cell is the one the abstract carries: the twelve-month
point excess of DRO orders from 2024-04 against the pre-treatment-only
quasi-Poisson ITS counterfactual. The per cent excess is evaluated in a second
pass over the same fitted cells.

Admissibility inside the product is the REGISTERED retention rule of
attacks/ATTACK-REGISTER-V2.md A1 step 3, unchanged: residual dof >= p
(applied statically, exact because the series is complete), design condition
number below 1e12 and a finite positive forward projection (applied at fit
time; failures are counted and reported as skips).

Published bound under check (abstract, Section 5.4, register claim C2):
excess ranges 2,605 to 11,896 across eleven one-at-a-time perturbations.

Deterministic. Single process, no bootstrap (the point excess needs none).
Output: results/envelope/product_space.json and a printed report.
"""

import ast
import itertools
import json
import sys
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

BASE = Path(__file__).resolve().parents[2]
CODE = BASE / "code"
PROC = BASE / "data" / "processed"
OUTD = BASE / "results" / "envelope"
OUTD.mkdir(exist_ok=True)

SHARED = BASE.parent / "_shared-tools"
sys.path.insert(0, str(SHARED))
from candidate_space import (CandidateSpace, Cell, SkipCell, arg_default,  # noqa: E402
                             data_derived, dict_keys, for_loop_levels,
                             function_level, keyword_literals, module_literal)

warnings.filterwarnings("ignore")

PUBLISHED = {"min": 2605.4460920638157, "max": 11896.096188939293,
             "statement": ("published claim under check, since withdrawn from the "
                           "manuscript on this check's result; abstract as "
                           "published: 'Across eleven one-at-a-time perturbations "
                           "of the primary specification, nine counterfactual fit "
                           "windows and three trend orders, the excess ranges "
                           "from 2,605 to 11,896 orders.'")}

T0 = pd.Period("2015-01", "M")
FIT_END = pd.Period("2024-03", "M")
COV_A, COV_B = pd.Period("2020-03", "M"), pd.Period("2021-05", "M")
POST_A, POST_B = pd.Period("2024-04", "M"), pd.Period("2025-03", "M")

# ---------------------------------------------------------------- the space
space = CandidateSpace(paper="UK-17", claim="C2 twelve-month DRO excess envelope")
a03 = space.add_source(CODE / "03_attack.py", alias="a03")
a9x = space.add_source(CODE / "9x_redteam_fixes.py", alias="a9x")
com = space.add_source(CODE / "common.py", alias="common")

# fit-window start: the nine starts the code loops over, in 03 and in 9x
space.add_dimension(
    "D_fit_start",
    for_loop_levels(a03, target="w", why="fit-window sweep loops in 03"),
    module_literal(a9x, "WINDOWS").map(lambda t: t[0]),
    sort_key=str)

# trend order: ORDERS = [1, 2, 3] in 9x, plus the order=1 literal/default
space.add_dimension(
    "D_trend_order",
    module_literal(a9x, "ORDERS"),
    keyword_literals(a9x, "order"),
    arg_default(a9x, "fit_excess", "order"),
    sort_key=int)

# seasonality: month dummies on/off and harmonic count, as the code names them
space.add_dimension(
    "D_month_dummies",
    arg_default(a03, "fit_and_excess", "month_dummies"),
    keyword_literals(a03, "month_dummies"),
    sort_key=lambda v: not v)
space.add_dimension(
    "D_n_harm",
    arg_default(a03, "fit_and_excess", "n_harm"),
    keyword_literals(a03, "n_harm"),
    sort_key=lambda v: (v is not None, v))

# working-day term on/off
space.add_dimension(
    "D_workdays",
    arg_default(a03, "fit_and_excess", "use_workdays"),
    keyword_literals(a03, "use_workdays"),
    sort_key=lambda v: not v)

# announcement-month indicator: default ("announce_2024_03",) vs () at CHECK B
space.add_dimension(
    "D_announce",
    (arg_default(a03, "fit_and_excess", "extra_cols")
     + keyword_literals(a03, "extra_cols")).map(lambda v: "on" if v else "off"))

# COVID block dropped (default) or kept (drop_covid=False at 2(a))
space.add_dimension(
    "D_covid",
    (arg_default(a03, "fit_and_excess", "drop_covid")
     + keyword_literals(a03, "drop_covid")).map(
         lambda v: "drop" if v else "keep"))


# outcome series: the DRO series literals passed positionally to fit_and_excess
def _scan_dro_series():
    tree = ast.parse((CODE / "03_attack.py").read_text())
    got = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) \
                and node.func.id == "fit_and_excess":
            for a in node.args:
                if isinstance(a, ast.Constant) and isinstance(a.value, str) \
                        and a.value.startswith("DRO"):
                    got.add(a.value)
    return sorted(got)


space.add_dimension(
    "D_series",
    data_derived(_scan_dro_series,
                 function_level("its", a03, "fit_and_excess"),
                 "DRO outcome-series literals passed positionally to "
                 "fit_and_excess in 03_attack.py, read from its AST"))


# dated-step subsets: all subsets of the steps named in ALL_STEPS. The code
# itself realises sub-subsets at run time through the window filter
# `steps = {k: v for k, v in steps.items() if fit_start <= v <= fit_end}`
# and the constant-column drop, so the subset lattice is the code's own.
def _step_subsets():
    tree = ast.parse((CODE / "03_attack.py").read_text())
    keys = None
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id == "ALL_STEPS" \
                and isinstance(node.value, ast.Dict):
            keys = sorted(k.value for k in node.value.keys)
    subs = []
    for r in range(len(keys) + 1):
        subs.extend(itertools.combinations(keys, r))
    return subs


space.add_dimension(
    "D_steps",
    data_derived(_step_subsets,
                 dict_keys(a03, "ALL_STEPS") + dict_keys(a9x, "ALL_STEPS"),
                 "all subsets of the dated steps named in ALL_STEPS; the code "
                 "realises sub-subsets itself via the fit-window filter in "
                 "fit_and_excess/fit_excess"))


# ---------------------------------------------------------- admissibility
def _per(s):
    return pd.Period(s, "M")


def _step_date(nm):
    return _per(nm.replace("step_", "").replace("_", "-"))


def _n_fit(cell):
    start = _per(cell["D_fit_start"])
    n = (FIT_END - start).n + 1
    if cell["D_covid"] == "drop" and start <= COV_B:
        a = max(start, COV_A)
        if a <= COV_B:
            n -= (COV_B - a).n + 1
    return n


def _n_params(cell):
    seas = 11 if cell["D_month_dummies"] else (4 if cell["D_n_harm"] == 2 else 0)
    steps_in = sum(1 for s in cell["D_steps"]
                   if _step_date(s) > _per(cell["D_fit_start"]))
    return (1 + cell["D_trend_order"] + seas + int(cell["D_workdays"])
            + steps_in + (1 if cell["D_announce"] == "on" else 0))


space.exclude_when(
    "harmonics_under_month_dummies",
    lambda c: c["D_month_dummies"] and c["D_n_harm"] == 2,
    kind="undefined",
    reason="when month dummies are on, the harmonic count enters no formula "
           "(design uses dummies and ignores n_harm), so the pair duplicates "
           "the dummies cell and is not a distinct specification.")

space.exclude_when(
    "covid_block_disjoint_from_window",
    lambda c: c["D_covid"] == "keep" and _per(c["D_fit_start"]) > COV_B,
    kind="structural",
    reason="for fit windows starting after 2021-05 the COVID block is disjoint "
           "from the fit sample, so drop and keep define the identical "
           "specification; the keep level is retained only where it differs.")

space.exclude_when(
    "step_constant_on_window",
    lambda c: any(_step_date(s) <= _per(c["D_fit_start"]) for s in c["D_steps"]),
    kind="structural",
    reason="a step dated at or before the first fit month is identically one "
           "on the fit sample; the pipeline's own constant-column filter "
           "deletes it, so the cell duplicates the one whose subset omits it.")

space.exclude_when(
    "under_identified_dof",
    lambda c: _n_fit(c) - _n_params(c) < _n_params(c),
    kind="degenerate",
    reason="the fit sample leaves fewer residual degrees of freedom than "
           "parameters (n_F < 2p), the registered A1 retention rule; below it "
           "the dispersion estimate and the projection are under-identified "
           "and the register treats the cell as not a usable fit.")

# ------------------------------------------------- audit dismissals (judged)
space.dismiss("name:POST", "the twelve-month evaluation window 2024-04..2025-03 "
              "is the estimand of claim C2, fixed by the abstract, not a "
              "specification choice; window-length variation is claim C3.")
space.dismiss("name:FEE_ONLY", "the three-month fee-only window belongs to "
              "claim C4 (ceiling separation), a different estimand from the "
              "twelve-month excess under check.")
space.dismiss("name:LATE", "the 2025-04..2026-06 window feeds the G_f screening "
              "diagnostic; the register's A1 step 4 forbids computing or using "
              "G_f, and the manuscript withdraws it as a filter.")
space.dismiss("kw:n_boot", "bootstrap replication count moves only the interval; "
              "the statistic under check is the deterministic point excess, "
              "which no draw count can change.")
space.dismiss("kw:seed", "the seed moves only bootstrap draws, not the point "
              "excess evaluated here.")
space.dismiss("name:ORDER_NAME", "display labels for the trend orders already "
              "claimed by D_trend_order; a relabelling, not a further choice.")
space.dismiss("name:REFORMS", "institutional reform dates: the three "
              "pre-treatment steps built from them are claimed by D_steps via "
              "ALL_STEPS; the fee and ceiling entries are the treatment itself, "
              "outside the counterfactual specification.")
space.dismiss("name:COVID_BLOCK", "the block bounds are the code's single named "
              "level; whether the block is dropped is claimed by D_covid; no "
              "alternative bounds are named anywhere in the pipeline (L4).")
space.dismiss("name:WINDOWS", "the same nine fit starts already claimed by "
              "D_fit_start from the 03 loop and the 9x module literal.")
space.dismiss("name:windows", "the same nine fit starts already claimed by "
              "D_fit_start (this is the 03 module list the claimed loops "
              "iterate).")
space.dismiss("name:ORDERS", "already claimed by D_trend_order via "
              "module_literal; this key covers the loop over the same levels.")
space.dismiss("name:ALL_STEPS", "already claimed by D_steps via dict_keys "
              "anchors in both files.")
space.dismiss("name:STEPS", "02-style alias of the same three dated steps "
              "claimed by D_steps.")
space.dismiss("name:out", "output record container, not a specification.")
space.dismiss("name:SERIES", "the six-series Table 2 outcome map is Table-2 "
              "machinery; the DRO outcome under C2 is claimed by D_series.")
space.dismiss("name:verdict", "output record container assembled at the end of "
              "03, not a specification choice.")
space.dismiss("name:m1", "output record container in 9x M1, not a "
              "specification choice.")
space.dismiss("name:env", "output record container in 9x minors (bootstrap "
              "interval envelope bookkeeping), not a specification choice.")
space.dismiss("kw:freq", "pandas PeriodIndex frequency codes of the comparator "
              "loaders (NI monthly, Scotland quarterly); data granularity of "
              "other series, not a specification of the DRO ITS.")
space.dismiss("levels:cb179d1194", "the range(2,13) loop builds the eleven "
              "month-dummy columns inside design/design_poly; it is the "
              "internal parameterisation of the 'month' seasonality level "
              "already claimed by D_month_dummies, not a further dimension.")

with open(CODE / "03_attack.py") as fh:
    _t03 = fh.read()
with open(CODE / "9x_redteam_fixes.py") as fh:
    _t9x = fh.read()

# literal-list loops that are analyses of OTHER claims, dismissed by key line
_by_line = {
    "placebo years": ("03_attack.py", "for py in [2016, 2017, 2018, 2019, "
                                      "2022, 2023]:"),
    "post-window lengths": ("03_attack.py", 'for months, end in [(3, "2024-06")'),
    "bs annual print": ("03_attack.py", "for y in [2022, 2023, 2024, 2025]:"),
    "march history years": ("03_attack.py", "for y in range(2015, 2027):"),
    "calendar totals print": ("03_attack.py", "for y in range(2015, 2026):"),
    "step coef print": ("03_attack.py", 'for nm in ["step_fee_2024_04"'),
    "m1 series list": ("9x_redteam_fixes.py", 'for nm, col in [("DRO", "DRO_NSA")'),
}


def _line_of(txt, needle):
    for i, ln in enumerate(txt.splitlines(), 1):
        if needle in ln:
            return i
    return None


for why, (f, needle) in _by_line.items():
    ln = _line_of(_t03 if f.startswith("03") else _t9x, needle)
    if ln is not None:
        space.dismiss(f"{f}:{ln}",
                      f"{why}: a reporting loop or an analysis of a different "
                      f"registered claim, not a specification of the "
                      f"twelve-month DRO excess.")

space.build()
print(space.summary())
print()

# ------------------------------------------------------------ the statistic
ew = pd.read_csv(PROC / "monthly_ew.csv")
ew["period_m"] = pd.PeriodIndex(ew["period_m"], freq="M")
ew = ew.sort_values("period_m").reset_index(drop=True)
P = ew["period_m"]

t_arr = np.array([(q - T0).n for q in P], dtype=float)
month = P.dt.month.to_numpy()
MDUM = np.column_stack([(month == k).astype(float) for k in range(2, 13)])
HARM = np.column_stack(
    [f(2 * np.pi * h * month / 12) for h in (1, 2) for f in (np.sin, np.cos)])
LWD = np.log(ew["working_days"].to_numpy(dtype=float))
ANN = (P == pd.Period("2024-03", "M")).to_numpy(dtype=float)
STEP_COL = {s: (P >= _step_date(s)).to_numpy(dtype=float)
            for s in ("step_2021_06", "step_2023_02", "step_2023_10")}
Y = {c: ew[c].to_numpy(dtype=float) for c in ("DRO_NSA", "DRO_SA")}
POST = ((P >= POST_A) & (P <= POST_B)).to_numpy()
ACTUAL = {c: float(np.nansum(Y[c][POST])) for c in Y}
INWIN = {}
COVIDM = ((P >= COV_A) & (P <= COV_B)).to_numpy()

_cache = {}
_counters = {"fits": 0, "static_p_mismatch": 0}


def _fit_cell(cell):
    key = tuple(sorted((k, v) for k, v in cell.items()))
    if key in _cache:
        return _cache[key]
    start = _per(cell["D_fit_start"])
    if start not in INWIN:
        INWIN[start] = ((P >= start) & (P <= FIT_END)).to_numpy()
    m = INWIN[start].copy()
    if cell["D_covid"] == "drop":
        m &= ~COVIDM
    y = Y[cell["D_series"]]
    m &= np.isfinite(y)

    cols = [np.ones(len(ew))]
    for k in range(1, cell["D_trend_order"] + 1):
        cols.append(t_arr ** k)
    if cell["D_month_dummies"]:
        cols.extend(MDUM.T)
    elif cell["D_n_harm"] == 2:
        cols.extend(HARM.T)
    if cell["D_workdays"]:
        cols.append(LWD)
    for s in cell["D_steps"]:
        if _step_date(s) > start:
            cols.append(STEP_COL[s])
    if cell["D_announce"] == "on":
        cols.append(ANN)
    X = np.column_stack(cols)
    Xf, yf = X[m], y[m]
    if Xf.shape[1] != _n_params(cell):
        _counters["static_p_mismatch"] += 1
    cond = float(np.linalg.cond(Xf))
    if not np.isfinite(cond) or cond >= 1e12:
        out = ("skip", "registered rule: design condition number >= 1e12")
        _cache[key] = out
        return out
    try:
        res = sm.GLM(yf, Xf, family=sm.families.Poisson()).fit()
        _counters["fits"] += 1
        with np.errstate(over="ignore", invalid="ignore"):
            cf = float(np.exp(X[POST] @ res.params).sum())
    except Exception as exc:                                    # noqa: BLE001
        out = ("skip", f"GLM fit failed: {type(exc).__name__}")
        _cache[key] = out
        return out
    if not np.isfinite(cf) or cf <= 0:
        out = ("skip", "registered rule: forward projection nonfinite or "
                       "nonpositive")
        _cache[key] = out
        return out
    actual = ACTUAL[cell["D_series"]]
    out = ("ok", (actual - cf, 100.0 * (actual / cf - 1.0)))
    _cache[key] = out
    return out


def stat_excess(cell):
    tag, v = _fit_cell(cell)
    if tag == "skip":
        raise SkipCell(v)
    return v[0]


def stat_pct(cell):
    tag, v = _fit_cell(cell)
    if tag == "skip":
        raise SkipCell(v)
    return v[1]


# ------------------------------------------------ machinery cross-checks
BASECELL = Cell({"D_fit_start": "2015-01", "D_trend_order": 1,
                 "D_month_dummies": True, "D_n_harm": None, "D_workdays": True,
                 "D_announce": "on", "D_covid": "drop", "D_series": "DRO_NSA",
                 "D_steps": ("step_2021_06", "step_2023_02", "step_2023_10")})
rt = json.load(open(BASE / "results" / "redteam_fixes.json"))
G = rt["m3_two_dimensional_sweep"]["grid"]
checks = {
    "primary 2015-01|linear": (BASECELL, 9090.907034103577),
    "2022-01|linear": (Cell({**BASECELL.as_dict(), "D_fit_start": "2022-01",
                             "D_month_dummies": False, "D_n_harm": 2}),
                       G["2022-01|linear"]["excess"]),
    "2015-01|quadratic": (Cell({**BASECELL.as_dict(), "D_trend_order": 2}),
                          G["2015-01|quadratic"]["excess"]),
    "2015-01|cubic": (Cell({**BASECELL.as_dict(), "D_trend_order": 3}),
                      G["2015-01|cubic"]["excess"]),
}
print("machinery cross-checks against the paper's own recorded cells:")
for lab, (cell, want) in checks.items():
    got = stat_excess(cell)
    ok = abs(got - want) < 0.05
    print(f"  {lab:24s} got {got:12,.3f}  recorded {want:12,.3f}  match {ok}")
    if not ok:
        raise SystemExit(f"machinery mismatch on {lab}: {got} vs {want}")

# the paper's published minimum cell, computed OUTSIDE the admissible space
pub_min_cell = Cell({**BASECELL.as_dict(), "D_fit_start": "2023-01",
                     "D_month_dummies": False, "D_n_harm": 2})
tag, v = _fit_cell(pub_min_cell)
print(f"  published-min cell 2023-01|linear (dof-inadmissible here): "
      f"{tag} {v if tag != 'ok' else f'{v[0]:,.3f}'}")
pm_static = {"n_fit": _n_fit(pub_min_cell), "p": _n_params(pub_min_cell)}
print(f"    static n_F {pm_static['n_fit']}, p {pm_static['p']} "
      f"-> n_F < 2p, excluded by the registered rule")
print()

# ------------------------------------------------------------- evaluation
t0 = time.time()
res_ex = space.extremes(stat_excess, min_coverage=0.5)
res_pc = space.extremes(stat_pct, min_coverage=0.5)
elapsed = time.time() - t0
print(res_ex.report(title="UK-17 C2: twelve-month DRO excess over the FULL "
                          "product space", direction="min",
                    base_cell=BASECELL))
print()
print(f"per cent excess extremes over the same cells: "
      f"min {res_pc.min_value:.2f}% at {res_pc.min_cell.label()}")
print(f"                                              "
      f"max {res_pc.max_value:.2f}% at {res_pc.max_cell.label()}")
print(f"[{_counters['fits']} GLM fits, {elapsed:.0f}s, "
      f"static-p mismatches {_counters['static_p_mismatch']}]")

# ------------------------------------------------------ published comparison
vals = np.array(sorted(res_ex.values.values()))
n_below = int((vals < PUBLISHED["min"]).sum())
n_above = int((vals > PUBLISHED["max"]).sum())
n_neg = int((vals <= 0).sum())
cmp = {
    "published": PUBLISHED,
    "true_min": res_ex.min_value, "true_min_cell": res_ex.min_cell.label(),
    "true_max": res_ex.max_value, "true_max_cell": res_ex.max_cell.label(),
    "true_min_below_published_min": bool(res_ex.min_value < PUBLISHED["min"]),
    "true_max_above_published_max": bool(res_ex.max_value > PUBLISHED["max"]),
    "n_cells_below_published_min": n_below,
    "n_cells_above_published_max": n_above,
    "n_cells_nonpositive": n_neg,
    "share_outside_published_range": float((n_below + n_above) / len(vals)),
    "quantiles": {q: float(np.quantile(vals, q))
                  for q in (0.0, 0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99, 1.0)},
}
print()
print("comparison with the published envelope [2,605, 11,896]:")
print(f"  true range over the admissible product: "
      f"[{res_ex.min_value:,.0f}, {res_ex.max_value:,.0f}]")
print(f"  cells below the published minimum: {n_below}  "
      f"above the published maximum: {n_above}  "
      f"(of {len(vals)}; {cmp['share_outside_published_range']:.1%} outside)")
print(f"  cells at or below zero: {n_neg}")

srt = sorted(res_ex.values.items(), key=lambda kv: kv[1])
bottom = [{"cell": c.label(), "excess": v} for c, v in srt[:25]]
top = [{"cell": c.label(), "excess": v} for c, v in srt[-25:]]

# ------------------------------------------- convergence of the winning cells
def _diagnose(cell):
    start = _per(cell["D_fit_start"])
    m = ((P >= start) & (P <= FIT_END)).to_numpy().copy()
    if cell["D_covid"] == "drop":
        m &= ~COVIDM
    y = Y[cell["D_series"]]
    m &= np.isfinite(y)
    cols = [np.ones(len(ew))]
    for k in range(1, cell["D_trend_order"] + 1):
        cols.append(t_arr ** k)
    if cell["D_month_dummies"]:
        cols.extend(MDUM.T)
    elif cell["D_n_harm"] == 2:
        cols.extend(HARM.T)
    if cell["D_workdays"]:
        cols.append(LWD)
    for s in cell["D_steps"]:
        if _step_date(s) > start:
            cols.append(STEP_COL[s])
    if cell["D_announce"] == "on":
        cols.append(ANN)
    X = np.column_stack(cols)
    res = sm.GLM(y[m], X[m], family=sm.families.Poisson()).fit()
    cf = float(np.exp(X[POST] @ res.params).sum())
    return {"cell": cell.label(), "n_fit": int(m.sum()), "p": X.shape[1],
            "resid_dof": int(m.sum() - X.shape[1]),
            "cond": float(np.linalg.cond(X[m])), "converged": bool(res.converged),
            "counterfactual": cf, "actual": ACTUAL[cell["D_series"]],
            "excess": ACTUAL[cell["D_series"]] - cf,
            "cf_over_actual": cf / ACTUAL[cell["D_series"]]}


diag = {"min_cell": _diagnose(res_ex.min_cell),
        "max_cell": _diagnose(res_ex.max_cell)}
print("\nwinning-cell diagnostics:")
for k, d in diag.items():
    print(f"  {k}: n {d['n_fit']} p {d['p']} dof {d['resid_dof']} "
          f"cond {d['cond']:.3g} converged {d['converged']} "
          f"cf {d['counterfactual']:,.0f} = {d['cf_over_actual']:.2f}x actual")

# ---------------------------------------- clearly-labelled SUB-SPACE cuts
# These are conditionings of the product, reported beside the whole-space
# extremes and never in place of them.
STEPMASK = {"step_2021_06": 1, "step_2023_02": 2, "step_2023_10": 4}
LONG = {"2015-01", "2016-01", "2017-01", "2018-01", "2019-01"}


def _cut(name, pred):
    sub = {c: v for c, v in res_ex.values.items() if pred(c)}
    if not sub:
        return {"cut": name, "n": 0}
    lo = min(sub, key=lambda c: sub[c])
    hi = max(sub, key=lambda c: sub[c])
    return {"cut": name, "n": len(sub),
            "min": sub[lo], "min_cell": lo.label(),
            "max": sub[hi], "max_cell": hi.label(),
            "n_nonpositive": int(sum(1 for v in sub.values() if v <= 0)),
            "n_below_published_min": int(sum(1 for v in sub.values()
                                             if v < PUBLISHED["min"])),
            "n_above_published_max": int(sum(1 for v in sub.values()
                                             if v > PUBLISHED["max"]))}


def _guard(c):
    # the 9x divergence guard: cf inside (0, 20x actual)
    v = res_ex.values[c]
    act = ACTUAL[c["D_series"]]
    return 0 < act - v < 20 * act


cuts = [
    _cut("linear trend only", lambda c: c["D_trend_order"] == 1),
    _cut("long windows only (start <= 2019-01)",
         lambda c: c["D_fit_start"] in LONG),
    _cut("long windows AND linear",
         lambda c: c["D_fit_start"] in LONG and c["D_trend_order"] == 1),
    _cut("NSA series only", lambda c: c["D_series"] == "DRO_NSA"),
    _cut("9x divergence guard cf < 20x actual", _guard),
    _cut("long windows, any other dimension free",
         lambda c: c["D_fit_start"] in LONG),
]
print("\nsub-space cuts (labelled; none is the whole-space envelope):")
for cc in cuts:
    if cc["n"]:
        print(f"  {cc['cut']:42s} n {cc['n']:5d}  "
              f"[{cc['min']:14,.0f}, {cc['max']:12,.0f}]  "
              f"nonpos {cc['n_nonpositive']:4d}  "
              f"outside published {cc['n_below_published_min'] + cc['n_above_published_max']:4d}")

# ------------------------------------------------ compact per-cell dump
ORDER9 = ["D_fit_start", "D_trend_order", "D_month_dummies", "D_n_harm",
          "D_workdays", "D_announce", "D_covid", "D_series", "D_steps"]
rows = []
for c, v in srt:
    d = c.as_dict()
    rows.append([d["D_fit_start"], d["D_trend_order"],
                 int(d["D_month_dummies"]), 0 if d["D_n_harm"] is None else 2,
                 int(d["D_workdays"]), 1 if d["D_announce"] == "on" else 0,
                 1 if d["D_covid"] == "drop" else 0, d["D_series"],
                 sum(STEPMASK[s] for s in d["D_steps"]),
                 round(v, 3), round(_cache[tuple(sorted(d.items()))][1][1], 4)])

out = {"tool": "candidate_space.py v1.0 (shared, validated)",
       "space": space.to_json(),
       "extremes_excess": res_ex.to_json(base_cell=BASECELL),
       "extremes_pct": {"min": {"value": res_pc.min_value,
                                "cell": res_pc.min_cell.label()},
                        "max": {"value": res_pc.max_value,
                                "cell": res_pc.max_cell.label()}},
       "published_comparison": cmp,
       "published_min_cell_status": {
           "cell": pub_min_cell.label(), **pm_static,
           "excluded_by": "under_identified_dof (registered A1 rule)"},
       "bottom_25_cells": bottom, "top_25_cells": top,
       "winning_cell_diagnostics": diag,
       "subspace_cuts_labelled": cuts,
       "per_cell_values": {"columns": ["fit_start", "trend_order",
                                       "month_dummies", "n_harm", "workdays",
                                       "announce", "covid_drop", "series",
                                       "steps_bitmask(1=2021_06,2=2023_02,"
                                       "4=2023_10)", "excess", "pct"],
                           "rows": rows},
       "n_glm_fits": _counters["fits"],
       "static_p_mismatches": _counters["static_p_mismatch"],
       "seconds": round(elapsed, 1)}
(OUTD / "product_space.json").write_text(json.dumps(out, indent=2, default=str))
print(f"\nwritten: {OUTD / 'product_space.json'}")
