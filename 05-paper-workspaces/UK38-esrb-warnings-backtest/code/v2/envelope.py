"""UK-38 envelope check: the true minimum and maximum of the headline over the
derived product space of specifications, each printed with its winning cell.

THE DEFECT THIS REPLACES
The paper's robustness section moves one knob at a time away from a base cell
(the S3 conditioner set, the full country sample, the 2021Q4 to 2025Q2 window)
and publishes the extremes of those single-dimension sweeps as if they bounded
the specification space. They do not. A star through a base cell touches
1 + sum_d (|D_d| - 1) cells out of prod_d |D_d|. Worse, the measurement window
itself was never a knob at all: the panel builder fixes the base, end and
pre-window quarters as module-level literals and no robustness cut varies them.

WHAT THIS SCRIPT DOES
Derives the space from the pipeline's own source with candidate_space.py,
evaluates the warned coefficient on EVERY admissible cell, and reports the true
extremes with their machine descriptors.

STATISTIC. The warned-minus-control coefficient on the change in the EBA IRB
residential defaulted-loan share between the cell's base and end quarters,
conditional on the cell's conditioner subset, on the sample the cell's minimum
reporting-bank floor leaves. Percentage points, level (magnitude) scale, which
is the scale claim C5 is scoped to. The rank scale is built as a SECOND space
rather than as a further dimension of this one: rank coefficients are not in
percentage points, and a minimum taken over a mixed-unit set bounds nothing.

Stdlib plus numpy and pandas. Deterministic. No network, no subprocesses.
"""

import itertools
import json
import os
import sys
import types

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(os.path.dirname(HERE))
SHARED = os.path.abspath(os.path.join(BASE, "..", "_shared-tools"))
CODE = os.path.join(BASE, "code")
V2 = HERE
PROC = os.path.join(BASE, "data", "processed")
RESULTS = os.path.join(BASE, "results")

sys.path.insert(0, SHARED)
sys.path.insert(0, V2)

# r2common imports scipy only for the Mann-Whitney and rank helpers, neither of
# which this script calls. A stub keeps the import working on a stdlib-plus-
# numpy-plus-pandas interpreter so that the conditioner set and the subset
# enumeration are the PIPELINE's own functions rather than a copy of them.
_scipy = types.ModuleType("scipy")
_scipy.stats = types.ModuleType("scipy.stats")
sys.modules.setdefault("scipy", _scipy)
sys.modules.setdefault("scipy.stats", _scipy.stats)

from candidate_space import (CandidateSpace, Source, SkipCell,  # noqa: E402
                             arg_default, comparison_literals, data_derived,
                             module_literal)
import r2common as rc  # noqa: E402

PANEL = rc.load_panel()
EBA = pd.read_csv(os.path.join(PROC, "eba_rre_country_quarter.csv"),
                  dtype={"Period": str})
QUARTERS = sorted(EBA["Period"].unique())
SHARE = EBA.pivot(index="Period", columns="iso", values="def_share") * 100
BANKS = EBA.pivot(index="Period", columns="iso", values="banks")

# The monetary tightening the paper backtests against opens in 2022Q1. A base
# quarter drawn after it would start the measurement window inside the shock,
# which is a different estimand, so the base levels stop at the last quarter
# before it. The end quarter is unrestricted.
LAST_PRE_TIGHTENING = "202112"
PRE_LAG = 7            # quarters from the pre-window quarter to the base, as
#                        the panel builder's own PPRE-to-P0 distance

_A5 = Source(os.path.join(V2, "r2_a5.py"), audit=False, alias="a5-levels")
_COMMON = Source(os.path.join(V2, "r2common.py"), audit=False,
                 alias="common-levels")
_ATTACK = Source(os.path.join(CODE, "04_attack.py"), audit=False,
                 alias="attack-levels")

KMAX = int(arg_default(_COMMON, "subsets_upto", "kmax").levels[0])
NMIN = int(module_literal(_A5, "NMIN").levels[0])
CUTOFF = arg_default(_COMMON, "derived_indicator_set", "cutoff").levels[0]
INDICATORS, INDICATOR_ROWS = rc.derived_indicator_set(PANEL, CUTOFF)


