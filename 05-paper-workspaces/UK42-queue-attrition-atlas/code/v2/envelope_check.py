"""UK-42 envelope check: the cross-design attrition ratio over its product space.

The paper published a "least favourable defensible cut" of 1.66 times for the
stage-matched United States over Ireland attrition ratio, read off a star: the
footprint was varied holding technology fixed, then technology was varied
holding the footprint fixed, and the largest of those single-dimension sweeps
was published as the cut that most preserves the gap. A star reaches the arms
and never the corners.

This derives the product space from the pipeline's own code with the shared
enumerator and evaluates the ratio over every admissible cell. Dimensions are
read off 01_us_panel.py and 02_ie_panel.py; the enumerator refuses a
hand-written list, and it refused the footprint loop outright because that
loop's tuple elements are runtime frames rather than literals.

BEFORE the enumeration, the published base cell is reproduced through this
file's own statistic function and checked against results/us_panel.json and
results/ie_panel.json component by component.

Deterministic, stdlib plus numpy and pandas, no network. SEED=0.
"""
from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WS.parent / "_shared-tools"))
sys.path.insert(0, str(WS / "code"))

from candidate_space import (CandidateSpace, SkipCell, comparison_literals,  # noqa: E402
                             data_derived, for_loop_levels, module_literal)
from g2_common import aj_cif  # noqa: E402

SEED = 0
np.random.seed(SEED)

US_SRC = WS / "code" / "01_us_panel.py"
IE_SRC = WS / "code" / "02_ie_panel.py"
PANEL = WS / "data" / "processed" / "us_events.parquet"
IE_CSV = WS / "data" / "processed" / "ie_ecp22_status.csv"
RES = WS / "results"

# ---------------------------------------------------------------------------
# code-derived helpers: constants and positional literals the pipeline carries
# ---------------------------------------------------------------------------
def module_call_arg(src_path: Path, name: str):
    """The literal argument of a module-level `NAME = f("literal")` assignment."""
    for node in ast.walk(ast.parse(src_path.read_text())):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id == name \
                and isinstance(node.value, ast.Call) and node.value.args:
            a = node.value.args[0]
            if isinstance(a, ast.Constant):
                return a.value
    raise KeyError(name)


def _footprint_labels(src_path: Path):
    """The labels of the panel builder's footprint loop, from its source."""
    labs = []
    for node in ast.walk(ast.parse(src_path.read_text())):
        if not isinstance(node, ast.For) or not isinstance(node.iter, ast.List):
            continue
        for el in node.iter.elts:
            if isinstance(el, ast.Tuple) and el.elts and \
                    isinstance(el.elts[0], ast.Constant) and \
                    isinstance(el.elts[0].value, str):
                labs.append(el.elts[0].value)
    return labs



def positional_literals(src_path: Path, funcs, index: int):
    """Every distinct string literal passed at position `index` to any of
    `funcs` in `src_path`, in first-appearance order.

    candidate_space carries extractors for keyword arguments, loop iterables,
    module literals and equality switches, but not for a positional argument.
    The two switches this pipeline realises that way -- the start-date column
    and the denominator base -- are read here from the same abstract syntax
    tree, never from a list typed into this file.
    """
    tree = ast.parse(src_path.read_text())
    out = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        fn = node.func
        nm = fn.id if isinstance(fn, ast.Name) else (
            fn.attr if isinstance(fn, ast.Attribute) else "")
        if nm not in funcs or len(node.args) <= index:
            continue
        a = node.args[index]
        if isinstance(a, ast.Constant) and isinstance(a.value, str) \
                and a.value not in out:
            out.append(a.value)
    return out


# ---------------------------------------------------------------------------
# the data, and the pipeline's own event construction
# ---------------------------------------------------------------------------
# The administrative censoring date 01_us_panel.py fixes, read from that file
# rather than restated, so this script cannot drift away from the pipeline.
CUTOFF = pd.Timestamp(module_call_arg(US_SRC, "CUTOFF"))

panel = pd.read_parquet(PANEL)
for c in ["q_date", "wd_date", "on_date", "ia_date"]:
    panel[c] = pd.to_datetime(panel[c], errors="coerce")
