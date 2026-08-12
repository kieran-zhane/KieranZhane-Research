"""UK-26 red-team corrections (post-review round 1).

Implements and quantifies every correction the review round required, with
before/after numbers. Legs:

RT1. Autopsy verification. Every named-firm anecdote checked programmatically
     against the panel: Buckingham Group's actual last-filing gap (43 days,
     not '14 months'; failed_silent False), the ISG group's per-entity metric
     directions, Carillion's absence.
RT2. Level-interval audit. Which of the four level intervals (and which
     intervals anywhere in the cut table) exclude one half; corrects the
     'only interval in the paper clear of one half' sentence.
RT3. Control-pool repair (the within-window contamination defect). The pool
     is purged of (i) reporters whose company number appears in the on-disk
     Gazette CVL census for 2022-2024 (UK-10 pull, wider than the 2023-only
     CVL bound used for events), and (ii) reporters in insolvency-adjacent
     register status at 2026-07 (in administration, liquidation,
     administrative receivership, voluntary arrangement), which catches by
     company number the five ISG entities that entered administration inside
     the window via a multi-company notice from which the extraction took a
     single number. A dissolved-excluded pool is run as a further sensitivity.
     The full nine-cut table, levels table, nil-taper and silence results are
     recomputed on the repaired pool.
RT4. Corporate-group dependence. Failed reporters are clustered into
     corporate groups by three deterministic, data-driven rules (co-filing
     signature: one firm's pre-event filing-date set a subset of the other's
     with the same last filing date and at least three shared dates; same
     event date and type; identical distinctive first name token of at least
     four characters). Silence and drift are recomputed at group level
     (keep-first de-duplication, ties broken against the silence hypothesis)
     and with second-stage events (any event whose group has a strictly
     earlier in-sample event) excluded.
RT5. Nil-validity sensitivity. The Methods said 'valid (non-nil)' while the
     code defines validity by field presence; 8,103 nil-flagged reports carry
     values. The headline is recomputed with those reports excluded from
     signal paths.
RT6. Silence operating characteristics. Lead-time distribution of silence
     onset before the event, never-silent count, sensitivity / false-positive
     rate / implied PPV at the in-window base rate, and a 30-day event-date
     shift sensitivity.
RT7. Metric-divergence panel statistic. Share of eligible failed reporters
     whose two metric changes have opposite signs, against the matched-control
     rate (the mechanism previously carried by the ISG anecdote alone).
RT8. Levels-versus-changes paired test (McNemar) on the identical events.
RT9. Baseline-matched drift cut: controls restricted to the same tercile of
     the control baseline distribution as the failed firm (mean-reversion
     check).
RT10. Denominator audit for the silence risk ratio (mean per-event control
     rate against pooled control rate); the least favourable defensible
     silence cut label used here was later withdrawn at the v2 round
     (V2-ADJUDICATION.md section 4): the cut itself remains the abstract's.

SEED=0; deterministic. Writes results/redteam_fixes.json.
"""

import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (COHORT_DAYS, DUTY_ESTABLISHED_DAYS, MIN_CONTROLS,
                    MIN_VALID_REPORTS, OUT, SEED, SILENCE_DAYS,
                    bootstrap_median_diff, build_matched_sets, firm_paths,
                    headline_from_sets, jdump, load_firms, load_panel,
                    newcombe_diff, placement_null, sign_mde, wilson)

WS = Path(__file__).resolve().parents[1]
UK10_CVL = (WS.parent / "UK10-britcredit-benchmark" / "data" / "processed" /
            "gazette_cvl_liq_2022_2024.parquet")

panel = load_panel()
firms = load_firms()
paths = firm_paths(panel)
failed = firms[firms["failed"]].sort_values("num_norm")
any_filings = panel.sort_values("filing").groupby("num_norm")["filing"].agg(list)
res = {}

INSOLVENT_STATUSES = {
    "Liquidation", "In Administration",
    "In Administration/Administrative Receiver",
    "Administrative Receiver", "Voluntary Arrangement",
    "In Administration/Receiver Manager", "Receiver Manager",
    "Live but Receiver Manager on at least one charge",
}


