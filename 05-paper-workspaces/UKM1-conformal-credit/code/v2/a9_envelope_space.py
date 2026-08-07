"""A9 stage 2. Derive UK-M1's full product space with the shared tool and
evaluate the abstract statistic over every admissible cell.

Abstract claim under measurement (since OVERTURNED by this run's own result and
withdrawn from the paper): default-class coverage "collapses across
every boundary, in both macro directions, by 14 to 45 points ... at a 0.90
target". Statistic per cell: gap_pp = 100*((1-alpha) - cov_default), evaluated
from the precomputed table (a9_envelope_precompute.py, the paper's own headline
pipeline; seed 0 reproduces results/multiregime_coverage.json bit for bit).

Alpha is a STRATUM: the published bound anchors to the 0.90 target, so the
comparison happens inside the alpha=0.1 stratum; the 0.2 stratum is reported
beside it, never merged.
"""
import json
import sys
from pathlib import Path

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
            "Portfolio/Summer 2026 Research/05-paper-workspaces")
sys.path.insert(0, str(ROOT / "_shared-tools"))
from candidate_space import CandidateSpace, SkipCell, for_loop_levels, \
    module_literal  # noqa: E402

PAPER = ROOT / "UKM1-conformal-credit"
CODE = PAPER / "code"
TABLE = json.load(open(PAPER / "results/envelope_cov_table.json"))["table"]

space = CandidateSpace(
    paper="UK-M1",
    claim="abstract: default-class coverage collapses across every boundary "
          "by 14 to 45 points (0.90 target)")

m = space.add_source(CODE / "run_multiregime_coverage.py", alias="multi")
g = space.add_source(CODE / "run_gse_coverage.py", alias="gse")
r = space.add_source(CODE / "run_referee_response.py", alias="ref")

space.add_dimension("D_seed", module_literal(r, "seeds"))
space.add_dimension("D_horizon", for_loop_levels(m, target="H"),
                    module_literal(g, "K_HORIZON"), module_literal(r, "H"))
space.add_dimension("D_regime", module_literal(m, "TEST_REGIMES"),
                    module_literal(r, "REGIMES"))
space.add_dimension("D_score", for_loop_levels(g, target="score"))
space.add_dimension("D_alpha", for_loop_levels(m, target="alpha"),
                    for_loop_levels(g, target="alpha"),
                    for_loop_levels(r, target="alpha"), role="stratum")

space.exclude_when(
    "rate_shock_unobservable_at_60m",
    lambda c: c["D_regime"] == "rate_shock" and c["D_horizon"] == 60,
    kind="degenerate",
    reason="every rate_shock vintage originates after 202009, the latest "
           "origination month fully observed for a 60-month outcome window "
           "(202509 minus 60 months), so the pipeline's own date <= cutoff "
           "filter leaves an empty test cell at this horizon.")

# ---- audit housekeeping: constructs that are not specification dimensions --
space.dismiss_many(
    ["name:FEATURES"],
    reason="the ten origination features are the fixed design matrix every "
           "cell shares; the pipeline never varies feature choice")
space.dismiss_many(
    ["name:results", "name:by_regime"],
    reason="output containers keyed by result name, not specification knobs")
space.dismiss(
    "kw:random_state",
    reason="sampling and fit seeds are all derived from the seed dimension "
           "already claimed from `seeds` (SEED + i + 1 offsets for the test "
           "draws, 100 + sd in the multi-seed arm); the fixed random_state=1 "
           "crisis draw of the repair arm is documentation defect D4, not a "
           "dimension")
space.dismiss(
    "kw:score",
    reason="the repair arms (ACI, Mondrian, weighted) hard-fix score='lac'; "
           "the score dimension of the abstract's per-class statistic is "
           "claimed from the split loop `for score in (\"lac\", \"aps\")`")
space.dismiss(
    "kw:max_iter",
    reason="fit budget: headline arm 300 iterations, multi-seed and spill "
           "refits 200; the envelope evaluates the headline estimator "
           "(max_iter=300) at every cell; recorded as a residual axis in the "
           "report rather than multiplied into the space")
space.dismiss(
    "kw:learning_rate",
    reason="single literal 0.1 equal to the sklearn default; run_gse names it "
           "once, the other sources leave it implicit; never varied")
space.dismiss(
    "kw:gamma",
    reason="ACI step size of the online repair arm only; the abstract "
           "statistic is the static per-class threshold, no ACI cell exists")
