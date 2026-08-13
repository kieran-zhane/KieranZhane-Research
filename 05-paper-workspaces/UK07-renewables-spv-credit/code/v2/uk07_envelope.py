"""UK-7 envelope check: true extremes of the abstract's AR3 deferral premium
over the full product space derived from the paper's own analysis code.

REBUILT 2026-08-13.  `attacks/ENVELOPE-CHECK.md` (Part 2, run 2026-08-07) cites
a working script of this name that lived in a session scratchpad and was never
committed, so the recorded extremes could not be re-run by anyone.  This file
reconstructs the space from ENVELOPE-CHECK.md section 2.1 and from the same
source the original was derived from, and re-measures it.  Every path resolves
relative to this file; there is no scratch state.

The space, exactly as section 2.1 records it:

  D_window (6) x D_carve_out (3) x D_price_series (3) x D_indexation (5)
  x D_attribution (4) x D_quantity (2) = 2,160 product cells,

all six read off `code/v2/a2_premium_factorial.py` by the shared enumerator's
extractors, which refuse a hand-written level list.  One admissibility rule of
kind `not_published` removes the 1,080 `divide_by_2_MW_to_MWh` cells: that
level requires B1610 `quantity` to be average power in MW, which the Elexon
Insights stream does not publish, and Part 1 of ENVELOPE-CHECK pins the field
as energy in MWh per settlement period from the data's own ceiling.  1,080
admissible cells remain.

The statistic in every cell is the abstract's quantity, the AR3 vintage total
deferral premium in GBP m, computed by `a2_premium_factorial.grid()` -- the
paper's own factorial evaluator, not a re-implementation.  Metered volume is
read from `data/raw/elexon_b1610_ar3.csv` through `common.load_b1610()`, whose
`q` is the raw field, so the unit convention enters only as D_quantity and no
halved intermediate is used as an input.

SEED = 0 (no randomness anywhere in the grid).  Single process.
Writes `code/v2/_envelope.json`.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
UK07 = HERE.parents[1]
WS = UK07.parent
sys.path.insert(0, str(WS / "_shared-tools"))
sys.path.insert(0, str(HERE))

from candidate_space import (CandidateSpace, Cell, module_literal)   # noqa: E402
import a2_premium_factorial as A2                                    # noqa: E402
from common import (AR3_PROJECTS, PROC, SEED, jdump, load_b1610,     # noqa: E402
                    load_imrp_sp, load_indexation, load_mid_sp,
                    load_register)

t0 = time.time()

# The paper's own published cell: the deferral window opens on 1 April of the
# scheduled delivery year (code/03_analysis.py ar3_deferral_premium sets
# dy_start that way and keeps date >= dy_start), no carve-out, hourly IMRP,
# median CPI factor, contracted-over-nameplate attribution.  The unit level is
# the corrected one: code/02_clean.py now carries mwh = quantity.
BASE = {"D_window": "delivery_year_start",
        "D_carve_out": "none",
        "D_price_series": "imrp_hourly",
        "D_indexation": "median",
        "D_attribution": "contracted_over_repd_nameplate",
        "D_quantity": "no_divide_MWh_per_SP"}

# --------------------------------------------------------------------------- #
# 1.  Evaluate the paper's own factorial once, on the real register
# --------------------------------------------------------------------------- #
print("building the panels from the paper's own loaders ...", flush=True)
b = load_b1610()
reg = load_register()
ph = A2.plant_hour_panel(b)
prices = A2.build_price_panel(load_imrp_sp(), load_mid_sp())
idx = A2.build_index_paths(load_indexation())
wins = A2.window_starts(reg, ph)
G = A2.grid(ph, prices, idx, wins, AR3_PROJECTS, A2.ATTRIB)
print(f"  {len(G)} product cells evaluated in {time.time()-t0:.0f}s", flush=True)

KEY = ["window", "carve_out", "price_series", "indexation", "attribution",
       "quantity"]
LOOK = G.set_index(KEY)["premium_GBPm"].to_dict()


def premium(cell) -> float:
    return float(LOOK[(cell["D_window"], cell["D_carve_out"],
                       cell["D_price_series"], cell["D_indexation"],
                       cell["D_attribution"], cell["D_quantity"])])


# --------------------------------------------------------------------------- #
# 2.  Reproduce the pipeline's stored result BEFORE enumerating anything
# --------------------------------------------------------------------------- #
stored = pd.read_csv(PROC / "analysis" / "ar3_premium_by_plant.csv")
stored_total = float(stored["premium_GBPm"].sum())
base_value = premium(Cell(BASE))
delta = abs(base_value - stored_total)
print("\nreproduction of the paper's published base cell:")
print(f"  data/processed/analysis/ar3_premium_by_plant.csv  total {stored_total:.8f}")
print(f"  this envelope's statistic at the base cell        {base_value:.8f}")
print(f"  |difference| {delta:.3e}")
if delta > 5e-7:
    raise SystemExit(
        "STOP: the statistic does not reproduce the pipeline's stored result to "
        "six decimal places. The statistic is wrong, not the paper; do not "
        "publish an envelope that cannot be tied to the pipeline.")
print("  reproduced to better than 1e-6; proceeding to enumerate.")

# The three further published arms, for the record (same convention).
arms = {
    "base": base_value,
    "carve_out_six_hour_rule": premium(Cell(dict(BASE, D_carve_out="zero_ge6h_episodes"))),
    "full_window_earliest_metered": premium(Cell(dict(BASE, D_window="earliest_metered"))),
    "unity_attribution": premium(Cell(dict(BASE, D_attribution="unity"))),
}
halved = {k: v / 2.0 for k, v in arms.items()}
print("\n  published arms, corrected unit / the paper's own halved unit:")
for k in arms:
    print(f"    {k:<30} {arms[k]:10.4f}  /  {halved[k]:9.4f}")

# --------------------------------------------------------------------------- #
# 3.  The derived space
# --------------------------------------------------------------------------- #
print("\nderiving the candidate space from the pipeline source ...")
sp = CandidateSpace(
    paper="UK-7",
    # The bound quoted here is WITHDRAWN. It is named so the run records which
    # published claim it was testing, which is the point of the comparison.
    claim="AR3 vintage deferral premium in GBP m against the withdrawn "
          "published bound '40.5 to 66.4 m'")
a2 = sp.add_source(HERE / "a2_premium_factorial.py", alias="a2")
cm = sp.add_source(HERE / "common.py", alias="common")

sp.add_dimension("D_window", module_literal(a2, "WINDOWS"))
sp.add_dimension("D_carve_out", module_literal(a2, "CARVE"))
sp.add_dimension("D_price_series", module_literal(a2, "PRICE_SERIES"))
sp.add_dimension("D_indexation", module_literal(a2, "IDX_EST"))
sp.add_dimension("D_attribution", module_literal(a2, "ATTRIB"))
sp.add_dimension("D_quantity", module_literal(a2, "QCONV"))

sp.exclude_when(
    "divide_by_2_requires_a_field_the_source_does_not_publish",
    lambda c: c["D_quantity"] == "divide_by_2_MW_to_MWh",
    kind="not_published",
    reason="the divide-by-2 level requires B1610 `quantity` to be average power "
           "in MW over the settlement period. The Elexon Insights B1610 stream "
           "does not publish that quantity: the field is metered energy in MWh "
           "per half-hour settlement period, pinned by the data's own ceiling "
           "(Seagreen's plant-level simultaneous maximum is 536.27 raw units "
           "against the 537.5 MWh a 1,075 MW plant exports in half an hour, "
           "with zero periods above it in four years, and three per-BMU maxima "
           "sit at 0.95 to 0.98 of generationCapacity x 0.5). See "
           "attacks/ENVELOPE-CHECK.md Part 1.3.")

# ---- the 13 varying constructs the audit surfaces, each judged ------------- #
sp.dismiss("levels:5253d6a166",
           "the two anchorings of the synthetic claim-TRUE control's raw field "
           "(q as MW per SP at 200/h, q as MWh per SP at 100/h); a control "
           "harness that never touches the real register, run so the control's "
           "outcome cannot be an artefact of which convention the synthetic is "
           "written in")
sp.dismiss("levels:b1318830b2",
           "the 24 hours of a day inside synth_true_control's calendar builder; "
           "an index over the synthetic control's own clock, not a level of "
           "anything the premium reads")
sp.dismiss("name:AR3_PROJECTS",
           "the four AR3 plants are the aggregation index the vintage total "
           "sums over, that is the estimand's own definition, not a "
           "specification choice; dropping a plant names a different vintage")
sp.dismiss("kw:strike_2012",
           "the awarded 2012-real strike prices of the four plants, read from "
           "the auction outcomes and verified against "
           "lccc_auction_outcomes.csv; data, not a specification")
sp.dismiss("kw:delivery_year",
           "the scheduled delivery year of each contract, a register fact that "
           "the D_window dimension consumes rather than varies")
sp.dismiss("kw:contract_MW",
           "the contracted capacity of each plant; the numerator of the "
           "attribution share, whose choices are the D_attribution levels")
sp.dismiss("kw:nameplate_MW",
           "the REPD nameplate of each plant; the denominator of the "
           "attribution share, whose choices are the D_attribution levels")
sp.dismiss("kw:repd_status",
           "the REPD build status label of each plant; carried for reporting "
           "and the Operational-plant selection of Part 1, entering no formula "
           "of the premium")
sp.dismiss("kw:columns",
           "pandas rename() target names for the price panel columns; naming, "
           "not a specification")
sp.dismiss("kw:on",
           "the merge keys joining the price and index panels to the plant-hour "
           "panel; plumbing, not a level")
sp.dismiss("kw:how",
           "the pandas merge join type; plumbing, not a level")
sp.dismiss("kw:subset",
           "the dropna and drop_duplicates subsets in the indexation build; "
           "plumbing, not a level")
sp.dismiss("kw:parse_dates",
           "the pandas date-parsing column list in the CSV loaders; plumbing, "
           "not a level")
sp.build()
print(sp.summary())

# --------------------------------------------------------------------------- #
# 4.  Extremes
# --------------------------------------------------------------------------- #
res = sp.extremes(premium)
base_cell = Cell(BASE)
print()
print(res.report(title="UK-7  AR3 vintage deferral premium over the derived space",
                 direction="min", base_cell=base_cell))

vals = sorted(res.values.values())
n = len(vals)
below = sum(1 for v in vals if v < base_value)
q = {"q25": float(pd.Series(vals).quantile(0.25)),
     "median": float(pd.Series(vals).median()),
     "q75": float(pd.Series(vals).quantile(0.75)),
     "p95": float(pd.Series(vals).quantile(0.95))}
print(f"\n  distribution over the {n} admissible cells: "
      f"q25 {q['q25']:.2f}, median {q['median']:.2f}, q75 {q['q75']:.2f}, "
      f"p95 {q['p95']:.2f}")
print(f"  the corrected base cell {base_value:.4f} sits at the "
      f"{100.0*below/n:.0f}th percentile of its own admissible space")

# per-window structure, and the floor once the empty-window cells are removed
per_window = {}
for c, v in res.values.items():
    per_window.setdefault(c["D_window"], []).append(v)
print("\n  per-window structure of the admissible space (GBP m):")
for w in A2.WINDOWS:
    if w in per_window:
        print(f"    {w:<26} {min(per_window[w]):9.2f}  {max(per_window[w]):9.2f}")

nonempty = {c: v for c, v in res.values.items()
            if c["D_window"] != "register_expected_start"}
floor_cell = min(nonempty, key=lambda c: nonempty[c])
print(f"\n  excluding the {n - len(nonempty)} register_expected_start cells "
      f"(window empty by construction, premium exactly zero), the floor is "
      f"{nonempty[floor_cell]:.4f} at {floor_cell.label()}")

# against the published bound, in the paper's own halved units too
PUB_LO, PUB_HI = 40.5, 66.4
inside = sum(1 for v in vals if PUB_LO <= v <= PUB_HI)
above = sum(1 for v in vals if v > PUB_HI)
under = sum(1 for v in vals if v < PUB_LO)
full_halved = [v * f for v in vals for f in (1.0,)] + [
    float(x) / 2.0 for x in G["premium_GBPm"]]
# The bound printed below is WITHDRAWN; it is shown to report how far the
# enumerated space falls outside what the paper published.
print(f"\n  against the withdrawn published bound 40.5 to 66.4: "
      f"{under} cells below, {inside} inside, {above} above")
print(f"  in the paper's own halved units the FULL {len(G)}-cell product spans "
      f"[{min(G['premium_GBPm'])/2.0:.2f}, {max(G['premium_GBPm'])/2.0:.2f}]")

out = {
    "tool": "candidate_space.py v1.0 via code/v2/uk07_envelope.py",
    "date": "2026-08-13", "seed": SEED,
    "note": "rebuilt after the original working script was found to have been "
            "never committed; see attacks/ENVELOPE-CHECK.md section 2.1",
    "reproduction": {"pipeline_stored_total_GBPm": stored_total,
                     "envelope_base_cell_GBPm": base_value,
                     "abs_difference": delta,
                     "published_arms_corrected_unit": arms,
                     "published_arms_halved_unit": halved},
    "published_bound_GBPm": [PUB_LO, PUB_HI],
    "cells_below_published_floor": under,
    "cells_inside_published_bound": inside,
    "cells_above_published_ceiling": above,
    "distribution": q,
    "base_cell_percentile": 100.0 * below / n,
    "per_window": {w: [min(v), max(v)] for w, v in per_window.items()},
    "floor_excluding_empty_windows": {"value": nonempty[floor_cell],
                                      "cell": floor_cell.as_dict()},
    "halved_full_product_range": [min(G["premium_GBPm"]) / 2.0,
                                  max(G["premium_GBPm"]) / 2.0],
    "premium": res.to_json(base_cell=base_cell),
    "space": sp.to_json(),
    "runtime_s": round(time.time() - t0, 1),
}
(HERE / "_envelope.json").write_text(json.dumps(jdump(out), indent=1, default=str))
print(f"\nwrote code/v2/_envelope.json  ({out['runtime_s']} s)")
