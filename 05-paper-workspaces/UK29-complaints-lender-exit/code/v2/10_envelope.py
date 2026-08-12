"""UK-29 envelope, stage 2: evaluate the headline odds ratio over the derived space.

Stage 1 (attacks/ENVELOPE-CHECK.md, probe of 8 August 2026) established that the
pipeline varies exactly ONE dimension bearing on the headline: the horizon h,
swept by literal loops in 03_attack.py (lines 162, 197 and 212; the line-192
loop bounds itself at runtime and does not resolve statically). This stage
builds that space with the shared tool, evaluates the case-control odds ratio
per within-period standard deviation at every admissible cell, and writes the
true extremes with their winning cells.

Deterministic: the statistic is a maximum-likelihood logit refit per cell with
no random draws. SEED enters only through uk29lib's module constant. Single
process, no subprocesses. Reproduction is guarded: the five ladder cells the
pipeline itself computed (h = 0..4) must match results/attack.json to 1e-6
before any extreme is reported.

Outputs: code/v2/envelope.json (space, dismissals, per-cell values, extremes),
console log to code/v2/envelope.log via shell redirection.
"""

import json
import os
import sys
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(WS, "code"))
sys.path.insert(0, os.path.join(os.path.dirname(WS), "_shared-tools"))

import uk29lib as L  # noqa: E402
from candidate_space import (  # noqa: E402
    CandidateSpace, SkipCell, UnderEnumerationError, for_loop_levels)

warnings.filterwarnings("ignore")


def p(line=""):
    print(line, flush=True)


# ===========================================================================
# 1. The space, derived from the pipeline source. No level typed by hand.
# ===========================================================================
space = CandidateSpace(
    paper="UK-29",
    claim="verified-exit odds ratio per sd of log window-adjusted complaints "
          "intensity, case-control convention of 03_attack.py")
lib = space.add_source(os.path.join(WS, "code", "uk29lib.py"), alias="uk29lib")
head = space.add_source(os.path.join(WS, "code", "02_headline.py"),
                        alias="02_headline")
atk = space.add_source(os.path.join(WS, "code", "03_attack.py"),
                       alias="03_attack")

space.add_dimension("D_horizon", for_loop_levels(atk, target="h"),
                    sort_key=lambda v: v)

# Every other varying construct the audit flags, dismissed with its reading
# from stage 1: an input, an index, a resampling count, an optimiser or parser
# setting, or a results-object schema. None is a specification choice for the
# headline. The build below refuses until every one is judged.
DISMISSALS = {
    # --- uk29lib.py ---
    "name:PERIOD_ORDER": "the panel's half-yearly time index (2009-2026), the "
                         "calendar the data lives on, not an estimator choice",
    "name:MONTHS": "month-name vocabulary for parsing published reporting-"
                   "window strings; a parser input, not a specification",
    "name:FAILED_LENDERS": "the verified exit roster fixed at Stage 0 before "
                           "any estimation: the event set is an input to the "
                           "estimand, not a knob of the estimator",
    "name:FOS_STOP": "stop-word set for FOS business-name normalisation; "
                     "changes the name join, which stage 1 records as fixed "
                     "in code and never swept",
    "kw:header": "pandas read_excel header arguments for the two published "
                 "workbook layouts; spreadsheet parsing, not specification",
    "kw:sheet_name": "pandas read_excel sheet selectors for the published "
                     "workbooks; spreadsheet parsing, not specification",
    # --- 02_headline.py ---
    "name:NPERM": "permutation draw count (2,000): resampling effort for the "
                  "null, not a specification of the point estimate",
    "kw:method": "optimiser routine names for the same maximum-likelihood "
                 "logit fit; numerical settings, not specifications",
    "kw:maxiter": "optimiser iteration caps; numerical settings, not "
                  "specifications",
    "name:out": "results-object schema keys (the output dict literal); "
                "bookkeeping, not a varying quantity",
    # --- 03_attack.py ---
    "kw:ndraw": "permutation draw count for the AUC null; resampling effort, "
                "not a specification of the odds ratio",
    "kw:value_col": "the AUC helper's column argument, called with its "
                    "default 'z' and with 'uphold_dev' for the companion "
                    "uphold signal, a different statistic with its own "
                    "ladder; not a knob of the headline odds ratio",
    "kw:ctrl": "control-frame argument switching between the full control "
               "set and attack 2's restricted frames (big-book, scale/surge "
               "coverage); those are attack 2's sub-analyses of different "
               "statistics, not cells of the headline sweep",
    "uk29lib.py:31": "the comprehension iterables (years 2009-2026, h1/h2) "
                     "that build PERIOD_ORDER, the panel's time index; the "
                     "calendar, not an estimator choice",
    "02_headline.py:130": "range(NPERM) permutation-draw loops; resampling "
                          "effort for the null, not specification",
    "name:ppi": "results-object schema keys of the PPI-separation block; "
                "bookkeeping, not a varying quantity",
    "name:order": "the SURVIVES/WEAKENED/OVERTURNED verdict ordering map; "
                  "bookkeeping for the attack verdict, not a specification",
    "kw:ignore_index": "pandas concat argument at two call sites; frame "
                       "plumbing, not a specification choice",
}

try:
    space.build()
