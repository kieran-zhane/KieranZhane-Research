"""A2: is the surviving component and its out-of-time persistence carried by a
handful of specialised institutions.

Greedy least-favourable bank-deletion curve on (a) the S3 style share and
(b) the S3 split-half correlation with per-half first stages.

FALSIFICATION (register, verbatim): OVERTURNED if deleting at most ceil(0.05 n)
banks drives the split-half correlation below 0.172, or drives the style share
below 0.012. WEAKENED if crossed only between ceil(0.05 n) and ceil(0.10 n).
SURVIVES otherwise.

Both positive controls run before the real data. Deterministic, SEED = 0.
"""

import json
import math
import os
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E  # noqa: E402
import v2common as V  # noqa: E402
from a1lib import full_design  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
p = V.load_panel()
MIX, QUALITY = V.control_blocks(p)
PERIODS = sorted(p.Period.unique())
MID = PERIODS[len(PERIODS) // 2]
codes, banks = pd.factorize(p.LEI_Code)
nb = len(banks)
y_real = p.s2_share.to_numpy(float)
out = {"attack": "A2", "seed": V.SEED, "split_at": MID}

Q3 = E.basis(full_design(p, MIX + QUALITY))
h1m = (p.Period.to_numpy() < MID)
rows_h1_all = np.flatnonzero(h1m)
rows_h2_all = np.flatnonzero(~h1m)
Qh1_sub = E.basis(full_design(p.iloc[rows_h1_all], MIX + QUALITY))
Qh2_sub = E.basis(full_design(p.iloc[rows_h2_all], MIX + QUALITY))
c_h1, c_h2 = codes[rows_h1_all], codes[rows_h2_all]
y_h1_all, y_h2_all = None, None


def style_share(y, keep_mask):
    rows = np.flatnonzero(keep_mask[codes])
    r, k = E.resid_on_basis(Q3, y, rows)
    return E.vc_fast(codes[rows], r, k), rows


def split_half_r(y, keep_mask):
    k1 = np.flatnonzero(keep_mask[c_h1])
    k2 = np.flatnonzero(keep_mask[c_h2])
    r1, _ = E.resid_on_basis(Qh1_sub, y[rows_h1_all], k1)
    r2, _ = E.resid_on_basis(Qh2_sub, y[rows_h2_all], k2)
    c1, c2 = c_h1[k1], c_h2[k2]
    m1, ok1, _ = E.bank_means(c1, r1, 3)
    m2, ok2, _ = E.bank_means(c2, r2, 3)
    ok = ok1 & ok2
    if ok.sum() < 4:
        return np.nan, 0, ok
    return E.pearson(m1[ok], m2[ok]), int(ok.sum()), ok


def greedy(y, stat, n_stat, frac=0.10, cand=None):
    """Delete, one at a time, the bank whose removal most reduces the statistic."""
    keep = np.ones(nb, bool)
    path = []
    steps = math.ceil(frac * n_stat)
    cand = np.flatnonzero(cand) if cand is not None else np.arange(nb)
    for m in range(steps + 1):
        val = stat(y, keep)
        path.append({"m": m, "value": float(val[0]) if isinstance(val, tuple) else float(val)})
        if m == steps:
            break
        best, best_b = np.inf, -1
        for b in cand:
            if not keep[b]:
                continue
            keep[b] = False
            v = stat(y, keep)
            v = v[0] if isinstance(v, tuple) else v
            keep[b] = True
            if np.isfinite(v) and v < best:
                best, best_b = v, b
        keep[best_b] = False
        path[-1]["deleted_next"] = str(banks[best_b])
    return path, keep


def lam_stat(y, keep):
    return style_share(y, keep)[0]["style_share"]


def r_stat(y, keep):
    return split_half_r(y, keep)[0]


# ------------------------------------------------------------------ baselines
vc0, _ = style_share(y_real, np.ones(nb, bool))
r0, n_r0, ok0 = split_half_r(y_real, np.ones(nb, bool))
n_lam = vc0["n_banks"]
print(f"baselines: style share {vc0['style_share']:.4f} on {n_lam} banks; "
      f"split-half r {r0:.4f} on {n_r0} banks")
out["baseline"] = {"style_share": vc0["style_share"], "n_banks_style": n_lam,
                   "split_half_r": float(r0), "n_banks_corr": n_r0}

lam_in = np.zeros(nb, bool)
cnt = np.bincount(codes, minlength=nb)
lam_in[cnt >= 4] = True

# ------------------------------------------------------------ synthetic panels
r_s3, k_s3 = E.resid_on_basis(Q3, y_real)
vcf = E.vc_fast(codes, r_s3, k_s3)
fitted = y_real - r_s3
sd_eps = np.sqrt(vcf["sigma2_eps"])
sd_mu_obs = np.sqrt(vcf["sigma2_mu"])
T22 = np.flatnonzero(cnt == cnt.max())
FOUR = sorted(T22[:4])
print(f"claim-false control uses banks {[str(banks[i]) for i in FOUR]} "
      f"({cnt.max()} quarters each)")


def synth(sd_mu, mask, seed, truncate=False):
    rs = np.random.default_rng(seed)
    mu = rs.normal(0.0, sd_mu, size=nb)
    if truncate:
        mu = np.clip(mu, -2 * sd_mu, 2 * sd_mu)
    mu = mu * mask
    eps = rs.normal(0.0, sd_eps, size=len(p))
    return fitted + mu[codes] + eps


mask4 = np.zeros(nb)
mask4[FOUR] = 1.0
lo, hi = 1e-4, 3.0
for _ in range(40):
    mid = 0.5 * (lo + hi)
    rr = np.median([split_half_r(synth(mid, mask4, 500 + j), np.ones(nb, bool))[0]
                    for j in range(3)])
    if rr < 0.61:
        lo = mid
    else:
        hi = mid
sd_four = 0.5 * (lo + hi)

# =============================== POSITIVE CONTROL 1: CLAIM FALSE (must OVERTURN)
print("\n== positive control, CLAIM FALSE: four banks carry the whole effect")
y_f = synth(sd_four, mask4, V.SEED)
r_f0, n_f, _ = split_half_r(y_f, np.ones(nb, bool))
lam_f0 = lam_stat(y_f, np.ones(nb, bool))
print(f"  calibrated sd_mu = {100*sd_four:.2f} pp; full-sample r = {r_f0:.4f}, "
      f"style share = {lam_f0:.4f}")
t0 = time.time()
in_corr_f = np.zeros(nb, bool)
in_corr_f[np.flatnonzero(split_half_r(y_f, np.ones(nb, bool))[2])] = True
path_rf, _ = greedy(y_f, r_stat, n_f, cand=in_corr_f)
path_lf, _ = greedy(y_f, lam_stat, int(E.vc_fast(codes, *E.resid_on_basis(Q3, y_f))["n_banks"]),
                    cand=lam_in)
five_f = math.ceil(0.05 * n_f)
r_at5_f = min(s["value"] for s in path_rf[:five_f + 1])
lam_at5_f = min(s["value"] for s in path_lf[:math.ceil(0.05 * n_lam) + 1])
v_f = "OVERTURNED" if (r_at5_f < 0.172 or lam_at5_f < 0.012) else "see path"
print(f"  after {five_f} deletions: r = {r_at5_f:.4f}, style share = {lam_at5_f:.4f} "
      f"[{time.time()-t0:.0f}s]")
print(f"  deleted in order: {[s.get('deleted_next') for s in path_rf[:five_f]]}")
print(f"  control verdict: {v_f} (must be OVERTURNED)")
out["control_claim_false"] = {"sd_mu_pp": float(100 * sd_four),
                              "full_sample_r": float(r_f0), "full_sample_lambda": float(lam_f0),
                              "r_after_5pc": float(r_at5_f), "lambda_after_5pc": float(lam_at5_f),
                              "verdict": v_f, "passes": v_f == "OVERTURNED",
                              "path_r": path_rf, "path_lambda": path_lf}

# =============================== POSITIVE CONTROL 2: CLAIM TRUE (must SURVIVE)
print("\n== positive control, CLAIM TRUE: iid truncated persistent component")
y_t = synth(sd_mu_obs, np.ones(nb), V.SEED, truncate=True)
r_t0, n_t, ok_t = split_half_r(y_t, np.ones(nb, bool))
lam_t0 = lam_stat(y_t, np.ones(nb, bool))
print(f"  sd_mu = {100*sd_mu_obs:.2f} pp (observed), truncated at 2 sd; "
      f"full-sample r = {r_t0:.4f}, style share = {lam_t0:.4f}")
t0 = time.time()
in_corr_t = np.zeros(nb, bool)
in_corr_t[np.flatnonzero(ok_t)] = True
path_rt, _ = greedy(y_t, r_stat, n_t, cand=in_corr_t)
path_lt, _ = greedy(y_t, lam_stat, n_lam, cand=lam_in)
r_min_t = min(s["value"] for s in path_rt)
lam_min_t = min(s["value"] for s in path_lt)
v_t = ("SURVIVES" if (r_min_t >= 0.172 and lam_min_t >= 0.012)
       else "OVERTURNED_or_WEAKENED")
print(f"  after 10 per cent deletion: min r = {r_min_t:.4f}, min style share = "
      f"{lam_min_t:.4f} [{time.time()-t0:.0f}s]")
print(f"  control verdict: {v_t} (must be SURVIVES)")
out["control_claim_true"] = {"full_sample_r": float(r_t0), "full_sample_lambda": float(lam_t0),
                             "min_r_over_path": float(r_min_t),
                             "min_lambda_over_path": float(lam_min_t),
                             "verdict": v_t, "passes": v_t == "SURVIVES",
                             "path_r": path_rt, "path_lambda": path_lt}

# ================================================================= the attack
print("\n== A2 on the real panel")
in_corr = np.zeros(nb, bool)
in_corr[np.flatnonzero(ok0)] = True
t0 = time.time()
path_r, _ = greedy(y_real, r_stat, n_r0, cand=in_corr)
path_l, _ = greedy(y_real, lam_stat, n_lam, cand=lam_in)
print(f"  [{time.time()-t0:.0f}s]")
five_r, ten_r = math.ceil(0.05 * n_r0), math.ceil(0.10 * n_r0)
five_l, ten_l = math.ceil(0.05 * n_lam), math.ceil(0.10 * n_lam)
print(f"  split-half r path (n={n_r0}, 5 per cent = {five_r}, 10 per cent = {ten_r}):")
for s in path_r:
    print(f"    m={s['m']:2d} r={s['value']:.4f}  next deleted: {s.get('deleted_next','-')}")
print(f"  style share path (n={n_lam}, 5 per cent = {five_l}, 10 per cent = {ten_l}):")
for s in path_l:
    print(f"    m={s['m']:2d} lambda={s['value']:.4f}  next deleted: {s.get('deleted_next','-')}")
r_at5 = min(s["value"] for s in path_r[:five_r + 1])
r_at10 = min(s["value"] for s in path_r[:ten_r + 1])
l_at5 = min(s["value"] for s in path_l[:five_l + 1])
l_at10 = min(s["value"] for s in path_l[:ten_l + 1])
if r_at5 < 0.172 or l_at5 < 0.012:
    verdict = "OVERTURNED"
elif r_at10 < 0.172 or l_at10 < 0.012:
    verdict = "WEAKENED"
else:
    verdict = "SURVIVES"
print(f"  r after 5 per cent {r_at5:.4f}, after 10 per cent {r_at10:.4f} (threshold 0.172)")
print(f"  lambda after 5 per cent {l_at5:.4f}, after 10 per cent {l_at10:.4f} (threshold 0.012)")
out["observed"] = {"path_r": path_r, "path_lambda": path_l,
                   "r_after_5pc": float(r_at5), "r_after_10pc": float(r_at10),
                   "lambda_after_5pc": float(l_at5), "lambda_after_10pc": float(l_at10),
                   "n_deletions_5pc_corr": five_r, "n_deletions_10pc_corr": ten_r}
out["verdict"] = verdict
print(f"\nA2 VERDICT: {verdict}")
with open(os.path.join(HERE, "a2_results.json"), "w") as f:
    json.dump(out, f, indent=2)
print("wrote a2_results.json")