def silence_leg(pool, event_shift_days=0, min_lifetime_reports=0,
                keep_events=None):
    """Replicates attack-1 leg 1d on an arbitrary control pool.

    keep_events: optional set of failed num_norm to retain (group de-dup /
    second-stage exclusion); None keeps all duty-established failed firms.
    """
    rows = []
    excluded_young = 0
    n_rep = panel.groupby("num_norm").size()
    for _, f in failed.iterrows():
        e = f["event_date"] - pd.Timedelta(days=event_shift_days)
        if (f["event_date"] - f["first_filing"]).days < DUTY_ESTABLISHED_DAYS:
            excluded_young += 1
            continue
        if min_lifetime_reports and n_rep[f["num_norm"]] < min_lifetime_reports:
            continue
        if keep_events is not None and f["num_norm"] not in keep_events:
            continue
        fl = [d for d in any_filings[f["num_norm"]] if d < e]
        f_silent = ((e - max(fl)).days > SILENCE_DAYS) if fl else True
        cand = pool[(pool["first_filing"] <= e - pd.Timedelta(days=DUTY_ESTABLISHED_DAYS))
                    & (pool["first_end"].notna())
                    & ((pool["first_end"] - f["first_end"]).abs().dt.days <= COHORT_DAYS)]
        if min_lifetime_reports:
            cand = cand[cand["n_reports"] >= min_lifetime_reports]
        if isinstance(f["sic_section"], str):
            cs = cand[cand["sic_section"] == f["sic_section"]]
            if len(cs) >= MIN_CONTROLS:
                cand = cs
        c_sil = []
        for num in cand["num_norm"]:
            flc = [d for d in any_filings[num] if d < e]
            c_sil.append(((e - max(flc)).days > SILENCE_DAYS) if flc else True)
        rows.append({"num_norm": f["num_norm"],
                     "event_date": str(f["event_date"].date()),
                     "failed_silent": bool(f_silent),
                     "n_controls": len(c_sil),
                     "control_silent_share": float(np.mean(c_sil)) if c_sil else np.nan})
    sil = pd.DataFrame(rows)
    K = int(sil["failed_silent"].sum())
    n = len(sil)
    p_f, lo_f, hi_f = wilson(K, n)
    mean_c = float(sil["control_silent_share"].mean())
    pooled_k = int(round((sil["control_silent_share"] * sil["n_controls"]).sum()))
    pooled_n = int(sil["n_controls"].sum())
    pooled_c = pooled_k / pooled_n
    rng = np.random.default_rng(SEED)
    draws = (rng.random((10000, n)) < sil["control_silent_share"].to_numpy()).sum(axis=1)
    p_sim = float((draws >= K).mean())
    d, dlo, dhi = newcombe_diff(K, n, pooled_k, pooled_n)
    return {
        "k": K, "n": n, "share": p_f, "wilson": [lo_f, hi_f],
        "excluded_young": excluded_young,
        "control_mean": mean_c, "control_pooled": pooled_c,
        "pooled_controls": {"k": pooled_k, "n": pooled_n},
        "expected_under_control_rates": float(sil["control_silent_share"].sum()),
        "simulation_p_one_sided": p_sim, "n_draws": 10000,
        "risk_ratio_vs_mean": p_f / mean_c,
        "risk_ratio_vs_pooled": p_f / pooled_c,
        "newcombe_diff_vs_pooled": [d, dlo, dhi],
        "events": sil.to_dict("records"),
    }


