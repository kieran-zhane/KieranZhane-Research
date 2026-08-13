"""UK-11 envelope check: the clean-controls coefficient over its DERIVED
candidate space.

Nothing here is a hand-written candidate list. The four dimensions are the
ones UK-11's own A2 attack derives, and they are obtained by EXECUTING that
file's own module-level derivation (its body up to and including build_cell)
rather than by retyping its levels. The product is then formed, audited and
evaluated by _shared-tools/candidate_space.py.

Statistics evaluated on every admissible cell:
  b     the clean-controls treatment coefficient
  L     the 95% interval's lower limit, b - 1.96 se  (the "deepest effect the
        interval admits", which is the number the manuscript publishes as
        0.300 pp)
  U     the upper limit

Run:  _shared-credit-data/.venv/bin/python attacks/envelope_check.py
"""
import ast
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.abspath(os.path.join(HERE, ".."))
PAPERS = os.path.abspath(os.path.join(WS, ".."))
V2 = os.path.join(WS, "code", "v2")
CODE = os.path.join(WS, "code")
sys.path.insert(0, os.path.join(PAPERS, "_shared-tools"))
sys.path.insert(0, V2)

from candidate_space import (  # noqa: E402
    CandidateSpace, module_literal, function_level, data_derived, Cell as CCell)

A2 = os.path.join(V2, "a2_interval.py")

# ---------------------------------------------------------------------------
# 1. Execute a2_interval.py's OWN derivation, body up to and including
#    build_cell(). Nothing after that (the 252 designs, the Monte Carlo
#    positive controls, the sweep) is run.
# ---------------------------------------------------------------------------
_src = open(A2).read()
_tree = ast.parse(_src)
_cut = None
for _i, _n in enumerate(_tree.body):
    if isinstance(_n, ast.FunctionDef) and _n.name == "build_cell":
        _cut = _i + 1
        break
if _cut is None:
    raise SystemExit("build_cell() not found in a2_interval.py")
_prefix = ast.Module(body=_tree.body[:_cut], type_ignores=[])
NS = {"__name__": "a2_prefix", "__file__": A2}
_cwd = os.getcwd()
os.chdir(V2)
try:
    exec(compile(_prefix, A2, "exec"), NS)   # noqa: S102 - the paper's own code
finally:
    os.chdir(_cwd)

CONTROL_SETS = NS["CONTROL_SETS"]
TREATMENTS = NS["TREATMENTS"]
WINDOWS = NS["WINDOWS"]
WEIGHTS_RUN = NS["WEIGHTS"]
build_cell = NS["build_cell"]
print(f"  a2_interval.py's own derivation: {len(CONTROL_SETS)} control sets, "
      f"{len(TREATMENTS)} treatments, {len(WINDOWS)} windows, "
      f"{len(WEIGHTS_RUN)} weightings")

# ---------------------------------------------------------------------------
# 2. Derive the space with the shared module.
# ---------------------------------------------------------------------------
BUG = ("candidate_space's static resolver raises TypeError, not "
       "DiscoveryError, on this file: module-level `hdr = None` (line 914) is "
       "used as `range(hdr + 1, ...)` at lines 639 and 925, so the audit "
       "scanner cannot run over it. Added for the record and for limitation "
       "L1; its constructs were scanned by hand with the resolver patched and "
       "none is a specification of the clean-controls coefficient.")


def _product_call_line(path):
    """The line of the itertools.product() call in `path`, read from its AST.

    The scanner keys a product_call by "line:<n>", the only construct key it
    emits that carries a line number. Deriving that number from the file rather
    than typing it is what keeps this judgement attached to the call after the
    file moves. Refuses if the file does not have exactly one such call, since
    a second one would be a second grid needing its own judgement.
    """
    tree = ast.parse(open(path).read())
    lines = [n.lineno for n in ast.walk(tree)
             if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
             and n.func.attr == "product"]
    if len(lines) != 1:
        raise SystemExit(
            f"{os.path.basename(path)} has {len(lines)} itertools.product "
            f"calls, expected exactly 1; each grid needs its own judgement")
    return lines[0]