COH = panel[(panel["q_year"] >= 2000) & (panel["q_year"] <= 2020)].copy()
assert len(COH) == 22279, f"cohort n={len(COH)} is not the registered 22,279"
print(f"cohort gate: US 2000-2020 Generation cohort n={len(COH)}, as registered")

IE = pd.read_csv(IE_CSV)
US_JSON = json.load(open(RES / "us_panel.json"))
IE_JSON = json.load(open(RES / "ie_panel.json"))


def build_events(sub: pd.DataFrame, start_col: str):
    """Verbatim restatement of 01_us_panel.py's build_events, vectorised.

    event 1 = withdrawal with a recorded date, 2 = commercial operation with a
    recorded date, 0 = censored at the administrative cutoff.
    """
    s = sub[sub[start_col].notna()]
    q = s[start_col].values.astype("datetime64[D]")
    wdt = s["wd_date"].values.astype("datetime64[D]")
    ont = s["on_date"].values.astype("datetime64[D]")
    st = s["q_status"].values
    cut = np.datetime64(CUTOFF.date())
    t = (cut - q).astype("timedelta64[D]").astype(float) / 365.25
    ev = np.zeros(len(s), int)
    a_wd = (wdt - q).astype("timedelta64[D]").astype(float) / 365.25
    a_on = (ont - q).astype("timedelta64[D]").astype(float) / 365.25
    m1 = (st == "withdrawn") & ~np.isnat(wdt) & (a_wd >= 0)
    t[m1], ev[m1] = a_wd[m1], 1
    m2 = ~m1 & (st == "operational") & ~np.isnat(ont) & (a_on >= 0)
    t[m2], ev[m2] = a_on[m2], 2
    return t, ev, s["mw"].values.astype(float)


_SUBSETS: dict = {}


def subset(footprint: str, stage: str, tech: str):
    key = (footprint, stage, tech)
    if key in _SUBSETS:
        return _SUBSETS[key]
    m = pd.Series(True, index=COH.index)
    if footprint != "all_regions":
        m &= COH["region"].isin(ISO_COMPLETE)
    if tech != "pooled":
        m &= COH["type_clean"].eq(tech)
    sub = COH[m]
    _SUBSETS[key] = build_events(sub, stage)
    return _SUBSETS[key]


_US: dict = {}


def us_rate(footprint: str, stage: str, tech: str, h: float, basis: str):
    key = (footprint, stage, tech, h, basis)
    if key in _US:
        return _US[key]
    t, ev, mw = subset(footprint, stage, tech)
    if len(t) < 30:
        _US[key] = None
        return None
    if basis == "count":
        a, _c, _n = aj_cif(t, ev, h)          # the pipeline's own estimator
        val = a
    else:
        tot = float(np.nansum(mw))
        val = (round(float(np.nansum(mw[(ev == 1) & (t <= h)]) / tot), 4)
               if tot else None)
    _US[key] = val
    return val


def ie_rate(exit_set_name: str, basis: str):
    ex = IE_EXITS[exit_set_name]
    sel = IE["status"].isin(ex)
    n = len(IE)
    if basis == "count":
        return round(float(sel.sum()) / n, 4)
    tot = float(IE["mec_mw"].sum())
    return round(float(IE.loc[sel, "mec_mw"].sum()) / tot, 4)


# ---------------------------------------------------------------------------
# the space, derived from the pipeline's source
# ---------------------------------------------------------------------------
space = CandidateSpace(
    paper="UK-42",
    claim="cross-design attrition ratio, United States over Ireland")
us = space.add_source(US_SRC, alias="us_panel")
ie = space.add_source(IE_SRC, alias="ie_panel")

ISO_COMPLETE = list(module_literal(us, "ISO_COMPLETE").levels)
IE_EXITS = {"STRICT_EXIT": set(module_literal(ie, "STRICT_EXIT").levels),
            "LOOSE_EXIT": set(module_literal(ie, "LOOSE_EXIT").levels)}

# Horizon: the constant the panel builder reads every cumulative incidence off.
space.add_dimension("D_horizon", module_literal(us, "HORIZONS"))

