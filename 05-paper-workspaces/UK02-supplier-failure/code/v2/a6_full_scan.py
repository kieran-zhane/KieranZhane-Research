#!/usr/bin/env python3
"""A6 -- the scan correction corrects one of the two dimensions the window was chosen in.

Registered condition (attacks/ATTACK-REGISTER-V2.md A6):
  OVERTURNED if the fully corrected p for the paper's window exceeds 0.05, or if the argmin
             over the full space has a rate ratio at least 2.0 times the reported 17.6
             while 17.6 is presented as the concentration.
  WEAKENED   if the argmin over the full space is not the paper's seven-month window.
  SURVIVES   if the paper's window is the argmin over all 7,260 and its corrected p stays
             below 1e-10.
Controls, 2,000 draws each, must return the stated verdict in >= 95 per cent of draws.

The scan reproduces 06_redteam_analysis.py R7 exactly (monthly exposure = that quarter's
SOQ count, constant within quarter; exact one-sided binomial against p0 = window exposure
share) and extends the enumeration from 114 (start month, length fixed at 7) to all 7,260
(start, length) pairs over the 120-month panel.
"""
import json

import numpy as np
import pandas as pd
from scipy import stats
from scipy.special import betainc

from common import SEED, load_census, RAW

rng = np.random.default_rng(SEED)
d = load_census()

MONTHS = pd.period_range("2016-01", "2025-12", freq="M")
NM = len(MONTHS)
ev = pd.read_csv(RAW / "supplier_failures.csv", parse_dates=["failure_date"])
dom = ev[ev["domestic_supplier"]].copy()
dom["month"] = dom["failure_date"].dt.to_period("M")
NTOT = len(dom)

# monthly exposure = that quarter's SOQ count, constant within quarter (the paper's rule)
qmap = dict(zip(pd.PeriodIndex(d["quarter"]), d["active_suppliers_soq"].to_numpy(float)))
EXPO = np.array([qmap.get(m.asfreq("Q"), np.nan) for m in MONTHS], dtype=float)
assert np.isfinite(EXPO).all()
SMTOT = float(EXPO.sum())
CNT0 = np.array([int((dom["month"] == m).sum()) for m in MONTHS], dtype=float)
assert CNT0.sum() == NTOT

# ---- the full (start, length) enumeration, derived
WIN = [(s, L) for L in range(1, NM + 1) for s in range(0, NM - L + 1)]
assert len(WIN) == 7260, len(WIN)
WS = np.array([w[0] for w in WIN])
WL = np.array([w[1] for w in WIN])
CE = np.concatenate([[0.0], np.cumsum(EXPO)])
EWIN = CE[WS + WL] - CE[WS]
P0 = EWIN / SMTOT
PAPER = (MONTHS.get_loc(pd.Period("2021-08", "M")), 7)
IPAPER = int(np.flatnonzero((WS == PAPER[0]) & (WL == PAPER[1]))[0])
I114 = np.flatnonzero(WL == 7)                    # the paper's own corrected space
print(f"full enumeration {len(WIN)} (start, length) windows over {NM} months; the paper's "
      f"correction uses {len(I114)} (length fixed at 7)")
print(f"paper's window index {IPAPER}: {MONTHS[PAPER[0]]}..{MONTHS[PAPER[0]+6]}, "
      f"exposure share {P0[IPAPER]*100:.2f} pct (RESULTS.md: 5.57)")


def sf_binom(k, p0):
    """P(X >= k), X ~ Binom(NTOT, p0). Vectorised equivalent of
    stats.binomtest(k, NTOT, p0, alternative='greater').pvalue."""
    out = np.where(k <= 0, 1.0, betainc(np.maximum(k, 1), NTOT - np.maximum(k, 1) + 1.0, p0))
    return np.clip(out, 0.0, 1.0)


# numerical check against the paper's own statistic
_k = float(CNT0[PAPER[0]:PAPER[0] + 7].sum())
_ref = stats.binomtest(int(_k), NTOT, P0[IPAPER], alternative="greater").pvalue
print(f"  vectorised binomial check: {sf_binom(np.array([_k]), np.array([P0[IPAPER]]))[0]:.6e} "
      f"vs scipy binomtest {_ref:.6e}")