# --------------------------------------------------------------- level sets
def conditioner_subsets():
    """Every conditioner subset the pipeline's own curve enumerates.

    `derived_indicator_set` reads the admissible conditioners off the panel's
    numeric columns and their measurement dates; `subsets_upto` forms the
    subsets. Both are the pipeline's functions, called here, not re-typed.
    """
    return [tuple(s) for s in rc.subsets_upto(INDICATORS, KMAX)]


def base_quarters():
    """Reporting quarters at or before the last pre-tightening quarter."""
    return [q for q in QUARTERS if q <= LAST_PRE_TIGHTENING]


def end_quarters():
    """Every reporting quarter the EBA transparency panel on disk carries."""
    return list(QUARTERS)


def bank_floors():
    """Reporting-bank floors spanning the pipeline's own thin-cell rule.

    The attack script drops two cells by name. Read off the data that rule is a
    floor on the number of banks reporting the cell, so the levels are the bank
    counts of the named cells, the first count above them, and the no-floor
    level the pipeline's main specification actually uses.
    """
    named = module_literal(_ATTACK, "thin").levels
    counts = BANKS.loc[LAST_PRE_TIGHTENING,
                       [c for c in named if c in BANKS.columns]]
    v = sorted({int(x) for x in counts.to_numpy(dtype=float)})
    return [0] + v + [v[-1] + 1]


# ------------------------------------------------------------- the estimator
def _ols_beta(y, X):
    XtX = X.T @ X
    if np.linalg.matrix_rank(XtX) < X.shape[1]:
        return None
    XtXi = np.linalg.inv(XtX)
    beta = XtXi @ X.T @ y
    resid = y - X @ beta
    n, k = X.shape
    s2 = resid @ resid / (n - k)
    se = float(np.sqrt(XtXi[0, 0] * s2))
    return float(beta[0]), se


def _rank(v):
    return pd.Series(v).rank(method="average").to_numpy()


_FRAME_CACHE = {}


def _frame(t0, t1, floor):
    """Outcome, warned indicator and every conditioner, on the cell's window."""
    key = (t0, t1, floor)
    if key in _FRAME_CACHE:
        return _FRAME_CACHE[key]
    s0, s1 = SHARE.loc[t0], SHARE.loc[t1]
    i = QUARTERS.index(t0)
    pre = QUARTERS[max(0, i - PRE_LAG)]
    y = (s1 - s0)
    keep = ((BANKS.loc[t0].reindex(y.index).fillna(0) >= floor)
            & (BANKS.loc[t1].reindex(y.index).fillna(0) >= floor))
    idx = [c for c in y.index[keep & y.notna()] if c in PANEL.index]
    df = pd.DataFrame(index=idx)
    df["y"] = y.reindex(idx)
    df["w"] = PANEL["warned"].reindex(idx).astype(float)
    for col in INDICATORS:
        if col == "eba_t0_share_pct":
            df[col] = s0.reindex(idx)
        elif col == "eba_pre_share_pct":
            df[col] = SHARE.loc[pre].reindex(idx)
        elif col == "d_pre_pp":
            df[col] = (s0 - SHARE.loc[pre]).reindex(idx)
        else:
            df[col] = PANEL[col].reindex(idx)
    df = df[df["w"].notna()]
    _FRAME_CACHE[key] = df
    return df


def make_statistic(scale, record):
    def statistic(cell):
        ctrls = list(cell["D_conditioner_subset"])
        df = _frame(cell["D_base_quarter"], cell["D_end_quarter"],
                    cell["D_bank_floor"])
        dd = df[["y", "w"] + ctrls].dropna()
        if len(dd) < NMIN:
            raise SkipCell(
                f"{len(dd)} countries carry every column of this cell, below "
                f"the {NMIN} the pipeline's own curve requires")
        if dd["w"].nunique() < 2:
            raise SkipCell("the cell leaves only one side of the contrast")
        y = dd["y"].to_numpy(float)
        w = dd["w"].to_numpy(float)
        Z = dd[ctrls].to_numpy(float) if ctrls else np.empty((len(dd), 0))
        if scale == "rank":
            y = _rank(y)
            Z = (np.column_stack([_rank(Z[:, j]) for j in range(Z.shape[1])])
                 if Z.shape[1] else Z)
        X = np.hstack([w.reshape(-1, 1), np.ones((len(dd), 1)), Z])
        fit = _ols_beta(y, X)
        if fit is None:
            raise SkipCell("the design matrix is rank deficient in this cell")
        beta, se = fit
        rkey = ("+".join(ctrls) or "(none)") + f"|{cell['D_base_quarter']}|{cell['D_end_quarter']}|{cell['D_bank_floor']}"
        record[rkey] = {
            "beta": round(beta, 4), "se": round(se, 4), "n": int(len(dd)),
            "n_warned": int(dd["w"].sum()), "controls": ctrls,
            "base": cell["D_base_quarter"], "end": cell["D_end_quarter"],
            "floor": cell["D_bank_floor"]}
        return beta
    return statistic