# Footprint: the panel builder loops
#     for lab, sub in [("all_regions", coh), ("iso_complete", coh[...])]
# and the enumerator refuses that loop, because the second element of each
# tuple is a runtime frame rather than a literal. The levels are therefore
# taken from the loop's own labels, recovered from the source by the same
# positional scan, and anchored on the ISO_COMPLETE constant that defines the
# restricted footprint.
space.add_dimension("D_footprint", data_derived(
    lambda: sorted(set(_footprint_labels(US_SRC))),
    module_literal(us, "ISO_COMPLETE"),
    note="the two footprint labels 01_us_panel.py's own cif_table loop assigns, "
         "recovered from that loop's tuple literals; the enumerator refuses the "
         "loop itself because its second tuple element is a runtime frame"))

# Commitment stage: the start-date column passed to build_events and cif_table.
space.add_dimension("D_stage", data_derived(
    lambda: positional_literals(US_SRC, {"cif_table"}, 1),
    for_loop_levels(us, target="c"),
    note="the start-date columns 01_us_panel.py passes positionally to "
         "cif_table, read from that file's syntax tree; anchored on the loop "
         "that parses the date-column vocabulary"))

# Denominator basis: the argument status_shares switches on.
space.add_dimension("D_basis", data_derived(
    lambda: positional_literals(US_SRC, {"status_shares"}, 1),
    comparison_literals(us, "base"),
    note="the denominator bases 01_us_panel.py passes positionally to "
         "status_shares, read from that file's syntax tree; anchored on the "
         "`base == \"cap\"` switch inside it, which carries only one arm"))

# Technology: the five types the committed-cohort loop names, plus the pooled
# level the same loop's un-subsetted caller uses.
space.add_dimension("D_tech", data_derived(
    lambda: ["pooled"] + [t for t in for_loop_levels(us, target="tech").levels],
    for_loop_levels(us, target="tech"),
    note="the technology levels 01_us_panel.py's committed-cohort loop names, "
         "plus the pooled level its all-technology callers use"))

# Irish exit definition: the two exit vocabularies 02_ie_panel.py defines.
space.add_dimension("D_ie_exit", data_derived(
    lambda: sorted(IE_EXITS),
    module_literal(ie, "STRICT_EXIT"),
    note="the two exit vocabularies 02_ie_panel.py defines as module-level set "
         "literals, named by the symbols the pipeline branches on; the "
         "enumerator cannot resolve the union of two sets as one level set"))


# Every other varying construct the audit found, each claimed by a dimension or
# dismissed here with a reason. A construct that varies is not automatically a
# specification choice.
for key, why in [
    ("name:keep", "the column list persisted to the parquet panel; it fixes "
                  "which fields exist downstream and is not a choice about the "
                  "estimand"),
    ("levels:1e977d34b1", "the four date columns coerced to datetime at load, a "
                          "parsing step; the two of them that are start columns "
                          "are claimed by D_stage"),
    ("name:out", "the results dictionary each panel builder assembles; its keys "
                 "are output field names, and naming an output is not a "
                 "specification of the estimand"),
    ("name:LOOSE_EXIT", "the second of the two Irish exit vocabularies; "
                        "D_ie_exit already carries both levels and is anchored "
                        "on STRICT_EXIT because the enumerator cannot resolve "
                        "two set literals into one level set"),
    ("name:STATUS_VOCAB", "the Irish status vocabulary used to validate the "
                          "parsed status column; it is a parser guard, not an "
                          "exit definition, and the two exit definitions are "
                          "claimed by D_ie_exit"),
    ("name:CONNECTED", "the Irish connection status, the competing outcome "
                       "rather than the attrition outcome this ratio measures"),
    ("name:STOP", "a stopword list for the Irish name matcher, upstream of "
                  "every rate reported here"),
    ("name:cols", "column x-positions recovered from the Irish PDF headers by "
                  "the word-position parser, fixed by the delivered documents"),
    ("kw:key", "the sort key argument of a sorted() call"),
    ("kw:sheet_name", "the workbook sheet the LBNL file is read from, fixed by "
                      "the delivered file"),
    ("kw:errors", "a pandas coercion flag"),
    ("kw:min_count", "a pandas sum flag that keeps an all-null row null"),
    ("kw:normalize", "a value_counts flag that returns shares rather than "
                     "counts for a descriptive mix table"),
    ("kw:axis", "the axis argument of a pandas reduction"),
    ("kw:indent", "a json serialisation width"),
    ("kw:default", "a json serialisation fallback"),
    ("kw:parents", "a directory-creation flag on mkdir"),
    ("kw:exist_ok", "a second directory-creation flag on mkdir"),
    ("kw:skiprows", "the header offset of the delivered workbook"),
    ("cmp:base", "the denominator-basis switch, claimed by D_basis"),
    ("cmp:c", "a column-name test inside the persistence loop"),
]:
    space.dismiss(key, why)

