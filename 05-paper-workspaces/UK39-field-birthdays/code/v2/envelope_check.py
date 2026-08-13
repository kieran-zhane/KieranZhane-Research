"""UK-39 envelope check: the manufactured shift and its witness gap over the
product space this pipeline's own code defines.

THE DEFECT. A1 (code/v2/a01.py) computes the paper's headline in exactly three
cells: one per register, each at the documented event month, each on a 36-month
half-window, each on the one measure a01 happens to read off the prep object.
Those three numbers, +71.21, +97.86 and +99.34 percentage points, and the gaps
G = |D1_field| - |D1_witness| of 69.32, 96.35 and 98.01, are published as the
paper's central magnitudes. Three cells are not a space. Nothing in the paper
varies the window, nothing varies the split rule, and nothing varies the
measure, so nothing in the paper can say what the shift or the gap does at any
corner of the product those choices form.

WHAT THIS DOES. It derives the dimensions from the pipeline's own source with
_shared-tools/candidate_space.py, forms the product, and evaluates BOTH
statistics over every admissible cell, printing the winning cell beside each
extreme. Levels are read off the code; the enumerator refuses a hand-written
list, and it refused three of the first four shapes this file was written in.

Deterministic, stdlib plus numpy, no network. Reads only the v2 prep objects
already in results/. Run from anywhere.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]                       # the UK39 workspace root
sys.path.insert(0, str(WS.parent / "_shared-tools"))
sys.path.insert(0, str(HERE))

import lib  # noqa: E402
from candidate_space import (CandidateSpace, SkipCell, arg_default,  # noqa: E402
                             data_derived, dict_keys, function_level)

RES = WS / "results"

# --------------------------------------------------------------------------
# The three panels, exactly as a01.py builds them. The demonstration field and
# the witness of each register are fixed in attacks/ATTACK-REGISTER-V2.md and
# no substitution is permitted, so they are part of the statistic, not of the
# space. What the space varies is everything a01 held still.
# --------------------------------------------------------------------------
epc = json.loads((RES / "v2_prep_epc.json").read_text())
nl = json.loads((RES / "v2_prep_nl.json").read_text())
dpe = json.loads((RES / "v2_prep_dpe.json").read_text())

_etot = epc["certificates_by_month"]
_ntot = nl["certificates_by_month"]
_DS = list(dpe["spans"])
_fr_months = sorted({m for ds in _DS for m in dpe["totals_by_month"][ds]})
_fr_tot = {m: sum(dpe["totals_by_month"][ds].get(m, 0) for ds in _DS)
           for m in _fr_months}
_fr_months = [m for m in _fr_months if _fr_tot[m]]


def _fr_pop(field):
    return {m: sum(dpe["populated_by_month"][ds].get(field, {}).get(m, 0)
                   for ds in _DS) for m in _fr_months}


_fr_new, _fr_old = _fr_pop("surface_habitable_logement"), _fr_pop("surface_thermique_lot")

PANELS = {
    "certificate": {
        "months": epc["months"],
        "event": "2014-12",
        # the two measures of the same demonstration field prep_epc.py emits
        "field": {
            "mains_gas_flag_Y_by_month":
                {m: epc["mains_gas_flag_Y_by_month"][m] / _etot[m] for m in epc["months"]},
            "populated_by_month":
                {m: epc["populated_by_month"]["mains_gas_flag"][m] / _etot[m]
                 for m in epc["months"]},
        },
        "witness": {m: epc["witness_mainheat_by_month"][m] / _etot[m] for m in epc["months"]},
    },
    "french": {
        "months": _fr_months,
        "event": "2021-07",
        "field": {"populated_by_month":
                  {m: _fr_new[m] / _fr_tot[m] for m in _fr_months}},
        "witness": {m: (_fr_new[m] + _fr_old[m]) / _fr_tot[m] for m in _fr_months},
    },
    "dutch": {
        "months": nl["months"],
        "event": "2021-01",
        "field": {"populated_by_month":
                  {m: nl["populated_by_month"]["Energiebehoefte"][m] / _ntot[m]
                   for m in nl["months"]}},
        "witness": {m: nl["populated_by_month"]["Energieklasse"][m] / _ntot[m]
                    for m in nl["months"]},
    },
}

# --------------------------------------------------------------------------
# The space
# --------------------------------------------------------------------------
space = CandidateSpace(
    paper="UK-39",
    claim="manufactured shift D1 and its artefact-witness gap G, in percentage points")
a01 = space.add_source(HERE / "a01.py", alias="a01")
a03 = space.add_source(HERE / "a03.py", alias="a03")
libs = space.add_source(HERE / "lib.py", alias="lib")
pep = space.add_source(HERE / "prep_epc.py", alias="prep_epc")

# D_register: the three registers A1's EVENTS map names, with their documented
# event months. Read off the dict, not off the panels the script then builds.
space.add_dimension("D_register", dict_keys(a01, "EVENTS"))

# D_measure: the two populated-series conventions prep_epc.py emits for the
# demonstration field -- the value-coded share (flag == 'Y') that a01 uses, and
# the populated share of the same column. Derived from the prep object's own
# output keys, then narrowed to the field series: the certificate count is the
# denominator and the mainheat series is the witness, neither of which is a
# measure of the demonstration field.
space.add_dimension("D_measure", dict_keys(pep, "out").select(
    lambda k: k.endswith("_by_month") and k not in (
        "certificates_by_month", "witness_mainheat_by_month"),
    why="the denominator series and the witness series are not measures of the "
        "demonstration field; what is left is the value-coded share a01 reads "
        "and the populated share of the same column"))

# D_split: where the pre/post segments are cut. a01 cuts at the documented
# month, which a03.parse_release_date derives from the release chronology;
# a03 also defines the three pre-registered population-history dating rules,
# and each of those names a month a user could cut at instead. Four levels,
# each anchored on the function that produces it.
space.add_dimension("D_split",
                    function_level("documented", a03, "parse_release_date"),
                    function_level("R-a", a03, "rule_a"),
                    function_level("R-b", a03, "rule_b"),
                    function_level("R-c", a03, "rule_c"))


def _half_levels():
    """Every half-window the data admits, from the pipeline's own floor.

    Floor: lib.supf's min_seg, the shortest segment this pipeline is willing to
    estimate a mean shift on. Ceiling: the longest realised side of any of the
    three registers' series about its documented event, beyond which no
    register's window can grow. Both ends are computed, neither is typed.
    """
    floor = int(arg_default(libs, "supf", "min_seg").levels[0])
    top = 0
    for p in PANELS.values():
        ev = p["event"]
        pre = sum(1 for m in p["months"] if m < ev)
        post = sum(1 for m in p["months"] if m >= ev)
        top = max(top, pre, post)
    return list(range(floor, top + 1))


space.add_dimension("D_half", data_derived(
    _half_levels, arg_default(libs, "d1", "half"),
    note="every half-window from lib.supf's own min_seg floor to the longest "
         "realised side of any register's series about its documented event, "
         "computed from the three prep objects; lib.d1 fixes 36 and the paper "
         "never moves it"))

space.exclude_when(
    "measure_not_emitted_for_this_register",
    lambda c: c["D_measure"] not in PANELS[c["D_register"]]["field"],
    kind="undefined",
    reason="only the certificate register carries a value-coded series for its "
           "demonstration field; the French and Dutch demonstration fields are "
           "measured by population alone, so the value-coded cell does not exist "
           "for them",
)

# Every other varying construct the audit found, claimed by no dimension and
# dismissed here with a reason. A construct that varies is not automatically a
# specification choice.
for key, why in [
    ("name:panels", "a01's wiring of the three registers to their series; the "
                    "registers are already D_register and the series are the "
                    "statistic's inputs, so this dict is not a second choice"),
    ("levels:5883681317", "the field names lib.report prints in its console "
                          "summary, a reporting detail of the results object"),
    ("levels:02b6deebe1", "the four synthetic registers a03's control generator "
                          "builds; controls are not specifications of the real "
                          "statistic"),
    ("levels:86c1b32610", "the five flat filler columns of that same synthetic "
                          "control panel"),
    ("levels:1d226b8db3", "the three synthetic born fields of that same control "
                          "panel"),
    ("cmp:kind", "the switch selecting a03's CONTROL-FALSE from its CONTROL-TRUE "
                 "construction; an admissibility control, not a cell of the space"),
    ("name:out", "prep_epc.py's output object as a whole; D_measure already "
                 "claims the two of its keys that are measures of the "
                 "demonstration field and the rest are provenance and totals"),
    ("kw:dtype", "pandas read_csv arguments fixing the reader to strings with no "
                 "NA coercion, which is what makes the populated-cell definition "
                 "exact rather than a choice about it"),
]:
    space.dismiss(key, why)

space.build()

# --------------------------------------------------------------------------
# The statistic
# --------------------------------------------------------------------------
_SPLIT_CACHE = {}


def split_month(register, measure, rule):
    """The month the cell cuts at, by the rule a03 defines."""
    k = (register, measure, rule)
    if k in _SPLIT_CACHE:
        return _SPLIT_CACHE[k]
    p = PANELS[register]
    if rule == "documented":
        out = p["event"]
    else:
        months = p["months"]
        s = np.array([p["field"][measure][m] for m in months])
        if rule == "R-a":
            i = next((j for j, v in enumerate(s) if v >= 0.01), None)
        elif rule == "R-b":
            d = np.abs(np.diff(s))
            i = int(np.argmax(d)) + 1 if len(d) else None
        else:
            i = lib.supf(s)[1]
        out = months[i] if i is not None else None
    _SPLIT_CACHE[k] = out
    return out


def _d1_pair(cell):
    p = PANELS[cell["D_register"]]
    ev = split_month(cell["D_register"], cell["D_measure"], cell["D_split"])
    if ev is None:
        raise SkipCell("the dating rule returns no month on this series")
    f = lib.d1(p["field"][cell["D_measure"]], ev, half=cell["D_half"])
    w = lib.d1(p["witness"], ev, half=cell["D_half"])
    if "error" in f or "error" in w:
        raise SkipCell("the window leaves an empty segment at this cut")
    return f, w


def stat_d1(cell) -> float:
    """The manufactured shift of the demonstration field, percentage points."""
    return _d1_pair(cell)[0]["d1_pp"]


def stat_gap(cell) -> float:
    """G = |D1_field| - |D1_witness|, percentage points, A1's own statistic."""
    f, w = _d1_pair(cell)
    return abs(f["d1_pp"]) - abs(w["d1_pp"])


