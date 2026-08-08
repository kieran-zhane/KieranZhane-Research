"""UK-M4 envelope check: the abstract's positive bound against the full derived space.

The abstract's sole positive result asserts a 0->1 discrimination range with
published endpoints 0.745 and 0.843, quantified over every family and every
regime (attack A3: OVERTURNED as registered; this check measures the envelope).
The quantifier is family x regime; the published endpoints are read off Table 4,
which prints two of the three families and five of the six regimes (ten of the
eighteen asserted cells).

This script derives the full product space from the paper's own pipeline source
(code/03_calibration_gse.py) with the shared, validated candidate_space.py -- no
hand-written level list -- and evaluates the abstract's statistic (AUC of the
0->1 transition) over every admissible cell, twice:

  S1  the paper's own released output, results/calibration_by_regime.json
      (AUC on the pipeline's uniform-random reservoir subsample of the cell);
  S2  the v2 rebuild's full-cell AUC, results/v2_results.json A3 grid
      (every row the pipeline scores, binned sufficient statistic, ~1e-5).

Output: results/envelope_check.json + a printed report. Read-only on the paper's
stored results; nothing is refitted, nothing over 1 MB is written.
SEED-free: every input is deterministic stored output.
"""

import json
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[2]          # UKM4-mortgage-multistate/
SHARED = WS.parent / "_shared-tools"
sys.path.insert(0, str(SHARED))

from candidate_space import CandidateSpace, module_literal, assigned_subscript_keys

PIPELINE = WS / "code" / "03_calibration_gse.py"
SHIPPED = WS / "results" / "calibration_by_regime.json"
V2 = WS / "results" / "v2_results.json"
OUT = WS / "results" / "envelope_check.json"

PUBLISHED_LO, PUBLISHED_HI = 0.745, 0.843          # abstract, 5.3, 5.5, conclusion
# Table 4 prints, for the 0->1 transition, the multinomial and boosted rows only
# and omits the post regime column entirely.
PRINTED_FAMILIES = ("mnl_hazard", "gbm")
PRINTED_REGIMES = ("calm_control", "gfc", "post_gfc", "covid", "rate_shock")

# ---------------------------------------------------------------- derive space
space = CandidateSpace(
    paper="UK-M4",
    claim="abstract: 0->1 discrimination range published as [0.745, 0.843], "
          "asserted over every family and every regime (AUC envelope)")
src = space.add_source(PIPELINE, alias="calib")

space.add_dimension("D_family", assigned_subscript_keys(src, container="models"))
space.add_dimension("D_regime", module_literal(src, "REGIMES"))
space.add_dimension(
    "D_transition",
    module_literal(src, "TRANSITIONS").select(
        lambda v: tuple(v) == (0, 1),
        why="the claim under test is the abstract's discrimination range, which "
            "is asserted for the current-to-early-delinquency transition (0,1); "
            "the other nine transitions carry separate claims adjudicated by "
            "attacks A5 and A6"))

# Constructs the audit finds that are not specification dimensions of this claim.
space.dismiss("name:NUMS",
              "the ten origination covariates enter jointly as one fixed design "
              "matrix shared by all three families (Section 4.1: 'All three "
              "consume an identical design matrix'); the pipeline never varies "
              "the covariate set")
space.dismiss("name:COLS",
              "IO column list for the parquet reader; a schema, not a "
              "specification choice")
space.dismiss("name:out",
              "the output JSON container assembled at the end of the run; it "
              "collects results and varies nothing")
space.dismiss("levels:a36b1f2c3f",
              "`for k in (1, 2, 3)` builds the three from-state indicator "
              "columns of the one shared design matrix; the three values are "
              "used jointly in every specification, not as alternatives")
for key, why in [
    ("kw:max_iter", "per-family convergence budgets (300/200/40), each bound to "
                    "one family; the D_family dimension carries the estimator "
                    "choice and no budget is varied within a family"),
    ("kw:axis", "numpy reduction mechanics in feature standardisation, not a "
                "modelling choice"),
]:
    try:
        space.dismiss(key, why)
    except Exception:
        pass

try:
    space.build()
except Exception as e:
    # Loud failure: print what the audit found, then dismiss nothing silently.
    print("BUILD REFUSED:\n", e)
    raise

print(space.summary())

# ---------------------------------------------------------------- statistics
with open(SHIPPED) as f:
    shipped = json.load(f)["models"]
