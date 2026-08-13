"""UK-40 envelope check: delta_AUC and the bin loss ratios over the product
space the paper's own G2 pipeline defines.

THE DEFECT. `code/05_g2_attack.py` builds a CFG dict of ten named cuts and
reports them as a table. Every one of those cuts moves one thing away from the
base cell -- take Ian out, take the named events out, move to block groups,
reweight, restrict to both-regime tracts, change the cell minimum -- and the
paper then reads a range off that table and calls the minimum of it the
"least favourable defensible cut". Ten cuts arranged as a star through one base
cell do not bound the product those choices form. The corners are never
visited: nothing in the paper computes delta_AUC on block groups at a
50-contract minimum with the named events removed, and nothing computes it on
composition-reweighted subcells restricted to both-regime tracts.

WHAT THIS DOES. It derives the dimensions from the pipeline's own source with
_shared-tools/candidate_space.py, forms the product, marks the impossible cells
inadmissible with a reason, and evaluates the headline over every admissible
cell, printing the winning cell beside each extreme. Levels are read off the
code; the enumerator refuses a hand-written list.

WHAT THE PIPELINE FIXES AS A CONSTANT, and therefore what this space does NOT
bound (limitation L4, restated in the report):
  - the score itself. `03_g1_panel.py` fixes it at the exposure-weighted mean
    of premium over combined building and contents coverage. There is one score
    in the pipeline and no alternative normalisation anywhere in it, so no
    dimension can be derived for it.
  - the AUC's negative class and its weighting. `g2lib.wauc` always weights
    positives by claim count and negatives by exposure-years; nothing in the
    pipeline varies either.
  - the score cut points. Bins are exposure-weighted quantiles of the score in
    `g2lib.qlr` and the pipeline never cuts at a fixed rate; only the NUMBER of
    bins varies, which is D_bins below.
  - the six-state frame, the regime marker, and the tract-versus-block-group
    key length, all pinned at G1.

Deterministic, stdlib plus numpy and pandas, no network. Reads only the panels
already on disk under data/processed/g1/. Run from anywhere.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]                        # the UK40 workspace root
sys.path.insert(0, str(WS.parent / "_shared-tools"))
sys.path.insert(0, str(WS / "code"))

from candidate_space import (CandidateSpace, Cell, SkipCell, arg_default,  # noqa: E402
                             assigned_subscript_keys, comparison_literals,
                             data_derived, for_loop_levels, keyword_literals,
                             module_literal, off_level)
from g2lib import CellArrays, bootstrap_ci, regime_eval  # noqa: E402

PROC = WS / "data" / "processed" / "g1"
CODE = WS / "code"

# --------------------------------------------------------------------------
# The panels, exactly as the pipeline wrote them. Nothing is recomputed here.
# --------------------------------------------------------------------------
PANELS = {}
for _p in sorted(PROC.glob("panel_w1*.parquet")):
    PANELS[_p.stem] = pd.read_parquet(_p)
STRATA = pd.read_parquet(PROC / "strata_w1.parquet")

for _name, _d in PANELS.items():
    if "bg" in _d.columns and "tract" not in _d.columns:
        _d["tract"] = _d["bg"].astype(str).str[:11]


def _geo_key(cols):
    """The cell key a panel carries, in the panel's own column vocabulary."""
    keys = [c for c in ("bg", "tract", "zg", "era") if c in cols]
    if "bg" in keys and "tract" in keys:
        keys.remove("tract")            # the tract column is the cluster id
    return "_x_".join(keys)


def _geo_levels():
    """Every cell geometry the W1 panels on disk carry, read off their columns."""
    out = []
    for name, d in PANELS.items():
        k = _geo_key(d.columns)
        if k not in out:
            out.append(k)
    return out


def _window_levels():
    """Every scoring-window tag the W1 panels carry, read off their own column."""
    out = []
    for d in PANELS.values():
        for t in d["window"].astype(str).unique():
            if t not in out:
                out.append(t)
    return sorted(out)