def stat_witness(cell) -> float:
    """|D1_witness|, the witness movement A1's condition caps at 20 pp."""
    return abs(_d1_pair(cell)[1]["d1_pp"])


BASE = {"D_register": "certificate", "D_measure": "mains_gas_flag_Y_by_month",
        "D_split": "documented", "D_half": 36}

print(space.summary())

# --------------------------------------------------------------------------
# D_split is inert. Before acknowledging that, establish WHY, from the code
# rather than from plausibility. The enumerator cannot tell a dead branch from
# a degeneracy; this block does, and it aborts the run rather than let an
# unread level be quietened.
#
#   1. Every non-documented branch of split_month() is EXECUTED and returns a
#      month it computed off the series (it does not fall through to
#      p["event"]).
#   2. The month each branch computes is checked against a03's OWN rule_a,
#      rule_b and rule_c, called directly on the same series. Inline
#      re-implementation that had drifted from the pipeline would be caught
#      here, which is the failure mode that makes a dimension look dead.
#   3. Only then is the finding stated: all three data-driven dating rules
#      independently return the documented release month on every
#      (register, measure) series, so no cut the space admits differs from the
#      documented cut, and nothing downstream of the cut can move.
# --------------------------------------------------------------------------
import a03  # noqa: E402  (imported here: a03 runs its controls at import)

