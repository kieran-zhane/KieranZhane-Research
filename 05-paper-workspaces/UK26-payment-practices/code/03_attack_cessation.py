"""UK-26 G2 attack 1: filing cessation.

A failing firm may simply stop filing, so the final observed disclosure
precedes failure by a gap that must be measured, and silence may be the real
signal. Four legs:

1a. Gap anatomy: months from last filing (any, and valid-only) to the event.
1b. The naive event-date cutoff variant of the headline (controls measured to
    the event date, so control paths are fresher than the failed firm's).
1c. Headline by staleness tercile: is deterioration visible where the final
    report is fresh, and invisible where it is stale?
1d. Silence as a predictor in its own right: at each event date, is the failed
    firm silent (no filing of any kind in the prior 365 days) more often than
    its matched controls, with a seeded simulation p against the
    Poisson-binomial null formed from each event's own control silence rate.

Writes results/attack_cessation.json.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (COHORT_DAYS, DUTY_ESTABLISHED_DAYS, MIN_CONTROLS, OUT,
                    SEED, SILENCE_DAYS, build_matched_sets, firm_paths,
                    headline_from_sets, jdump, load_firms, load_panel,
                    newcombe_diff, wilson)

panel = load_panel()
firms = load_firms()
paths = firm_paths(panel)
failed = firms[firms["failed"]].sort_values("num_norm")
res = {}

# ---------------------------------------------------------------- 1a gap anatomy
print("=" * 72)
print("1a  Gap from last filing to event")
print("=" * 72)
# last filing of ANY kind before the event (nil returns count: they are filings)
any_filings = panel.sort_values("filing").groupby("num_norm")["filing"].agg(list)
rows = []
for _, f in failed.iterrows():
    e = f["event_date"]
    fl = [d for d in any_filings[f["num_norm"]] if d < e]
    g = paths.get(f["num_norm"])
    vl = g[g["filing"] < e]["filing"] if g is not None else pd.Series(dtype="datetime64[ns]")
    rows.append({
        "num_norm": f["num_norm"],
        "gap_any_months": (e - max(fl)).days / 30.44 if fl else np.nan,
        "gap_valid_months": (e - vl.max()).days / 30.44 if len(vl) else np.nan,
    })
gaps = pd.DataFrame(rows)
ga = gaps["gap_any_months"].dropna()
p_g, lo_g, hi_g = wilson(int((ga > 12).sum()), int(len(ga)))
res["gap_any_filing_months"] = {
    "n": int(len(ga)), "median": float(ga.median()),
    "p25": float(ga.quantile(.25)), "p75": float(ga.quantile(.75)),
    "max": float(ga.max()),
    "share_gt12m": float((ga > 12).mean()),
    "n_gt12m": int((ga > 12).sum()),
    "share_gt12m_wilson": [lo_g, hi_g],
}
print(f"gap (any filing) months: median {ga.median():.1f}, p25 {ga.quantile(.25):.1f}, "
      f"p75 {ga.quantile(.75):.1f}; >12m: {int((ga > 12).sum())}/{len(ga)}")

# ------------------------------------------- 1b naive event-date cutoff variant
print()
print("=" * 72)
print("1b  Naive event-date cutoff (controls fresher than failed firm)")
print("=" * 72)
sets_naive = build_matched_sets(firms, paths, cutoff_mode="event")
res["naive_event_cutoff"] = {}
for metric in ["avg_days", "pct_late"]:
    head, _ = headline_from_sets(sets_naive, metric)
    res["naive_event_cutoff"][metric] = head
    print(f"[{metric}] share exceeding control median: "
          f"{head['k_exceed']}/{head['n_events']} = {head['share']:.3f} "
          f"(Wilson {head['wilson_lo']:.3f}-{head['wilson_hi']:.3f}), "
          f"p = {head['binom_p']:.4f}, paired diff {head['median_paired_diff']:+.1f}")

# ------------------------------------------------------- 1c staleness terciles
print()
print("=" * 72)
print("1c  Headline by staleness of the final pre-event report")
print("=" * 72)
sets_primary = build_matched_sets(firms, paths, cutoff_mode="last_filing")
elig = [s for s in sets_primary if s["failed_stats"] is not None
        and len(s["controls"]) >= MIN_CONTROLS]
for s in elig:
    s["gap_m"] = (s["event_date"] - s["failed_stats"]["final_filing"]).days / 30.44
gaps_e = np.array([s["gap_m"] for s in elig])
t1, t2 = np.quantile(gaps_e, [1 / 3, 2 / 3])
res["staleness_terciles"] = {"cut_points_months": [float(t1), float(t2)],
                             "terciles": {}}
for name, lo, hi in [("fresh", -1, t1), ("mid", t1, t2), ("stale", t2, 1e9)]:
    sub = [s for s in elig if lo < s["gap_m"] <= hi]
    head, rows_h = headline_from_sets(sub, "avg_days")
    res["staleness_terciles"]["terciles"][name] = {
        "n": head["n_events"], "k": head["k_exceed"], "share": head["share"],
        "wilson_lo": head["wilson_lo"], "wilson_hi": head["wilson_hi"],
        "median_paired_diff": head["median_paired_diff"],
        "gap_months_range": [float(max(lo, 0)), float(min(hi, gaps_e.max()))],
    }
    print(f"{name:6s} (gap {max(lo,0):.1f}-{min(hi, gaps_e.max()):.1f}m): "
          f"{head['k_exceed']}/{head['n_events']} = {head['share']:.3f} "
          f"(Wilson {head['wilson_lo']:.3f}-{head['wilson_hi']:.3f}), "
          f"paired diff {head['median_paired_diff']:+.1f}")

# ------------------------------------------------------------ 1d silence signal
print()
print("=" * 72)
print("1d  Silence (no filing in prior 365 days) as the signal")
print("=" * 72)
pool = firms[firms["control_pool"]].sort_values("num_norm")
last_any = panel.groupby("num_norm")["filing"].max()  # for controls: all filings
sil_rows = []
excluded_young = 0
for _, f in failed.iterrows():
    e = f["event_date"]
    if (e - f["first_filing"]).days < DUTY_ESTABLISHED_DAYS:
        excluded_young += 1
        continue
    fl = [d for d in any_filings[f["num_norm"]] if d < e]
    f_silent = ((e - max(fl)).days > SILENCE_DAYS) if fl else True
    # matched controls at e: duty established, cohort on first period end,
    # sector where known
    cand = pool[(pool["first_filing"] <= e - pd.Timedelta(days=DUTY_ESTABLISHED_DAYS))
                & (pool["first_end"].notna())
                & ((pool["first_end"] - f["first_end"]).abs().dt.days <= COHORT_DAYS)]
    sector_used = False
    if isinstance(f["sic_section"], str):
        cs = cand[cand["sic_section"] == f["sic_section"]]
        if len(cs) >= MIN_CONTROLS:
            cand = cs
            sector_used = True
    # a control is silent at e if its last filing BEFORE e is >365d old
    c_last = []
    for num in cand["num_norm"]:
        flc = [d for d in any_filings[num] if d < e]
        c_last.append(((e - max(flc)).days > SILENCE_DAYS) if flc else True)
    c_silent_share = float(np.mean(c_last)) if c_last else np.nan
    sil_rows.append({"num_norm": f["num_norm"], "event_date": str(e.date()),
                     "failed_silent": bool(f_silent),
                     "n_controls": len(c_last),
                     "control_silent_share": c_silent_share,
                     "sector_matched": sector_used})
sil = pd.DataFrame(sil_rows)
K = int(sil["failed_silent"].sum())
n = len(sil)
p_f, lo_f, hi_f = wilson(K, n)
exp = float(sil["control_silent_share"].sum())
# Poisson-binomial simulation under the control rates
rng = np.random.default_rng(SEED)
probs = sil["control_silent_share"].to_numpy()
draws = (rng.random((10000, n)) < probs).sum(axis=1)
p_sim = float((draws >= K).mean())
# pooled control share for a Newcombe difference (overlap caveat recorded)
pooled_k = int(round((sil["control_silent_share"] * sil["n_controls"]).sum()))
pooled_n = int(sil["n_controls"].sum())
d, dlo, dhi = newcombe_diff(K, n, pooled_k, pooled_n)
res["silence"] = {
    "n_failed_duty_established": n, "excluded_young": excluded_young,
    "failed_silent": K, "failed_share": p_f,
    "failed_wilson": [lo_f, hi_f],
    "control_silent_share_mean": float(sil["control_silent_share"].mean()),
    "control_silent_share_median": float(sil["control_silent_share"].median()),
    "expected_silent_under_control_rates": exp,
    "simulation_p_one_sided": p_sim, "n_draws": 10000,
    "risk_ratio_vs_mean_control": p_f / float(sil["control_silent_share"].mean()),
    "newcombe_diff_vs_pooled_controls": [d, dlo, dhi],
    "pooled_controls": {"k": pooled_k, "n": pooled_n},
    "events": sil.to_dict("records"),
}
print(f"failed silent at event: {K}/{n} = {p_f:.3f} (Wilson {lo_f:.3f}-{hi_f:.3f})")
print(f"matched-control silent share: mean {sil['control_silent_share'].mean():.3f}, "
      f"median {sil['control_silent_share'].median():.3f}")
print(f"expected silent under control rates: {exp:.1f}; observed {K}; "
      f"simulation p (one-sided) = {p_sim:.5f}")
print(f"risk ratio vs mean control rate: "
      f"{p_f / sil['control_silent_share'].mean():.2f}")
print(f"Newcombe diff vs pooled controls: {d:+.3f} ({dlo:+.3f} to {dhi:+.3f})")

# combined signal: silent at event OR (eligible and exceeding control median)
head_rows = {r["num_norm"]: r for r in headline_from_sets(sets_primary, "avg_days")[1]}
combo = 0
n_combo = 0
for _, f in failed.iterrows():
    srow = sil[sil["num_norm"] == f["num_norm"]]
    if srow.empty:
        continue
    n_combo += 1
    silent = bool(srow["failed_silent"].iloc[0])
    det = head_rows.get(f["num_norm"], {}).get("exceeds", False)
    if silent or det:
        combo += 1
p_c, lo_c, hi_c = wilson(combo, n_combo)
res["combined_silence_or_deterioration"] = {
    "k": combo, "n": n_combo, "share": p_c, "wilson": [lo_c, hi_c]}
print(f"silent OR deteriorating vs control median: {combo}/{n_combo} = {p_c:.3f} "
      f"(Wilson {lo_c:.3f}-{hi_c:.3f})")

jdump(res, OUT / "attack_cessation.json")