# ---------------------------------------------------------------- the space
DISMISSALS = [
    ("levels:fbba40402a",
     "the two deterioration thresholds, 0.0 and 0.25 basis points, looped at "
     "03_headline.py:77. That loop sits inside the binary leg, which the "
     "source itself labels a WITHDRAWN arm: its own comment records that no "
     "claim rests on those lines and that they survive only so the script "
     "still reproduces results/headline.json. A threshold is a real "
     "specification choice in general, but the envelope must not range over "
     "an arm the paper has retracted, because doing so would put a withdrawn "
     "statistic back inside a published bound."),
    ("name:BOOM",
     "the two boom conditioners are members of the derived conditioner set "
     "that D_conditioner_subset already enumerates; naming them again would be "
     "the same knob under a second name."),
    ("name:SHOCK",
     "the experienced-shock conditioners are measured after the base quarter, "
     "and the pipeline's own conditioner rule excludes any column measured "
     "after the cutoff. They are outside the conditioner set by the code's own "
     "rule rather than a level of it, and the specification that uses them is "
     "reported separately in the manuscript with its own sample size."),
    ("name:SPECS",
     "the six named specifications are six points of D_conditioner_subset, "
     "which enumerates every subset the pipeline's own curve forms. That named "
     "ladder is the star this envelope replaces."),
    ("name:SPECS_SILC",
     "the SILC ladder estimates a different outcome in a different measurement "
     "system, so its coefficient is not commensurable with the EBA coefficient "
     "this envelope bounds. It carries its own claim and its own numbers."),
    ("name:cols",
     "the column list assembled for the jackknife is one conditioner subset "
     "plus the outcome and the warned indicator, all of them levels or "
     "fixtures of dimensions already claimed."),
    ("name:out",
     "the output dictionary written to results/attack.json is a container for "
     "results, not a parameter of any estimate. The same key covers the "
     "identically named container in 03_headline.py."),
    ("name:EURO",
     "the euro-area membership set is a fixed mapping that attaches a policy "
     "rate to each country. No cell of this space changes which countries are "
     "euro members, and the currency-regime split is a subsample question the "
     "manuscript reports separately."),
    ("name:meta",
     "the metadata dictionary written to results/panel.json documents the "
     "panel; no estimate reads it."),
    ("02_panel.py:165",
     "the coverage comprehension counts non-missing values column by column "
     "for the run log. It selects no sample and enters no estimate."),
    ("03_headline.py:73",
     "the two deterioration thresholds are the definition of a hit in the "
     "binary contingency arm, and that arm is WITHDRAWN: the register drops "
     "Finding 6 in full because its own minimum detectable effects make a null "
     "on it uninformative, and no surviving claim rests on it. It is not a "
     "knob of the continuous coefficient this envelope bounds. Recorded here "
     "so that the withdrawal, not an oversight, is what removes it."),
]


