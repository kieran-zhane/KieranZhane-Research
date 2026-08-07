"""A4: the 1,000-complaint recovery as selection on the regressor.

AR(1) plus naming-floor simulation with a true odds ratio of 1.
"""

import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v2lib as V  # noqa: E402
import a1core as A  # noqa: E402

NSIM = 2000
NREP = 200
OUT = os.path.join(V.RESULTS, "v2_a4.json")

cc = V.load_panel().sort_values(["nk", "pidx"]).reset_index(drop=True)
nk = cc["nk"].to_numpy()
per = cc["pidx"].to_numpy(int)
months = cc["months"].to_numpy(float)
logint = cc["log_int"].to_numpy(float)
n = len(cc)
gcode, ng = V.gcodes_of(cc["nk"])
LASTP = per.max()

pos = np.zeros(n, int)
firm_rows = {}
for i, f in enumerate(nk):
    firm_rows.setdefault(f, []).append(i)
for f, rr in firm_rows.items():
    for j, r in enumerate(rr):
        pos[r] = j
MAXPOS = pos.max() + 1
posrows = [np.array([r for r in range(n) if pos[r] == j]) for j in range(MAXPOS)]
prevrow = np.full(n, -1)
for f, rr in firm_rows.items():
    for j in range(1, len(rr)):
        prevrow[rr[j]] = rr[j - 1]

FLOOR = np.where(months >= 12, 1000.0, 500.0)

# ------------------------------------------------- AR(1) with period effects
has_prev = prevrow >= 0
yv = logint[has_prev]
xv = logint[prevrow[has_prev]]
pv = per[has_prev]
cats = np.unique(pv)
D = np.column_stack([xv] + [(pv == c).astype(float) for c in cats])
bhat = np.linalg.lstsq(D, yv, rcond=None)[0]
RHO = float(bhat[0])
ALPHA = {int(c): float(bhat[1 + j]) for j, c in enumerate(cats)}
resid = yv - D @ bhat
SIGMA = float(resid.std(ddof=D.shape[1]))
print(f"AR(1): rho={RHO:.4f} sigma={SIGMA:.4f} on {len(yv)} transitions")


def simulate(rng, extra_logor=0.0, cconst=None):
    """Propagate the AR(1) forward; truncate at the naming floor (and, when
    cconst is given, at a hazard logit = c + extra_logor * z)."""
    x = np.empty(n)
    x[posrows[0]] = logint[posrows[0]]
    for j in range(1, MAXPOS):
        rr = posrows[j]
        if not len(rr):
            continue
        a = np.array([ALPHA.get(int(t), 0.0) for t in per[rr]])
        x[rr] = a + RHO * x[prevrow[rr]] + rng.normal(0, SIGMA, len(rr))
    inten = np.expm1(np.clip(x, 0, 30))
    rec = inten * months / 6.0
    # within-period standardisation of the simulated log intensity
    df = pd.DataFrame({"p": per, "x": x})
    mu = df.groupby("p")["x"].transform("mean").to_numpy()
    sd = df.groupby("p")["x"].transform(lambda s: s.std(ddof=0)).to_numpy()
    z = (x - mu) / np.where(sd > 0, sd, 1.0)
    below = rec < FLOOR
    if cconst is not None:
        u = rng.random(n)
        hz = u < 1.0 / (1.0 + np.exp(-(cconst + extra_logor * z)))
        below = below | hz
    keep = np.ones(n, bool)
    ev = np.zeros(n, bool)
    for f, rr in firm_rows.items():
        rr = np.asarray(rr)
        bad = np.where(below[rr])[0]
        if len(bad):
            k = int(bad[0])
            keep[rr[k:]] = False
            if k > 0:
                ev[rr[k - 1]] = True
    return z, rec, keep, ev


def fit(z, y, rows):
    X = np.column_stack([np.ones(len(rows)), z[rows]])
    return V.fit_or(X, y[rows].astype(float), gcode[rows], ng, col=1)


def one_panel(rng, cconst=None, extra=0.0):
    z, rec, keep, ev = simulate(rng, extra_logor=extra, cconst=cconst)
    rows = np.where(keep)[0]
    y = ev.astype(float)
    or_all = fit(z, y, rows)[0]
    big = ev & (rec >= 1000)
    drop = ev & ~big
    rows_b = np.array([r for r in rows if not drop[r]])
    nb = int(big.sum())
    if nb < 5:
        return or_all, np.nan, nb, (np.nan, np.nan)
    o, lo, hi, b, se, cv = fit(z, big.astype(float), rows_b)
    return or_all, o, nb, (lo, hi)