def new_space(name, claim):
    sp = CandidateSpace(paper="UK-11", claim=claim)
    a2 = sp.add_source(A2, alias="a2")
    cm = sp.add_source(os.path.join(V2, "_common.py"), alias="common")
    sp.add_source(os.path.join(V2, "_sweep.py"), alias="sweep")
    sp.add_source(os.path.join(CODE, "06_round2.py"), alias="r2")
    sp.add_source(os.path.join(CODE, "03_analysis.py"), alias="a3")
    sp.add_source(os.path.join(CODE, "05_redteam.py"), alias="rt",
                  audit=False, audit_off_reason=BUG)

    anchor = function_level("build_cell", a2, "build_cell")
    sp.add_dimension("D_controls", data_derived(
        lambda: [tuple(c) for c in CONTROL_SETS], anchor,
        "CONTROL_SETS as a2_interval.py builds it: every non-empty subset of "
        "the panel columns its PRE_DETERMINED rule selects. Choosing a set "
        "containing 'region' also switches the fixed effects from LA+year to "
        "LA+region-by-year, exactly as build_cell() does."))
    sp.add_dimension("D_treatment", data_derived(
        lambda: list(TREATMENTS), anchor,
        "TREATMENTS as a2_interval.py builds it: the panel columns beginning "
        "cum_eco or eco_flow, harmonised to 100 measures per 1,000 households "
        "and de-duplicated at 1e-10 by its own numerical test."))
    sp.add_dimension("D_window", data_derived(
        lambda: [tuple(w) for w in WINDOWS], anchor,
        "WINDOWS as a2_interval.py builds it: every (a, b) pair of LILEE data "
        "years present in the panel with b - a >= 3."))
    sp.add_dimension("D_weight", module_literal(a2, "WEIGHTS"))

    # ---- audit judgements.
    #
    # Every judgement below is keyed by the construct's OWN key -- its binding
    # name, its keyword argument, or the sha of its literal level set -- and
    # never by a line number. Line pins were how this check went stale: a later
    # repair round inserted a docstring into a2_interval.py (+5 lines from its
    # head) and a comment block into 06_round2.py (+3 lines from line 737 on),
    # every pin below those points slid off the construct it was written for,
    # and one pin landed on a DIFFERENT construct and dismissed it with the
    # wrong reason (`06_round2.py:953`, written for STATIC_PREDICTORS, silently
    # covered WORD_NUM instead). Keys move with the code; lines do not. A key
    # that names a literal level set also expires correctly: change the levels
    # and the sha changes, so the judgement must be made again.
    #
    # a2_interval.py -----------------------------------------------------
    sp.dismiss("name:out", "the output record written to results/v2_a2.json; a "
               "serialisation dict, not a specification choice")
    sp.dismiss_many(
        ["levels:9d0f3ab8fc", "levels:463031be8d", "levels:7302124f06"],
        "a literal list of RESULT FIELD NAMES comprehended over to build a "
        "JSON record (the deepest cell, the winning cell, the literal max-|L| "
        "cell); the levels are output columns, not specifications")
    sp.dismiss("kw:subset", "the dropna() column lists of each frame. They "
               "follow from the treatment and control set already claimed as "
               "D_treatment and D_controls; they are not an independent choice")
    sp.dismiss(f"line:{_product_call_line(A2)}",
               "the itertools.product that forms this very space: its four "
               "arguments are CONTROL_SETS, TREATMENTS, WINDOWS and WEIGHTS, "
               "each claimed here as D_controls, D_treatment, D_window and "
               "D_weight. The line number is read from the file's own AST at "
               "run time, not typed in")
    # _common.py ---------------------------------------------------------
    sp.dismiss("levels:0be93e3064", "the three Census TS054 tenure shares built "
               "for the possessions designs of A7; tenure enters no LILEE "
               "clean-controls specification in any file")
    # 06_round2.py -------------------------------------------------------
    sp.dismiss("name:ci", "the two ends of one interval being printed, not a "
               "level set")
    sp.dismiss("name:spec_defs",
               "the specification ladder printed in the variance-retained "
               "diagnostic. Three of its four rows are control sets already in "
               "D_controls; the fourth adds baseline fuel poverty by year, "
               "which Section 5.2 designates treatment-exposed and therefore "
               "not a control fixed before delivery, so it is outside this "
               "estimand")
    sp.dismiss("name:cal_design", "two design-matrix blocks concatenated for "
               "the Monte Carlo calibration, not alternative specifications")
    sp.dismiss("name:dgps", "the three adversarial data-generating processes "
               "of the Monte Carlo, which test the null rather than estimate it")
    sp.dismiss("name:boot_specs", "the two bootstrap targets. Clean controls "
               "is the cell in D_controls; full battery carries the "
               "treatment-exposed baseline fuel-poverty term and is outside "
               "this estimand")
    sp.dismiss("name:outcomes", "the possession-claim outcomes; a different "
               "outcome and a different claim from the LILEE fuel-poverty rate")
    sp.dismiss("name:CODE_MAP", "a local-authority code map fixing two 2019 "
               "boundary merges; a concordance, not a specification")
    sp.dismiss("name:EFF_TERMS", "energy-efficiency search terms used to "
               "machine-read the small-area methodology PDFs")
    sp.dismiss("name:WORD_NUM", "a spelt-number lookup used to parse those "
               "PDFs; a parsing table, not a specification. This construct was "
               "the one a drifted line pin dismissed by accident, so its "
               "judgement is recorded here in its own right")
    sp.dismiss("name:EDITIONS", "the six publication editions whose "
               "methodology documents are machine-read for the "
               "static-predictor claim; an input inventory, not a "
               "specification")
    sp.dismiss("name:STATIC_PREDICTORS", "the small-area model's own predictor "
               "list, read out of the methodology documents as evidence, not "
               "entered as controls in any estimate")
    sp.dismiss("levels:1b63322f7f", "the dilution feasibility multiples of A4, "
               "which scale a required effect rather than estimate this "
               "coefficient")
    sp.dismiss("levels:36ccf84985", "the three phrasings of the "
               "regional-constraint sentence searched for in the methodology "
               "documents")
    sp.dismiss("levels:a28bb79aa5", "a fixed ten-row loop over published "
               "income deciles for the levy incidence table")
    sp.dismiss("levels:050029a81b", "the Monte Carlo replication loop; a "
               "resampling count, not a specification")
    sp.dismiss("kw:sheet_name", "spreadsheet tab names read from the published "
               "statistics workbook; an input location, not a specification")
    # 03_analysis.py -----------------------------------------------------
    sp.dismiss("name:YEARS", "the LILEE data years, over which D_window "
               "already ranges")
    sp.dismiss("levels:4bb0230454", "the bootstrap replication loop; a "
               "resampling count, not a specification")
    sp.dismiss("levels:0afd741c11", "the event-study year dummies with 2021 "
               "omitted as the base year; an event-study normalisation in a "
               "different design")
    sp.dismiss("kw:columns", "the two columns renamed when the 2019 "
               "cross-section is built; a rename map, not a specification")
    sp.dismiss("kw:values", "the pivot value columns of the delivery panel; "
               "input reshaping, not a specification")
    sp.dismiss("kw:axis", "the alignment axis of two frames; a pandas "
               "argument, not a specification")
    return sp