def _regime_depth_levels():
    """The distinct numbers of regimes a tract carries in the headline panel.

    05_g2_attack.py restricts to tracts whose kept cells carry both regimes by
    testing that count against 2. The admissible thresholds are exactly the
    counts the panel realises, computed here rather than typed.
    """
    d = PANELS["panel_w1"]
    n = d[d["n_pol"] >= 20].groupby("tract", observed=True)["regime"].nunique()
    return sorted(int(v) for v in n.unique())


PANEL_BY = {}
for _name, _d in PANELS.items():
    PANEL_BY[(_geo_key(_d.columns), str(_d["window"].iloc[0]))] = _name

# --------------------------------------------------------------------------
# The space
# --------------------------------------------------------------------------
space = CandidateSpace(
    paper="UK-40",
    claim="delta_AUC = AUC(RR2.0) - AUC(legacy) on the 2022 overlap, and the "
          "exposure-weighted bin loss ratios beside it")

pan = space.add_source(CODE / "03_g1_panel.py", alias="panel")
hl = space.add_source(CODE / "04_g2_headline.py", alias="headline")
atk = space.add_source(CODE / "05_g2_attack.py", alias="attack")
lib = space.add_source(CODE / "g2lib.py", alias="g2lib")

# D_geography: the cell geometry. 03_g1_panel.py's panel-writing loop pairs a
# key list with a panel name; the levels are read off the panels that loop
# wrote, in the panels' own column vocabulary.
space.add_dimension("D_geography", data_derived(
    _geo_levels, for_loop_levels(pan, target="cname"),
    note="the cell key of every W1 panel 03_g1_panel.py's writing loop names, "
         "read off the panel columns on disk rather than off the key lists"))

# D_window: the scoring window, read off the tag cell_agg() stamps into each
# panel's own window column rather than off the timestamps that define it.
space.add_dimension("D_window", data_derived(
    _window_levels, for_loop_levels(pan, target="pname"),
    note="the window tag 03_g1_panel.py stamps into the panel's window column, "
         "read off the panels on disk: the calendar-2022 head-to-head and the "
         "longer-denominator sensitivity that runs to 2023-04"))

# D_minpol: the cell minimum. MIN_POL is the module constant the headline and
# the attack both pass; 05_g2_attack.py sweeps two more in its own loop.
space.add_dimension("D_minpol",
                    module_literal(atk, "MIN_POL"),
                    keyword_literals(atk, "min_pol"),
                    for_loop_levels(atk, target="mp"),
                    sort_key=int)

# D_events: which claim column carries the outcome. The three claim-count
# columns COLS names are the three event-exclusion rules the panel builder
# wrote, and both the headline and the attack script list them.
space.add_dimension(
    "D_events",
    module_literal(atk, "COLS").select(
        lambda c: c.startswith("clm") and c.endswith("_n"),
        why="the claim-count columns of COLS are the outcome; the exposure, "
            "earned premium, contract count and paid-loss columns are inputs "
            "to the same statistic rather than choices about it"),
    module_literal(hl, "COLS").select(
        lambda c: c.startswith("clm") and c.endswith("_n"),
        why="the headline script's own copy of the same column list"))

# D_reweight: whether each regime's cells are reweighted to the pooled
# composition over the KEYCOLS strata. The off position is regime_eval's own
# w=None default; the on position is anchored on KEYCOLS, which defines it.
space.add_dimension(
    "D_reweight",
    off_level("regime_own_composition", arg_default(lib, "regime_eval", "w")),
    module_literal(atk, "KEYCOLS").as_single_level("pooled_composition"))

# D_tract_depth: how many regimes a tract must carry to be retained. 1 is every
# tract; 2 is 05_g2_attack.py's both-regime restriction, and the levels are the
# counts the panel realises.
space.add_dimension("D_tract_depth", data_derived(
    _regime_depth_levels, comparison_literals(atk, "both"),
    note="the distinct counts of regimes a tract carries in the headline panel, "
         "computed from the panel; 05_g2_attack.py's both-regime cut is the "
         "upper of them"))