def build_space(scale):
    space = CandidateSpace(
        paper="UK-38",
        claim=("C5 warned coefficient on the EBA IRB residential "
               f"defaulted-share change, {scale} scale"))
    panel_src = space.add_source(os.path.join(CODE, "02_panel.py"),
                                 alias="02_panel.py")
    attack_src = space.add_source(os.path.join(CODE, "04_attack.py"),
                                  alias="04_attack.py")
    space.add_source(os.path.join(CODE, "03_headline.py"),
                     alias="03_headline.py")
    space.add_source(os.path.join(CODE, "g2_common.py"), alias="g2_common.py")

    space.add_dimension(
        "D_conditioner_subset",
        data_derived(conditioner_subsets,
                     arg_default(_COMMON, "subsets_upto", "kmax"),
                     "every subset up to the enumerated maximum size of the "
                     "conditioner set that r2common.derived_indicator_set "
                     "reads off the panel's numeric columns and their "
                     "measurement dates"))
    space.add_dimension(
        "D_base_quarter",
        data_derived(base_quarters,
                     comparison_literals(panel_src, "tag"),
                     "reporting quarters at or before the last pre-tightening "
                     "quarter, read off the EBA transparency panel on disk; "
                     "the panel builder fixes this to one quarter as P0"))
    space.add_dimension(
        "D_end_quarter",
        data_derived(end_quarters,
                     comparison_literals(panel_src, "tag"),
                     "every reporting quarter read off the EBA transparency "
                     "panel on disk; the panel builder fixes this to one "
                     "quarter as P1"))
    space.add_dimension(
        "D_bank_floor",
        data_derived(bank_floors,
                     module_literal(attack_src, "thin"),
                     "reporting-bank floors spanning the cells the attack "
                     "script names as thin, read off the EBA panel's own bank "
                     "counts"))

    space.exclude_when(
        "end_at_or_before_base",
        lambda c: c["D_end_quarter"] <= c["D_base_quarter"],
        kind="degenerate",
        reason="the outcome is the change between the two quarters. It is "
               "identically zero when they coincide, and when the end precedes "
               "the base the pair names the same window read backwards.")
    space.exclude_when(
        "pretrend_undefined_at_first_quarter",
        lambda c: (c["D_base_quarter"] == QUARTERS[0]
                   and "d_pre_pp" in c["D_conditioner_subset"]),
        kind="undefined",
        reason="the pre-window trend is the change from an earlier quarter up "
               "to the base quarter, and the panel publishes no quarter before "
               "its first, so at that base the conditioner enters no formula.")
    space.exclude_when(
        "window_closes_before_the_episode_backtested",
        lambda c: c["D_end_quarter"] <= LAST_PRE_TIGHTENING,
        kind="out_of_universe",
        reason="the estimand is the realised distress record of the 2022 to "
               "2025 tightening episode. A window that closes in 2021Q4 or "
               "earlier measures no part of that episode, so the pair names a "
               "period the register places outside the quantity being "
               "estimated.")
    space.exclude_when(
        "conditioner_below_the_published_coverage_floor",
        lambda c: bool({"dsr_2021q4", "mir_out_2021m12"}
                       & set(c["D_conditioner_subset"])),
        kind="not_published",
        reason="the BIS publishes a household debt service ratio for 12 of the "
               "31 register countries and the ECB publishes an outstanding "
               "mortgage rate for 18, of which 12 and 15 respectively also "
               "carry the outcome. No cell containing either can be fitted at "
               "the minimum sample the pipeline's own conditioner curve "
               "requires, and the register drops both as horse-race findings "
               "on the same coverage ground.")
    space.exclude_when(
        "pre_share_duplicates_base_share",
        lambda c: (c["D_base_quarter"] == QUARTERS[0]
                   and "eba_pre_share_pct" in c["D_conditioner_subset"]
                   and "eba_t0_share_pct" in c["D_conditioner_subset"]),
        kind="structural",
        reason="at the first quarter of the panel the pre-window share and the "
               "base-quarter share are the same column, so the pair is not a "
               "distinct specification.")

    for key, why in DISMISSALS:
        space.dismiss(key, why)
    return space


