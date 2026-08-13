"""UK-22 envelope check: the residual thin-capacity share over its product space.

SUPERSEDES the 8 August 2026 run. That run carried three defects that between
them made its published envelope meaningless, and this file is the corrected
instrument:

  1. DEAD BRANCH. D_thin's levels are "TIER_A" and "THIN", but the statistic
     compared against "tier_A_only", a string the dimension never takes, so all
     cells evaluated the union and the published minimum (4.1676) was the THIN
     minimum wearing a TIER_A label.
  2. INERT D_k. The statistic read the precomputed grp_ columns and never
     touched cell["D_k"]. The concentration threshold k is the paper's own
     sensitivity dimension (04_attack.py:110-115) and it only means anything for
     the detectors whose formula contains the filter, so this file rebuilds the
     address detector at each k for grp_addr and grp_any and marks k undefined
     for grp_addr_open (the filter switched off by construction), grp_stem (no
     address enters it) and grp_any_open (their union).
  3. WRONG COLUMN. D_cut's levels 3.0 and 5.0 come from the loop at
     04_attack.py:232, which restricts on DEVELOPER AGE IN YEARS
     (matched.age_yrs >= cut); the old statistic applied them to cap_mw, a
     capacity cut the panel barely feels. The dimension is renamed D_age_cut so
     the column it tests is unambiguous, and the statistic now applies the
     paper's own restriction, with the share taken of the restricted register's
     capacity exactly as the paper's own joint attack takes it
     (04_attack.py:305-315).

The shared enumerator's InertDimensionError guard caught defects 2 and 3; the
dead branch was found by hand. Before enumerating, this file reproduces the
paper's published base cells through its own statistic and stops if any of them
fails to tie to the pipeline.

This derives the product space from the pipeline's own code and evaluates the
share over every admissible cell. Dimensions are read from the source, never
passed in, per the shared enumerator's contract.

Deterministic, stdlib plus pandas, no network. Runs from anywhere.
"""
import json
import sys
from pathlib import Path

import pandas as pd

WS = Path(__file__).resolve().parents[2]   # the UK22 workspace root
sys.path.insert(0, str(WS.parent / "_shared-tools"))
sys.path.insert(0, str(WS / "code"))

from candidate_space import (CandidateSpace, module_literal, for_loop_levels,  # noqa: E402
                             data_derived)
from common import AS_AT, BIG_ACCOUNTS  # noqa: E402  the pipeline's own vocabulary

PANEL = WS / "data" / "processed" / "queue_panel.parquet"
COMMON = WS / "code" / "common.py"
ATTACK = WS / "code" / "04_attack.py"
ATTACK_JSON = WS / "results" / "attack.json"

panel = pd.read_parquet(PANEL)
cur = panel[panel.snapshot == panel.snapshot.max()] if "snapshot" in panel else panel
if str(AS_AT.date()) != str(panel.snapshot.max()):
    sys.exit(f"panel's latest snapshot {panel.snapshot.max()} is not the "
             f"pipeline's as-at date {AS_AT.date()}; refusing to run on the "
             f"wrong register")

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
k_levels = for_loop_levels(atk, target="k")
space.add_dimension("D_k", k_levels)
# The developer-age cut swept at 04_attack.py:232 (`matched.age_yrs >= cut`),
# in YEARS SINCE INCORPORATION. The 8 August run named this D_cut and applied
# it to cap_mw, which is defect 3 above; the name now says what it tests.
space.add_dimension("D_age_cut", for_loop_levels(atk, target="cut"))

# ---------------------------------------------------------------------------
# The address detector rebuilt at each threshold k, exactly as the paper's own
# sensitivity loop rebuilds it (04_attack.py:111-115). At the panel's own fixed
# threshold the rebuild must reproduce the stored grp_addr column bit for bit,
# which both proves the rebuild and derives the anchor value from data + code
# rather than from a typed constant.
# ---------------------------------------------------------------------------
K_LEVELS = list(k_levels.levels)
_self_big = cur["accounts_category"].isin(BIG_ACCOUNTS).astype(int)
_big_ex = cur["big_at_addr"].fillna(0) - _self_big
_grp_ev = cur["group_at_addr"].fillna(0) >= 1


def _addr_flag(k) -> pd.Series:
    small = cur["n_at_addr"].fillna(1e9) <= k
    return (small & ((_big_ex >= 1) | _grp_ev)).astype(bool)


ADDR_AT = {k: _addr_flag(k) for k in K_LEVELS}
_anchors = [k for k in K_LEVELS
            if ADDR_AT[k].equals(cur["grp_addr"].astype(bool))]
if len(_anchors) != 1:
    sys.exit(f"expected exactly one k reproducing the panel's grp_addr column, "
             f"got {_anchors}; the rebuild does not tie to the pipeline")
