"""UK-38 G2: the abstract-carrying statistic, named before the attack.

The statistic, fixed here before any conditioning is run: the
warned-minus-control difference in the change of the EBA IRB
residential-real-estate defaulted-loan share between 2021Q4 and 2025Q2,
conditional on pre-warning boom intensity (the selection rule the ESRB
itself used) and on the starting defaulted-share level. This script
computes the unconditional first cut and its uncertainty; 04_attack.py
runs the two pre-specified attacks that decide what survives.

WITHDRAWN ARM, retained so the frozen results stay reproducible from this
source and removed from every claim: the binary contingency design is
computed alongside with Wilson intervals
and its MDE restated: it is structurally underpowered (MDE about +0.46 on
a deterioration share) and is descriptive furniture, never the headline.

SEED=0; permutations are the only stochastic element, all seeded.
"""

import json
import os

import numpy as np
import pandas as pd
from scipy import stats

from g2_common import SEED, fl_permutation_p, hodges_lehmann, wilson

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(BASE, "data", "processed")
RESULTS = os.path.join(BASE, "results")

panel = pd.read_csv(os.path.join(PROC, "analysis_panel.csv"), index_col=0)
out = {"paper": "UK38", "gate": "G2-headline", "seed": SEED}

print("== The named statistic (fixed before the attack)")
print("   warned-minus-control difference in the 2021Q4-2025Q2 change of the")
print("   EBA IRB RRE defaulted-loan share, conditional on pre-warning boom")
print("   intensity and starting defaulted-share level\n")

# ---------------------------------------------------------------- EBA leg
d = panel[panel["d_share_pp"].notna()]
w = d[d["warned"]]["d_share_pp"].to_numpy()
c = d[~d["warned"]]["d_share_pp"].to_numpy()
u, p_mwu = stats.mannwhitneyu(w, c, alternative="two-sided", method="exact")
hl, hl_lo, hl_hi = hodges_lehmann(w, c)
beta, se, t, p_perm = fl_permutation_p(
    d["d_share_pp"].to_numpy(),
    d["warned"].to_numpy(float),
    None)
print(f"EBA continuous first cut (n {len(w)} warned, {len(c)} controls):")
print(f"  warned median {np.median(w):+.3f}pp mean {w.mean():+.3f}pp")
print(f"  control median {np.median(c):+.3f}pp mean {c.mean():+.3f}pp")
print(f"  Mann-Whitney exact p {p_mwu:.4f}")
print(f"  Hodges-Lehmann shift {hl:+.3f}pp [95 pct {hl_lo:+.3f}, {hl_hi:+.3f}]")
print(f"  mean difference {beta:+.3f}pp (se {se:.3f}), label-permutation "
      f"p {p_perm:.4f}")
out["eba_unconditional"] = {
    "n_warned": int(len(w)), "n_control": int(len(c)),
    "warned_median_pp": round(float(np.median(w)), 3),
    "warned_mean_pp": round(float(w.mean()), 3),
    "control_median_pp": round(float(np.median(c)), 3),
    "control_mean_pp": round(float(c.mean()), 3),
    "mwu_p_exact": round(float(p_mwu), 5),
    "hl_shift_pp": round(hl, 3),
    "hl_ci95_pp": [round(hl_lo, 3), round(hl_hi, 3)],
    "mean_diff_pp": round(beta, 3), "mean_diff_se": round(se, 3),
    "permutation_p": round(p_perm, 5),
}

# ------------------------------------------------------------- binary leg
# WITHDRAWN arm. No claim rests on the two lines below; they are retired
# furniture kept only so this script still reproduces results/headline.json.
print("\nRetired binary arm, withdrawn from every claim, printed only so "
      "this script still reproduces results/headline.json:")
bin_out = {}
for thresh, label in ((0.0, "gt0"), (0.25, "gt25bp")):
    a = int((w > thresh).sum())
    b = len(w) - a
    cc = int((c > thresh).sum())
    dd = len(c) - cc
    orr, pf = stats.fisher_exact([[a, b], [cc, dd]])
    wl, wh = wilson(a, len(w))
    cl, ch = wilson(cc, len(c))
    # MDE on the deterioration share at these group sizes
    za, zb = stats.norm.ppf(0.975), stats.norm.ppf(0.8)
    p0 = cc / len(c)
    grid = np.arange(p0 + 0.001, 1.0, 0.001)
    semde = np.sqrt(grid * (1 - grid) / len(w) + p0 * (1 - p0) / len(c))
    ok = grid[(grid - p0) >= (za + zb) * semde]
    mde = float(ok[0] - p0) if len(ok) else float("nan")
    print(f"  threshold {thresh:>4}pp: warned {a}/{len(w)} "
          f"(share {a/len(w):.2f}, Wilson [{wl:.2f}, {wh:.2f}]) vs controls "
          f"{cc}/{len(c)} (share {p0:.2f}, Wilson [{cl:.2f}, {ch:.2f}]); "
          f"Fisher p {pf:.3f}; MDE +{mde:.2f} -> UNINFORMATIVE")
    bin_out[label] = {
        "warned": [a, len(w)], "warned_wilson": [round(wl, 3), round(wh, 3)],
        "control": [cc, len(c)], "control_wilson": [round(cl, 3), round(ch, 3)],
        "fisher_or": (round(float(orr), 3) if np.isfinite(orr) else "inf"),
        "fisher_p": round(float(pf), 4), "mde_prop": round(mde, 3),
        "informative_null": False,
    }
out["binary_descriptive"] = bin_out

# ---------------------------------------------------------------- SILC leg
s = panel[panel["d_silc_pp"].notna()]
ws = s[s["warned"]]["d_silc_pp"].to_numpy()
cs = s[~s["warned"]]["d_silc_pp"].to_numpy()
us, p_mwu_s = stats.mannwhitneyu(ws, cs, alternative="two-sided")
hls, hls_lo, hls_hi = hodges_lehmann(ws, cs)
print(f"\nSILC substitution first cut (n {len(ws)} warned, {len(cs)} "
      f"controls):")
print(f"  warned median {np.median(ws):+.2f}pp vs control median "
      f"{np.median(cs):+.2f}pp; MWU p {p_mwu_s:.4f}; HL {hls:+.2f}pp "
      f"[{hls_lo:+.2f}, {hls_hi:+.2f}]")
out["silc_unconditional"] = {
    "n_warned": int(len(ws)), "n_control": int(len(cs)),
    "warned_median_pp": round(float(np.median(ws)), 3),
    "control_median_pp": round(float(np.median(cs)), 3),
    "mwu_p": round(float(p_mwu_s), 5),
    "hl_shift_pp": round(hls, 3),
    "hl_ci95_pp": [round(hls_lo, 3), round(hls_hi, 3)],
}

with open(os.path.join(RESULTS, "headline.json"), "w") as f:
    json.dump(out, f, indent=2)
print("\nwrote results/headline.json")