# ---------------------------------------------------------------------------
# 3. Evaluate. One fit per distinct cell, cached and reused by both spaces.
# ---------------------------------------------------------------------------
FITS = {}


def key_of(cell):
    return (cell["D_controls"], cell["D_treatment"], cell["D_window"],
            cell["D_weight"])


def fit_cell(cell):
    k = key_of(cell)
    if k in FITS:
        return FITS[k]
    cset, treat, window, weight = k
    frame, design = build_cell(list(cset), treat, list(window), weight)
    est = design.fit(frame["fp_rate"].to_numpy(float))
    out = {"coef": float(est["coef"]), "se": float(est["se"]),
           "p": float(est["p"]), "n": int(design.n), "G": int(design.G),
           "n_fe_components": int(design.n_comp)}
    out["L"] = out["coef"] - 1.96 * out["se"]
    out["U"] = out["coef"] + 1.96 * out["se"]
    FITS[k] = out
    del frame, design
    return out


def stat_coef(cell):
    return fit_cell(cell)["coef"]


def stat_L(cell):
    return fit_cell(cell)["L"]


def stat_U(cell):
    return fit_cell(cell)["U"]


REPORT = []


def emit(text):
    print(text)
    REPORT.append(text)


# ---- space 1: the abstract's reading, every pre-determined control set -----
S1 = new_space("wide", "clean-controls coefficient and its 95% interval, over "
                       "every pre-determined control set the code derives")
