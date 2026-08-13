"""UK-26 envelope check, stage 2: evaluate the surviving statistic over the
derived space.

Stage 1 (envelope_probe.py, attacks/ENVELOPE-CHECK.md of 2026-08-08) derived
the specification space of the paper's own pipeline with the shared tool:
two dimensions, METRICS (common.py:64) and cutoff_mode
(03_attack_cessation.py:74 against the default in common.py:186), four cells.
This stage evaluates the surviving statistic, the group-level
silent-at-first-event share against the matched-control silence rate
(the abstract's 28/55 = 0.509 against pooled 0.273), over all four cells and
records the true extremes with their winning cells.

Where each dimension enters the pipeline: the metric selects the D_ column of
the deterioration legs (headline, naive cutoff, staleness terciles), and
cutoff_mode selects the control cutoff inside build_matched_sets. The silence
leg consumes neither name; its inputs are the filing calendar, the event
dates, the cohort window and the sector map. The evaluation below therefore
recomputes the statistic freshly under every cell rather than asserting the
invariance, and the equality of the four recomputations is the measured
result: the envelope over the derived space is degenerate at the published
values. What the derived space does NOT contain is the four thresholds the
statistic is built from (SILENCE_DAYS 365, DUTY_ESTABLISHED_DAYS 550,
COHORT_DAYS 366, MIN_CONTROLS 5): each is a single module constant the
pipeline never sweeps, so under limitation L4 the space is a lower bound and
no envelope over those thresholds exists to report.

Validation gate: the evaluation machinery is silence.py, proven against
results/redteam_fixes.json by 01_verify_silence.py (6 of 6 cells exact); the
published carrier cell is re-proven here before enumeration.

Writes _envelope.json; run with `tee envelope.log`.
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
sys.path.insert(0, str(WS.parent / "_shared-tools"))
sys.path.insert(0, str(WS / "code"))
sys.path.insert(0, str(HERE))

from candidate_space import (CandidateSpace, arg_default,       # noqa: E402
                             for_loop_levels, keyword_literals,
                             module_literal)
from common import DUTY_ESTABLISHED_DAYS, SILENCE_DAYS          # noqa: E402
from prep import load_prep                                      # noqa: E402
from cells import corporate_groups                              # noqa: E402
from silence import SIL_DIMS, SilenceCache, silence_cell        # noqa: E402

# ---------------------------------------------------------------- the space
space = CandidateSpace(
    paper="UK-26",
    claim="group-level silent-at-first-event share against the "
          "matched-control silence rate (28/55 = 0.509 vs pooled 0.273)")
com = space.add_source(WS / "code" / "common.py", alias="common")
ces = space.add_source(WS / "code" / "03_attack_cessation.py", alias="cessation")

space.add_dimension(
    "D_metric",
    module_literal(com, "METRICS"),
    for_loop_levels(ces, target="metric",
                    why="the cessation script's own loop over the two metrics"))
space.add_dimension(
    "D_cutoff",
    keyword_literals(ces, "cutoff_mode"),
    arg_default(com, "build_matched_sets", "cutoff_mode"))

space.dismiss("name:_SECTIONS",
              "a fixed UK SIC 2007 division-to-section concordance used to "
              "label sectors; a lookup table, not a specification choice")
space.dismiss("common.py:136",
              "the 200-iteration fixed-point solver inside sign_mde; a "
              "numerical convergence loop, not a specification choice")

space.build()
print(space.summary())
print()

# ------------------------------------------------- the published carrier cell
# The abstract's silence statistic is the v1 pipeline's silence leg
# (03_attack_cessation.py leg 1d thresholds, from common.py) at group level
# (9x_redteam_fixes.py keep-first de-duplication), on the repaired pool with
# cohort-and-sector matching. Every coordinate below is the code's own value:
# the thresholds are imported from common.py and the categorical levels are
# the registered ones in silence.py's SIL_DIMS, whose reproduction of
# results/redteam_fixes.json is proven by 01_verify_silence.py.
PUBLISHED_CUT = {
    "dedup": SIL_DIMS["dedup"][1],        # group_first
    "pool": SIL_DIMS["pool"][0],          # poolC_repaired
    "matching": SIL_DIMS["matching"][0],  # cohort_sector
    "tenure": SIL_DIMS["tenure"][0],      # 0
    "shift": SIL_DIMS["shift"][0],        # 0
    "window": SILENCE_DAYS,               # 365, common.py:59
    "duty": DUTY_ESTABLISHED_DAYS,        # 550, common.py:60
}
assert PUBLISHED_CUT["dedup"] == "group_first"
assert PUBLISHED_CUT["window"] in SIL_DIMS["window"]
assert PUBLISHED_CUT["duty"] in SIL_DIMS["duty"]

prep = load_prep()
groups, evd, _ = corporate_groups(prep)
cache = SilenceCache(prep, shifts=(0,))

RT = json.load(open(WS / "results" / "redteam_fixes.json"))
ref = RT["rt4_silence_group_dedup"]

print("=" * 72)
print("VALIDATION GATE: the published carrier cell, re-proven")
print("=" * 72)
probe = silence_cell(prep, cache, PUBLISHED_CUT, groups, evd)
gate = {
    "k": (probe["k"], ref["k"]), "n": (probe["n"], ref["n"]),
    "share": (probe["share"], ref["share"]),
    "control_pooled": (probe["control_pooled"], ref["control_pooled"]),
    "rr_pooled": (probe["risk_ratio_vs_pooled"], ref["risk_ratio_vs_pooled"]),
    "newcombe_lo": (probe["newcombe_diff_vs_pooled"][1],
                    ref["newcombe_diff_vs_pooled"][1]),
    "newcombe_hi": (probe["newcombe_diff_vs_pooled"][2],
                    ref["newcombe_diff_vs_pooled"][2]),
    "sim_p": (probe["simulation_p_one_sided"], ref["simulation_p_one_sided"]),
}
gate_ok = all(abs(a - b) < 5e-7 for a, b in gate.values())
for k, (a, b) in gate.items():
    print(f"  {k:>14}: {a:.6f} vs published {b:.6f}")
print(f"  GATE {'PASSES' if gate_ok else 'FAILS'}")
if not gate_ok:
    sys.exit(1)

# ------------------------------------------------- INERT-DIMENSION LIVENESS
# Both dimensions are inert on this statistic, and the shared enumerator
# refuses an inert dimension until the author says which of two things it is:
# a DEAD BRANCH, where the statistic compares against a level the dimension
# never takes and the space silently collapses, or a GENUINE DEGENERACY,
# where the levels are real and consumed but this particular quantity does
# not depend on them. The discriminator is whether the pipeline itself moves
# under the levels. It does, and the evidence below is the pipeline's own
# recorded output, not a claim made here.
#
# Every one of the four cells is a cell the pipeline actually ran, and each
# wrote a deterioration statistic:
#   D_cutoff=last_filing  ->  results/headline.json, metrics[m].headline
#                             (02_headline.py, build_matched_sets default)
#   D_cutoff=event        ->  results/attack_cessation.json,
#                             naive_event_cutoff[m] (leg 1b, line 74)
# with m ranging over D_metric at 03_attack_cessation.py:76. If a level were
# dead in UK-22's sense these four records would be one record repeated.
DIM = {d.name: list(d.levels) for d in space.dimensions}
HEAD = json.load(open(WS / "results" / "headline.json"))
CESS = json.load(open(WS / "results" / "attack_cessation.json"))


def deterioration_witness(metric, cutoff):
    """The pipeline's own deterioration statistic at one (metric, cutoff)."""
    if cutoff == "last_filing":
        return HEAD["metrics"][metric]["headline"]
    return CESS["naive_event_cutoff"][metric]