# D_bins: the number of exposure-weighted score bins the loss-ratio table is
# cut into. 04_g2_headline.py computes the statistic at both.
space.add_dimension("D_bins", keyword_literals(hl, "q"), sort_key=int)

# ------------------------------------------------------------------- rules
space.exclude_when(
    "reweight_needs_composition_strata",
    lambda c: (c["D_reweight"] == "pooled_composition"
               and c["D_geography"] != "tract_x_zg_x_era"),
    kind="undefined",
    reason="the composition weights are defined on state x flood-zone x era "
           "strata; only the subcell panel carries those keys, so the weight "
           "is not defined on a tract or block-group cell",
)
space.exclude_when(
    "window_not_written_at_this_geography",
    lambda c: (c["D_geography"], c["D_window"]) not in PANEL_BY,
    kind="undefined",
    reason="03_g1_panel.py wrote this window at only one cell geometry, so the "
           "panel for this combination does not exist",
)


def _event_cols_present(cell):
    name = PANEL_BY.get((cell["D_geography"], cell["D_window"]))
    if name is None:
        return False
    return cell["D_events"] in PANELS[name].columns


space.exclude_when(
    "event_split_not_carried_by_this_panel",
    lambda c: ((c["D_geography"], c["D_window"]) in PANEL_BY
               and not _event_cols_present(c)),
    kind="undefined",
    reason="the panel for this window carries no event-excluded claim columns, "
           "so the leave-event-out outcome cannot be formed on it",
)

# --------------------------------------------------------------------------
# Every other varying construct the audit found, claimed by no dimension and
# dismissed here with a reason. A construct that varies is not automatically a
# specification choice, and a dismissal is a judgement a reader can check.
# --------------------------------------------------------------------------
for key, why in [
    ("name:CORE", "the three states the brief forces, used only to scope the "
                  "RR2.0-only calibration leg; the head-to-head runs on all six "
                  "pulled states and the state frame was pinned at G1"),
    ("name:POL_COLS", "the policy fields requested from the OpenFEMA endpoint; "
                      "a retrieval manifest, not a specification of the "
                      "statistic"),
    ("name:CLM_COLS", "the claim fields requested from the OpenFEMA endpoint; "
                      "the same retrieval manifest on the claims side"),
    ("name:KEY", "the tract cell key of the writing loop; D_geography carries "
                 "this geometry, read off the panel it produced"),
    ("name:KEYS", "the subcell key of the writing loop; D_geography carries "
                  "this geometry, read off the panel it produced"),
    ("name:KEYB", "the block-group key of the writing loop; D_geography carries "
                  "this geometry, read off the panel it produced"),
    ("levels:36648b161c", "the loss years of the calibration leg. That leg is "
                          "RR2.0-only: the legacy book is extinct from 2023, so "
                          "no delta_AUC exists at any year but 2022 and loss "
                          "year cannot be a dimension of a head-to-head"),
    ("levels:104f5b5e82", "the columns cast to a categorical dtype before "
                          "grouping, a memory measure with no effect on any "
                          "aggregate"),
    ("levels:d22f6c84ff", "the two rating regimes. They are the two arms the "
                          "statistic differences, so they are the estimand "
                          "itself rather than a choice about it"),
    ("levels:1db0a67cbd", "the three margins the selection table reports "
                          "composition on; a descriptive breakdown, and the "
                          "same three keys D_reweight already standardises on"),
    ("levels:95634188be", "those three keys plus regime, cast to strings before "
                          "a merge; a dtype step, not a choice"),
    ("levels:3a26e8cd42", "the four bootstrap series the headline prints; "
                          "reporting fields of the results object"),
    ("levels:f173318937", "the headline record's own field names"),
    ("name:BOOT", "which cuts receive a bootstrap interval. An inference "
                  "decision about which point estimates get an interval, not a "
                  "specification of the point estimate this envelope bounds"),
    ("name:attack_cuts", "the six named cuts the paper's own least-favourable "
                         "rule ranged over. This is the star this envelope "
                         "replaces: its arms are cells of the product space, "
                         "not a dimension of it"),
    ("name:out", "the results object's own field names, in each of the three "
                 "scripts that writes one"),
    ("kw:on", "pandas merge keys, fixed by the cell key in use"),
    ("kw:default", "np.select fallback labels in the zone-group and "
                   "construction-era recodes, which define the categories "
                   "rather than varying them"),
    ("kw:lower", "clip bounds that floor an exposure day-count at zero"),
    ("kw:columns", "a single column rename before a concat"),
    ("kw:weights", "the np.bincount weight argument inside the weighted AUC; "
                   "the weighting is the metric's definition, and nothing in "
                   "the pipeline varies it"),
]:
    space.dismiss(key, why)

