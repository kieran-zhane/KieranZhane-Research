"""A1: least-favourable cut over the derived candidate space.

Order: CONTROL-F, then CONTROL-T, then (only if both pass) the real panel.
Writes results/v2_a1.json.
"""

import json
import multiprocessing as mp
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import a1core as A  # noqa: E402
import v2lib as V  # noqa: E402

NREP = 200
NPROC = 4
OUT = os.path.join(V.RESULTS, "v2_a1.json")

_G = {}


def _init():
    cc = V.load_panel()
    P = A.real_panel(cc)
    et, tn = A.derive_event_types()
    _G["cc"] = cc
    _G["P"] = P
    _G["et"] = et
    _G["tn"] = tn
    # size-6 event-key sets realised by the space's own coordinates
    cells = A.enumerate_space(P, et, tn, want_se=False)
    six = sorted({tuple(c["event_keys"]) for c in cells
                  if len(c["event_keys"]) == 6})
    _G["six"] = six
    return cells


def _one(args):
    kind, rep, seedstate = args
    rng = np.random.default_rng(seedstate)
    P0, cc, et, tn = _G["P"], _G["cc"], _G["et"], _G["tn"]
    if kind == "F":
        six = _G["six"]
        redraw = list(six[int(rng.integers(0, len(six)))])
        P = A.synth_panel(cc, P0, rng, np.log(6.5), redraw_keys=set(redraw))
    else:
        redraw = None
        P = A.synth_panel(cc, P0, rng, np.log(3.5), redraw_keys=None)
    cells = A.enumerate_space(P, et, tn, want_se=False)
    if not cells:
        return {"rep": rep, "min": None, "argmin_keys": None,
                "redraw": redraw, "ncells": 0}
    am = min(cells, key=lambda c: c["or"])
    return {"rep": rep, "min": float(am["or"]),
            "argmin_keys": list(am["event_keys"]),
            "argmin_coord": {k: am[k] for k in
                             ("h", "typeset", "composition", "loo",
                              "nprior2", "riskset", "pool", "pctl_thresh",
                              "estimator", "events", "controls")},
            "redraw": redraw, "ncells": len(cells)}


def run_control(kind, seeds):
    with mp.Pool(NPROC, initializer=_init) as pool:
        res = pool.map(_one, [(kind, i, seeds[i]) for i in range(NREP)])
    return res