def cut_table_for_pool(firms_pool, tag):
    """The nine-cut table, levels and nil-taper on an arbitrary pool."""
    fp = firms[firms["failed"] | firms_pool].copy()
    sets = build_matched_sets(fp, paths, cutoff_mode="last_filing")
    sets_naive = build_matched_sets(fp, paths, cutoff_mode="event")
    elig = [s for s in sets if s["failed_stats"] is not None
            and len(s["controls"]) >= MIN_CONTROLS]
    out = {"n_eligible": len(elig),
           "n_sector_matched": sum(s["sector_matched"] for s in elig),
           "controls_per_event_median": float(np.median([len(s["controls"]) for s in elig]))}
    cuts = {}
    out["primary_full"] = {}
    for m in ["avg_days", "pct_late"]:
        h, rows = headline_from_sets(sets, m)
        cuts[f"primary {m}"] = h
        out["primary_full"][m] = {
            **{kk: h[kk] for kk in ["k_exceed", "n_events", "share",
                                    "wilson_lo", "wilson_hi", "binom_p",
                                    "mean_placement", "median_D_fail",
                                    "median_ctl_median", "median_paired_diff",
                                    "mde_share_at_80pct_power"]},
            "placement_null": placement_null(rows),
            "median_paired_diff_bootstrap": bootstrap_median_diff(rows),
        }
        if m == "avg_days":
            out["primary_rows"] = rows
            out["controls_per_event_min"] = int(min(r["n_controls"] for r in rows))
            out["controls_per_event_max"] = int(max(r["n_controls"] for r in rows))
        h2, _ = headline_from_sets(sets_naive, m)
        cuts[f"naive event cutoff {m}"] = h2
        h3, _ = headline_from_sets(sets, m, demeaned=True)
        cuts[f"demeaned {m}"] = h3
    h_sm, _ = headline_from_sets([s for s in elig if s["sector_matched"]], "avg_days")
    cuts["sector-matched only"] = h_sm
    # actively filing controls
    sets_active = []
    for s in sets:
        if s["failed_stats"] is None:
            continue
        e = s["event_date"]
        keep = {}
        for num, st in s["controls"].items():
            fl = [d for d in any_filings[num]
                  if d < e and d >= e - pd.Timedelta(days=SILENCE_DAYS)]
            if fl:
                keep[num] = st
        s2 = dict(s)
        s2["controls"] = keep
        sets_active.append(s2)
    for m in ["avg_days", "pct_late"]:
        h, _ = headline_from_sets(sets_active, m)
        cuts[f"active controls {m}"] = h
    out["cut_table"] = {k: {kk: v[kk] for kk in
                            ["k_exceed", "n_events", "share", "wilson_lo",
                             "wilson_hi", "binom_p", "median_paired_diff"]}
                        for k, v in cuts.items()}
    shares = {k: v["share"] for k, v in cuts.items()}
    lf = max(shares, key=shares.get)
    out["cut_range"] = [min(shares.values()), max(shares.values())]
    out["least_favourable_cut"] = {"name": lf, **out["cut_table"][lf]}
    # levels on the identical matched sets
    out["levels"] = {}
    for key in ["final_avg_days", "base_avg_days", "final_pct_late", "base_pct_late"]:
        k = 0
        vf, vc = [], []
        for s in elig:
            lf_ = s["failed_stats"][key]
            lc = np.median([c[key] for c in s["controls"].values()])
            vf.append(lf_)
            vc.append(lc)
            if lf_ > lc:
                k += 1
        n = len(elig)
        p, lo, hi = wilson(k, n)
        out["levels"][key] = {"k": k, "n": n, "share": p, "wilson": [lo, hi],
                              "median_failed": float(np.median(vf)),
                              "median_control_median": float(np.median(vc)),
                              "clears_half": lo > 0.5}
    # nil-taper (last pre-event filed report a nil return)
    all_r = panel.sort_values(["num_norm", "end"])
    k_nil = n_nil = 0
    for s in elig:
        g = all_r[(all_r["num_norm"] == s["num_norm"])
                  & (all_r["filing"] < s["event_date"])]
        if g.empty:
            continue
        n_nil += 1
        k_nil += int(bool(g["nil"].iloc[-1]))
    p, lo, hi = wilson(k_nil, n_nil)
    out["last_report_nil"] = {"k": k_nil, "n": n_nil, "share": p,
                              "wilson": [lo, hi]}
    print(f"[{tag}] eligible {len(elig)}; cut range "
          f"{out['cut_range'][0]:.3f}-{out['cut_range'][1]:.3f}; "
          f"least favourable {lf} {shares[lf]:.3f}")
    return out, sets, elig


# ======================================================================= RT1
print("=" * 72)
print("RT1  Autopsy verification against the panel")
print("=" * 72)
with open(OUT / "attack_cessation.json") as f:
    A1_old = json.load(f)
sil_old = {r["num_norm"]: r for r in A1_old["silence"]["events"]}
autopsy = {}
for num in ["02181671", "00450103", "02721627", "02989004", "02997684",
            "06954059", "10289327"]:
    row = firms[firms["num_norm"] == num]
    g = panel[(panel["num_norm"] == num)].sort_values("end")
    v = g[g["valid"]]
    ev = row["event_date"].iloc[0] if bool(row["failed"].iloc[0]) else None
    last_fil = g["filing"].max()
    a = {"name": row["name"].iloc[0],
         "gazette_linked": bool(row["failed"].iloc[0]),
         "last_filing": str(last_fil.date()),
         "baseline_avg_days": float(v["avg_days"].iloc[:2].mean()),
         "final_avg_days": float(v["avg_days"].iloc[-1]),
         "baseline_pct_late": float(v["pct_late"].iloc[:2].mean()),
         "final_pct_late": float(v["pct_late"].iloc[-1])}
    a["avg_days_direction"] = ("falls" if a["final_avg_days"] < a["baseline_avg_days"]
                               else "rises")
    a["pct_late_direction"] = ("falls" if a["final_pct_late"] < a["baseline_pct_late"]
                               else "rises")
    if ev is not None:
        pre = g[g["filing"] < ev]
        a["event_date"] = str(ev.date())
        a["gap_days_last_filing_to_event"] = int((ev - pre["filing"].max()).days)
        a["failed_silent_in_pipeline"] = bool(sil_old[num]["failed_silent"]) if num in sil_old else None
    autopsy[num] = a
res["rt1_autopsies"] = autopsy
b = autopsy["02181671"]
res["rt1_buckingham_verdict"] = {
    "manuscript_claimed": "fell silent 14 months before its September 2023 administration",
    "actual": f"filed to within {b['gap_days_last_filing_to_event']} days of the event; "
              f"failed_silent False; improving on both metrics "
              f"(avg days {b['baseline_avg_days']:.0f} to {b['final_avg_days']:.0f}, "
              f"late share {b['baseline_pct_late']:.1f} to {b['final_pct_late']:.1f})",
    "claim_withdrawn": True,
}
n_isg_avg_falls = sum(1 for n2, a in autopsy.items()
                      if n2 != "02181671" and a["avg_days_direction"] == "falls")