K_ANCHOR = _anchors[0]
_stem = cur["grp_stem"].astype(bool)
if not (ADDR_AT[K_ANCHOR] | _stem).equals(cur["grp_any"].astype(bool)):
    sys.exit("rebuilt grp_any at the anchor threshold does not reproduce the "
             "panel's grp_any column; the rebuild does not tie to the pipeline")

# The two detectors whose formula CONTAINS the concentration filter, and which
# therefore consume k: grp_addr is the filtered address detector itself and
# grp_any is grp_addr OR grp_stem (02_build_panel.py:191,197). grp_addr_open is
# the filter switched off by construction, grp_stem reads no address count, and
# grp_any_open is their union, so k enters no formula for those three.
K_CONSUMING = {"grp_addr", "grp_any"}

space.exclude_when(
    "carve_column_absent",
    lambda c: c["D_carve"] not in cur.columns,
    kind="undefined",
    reason="the panel does not carry this carve-out column, so the cell cannot be evaluated",
)
space.exclude_when(
    "k_enters_no_formula",
    lambda c: c["D_carve"] not in K_CONSUMING and c["D_k"] != K_ANCHOR,
    kind="undefined",
    reason="grp_addr_open is the concentration filter switched off by construction, "
           "grp_stem tests name stems and reads no address count, and grp_any_open "
           "is their union, so the threshold k enters no formula for these "
           "detectors and the six k-coordinates name one identical specification; "
           "the one cell kept at the panel's own fixed threshold represents it and "
           "the other five are the same cell wearing different labels",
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
_TRUE = pd.Series(True, index=cur.index)
_FALSE = pd.Series(False, index=cur.index)


def _carve_mask(carve, k) -> pd.Series:
    """The carve-out flag at threshold k, rebuilt where the formula consumes k."""
    if carve is None:
        return _FALSE
    if carve == "grp_addr":
        return ADDR_AT[k]
    if carve == "grp_any":
        return ADDR_AT[k] | _stem
    return cur[carve].astype(bool)


def _share(thin_level, carve, k, age_cut) -> float:
    """Residual thin capacity as a percentage of the (restricted) register.

    With no age cut this is ATTACK 1's statistic on the full register; with one
    it is the paper's own joint-attack composition, the share taken of the
    age-restricted register's capacity (04_attack.py:305-315). None values for
    carve and age_cut exist only for the pipeline tie-in probes below; every
    cell of the space carries real levels.
    """
    thin = cur.tier.eq("A_none") if thin_level == "TIER_A" else cur.thin.astype(bool)
    keep = (cur.age_yrs >= age_cut) if age_cut is not None else _TRUE
    resid = (keep & thin & ~_carve_mask(carve, k)).astype(bool)
    denom = float(cur.loc[keep, "cap_mw"].sum())
    return 100.0 * float(cur.loc[resid, "cap_mw"].sum()) / denom


def statistic(cell) -> float:
    # D_thin's levels are the names common.py binds, "TIER_A" and "THIN". An
    # earlier revision compared against "tier_A_only", a string this dimension
    # never takes, so the TIER_A branch was dead and all 120 cells evaluated
    # the union (defect 1 above). substance_tier maps the TIER_A categories to
    # "A_none", so that is the mask for the strict tier.
    return _share(cell["D_thin"], cell["D_carve"], cell["D_k"], cell["D_age_cut"])


# ===========================================================================
# TIE TO THE PIPELINE BEFORE ENUMERATING. Every published base cell must come
# out of this statistic at the precision results/attack.json stores (5 dp as a
# fraction), and the two arithmetic identities must hold to machine precision
# against an independent re-computation on the attack's own code path.
# ===========================================================================
stored = json.loads(ATTACK_JSON.read_text())
a1 = stored["attack_1_spv"]
a2 = stored["attack_2_age"]

# the attack's own arithmetic, computed its way (THIN_GW minus the carved GW on
# the stored column), against this file's statistic
_thin_df = cur[cur.thin]
_THIN_GW = float(_thin_df.cap_mw.sum()) / 1000
_primary_pipeline = 100.0 * (_THIN_GW - float(
    _thin_df.loc[_thin_df["grp_any"], "cap_mw"].sum()) / 1000) / TOT_GW
_joint_df = cur[cur.matched & (cur.age_yrs >= 3.0)]
_joint_pipeline = 100.0 * float(
    _joint_df.loc[_joint_df.thin & ~_joint_df.grp_any, "cap_mw"].sum()) / float(
    _joint_df.cap_mw.sum())

ties = [
    ("headline 15.52 (no carve, no age cut)",
     _share("THIN", None, None, None), stored["headline_under_attack"]),
    ("strict detector 12.87 (grp_addr at the anchor)",
     _share("THIN", "grp_addr", K_ANCHOR, None), a1["strict"]["residual_share"]),
    ("primary detector 7.44 (grp_any at the anchor)",
     _share("THIN", "grp_any", K_ANCHOR, None), a1["primary"]["residual_share"]),
    ("maximal detector 4.17 (grp_any_open)",
     _share("THIN", "grp_any_open", K_ANCHOR, None), a1["maximal"]["residual_share"]),
    ("age >= 3 share (no carve)",
     _share("THIN", None, None, 3.0), a2["age_ge_3"]["share"]),
    ("age >= 5 share (no carve)",
     _share("THIN", None, None, 5.0), a2["age_ge_5"]["share"]),
    ("joint attack (grp_any at the anchor, age >= 3)",
     _share("THIN", "grp_any", K_ANCHOR, 3.0), stored["joint_attack"]["share"]),
] + [
    (f"addr-filter sensitivity at k={k} (grp_addr rebuilt)",
     _share("THIN", "grp_addr", k, None), a1["addr_filter_sensitivity"][str(k)])
    for k in K_LEVELS
]

print("PIPELINE TIE-IN (must all pass before any cell is enumerated)")
failed = False
for name, mine, kept in ties:
    ok = abs(mine / 100.0 - kept) <= 5.0000001e-6   # attack.json rounds to 5 dp
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: statistic {mine:.6f} pc "
          f"against stored {kept * 100:.3f} pc")
    failed = failed or not ok