def scan(cnt, iref):
    """Return (p_corr_ref, rr_ref, iarg, p_corr_arg, rr_arg) over the full 7,260 space."""
    cc = np.concatenate([[0.0], np.cumsum(cnt)])
    k = cc[WS + WL] - cc[WS]
    p = sf_binom(k, P0)
    iarg = int(np.argmin(p))
    with np.errstate(divide="ignore", invalid="ignore"):
        rate_in = k / EWIN
        rate_out = (NTOT - k) / (SMTOT - EWIN)
        rr = rate_in / rate_out
    return (min(1.0, float(p[iref]) * len(WIN)), float(rr[iref]), iarg,
            min(1.0, float(p[iarg]) * len(WIN)), float(rr[iarg]), k, p, rr)


def verdict(cnt, iref):
    pc_ref, rr_ref, iarg, pc_arg, rr_arg, k, p, rr = scan(cnt, iref)
    # "2.0 times the reported 17.6" generalised to that world's own reference rate ratio,
    # since 17.6 IS the reference window's rate ratio on the real data.
    if pc_ref > 0.05 or (np.isfinite(rr_arg) and np.isfinite(rr_ref) and rr_arg >= 2.0 * rr_ref):
        return "OVERTURNED", (pc_ref, rr_ref, iarg, pc_arg, rr_arg, k, p, rr)
    if iarg != iref:
        return "WEAKENED", (pc_ref, rr_ref, iarg, pc_arg, rr_arg, k, p, rr)
    return ("SURVIVES" if pc_ref < 1e-10 else "WEAKENED"), (pc_ref, rr_ref, iarg, pc_arg,
                                                            rr_arg, k, p, rr)


# ------------------------------------------------------------------ CONTROLS FIRST
B = 2000
print("\n" + "=" * 90)
print("A6 CONTROLS (run before any real-data adjudication)")
print("=" * 90)
ctrl = {}

# CONTROL, OVERTURNED: the 51 failure months reassigned uniformly at random over 120 months.
vs = []
for _ in range(B):
    idx = rng.integers(0, NM, NTOT)
    c = np.bincount(idx, minlength=NM).astype(float)
    vs.append(verdict(c, IPAPER)[0])
r_o = float(np.mean([v == "OVERTURNED" for v in vs]))
ctrl["OVERTURNED"] = {"rate": r_o, "draws": B, "counts": {v: int(vs.count(v)) for v in set(vs)},
                      "dgp": "51 failure months reassigned uniformly over the 120 months"}
print(f"  control OVERTURNED  returns OVERTURNED in {r_o:.1%} of {B}  "
      f"{ctrl['OVERTURNED']['counts']}")

# CONTROL, SURVIVES: 26 of 51 failures inside a randomly chosen seven-month window.
vs, plit = [], 0
for _ in range(B):
    s = int(rng.integers(0, NM - 6))
    c = np.zeros(NM)
    inside = s + rng.integers(0, 7, 26)
    out_pool = np.array([m for m in range(NM) if not (s <= m <= s + 6)])
    outside = out_pool[rng.integers(0, len(out_pool), NTOT - 26)]
    for i in inside:
        c[i] += 1
    for i in outside:
        c[i] += 1
    iref = int(np.flatnonzero((WS == s) & (WL == 7))[0])
    v, dd = verdict(c, iref)
    vs.append(v)
    plit += int(dd[0] < 1e-10)
r_s = float(np.mean([v == "SURVIVES" for v in vs]))
ctrl["SURVIVES"] = {"rate": r_s, "draws": B, "counts": {v: int(vs.count(v)) for v in set(vs)},
                    "corrected_p_below_1e10_rate": plit / B,
                    "dgp": "26 of 51 failures inside a randomly chosen seven-month window"}
print(f"  control SURVIVES    returns SURVIVES   in {r_s:.1%} of {B}  "
      f"{ctrl['SURVIVES']['counts']}")