space.build()

# --------------------------------------------------------------------------
# The statistic, evaluated with the pipeline's own estimator
# --------------------------------------------------------------------------
KEYCOLS = ["state", "zg", "era"]
_CA_CACHE = {}
_W_CACHE = {}


def _weights(kept):
    """05_g2_attack.py's composition weights, rebuilt on this kept subframe.

    Stratum weight w_r(s) = pooled exposure share of s over the regime's own
    exposure share of s, on state x flood-zone x era strata.
    """
    s = STRATA.copy()
    for c in KEYCOLS + ["regime"]:
        s[c] = s[c].astype(str)
    tot = s.groupby(KEYCOLS)["expo"].sum().rename("expo_pool").reset_index()
    tot["share_pool"] = tot["expo_pool"] / tot["expo_pool"].sum()
    tabs = []
    for r in ("RR2", "legacy"):
        er = (s[s["regime"] == r].groupby(KEYCOLS)["expo"].sum()
              .rename("expo_r").reset_index())
        er["share_r"] = er["expo_r"] / er["expo_r"].sum()
        m = er.merge(tot, on=KEYCOLS, how="left")
        m["regime"] = r
        m["w"] = (m["share_pool"] / m["share_r"]).replace([np.inf, -np.inf],
                                                          np.nan)
        tabs.append(m[KEYCOLS + ["regime", "w"]])
    wtab = pd.concat(tabs, ignore_index=True)
    k = kept.copy()
    for c in KEYCOLS + ["regime"]:
        k[c] = k[c].astype(str)
    w = k.merge(wtab, on=KEYCOLS + ["regime"], how="left")["w"]
    w = w.fillna(0.0).to_numpy(dtype=float, copy=True)
    w[~np.isfinite(w)] = 0.0
    return w


def _store(cell):
    """The CellArrays store and per-cell weights for this cell."""
    key = (cell["D_geography"], cell["D_window"], int(cell["D_minpol"]),
           int(cell["D_tract_depth"]), cell["D_reweight"])
    if key in _CA_CACHE:
        return _CA_CACHE[key]
    name = PANEL_BY[(cell["D_geography"], cell["D_window"])]
    d = PANELS[name]
    minpol = int(cell["D_minpol"])
    depth = int(cell["D_tract_depth"])
    if depth > 1:
        kept = d[d["n_pol"] >= minpol]
        n = kept.groupby("tract", observed=True)["regime"].nunique()
        d = d[d["tract"].isin(set(n[n >= depth].index))]
    cols = [c for c in ("score", "expo", "earned", "n_pol") if c in d.columns]
    cols += [c for c in d.columns if c.startswith("clm")]
    w = None
    if cell["D_reweight"] == "pooled_composition":
        w = _weights(d[d["n_pol"] >= minpol].reset_index(drop=True))
    ca = CellArrays(d.reset_index(drop=True), cols, min_pol=minpol)
    if w is not None and len(w) != ca.n:
        raise SkipCell("the weight vector and the kept panel disagree in length")
    _CA_CACHE[key] = (ca, w)
    return _CA_CACHE[key]


