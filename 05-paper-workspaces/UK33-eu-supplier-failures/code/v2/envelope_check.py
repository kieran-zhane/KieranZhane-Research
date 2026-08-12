"""UK-33 envelope check: true extremes of the exposure-incidence association
over the product space of the paper's OWN grid code, derived by
candidate_space.py rather than trusted from the attack's implementation.

The v2 attack A3 (a3_gridmax.py) already enumerates a runtime-derived product
grid, which is why UK-33 does not carry the portfolio's star defect in v2 form.
This check is the independent verification the protocol still requires: the
space is re-derived from the pipeline sources by AST inspection and the
data_derived escape hatch, the statistic is re-evaluated over every admissible
cell by the paper's own estimator functions, and the extremes and winning
cells are compared against the recorded A3 output (results/v2_results.json)
before anything is reported. Hand-written level lists are refused by the tool.

Deterministic. SEED = 0. No RNG call; exact p values are exhaustive over 720.
Outputs: code/v2/_envelope.json, code/v2/envelope.log,
attacks/ENVELOPE-CHECK.md is written from these numbers by the WRITER.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
WORKSPACES = HERE.parents[2]
sys.path.insert(0, str(WORKSPACES / "_shared-tools"))

import common as C  # noqa: E402
from candidate_space import (CandidateSpace, SkipCell, comparison_literals,  # noqa: E402
                             data_derived, for_loop_levels, function_level,
                             keyword_literals, module_literal)

A3 = HERE / "a3_gridmax.py"
CM = HERE / "common.py"
A2 = HERE / "a2_denominator.py"

bundle = C.load_bundle()
reg, den, exp = bundle["registry"], bundle["den"], bundle["exp"]

space = CandidateSpace(
    paper="UK-33",
    claim="K3 detectability bound: max tau-b over the derived grid of "
          "harmonised specifications, manuscript Table 6")

a3 = space.add_source(A3, alias="a3")
cm = space.add_source(CM, alias="common")
a2 = space.add_source(
    A2, alias="a2", audit=False,
    audit_off_reason="anchor source only: a2_denominator.py is K2's attack, "
                     "not part of the K3 grid pipeline; it is added solely so "
                     "the event_def dimension can be anchored to a keyword "
                     "literal that consumes the level, and its own constructs "
                     "belong to A2's estimand")

# --- dimensions, each read off the pipeline or computed from its own data ---
space.add_dimension(
    "D_denominator",
    data_derived(
        lambda: [d for d in sorted(den["definition"].dropna().unique())
                 if C.denominator(den, d).notna().all()],
        function_level("build_grid_denominators", a3, "build_grid"),
        note="denominator definitions carrying a non-null value for all six "
             "regimes, computed from denominators.csv exactly as "
             "a3_gridmax.build_grid computes them"))

space.add_dimension(
    "D_event_def",
    data_derived(
        lambda: sorted({k for v in C.event_definition_map(reg).values()
                        for k in v}),
        keyword_literals(a2, "event_def"),
        note="the two event definitions produced by the printed narrow/broad "
             "rule in common.event_definition_map over registry_g1.csv"))

space.add_dimension("D_conf_floor", module_literal(cm, "CONF_RANK_RULE"))

space.add_dimension(
    "D_fuel",
    data_derived(
        lambda: sorted(reg["fuel"].dropna().unique()) + ["any"],
        function_level("failure_counts_fuel_filter", cm, "failure_counts"),
        note="distinct fuel values present in registry_g1.csv plus the 'any' "
             "level that common.failure_counts special-cases (its fuel != "
             "'any' guard is a NotEq switch the static extractor does not "
             "read, so the levels are computed from the registry instead)"))

space.add_dimension("D_exposure", for_loop_levels(a3, target="c"))

space.add_dimension("D_date_basis", comparison_literals(cm, "date_basis"))

# --- audited constructs that are NOT dimensions of this quantity ------------
space.dismiss_many(
    ["name:CLAIM_TRUE_READINGS", "cmp:reading"],
    reason="positive-control machinery of A3: the four registered readings of "
           "the claim-true control construct synthetic worlds and never touch "
           "the real-data grid")
space.dismiss(
    "name:REGIMES",
    reason="the six census regimes are fixed by the SPEC's design and the "
           "register's common conventions; they are the units, not a "
           "specification choice")
space.dismiss(
    "name:SEED",
    reason="determinism constant; no stochastic operation exists anywhere in "
           "the pipeline")
space.dismiss(
    "name:W0", reason="crisis window start, fixed by the register's common "
                      "conventions binding every attack; window variation is "
                      "K6's separately registered treatment set (A6), "
                      "reported as such, not a K3 grid dimension")
space.dismiss(
    "name:W1", reason="crisis window end; same register convention as W0")
space.dismiss(
    "name:CONTINUES_MARKERS",
    reason="the token set of the printed narrow/broad rule; it defines the "
           "event_def levels that D_event_def already claims, so varying it "
           "would change the estimand, not the specification")
space.dismiss_many(
    ["name:LEGAL_FORMS", "name:MULTI_FORMS", "name:SINGLE_FORMS"],
    reason="name-normalisation constants consumed only by A1's recall "
           "measurement, not by any incidence cell of this grid")
space.dismiss(
    "levels:f3cc38fdb4",
    reason="a3_gridmax.py:91 iterates the six serialisation KEY NAMES of the "
           "argmax-cell record when writing JSON; the keys name the "
           "dimensions, they are not levels of anything")
space.dismiss(
    "levels:b266b8200e",
    reason="a3_gridmax.py:134 sits inside the _synth positive-control helper "
           "and writes BOTH denominator definitions into every synthetic "
           "world; the real-data denominator dimension is claimed by "
           "D_denominator")
space.dismiss(
    "line:43",
    reason="a3_gridmax.py:43 is the itertools.product call whose six "
           "iterables are exactly the six dimensions this space claims "
           "(D_denominator, D_event_def, D_conf_floor, D_fuel, D_exposure, "
           "D_date_basis); the product itself is the space, not a further "
           "dimension")

space.build(strict=True)

# --------------------------------------------------------------- statistic --
CONF_ORDER = C.confidence_order(reg)


def tau_of(cell) -> float:
    F = C.failure_counts(reg, event_def=cell["D_event_def"],
                         date_basis=cell["D_date_basis"],
                         fuel=cell["D_fuel"], conf_floor=cell["D_conf_floor"],
                         conf_order=CONF_ORDER)
    N = C.denominator(den, cell["D_denominator"])
    if N.isna().any():
        raise SkipCell("denominator not defined for all six regimes")
    inc = (F.astype(float) / N).values
    E = C.exposure(exp, cell["D_exposure"]).values
    t = C.kendall_tau_b(E, inc)
    if t != t:
        raise SkipCell("tau-b undefined: incidence constant across regimes "
                       "(tie-degenerate cell)")
    return float(t)


def tau_nonzero_only(cell) -> float:
    F = C.failure_counts(reg, event_def=cell["D_event_def"],
                         date_basis=cell["D_date_basis"],
                         fuel=cell["D_fuel"], conf_floor=cell["D_conf_floor"],
                         conf_order=CONF_ORDER)
    if (F <= 0).any():
        raise SkipCell("restricted sub-space: at least one regime has a zero "
                       "count in this cell")
    return tau_of(cell)


def exact_p(cell) -> float:
    F = C.failure_counts(reg, event_def=cell["D_event_def"],
                         date_basis=cell["D_date_basis"],
                         fuel=cell["D_fuel"], conf_floor=cell["D_conf_floor"],
                         conf_order=CONF_ORDER)
    N = C.denominator(den, cell["D_denominator"])
    inc = (F.astype(float) / N).values
    E = C.exposure(exp, cell["D_exposure"]).values
    return C.exact_perm_p_upper(E, inc)


def fvec(cell) -> dict:
    F = C.failure_counts(reg, event_def=cell["D_event_def"],
                         date_basis=cell["D_date_basis"],
                         fuel=cell["D_fuel"], conf_floor=cell["D_conf_floor"],
                         conf_order=CONF_ORDER)
    return {k: int(v) for k, v in F.items()}


res_full = space.extremes(tau_of)
res_nz = space.extremes(tau_nonzero_only, min_coverage=0.01)

# ---------------------------------------------------- validation against A3 -
rec = json.loads((C.RESULTS / "v2_results.json").read_text())["attacks"]["A3"]["result"]
checks = {
    "n_admissible_equal": res_full.n_evaluated == rec["n_admissible"] == 368,
    "max_equal": round(res_full.max_value, 4) == rec["max_tau"] == 0.5774,
    "min_equal": round(res_full.min_value, 4) == rec["min_tau"] == -0.4303,
    "restricted_n_equal": res_nz.n_evaluated
        == rec["descriptive_not_adjudicated"]["n_cells_all_six_nonzero"] == 8,
    "restricted_max_equal": round(res_nz.max_value, 4)
        == rec["descriptive_not_adjudicated"]["max_tau_all_six_nonzero"] == 0.4667,
}
# The maximum is attained on a TIE SET (64 cells, all with the association
# carried by France's single event); A3 broke the tie by lowest exact p and
# this tool by iteration order, so the correct validation is membership: the
# recorded A3 argmax cell must attain the tool's maximum.
tied_max = [c for c, v in res_full.values.items()
            if abs(v - res_full.max_value) < 1e-9]
KEYMAP = [("D_denominator", "denominator"), ("D_event_def", "event_def"),
          ("D_conf_floor", "confidence_floor"), ("D_fuel", "fuel"),
          ("D_exposure", "exposure"), ("D_date_basis", "date_basis")]
checks["recorded_argmax_attains_tool_max"] = any(
    all(c[a] == rec["argmax_cell"][b] for a, b in KEYMAP) for c in tied_max)
checks["n_cells_tied_at_max"] = len(tied_max)
argmax_fvecs = {tuple(sorted(fvec(c).items())) for c in tied_max}
checks["all_tied_max_cells_have_F_FR1_rest0"] = argmax_fvecs == {
    tuple(sorted({"CZ": 0, "DE": 0, "ES": 0, "FR": 1, "GB": 0, "NL": 0}.items()))}
checks["ok"] = all(v is True for k, v in checks.items()
                   if k != "n_cells_tied_at_max")
if not checks["ok"]:
    raise SystemExit(f"VALIDATION GATE FAILED: {checks}")

out = {
    "paper": "UK-33", "tool": "candidate_space.py v1.0",
    "claim": space.claim,
    "validation_gate": checks,
    "full_space": {
        "n_product": res_full.n_product,
        "n_admissible": res_full.n_admissible,
        "n_evaluated": res_full.n_evaluated,
        "n_skipped": res_full.n_skipped,
        "skip_reasons": res_full.skipped_reasons,
        "max": {"tau": round(res_full.max_value, 4),
                "p_exact": round(exact_p(res_full.max_cell), 6),
                "cell": res_full.max_cell.as_dict(),
                "F": fvec(res_full.max_cell)},
        "min": {"tau": round(res_full.min_value, 4),
                "p_exact": round(exact_p(res_full.min_cell), 6),
                "cell": res_full.min_cell.as_dict(),
                "F": fvec(res_full.min_cell),
                "n_cells_at_min": sum(
                    1 for v in res_full.values.values()
                    if abs(v - res_full.min_value) < 1e-9)},
    },
    "restricted_all_six_nonzero": {
        "n_evaluated": res_nz.n_evaluated,
        "max": {"tau": round(res_nz.max_value, 4),
                "p_exact": round(exact_p(res_nz.max_cell), 6),
                "cell": res_nz.max_cell.as_dict(),
                "F": fvec(res_nz.max_cell)},
        "min": {"tau": round(res_nz.min_value, 4),
                "p_exact": round(exact_p(res_nz.min_cell), 6),
                "cell": res_nz.min_cell.as_dict(),
                "F": fvec(res_nz.min_cell)},
    },
    "star_coverage_note": (
        "a one-at-a-time star through the A3 argmax cell touches "
        f"{1 + sum(len(d.levels) - 1 for d in space.dimensions)} of "
        f"{res_full.n_admissible} admissible cells"),
}
(HERE / "_envelope.json").write_text(json.dumps(out, indent=2, default=str))

log = [res_full.report(title="UK-33 K3 grid, derived from a3_gridmax.py + "
                             "common.py (full space)"),
       "",
       res_nz.report(title="UK-33 K3 grid, restricted sub-space: cells with "
                           "all six regimes non-zero (descriptive)"),
       "", "VALIDATION GATE: " + json.dumps(checks),
       "", "FULL SPACE  max " + str(out["full_space"]["max"]["tau"])
       + " at " + json.dumps(out["full_space"]["max"]["cell"]),
       "FULL SPACE  min " + str(out["full_space"]["min"]["tau"])
       + " at " + json.dumps(out["full_space"]["min"]["cell"]),
       "RESTRICTED (all six non-zero, 8 cells)  max "
       + str(out["restricted_all_six_nonzero"]["max"]["tau"])
       + " at " + json.dumps(out["restricted_all_six_nonzero"]["max"]["cell"]),
       ]
(HERE / "envelope.log").write_text("\n".join(log))
print("\n".join(log[-4:]))
print("written:", HERE / "_envelope.json")