SPLIT_AUDIT = {}
_bad = []
for _reg, _p in PANELS.items():
    for _meas in _p["field"]:
        _months = _p["months"]
        _s = np.array([_p["field"][_meas][m] for m in _months])
        _a03 = {"R-a": a03.rule_a(_months, _s), "R-b": a03.rule_b(_months, _s),
                "R-c": a03.rule_c(_months, _s)}
        _a03 = {k: (_months[i] if i is not None else None)
                for k, i in _a03.items()}
        _mine = {r: split_month(_reg, _meas, r)
                 for r in ["documented", "R-a", "R-b", "R-c"]}
        SPLIT_AUDIT[f"{_reg}|{_meas}"] = {
            "documented": _p["event"], "envelope": _mine, "a03_own": _a03,
            "envelope_matches_a03": all(_mine[k] == _a03[k] for k in _a03),
            "all_rules_equal_documented":
                all(_mine[k] == _p["event"] for k in _mine)}
        if not SPLIT_AUDIT[f"{_reg}|{_meas}"]["envelope_matches_a03"]:
            _bad.append((_reg, _meas, _mine, _a03))
if _bad:
    raise SystemExit(
        "D_split branches disagree with a03's own dating rules; the dimension "
        f"cannot be acknowledged as degenerate: {_bad}")