with open(V2) as f:
    v2grid = json.load(f)["A3"]["grid"]


def key_t(cell):
    f, t = cell["D_transition"]
    return f"{f}->{t}"


def s1_shipped_auc(cell):
    """The paper's own released per-cell AUC (reservoir subsample)."""
    return shipped[cell["D_family"]][cell["D_regime"]][key_t(cell)]["auc"]


def s2_fullcell_auc(cell):
    """AUC on every row the pipeline scores for the cell (v2 rebuild)."""
    return v2grid[f"{cell['D_family']}|{cell['D_regime']}"]["auc"]


res1 = space.extremes(s1_shipped_auc)
res2 = space.extremes(s2_fullcell_auc)

# ------------------------------------------------- published-subset comparison
def subset_range(stat):
    vals = {}
    for c in space.cells:
        if c["D_family"] in PRINTED_FAMILIES and c["D_regime"] in PRINTED_REGIMES:
            vals[c.label()] = stat(c)
    lo_c = min(vals, key=vals.get)
    hi_c = max(vals, key=vals.get)
    return {"n_cells": len(vals), "min": vals[lo_c], "min_cell": lo_c,
            "max": vals[hi_c], "max_cell": hi_c}


def violations(stat):
    """Cells outside the published range once rounded to the paper's 3 dp."""
    out = []
    for c in space.cells:
        v = round(stat(c), 3)
        if v < PUBLISHED_LO or v > PUBLISHED_HI:
            out.append({"cell": c.label(), "auc_3dp": v, "auc": stat(c),
                        "side": "below" if v < PUBLISHED_LO else "above",
                        "printed_in_table4": (c["D_family"] in PRINTED_FAMILIES
                                              and c["D_regime"] in PRINTED_REGIMES)})
    return out


report = {
    "paper": "UK-M4",
    "claim": "abstract positive result: 0->1 AUC in [0.745, 0.843] for every "
             "family across every regime",
    "published_bound": [PUBLISHED_LO, PUBLISHED_HI],
    "published_bound_sites": ["abstract", "section 5.3", "section 5.5",
                              "conclusion"],
    "space": space.to_json(),
    "n_cells": {"product": space.counts()["n_product"],
                "admissible": space.counts()["n_admissible"],
                "evaluated_S1": res1.n_evaluated,
                "evaluated_S2": res2.n_evaluated,
                "printed_in_table4": 10},
    "S1_shipped_reservoir_auc": {
        "source": str(SHIPPED.relative_to(WS)),
        "claims": res1.claims(),
        "published_subset": subset_range(s1_shipped_auc),
        "violations_of_published_bound": violations(s1_shipped_auc),
        "grid": {c.label(): s1_shipped_auc(c) for c in space.cells},
    },
    "S2_fullcell_auc": {
        "source": str(V2.relative_to(WS)) + " (A3 grid, v2 rebuild)",
        "claims": res2.claims(),
        "published_subset": subset_range(s2_fullcell_auc),
        "violations_of_published_bound": violations(s2_fullcell_auc),
        "grid": {c.label(): s2_fullcell_auc(c) for c in space.cells},
        "winning_cell_boot95": {
            "min": v2grid[f"{res2.min_cell['D_family']}|{res2.min_cell['D_regime']}"]["boot95"],
            "max": v2grid[f"{res2.max_cell['D_family']}|{res2.max_cell['D_regime']}"]["boot95"],
        },
    },
}

with open(OUT, "w") as f:
    json.dump(report, f, indent=1)

print("\n" + "=" * 78)
print("ENVELOPE against the published bound [%.3f, %.3f]" % (PUBLISHED_LO, PUBLISHED_HI))
for tag, res in [("S1 shipped-output (reservoir) AUC", res1),
                 ("S2 full-cell AUC (v2 rebuild)  ", res2)]:
    print(f"\n{tag}: {res.n_evaluated} of {res.n_admissible} admissible cells")
    print(f"  true min {res.min_value:.4f} at {res.min_cell.label()}")
    print(f"  true max {res.max_value:.4f} at {res.max_cell.label()}")
print("\nPublished-subset check (the ten Table 4 cells):")
for tag, stat in [("S1", s1_shipped_auc), ("S2", s2_fullcell_auc)]:
    sr = subset_range(stat)
    print(f"  {tag}: min {sr['min']:.4f} ({sr['min_cell']}), "
          f"max {sr['max']:.4f} ({sr['max_cell']})")
print(f"\nwrote {OUT}")
