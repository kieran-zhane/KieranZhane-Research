"""UK-M2 envelope check (ANALYST, measurement stage; no manuscript edits).

Derives the FULL product space of the abstract's carried statistic from the
paper's own code with the shared candidate_space tool (levels read off source
by AST, never hand-written), evaluates the statistic over every admissible
cell from the paper's own shipped artefacts, and reports the true extremes
with winning cells against the published bounds.

Abstract sentence under test (MANUSCRIPT.md, Abstract, as it stood at this run;
the boundary attribution in it was subsequently withdrawn at the repair stage):
  "default-class coverage degrades across every regime boundary, from a 17
   point loss at the GFC to collapse (as low as 0.03) in the calmer regimes"
and its section 4.2 quantification "forfeit between 17 and 88 percentage
points across the boundaries". That pre-repair abstract carried NO alpha qualifier and
NO seed qualifier; the suite computes two alphas and the multiseed companion
computes six seeds, so both are dimensions of the space the paper's own code
varies.

SPACE A  model x regime x alpha        (source: run_creditshift_gse.py)
         statistic from results/creditshift_gse.json (SEED=0 reference run)
SPACE B  model x regime x alpha x seed (sources: + run_multiseed_ci.py)
         statistic from both shipped JSONs; cells the paper never computed
         raise SkipCell and are counted, not invented.

Outputs: prints the full report; writes code/v2/_a8_envelope.json.
Reads shipped aggregate JSONs only; no loan-level data touched. Sequential,
tiny memory. SEED-free (pure re-reading of committed artefacts).
"""
import json
import sys
from pathlib import Path

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
WS = ROOT / "05-paper-workspaces/UKM2-creditshift-benchmark"
sys.path.insert(0, str(ROOT / "05-paper-workspaces/_shared-tools"))
from candidate_space import (CandidateSpace, Cell, SkipCell, CoverageError,   # noqa: E402
                             module_literal, comparison_literals,
                             keyword_literals, data_derived)

GSE = json.load(open(WS / "results/creditshift_gse.json"))
MS = json.load(open(WS / "results/creditshift_multiseed.json"))

# Published bounds the abstract/section 4.2 carry (transcribed for comparison,
# not fed to the space): decay floor 17 pp at gbm|gfc|alpha 0.1, decay ceiling
# 88 pp at mlp|covid|alpha 0.1, coverage floor "as low as 0.03" (mlp|covid|0.1
# = 0.025). All three sit in the alpha = 0.1 slab at SEED = 0.
PUB = {"decay_lo_pp": 17.0, "decay_hi_pp": 88.0, "cov_floor": 0.03,
       "decay_lo_cell": "gbm|gfc|0.1", "decay_hi_cell": "mlp|covid_forbearance|0.1",
       "cov_floor_cell": "mlp|covid_forbearance|0.1"}

DISMISSALS = {
    "name:FEATURES": "single fixed 10-column origination feature set; one level "
                     "of the benchmark identity (rule-hashed), never varied",
    "name:COLS": "parquet IO projection = FEATURES + label/date/regime "
                 "bookkeeping columns; not a specification choice",
    "name:results": "output serialisation dict; its keys are field names of "
                    "the results JSON, not levels of any knob",
    "levels:cdd6bdf600": "optional-dependency import probe adding xgboost and "
                         "lightgbm to the zoo; membership is already claimed "
                         "as levels of D_model via the make_model switch",
    "levels:923682bea6": "the two classes of the binary label; the claim under "
                         "test names the default class, and the nondefault and "
                         "marginal arms are separate claims attacked by A4",
    "levels:613138b31b": "log-line presentation order of the five adaptation "
                         "strategies; the adaptation experiment is a distinct "
                         "claim (A5's territory), not the decay statistic",
    "kw:default": "argparse CLI defaults (frame path, seed count); the seed "
                  "count anchors D_seed in space B, the path is IO plumbing",
    "kw:random_state": "SEED and SEED+100 both derive from the single SEED=0 "
                       "policy (+100 draws the disjoint adaptation slice); the "
                       "seed dimension proper enters space B from the "
                       "multiseed companion",
    "kw:max_iter": "per-estimator optimiser iteration caps (2000 LBFGS / 300 "
                   "MLP epochs / 300 boosting rounds); fixed hyperparameters "
                   "riding on D_model, never independently varied",
    "kw:alpha": "name collision of two quantities: the MLP weight-decay 1e-3 "
                "(fixed hyperparameter) and the conformal level a iterating "
                "ALPHAS, which is claimed as D_alpha",
    "kw:type": "argparse argument coercion types (Path for --frame, int for "
               "--seeds); CLI plumbing, not a specification choice",
    "kw:help": "argparse help strings; presentation text, not a specification "
               "choice",
}


