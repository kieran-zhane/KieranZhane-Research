"""A1. Derived one-at-a-time specification space (attacks C2, through it C1).

Run unchanged on: claim-false synthetic (must OVERTURN), claim-true synthetic
(must SURVIVE), then the real series.
"""
import json
import sys
import time

import numpy as np
import pandas as pd

import v2common as V

OUT = V.RESULTS / "v2"
OUT.mkdir(exist_ok=True)
NBOOT = 4000


def build_space(ew):
    """Derive every dimension mechanically, then the one-at-a-time set S."""
    dims, found, loops = V.derive_dimensions()
    starts, start_drop = V.derive_fit_starts(ew)
    orders = V.derive_trend_orders(ew)
    blocks = V.derive_covid_blocks()
    hac = V.derive_hac_lags(96)
    subs = V.derive_step_subsets()
    seas = ["month", "harm2", "none"]          # month_dummies / n_harm literals in code
    series = ["DRO_NSA", "DRO_SA"]             # the DRO outcome, NSA or X-13 SA
    space = {"fit_start": starts, "trend_order": orders, "covid_block": blocks,
             "hac_lags": hac, "step_subset": subs, "seasonality": seas,
             "announcement": [True, False], "workday_term": [True, False],
             "outcome_series": series}
    return space, dims, {"fit_start_dropped": start_drop}


def cells_of(space):
    base = dict(fit_start=pd.Period("2015-01", "M"), order=1, seasonality="month",
                use_workdays=True, covid=V.C.COVID_BLOCK, hac_lags=6,
                steps=("step_2021_06", "step_2023_02", "step_2023_10"),
                announce=True, ycol="DRO_NSA")
    cells = [("primary", dict(base))]
    for s in space["fit_start"]:
        if s != base["fit_start"]:
            cells.append((f"fit_start={s}", {**base, "fit_start": s}))
    for o in space["trend_order"]:
        if o != base["order"]:
            cells.append((f"trend_order={o}", {**base, "order": o}))
    for b in space["covid_block"]:
        if b != base["covid"]:
            lab = "none" if b is None else f"{b[0]}:{b[1]}"
            cells.append((f"covid_block={lab}", {**base, "covid": b}))
    for h in space["hac_lags"]:
        if h != base["hac_lags"]:
            cells.append((f"hac_lags={h}", {**base, "hac_lags": h}))
    for su in space["step_subset"]:
        if su != base["steps"]:
            cells.append((f"steps={'+'.join(su) if su else 'none'}",
                          {**base, "steps": su}))
    for s in space["seasonality"]:
        if s != base["seasonality"]:
            cells.append((f"seasonality={s}", {**base, "seasonality": s}))
    cells.append(("announcement=off", {**base, "announce": False}))
    cells.append(("workday_term=off", {**base, "use_workdays": False}))
    for y in space["outcome_series"]:
        if y != base["ycol"]:
            cells.append((f"outcome_series={y}", {**base, "ycol": y}))
    return cells


def run_a1(ew, tag, verbose=True):
    space, dims, extra = build_space(ew)
    cells = cells_of(space)
    kept, dropped = [], []
    t0 = time.time()
    for lab, kw in cells:
        r = V.fit_cell(ew, *V.POST12, n_boot=NBOOT, **kw)
        if not r["admissible"] or not np.isfinite(r.get("excess_point", np.nan)):
            dropped.append({"cell": lab, "reason": r.get("reason", "nonfinite")})
            continue
        kept.append({"cell": lab, "excess": float(r["excess_point"]),
                     "lo95": float(r.get("excess_lo95", np.nan)),
                     "hi95": float(r.get("excess_hi95", np.nan)),
                     "pct": float(r["pct_excess_point"]),
                     "n_fit": r["n_fit"], "p": r["n_params"]})
    ex = np.array([c["excess"] for c in kept])
    spans = [c for c in kept if np.isfinite(c["lo95"]) and c["lo95"] <= 0 <= c["hi95"]]
    m = float(ex.min())
    z = float(len(spans) / len(kept))
    argmin = min(kept, key=lambda c: c["excess"])
    argmax = max(kept, key=lambda c: c["excess"])
    if m <= 0 or z >= 0.25:
        verdict = "OVERTURNED"
    elif m < 2605 or 0.10 <= z < 0.25:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    res = {"tag": tag, "n_cells_built": len(cells), "n_retained": len(kept),
           "n_dropped": len(dropped), "dropped": dropped[:40],
           "dimension_cardinality": {k: len(v) for k, v in space.items()},
           "m_min_excess": m, "argmin": argmin, "argmax": argmax,
           "z_share_spanning_zero": z, "n_spanning_zero": len(spans),
           "spanning_cells": [c["cell"] for c in spans][:25],
           "verdict": verdict, "seconds": round(time.time() - t0, 1)}
    if verbose:
        print(f"[A1 {tag}] cells {len(cells)} retained {len(kept)} dropped {len(dropped)}"
              f"  m={m:,.0f} ({argmin['cell']})  max={argmax['excess']:,.0f} "
              f"({argmax['cell']})  z={z:.3f}  -> {verdict}  [{res['seconds']}s]")
    return res, kept


def main():
    ew = V.load()
    out = {}
    # ---- positive control, claim FALSE: no step anywhere
    false_df, meta_f = V.synth_series(ew, mult=None, seed=0)
    out["control_false"], _ = run_a1(false_df, "control_false")
    # ---- positive control, claim TRUE: +24.7 per cent from 2024-04
    mult = V.step_mult(pd.Period("2024-04", "M"), 1.247, ew)
    true_df, meta_t = V.synth_series(ew, mult=mult, seed=0)
    out["control_true"], _ = run_a1(true_df, "control_true")
    out["controls_pass"] = (out["control_false"]["verdict"] == "OVERTURNED"
                            and out["control_true"]["verdict"] == "SURVIVES")
    out["admissible"] = bool(out["controls_pass"])
    if out["admissible"]:
        out["real"], kept = run_a1(ew, "real")
        out["real"]["cells_sorted"] = sorted(
            [{k: c[k] for k in ("cell", "excess", "lo95", "hi95", "pct")} for c in kept],
            key=lambda c: c["excess"])[:15]
    else:
        out["real"] = {"verdict": "NOT RUN: attack inadmissible"}
    out["control_meta"] = {"phi_false": meta_f["phi"], "phi_true": meta_t["phi"]}
    (OUT / "a1.json").write_text(json.dumps(out, indent=2, default=str))
    print(json.dumps({k: (v if not isinstance(v, dict) else v.get("verdict"))
                      for k, v in out.items()}, indent=2, default=str))


if __name__ == "__main__":
    main()