print(f"    (register's literal sub-criterion, corrected p < 1e-10: {plit/B:.1%})")

admissible = r_o >= 0.95 and r_s >= 0.95
print(f"\n  A6 ADMISSIBLE: {admissible}")

# ------------------------------------------------------------------ REAL DATA
print("\n" + "=" * 90)
print("A6 ON THE REAL DATA")
print("=" * 90)
v_real, (pc_ref, rr_ref, iarg, pc_arg, rr_arg, k, p, rr) = verdict(CNT0, IPAPER)
print(f"  paper's window {MONTHS[PAPER[0]]}..{MONTHS[PAPER[0]+6]}: "
      f"{int(k[IPAPER])}/{NTOT} failures, rate ratio {rr_ref:.1f} (RESULTS.md 17.6), "
      f"raw p {p[IPAPER]:.3g}")
print(f"    corrected x114 (the paper's own): {min(1.0, p[IPAPER]*len(I114)):.3g}  "
      f"(RESULTS.md 1.7e-17)")
print(f"    corrected x7260 (full space)    : {pc_ref:.3g}  -> above 0.05: {pc_ref > 0.05}")
sa, La = int(WS[iarg]), int(WL[iarg])
print(f"  argmin over all 7,260: {MONTHS[sa]}..{MONTHS[sa+La-1]} (length {La}), "
      f"{int(k[iarg])}/{NTOT} failures, exposure share {P0[iarg]*100:.2f} pct, "
      f"rate ratio {rr_arg:.1f}, corrected p {pc_arg:.3g}")
print(f"    is the paper's window the argmin of the full space? {iarg == IPAPER}")
print(f"    argmin rate ratio / reference rate ratio = {rr_arg/rr_ref:.2f} "
      f"(OVERTURNED threshold 2.0)")
iarg114 = int(I114[np.argmin(p[I114])])
print(f"  argmin over the paper's own 114-window space: "
      f"{MONTHS[WS[iarg114]]}..{MONTHS[WS[iarg114]+6]} -> paper's window is that argmin: "
      f"{iarg114 == IPAPER}")
order = np.argsort(p)
print("  five smallest raw p over the full space (winning cells):")
for i in order[:5]:
    print(f"    {MONTHS[WS[i]]}..{MONTHS[WS[i]+WL[i]-1]} (L={WL[i]:2d})  "
          f"{int(k[i]):2d}/{NTOT} failures  RR {rr[i]:5.1f}  raw p {p[i]:.3g}  "
          f"corrected {min(1.0, p[i]*len(WIN)):.3g}")
print(f"  largest rate ratio anywhere in the space: {np.nanmax(rr[np.isfinite(rr)]):.1f} "
      f"at {MONTHS[WS[np.nanargmax(np.where(np.isfinite(rr), rr, -1))]]} "
      f"(L={WL[np.nanargmax(np.where(np.isfinite(rr), rr, -1))]})")
print(f"\nA6 VERDICT: {v_real}")

json.dump({"attack": "A6", "admissible": bool(admissible), "controls": ctrl,
           "verdict": v_real, "n_windows": len(WIN), "n_paper_windows": int(len(I114)),
           "paper_window": {"start": str(MONTHS[PAPER[0]]), "length": 7,
                            "k": int(k[IPAPER]), "rate_ratio": rr_ref,
                            "raw_p": float(p[IPAPER]),
                            "corrected_114": min(1.0, float(p[IPAPER]) * len(I114)),
                            "corrected_7260": pc_ref},
           "argmin_full": {"start": str(MONTHS[sa]), "length": La, "k": int(k[iarg]),
                           "rate_ratio": rr_arg, "corrected_7260": pc_arg,
                           "is_paper_window": bool(iarg == IPAPER)},
           "argmin_114_is_paper_window": bool(iarg114 == IPAPER),
           "rr_ratio_argmin_over_reference": float(rr_arg / rr_ref)},
          open("a6_out.json", "w"), indent=1)
print("wrote a6_out.json")
