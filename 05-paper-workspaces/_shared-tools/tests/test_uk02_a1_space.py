#!/usr/bin/env python3
"""candidate_space.py against UK-2 A1, a space small enough to count by hand.

UK-2's A1 asks whether `cap_squeeze_gbp` beats price-level covariates on the
paper's own AIC criterion. The pipeline
(`UK02-supplier-failure/code/v2/a1_price_level_race.py`) varies four things:

    offset      for off  in ["active_suppliers_soq", "active_suppliers"]     2
    sample      for samp in ["full", "cap_era"]                              2
    covariate   LEVEL = [gas, elec, market cost, spark, cap wholesale]       5
    dummy       for wd  in (True, False)                                     2

HAND COUNT, done independently of the module:
    product      2 x 2 x 5 x 2                                      =  40
    inadmissible cap-era cells carrying the dummy: 2 x 1 x 5 x 1    = -10
    ADMISSIBLE                                                      =  30

The exclusion is an impossibility, not a preference: on the cap-era subsample
`cap_in_force` is identically 1, so the dummy column duplicates the intercept
and the design matrix is singular. The pipeline's own `race()` docstring records
this and drops the constant column there, which makes with_dummy=True and
with_dummy=False the SAME specification rather than two.

The statistic is the paper's real one, refitted here:
    dAIC(cell) = AIC(covariate) - AIC(cap_squeeze_gbp), same cell, matched
                 parameter count.
A1 SURVIVES only if dAIC > 2.0 everywhere.

Run:
  _shared-credit-data/.venv/bin/python _shared-tools/tests/test_uk02_a1_space.py
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

UK02 = HERE.parents[1] / "UK02-supplier-failure"
V2 = UK02 / "code" / "v2"
sys.path.insert(0, str(V2))

from candidate_space import (  # noqa: E402
    CandidateSpace, Cell, for_loop_levels, module_literal,
)

HAND_PRODUCT = 40
HAND_ADMISSIBLE = 30


def build():
    space = CandidateSpace(paper="UK-2", claim="A1 dAIC price-level race")
    a1 = space.add_source(V2 / "a1_price_level_race.py", alias="a1")

    space.add_dimension("D_offset", for_loop_levels(a1, target="off"))
    space.add_dimension("D_sample", for_loop_levels(a1, target="samp"))
    space.add_dimension("D_covariate", module_literal(a1, "LEVEL"))
    space.add_dimension("D_dummy", for_loop_levels(a1, target="wd"))

    space.exclude_when(
        "cap_era_dummy_is_singular",
        lambda c: c["D_sample"] == "cap_era" and c["D_dummy"] is True,
        kind="degenerate",
        reason="on the cap-era subsample cap_in_force is identically 1, so the "
               "dummy column duplicates the intercept and the design matrix is "
               "singular. The pipeline drops the constant column there, which "
               "makes with_dummy True and False one specification, not two.")

    # every other varying construct the audit finds in this file
    F = "a1_price_level_race.py"
    space.dismiss(
        "name:BACKWARD",
        "backward-looking momentum gaps. The registered A1 condition is a race "
        "against price LEVELS; the momentum family is a different comparison, "
        "adjudicated by the paper's A2, and is not a level of this dimension.")
    space.dismiss(
        "name:PURE_LEVEL",
        "the three level covariates carrying no cap allowance: a SUBSET of "
        "LEVEL, which D_covariate enumerates in full. Ranging over all five is "
        "the wider space, so nothing is lost by claiming LEVEL instead.")
    space.dismiss(
        "name:COVS",
        "LEVEL + BACKWARD + the margin itself, the full column vocabulary the "
        "file standardises. The margin is the comparator, not a rival covariate, "
        "and BACKWARD is dismissed above; D_covariate is the racing family.")
    space.dismiss(
        f"{F}:114",
        "the two control data-generating processes, run before adjudication to "
        "show the test returns OVERTURNED and SURVIVES when it should. These "
        "are validation runs, not specifications of the estimate.")
    space.dismiss(
        f"{F}:71",
        "the same True/False dummy switch as D_dummy, at its second loop site "
        "in verdict(); one dimension, two sites.")
    space.dismiss(
        "name:PRIMARY",
        "the base cell the paper reports from: one point of D_offset x "
        "D_sample, both already enumerated. This module exists so that base "
        "cell is not mistaken for the space.")
    space.dismiss(
        f"{F}:117",
        "the 2,000 simulation draws of the control battery. Monte Carlo "
        "replicates of one specification, not levels of a dimension.")
    return space


def main():
    space = build().build()
    print(space.summary())

    counts = space.counts()
    print("\n" + "=" * 78)
    print("CHECK AGAINST AN INDEPENDENT HAND COUNT")
    print("=" * 78)
    print(f"  hand:   2 offsets x 2 samples x 5 covariates x 2 dummy "
          f"= {HAND_PRODUCT} product cells")
    print(f"          less cap-era x dummy: 2 x 1 x 5 x 1 = 10 inadmissible")
    print(f"          = {HAND_ADMISSIBLE} admissible")
    print(f"  module: {counts['n_product']} product, "
          f"{counts['n_admissible']} admissible, "
          f"{counts['n_inadmissible']} inadmissible")
    assert counts["n_product"] == HAND_PRODUCT, counts
    assert counts["n_admissible"] == HAND_ADMISSIBLE, counts
    assert counts["n_inadmissible"] == HAND_PRODUCT - HAND_ADMISSIBLE
    print("  ok: the module agrees with the hand count")

    # every inadmissible cell must be cap-era with the dummy on, and must carry
    # the rule and reason that excluded it
    for e in space.exclusions():
        assert e["cell"]["D_sample"] == "cap_era" and e["cell"]["D_dummy"] is True
        assert e["kind"] == "degenerate" and len(e["reason"]) > 25
    print(f"  ok: all {counts['n_inadmissible']} exclusions carry a rule, a "
          f"kind and a reason")

    # ---- the real statistic ------------------------------------------------
    from common import load_census, pois_fit, zscore                # noqa: E402

    d = load_census()
    w = d.copy()
    MARGIN = "cap_squeeze_gbp"
    w["cap_wholesale_gbp"] = w["cap_wholesale_gbp"].fillna(0.0)
    w[MARGIN] = w[MARGIN].fillna(0.0)
    Y = w["failures_domestic"].to_numpy(float)
    Z = {c: zscore(w[c].to_numpy(float))
         for c in list(module_literal(
             space.sources[0], "LEVEL").levels) + [MARGIN]}

    def aic(cov, off, samp, wd):
        m = (np.ones(len(w), bool) if samp == "full"
             else (w["cap_in_force"] == 1).to_numpy())
        logoff = np.log(w.loc[m, off].to_numpy(float))
        dcol = w.loc[m, "cap_in_force"].to_numpy(float)
        extra = [dcol] if (wd and dcol.std() > 0) else []
        X = np.column_stack([np.ones(m.sum()), Z[cov][m]] + extra)
        return pois_fit(X, Y[m], logoff, want_se=False)["aic"]

    def dAIC(cell):
        a = aic(cell["D_covariate"], cell["D_offset"], cell["D_sample"],
                cell["D_dummy"])
        b = aic(MARGIN, cell["D_offset"], cell["D_sample"], cell["D_dummy"])
        if not (np.isfinite(a) and np.isfinite(b)):
            return None
        return float(a - b)

    res = space.extremes(dAIC)
    base = Cell({"D_offset": "active_suppliers_soq", "D_sample": "full",
                 "D_covariate": "gas_gbp_mwh", "D_dummy": True})
    print("\n" + "=" * 78)
    print("THE REAL A1 STATISTIC OVER THE DERIVED SPACE")
    print("=" * 78)
    print(res.report(title="dAIC = AIC(price-level covariate) - AIC(cap squeeze)",
                     direction="min", base_cell=base))
    assert res.n_evaluated == HAND_ADMISSIBLE

    lf, cell = res.least_favourable("min")
    verdict = ("OVERTURNED" if lf <= 0.0
               else "WEAKENED" if lf <= 2.0 else "SURVIVES")
    print(f"\n  A1 on the registered thresholds, read off the FULL space:")
    print(f"      least-favourable dAIC = {lf:.3f}  ->  {verdict}")
    print(f"      winning cell: {cell.label()}")
    sc = res.star_comparison(base)
    star_verdict = ("OVERTURNED" if sc["star_min"] <= 0.0
                    else "WEAKENED" if sc["star_min"] <= 2.0 else "SURVIVES")
    print(f"  the one-at-a-time star through the base cell would have reported:")
    print(f"      least-favourable dAIC = {sc['star_min']:.3f}  ->  {star_verdict}")
    print(f"      touching {sc['n_star_cells_evaluated']} of "
          f"{res.n_evaluated} cells")
    if verdict != star_verdict:
        print(f"  *** the star and the product space give DIFFERENT verdicts "
              f"({star_verdict} vs {verdict})")

    for c in res.claims():
        assert c["winning_cell_label"], "a claim without a winning cell"
    print("\nRESULT: derived space matches the hand count "
          f"({HAND_ADMISSIBLE} admissible), and every reported extreme carries "
          "its winning cell.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