n_isg_late_rises = sum(1 for n2, a in autopsy.items()
                       if n2 != "02181671" and a["pct_late_direction"] == "rises")
res["rt1_isg_directions"] = {"n_entities": 6,
                             "avg_days_falls_in": n_isg_avg_falls,
                             "pct_late_rises_in": n_isg_late_rises}
raw_names = pd.read_csv(WS / "data" / "raw" / "ppr_export_2026-07-20.csv",
                        dtype=str, low_memory=False, usecols=["Company"])
res["rt1_carillion_reports"] = int(raw_names["Company"].str.upper()
                                   .str.contains("CARILLION", na=False).sum())
print(f"Buckingham: gap {b['gap_days_last_filing_to_event']} days; "
      f"ISG avg-days falls in {n_isg_avg_falls}/6, late share rises in "
      f"{n_isg_late_rises}/6; Carillion reports {res['rt1_carillion_reports']}")

# ======================================================================= RT2
print()
print("=" * 72)
print("RT2  Level-interval audit (before repair)")
print("=" * 72)
with open(OUT / "support.json") as f:
    S_old = json.load(f)
clears = {k: v["wilson"][0] > 0.5 for k, v in S_old["levels"].items()}
res["rt2_levels_clearing_half_before"] = {
    "intervals_clearing_half": [k for k, v in clears.items() if v],
    "count": int(sum(clears.values())),
    "manuscript_claimed": "the only interval in the paper clear of one half (final late share)",
    "actual": "all four level intervals have Wilson lower bounds above one half",
}
print(f"level intervals clearing one half: {sum(clears.values())}/4 "
      f"(claimed: 1)")

# ======================================================================= RT3
print()
print("=" * 72)
print("RT3  Control-pool repair")
print("=" * 72)
cvl = pd.read_parquet(UK10_CVL)
from common import norm_number
cvl_nums = set(cvl["company_number"].dropna().map(norm_number))
pool_A = firms["control_pool"]
in_cvl = firms["num_norm"].isin(cvl_nums)
insolv_status = firms["company_status"].isin(INSOLVENT_STATUSES)
pool_B = pool_A & ~in_cvl
pool_C = pool_B & ~insolv_status
pool_D = pool_C & firms["in_register"]
isg5 = ["00450103", "02721627", "02989004", "02997684", "10289327"]
res["rt3_pool_repair"] = {
    "pool_A_before": int(pool_A.sum()),
    "removed_by_cvl_census_2022_2024": int((pool_A & in_cvl).sum()),
    "removed_by_insolvency_status": int((pool_B & insolv_status).sum()),
    "pool_C_repaired": int(pool_C.sum()),
    "removed_dissolved_for_pool_D": int((pool_C & ~firms["in_register"]).sum()),
    "pool_D_no_dissolved": int(pool_D.sum()),
    "isg5_in_pool_A": int(firms[firms["num_norm"].isin(isg5)]["control_pool"].sum()),
    "isg5_in_pool_C": int(pool_C[firms["num_norm"].isin(isg5)].sum()),
    "multi_company_notices_in_sample": None,  # filled below
}
gaz = pd.read_parquet(WS.parent / "_shared-infrastructure" / "data" /
                      "processed" / "gazette_events_sample.parquet")
res["rt3_pool_repair"]["multi_company_notices_in_sample"] = int(
    gaz["company_name"].str.contains(" and other companies", case=False,
                                     na=False).sum())
print(f"pool A {int(pool_A.sum())} -> B {int(pool_B.sum())} "
      f"(-{int((pool_A & in_cvl).sum())} in CVL census) -> C {int(pool_C.sum())} "
      f"(-{int((pool_B & insolv_status).sum())} insolvency-status); "
      f"ISG five in pool: {int(firms[firms['num_norm'].isin(isg5)]['control_pool'].sum())} -> "
      f"{int(pool_C[firms['num_norm'].isin(isg5)].sum())}")

# ISG-five appearances in the old matched sets
fp_old = firms[firms["failed"] | firms["control_pool"]]
sets_old = build_matched_sets(fp_old, paths, cutoff_mode="last_filing")
elig_old = [s for s in sets_old if s["failed_stats"] is not None
            and len(s["controls"]) >= MIN_CONTROLS]
n_ev_with_isg = sum(1 for s in elig_old if any(n2 in s["controls"] for n2 in isg5))
n_isg_appearances = sum(sum(n2 in s["controls"] for n2 in isg5) for s in elig_old)
res["rt3_isg5_in_old_control_sets"] = {"events_affected": n_ev_with_isg,
                                       "of": len(elig_old),
                                       "appearances": n_isg_appearances}