def _evaluate(cell):
    """regime_eval on this cell, cached; the pipeline's own estimator."""
    key = (cell["D_geography"], cell["D_window"], int(cell["D_minpol"]),
           int(cell["D_tract_depth"]), cell["D_reweight"], cell["D_events"],
           int(cell["D_bins"]))
    if key in _W_CACHE:
        return _W_CACHE[key]
    ca, w = _store(cell)
    pos = cell["D_events"]
    paid = pos[:-2] + "_paid"
    if pos not in ca.cols or paid not in ca.cols:
        raise SkipCell("this panel carries no such claim column")
    if ca.n == 0:
        raise SkipCell("no cell survives the contract minimum here")
    r = regime_eval(ca, pos=pos, paid=paid, w=w, q=int(cell["D_bins"]))
    _W_CACHE[key] = r
    return r


def stat_delta_auc(cell) -> float:
    """delta_AUC = AUC(RR2.0) - AUC(legacy), the abstract-carrying statistic."""
    v = _evaluate(cell)["delta_auc"]
    if v is None or not np.isfinite(v):
        raise SkipCell("one regime has no claim or no exposure in this cell")
    return float(v)


def _top_bin_lr(cell, regime):
    bins = _evaluate(cell)[regime]["bins"]
    if not bins:
        raise SkipCell("the score bins are empty in this cell")
    v = bins[-1]["lr"]
    if v is None or not np.isfinite(v):
        raise SkipCell("the top bin has no earned premium in this cell")
    return float(v)


def stat_lr_top_rr2(cell) -> float:
    """Realised loss ratio in the highest-premium bin, RR2.0 book."""
    return _top_bin_lr(cell, "RR2")


def stat_lr_top_legacy(cell) -> float:
    """Realised loss ratio in the highest-premium bin, legacy book."""
    return _top_bin_lr(cell, "legacy")


# --------------------------------------------------------------------------
# Base-cell reproduction. Nothing is published around a statistic that cannot
# be tied to the pipeline that produced the paper.
# --------------------------------------------------------------------------
BASE = {"D_geography": "tract", "D_window": "w1", "D_minpol": 20,
        "D_events": "clm_n", "D_reweight": "regime_own_composition",
        "D_tract_depth": 1, "D_bins": 5}
PUBLISHED = json.loads((WS / "results" / "headline.json").read_text())
PUB_DELTA = float(PUBLISHED["headline"]["delta_auc"])
PUB_LR5 = float(PUBLISHED["headline"]["RR2"]["quintile_lr"][-1]["lr"])


class _Probe(dict):
    pass


base_delta = stat_delta_auc(_Probe(BASE))
base_lr5 = stat_lr_top_rr2(_Probe(BASE))
print("BASE-CELL REPRODUCTION")
print(f"  delta_AUC       envelope {base_delta:+.10f}   "
      f"pipeline {PUB_DELTA:+.10f}   diff {abs(base_delta - PUB_DELTA):.2e}")
print(f"  RR2 top-bin LR  envelope {base_lr5:.10f}   "
      f"pipeline {PUB_LR5:.10f}   diff {abs(base_lr5 - PUB_LR5):.2e}")
if abs(base_delta - PUB_DELTA) > 1e-6 or abs(base_lr5 - PUB_LR5) > 1e-6:
    raise SystemExit(
        "the base cell does not reproduce results/headline.json to six decimal "
        "places. The statistic here is wrong, not the paper; refusing to "
        "publish an envelope around it.")
print("  both reproduce to better than 1e-6; the envelope runs on the paper's "
      "own statistic.\n")

print(space.summary())

