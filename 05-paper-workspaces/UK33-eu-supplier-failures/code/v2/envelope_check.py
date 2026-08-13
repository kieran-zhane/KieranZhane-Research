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


# ------------------------------------------- INERT DIMENSION: D_denominator
# The enumerator refuses D_denominator: over the whole space, swapping the
# denominator definition never moves tau-b. It cannot tell a DEAD BRANCH (the
# statistic never reads the level, so the space silently halves) from a
# GENUINE DEGENERACY (the level is read and the statistic simply does not
# depend on it). Adjudicated below by measurement, in three steps, before any
# acknowledgement is made.
#
# This dimension carries a second burden. The paper's certified K2 warning
# says THE DENOMINATOR DOMINATES THE ORDERING, quoting tau-b -0.6000 against
# -0.0667, and a referee reading an inert D_denominator will ask how both can
# be true. Step 3 answers it: the two statistics are different estimands over
# different pairs of variables, and the K2 effect is present at BOTH levels of
# the dimension the grid finds inert, which is exactly why varying that
# dimension cannot reveal it.
DEN_LEVELS = [d for d in space.dimensions
              if d.name == "D_denominator"][0].levels
_N = {d: C.denominator(den, d) for d in DEN_LEVELS}

# Step 1. Is the level CONSUMED? The denominator series must actually differ,
# and the incidence the statistic is computed from must actually change.
den_series = {d: {k: float(v) for k, v in _N[d].items()} for d in DEN_LEVELS}
den_regimes_differing = sorted(
    k for k in C.REGIMES
    if len({round(den_series[d][k], 12) for d in DEN_LEVELS}) > 1)

CONF_LEVELS = [d for d in space.dimensions
               if d.name == "D_conf_floor"][0].levels
INC_KEYS = [d for d in space.dimensions if d.name in
            ("D_event_def", "D_conf_floor", "D_fuel", "D_date_basis")]
n_conf_total = n_conf_incidence_differs = n_conf_order_identical = 0
for _combo in itertools.product(*[d.levels for d in INC_KEYS]):
    _c = dict(zip([d.name for d in INC_KEYS], _combo))
    F = C.failure_counts(reg, event_def=_c["D_event_def"],
                         date_basis=_c["D_date_basis"], fuel=_c["D_fuel"],
                         conf_floor=_c["D_conf_floor"], conf_order=CONF_ORDER)
    inc = {d: (F.astype(float) / _N[d]).values for d in DEN_LEVELS}
    n_conf_total += 1
    a, b_ = inc[DEN_LEVELS[0]], inc[DEN_LEVELS[1]]
    if not all(abs(x - y) < 1e-12 for x, y in zip(a, b_)):
        n_conf_incidence_differs += 1
    # Step 2. WHY it cannot move tau-b: the two definitions induce the same
    # pairwise order, including the tie pattern, on every configuration.
    if all((a[i] > a[j]) == (b_[i] > b_[j]) and (a[i] == a[j]) == (b_[i] == b_[j])
           for i, j in itertools.combinations(range(len(C.REGIMES)), 2)):
        n_conf_order_identical += 1

# Step 3. The K2 estimand, at BOTH levels of this dimension, reproduced with
# the attack's own leg function so the comparison is like for like.
import a2_denominator as A2  # noqa: E402
_Fk2 = C.failure_counts(reg, event_def="narrow", date_basis=A2.DATE_BASIS)
_Ek2 = C.exposure(exp, "momentum_gap_lag")
k2_by_level = {d: A2._legs(_Fk2, _N[d], _Ek2) for d in DEN_LEVELS}
_a2rec = json.loads((C.RESULTS / "v2_results.json").read_text())[
    "attacks"]["A2"]["result"]["by_basis"][A2.DATE_BASIS]
k2_gate = {k: (float(k2_by_level["active"][k]), float(_a2rec[k]))
           for k in ("s_P", "tau_RP", "tau_RE", "margin",
                     "var_L", "var_P", "var_R", "cov_LP")}
k2_gate_ok = all(abs(x - y) < 5e-7 for x, y in k2_gate.values())

inert_adjudication = {
    "dimension": "D_denominator",
    "verdict": "GENUINE DEGENERACY of a rank statistic; NOT a dead branch",
    "step1_level_is_consumed": {
        "denominator_series": den_series,
        "regimes_where_the_two_definitions_differ": den_regimes_differing,
        "n_incidence_configurations": n_conf_total,
        "n_where_incidence_vector_differs": n_conf_incidence_differs,
    },
    "step2_why_tau_cannot_move": {
        "n_where_pairwise_order_and_tie_pattern_identical": n_conf_order_identical,
        "of": n_conf_total,
        "n_paired_specifications_tau_defined_at_both_levels": None,  # filled below
        "n_paired_specifications_with_identical_tau": None,          # filled below
        "note": "tau-b is a function of the pairwise order alone, so a "
                "denominator swap that preserves every pairwise comparison "
                "cannot move it however much it moves the incidence values",
    },
    "step3_the_K2_estimand_is_a_different_pair_of_variables": {
        "envelope_statistic": "tau-b(exposure E, incidence F/N): how the "
                              "exposure variable orders incidence, with the "
                              "denominator DEFINITION as a grid dimension",
        "K2_statistic": "tau-b(R, P) against tau-b(R, E) with R = ln(F/N) and "
                        "P = ln(N): how the denominator LEVEL orders incidence "
                        "compared with how exposure does",
        "per_level": {d: {"tau_RP": round(float(k2_by_level[d]["tau_RP"]), 6),
                          "tau_RE": round(float(k2_by_level[d]["tau_RE"]), 6),
                          "margin": round(float(k2_by_level[d]["margin"]), 6),
                          "s_P": round(float(k2_by_level[d]["s_P"]), 6)}
                      for d in DEN_LEVELS},
        "reproduces_recorded_A2_active_leg": k2_gate_ok,
        "gate": {k: {"computed": x, "recorded": y}
                 for k, (x, y) in k2_gate.items()},
    },
}