print(f"ISG five appeared in {n_ev_with_isg}/{len(elig_old)} old matched sets "
      f"({n_isg_appearances} appearances)")

after_C, sets_C, elig_C = cut_table_for_pool(pool_C, "pool C")
res["rt3_after_pool_C"] = after_C
after_D, _, _ = cut_table_for_pool(pool_D, "pool D")
res["rt3_after_pool_D"] = {k: after_D[k] for k in
                           ["n_eligible", "cut_range", "least_favourable_cut"]}
res["rt3_after_pool_D"]["primary_avg_days"] = after_D["cut_table"]["primary avg_days"]
res["rt3_after_pool_D"]["levels_final_pct_late"] = after_D["levels"]["final_pct_late"]

pool_C_df = firms[pool_C].sort_values("num_norm")
pool_D_df = firms[pool_D].sort_values("num_norm")
sil_C = silence_leg(pool_C_df)
sil_D = silence_leg(pool_D_df)
sil_C_ge4 = silence_leg(pool_C_df, min_lifetime_reports=4)
res["rt3_silence_pool_C"] = sil_C
res["rt3_silence_pool_D"] = {k: sil_D[k] for k in
                             ["k", "n", "share", "wilson", "control_mean",
                              "control_pooled", "risk_ratio_vs_mean",
                              "risk_ratio_vs_pooled", "newcombe_diff_vs_pooled",
                              "simulation_p_one_sided"]}
res["rt3_silence_pool_C_ge4"] = {k: sil_C_ge4[k] for k in
                                 ["k", "n", "share", "wilson", "control_mean",
                                  "risk_ratio_vs_mean", "risk_ratio_vs_pooled",
                                  "simulation_p_one_sided"]}
print(f"silence pool C: {sil_C['k']}/{sil_C['n']} = {sil_C['share']:.3f} "
      f"vs mean {sil_C['control_mean']:.3f} (RR {sil_C['risk_ratio_vs_mean']:.2f}; "
      f"vs pooled {sil_C['risk_ratio_vs_pooled']:.2f}), sim p {sil_C['simulation_p_one_sided']}")

# staleness terciles and sector cells on the repaired pool, so every number
# the manuscript carries is computed against the repaired control pool
for s in elig_C:
    s["gap_m"] = (s["event_date"] - s["failed_stats"]["final_filing"]).days / 30.44
gaps_e = np.array([s["gap_m"] for s in elig_C])
t1, t2 = np.quantile(gaps_e, [1 / 3, 2 / 3])
terc = {"cut_points_months": [float(t1), float(t2)], "terciles": {}}
for name, lo_, hi_ in [("fresh", -1, t1), ("mid", t1, t2), ("stale", t2, 1e9)]:
    sub = [s for s in elig_C if lo_ < s["gap_m"] <= hi_]
    h, _ = headline_from_sets(sub, "avg_days")
    terc["terciles"][name] = {"n": h["n_events"], "k": h["k_exceed"],
                              "share": h["share"], "wilson_lo": h["wilson_lo"],
                              "wilson_hi": h["wilson_hi"]}
res["rt3_staleness_terciles_pool_C"] = terc
f_sets = [s for s in elig_C if s["sic_section"] == "F"]
nf_sets = [s for s in elig_C if s["sic_section"] not in (None, "F")]
h_f, _ = headline_from_sets(f_sets, "avg_days")
h_nf, _ = headline_from_sets(nf_sets, "avg_days")
res["rt3_construction_pool_C"] = {
    "construction": {k: h_f[k] for k in ["k_exceed", "n_events", "share",
                                         "wilson_lo", "wilson_hi"]},
    "non_construction": {k: h_nf[k] for k in ["k_exceed", "n_events", "share",
                                              "wilson_lo", "wilson_hi"]}}
print(f"pool C terciles: " + ", ".join(
    f"{k} {v['k']}/{v['n']}={v['share']:.3f}" for k, v in terc["terciles"].items()))
print(f"pool C construction {h_f['k_exceed']}/{h_f['n_events']}={h_f['share']:.3f}; "
      f"non-construction {h_nf['k_exceed']}/{h_nf['n_events']}={h_nf['share']:.3f}")

# ======================================================================= RT4
print()
print("=" * 72)
print("RT4  Corporate-group dependence")
print("=" * 72)
fseq = {}
for _, f in failed.iterrows():
    e = f["event_date"]
    fseq[f["num_norm"]] = frozenset(
        d for d in any_filings[f["num_norm"]] if d < e)
names = dict(zip(failed["num_norm"], failed["name"]))
evd = dict(zip(failed["num_norm"], failed["event_date"]))
evt = dict(zip(failed["num_norm"], failed["event_type"]))
import re as _re
first_tok = {n2: _re.split(r"[^A-Z]+", names[n2].upper().strip())[0]
             for n2 in fseq}
parent = {n2: n2 for n2 in fseq}


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[max(ra, rb)] = min(ra, rb)