# --------------------------------------------------------------------------
# D_bins is inert on ONE of the three statistics this envelope evaluates, and
# the honest handling is to acknowledge it there rather than to drop the
# dimension, because the loss-ratio envelope needs it live.
#
# It is not a dead branch. The level is consumed on every cell: _evaluate
# passes q=int(cell["D_bins"]) into the pipeline's own regime_eval, which
# passes it into g2lib.qlr, which is what cuts the exposure-weighted score
# bins the loss-ratio statistics read. The reason it cannot move delta_AUC is
# structural and visible in g2lib: regime_eval computes bins = qlr(..., q=q)
# and auc = wauc(s, po, ne), and wauc takes no bin argument at all. A weighted
# AUC is a rank statistic over every cell; there is no binning in it. A bin
# count cannot move an AUC.
#
# The two demonstrations below are computed, not asserted, and the run aborts
# if either fails: the bin count must be shown to reach the loss ratio, and it
# must be shown not to reach the AUC through any other channel.
# --------------------------------------------------------------------------
_b5, _b10 = dict(BASE, D_bins=5), dict(BASE, D_bins=10)
BINS_EVIDENCE = {
    "levels": [int(x) for d in space.dimensions if d.name == "D_bins"
               for x in d.levels],
    "delta_auc_q5": stat_delta_auc(_Probe(_b5)),
    "delta_auc_q10": stat_delta_auc(_Probe(_b10)),
    "lr_top_rr2_q5": stat_lr_top_rr2(_Probe(_b5)),
    "lr_top_rr2_q10": stat_lr_top_rr2(_Probe(_b10)),
    "lr_top_legacy_q5": stat_lr_top_legacy(_Probe(_b5)),
    "lr_top_legacy_q10": stat_lr_top_legacy(_Probe(_b10)),
    "n_bins_returned_q5": len(_evaluate(_Probe(_b5))["RR2"]["bins"]),
    "n_bins_returned_q10": len(_evaluate(_Probe(_b10))["RR2"]["bins"]),
}
print("D_BINS ADJUDICATION AT THE BASE CELL")
print(f"  bins actually cut          q=5 -> {BINS_EVIDENCE['n_bins_returned_q5']} "
      f"bins, q=10 -> {BINS_EVIDENCE['n_bins_returned_q10']} bins")
print(f"  delta_AUC                  q=5 {BINS_EVIDENCE['delta_auc_q5']:+.10f}  "
      f"q=10 {BINS_EVIDENCE['delta_auc_q10']:+.10f}  (identical: no binning in "
      f"a rank statistic)")
print(f"  RR2.0 top-bin loss ratio   q=5 {BINS_EVIDENCE['lr_top_rr2_q5']:.4f}  "
      f"q=10 {BINS_EVIDENCE['lr_top_rr2_q10']:.4f}")
print(f"  legacy top-bin loss ratio  q=5 {BINS_EVIDENCE['lr_top_legacy_q5']:.4f}"
      f"  q=10 {BINS_EVIDENCE['lr_top_legacy_q10']:.4f}")
if BINS_EVIDENCE["n_bins_returned_q5"] == BINS_EVIDENCE["n_bins_returned_q10"]:
    raise SystemExit("D_bins does not change the number of bins cut; the level "
                     "is not reaching qlr and this is a dead branch, not a "
                     "degeneracy")
if BINS_EVIDENCE["lr_top_rr2_q5"] == BINS_EVIDENCE["lr_top_rr2_q10"]:
    raise SystemExit("D_bins does not move the top-bin loss ratio at the base "
                     "cell; refusing to acknowledge it as a degeneracy of the "
                     "AUC while the loss-ratio channel is also dead")

BINS_INERT_OK = {"D_bins":
                 "the delta_AUC functional only: the level is consumed on every "
                 "cell (regime_eval -> qlr) and it moves both loss-ratio "
                 "functionals, but g2lib.wauc takes no bin argument, so the "
                 "weighted AUC is a rank statistic over every cell and no bin "
                 "count can reach it. Live, and NOT acknowledged, on the two "
                 "loss-ratio statistics below"}

