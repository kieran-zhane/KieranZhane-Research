#!/usr/bin/env python3
"""A3 -- tests the now withdrawn claim "survives excluding the crisis window entirely"
over the full deletion space. The quoted wording is retired and must not be reinstated.

Registered condition (A3), over the derived subfamily (length 3 to 8 containing 2021Q4):
  OVERTURNED if >= 25 pct of subfamily windows return a 95 pct CI containing 1.0, or if
             the minimum HR over the subfamily is below 1.00.
  WEAKENED   if the minimum HR over the subfamily is below 1.20, or if any window of
             length 5 or less leaving >= 15 events returns p > 0.05.
  SURVIVES   if every window in the subfamily returns HR >= 1.20 with p < 0.05.
The "length 5 or less" clause is ambiguous between the full 414-window enumeration and the
subfamily; both readings are computed, the full-enumeration (more adverse) one adjudicates.
"""
import json

import numpy as np
import pandas as pd

from common import SEED, load_census, pois_fit, calibrate_intercept

rng = np.random.default_rng(SEED)
d = load_census()
Q = list(d["quarter"])
N = d["active_suppliers_soq"].to_numpy(float)
LOGOFF = np.log(N)
SQ = d["squeeze_500"].to_numpy(float)
CAP = d["cap_in_force"].to_numpy(float)
Y0 = d["failures_domestic"].to_numpy(float)
n = len(d)
IQ4 = Q.index(pd.Period("2021Q4", "Q"))

# ---- derived deletion space: every contiguous window of length 1..12
WINDOWS = [(s, L) for L in range(1, 13) for s in range(0, n - L + 1)]
assert len(WINDOWS) == 414, len(WINDOWS)
SUBFAM = [(s, L) for (s, L) in WINDOWS if 3 <= L <= 8 and s <= IQ4 <= s + L - 1]
print(f"deletion space: {len(WINDOWS)} contiguous windows (length 1-12); "
      f"derived subfamily (length 3-8 containing 2021Q4): {len(SUBFAM)}")
PAPERWIN = (Q.index(pd.Period("2021Q3", "Q")), 3)
print(f"the paper's own deletion (2021Q3-2022Q1) is window {PAPERWIN}, "
      f"in subfamily: {PAPERWIN in SUBFAM}")


def refit(y, s, L):
    keep = np.ones(n, bool)
    keep[s:s + L] = False
    cap = CAP[keep]
    cols = [np.ones(keep.sum()), SQ[keep]] + ([cap] if cap.std() > 0 else [])
    f = pois_fit(np.column_stack(cols), y[keep], LOGOFF[keep])
    if not f["converged"] or not np.isfinite(f["se"][1]):
        return None
    return {"hr": float(np.exp(np.clip(f["beta"][1], -50, 50))),
            "lo": float(f["lo"][1]), "hi": float(f["hi"][1]), "p": float(f["p"][1]),
            "q": int(keep.sum()), "ev": int(y[keep].sum()), "dummy": cap.std() > 0}


def verdict(y, collect=False):
    """Returns (verdict_full_reading, detail). detail carries the subfamily reading too."""
    sub, full5 = [], []
    for (s, L) in WINDOWS:
        r = refit(y, s, L)
        if r is None:
            continue
        r["s"], r["L"] = s, L
        if (s, L) in SUBFAM:
            sub.append(r)
        if L <= 5 and r["ev"] >= 15:
            full5.append(r)
    if not sub:
        return "OVERTURNED", {"v_sub": "OVERTURNED"}
    covers = sum(1 for r in sub if r["lo"] <= 1.0 <= r["hi"]) / len(sub)
    minhr = min(r["hr"] for r in sub)
    bad5_full = [r for r in full5 if r["p"] > 0.05]
    bad5_sub = [r for r in sub if r["L"] <= 5 and r["ev"] >= 15 and r["p"] > 0.05]

    def adj(bad5):
        if covers >= 0.25 or minhr < 1.00:
            return "OVERTURNED"
        if minhr < 1.20 or bad5:
            return "WEAKENED"
        return "SURVIVES"

    v = adj(bad5_full)          # primary: "any window of length 5 or less" over all 414
    det = {"frac_ci_covers_1": covers, "min_hr": minhr, "n_sub": len(sub),
           "n_bad5_full": len(bad5_full), "n_bad5_sub": len(bad5_sub),
           "v_sub": adj(bad5_sub)}   # alternative: that clause read inside the subfamily
    if collect:
        det["subfamily"] = sub
        det["bad5_full"] = bad5_full
    return v, det


# ------------------------------------------------------------------ CONTROLS FIRST
B = 2000
print("\n" + "=" * 90)
print("A3 CONTROLS (run before any real-data adjudication)")
print("=" * 90)
b_m2a = float(np.log(2.7299))
crisis = d["in_crisis"].to_numpy(float)
ctrl = {}

