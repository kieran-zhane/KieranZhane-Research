"""UK-22 envelope check: the residual thin-capacity share over its product space.

The paper reports 15.52 per cent of contracted queue capacity held by
negligible-substance entities before any carve-out, and 7.44 per cent after a
pre-specified group-affiliation carve-out. Both figures are read off a star: the
carve-out rule is varied holding the thin definition fixed, and the thin
definition is discussed holding the carve-out fixed.

This derives the product space from the pipeline's own code and evaluates the
share over every admissible cell. Dimensions are read from the source, never
passed in, per the shared enumerator's contract.

Deterministic, stdlib plus pandas, no network. Run from the workspace root.
"""
import json
import sys
from pathlib import Path

import pandas as pd

WS = Path(__file__).resolve().parents[2]   # the UK22 workspace root
sys.path.insert(0, str(WS.parent / "_shared-tools"))
sys.path.insert(0, str(WS / "code"))

from candidate_space import (CandidateSpace, module_literal, for_loop_levels,  # noqa: E402
                             subscript_assign, data_derived)

PANEL = WS / "data" / "processed" / "queue_panel.parquet"
COMMON = WS / "code" / "common.py"
ATTACK = WS / "code" / "04_attack.py"

panel = pd.read_parquet(PANEL)
cur = panel[panel.snapshot == panel.snapshot.max()] if "snapshot" in panel else panel

space = CandidateSpace(paper="UK-22", claim="residual thin-capacity share of contracted queue capacity")
com = space.add_source(COMMON, alias="common")
atk = space.add_source(ATTACK, alias="attack")

# The substance taxonomy, read off common.py: THIN is the union of TIER_A and
# TIER_B, so the two defensible thin definitions are tier A alone and the union.
# TIER_A and THIN are both module literals in common.py; the two defensible
# thin definitions are the strict tier and the union the paper actually uses.
space.add_dimension("D_thin", data_derived(
    lambda: ["TIER_A", "THIN"], module_literal(com, "TIER_A"),
    note="the two thin definitions common.py defines: TIER_A alone, and THIN which it sets to TIER_A union TIER_B. Anchored on TIER_A because the union is a set BitOr the extractor cannot resolve."))
# The group-affiliation detectors, read off 02_build_panel.py where the pipeline
# assigns them, not from the three 04_attack.py happens to loop over: the paper
# builds five and reports three, which is the star.
# The paper's own attack loops over THREE detectors (strict, primary, maximal).
# The panel carries five. Anchoring on the three the paper varies and extending
# to the five it built is the whole point: the two it never reports are exactly
# the cells a star cannot reach.
space.add_dimension("D_carve", data_derived(
    lambda: sorted(c for c in cur.columns if c.startswith("grp_")),
    for_loop_levels(atk, target="col"),
    note="every grp_ detector 02_build_panel.py assigns onto the panel; the paper's "
         "ATTACK 1 loop reports three of them, so two are unreachable by its star"))
# The address-count threshold swept at 04_attack.py:110.
space.add_dimension("D_k", for_loop_levels(atk, target="k"))
# The capacity cut swept at 04_attack.py:232.
space.add_dimension("D_cut", for_loop_levels(atk, target="cut"))

space.exclude_when(
    "carve_column_absent",
    lambda c: c["D_carve"] not in cur.columns,
    kind="undefined",
    reason="the panel does not carry this carve-out column, so the cell cannot be evaluated",
)

# Every other varying construct the audit found, claimed or dismissed with a
# reason. A construct that varies is not automatically a specification choice.
for key, why in [
    ("name:TIER_B", "the second half of the thin union; D_thin already carries both "
                    "definitions the taxonomy admits, so TIER_B is not a free choice"),
    ("name:BIG_ACCOUNTS", "the capitalised-filer vocabulary feeding the group detectors; "
                          "it defines D_carve's inputs rather than varying alongside it"),
    ("name:BANDS", "capacity bands for a descriptive breakdown table, not an estimator choice"),
    ("name:LBL", "the printed labels for those bands"),
    ("name:order", "a sort key for verdict strings"),
    ("name:out", "the results object's own field names"),
    ("name:_SUFFIX", "a name-normalisation suffix list used in matching, upstream of the estimand"),
    ("name:REPD_VINTAGES", "input file vintages, fixed by the data on disk"),
    ("name:TEC_SNAPSHOTS", "input file snapshots, fixed by the data on disk"),
    ("kw:dtype", "a numpy dtype argument"),
    ("kw:regex", "a pandas string-replace flag"),
    ("kw:side", "a searchsorted tie rule"),
    ("levels:ec2616e557", "the two thin sub-groups of the behavioural leg, a reporting "
                          "split of the same panel rather than a specification of the share"),
    ("levels:050029a81b", "a 200-draw bootstrap loop, resampling not specification"),
]:
    space.dismiss(key, why)

space.build()

TOT_GW = float(cur.cap_mw.sum()) / 1000


def statistic(cell) -> float:
    """Residual thin capacity as a percentage of total contracted capacity."""
    # D_thin's levels are the names common.py binds, "TIER_A" and "THIN". An
    # earlier revision compared against "tier_A_only", a string this dimension
    # never takes, so the TIER_A branch was dead and all 120 cells evaluated the
    # union. substance_tier maps the TIER_A categories to "A_none", so that is
    # the mask for the strict tier.
    thin_mask = cur.tier.eq("A_none") if cell["D_thin"] == "TIER_A" else cur.thin
    sub = cur[thin_mask & cur.cap_mw.ge(cell["D_cut"])]
    carved = float(sub.loc[sub[cell["D_carve"]].fillna(False), "cap_mw"].sum()) / 1000
    thin_gw = float(sub.cap_mw.sum()) / 1000
    return 100.0 * (thin_gw - carved) / TOT_GW


res = space.extremes(statistic)
print(res.report())

out = {
    "paper": "UK-22",
    "claim": "residual thin-capacity share of contracted queue capacity",
    "published_naive": 15.52,
    "published_carved": 7.44,
    "total_gw": round(TOT_GW, 5),
    "cells": res.n_cells if hasattr(res, "n_cells") else None,
    "report": res.report(),
}
(WS / "code" / "v2" / "_envelope.json").write_text(json.dumps(out, indent=1))
print("\nwrote code/v2/_envelope.json")