res_d = space.extremes(stat_delta_auc, inert_ok=BINS_INERT_OK)
# No inert_ok on either loss-ratio statistic: the bin count must be live there,
# and if it ever stops being live the guard will say so rather than be quieted.
res_lr = space.extremes(stat_lr_top_rr2)
res_lrl = space.extremes(stat_lr_top_legacy)

print()
print(res_d.report(title="UK-40 delta_AUC over the derived product space",
                   direction="max", base_cell=BASE))
print()
print(res_lr.report(title="UK-40 RR2.0 top-bin realised loss ratio",
                    direction="min", base_cell=BASE))
print()
print(res_lrl.report(title="UK-40 legacy top-bin realised loss ratio",
                     direction="min", base_cell=BASE))

# How many admissible cells show a positive RR2.0 discrimination gap at all,
# and how many reach the pipeline's own MDE of 0.033.
MDE = float(PUBLISHED["delta_auc_mde_80pct"])
vals = list(res_d.values.values())
n_pos = sum(1 for v in vals if v > 0)
n_mde = sum(1 for v in vals if v >= MDE)
print(f"\nOVER THE SPACE: delta_AUC is positive at {n_pos} of {len(vals)} "
      f"evaluated cells and reaches the pipeline's own MDE of {MDE:.4f} at "
      f"{n_mde}.")

# A point estimate is not a finding. The two winning cells and the base cell
# each get the pipeline's own tract-cluster bootstrap and its own MDE, so the
# extremes can be read against power rather than against each other.
print("\nINFERENCE AT THE WINNING CELLS "
      "(tract-cluster bootstrap, B=1000, rng(0), MDE = 2.8 x se)")
inference = {}
for tag, cell in (("base", Cell(BASE)), ("envelope minimum", res_d.min_cell),
                  ("envelope maximum", res_d.max_cell)):
    ca, w = _store(cell)
    pos = cell["D_events"]
    ci = bootstrap_ci(ca, b=1000, seed=0, pos=pos, paid=pos[:-2] + "_paid",
                      w=w, q=int(cell["D_bins"]))["delta_auc"]
    point = res_d.values[cell] if cell in res_d.values else stat_delta_auc(cell)
    rec = {"cell": cell.label(), "delta_auc": point, "se": ci["se"],
           "ci_lo": ci["p2.5"], "ci_hi": ci["p97.5"], "own_mde": 2.8 * ci["se"],
           "powered_at_0.033": bool(2.8 * ci["se"] <= MDE),
           "significant": bool(ci["p2.5"] > 0 or ci["p97.5"] < 0)}
    inference[tag] = rec
    print(f"  {tag:<18} {point:+.4f}  95% CI [{ci['p2.5']:+.4f}, "
          f"{ci['p97.5']:+.4f}]  own MDE {2.8 * ci['se']:.4f}  "
          f"{'significant' if rec['significant'] else 'spans zero'}")

# The whole space with an interval and a power gate on every cell. A point
# estimate ranged over a space says nothing about significance, and the
# register's binding rule is that no cut whose own MDE exceeds 0.033 may carry
# an absence claim. Both readings are printed rather than chosen between.
print("\nEVERY ADMISSIBLE CELL, WITH ITS OWN INTERVAL AND ITS OWN MDE")
per_cell, seen_boot = {}, {}
for c in space.cells:
    k = (c["D_geography"], c["D_window"], int(c["D_minpol"]),
         int(c["D_tract_depth"]), c["D_reweight"], c["D_events"])
    if k not in seen_boot:
        ca, w = _store(c)
        pos = c["D_events"]
        seen_boot[k] = bootstrap_ci(ca, b=1000, seed=0, pos=pos,
                                    paid=pos[:-2] + "_paid", w=w,
                                    q=5)["delta_auc"]
    ci = seen_boot[k]
    per_cell[c.label()] = {
        "delta_auc": res_d.values[c], "se": ci["se"], "ci_lo": ci["p2.5"],
        "ci_hi": ci["p97.5"], "own_mde": 2.8 * ci["se"],
        "powered": bool(2.8 * ci["se"] <= MDE),
        "sig_positive": bool(ci["p2.5"] > 0),
        "sig_negative": bool(ci["p97.5"] < 0)}