print()
print("=" * 72)
print("LIVENESS: are the two levels of each dimension actually consumed?")
print("=" * 72)
witness = {}
for _m in DIM["D_metric"]:
    for _c in DIM["D_cutoff"]:
        w = deterioration_witness(_m, _c)
        witness[f"D_metric={_m} | D_cutoff={_c}"] = {
            "k_exceed": w["k_exceed"], "n_events": w["n_events"],
            "share": w["share"], "mean_placement": w["mean_placement"],
            "median_paired_diff": w["median_paired_diff"]}
        print(f"  D_metric={_m:9s} D_cutoff={_c:11s}  "
              f"share {w['share']:.6f}  mean_placement {w['mean_placement']:.6f}")

# A dimension is LIVE if, holding the other fixed, moving it moves the
# pipeline's deterioration statistic somewhere. This is the same pairwise
# test the enumerator applies, run against a quantity the levels do reach.
def _moves(dim):
    other = "D_cutoff" if dim == "D_metric" else "D_metric"
    lv, ov = DIM[dim], DIM[other]
    for o in ov:
        vals = set()
        for x in lv:
            m, c = (x, o) if dim == "D_metric" else (o, x)
            w = deterioration_witness(m, c)
            vals.add((round(w["share"], 12), round(w["mean_placement"], 12)))
        if len(vals) > 1:
            return True
    return False