edges = []
for a, b2 in combinations(sorted(fseq), 2):
    sa, sb = fseq[a], fseq[b2]
    e1 = (len(sa) >= 3 and len(sb) >= 3 and (sa <= sb or sb <= sa)
          and len(sa & sb) >= 3 and max(sa) == max(sb))
    e2 = evd[a] == evd[b2] and evt[a] == evt[b2]
    e3 = (first_tok[a] == first_tok[b2] and len(first_tok[a]) >= 4)
    if e1 or e2 or e3:
        union(a, b2)
        edges.append({"a": a, "b": b2,
                      "rules": [r for r, v in
                                [("cofiling_subset", e1),
                                 ("same_event_date_type", e2),
                                 ("name_token", e3)] if v]})
groups = {}
for n2 in fseq:
    groups.setdefault(find(n2), []).append(n2)
multi = {k: v for k, v in groups.items() if len(v) > 1}
res["rt4_groups"] = {
    "n_events": len(fseq), "n_groups": len(groups),
    "multi_entity_groups": {k: {"members": sorted(v),
                                "names": [names[m] for m in sorted(v)]}
                            for k, v in sorted(multi.items())},
    "edges": edges,
}
print(f"{len(fseq)} events -> {len(groups)} corporate groups; "
      f"{len(multi)} multi-entity groups:")
for k, v in sorted(multi.items()):
    print(f"  {names[k][:40]}: {len(v)} entities")

# keep-first de-duplication for silence (ties broken against the hypothesis:
# at the same first event date prefer a non-silent member, then lowest number)
sil_events = {r["num_norm"]: r for r in sil_C["events"]}
keep = set()
second_stage = set()
for root, members in groups.items():
    ms = [m for m in members if m in sil_events]
    if not ms:
        continue
    first_date = min(evd[m] for m in ms)
    firsts = [m for m in ms if evd[m] == first_date]
    non_silent_firsts = [m for m in firsts
                         if not sil_events[m]["failed_silent"]]
    keep.add(min(non_silent_firsts) if non_silent_firsts else min(firsts))
    for m in ms:
        if evd[m] > first_date:
            second_stage.add(m)
sil_dedup = silence_leg(pool_C_df, keep_events=keep)
sil_nostage2 = silence_leg(
    pool_C_df, keep_events={m for m in sil_events if m not in second_stage})
res["rt4_silence_group_dedup"] = {k: sil_dedup[k] for k in
                                  ["k", "n", "share", "wilson", "control_mean",
                                   "control_pooled", "risk_ratio_vs_mean",
                                   "risk_ratio_vs_pooled",
                                   "newcombe_diff_vs_pooled",
                                   "expected_under_control_rates",
                                   "simulation_p_one_sided"]}
res["rt4_silence_excl_second_stage"] = {k: sil_nostage2[k] for k in
                                        ["k", "n", "share", "wilson",
                                         "control_mean", "risk_ratio_vs_mean",
                                         "risk_ratio_vs_pooled",
                                         "simulation_p_one_sided"]}
res["rt4_second_stage_events"] = sorted(second_stage)
print(f"group de-dup silence: {sil_dedup['k']}/{sil_dedup['n']} = "
      f"{sil_dedup['share']:.3f} (RR vs mean {sil_dedup['risk_ratio_vs_mean']:.2f}, "
      f"vs pooled {sil_dedup['risk_ratio_vs_pooled']:.2f}, "
      f"sim p {sil_dedup['simulation_p_one_sided']})")
print(f"second-stage excluded ({len(second_stage)} events): "
      f"{sil_nostage2['k']}/{sil_nostage2['n']} = {sil_nostage2['share']:.3f}")

# drift de-dup on the repaired eligible sets (tie-break least favourable to
# the null claim: prefer an exceeding member at the same first event date)
head_C_rows = {r["num_norm"]: r for r in after_C["primary_rows"]}
keep_drift = set()
for root, members in groups.items():
    ms = [m for m in members if m in head_C_rows]
    if not ms:
        continue
    first_date = min(evd[m] for m in ms)
    firsts = [m for m in ms if evd[m] == first_date]
    exceeding = [m for m in firsts if head_C_rows[m]["exceeds"]]
    keep_drift.add(min(exceeding) if exceeding else min(firsts))
kd = [head_C_rows[m] for m in sorted(keep_drift)]
k_d = sum(r["exceeds"] for r in kd)
n_d = len(kd)
p, lo, hi = wilson(k_d, n_d)
res["rt4_drift_group_dedup"] = {"k": k_d, "n": n_d, "share": p,
                                "wilson": [lo, hi],
                                "mde": 0.5 + sign_mde(n_d)}
print(f"group de-dup drift (avg days): {k_d}/{n_d} = {p:.3f} "
      f"(Wilson {lo:.3f}-{hi:.3f})")

