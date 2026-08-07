"""Zero-effect calibration of the envelope, so the deepest cell cannot be
dismissed as selection over cells.

Uses a2_interval.py's own synthetic construction (LA + year fitted values,
SIGMA = 1.0344, seed 0, 200 replications) but restricted to the family the
MANUSCRIPT names as clean controls: control sets containing both region and
IMD. One design is built, fitted and freed at a time.
"""
import ast
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.abspath(os.path.join(HERE, ".."))
V2 = os.path.join(WS, "code", "v2")
sys.path.insert(0, V2)
A2 = os.path.join(V2, "a2_interval.py")

_tree = ast.parse(open(A2).read())
_cut = next(i for i, n in enumerate(_tree.body)
            if isinstance(n, ast.FunctionDef) and n.name == "build_cell") + 1
NS = {"__name__": "a2_prefix", "__file__": A2}
_cwd = os.getcwd()
os.chdir(V2)
try:
    exec(compile(ast.Module(body=_tree.body[:_cut], type_ignores=[]),
                 A2, "exec"), NS)                       # noqa: S102
finally:
    os.chdir(_cwd)

lil = NS["lil"]
build_cell = NS["build_cell"]
SIGMA, SEED, NREP = NS["SIGMA"], NS["SEED"], 200

FAMILIES = {
    "narrow_manuscript_spec": [
        (cs, t, w, wt) for cs in NS["CONTROL_SETS"] for t in NS["TREATMENTS"]
        for w in NS["WINDOWS"] for wt in NS["WEIGHTS"]
        if {"region", "imd_avg_score"} <= set(cs)],
    "narrow_spec_headline_treatment": [
        (cs, t, w, wt) for cs in NS["CONTROL_SETS"] for t in NS["TREATMENTS"]
        for w in NS["WINDOWS"] for wt in NS["WEIGHTS"]
        if {"region", "imd_avg_score"} <= set(cs)
        and t == "cum_eco_per1000_lag"],
}

# ---- zero-effect outcome: LA + year fitted values plus noise, no treatment --
full = lil.dropna(subset=["fp_rate", "region", "imd_avg_score"]).copy()
la_i = np.unique(full["la_code"].astype(str), return_inverse=True)[1]
yr_i = np.unique(full["year"].astype(str), return_inverse=True)[1]
D = np.hstack([np.eye(la_i.max() + 1)[la_i],
               np.eye(yr_i.max() + 1)[yr_i][:, 1:]])
cf, *_ = np.linalg.lstsq(D, full["fp_rate"].to_numpy(float), rcond=None)
yhat = pd.Series(D @ cf, index=full.index)
rng = np.random.default_rng(SEED)
Y0 = pd.DataFrame(yhat.to_numpy()[:, None] + rng.normal(0.0, SIGMA,
                                                        (len(full), NREP)),
                  index=full.index)
print(f"  zero-effect outcome built on {len(full)} rows, {NREP} replications")

out = {}
for fam, combos in FAMILIES.items():
    coefs, ses, obs = [], [], []
    for cset, treat, window, weight in combos:
        frame, design = build_cell(list(cset), treat, list(window), weight)
        Yd = Y0.reindex(frame.index).to_numpy(float)
        if np.isnan(Yd).any():
            raise SystemExit("synthetic outcome missing rows")
        est = design.fit(Yd)
        coefs.append(np.atleast_1d(est["coef"]))
        ses.append(np.atleast_1d(est["se"]))
        obs.append(design.fit(frame["fp_rate"].to_numpy(float)))
        del frame, design, Yd
    B = np.array(coefs)                       # cells x reps
    S = np.array(ses)
    L = B - 1.96 * S
    from scipy import stats                   # noqa: E402
    ob_b = np.array([float(o["coef"]) for o in obs])
    ob_L = ob_b - 1.96 * np.array([float(o["se"]) for o in obs])
    ob_p = np.array([float(o["p"]) for o in obs])
    # per replication, the family's own extremes
    null_min_b = B.min(axis=0)
    null_min_L = L.min(axis=0)
    # significance share needs p; recompute from t with the design's clusters
    out[fam] = {
        "n_cells": len(combos),
        "observed_min_coef": float(ob_b.min()),
        "observed_min_L": float(ob_L.min()),
        "observed_share_sig_negative": float(((ob_p < 0.05)
                                              & (ob_b < 0)).mean()),
        "null_min_coef_mean": float(null_min_b.mean()),
        "null_min_coef_p05": float(np.percentile(null_min_b, 5)),
        "null_min_coef_p01": float(np.percentile(null_min_b, 1)),
        "null_min_coef_worst": float(null_min_b.min()),
        "null_min_L_mean": float(null_min_L.mean()),
        "null_min_L_p05": float(np.percentile(null_min_L, 5)),
        "null_min_L_worst": float(null_min_L.min()),
        "share_null_reps_at_least_as_deep_coef": float(
            (null_min_b <= ob_b.min()).mean()),
        "share_null_reps_at_least_as_deep_L": float(
            (null_min_L <= ob_L.min()).mean()),
    }
    o = out[fam]
    print(f"\n  [{fam}] {o['n_cells']} cells")
    print(f"    observed  min b {o['observed_min_coef']:+.4f}   "
          f"min L {o['observed_min_L']:+.4f}   "
          f"sig-neg share {o['observed_share_sig_negative']:.3f}")
    print(f"    zero-effect null: min b mean {o['null_min_coef_mean']:+.4f}, "
          f"5th pct {o['null_min_coef_p05']:+.4f}, worst of 200 "
          f"{o['null_min_coef_worst']:+.4f}")
    print(f"    zero-effect null: min L mean {o['null_min_L_mean']:+.4f}, "
          f"5th pct {o['null_min_L_p05']:+.4f}, worst of 200 "
          f"{o['null_min_L_worst']:+.4f}")
    print(f"    replications reaching the observed depth: b "
          f"{o['share_null_reps_at_least_as_deep_coef']:.3f}, L "
          f"{o['share_null_reps_at_least_as_deep_L']:.3f}")

json.dump(out, open(os.path.join(HERE, "envelope_null.json"), "w"), indent=1)
print("\n  written attacks/envelope_null.json")