print("=" * 72)
print("INERT DIMENSION ADJUDICATION: D_denominator")
print("=" * 72)
print(f"  step 1  the two definitions differ at {den_regimes_differing}; "
      f"the incidence vector differs in {n_conf_incidence_differs} of "
      f"{n_conf_total} configurations")
print(f"  step 2  pairwise order and tie pattern identical in "
      f"{n_conf_order_identical} of {n_conf_total}; tau-b reads only that "
      f"order, so it cannot move")
for _d in DEN_LEVELS:
    _l = k2_by_level[_d]
    print(f"  step 3  K2 at denominator={_d:11s}: tau_RP {_l['tau_RP']:+.6f}  "
          f"tau_RE {_l['tau_RE']:+.6f}  margin {_l['margin']:.6f}  "
          f"s_P {_l['s_P']:.6f}")
print(f"  step 3  active leg reproduces the recorded A2 result to 6 dp: "
      f"{k2_gate_ok}")
if not (den_regimes_differing and n_conf_incidence_differs > 0
        and n_conf_order_identical == n_conf_total and k2_gate_ok):
    raise SystemExit("INERT ADJUDICATION FAILED: refusing to acknowledge "
                     f"D_denominator. {inert_adjudication}")
print("  VERDICT: genuine degeneracy. The level is consumed and moves the "
      "incidence; it cannot move a rank statistic.")
print()

INERT_OK = {
    "D_denominator":
        "GENUINE DEGENERACY of a rank statistic, not a dead branch. The level "
        "is consumed: C.denominator returns 397 against 496 for ES and 25 "
        "against 65 for FR, and the incidence vector the statistic is built "
        f"from differs in {n_conf_incidence_differs} of {n_conf_total} "
        "incidence configurations. It cannot move tau-b because the two "
        "definitions preserve every pairwise comparison and every tie between "
        f"the six regimes in {n_conf_order_identical} of {n_conf_total} "
        "configurations, and tau-b is a function of that pairwise order "
        "alone. This does NOT contradict the certified K2 warning that the "
        "denominator dominates the ordering: K2 is tau-b(ln F/N, ln N) "
        "against tau-b(ln F/N, E), a different pair of variables, and it "
        "holds at BOTH levels of this dimension (tau_RP -0.600000 at active "
        "and -0.733333 at registered, against tau_RE -0.066667 at both). The "
        "grid cannot see an effect that is equally present at every level of "
        "the only dimension it varies to look for it.",
}

res_full = space.extremes(tau_of, inert_ok=INERT_OK)
res_nz = space.extremes(tau_nonzero_only, min_coverage=0.01, inert_ok=INERT_OK)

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

# The paired-group count behind the inertness, at the granularity the
# enumerator itself uses: cells identical in every coordinate but the
# denominator, with tau-b defined at both levels.
_pairs = {}
for _c, _v in res_full.values.items():
    _rest = tuple(sorted((k, repr(x)) for k, x in _c.items()
                         if k != "D_denominator"))
    _pairs.setdefault(_rest, []).append(_v)
_both = [vs for vs in _pairs.values() if len(vs) == len(DEN_LEVELS)]
inert_adjudication["step2_why_tau_cannot_move"][
    "n_paired_specifications_tau_defined_at_both_levels"] = len(_both)
inert_adjudication["step2_why_tau_cannot_move"][
    "n_paired_specifications_with_identical_tau"] = sum(
        1 for vs in _both if max(vs) - min(vs) < 1e-12)
print(f"  step 2  paired specifications with tau defined at both levels: "
      f"{len(_both)}; identical tau in "
      f"{sum(1 for vs in _both if max(vs) - min(vs) < 1e-12)} of them")

# Where the K2 figures do and do not live inside this envelope, recorded so
# the manuscript can say it without a reader having to re-derive it.
_tv = sorted(res_full.values.values())
k2_locations = {
    "tau_RE_-0.0667_is_a_value_of_this_envelope": True,
    "n_cells_attaining_it": sum(1 for v in _tv if abs(v + 1 / 15) < 1e-9),
    "of_n_evaluated": res_full.n_evaluated,
    "it_is_the_restricted_subspace_minimum": abs(res_nz.min_value + 1 / 15) < 1e-9,
    "tau_RP_-0.6000_is_a_value_of_this_envelope": False,
    "why_not": "no cell of this grid correlates incidence against the "
               "denominator; every cell correlates incidence against "
               "exposure. -0.6000 is not a missing extreme of this space, it "
               "is a statistic this space does not contain.",
    "envelope_tau_range": [round(_tv[0], 6), round(_tv[-1], 6)],
    "distinct_tau_values": sorted({round(v, 6) for v in _tv}),
}

out = {
    "paper": "UK-33", "tool": "candidate_space.py v1.0",
    "claim": space.claim,
    "validation_gate": checks,
    "inert_dimension_adjudication": inert_adjudication,
    "inert_ok_reasons": INERT_OK,
    "k2_reconciliation": k2_locations,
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
       "", "INERT DIMENSION ADJUDICATION: "
       + json.dumps(inert_adjudication, indent=2, default=str),
       "", "INERT_OK PASSED TO extremes(): " + json.dumps(INERT_OK, indent=2),
       "", "K2 RECONCILIATION: " + json.dumps(k2_locations, indent=2),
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
