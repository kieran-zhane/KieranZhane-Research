"""UK-26 G2: the named statistic, computed under the frozen design.

The abstract-carrying statistic (named in common.py before computation): the
share of eligible failed reporters whose within-firm rise in average days to
pay, from their own baseline (mean of first two valid disclosures) to their
final pre-insolvency disclosure, strictly exceeds the median rise among their
matched surviving controls measured to the same calendar cutoff (the failed
firm's last observed filing date). Null one half; Wilson 95 per cent interval;
ties count against.

Writes results/headline.json.
"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (METRICS, OUT, bootstrap_median_diff, build_matched_sets,
                    firm_paths, headline_from_sets, jdump, load_firms,
                    load_panel, placement_null, sign_mde)

panel = load_panel()
firms = load_firms()
paths = firm_paths(panel)

print("building matched sets (frozen design, cutoff = last pre-event filing) ...")
sets = build_matched_sets(firms, paths, cutoff_mode="last_filing")
n_all_failed = int(firms["failed"].sum())
eligible = [s for s in sets if s["failed_stats"] is not None
            and len(s["controls"]) >= 5]
print(f"failed reporters: {n_all_failed}; with >=3 valid pre-event reports "
      f"and >=5 controls: {len(eligible)}")
ctl_sizes = [len(s["controls"]) for s in eligible]
print(f"controls per event: median {int(np.median(ctl_sizes))}, "
      f"min {min(ctl_sizes)}, max {max(ctl_sizes)}")
n_sector = sum(s["sector_matched"] for s in eligible)
print(f"sector-matched events: {n_sector}/{len(eligible)} "
      f"(rest cohort-only: unknown or thin sector)")

res = {"design": "frozen in code/common.py before computation",
       "cutoff_mode": "last_filing",
       "n_failed_total": n_all_failed,
       "n_eligible": len(eligible),
       "n_sector_matched": n_sector,
       "controls_per_event": {"median": float(np.median(ctl_sizes)),
                              "min": int(min(ctl_sizes)),
                              "max": int(max(ctl_sizes))},
       "metrics": {}}

for metric in METRICS:
    head, rows = headline_from_sets(sets, metric)
    null = placement_null(rows)
    boot = bootstrap_median_diff(rows)
    head["placement_null"] = null
    head["median_paired_diff_bootstrap"] = boot
    res["metrics"][metric] = {"headline": head, "events": rows}
    print(f"\n[{metric}] share exceeding matched-control median: "
          f"{head['k_exceed']}/{head['n_events']} = {head['share']:.3f} "
          f"(Wilson {head['wilson_lo']:.3f}-{head['wilson_hi']:.3f}), "
          f"binomial p = {head['binom_p']:.4f}")
    print(f"[{metric}] mean placement {head['mean_placement']:.3f} "
          f"(null p95 {null['null_p95']:.3f}, one-sided p {null['one_sided_p']:.4f})")
    print(f"[{metric}] median D failed {head['median_D_fail']:+.1f}, "
          f"control-median median {head['median_ctl_median']:+.1f}, "
          f"paired diff {boot['point']:+.1f} "
          f"(bootstrap 95% {boot['ci_lo']:+.1f} to {boot['ci_hi']:+.1f})")
    print(f"[{metric}] MDE share at 80% power: {head['mde_share_at_80pct_power']:.3f}")

# gap between last valid pre-event filing and the event, for the record here
gaps = []
for s in eligible:
    gaps.append((s["event_date"] - s["failed_stats"]["final_filing"]).days / 30.44)
res["gap_months_last_valid_filing_to_event"] = {
    "median": float(np.median(gaps)), "p25": float(np.quantile(gaps, .25)),
    "p75": float(np.quantile(gaps, .75)), "max": float(np.max(gaps))}
print(f"\ngap last valid filing -> event (months): median {np.median(gaps):.1f}, "
      f"p25 {np.quantile(gaps, .25):.1f}, p75 {np.quantile(gaps, .75):.1f}")

jdump(res, OUT / "headline.json")