# ======================================================================= RT5
print()
print("=" * 72)
print("RT5  Nil-validity sensitivity")
print("=" * 72)
n_overlap = int((panel["valid"] & panel["nil"]).sum())
elig_nums = [s["num_norm"] for s in elig_C]
n_nil_in_baseline = 0
for num in elig_nums:
    g = paths[num]
    e = evd[num]
    pre = g[g["filing"] < e]
    if bool(pre["nil"].iloc[:2].any()):
        n_nil_in_baseline += 1
panel_strict = panel.copy()
panel_strict["valid"] = panel_strict["valid"] & ~panel_strict["nil"]
paths_strict = firm_paths(panel_strict)
fp_C = firms[firms["failed"] | pool_C]
sets_strict = build_matched_sets(fp_C, paths_strict, cutoff_mode="last_filing")
res["rt5_nil_validity"] = {
    "nil_flagged_reports_carrying_values": n_overlap,
    "eligible_failed_with_nil_flag_in_baseline": n_nil_in_baseline,
    "of_eligible": len(elig_nums),
}
for m in ["avg_days", "pct_late"]:
    h, _ = headline_from_sets(sets_strict, m)
    res["rt5_nil_validity"][f"strict_{m}"] = {
        "k": h["k_exceed"], "n": h["n_events"], "share": h["share"],
        "wilson": [h["wilson_lo"], h["wilson_hi"]], "binom_p": h["binom_p"]}
    print(f"strict-valid [{m}]: {h['k_exceed']}/{h['n_events']} = "
          f"{h['share']:.3f} (Wilson {h['wilson_lo']:.3f}-{h['wilson_hi']:.3f})")
print(f"nil-with-values reports: {n_overlap}; eligible failed with one in "
      f"baseline: {n_nil_in_baseline}/{len(elig_nums)}")

# ======================================================================= RT6
print()
print("=" * 72)
print("RT6  Silence operating characteristics")
print("=" * 72)
leads = []
n_never = 0
for r in sil_C["events"]:
    f = failed[failed["num_norm"] == r["num_norm"]].iloc[0]
    e = f["event_date"]
    fl = [d for d in any_filings[r["num_norm"]] if d < e]
    gap = (e - max(fl)).days if fl else None
    if r["failed_silent"]:
        onset_lead_m = (gap - SILENCE_DAYS) / 30.44 if gap is not None else None
        leads.append(onset_lead_m)
    else:
        n_never += 1
leads = np.array([x for x in leads if x is not None])
prev = int(firms["failed"].sum()) / len(firms)
sens = sil_C["share"]
fpr = sil_C["control_mean"]
ppv = sens * prev / (sens * prev + fpr * (1 - prev))
sil_shift30 = silence_leg(pool_C_df, event_shift_days=30)
res["rt6_operating_characteristics"] = {
    "lead_time_months_silence_onset_to_event": {
        "n_silent": int(len(leads)), "median": float(np.median(leads)),
        "p25": float(np.quantile(leads, .25)), "p10": float(np.quantile(leads, .10)),
        "p75": float(np.quantile(leads, .75)), "min": float(leads.min()),
        "max": float(leads.max())},
    "never_silent_failed": n_never,
    "sensitivity": sens, "false_positive_rate_matched_dates": fpr,
    "in_window_base_rate": prev,
    "implied_ppv": ppv,
    "false_alarms_per_catch": fpr * (1 - prev) / (sens * prev),
    "detection_lag_note": "silence is observable only 365 days after the last "
                          "filing by definition; the 29-day filing lag is the "
                          "register's update lag, not the silence-detection lag",
    "event_date_shift_30d": {k: sil_shift30[k] for k in
                             ["k", "n", "share", "control_mean",
                              "risk_ratio_vs_mean", "simulation_p_one_sided"]},
}
print(f"lead time (silence onset to event) months: median {np.median(leads):.1f} "
      f"(p25 {np.quantile(leads, .25):.1f}, p10 {np.quantile(leads, .10):.1f}); "
      f"never silent: {n_never}")
print(f"sens {sens:.3f}, FPR {fpr:.3f}, base rate {prev:.4f}, "
      f"PPV {ppv:.4f} (~{fpr * (1 - prev) / (sens * prev):.0f} false alarms per catch)")
print(f"30-day shift: {sil_shift30['k']}/{sil_shift30['n']} = "
      f"{sil_shift30['share']:.3f}, RR {sil_shift30['risk_ratio_vs_mean']:.2f}")

# ======================================================================= RT7
print()
print("=" * 72)
print("RT7  Metric-divergence panel statistic")
print("=" * 72)
k_div = 0
ctl_div = []
for s in elig_C:
    fa = s["failed_stats"]["D_avg_days"]
    fl_ = s["failed_stats"]["D_pct_late"]
    if fa * fl_ < 0:
        k_div += 1
    cd = [1 for c in s["controls"].values()
          if c["D_avg_days"] * c["D_pct_late"] < 0]
    ctl_div.append(len(cd) / len(s["controls"]))