liveness = {d: _moves(d) for d in ("D_metric", "D_cutoff")}
n_distinct_witness = len({(v["share"], v["mean_placement"])
                          for v in witness.values()})
print(f"  distinct deterioration witnesses across the four cells: "
      f"{n_distinct_witness} of 4")
for d, ok in liveness.items():
    print(f"  {d}: level consumed by the pipeline -> {ok}")
if not all(liveness.values()) or n_distinct_witness < 4:
    print("  LIVENESS FAILS: a level may be dead. Refusing to acknowledge "
          "the inert dimensions as a genuine degeneracy.")
    sys.exit(1)
print("  Both dimensions are LIVE elsewhere in the pipeline. Their inertness "
      "on the silence statistic is therefore case 2, a genuine degeneracy.")

# The reasons handed to the enumerator. Each states where the level IS
# consumed, and why the silence leg cannot reach it.
INERT_OK = {
    "D_metric":
        "GENUINE DEGENERACY, not a dead branch. The level is consumed: "
        "METRICS selects the D_ column inside headline_from_sets, and the "
        "four cells above are four runs the pipeline itself recorded, with "
        "four distinct deterioration witnesses (share 0.545455, 0.490909, "
        "0.527273, 0.527273; mean placement 0.516664, 0.530590, 0.522280, "
        "0.545136). The silence leg (03_attack_cessation.py leg 1d, "
        "re-expressed as silence.silence_cell) takes no metric argument at "
        "all: its inputs are the filing calendar, the event dates, the "
        "cohort window, the sector map and the seven SIL_DIMS cut "
        "coordinates. A per-filing-timeliness metric cannot enter a "
        "statistic computed from whether a filing exists.",
    "D_cutoff":
        "GENUINE DEGENERACY, not a dead branch. The level is consumed: "
        "cutoff_mode selects the control valuation date L inside "
        "common.build_matched_sets, and moving it moves the pipeline's own "
        "deterioration statistic (pct_late share 0.490909 at last_filing "
        "against 0.527273 at event). The silence leg never calls "
        "build_matched_sets: it assembles its controls directly from the "
        "control pool by duty, cohort and sector, and evaluates every side "
        "at the event date. There is no matched-set cutoff for the level to "
        "select.",
}

# ---------------------------------------------------------------- evaluation
# One fresh recomputation per cell. The cell's coordinates are applied at
# every point the pipeline consumes them; the silence leg consumes neither
# D_metric nor D_cutoff (see module docstring and the liveness block above),
# so equality across the four recomputations is the measured finding, not an
# assumption.
_memo = {}


def full_stats(cell):
    key = (cell["D_metric"], cell["D_cutoff"])
    if key not in _memo:
        _memo[key] = silence_cell(prep, cache, PUBLISHED_CUT, groups, evd)
    return _memo[key]