def build_space(with_seed):
    space = CandidateSpace(paper="UK-M2",
                           claim="abstract statistic: default-class coverage decay "
                                 "over the model x regime x alpha lattice"
                                 + (" (seed-extended)" if with_seed else ""))
    gsrc = space.add_source(WS / "code/run_creditshift_gse.py", alias="bench")
    if with_seed:
        msrc = space.add_source(WS / "code/run_multiseed_ci.py", alias="multiseed")
    space.add_dimension("D_model", comparison_literals(gsrc, "kind"))
    if with_seed:
        space.add_dimension("D_regime", module_literal(gsrc, "TEST_REGIMES"),
                            module_literal(msrc, "TEST_REGIMES"))
    else:
        space.add_dimension("D_regime", module_literal(gsrc, "TEST_REGIMES"))
    space.add_dimension("D_alpha", module_literal(gsrc, "ALPHAS"))
    if with_seed:
        seed_anchor = keyword_literals(msrc, "default", func="add_argument")
        space.add_dimension("D_seed", data_derived(
            lambda: MS["seeds"], seed_anchor,
            note="seed levels 0..N-1 as executed and shipped in "
                 "results/creditshift_multiseed.json['seeds'] (--seeds default 6)"))
    for key, why in DISMISSALS.items():
        space.dismiss(key, why)
    space.build()
    return space


def stat_decay_A(cell):
    """d_cov_default = cov(control) - cov(regime), from the shipped SEED=0 JSON."""
    return GSE["decay"][cell["D_model"]][cell["D_regime"]]["by_alpha"][
        str(cell["D_alpha"])]["d_cov_default"]


def stat_cov_A(cell):
    """Default-class coverage LEVEL in the regime cell, SEED=0 JSON."""
    return GSE["suite"][cell["D_model"]][cell["D_regime"]]["by_alpha"][
        str(cell["D_alpha"])]["cov_default"]


def stat_decay_B(cell):
    s, m = cell["D_seed"], cell["D_model"]
    r, a = cell["D_regime"], cell["D_alpha"]
    if s == 0:
        return GSE["decay"][m][r]["by_alpha"][str(a)]["d_cov_default"]
    if m == "gbm" and a == 0.1:
        ps = MS["per_seed"][str(s)]
        return ps["pre_gfc_control"] - ps[r]
    raise SkipCell("never computed by the paper: the multiseed companion refits "
                   "only the gbm at alpha 0.1 (a star arm through the seed "
                   "dimension)")


def slab(values, alpha):
    """Extremes over the published alpha slab of an evaluated value dict."""
    sub = {c: v for c, v in values.items() if c["D_alpha"] == alpha}
    lo = min(sub, key=lambda c: sub[c]); hi = max(sub, key=lambda c: sub[c])
    return {"min": sub[lo], "min_cell": lo.label(),
            "max": sub[hi], "max_cell": hi.label(), "n": len(sub)}


out = {"tool": "candidate_space.py", "paper": "UK-M2",
       "published_bounds": PUB, "spaces": {}}