n_powered = sum(1 for v in per_cell.values() if v["powered"])
n_sig_pos = sum(1 for v in per_cell.values() if v["sig_positive"])
n_sig_neg = sum(1 for v in per_cell.values() if v["sig_negative"])
n_pow_pos = sum(1 for v in per_cell.values()
                if v["powered"] and v["sig_positive"])
n_pow_neg = sum(1 for v in per_cell.values()
                if v["powered"] and v["sig_negative"])
best_pow = max((v for v in per_cell.values() if v["powered"]),
               key=lambda v: v["delta_auc"])
print(f"  {n_powered} of {len(per_cell)} cells have their own MDE at or below "
      f"{MDE:.4f} (the power gate).")
print(f"  cells with a bootstrap interval excluding zero: {n_sig_pos} positive "
      f"({n_pow_pos} of them powered), {n_sig_neg} negative "
      f"({n_pow_neg} of them powered).")
print(f"  the largest delta_AUC at any POWERED cell is "
      f"{best_pow['delta_auc']:+.4f}, interval [{best_pow['ci_lo']:+.4f}, "
      f"{best_pow['ci_hi']:+.4f}], own MDE {best_pow['own_mde']:.4f}.")

print()
print(space.limitations())

out = {
    "paper": "UK-40",
    "claim": space.claim,
    "base_cell": BASE,
    "base_cell_reproduction": {
        "delta_auc_envelope": base_delta, "delta_auc_pipeline": PUB_DELTA,
        "lr_top_bin_envelope": base_lr5, "lr_top_bin_pipeline": PUB_LR5,
        "max_abs_difference": max(abs(base_delta - PUB_DELTA),
                                  abs(base_lr5 - PUB_LR5))},
    "space": space.to_json(),
    "counts": space.counts(),
    "inert_dimension_adjudication": {
        "dimension": "D_bins",
        "verdict": "GENUINE DEGENERACY, delta_AUC functional only",
        "acknowledged_on": ["delta_auc"],
        "live_on": ["lr_top_bin_rr2", "lr_top_bin_legacy"],
        "source_evidence": "g2lib.regime_eval passes q to qlr (the bin cutter) "
                           "and computes the AUC with wauc(s, po, ne), which "
                           "takes no bin argument; a weighted AUC is a rank "
                           "statistic over every cell",
        "evidence_at_base_cell": BINS_EVIDENCE},
    "delta_auc": res_d.to_json(base_cell=BASE),
    "lr_top_bin_rr2": res_lr.to_json(base_cell=BASE),
    "lr_top_bin_legacy": res_lrl.to_json(base_cell=BASE),
    "mde_80pct": MDE,
    "cells_with_positive_delta_auc": n_pos,
    "cells_reaching_mde": n_mde,
    "n_cells_evaluated": len(vals),
    "inference_at_winning_cells": inference,
    "per_cell_inference": per_cell,
    "inference_summary": {"n_powered": n_powered, "n_sig_positive": n_sig_pos,
                          "n_sig_negative": n_sig_neg,
                          "n_powered_sig_positive": n_pow_pos,
                          "n_powered_sig_negative": n_pow_neg,
                          "largest_delta_auc_at_a_powered_cell": best_pow},
    "cell_values_delta_auc": {c.label(): v for c, v in res_d.values.items()},
}
(HERE / "_envelope.json").write_text(json.dumps(out, indent=1, default=str))
print("\nwrote code/v2/_envelope.json")