for name, mine, ref in [
    ("primary, attack's own code path", _share("THIN", "grp_any", K_ANCHOR, None),
     _primary_pipeline),
    ("joint, attack's own code path", _share("THIN", "grp_any", K_ANCHOR, 3.0),
     _joint_pipeline),
]:
    ok = abs(mine - ref) < 1e-9
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {mine:.10f} against "
          f"{ref:.10f} (identical to 1e-9)")
    failed = failed or not ok
_gw_resid = float(cur.loc[(cur.thin & ~cur.grp_any).astype(bool), "cap_mw"].sum()) / 1000
ok = abs(_gw_resid - a1["primary"]["residual_standalone_gw"]) <= 5.0000001e-6
print(f"  [{'PASS' if ok else 'FAIL'}] primary residual GW: {_gw_resid:.5f} "
      f"against stored {a1['primary']['residual_standalone_gw']}")
failed = failed or not ok
print(f"  anchor threshold derived from the panel: k = {K_ANCHOR} "
      f"(the unique k whose rebuilt detector equals grp_addr on every row)")
if failed:
    sys.exit("the statistic does not reproduce the pipeline's published base "
             "cells; an envelope from it would bound nothing. Stopping.")

# ===========================================================================
# Enumerate. Every dimension must move the statistic somewhere in the space;
# InertDimensionError is a defect, not something to acknowledge away.
# ===========================================================================
res = space.extremes(statistic)
print()
print(space.summary())
print()
print(res.report())

# The cells the paper's own one-at-a-time attack reached, through this same
# statistic, so the envelope can be read against the star that was published.
paper_star = {
    "strict_12.87": _share("THIN", "grp_addr", K_ANCHOR, None),
    "primary_7.44": _share("THIN", "grp_any", K_ANCHOR, None),
    "maximal_4.17": _share("THIN", "grp_any_open", K_ANCHOR, None),
    "age_ge_3_11.39": _share("THIN", None, None, 3.0),
    "age_ge_5_4.66": _share("THIN", None, None, 5.0),
    "joint_5.70": _share("THIN", "grp_any", K_ANCHOR, 3.0),
    **{f"sens_k{k}": _share("THIN", "grp_addr", k, None) for k in K_LEVELS},
}
star_min = min(paper_star.values())
print(f"\n  lowest cell the paper's own attack reached, any leg: "
      f"{star_min:.4f} pc ({min(paper_star, key=paper_star.get)})")
print(f"  envelope minimum {res.min_value:.4f} pc "
      f"{'LIES BELOW' if res.min_value < star_min else 'does not lie below'} "
      f"every cell the paper's own star reached")

out = {
    "paper": "UK-22",
    "claim": "residual thin-capacity share of contracted queue capacity",
    "supersedes": "the 8 August 2026 run, whose statistic carried a dead "
                  "D_thin branch (compared against 'tier_A_only'), never read "
                  "D_k, and applied the age-cut levels to cap_mw; its published "
                  "minimum 4.1676 and its winning-cell labels are void",
    "published_naive": 15.52,
    "published_carved": 7.44,
    "total_gw": round(TOT_GW, 5),
    "k_anchor": K_ANCHOR,
    "counts": space.counts(),
    "pipeline_tie_in": {name: round(v, 6) for name, v, _ in ties},
    "paper_star_through_this_statistic": {k: round(v, 6)
                                          for k, v in paper_star.items()},
    "paper_star_min": round(star_min, 6),
    "envelope_min_below_paper_star": bool(res.min_value < star_min),
    "extremes": res.to_json(),
    "report": res.report(),
}
(WS / "code" / "v2" / "_envelope.json").write_text(json.dumps(out, indent=1))
print("\nwrote code/v2/_envelope.json")