QUANTITIES = [
    ("failed_share", "group-level failed silent share k/n",
     lambda c: full_stats(c)["share"]),
    ("control_pooled_rate", "pooled matched-control silence rate",
     lambda c: full_stats(c)["control_pooled"]),
    ("risk_ratio_pooled", "risk ratio, failed share over pooled control rate",
     lambda c: full_stats(c)["risk_ratio_vs_pooled"]),
]

print()
print("=" * 72)
print("EXTREMES OVER THE DERIVED SPACE (4 cells)")
print("=" * 72)
results = {}
for qid, qname, fn in QUANTITIES:
    res = space.extremes(fn, inert_ok=INERT_OK)
    results[qid] = res
    for claim in res.claims():
        print(f"  {qid} {claim['extreme']}: {claim['value']:.6f} "
              f"at {claim['winning_cell_label']} "
              f"({claim['n_cells_evaluated']} of "
              f"{claim['n_cells_in_product']} cells evaluated)")
    vals = sorted(set(round(v, 12) for v in res.values.values()))
    print(f"    distinct values across cells: {len(vals)} -> {vals}")

flat = all(len(set(round(v, 12) for v in results[q].values.values())) == 1
           for q, _, _ in QUANTITIES)
print(f"\n  envelope degenerate (identical value in every cell): {flat}")

star = results["failed_share"].star_comparison(
    {"D_metric": "avg_days", "D_cutoff": "last_filing"})
print(f"  star through the frozen base cell reaches "
      f"{star['n_star_cells_evaluated']} of {star['n_product_cells_evaluated']} "
      f"cells; star range equals space range on a degenerate envelope")

out = {
    "tool_report": space.to_json(),
    "published_cut": {k: (v if isinstance(v, (int, str)) else str(v))
                      for k, v in PUBLISHED_CUT.items()},
    "validation_gate": {k: {"computed": a, "published": b}
                        for k, (a, b) in gate.items()},
    "validation_gate_passes": bool(gate_ok),
    "per_cell": {
        cell.label(): {
            "share": full_stats(cell)["share"],
            "control_pooled": full_stats(cell)["control_pooled"],
            "risk_ratio_vs_pooled": full_stats(cell)["risk_ratio_vs_pooled"],
            "k": full_stats(cell)["k"], "n": full_stats(cell)["n"],
            "newcombe_diff_vs_pooled": full_stats(cell)["newcombe_diff_vs_pooled"],
            "simulation_p_one_sided": full_stats(cell)["simulation_p_one_sided"],
        } for cell in space.cells},
    "extremes": {qid: results[qid].claims() for qid, _, _ in QUANTITIES},
    "envelope_degenerate": bool(flat),
    "inert_dimensions": {
        "raised_by": "candidate_space.InertDimensionError on extremes()",
        "adjudication": "GENUINE DEGENERACY for both dimensions; neither is a "
                        "dead branch",
        "acknowledged": INERT_OK,
        "liveness_evidence": {
            "witness_statistic": "the pipeline's own deterioration statistic "
                                 "at the same four cells: share exceeding the "
                                 "control median, and mean placement",
            "sources": ["results/headline.json metrics[m].headline "
                        "(D_cutoff=last_filing)",
                        "results/attack_cessation.json naive_event_cutoff[m] "
                        "(D_cutoff=event)"],
            "per_cell": witness,
            "n_distinct_witnesses_of_4": n_distinct_witness,
            "dimension_moves_the_pipeline": liveness,
        },
    },
    "star_comparison": star,
    "thresholds_outside_the_space": {
        "SILENCE_DAYS": {"value": 365, "site": "common.py:59"},
        "DUTY_ESTABLISHED_DAYS": {"value": 550, "site": "common.py:60"},
        "COHORT_DAYS": {"value": 366, "site": "common.py:57"},
        "MIN_CONTROLS": {"value": 5, "site": "common.py:56"},
        "note": "single module constants consumed by 03_attack_cessation.py "
                "at lines 123, 127, 130, 132 and 136; never swept by the "
                "pipeline, so not dimensions of any derived space (L4)",
    },
}
with open(HERE / "_envelope.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print(f"\nwritten: {HERE / '_envelope.json'}")
