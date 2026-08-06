"""A1: is the abstract's lower endpoint 0.318 a minimum over a hand-listed set.

Order is mandatory. Both positive controls are built and run BEFORE the attack
touches real data. Neither control is adjusted.

FALSIFICATION (register, verbatim): OVERTURNED if LAMBDA_MIN < 0.230; WEAKENED
if 0.230 <= LAMBDA_MIN < 0.318; SURVIVES if LAMBDA_MIN >= 0.318. Pre-specified
fallback if the claim-true control fails: threshold becomes the 5th percentile
of the LAMBDA_MIN distribution over 200 claim-true synthetic draws.

Deterministic. SEED = 0.
"""

import json
import os
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E  # noqa: E402
import v2common as V  # noqa: E402
from a1lib import Grid  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(V.SEED)
p = V.load_panel()
MIX, QUALITY = V.control_blocks(p)
y_real = p.s2_share.to_numpy(float)
out = {"attack": "A1", "seed": V.SEED}

t0 = time.time()
G = Grid(p)
print(f"grid: {len(G.cuts)} distinct admissible sample cuts x {len(G.d1)} specs x "
      f"{len(G.d3)} tail treatments = {G.n_cells} cells  [{time.time()-t0:.1f}s]")
out["grid"] = {"n_distinct_cuts": len(G.cuts), "specs": G.d1, "tails": G.d3,
               "n_cells": G.n_cells, "d2": G.g["d2"], "d4": G.g["d4"],
               "d5": G.g["d5"], "d6": G.g["d6"]}

# ------------------------------------------------- estimator equivalence check
print("\n== equivalence of the fast engine and the published estimator")
idx = rng.choice(len(G.cuts), size=40, replace=False)
worst = 0.0
for i in idx:
    cut = G.cuts[int(i)]
    sub = p.iloc[cut["rows"]]
    for sp in G.d1:
        extra = ["NSA"] if sp == "S4" else None
        rv, kv, _ = V.residualise(sub, "s2_share", MIX + QUALITY, extra)
        lam_v = V.variance_components(sub.LEI_Code.to_numpy(), rv, kv)["style_share"]
        r, k = E.resid_on_basis(G.Q[sp], y_real, cut["rows"])
        lam_f = E.vc_fast(G.codes[cut["rows"]], r, k)["style_share"]
        worst = max(worst, abs(lam_v - lam_f))
print(f"  40 random cells x 2 specs: max |lambda_fast - lambda_published| = {worst:.2e}")
out["engine_equivalence_max_abs_diff"] = float(worst)
assert worst < 1e-8, "fast engine does not reproduce the published estimator"

# --------------------------------------------------------- synthetic machinery
r_s3, k_s3 = E.resid_on_basis(G.Q["S3"], y_real)
vc0 = E.vc_fast(G.codes, r_s3, k_s3)
fitted = y_real - r_s3
sd_eps = np.sqrt(vc0["sigma2_eps"])
Ti = p.groupby("LEI_Code").size()
Ti_by_code = Ti.reindex(G.banks).to_numpy()
short = (Ti_by_code < 16).astype(float)
nb = len(G.banks)
print(f"\nobserved S3: lambda {vc0['style_share']:.4f}, sd_mu {vc0['sd_mu_pp']:.2f} pp, "
      f"sd_eps {vc0['sd_eps_pp']:.2f} pp; {int(short.sum())} of {nb} banks report < 16 quarters")


def synth(sd_mu, mask, rs):
    mu = rs.normal(0.0, sd_mu, size=nb) * mask
    eps = rs.normal(0.0, sd_eps, size=len(p))
    return fitted + mu[G.codes] + eps


def lam_full(yv):
    r, k = E.resid_on_basis(G.Q["S3"], yv)
    return E.vc_fast(G.codes, r, k)["style_share"]


def calibrate(mask, target=0.55):
    lo, hi = 1e-4, 0.5
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        lam = np.median([lam_full(synth(mid, mask, np.random.default_rng(1000 + j)))
                         for j in range(5)])
        if lam < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ============================== POSITIVE CONTROL 1: CLAIM FALSE (must OVERTURN)
print("\n== positive control, CLAIM FALSE: persistent component only among banks "
      "reporting fewer than 16 quarters")
sd_false = calibrate(short)
y_false = synth(sd_false, short, np.random.default_rng(V.SEED))
lam_false_full = lam_full(y_false)
t0 = time.time()
min_false, top_false, ncells = G.run(y_false)
print(f"  calibrated sd_mu = {100*sd_false:.2f} pp; full-panel S3 lambda = "
      f"{lam_false_full:.4f}; LAMBDA_MIN = {min_false:.4f} over {ncells} cells "
      f"[{time.time()-t0:.1f}s]")
w = top_false[0]
print(f"  winning cell: {w['spec']} minT={w['minT']} q_book={w['q_book']} "
      f"q_core={w['q_core']} q_scope={w['q_scope']} tail={w['tail']} "
      f"n_banks={w['n_banks']} n_obs={w['n_obs']}")