space.dismiss(
    "name:TEST_REGIMES",
    reason="claimed as D_regime via module_literal; this key appears again "
           "as a loop iterable at other lines of the same file")
space.dismiss(
    "name:REGIMES",
    reason="claimed as D_regime via module_literal in run_referee_response")
space.dismiss(
    "name:seeds",
    reason="claimed as D_seed via module_literal; the `for sd in seeds` loop "
           "iterates the identical level set")
space.dismiss(
    "levels:923682bea6",
    reason="`for k in (0, 1)` iterates the two classes that JOINTLY form one "
           "per-class prediction set; both levels enter every cell, so the "
           "class index is not a specification choice")
space.dismiss(
    "kw:indent",
    reason="json.dumps pretty-printing width of a progress print; no "
           "statistical content whatsoever")
space.dismiss(
    "levels:a4148ca438",
    reason="the evaluation panel list = the in-calibration control cell plus "
           "the four test regimes already claimed as D_regime; the control is "
           "the reference the collapse is measured from, reported separately, "
           "not a boundary the abstract's range quantifies over")

try:
    space.build()
except Exception as e:  # noqa: BLE001
    print("BUILD REFUSAL / AUDIT:\n", e)
    raise SystemExit(1)

print(space.summary())
print()


def statistic(cell):
    key = (f"{cell['D_seed']}|{cell['D_horizon']}|{cell['D_alpha']}|"
           f"{cell['D_score']}|{cell['D_regime']}")
    rec = TABLE.get(key)
    if rec is None:
        raise SkipCell(f"no record for {key} (cell not computed)")
    if rec["cov_default"] is None or rec["n_def"] == 0:
        raise SkipCell(f"no realised defaulters in {key}")
    return 100.0 * ((1.0 - cell["D_alpha"]) - rec["cov_default"])


res = space.extremes_by_stratum(statistic)
report = {"space": space.to_json(), "strata": {}}
for stratum, ex in res.items():
    tag = stratum.label() or "all"
    print("=" * 72)
    print(f"STRATUM {tag}: {ex.n_evaluated} of {ex.n_admissible} admissible "
          f"cells evaluated ({ex.n_skipped} skipped)")
    for claim in ex.claims():
        print(f"  {claim['extreme']:8} gap = {claim['value']:+.2f} pp  at  "
              f"{claim['winning_cell_label']}")
    report["strata"][tag] = {
        "claims": ex.claims(),
        "n_evaluated": ex.n_evaluated,
        "values": {c.label(): v for c, v in sorted(
            ex.values.items(), key=lambda kv: kv[1])}}

# the published bound, for the comparison table
report["published_bound_pp"] = [14.0, 45.0]

# seed-mean per (H, regime) at alpha 0.1, lac: the abstract-parenthesis analogue
means = {}
for H in (36, 60):
    for reg in ("gfc", "post_gfc_calm", "covid_forbearance", "rate_shock"):
        vals = [TABLE[f"{sd}|{H}|0.1|lac|{reg}"]["cov_default"]
                for sd in range(8)
                if f"{sd}|{H}|0.1|lac|{reg}" in TABLE]
        if vals:
            mu = sum(vals) / len(vals)
            means[f"{reg}@{H}m"] = {"mean_cov": mu,
                                    "mean_gap_pp": 100 * (0.9 - mu),
                                    "n_seeds": len(vals)}
ctl = {}
for H in (36, 60):
    vals = [TABLE[f"{sd}|{H}|0.1|lac|pre_gfc_control"]["cov_default"]
            for sd in range(8)]
    ctl[f"{H}m"] = {"mean": sum(vals) / len(vals),
                    "min": min(vals), "max": max(vals)}
report["seed_mean_gaps_a0.1_lac"] = means
report["control_covD_a0.1_lac_across_seeds"] = ctl
print("\nseed-mean gaps at alpha 0.1, lac (abstract-parenthesis analogue):")
for k, v in means.items():
    print(f"  {k:24} mean covD={v['mean_cov']:.3f}  gap={v['mean_gap_pp']:.1f}pp")
print("control across seeds:", json.dumps(ctl))

with open(PAPER / "results/envelope_check.json", "w") as f:
    json.dump(report, f, indent=1, default=float)
print("\n-> results/envelope_check.json")