except UnderEnumerationError as exc:
    for key, why in DISMISSALS.items():
        try:
            space.dismiss(key, why)
        except Exception:
            pass
    # anything still unclaimed is dismissed only if it is a results-schema or
    # printing construct; otherwise the second build() below raises loudly.
    try:
        space.build()
    except UnderEnumerationError as exc2:
        leftover = [c for c in space._unclaimed]
        for c in leftover:
            p(f"UNCLAIMED after dismissals: {c.line()}")
        raise

p(space.summary())
p()

# ===========================================================================
# 2. The statistic: 03_attack.py's ladder cell, replicated exactly.
# ===========================================================================
cc = pd.read_csv(os.path.join(L.PROCESSED, "cc_panel.csv"))

events = {}
exiter_rows = set()
for key, (label, exit_year, aliases) in L.FAILED_LENDERS.items():
    sub = cc[L.alias_mask(cc["firm_name"].str.lower(), aliases)]
    if not len(sub):
        continue
    exiter_rows |= set(sub.index)
    pre = sub[sub["end_year"] < exit_year].sort_values("pidx")
    if len(pre):
        events[key] = {"label": label, "exit_year": exit_year,
                       "pre_indices": [int(i) for i in pre.index]}

controls = cc.drop(index=sorted(exiter_rows)).copy()
controls = controls[controls["z"].notna()]


def fit_case_control(case_idx, xcols, ctrl=None):
    ctrl = controls if ctrl is None else ctrl
    cases = cc.loc[sorted(case_idx)].copy()
    cases["event"] = 1
    ctl = ctrl.copy()
    ctl["event"] = 0
    df = pd.concat([cases, ctl], ignore_index=False)
    df = df.dropna(subset=xcols)
    X = sm.add_constant(df[xcols].astype(float))
    y = df["event"].astype(float)
    groups = np.asarray(df["nk"])
    try:
        m = sm.Logit(y, X).fit(disp=0, method="newton", maxiter=200,
                               cov_type="cluster",
                               cov_kwds={"groups": groups})
    except Exception:
        m = sm.Logit(y, X).fit(disp=0, method="bfgs", maxiter=500)
    se = dict(zip(X.columns, m.bse))
    pv = dict(zip(X.columns, m.pvalues))
    return (dict(zip(X.columns, m.params)), se, pv,
            int(df["event"].sum()), int(len(df)))


def cell_detail(h):
    """(or_per_sd, events, rows, beta, se, wald_p) at horizon h, or None."""
    case_idx = []
    for k, v in events.items():
        pre = v["pre_indices"]
        if len(pre) > h:
            case_idx.append(pre[-1 - h])
    if len(case_idx) < 4:
        return None                      # the pipeline's own ladder floor
    b, se, pv, ne, nn = fit_case_control(case_idx, ["z"])
    return {"h": int(h), "or_per_sd": float(np.exp(b["z"])),
            "beta": float(b["z"]), "cluster_se": float(se["z"]),
            "wald_p": float(pv["z"]), "events": ne, "rows": nn}


DETAILS = {}


def statistic(cell):
    h = cell["D_horizon"]
    d = cell_detail(h)
    if d is None:
        raise SkipCell(f"fewer than 4 events reach horizon {h}; the "
                       f"pipeline's own ladder floor")
    DETAILS[h] = d
    return d["or_per_sd"]


# ===========================================================================
# 3. Reproduction guard: the pipeline's own cells must match attack.json.
# ===========================================================================
stored = json.load(open(os.path.join(L.RESULTS, "attack.json")))
ladder = stored["attack1"]["timing_ladder"]
p("Reproduction guard against results/attack.json timing_ladder:")
for hs, v in sorted(ladder.items(), key=lambda kv: int(kv[0])):
    mine = cell_detail(int(hs))
    diff = abs(mine["or_per_sd"] - v["or_per_sd"])
    p(f"  h={hs}: stored {v['or_per_sd']:.6f}  refit {mine['or_per_sd']:.6f}"
      f"  |diff| {diff:.2e}")
    assert diff < 1e-6, f"h={hs} does not reproduce"
p("All five pipeline cells reproduce to 1e-6.\n")

# ===========================================================================
# 4. Extremes over the space, winning cells attached by construction.
# ===========================================================================
res = space.extremes(statistic)
p(res.report(title="UK-29 odds ratio over the derived horizon space",
             direction="min",
             base_cell={"D_horizon": 0}))
p()
p("Per-cell values:")
for c in sorted(res.values, key=lambda c: c["D_horizon"]):
    d = DETAILS[c["D_horizon"]]
    p(f"  {c.label()}: OR {res.values[c]:.4f} on {d['events']} events "
      f"({d['rows']} rows; cluster SE {d['cluster_se']:.4f}, "
      f"Wald p {d['wald_p']:.2e})")

out = {
    "space": space.to_json(),
    "extremes": res.to_json(base_cell={"D_horizon": 0}),
    "per_cell": {str(c["D_horizon"]): {"value": v, **DETAILS[c["D_horizon"]]}
                 for c, v in res.values.items()},
    "reproduction_guard": {h: ladder[h]["or_per_sd"] for h in ladder},
}
with open(os.path.join(HERE, "envelope.json"), "w") as fh:
    json.dump(out, fh, indent=2, default=str)
p(f"\nWrote {os.path.join(HERE, 'envelope.json')}")