S1.build()
emit(S1.summary())

base = CCell({"D_controls": ("imd_avg_score", "region"),
              "D_treatment": "cum_eco_per1000_lag",
              "D_window": (2019, 2024), "D_weight": None})

r1b = S1.extremes(stat_coef)
emit("\n" + r1b.report(title="UK-11 clean-controls COEFFICIENT b (pp per 100 "
                             "measures per 1,000 households)",
                       direction="min", base_cell=base))
r1L = S1.extremes(stat_L)
emit("\n" + r1L.report(title="UK-11 clean-controls interval LOWER LIMIT "
                             "L = b - 1.96 se", direction="min",
                       base_cell=base))
r1U = S1.extremes(stat_U)
emit("\n" + r1U.report(title="UK-11 clean-controls interval UPPER LIMIT "
                             "U = b + 1.96 se", direction="max",
                       base_cell=base))

# ---- space 2: the manuscript's own literal definition of clean controls ----
S2 = new_space("narrow", "clean-controls coefficient and its 95% interval, "
                         "restricted to the specification the manuscript names")
S2.exclude_when(
    "not_the_clean_controls_specification",
    lambda c: not ({"region", "imd_avg_score"} <= set(c["D_controls"])),
    kind="out_of_universe",
    reason=("Section 5.2 defines the clean-controls specification as "
            "region-by-year fixed effects together with IMD-by-year. A control "
            "set omitting either term estimates a specification the published "
            "claim does not name, so it lies outside this estimand."))
S2.build()
emit("\n\n" + S2.summary())
r2b = S2.extremes(stat_coef)
emit("\n" + r2b.report(title="UK-11 clean-controls COEFFICIENT b, manuscript "
                             "definition of the specification",
                       direction="min", base_cell=base))
r2L = S2.extremes(stat_L)
emit("\n" + r2L.report(title="UK-11 clean-controls interval LOWER LIMIT L, "
                             "manuscript definition of the specification",
                       direction="min", base_cell=base))

# ---- the published cell, reproduced -----------------------------------------
pub = fit_cell(base)
emit(f"\n\nPUBLISHED CELL REPRODUCED  {base.label()}")
emit(f"  b = {pub['coef']:+.4f}  se = {pub['se']:.4f}  p = {pub['p']:.4f}  "
     f"95% CI [{pub['L']:+.4f}, {pub['U']:+.4f}]  N = {pub['n']}  "
     f"clusters = {pub['G']}")

out = {"space_wide": S1.to_json(),
       "space_narrow": S2.to_json(),
       "wide": {"coef": r1b.to_json(base), "L": r1L.to_json(base),
                "U": r1U.to_json(base)},
       "narrow": {"coef": r2b.to_json(base), "L": r2L.to_json(base)},
       "published_cell": {"cell": base.label(), **pub},
       "all_cells": [{"D_controls": "+".join(k[0]), "D_treatment": k[1],
                      "D_window": f"{k[2][0]}-{k[2][1]}",
                      "D_weight": k[3] or "unweighted", **v}
                     for k, v in FITS.items()]}
with open(os.path.join(HERE, "envelope_check.json"), "w") as f:
    json.dump(out, f, indent=1)
with open(os.path.join(HERE, "envelope_check.log"), "w") as f:
    f.write("\n".join(REPORT) + "\n")
print("\n  written attacks/envelope_check.json and attacks/envelope_check.log")