print("\nD_SPLIT AUDIT (why the inert dimension is a finding, not a dead branch)")
for _k, _v in SPLIT_AUDIT.items():
    print(f"  {_k:40s} documented {_v['documented']}  "
          f"R-a {_v['envelope']['R-a']}  R-b {_v['envelope']['R-b']}  "
          f"R-c {_v['envelope']['R-c']}  "
          f"[matches a03: {_v['envelope_matches_a03']}]")
_ALL_AGREE = all(v["all_rules_equal_documented"] for v in SPLIT_AUDIT.values())
print(f"  all three data-driven rules return the documented month on every "
      f"series: {_ALL_AGREE}")

SPLIT_INERT_OK = {"D_split":
                  "GENUINE DEGENERACY, established at the branch not assumed: "
                  "each of rule_a (first month the share crosses one per cent), "
                  "rule_b (largest absolute month-on-month change) and rule_c "
                  "(lib.supf's sup-F break point) is executed on the cell's own "
                  "series and independently returns the documented release "
                  "month, on all four (register, measure) series; each computed "
                  "month is verified equal to a03's own rule_a/rule_b/rule_c "
                  "called directly. The cut is therefore the same month in every "
                  "level of the dimension, which is the paper's result, not a "
                  "dead branch"}

# --------------------------------------------------------------------------
# The base cell must reproduce the pipeline's own stored A1 result before any
# extreme is published.
# --------------------------------------------------------------------------
_A1 = json.loads((RES / "v2_results.json").read_text())["A1"]["real"]["per_register"]
_base_tie = {}
for _reg in PANELS:
    _meas = ("mains_gas_flag_Y_by_month" if _reg == "certificate"
             else "populated_by_month")
    _c = {"D_register": _reg, "D_measure": _meas, "D_split": "documented",
          "D_half": 36}
    _f, _w = _d1_pair(type("C", (), {"__getitem__": staticmethod(_c.__getitem__)})())
    _g = round(abs(_f["d1_pp"]) - abs(_w["d1_pp"]), 4)
    _st = _A1[_reg]
    _d = max(abs(_f["d1_pp"] - _st["D1_field_pp"]),
             abs(_w["d1_pp"] - _st["D1_witness_pp"]), abs(_g - _st["G_pp"]))
    _base_tie[_reg] = {"envelope": [_f["d1_pp"], _w["d1_pp"], _g,
                                    _f["n_pre"], _f["n_post"]],
                       "pipeline_A1": [_st["D1_field_pp"], _st["D1_witness_pp"],
                                       _st["G_pp"], _st["n_pre"], _st["n_post"]],
                       "max_abs_difference": _d}
    if _d > 1e-9 or [_f["n_pre"], _f["n_post"]] != [_st["n_pre"], _st["n_post"]]:
        raise SystemExit(f"base cell does not reproduce A1 for {_reg}: "
                         f"{_base_tie[_reg]}")
print("\nBASE-CELL TIE v results/v2_results.json A1 (D1 field, D1 witness, G, "
      "n_pre, n_post): max abs difference "
      f"{max(v['max_abs_difference'] for v in _base_tie.values()):.1e} on all "
      "three registers")

res_d1 = space.extremes(stat_d1, inert_ok=SPLIT_INERT_OK)
res_g = space.extremes(stat_gap, inert_ok=SPLIT_INERT_OK)
print()
print(res_d1.report(title="UK-39 D1, the manufactured shift (pp)",
                    direction="min", base_cell=BASE))
print()
print(res_g.report(title="UK-39 G, the artefact-witness gap (pp)",
                   direction="min", base_cell=BASE))