v_false = "OVERTURNED" if min_false < 0.230 else (
    "WEAKENED" if min_false < 0.318 else "SURVIVES")
print(f"  control verdict: {v_false} (must be OVERTURNED)")
out["control_claim_false"] = {"sd_mu_pp": float(100 * sd_false),
                              "full_panel_lambda": float(lam_false_full),
                              "lambda_min": float(min_false), "verdict": v_false,
                              "winning_cell": w, "passes": v_false == "OVERTURNED"}

# =============================== POSITIVE CONTROL 2: CLAIM TRUE (must SURVIVE)
print("\n== positive control, CLAIM TRUE: iid persistent component across all banks")
ones = np.ones(nb)
sd_true = calibrate(ones)
y_true = synth(sd_true, ones, np.random.default_rng(V.SEED))
lam_true_full = lam_full(y_true)
t0 = time.time()
min_true, top_true, _ = G.run(y_true)
print(f"  calibrated sd_mu = {100*sd_true:.2f} pp; full-panel S3 lambda = "
      f"{lam_true_full:.4f}; LAMBDA_MIN = {min_true:.4f} [{time.time()-t0:.1f}s]")
w = top_true[0]
print(f"  winning cell: {w['spec']} minT={w['minT']} q_book={w['q_book']} "
      f"q_core={w['q_core']} q_scope={w['q_scope']} tail={w['tail']} "
      f"n_banks={w['n_banks']} n_obs={w['n_obs']}")
v_true = "OVERTURNED" if min_true < 0.230 else (
    "WEAKENED" if min_true < 0.318 else "SURVIVES")
print(f"  control verdict: {v_true} (must be SURVIVES)")
out["control_claim_true"] = {"sd_mu_pp": float(100 * sd_true),
                             "full_panel_lambda": float(lam_true_full),
                             "lambda_min": float(min_true), "verdict": v_true,
                             "winning_cell": w, "passes": v_true == "SURVIVES"}

# =========================================================== the attack, at last
print("\n== A1 on the real panel")
t0 = time.time()
lam_min, top, ncells = G.run(y_real, keep_top=10)
print(f"  LAMBDA_MIN = {lam_min:.4f} over {ncells} admissible cells [{time.time()-t0:.1f}s]")
print("  ten lowest cells:")
for r in top:
    print(f"    {r['style_share']:.4f}  {r['spec']} minT={r['minT']:>2} "
          f"q_book={r['q_book']} q_core={r['q_core']} q_scope={r['q_scope']} "
          f"tail={r['tail']} | banks={r['n_banks']} obs={r['n_obs']} "
          f"sd_mu={r['sd_mu_pp']:.2f}pp sd_eps={r['sd_eps_pp']:.2f}pp "
          f"F={r['F']:.2f} df=({r['df_between']},{r['df_within']})")
out["observed"] = {"lambda_min": float(lam_min), "n_cells": ncells, "ten_lowest": top}

primary = "OVERTURNED" if lam_min < 0.230 else (
    "WEAKENED" if lam_min < 0.318 else "SURVIVES")
out["verdict_primary_threshold"] = primary
print(f"  verdict on the primary registered threshold: {primary}")

# ------------------------------------------- pre-specified fallback, if needed
if out["control_claim_true"]["passes"]:
    out["verdict"] = primary
    out["fallback_used"] = False
else:
    print("\n== the claim-true control failed, so the pre-specified fallback applies: "
          "200 claim-true synthetic draws")
    draws = []
    t0 = time.time()
    for j in range(200):
        yj = synth(sd_true, ones, np.random.default_rng(20000 + j))
        m, _, _ = G.run(yj, keep_top=1)
        draws.append(float(m))
        if (j + 1) % 25 == 0:
            print(f"    {j+1}/200 draws, running p5 = {np.percentile(draws, 5):.4f} "
                  f"[{time.time()-t0:.0f}s]")
    d = np.array(draws)
    p5, p25, p50 = (float(np.percentile(d, q)) for q in (5, 25, 50))
    fb = "OVERTURNED" if lam_min < p5 else ("WEAKENED" if lam_min < p25 else "SURVIVES")
    print(f"  claim-true LAMBDA_MIN distribution: p5 {p5:.4f}, p25 {p25:.4f}, "
          f"p50 {p50:.4f}, min {d.min():.4f}, max {d.max():.4f}")
    print(f"  observed {lam_min:.4f} -> fallback verdict {fb}")
    out["fallback_used"] = True
    out["fallback"] = {"n_draws": 200, "p5": p5, "p25": p25, "p50": p50,
                       "min": float(d.min()), "max": float(d.max()),
                       "draws": [round(x, 5) for x in draws]}
    out["verdict"] = fb

with open(os.path.join(HERE, "a1_results.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nA1 VERDICT: {out['verdict']}")
print("wrote a1_results.json")
