"""UK-40 G2 step 1: the named statistic, computed BEFORE any attack.

THE STATISTIC NAMED BEFORE THE ATTACK (fixed here, per the G2 rule):

    delta_AUC = AUC(RR2.0) - AUC(legacy)

where AUC(r) is the exposure-weighted cell-level claim-class AUC of the premium
rate as a risk score for regime r in the 2022 overlap window W1 (calendar-2022
losses, effective-2021/2022 book, six sampled states): the probability that a
randomly drawn claim sits in a tract cell with a higher exposure-weighted mean
premium rate (premium per dollar of combined building and contents coverage)
than a randomly drawn claim-free exposure-year, computed on tract x regime
cells holding at least 20 contracts. Positive delta_AUC means the RR2.0 price
ranks realised claim frequency better than the legacy price it replaced.

Companion calibration statistic (also named here): the loss-ratio tilt per
regime, LR(Q5)/LR(Q1) across exposure-weighted quintiles of cell premium rate
(paid claims over earned premium; a perfectly calibrated tariff is flat, so
tilt = 1 and the regime closer to 1 is the better-calibrated price), with the
full decile table reported.

Uncertainty: cluster bootstrap over tracts (B=500, numpy default_rng(SEED=0)),
percentile intervals; the same machinery serves every attacked cut in
05_g2_attack.py. No attack, no reweighting, no exclusion happens here; the two
pre-specified attacks decide in 05 what the abstract may claim.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from g2lib import CellArrays, bootstrap_ci, regime_eval  # noqa: E402

SEED = 0
B = 500
MIN_POL = 20
WS = Path(__file__).resolve().parents[1]
PROC = WS / "data" / "processed" / "g1"
RESULTS = WS / "results"

NAMED = ("delta_AUC = AUC(RR2.0) - AUC(legacy), exposure-weighted cell-level "
         "claim-class AUC of the premium rate, W1 = calendar-2022 losses on the "
         "effective-2021/2022 book, tract x regime cells with >= 20 contracts; "
         "companion calibration: loss-ratio quintile tilt LR(Q5)/LR(Q1) per "
         "regime (1 = perfectly flat = calibrated).")

print("=" * 78)
print("UK-40 G2 STEP 1  -  the named statistic (BEFORE the attack)")
print("=" * 78)
print("\n" + NAMED + "\n")

panel = pd.read_parquet(PROC / "panel_w1.parquet")
COLS = ["score", "expo", "earned", "n_pol", "clm_n", "clm_paid",
        "clm_noian_n", "clm_noian_paid", "clm_nonamed_n", "clm_nonamed_paid"]
ca = CellArrays(panel, COLS, min_pol=MIN_POL)

main = regime_eval(ca, q=5)
dec = regime_eval(ca, q=10)
out = {"seed": SEED, "min_pol": MIN_POL, "bootstrap_draws": B,
       "named_statistic": NAMED, "headline": {}, }
for r in ("RR2", "legacy"):
    s = main[r]
    out["headline"][r] = {**{k: s[k] for k in
                             ("auc", "tilt", "n_cells", "n_claims", "expo",
                              "earned", "paid", "lr")},
                          "quintile_lr": s["bins"], "decile_lr": dec[r]["bins"],
                          "freq_per_1000": 1000 * s["n_claims"] / s["expo"]}
    print(f"[{r}] cells={s['n_cells']:,} claims={s['n_claims']:,.0f} "
          f"expo={s['expo']:,.0f} pol-yrs "
          f"freq={1000 * s['n_claims'] / s['expo']:.2f}/1000 "
          f"earned=${s['earned'] / 1e6:,.1f}m paid=${s['paid'] / 1e6:,.1f}m "
          f"LR={s['lr']:.3f}")
    print(f"      AUC={s['auc']:.4f}  quintile LRs="
          f"{[None if not np.isfinite(x['lr']) else round(x['lr'], 3) for x in s['bins']]}"
          f"  tilt Q5/Q1={None if s['tilt'] is None else round(s['tilt'], 3)}")
out["headline"]["delta_auc"] = main["delta_auc"]
print(f"\nDELTA AUC (RR2.0 minus legacy) = {main['delta_auc']:+.4f}")

print(f"\nbootstrap over tracts, B={B} ...", flush=True)
bs = bootstrap_ci(ca, b=B, seed=SEED)
out["bootstrap"] = bs
d = bs["delta_auc"]
print(f"  delta_AUC 95% CI [{d['p2.5']:+.4f}, {d['p97.5']:+.4f}]  se={d['se']:.4f}")
for k in ("auc_RR2", "auc_legacy", "tilt_RR2", "tilt_legacy"):
    if k in bs:
        print(f"  {k}: 95% CI [{bs[k]['p2.5']:.4f}, {bs[k]['p97.5']:.4f}] "
              f"se={bs[k]['se']:.4f}")
out["delta_auc_mde_80pct"] = 2.8 * d["se"]
print(f"  MDE on delta_AUC at 80% power, 5% two-sided: {2.8 * d['se']:.4f}")

with open(RESULTS / "headline.json", "w") as f:
    json.dump(out, f, indent=2, default=float)
print("\nresults/headline.json written")