p, lo, hi = wilson(k_div, len(elig_C))
res["rt7_metric_divergence"] = {
    "failed_opposite_signed": {"k": k_div, "n": len(elig_C), "share": p,
                               "wilson": [lo, hi]},
    "control_mean_share": float(np.mean(ctl_div)),
}
print(f"opposite-signed metric changes: failed {k_div}/{len(elig_C)} = {p:.3f} "
      f"(Wilson {lo:.3f}-{hi:.3f}) vs control mean {np.mean(ctl_div):.3f}")

# ======================================================================= RT8
print()
print("=" * 72)
print("RT8  Levels versus changes, McNemar on the identical events")
print("=" * 72)
from scipy.stats import binomtest
res["rt8_mcnemar"] = {}
for m in ["avg_days", "pct_late"]:
    disc01 = disc10 = 0
    for s in elig_C:
        lev = (s["failed_stats"][f"final_{m}"] >
               np.median([c[f"final_{m}"] for c in s["controls"].values()]))
        chg = (s["failed_stats"][f"D_{m}"] >
               np.median([c[f"D_{m}"] for c in s["controls"].values()]))
        if lev and not chg:
            disc01 += 1
        elif chg and not lev:
            disc10 += 1
    n_disc = disc01 + disc10
    p_mcn = binomtest(disc01, n_disc, 0.5).pvalue if n_disc else float("nan")
    res["rt8_mcnemar"][m] = {"level_only": disc01, "change_only": disc10,
                             "p_two_sided": float(p_mcn)}
    print(f"[{m}] level-above only {disc01}, change-above only {disc10}, "
          f"McNemar p = {p_mcn:.3f}")

# ======================================================================= RT9
print()
print("=" * 72)
print("RT9  Baseline-matched (same-tercile) drift cut")
print("=" * 72)
res["rt9_baseline_matched"] = {}
for m in ["avg_days", "pct_late"]:
    rows = []
    for s in elig_C:
        bases = np.array([c[f"base_{m}"] for c in s["controls"].values()])
        Ds = np.array([c[f"D_{m}"] for c in s["controls"].values()])
        t1, t2 = np.quantile(bases, [1 / 3, 2 / 3])
        bf = s["failed_stats"][f"base_{m}"]
        if bf <= t1:
            mask = bases <= t1
        elif bf <= t2:
            mask = (bases > t1) & (bases <= t2)
        else:
            mask = bases > t2
        if mask.sum() < MIN_CONTROLS:
            continue
        med = float(np.median(Ds[mask]))
        rows.append(s["failed_stats"][f"D_{m}"] > med)
    k = int(sum(rows))
    n = len(rows)
    p, lo, hi = wilson(k, n)
    res["rt9_baseline_matched"][m] = {"k": k, "n": n, "share": p,
                                      "wilson": [lo, hi]}
    print(f"[{m}] baseline-tercile-matched controls: {k}/{n} = {p:.3f} "
          f"(Wilson {lo:.3f}-{hi:.3f})")

# ====================================================================== RT10
print()
print("=" * 72)
print("RT10  Least favourable defensible silence cut")
print("=" * 72)
candidates = {
    "primary pool C": sil_C,
    "pool D (no dissolved controls)": sil_D,
    "group de-duplicated": sil_dedup,
    "second-stage excluded": sil_nostage2,
    "ge4 lifetime reports": sil_C_ge4,
    "event date -30d": sil_shift30,
}
summary = {}
for name, s in candidates.items():
    summary[name] = {
        "k": s["k"], "n": s["n"], "share": s["share"],
        "control_mean": s["control_mean"],
        "rr_vs_mean": s["risk_ratio_vs_mean"],
        "rr_vs_pooled": s.get("risk_ratio_vs_pooled"),
        "sim_p": s["simulation_p_one_sided"],
    }
    rrp = s.get("risk_ratio_vs_pooled")
    print(f"{name:32s}: {s['k']}/{s['n']} = {s['share']:.3f}; "
          f"RR mean {s['risk_ratio_vs_mean']:.2f}"
          + (f", pooled {rrp:.2f}" if rrp else "")
          + f"; sim p {s['simulation_p_one_sided']}")
least = min(summary, key=lambda k2: (summary[k2]["rr_vs_pooled"]
                                     if summary[k2]["rr_vs_pooled"]
                                     else summary[k2]["rr_vs_mean"]))
res["rt10_silence_cuts"] = summary
res["rt10_least_favourable_silence_cut"] = {"name": least, **summary[least]}
lf_full = {**candidates[least]}
lf_full.pop("events", None)
res["rt10_least_favourable_detail"] = lf_full
print(f"least favourable defensible silence cut: {least}")

jdump(res, OUT / "redteam_fixes.json")