lin_o = b_m2a * SQ * crisis
mu_o = np.exp(LOGOFF + calibrate_intercept(LOGOFF, lin_o, 51.0) + lin_o)
res = [verdict(rng.poisson(mu_o).astype(float)) for _ in range(B)]
vs = [r[0] for r in res]
vsub = [r[1]["v_sub"] for r in res]
r_o = float(np.mean([v == "OVERTURNED" for v in vs]))
r_o_sub = float(np.mean([v == "OVERTURNED" for v in vsub]))
ctrl["OVERTURNED"] = {"rate": r_o, "rate_subfamily_reading": r_o_sub, "draws": B,
                      "counts": {v: int(vs.count(v)) for v in set(vs)},
                      "dgp": "margin acts only in 2021Q3-2022Q1, flat elsewhere"}
print(f"  control OVERTURNED  {r_o:.1%} of {B}  {ctrl['OVERTURNED']['counts']}"
      f"   [subfamily reading of the length<=5 clause: {r_o_sub:.1%}]")

lin_s = float(np.log(1.665)) * SQ
mu_s = np.exp(LOGOFF + calibrate_intercept(LOGOFF, lin_s, 51.0) + lin_s)
res = [verdict(rng.poisson(mu_s).astype(float)) for _ in range(B)]
vs = [r[0] for r in res]
vsub = [r[1]["v_sub"] for r in res]
r_s = float(np.mean([v == "SURVIVES" for v in vs]))
r_s_sub = float(np.mean([v == "SURVIVES" for v in vsub]))
ctrl["SURVIVES"] = {"rate": r_s, "rate_subfamily_reading": r_s_sub, "draws": B,
                    "counts": {v: int(vs.count(v)) for v in set(vs)},
                    "counts_subfamily_reading": {v: int(vsub.count(v)) for v in set(vsub)},
                    "dgp": "constant margin effect log(1.665) in all 40 quarters"}
print(f"  control SURVIVES    {r_s:.1%} of {B}  {ctrl['SURVIVES']['counts']}"
      f"   [subfamily reading: {r_s_sub:.1%} {ctrl['SURVIVES']['counts_subfamily_reading']}]")

admissible = r_o >= 0.95 and r_s >= 0.95
admissible_sub = r_o_sub >= 0.95 and r_s_sub >= 0.95
print(f"\n  A3 ADMISSIBLE: {admissible}  (subfamily reading: {admissible_sub})")

# ------------------------------------------------------------------ REAL DATA
print("\n" + "=" * 90)
print("A3 ON THE REAL DATA")
print("=" * 90)
v, det = verdict(Y0, collect=True)
sub = sorted(det["subfamily"], key=lambda r: r["hr"])
print(f"  subfamily n = {det['n_sub']}; CIs covering 1.0: {det['frac_ci_covers_1']:.1%} "
      f"(threshold 25%); min HR = {det['min_hr']:.3f} (thresholds 1.00 / 1.20)")
print("  LEAST-FAVOURABLE five windows in the subfamily:")
for r in sub[:5]:
    print(f"    drop {Q[r['s']]}..{Q[r['s']+r['L']-1]} (L={r['L']}) -> HR {r['hr']:6.3f} "
          f"({r['lo']:.3f}-{r['hi']:.3f}) p {r['p']:.3g}  [{r['q']}q, {r['ev']} events]")
print("  MOST-FAVOURABLE window in the subfamily:")
r = sub[-1]
print(f"    drop {Q[r['s']]}..{Q[r['s']+r['L']-1]} (L={r['L']}) -> HR {r['hr']:6.3f} "
      f"({r['lo']:.3f}-{r['hi']:.3f}) p {r['p']:.3g}  [{r['q']}q, {r['ev']} events]")
pw = [r for r in sub if (r["s"], r["L"]) == PAPERWIN][0]
print(f"  the paper's own deletion: HR {pw['hr']:.3f} ({pw['lo']:.3f}-{pw['hi']:.3f}) "
      f"p {pw['p']:.3g}  [{pw['q']}q, {pw['ev']} events]   (RESULTS.md: 1.665, p = 0.00089)")
print(f"  windows of length <=5 with >=15 events and p > 0.05: {det['n_bad5_full']} over the full "
      f"414-space, {det['n_bad5_sub']} inside the subfamily")
for r in det["bad5_full"][:5]:
    print(f"    drop {Q[r['s']]}..{Q[r['s']+r['L']-1]} (L={r['L']}) -> HR {r['hr']:6.3f} "
          f"p {r['p']:.3g} [{r['ev']} events]")
print(f"\nA3 VERDICT: {v}")

print(f"A3 VERDICT (subfamily reading of the length<=5 clause): {det['v_sub']}")

json.dump({"attack": "A3", "admissible": bool(admissible),
           "admissible_subfamily_reading": bool(admissible_sub),
           "verdict_subfamily_reading": det["v_sub"],
           "controls": ctrl, "verdict": v,
           "n_windows": len(WINDOWS), "n_subfamily": len(SUBFAM),
           "frac_ci_covers_1": det["frac_ci_covers_1"], "min_hr": det["min_hr"],
           "paper_window": pw, "least_favourable": sub[:5],
           "n_bad5_full": det["n_bad5_full"], "n_bad5_sub": det["n_bad5_sub"],
           "bad5_full": [{k: r[k] for k in ("s", "L", "hr", "p", "ev")} for r in det["bad5_full"]]},
          open("a3_out.json", "w"), indent=1, default=float)
print("wrote a3_out.json")