def main():
    cells = _init()
    ss = np.random.SeedSequence(0)
    seeds = ss.spawn(2 * NREP)

    out = {"seed": 0, "nrep": NREP, "space_cells_real": len(cells)}

    print("CONTROL-F (claim false: 6 of 12 events redrawn uniformly)")
    rf = run_control("F", seeds[:NREP])
    mins_f = np.array([r["min"] for r in rf], float)
    named = sum(1 for r in rf
                if r["argmin_keys"] is not None
                and sorted(r["argmin_keys"]) == sorted(r["redraw"]))
    passF_min = int((mins_f <= 1.50).sum())
    # diagnostics only: they change no pass criterion
    subset = sum(1 for r in rf if r["argmin_keys"] is not None
                 and set(r["argmin_keys"]) <= set(r["redraw"]))
    ovl = float(np.mean([len(set(r["argmin_keys"]) & set(r["redraw"]))
                         / max(1, len(r["argmin_keys"]))
                         for r in rf if r["argmin_keys"] is not None]))
    pcut = sum(1 for r in rf if r.get("argmin_coord")
               and r["argmin_coord"].get("pctl_thresh") is not None)
    print(f"  min<=1.50 on {passF_min}/200 (need >=190); "
          f"argmin names redrawn subset {named}/200 (need >=180)")
    print(f"  [diag] argmin subset-of-redrawn {subset}/200, mean overlap "
          f"{ovl:.3f}, argmin sits on a percentile-cut cell {pcut}/200")
    out["control_F"] = {
        "min_le_1p50": passF_min, "need": 190,
        "argmin_names_redrawn": named, "need_named": 180,
        "diag_argmin_subset_of_redrawn": subset,
        "diag_mean_overlap": ovl,
        "diag_argmin_on_pctl_cut_cell": pcut,
        "min_median": float(np.median(mins_f)),
        "min_p90": float(np.percentile(mins_f, 90)),
        "passes": bool(passF_min >= 190 and named >= 180)}

    print("CONTROL-T (claim true: log OR log(3.5) everywhere)")
    rt = run_control("T", seeds[NREP:])
    mins_t = np.array([r["min"] for r in rt], float)
    passT = int((mins_t >= 3.12).sum())
    print(f"  min>=3.12 on {passT}/200 (need >=190)")
    out["control_T"] = {
        "min_ge_3p12": passT, "need": 190,
        "min_median": float(np.median(mins_t)),
        "min_p10": float(np.percentile(mins_t, 10)),
        "min_max": float(np.max(mins_t)),
        "passes": bool(passT >= 190)}

    out["admissible"] = bool(out["control_F"]["passes"]
                             and out["control_T"]["passes"])
    print(f"ADMISSIBLE: {out['admissible']}")

    # The real run is computed either way; it is REPORTED only if admissible.
    P = _G["P"]
    cellsr = A.enumerate_space(P, _G["et"], _G["tn"], want_se=True)
    ors = np.array([c["or"] for c in cellsr])
    ev6 = [c for c in cellsr if c["events"] >= 6]
    cov1 = [c for c in ev6 if c.get("ci_lo") is not None
            and c["ci_lo"] <= 1.0 <= c["ci_hi"]]
    am = min(cellsr, key=lambda c: c["or"])
    out["real"] = {
        "cells": len(cellsr),
        "min": float(ors.min()), "p05": float(np.percentile(ors, 5)),
        "median": float(np.median(ors)), "max": float(ors.max()),
        "argmin": {k: am[k] for k in
                   ("h", "typeset", "composition", "loo", "nprior2",
                    "riskset", "pool", "pctl_thresh", "estimator",
                    "events", "controls", "or")},
        "share_ci_covering_1": float(len(cov1) / len(ev6)),
        "n_ci_covering_1": len(cov1), "n_cells_ge6": len(ev6),
    }
    # the manuscript's own least-favourable candidates, printed beside
    def find(**kw):
        for c in cellsr:
            if all(c[k] == v for k, v in kw.items()):
                return round(c["or"], 4)
    base = dict(composition="all", loo=None, nprior2=False, pool="all",
                pctl_thresh=None, estimator="mle")
    out["real"]["anchors"] = {
        "h0_riskset_6.50": find(h=0, typeset="all", riskset="risk_set",
                                **base),
        "h4_casecontrol_3.12": find(h=4, typeset="all",
                                    riskset="case_control", **base),
        "h4_drop_amigo_2.63": find(h=4, typeset="drop_amigo",
                                   riskset="case_control", **base),
        "h4_admin_cva_2.98": find(h=4, typeset="admin_and_cva_only",
                                  riskset="case_control", **base),
        "h0_bigbook_9.87": find(h=0, typeset="all", riskset="case_control",
                                composition="all", loo=None, nprior2=False,
                                pool="all", pctl_thresh=0.5,
                                estimator="mle"),
    }
    # minimum restricted to cells whose control pool is not percentile-cut
    sub = [c for c in cellsr if c["pctl_thresh"] is None]
    subm = min(sub, key=lambda c: c["or"])
    out["real"]["min_excluding_pctl_cuts"] = {
        "or": float(subm["or"]),
        "coord": {k: subm[k] for k in ("h", "typeset", "loo", "composition",
                                       "riskset", "pool", "nprior2",
                                       "estimator", "events", "controls")},
        "cells": len(sub)}
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=2, default=str)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    mp.set_start_method("fork")
    main()