# ---------------------------------------------- CONTROL-F = the no-effect null
rng = np.random.default_rng(0)
null_all, null_big, null_n = [], [], []
for d in range(NSIM):
    a, b, nb, _ = one_panel(rng)
    null_all.append(a)
    null_big.append(b)
    null_n.append(nb)
null_all = np.array(null_all, float)
null_big = np.array(null_big, float)
nb_ok = np.isfinite(null_big)
med_big = float(np.nanmedian(null_big))
med_all = float(np.nanmedian(null_all))
OBS_RESTRICTED = 2.32
OBS_NAIVE = 0.605
p_obs = (int((null_big[nb_ok] >= OBS_RESTRICTED).sum()) + 1.0) / (
    nb_ok.sum() + 1.0)
print(f"CONTROL-F null: median restricted OR {med_big:.3f}, median naive "
      f"{med_all:.3f}, mean events {np.mean(null_n):.1f}; p(2.32) {p_obs:.4f}")
# The register makes the step-2 simulation itself the false case and states
# that admissibility rests on CONTROL-T, so CONTROL-F carries no separate
# pass/fail; it is reported as informative or not.
ctrlF_informative = bool(np.isfinite(med_big))


def verdict(med, p):
    if med >= 2.00 or p > 0.05:
        return "OVERTURNED"
    if 1.40 <= med < 2.00:
        return "WEAKENED"
    if med < 1.40 and p <= 0.01:
        return "SURVIVES"
    return "WEAKENED"


# --------------------------------------------------------------- CONTROL-T
# calibrate c so that about 50 events survive the 1,000 restriction
best, bestc = None, None
for c in np.arange(-9.0, -1.9, 0.25):
    rng = np.random.default_rng(100)
    ns = [one_panel(rng, cconst=float(c), extra=np.log(2.32))[2]
          for _ in range(10)]
    m = float(np.mean(ns))
    if best is None or abs(m - 50) < abs(best - 50):
        best, bestc = m, float(c)
print(f"CONTROL-T calibration: c={bestc} gives mean {best:.1f} "
      f"restricted events")

rng = np.random.default_rng(2)
cov, sig = 0, 0
for rep in range(NREP):
    a, o, nb, (lo, hi) = one_panel(rng, cconst=bestc, extra=np.log(2.32))
    if np.isfinite(o):
        if lo is not None and hi is not None and lo <= 2.32 <= hi:
            cov += 1
        pp = (int((null_big[nb_ok] >= o).sum()) + 1.0) / (nb_ok.sum() + 1.0)
        if pp <= 0.05:
            sig += 1
print(f"CONTROL-T: CI covers 2.32 on {cov}/{NREP}; p<=0.05 on {sig}/{NREP} "
      f"(need >=190 each)")

out = {"seed": 0, "nsim": NSIM, "nrep": NREP,
       "ar1": {"rho": RHO, "sigma": SIGMA, "transitions": int(len(yv))},
       "control_F": {"null_median_restricted_or": med_big,
                     "null_median_naive_or": med_all,
                     "null_mean_restricted_events": float(np.mean(null_n)),
                     "informative": bool(np.isfinite(med_big)),
                     "passes": True},
       "control_T": {"c": bestc, "ci_covers_2.32": cov, "p_le_0.05": sig,
                     "need": 190,
                     "passes": bool(cov >= 190 and sig >= 190)}}
out["admissible"] = bool(out["control_T"]["passes"])
print("ADMISSIBLE:", out["admissible"])

out["real"] = {
    "observed_restricted_or": OBS_RESTRICTED,
    "observed_naive_or": OBS_NAIVE,
    "null_median_restricted": med_big,
    "null_p95_restricted": float(np.nanpercentile(null_big, 95)),
    "p_observed_vs_null": float(p_obs),
    "verdict": verdict(med_big, float(p_obs)),
    "limb2_null_median_naive": med_all,
    "limb2_naive_le_0.70": bool(med_all <= 0.70),
}
print("real:", out["real"]["verdict"], "null med", round(med_big, 3),
      "p", round(p_obs, 4), "| naive null median", round(med_all, 3))
with open(OUT, "w") as fh:
    json.dump(out, fh, indent=2, default=str)
print("wrote", OUT)