def _fl_p(scale, controls, base, end, floor, n_perm=100000, seed=0):
    """Freedman-Lane permutation p for the warned coefficient in one cell.

    The same kernel as g2_common.fl_permutation_p, re-implemented on numpy
    alone so it runs on the interpreter available here. Two-sided on |t|.
    """
    df = _frame(base, end, floor)
    dd = df[["y", "w"] + list(controls)].dropna()
    y = dd["y"].to_numpy(float)
    w = dd["w"].to_numpy(float)
    Z = dd[list(controls)].to_numpy(float) if controls else np.empty((len(dd), 0))
    if scale == "rank":
        y = _rank(y)
        Z = (np.column_stack([_rank(Z[:, j]) for j in range(Z.shape[1])])
             if Z.shape[1] else Z)
    n = len(y)
    Zfull = np.hstack([np.ones((n, 1)), Z])
    X = np.hstack([w.reshape(-1, 1), Zfull])
    XtXi = np.linalg.inv(X.T @ X)
    beta = XtXi @ X.T @ y
    resid = y - X @ beta
    k = X.shape[1]
    s2 = resid @ resid / (n - k)
    se = float(np.sqrt(XtXi[0, 0] * s2))
    t_obs = float(beta[0] / se)
    ZtZi = np.linalg.inv(Zfull.T @ Zfull)
    b_red = ZtZi @ Zfull.T @ y
    f_red = Zfull @ b_red
    e_red = y - f_red
    rng = np.random.default_rng(seed)
    H = XtXi @ X.T
    idx = np.argsort(rng.random((n_perm, n)), axis=1)
    Ystar = f_red[None, :] + e_red[idx]
    Beta = Ystar @ H.T
    Res = Ystar - Beta @ X.T
    s2s = np.einsum("bn,bn->b", Res, Res) / (n - k)
    Tstar = Beta[:, 0] / np.sqrt(s2s * XtXi[0, 0])
    p = float((1 + np.sum(np.abs(Tstar) >= abs(t_obs))) / (n_perm + 1))
    return {"beta": round(float(beta[0]), 4), "se": round(se, 4),
            "n": int(n), "n_warned": int(dd["w"].sum()), "perm_p": round(p, 5),
            "controls": list(controls), "base": base, "end": end,
            "floor": int(floor)}


def certify(scale, cells):
    """Extremes over the whole space and over two named sub-spaces, each with
    a permutation p computed at the cell that produced it."""
    def pick(pred):
        sub = sorted(((v["beta"], k) for k, v in cells.items() if pred(cells[k])))
        return cells[sub[0][1]], cells[sub[-1][1]]

    published = (lambda v: v["base"] == "202112" and v["end"] == "202506")
    c5_scope = (lambda v: "eba_t0_share_pct" in v["controls"]
                and bool({"boom_hpi_15_21", "d_hh_debt_15_21"}
                         & set(v["controls"])))
    out = {}
    named = {
        "whole_space": pick(lambda v: True),
        "published_window": pick(published),
        "c5_scope": pick(c5_scope),
    }
    for label, (lo, hi) in named.items():
        out[label] = {
            "n_cells": sum(1 for v in cells.values()
                           if (label != "published_window" or published(v))
                           and (label != "c5_scope" or c5_scope(v))),
            "min": _fl_p(scale, lo["controls"], lo["base"], lo["end"],
                         lo["floor"]),
            "max": _fl_p(scale, hi["controls"], hi["base"], hi["end"],
                         hi["floor"]),
        }
    out["base_cell"] = _fl_p(
        scale, ["eba_t0_share_pct", "boom_hpi_15_21", "d_hh_debt_15_21"],
        "202112", "202506", 0)
    out["unconditional_base_cell"] = _fl_p(scale, [], "202112", "202506", 0)
    return out


def main():
    payload = {"paper": "UK-38",
               "statistic": "warned coefficient on the EBA IRB residential "
                            "defaulted-share change",
               "conditioner_set": INDICATORS,
               "conditioner_set_rows": INDICATOR_ROWS,
               "kmax": KMAX, "nmin": NMIN, "cutoff": CUTOFF,
               "spaces": {}}
    for scale in ("level", "rank"):
        space = build_space(scale)
        space.build()
        record = {}
        res = space.extremes(make_statistic(scale, record))
        print(space.summary())
        print(space.limitations())
        print(res.report(title=f"UK-38 headline envelope, {scale} scale"))
        cert = certify(scale, record)
        print(f"\nCERTIFIED CELLS, {scale} scale")
        for k, v in cert.items():
            print(f"  {k}: {json.dumps(v, default=str)}")
        payload["spaces"][scale] = {
            "space": json.loads(json.dumps(space.to_json(), default=str)),
            "extremes": json.loads(json.dumps(res.to_json(), default=str)),
            "certified": cert,
            "cells": record,
        }
    with open(os.path.join(RESULTS, "envelope.json"), "w") as f:
        json.dump(payload, f, indent=2, default=str)
    print("\nwrote results/envelope.json")


if __name__ == "__main__":
    main()