space.build()
print(space.summary())


# ---------------------------------------------------------------------------
# the statistic
# ---------------------------------------------------------------------------
def statistic(cell) -> float:
    """The cross-design attrition ratio at one cut: US rate over Irish rate.

    Both legs are rounded exactly as the pipeline rounds them, so the base cell
    reproduces results/us_panel.json and results/ie_panel.json component by
    component rather than approximately.
    """
    u = us_rate(cell["D_footprint"], cell["D_stage"], cell["D_tech"],
                cell["D_horizon"], cell["D_basis"])
    if u is None:
        raise SkipCell("fewer than 30 cohort rows carry this start date on "
                       "this footprint and technology")
    i = ie_rate(cell["D_ie_exit"], cell["D_basis"])
    if not i:
        raise SkipCell("the Irish cell has no exits under this definition")
    return u / i


# ---------------------------------------------------------------------------
# base-cell reproduction, before any enumeration is trusted
# ---------------------------------------------------------------------------
BASE = {"D_horizon": 3.1, "D_footprint": "iso_complete", "D_stage": "ia_date",
        "D_basis": "count", "D_tech": "pooled", "D_ie_exit": "LOOSE_EXIT"}

pub_us = US_JSON["C_committed_cif_from_ia"]["iso_complete"]["3.1"]["A_wd_aj"]
pub_ie = IE_JSON["tso_leg"]["attrition_loose_share"][0]
mine_us = us_rate("iso_complete", "ia_date", "pooled", 3.1, "count")
mine_ie = ie_rate("LOOSE_EXIT", "count")
mine = mine_us / mine_ie
pub = pub_us / pub_ie
print("\nBASE-CELL REPRODUCTION")
print(f"  US leg   pipeline {pub_us!r}   this file {mine_us!r}")
print(f"  IE leg   pipeline {pub_ie!r}   this file {mine_ie!r}")
print(f"  ratio    pipeline {pub!r}   this file {mine!r}   "
      f"delta {abs(mine - pub):.3e}")
assert mine_us == pub_us, "US leg does not reproduce the pipeline"
assert mine_ie == pub_ie, "IE leg does not reproduce the pipeline"
assert abs(mine - pub) < 1e-9, "base cell does not reproduce to 6 decimals"
print("  base cell reproduces the published cut to machine precision "
      f"(published rounding {round(pub, 3)})")

# Guard against a dimension that is silently inert. Every dimension must move
# the statistic somewhere in the space, or it is padding the cell count.
res = space.extremes(statistic)
by_dim = {}
for d in [x.name for x in space.dimensions]:
    seen = {}
    for c, v in res.values.items():
        seen.setdefault(tuple((k, vv) for k, vv in c.items() if k != d), set()).add(v)
    by_dim[d] = max((len(s) for s in seen.values()), default=1)
print("\nlive-dimension guard, distinct values reachable by moving one dimension:")
for d, n in by_dim.items():
    print(f"  {d}: {n}")
    assert n > 1, f"dimension {d} never moves the statistic; it is inert"

print()
print(res.report(base_cell=BASE))

out = {
    "paper": "UK-42",
    "claim": "cross-design attrition ratio, US over Ireland",
    "cohort_n": int(len(COH)),
    "base_cell": BASE,
    "base_cell_us_leg": mine_us,
    "base_cell_ie_leg": mine_ie,
    "base_cell_value": mine,
    "published_least_favourable_cut": 1.663,
    "counts": space.counts(),
    "extremes": res.to_json(base_cell=BASE),
    "report": res.report(base_cell=BASE),
    "limitations": space.limitations(),
}
(WS / "code" / "v2" / "_envelope.json").write_text(json.dumps(out, indent=1,
                                                             default=str))
print("\nwrote code/v2/_envelope.json")
