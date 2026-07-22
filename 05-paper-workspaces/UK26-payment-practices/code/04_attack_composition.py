"""UK-26 G2 attack 2: composition and mandate changes.

The reporting threshold and population changed over time (three policy
regimes; entry and exit of reporters each year) and the large-company
composition differs from the insolvent set. Five legs:

2a. Calendar-drift variant: recompute the headline on half-year panel-median
    demeaned values (the panel's median late share falls from ~25 to ~15 over
    the window, so a raw within-firm change fights a population tide).
2b. Sector: failed-firm sector mix against the panel; headline restricted to
    sector-matched events; construction (F) against the rest.
2c. Regime and population: regime of the reports used; reporter entry and exit
    by year; cohort alignment of failed firms and their controls.
2d. Actively filing controls: restrict controls to firms that themselves filed
    within 365 days of the event date, removing quiet controls (possible
    hidden shrinkage or distress) from the comparison set.
2e. Silence composition check: is the failed-vs-control silence gap (attack 1)
    robust to measuring silence only among firms whose duty plausibly still
    binds, proxied by having filed at least 4 reports ever.

Writes results/attack_composition.json.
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
sets = build_matched_sets(firms, paths, cutoff_mode="last_filing")
elig = [s for s in sets if s["failed_stats"] is not None
        and len(s["controls"]) >= MIN_CONTROLS]
res = {}

# ------------------------------------------------------------- 2a calendar drift
print("=" * 72)
print("2a  Calendar-demeaned headline (half-year panel medians removed)")
print("=" * 72)
res["demeaned"] = {}
for metric in ["avg_days", "pct_late"]:
    head, _ = headline_from_sets(sets, metric, demeaned=True)
    res["demeaned"][metric] = head
    print(f"[{metric}] {head['k_exceed']}/{head['n_events']} = {head['share']:.3f} "
          f"(Wilson {head['wilson_lo']:.3f}-{head['wilson_hi']:.3f}), "
          f"p = {head['binom_p']:.4f}, paired diff {head['median_paired_diff']:+.1f}")

# --------------------------------------------------------------------- 2b sector
print()
print("=" * 72)
print("2b  Sector composition")
print("=" * 72)
panel_sections = firms[firms["control_pool"]]["sic_section"].value_counts(normalize=True)
failed_sections = failed["sic_section"].value_counts(dropna=False, normalize=True)
res["sector_mix"] = {
    "failed": {(k if isinstance(k, str) else "UNKNOWN"): float(v)
               for k, v in failed_sections.items()},
    "panel": {k: float(v) for k, v in panel_sections.head(10).items()},
}
kF = int((failed["sic_section"] == "F").sum())
nK = int(failed["sic_section"].notna().sum())
pF, loF, hiF = wilson(kF, nK)
pF_panel = float((firms[firms["control_pool"]]["sic_section"] == "F").mean() /
                 firms[firms["control_pool"]]["sic_section"].notna().mean())
res["construction_share"] = {"failed": [kF, nK, pF, loF, hiF],
                             "panel_sic_known": pF_panel}
print(f"construction (F) share of failed with known SIC: {kF}/{nK} = {pF:.3f} "
      f"(Wilson {loF:.3f}-{hiF:.3f}) vs panel {pF_panel:.3f}")

sector_sets = [s for s in elig if s["sector_matched"]]
head_sm, _ = headline_from_sets(sector_sets, "avg_days")
res["sector_matched_only"] = head_sm
print(f"sector-matched events only: {head_sm['k_exceed']}/{head_sm['n_events']} "
      f"= {head_sm['share']:.3f} (Wilson {head_sm['wilson_lo']:.3f}-"
      f"{head_sm['wilson_hi']:.3f}), paired diff {head_sm['median_paired_diff']:+.1f}")
f_sets = [s for s in elig if s["sic_section"] == "F"]
nf_sets = [s for s in elig if s["sic_section"] not in (None, "F")]
head_f, _ = headline_from_sets(f_sets, "avg_days")
head_nf, _ = headline_from_sets(nf_sets, "avg_days")
res["construction_events"] = head_f
res["non_construction_events"] = head_nf
print(f"construction events: {head_f['k_exceed']}/{head_f['n_events']} = "
      f"{head_f['share']:.3f} (Wilson {head_f['wilson_lo']:.3f}-{head_f['wilson_hi']:.3f})")
print(f"non-construction (known SIC): {head_nf['k_exceed']}/{head_nf['n_events']} = "
      f"{head_nf['share']:.3f} (Wilson {head_nf['wilson_lo']:.3f}-{head_nf['wilson_hi']:.3f})")

# --------------------------------------------------- 2c regime and population
print()
print("=" * 72)
print("2c  Regime of measured reports; reporter entry and exit")
print("=" * 72)
fin_regimes = pd.Series([s["failed_stats"]["final_regime"] for s in elig]).value_counts()
res["final_report_regime_failed"] = fin_regimes.to_dict()
print(f"regime of failed firms' final reports: {fin_regimes.to_dict()}")
years = range(2018, 2027)
active_by_year = {}
first_year = panel.groupby("num_norm")["filing"].min().dt.year
last_year = panel.groupby("num_norm")["filing"].max().dt.year
for y in years:
    filers = panel[panel["filing"].dt.year == y]["num_norm"].nunique()
    entrants = int((first_year == y).sum())
    leavers = int((last_year == y).sum())  # final filing in y (right-censored at 2026)
    active_by_year[y] = {"filers": filers, "entrants": entrants,
                         "final_filing_in_year": leavers}
res["population_by_year"] = active_by_year
print("year: filers / entrants / firms whose last filing falls in year")
for y, d in active_by_year.items():
    print(f"  {y}: {d['filers']} / {d['entrants']} / {d['final_filing_in_year']}")
# cohort alignment: first valid period end year, failed vs their controls
fy = pd.Series([s["failed_stats"]["first_end"].year for s in elig]).value_counts().sort_index()
res["failed_first_valid_year"] = {int(k): int(v) for k, v in fy.items()}
print(f"failed firms' first valid period-end year: {res['failed_first_valid_year']}")

# ------------------------------------------------- 2d actively filing controls
print()
print("=" * 72)
print("2d  Actively filing controls only (filed within 365d of event)")
print("=" * 72)
last_any = panel.groupby("num_norm")["filing"].max()
sets_active = []
for s in sets:
    if s["failed_stats"] is None:
        continue
    e = s["event_date"]
    keep = {}
    for num, st in s["controls"].items():
        # control filed something in the 365 days before the event
        fl = panel[(panel["num_norm"] == num)]["filing"]
        recent = fl[(fl < e) & (fl >= e - pd.Timedelta(days=SILENCE_DAYS))]
        if len(recent):
            keep[num] = st
    s2 = dict(s)
    s2["controls"] = keep
    sets_active.append(s2)
res["active_controls"] = {}
for metric in ["avg_days", "pct_late"]:
    head, _ = headline_from_sets(sets_active, metric)
    res["active_controls"][metric] = head
    print(f"[{metric}] {head['k_exceed']}/{head['n_events']} = {head['share']:.3f} "
          f"(Wilson {head['wilson_lo']:.3f}-{head['wilson_hi']:.3f}), "
          f"p = {head['binom_p']:.4f}, paired diff {head['median_paired_diff']:+.1f}")

# -------------------------------------- 2e silence among established filers only
print()
print("=" * 72)
print("2e  Silence gap restricted to firms with >=4 lifetime reports")
print("=" * 72)
n_rep = panel.groupby("num_norm").size()
pool = firms[firms["control_pool"]].sort_values("num_norm")
any_filings = panel.sort_values("filing").groupby("num_norm")["filing"].agg(list)
sil_rows = []
for _, f in failed.iterrows():
    e = f["event_date"]
    if (e - f["first_filing"]).days < DUTY_ESTABLISHED_DAYS:
        continue
    if n_rep[f["num_norm"]] < 4:
        continue
    fl = [d for d in any_filings[f["num_norm"]] if d < e]
    f_silent = ((e - max(fl)).days > SILENCE_DAYS) if fl else True
    cand = pool[(pool["first_filing"] <= e - pd.Timedelta(days=DUTY_ESTABLISHED_DAYS))
                & (pool["first_end"].notna())
                & ((pool["first_end"] - f["first_end"]).abs().dt.days <= COHORT_DAYS)
                & (pool["n_reports"] >= 4)]
    sector_used = False
    if isinstance(f["sic_section"], str):
        cs = cand[cand["sic_section"] == f["sic_section"]]
        if len(cs) >= MIN_CONTROLS:
            cand = cs
            sector_used = True
    c_sil = []
    for num in cand["num_norm"]:
        flc = [d for d in any_filings[num] if d < e]
        c_sil.append(((e - max(flc)).days > SILENCE_DAYS) if flc else True)
    sil_rows.append({"failed_silent": bool(f_silent),
                     "control_silent_share": float(np.mean(c_sil)) if c_sil else np.nan,
                     "n_controls": len(c_sil)})
sil = pd.DataFrame(sil_rows)
K = int(sil["failed_silent"].sum())
n = len(sil)
p_f, lo_f, hi_f = wilson(K, n)
rng = np.random.default_rng(SEED)
probs = sil["control_silent_share"].to_numpy()
draws = (rng.random((10000, n)) < probs).sum(axis=1)
p_sim = float((draws >= K).mean())
res["silence_ge4_reports"] = {
    "n_failed": n, "failed_silent": K, "failed_share": p_f,
    "failed_wilson": [lo_f, hi_f],
    "control_silent_share_mean": float(sil["control_silent_share"].mean()),
    "expected_under_control_rates": float(sil["control_silent_share"].sum()),
    "simulation_p_one_sided": p_sim,
    "risk_ratio": p_f / float(sil["control_silent_share"].mean()),
}
print(f"failed silent: {K}/{n} = {p_f:.3f} (Wilson {lo_f:.3f}-{hi_f:.3f}); "
      f"control mean {sil['control_silent_share'].mean():.3f}; "
      f"risk ratio {p_f / sil['control_silent_share'].mean():.2f}; "
      f"simulation p = {p_sim:.5f}")

jdump(res, OUT / "attack_composition.json")