# ---------------------------------------------------------------- SPACE A ---
print("=" * 78)
print("SPACE A: the suite's own product, SEED=0 reference run")
print("=" * 78)
A = build_space(with_seed=False)
print(A.summary())
resA = A.extremes(stat_decay_A)
base = Cell({"D_model": "gbm", "D_regime": "gfc", "D_alpha": 0.1})
print()
print(resA.report(title="A: default-class coverage DECAY (proportion; x100 = pp)",
                  direction="min", base_cell=base))
slabA = slab(resA.values, 0.1)
print(f"\n  published alpha=0.1 slab range  [{slabA['min']:.4f}, {slabA['max']:.4f}] "
      f"over {slabA['n']} cells")
print(f"      slab min cell: {slabA['min_cell']}\n      slab max cell: {slabA['max_cell']}")
n_nonpos = sum(1 for v in resA.values.values() if v <= 0)
print(f"  cells with decay <= 0 (universality of degradation): {n_nonpos} of "
      f"{resA.n_evaluated}")

resA_cov = A.extremes(stat_cov_A)
print()
print(resA_cov.report(title="A: default-class coverage LEVEL in the regime cell",
                      direction="min", base_cell=base))
slabA_cov = slab(resA_cov.values, 0.1)
print(f"\n  published alpha=0.1 slab floor  {slabA_cov['min']:.4f} at {slabA_cov['min_cell']}")

out["spaces"]["A"] = {
    "space": A.to_json(),
    "decay": resA.to_json(base_cell=base),
    "decay_alpha01_slab": slabA,
    "decay_n_cells_nonpositive": n_nonpos,
    "cov_level": resA_cov.to_json(base_cell=base),
    "cov_level_alpha01_slab": slabA_cov,
}

# ---------------------------------------------------------------- SPACE B ---
print()
print("=" * 78)
print("SPACE B: + the paper's own seed dimension (multiseed companion)")
print("=" * 78)
B = build_space(with_seed=True)
print(B.summary())

# Cross-check first: the multiseed seed-0 gbm row must reproduce the reference
# run exactly (the companion's stated design property).
xchk = []
for r in GSE["oot_regimes"]:
    a = MS["per_seed"]["0"]["pre_gfc_control"] - MS["per_seed"]["0"][r]
    b = GSE["decay"]["gbm"][r]["by_alpha"]["0.1"]["d_cov_default"]
    xchk.append({"regime": r, "multiseed_seed0": a, "reference": b,
                 "abs_diff": abs(a - b)})
worst = max(x["abs_diff"] for x in xchk)
print(f"\n  seed-0 cross-check (multiseed vs reference), worst |diff| = {worst:.2e}"
      + ("  [OK]" if worst < 1e-12 else "  [MISMATCH]"))

print()
try:
    resB = B.extremes(stat_decay_B)
    print(resB.report(title="B: decay over the seed-extended product",
                      direction="min"))
    out["spaces"]["B"] = {"space": B.to_json(), "decay": resB.to_json()}
except CoverageError as e:
    print("COVERAGE REFUSAL (the tool refuses extremes over a fraction of the space):")
    print(f"  {e}")
    out["spaces"]["B"] = {"space": B.to_json(), "coverage_refusal": str(e)}

# The gbm stratum is the only slice the paper's artefacts populate across
# seeds; evaluate it with the model as stratum so the refusal above is not the
# last word on what the shipped data CAN bound.
print()
print("B': same grid with D_model as stratum (per-model seed envelopes)")
Bs = CandidateSpace(paper="UK-M2", claim="seed-extended decay, per-model strata")
gsrc = Bs.add_source(WS / "code/run_creditshift_gse.py", alias="bench")
msrc = Bs.add_source(WS / "code/run_multiseed_ci.py", alias="multiseed")
Bs.add_dimension("D_model", comparison_literals(gsrc, "kind"), role="stratum")
Bs.add_dimension("D_regime", module_literal(gsrc, "TEST_REGIMES"),
                 module_literal(msrc, "TEST_REGIMES"))