# The witness functional carries a SECOND degeneracy, and it is a consequence
# of the first rather than an independent one. D_measure is live on D1 and on G
# (the two certificate measures of the same column give 71.2102 and 84.3918 pp
# at the base cut, a 13.18 pp difference), so the statistic plainly reads it.
# It reaches |D1_witness| by one channel only -- the witness series is a
# property of the register, not of which measure of the demonstration field is
# taken, so the measure can move the witness only by moving the cut. D_split is
# degenerate, so it does not move the cut, so the witness cannot move. Not a
# dead branch: the level is consumed in _d1_pair on every cell, and the
# audit above shows the branch that would consume it differently is executed.
WITNESS_INERT_OK = dict(SPLIT_INERT_OK)
WITNESS_INERT_OK["D_measure"] = (
    "the witness functional only: D_measure moves D1 and G (71.2102 v 84.3918 "
    "pp on the certificate register at the base cut), and reaches the witness "
    "series only through the cut month, which the degenerate D_split holds "
    "fixed; live everywhere it has a channel")
res_w = space.extremes(stat_witness, inert_ok=WITNESS_INERT_OK)
print()
print(res_w.report(title="UK-39 |D1 witness| (pp)", direction="max"))

# A1's registered bands, evaluated over the space rather than at three cells.
n_overturn = sum(1 for c, g in res_g.values.items()
                 if g < 40.0 or res_w.values[c] >= 20.0)
n_weak = sum(1 for c, g in res_g.values.items()
             if 40.0 <= g < 55.0 and res_w.values[c] < 20.0)
print(f"\nA1 bands over the space: OVERTURNED at {n_overturn} cells, "
      f"WEAKENED at {n_weak} cells, SURVIVES at "
      f"{len(res_g.values) - n_overturn - n_weak} of {len(res_g.values)}")
print()
print(space.limitations())

# The three published cells, printed beside the space they sit in.
published = {}
for reg in PANELS:
    meas = ("mains_gas_flag_Y_by_month" if reg == "certificate"
            else "populated_by_month")
    c = {"D_register": reg, "D_measure": meas, "D_split": "documented",
         "D_half": 36}
    f, w = _d1_pair(type("C", (), {"__getitem__": staticmethod(c.__getitem__)})())
    published[reg] = {"cell": c, "D1_field_pp": f["d1_pp"],
                      "D1_witness_pp": w["d1_pp"],
                      "G_pp": round(abs(f["d1_pp"]) - abs(w["d1_pp"]), 4),
                      "n_pre": f["n_pre"], "n_post": f["n_post"]}

out = {
    "paper": "UK-39",
    "claim": space.claim,
    "space": space.to_json(),
    "published_cells": published,
    "base_cell_tie": _base_tie,
    "inert_dimension_adjudication": {
        "dimension": "D_split",
        "verdict": "GENUINE DEGENERACY",
        "acknowledged_on": ["D1", "G", "witness_abs"],
        "how_established": "each non-documented branch of split_month() is "
                           "executed and its computed month checked against "
                           "a03's own rule_a/rule_b/rule_c called directly on "
                           "the same series; the run aborts if they disagree",
        "all_rules_return_documented_month": _ALL_AGREE,
        "per_series": SPLIT_AUDIT,
        "scope_note": "this is the demonstration field of each register. A3's "
                      "own verdict over ALL attributed candidate fields is "
                      "WEAKENED (m=2), so the agreement is a property of the "
                      "demonstration series, not of every field in every "
                      "register"},
    "D1": res_d1.to_json(base_cell=BASE),
    "G": res_g.to_json(base_cell=BASE),
    "witness_abs": res_w.to_json(),
    "A1_bands_over_the_space": {"n_cells": len(res_g.values),
                                "OVERTURNED": n_overturn, "WEAKENED": n_weak,
                                "SURVIVES": len(res_g.values) - n_overturn - n_weak},
    "split_months": {f"{k[0]}|{k[1]}|{k[2]}": v for k, v in sorted(_SPLIT_CACHE.items())},
}
(HERE / "_envelope.json").write_text(json.dumps(out, indent=1, default=str))
print("\nwrote code/v2/_envelope.json")