Bs.add_dimension("D_alpha", module_literal(gsrc, "ALPHAS"))
seed_anchor = keyword_literals(msrc, "default", func="add_argument")
Bs.add_dimension("D_seed", data_derived(
    lambda: MS["seeds"], seed_anchor,
    note="seed levels 0..N-1 as executed and shipped in "
         "results/creditshift_multiseed.json['seeds'] (--seeds default 6)"))
for key, why in DISMISSALS.items():
    Bs.dismiss(key, why)
Bs.build()
per_stratum = Bs.extremes_by_stratum(stat_decay_B)
out["spaces"]["B_strata"] = {}
for st, res in per_stratum.items():
    print()
    print(res.report(title=f"B' stratum {st.label()}", direction="min"))
    out["spaces"]["B_strata"][st.label()] = res.to_json()
evaluated = {st["D_model"] for st in per_stratum}
missing = [m for m in GSE["zoo"] if m not in evaluated]
print(f"\n  strata the shipped artefacts CANNOT bound (CoverageError): {missing}")
out["spaces"]["B_strata_unboundable"] = missing

# Per-seed paired gbm decays at alpha 0.1, printed in full for the report table.
print("\n  gbm paired decay by seed x regime (alpha 0.1), from the shipped JSONs:")
rows = []
for s in MS["seeds"]:
    ps = MS["per_seed"][str(s)]
    for r in GSE["oot_regimes"]:
        rows.append({"seed": s, "regime": r,
                     "decay": ps["pre_gfc_control"] - ps[r]})
for row in rows:
    print(f"    seed={row['seed']} {row['regime']:18s} {row['decay']:+.4f}")
out["gbm_seed_decays_alpha01"] = rows
out["seed0_crosscheck"] = xchk

# ------------------------------------------------------------- COMPARISON ---
print()
print("=" * 78)
print("COMPARISON AGAINST THE PUBLISHED BOUNDS")
print("=" * 78)
tmA_lo, tmA_hi = resA.min_value * 100, resA.max_value * 100
print(f"  published decay range: [{PUB['decay_lo_pp']:.1f}, {PUB['decay_hi_pp']:.1f}] pp "
      f"({PUB['decay_lo_cell']} .. {PUB['decay_hi_cell']})")
print(f"  SPACE A true range:    [{tmA_lo:.2f}, {tmA_hi:.2f}] pp "
      f"({resA.min_cell.label()} .. {resA.max_cell.label()})")
bmin = min(r["decay"] for r in rows); bmin_row = min(rows, key=lambda r: r["decay"])
print(f"  SPACE B computed-cell minimum: {bmin*100:.2f} pp "
      f"(gbm | {bmin_row['regime']} | alpha 0.1 | seed {bmin_row['seed']})")
print(f"  published coverage floor: {PUB['cov_floor']} ({PUB['cov_floor_cell']})")
print(f"  SPACE A true floor:       {resA_cov.min_value:.4f} at {resA_cov.min_cell.label()}")
out["comparison"] = {
    "published_decay_pp": [PUB["decay_lo_pp"], PUB["decay_hi_pp"]],
    "spaceA_true_decay_pp": [tmA_lo, tmA_hi],
    "spaceA_min_cell": resA.min_cell.label(),
    "spaceA_max_cell": resA.max_cell.label(),
    "spaceB_computed_min_decay_pp": bmin * 100,
    "spaceB_min_cell": f"gbm|{bmin_row['regime']}|0.1|seed{bmin_row['seed']}",
    "published_cov_floor": PUB["cov_floor"],
    "spaceA_true_cov_floor": resA_cov.min_value,
    "spaceA_cov_floor_cell": resA_cov.min_cell.label(),
}

with open(WS / "code/v2/_a8_envelope.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print("\nwrote code/v2/_a8_envelope.json")
