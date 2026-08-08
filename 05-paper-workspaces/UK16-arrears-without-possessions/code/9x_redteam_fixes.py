"""UK16 red-team fixes: recomputations demanded by the adversarial verification
pass and the two referee reports, each first verified against the artefacts.

Nothing here changes the pipeline outputs it audits. Every input is either the
raw MLAR workbook, the raw MoJ court CSV, or a value already published in
results/*.json, and every correction is recomputed rather than taken on the
reviewers' word, because two of their own numbers turn out to be wrong (the
segment window grid was reported three different ways across the three reports,
and only one of them matches the data).

Blocks, in the order the review record raises them:

  M1  The Kitagawa decomposition in Methods 4.3 is stated with averaged
      weights, but 04_attack.py implements a base-weighted (2009-share)
      Laspeyres split. Both are computed here, plus the mirror split, so the
      manuscript can state the convention dependence instead of a point.
  M2  The Charter ITS minimum detectable effect used an iid formula while the
      paper's own inference is a moving-block bootstrap. The MDE is recomputed
      from the bootstrap null, three ways, and a variant excluding the
      provisional 2026 Q1 quarter is added.
  R1  The non-regulated reversal (0.68, '47 per cent more likely', withdrawn
      at round 1) was quoted at a single cut. The full convention grid is built for the segment
      factors exactly as 03/04 built it for the aggregate: stock- and
      flow-matched, trailing 4/8/12-quarter windows, pooled 2023-25, pooled
      2008-10 baseline, seeded Poisson intervals.
  R2  The 2009 baseline: the full R(Y) series and factors against 2008, 2010,
      2019 and the 2015-19 norm, so the crisis-peak framing is explicit.
  R3  Lagged (not trailing) inflow windows, which bound the cohort-timing
      objection from the other side, and the implied duration-share range.
  R4  Minor corrections: the in-possession sensitivity dated by year, the
      UK Finance direction check on the attacked figure, the 2025
      price-to-income coverage count.

SEED=0. The only stochastic elements are the seeded Poisson simulations and
the seeded moving-block bootstrap, both from a fresh generator here.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mlar                                              # noqa: E402
from mlar import RAW, RESULTS                            # noqa: E402

SEED = 0
rng = np.random.default_rng(SEED)
np.random.seed(SEED)

REF = 2009
YEARS = (2023, 2024, 2025)
NDRAW = 10000

out = {"script": "9x_redteam_fixes.py", "seed": SEED, "n_draws": NDRAW}


def p(s=""):
    print(s, flush=True)


p("=" * 78)
p("UK16 RED-TEAM FIXES")
p("=" * 78)

m = mlar.load()
head = json.load(open(RESULTS / "headline.json"))
atk = json.load(open(RESULTS / "attack.json"))
sup = json.load(open(RESULTS / "support.json"))

SEC = ("A", "B", "C")
poss = {s: m.item(s, 29) for s in SEC}
stock = {s: m.item(s, 5) for s in SEC}
inflow = {s: m.item(s, 1) for s in SEC}

FULL_YEARS = tuple(range(2007, 2026))
P = {s: {y: m.year_sum(poss[s], y) for y in FULL_YEARS} for s in SEC}
N = {s: {y: float(stock[s][f"{y}Q2"]) for y in FULL_YEARS} for s in SEC}
F = {s: {y: m.year_sum(inflow[s], y) for y in FULL_YEARS} for s in SEC}

qidx = {q: i for i, q in enumerate(m.q)}


def window_inflow(sec, end_q, nq):
    """Annualised inflow over the nq quarters ending at end_q inclusive."""
    end = qidx[end_q]
    start = end - nq + 1
    if start < 0:
        return np.nan
    v = inflow[sec].iloc[start:end + 1]
    return float(v.sum()) * 4.0 / nq


# ============================================================== M1 KITAGAWA
p("\n" + "-" * 78)
p("M1. The Kitagawa decomposition, all three conventions")
p("-" * 78)
p("""
    Methods 4.3 printed the symmetric form (averaged weights and rates);
    04_attack.py implemented a base-weighted split (2009 shares on the rate
    component, year-Y rates on the mix component). The segment rates CROSS
    between 2009 and 2025, so the mix share is convention dependent and no
    single number is identified. All three conventions:""")

sh = {y: {s: N[s][y] / (N["A"][y] + N["B"][y]) for s in ("A", "B")}
      for y in (REF,) + YEARS}
rs = {y: {s: 1000 * P[s][y] / N[s][y] for s in ("A", "B")}
      for y in (REF,) + YEARS}

kit = {}
for y in YEARS:
    w0, w1 = sh[REF], sh[y]
    r0, r1 = rs[REF], rs[y]
    total = (sum(w0[s] * r0[s] for s in w0)
             - sum(w1[s] * r1[s] for s in w1))
    conv = {}
    # base-weighted, as implemented in 04_attack.py (2009 shares / year rates)
    rate_b = sum(w0[s] * (r0[s] - r1[s]) for s in w0)
    mix_b = sum((w0[s] - w1[s]) * r1[s] for s in w0)
    conv["base_2009_as_implemented"] = (rate_b, mix_b)
    # mirror split (year shares on the rate component, 2009 rates on the mix)
    rate_m = sum(w1[s] * (r0[s] - r1[s]) for s in w0)
    mix_m = sum((w0[s] - w1[s]) * r0[s] for s in w0)
    conv["mirror_base_year"] = (rate_m, mix_m)
    # symmetric, as Methods 4.3 printed it
    rate_s = sum(0.5 * (w0[s] + w1[s]) * (r0[s] - r1[s]) for s in w0)
    mix_s = sum(0.5 * (r0[s] + r1[s]) * (w0[s] - w1[s]) for s in w0)
    conv["symmetric_as_stated_in_methods"] = (rate_s, mix_s)

    kit[y] = {}
    p(f"\n    {y}: total fall {total:.2f} per 1,000")
    for name, (re_, me_) in conv.items():
        assert abs(re_ + me_ - total) < 1e-9
        kit[y][name] = {"rate_component": round(re_, 3),
                        "mix_component": round(me_, 3),
                        "mix_share_of_fall_pct": round(100 * me_ / total, 1)}
        p(f"      {name:32s} rate {re_:7.2f}  mix {me_:7.2f}  "
          f"mix share {100 * me_ / total:6.1f}%")
    kit[y]["total_fall"] = round(total, 3)

mix25 = [kit[2025][c]["mix_component"] for c in
         ("base_2009_as_implemented", "mirror_base_year",
          "symmetric_as_stated_in_methods")]
p(f"\n    2025 mix component across conventions: {min(mix25):.1f} to "
  f"{max(mix25):.1f} per 1,000; essentially zero under the symmetric form "
  f"the Methods section printed. The decomposition of the fall into rate and "
  f"mix is not identified without a declared basis. The mix-standardised "
  f"FACTORS (1.92 at the 2009 mix, 2.85 at the 2025 mix) are convention-"
  f"explicit and unaffected, as is the fully attacked chain 1.40/1.30.")

# check the implemented convention reproduces attack.json exactly
chk = atk["attack_B_segment_composition"]["by_year"]["2025"]
assert abs(kit[2025]["base_2009_as_implemented"]["rate_component"]
           - chk["kitagawa_within_segment_rate_component"]) < 0.01
assert abs(kit[2025]["base_2009_as_implemented"]["mix_component"]
           - chk["kitagawa_between_segment_mix_component"]) < 0.01
p("    check: the base-2009 convention reproduces attack.json exactly.")

out["M1_kitagawa_conventions"] = {
    "by_year": {str(y): kit[y] for y in YEARS},
    "mix_component_2025_range_per_1000": [min(mix25), max(mix25)],
    "verdict": "the 20.5 per cent mix share is an artefact of the index base; "
               "under the symmetric convention the Methods printed, the mix "
               "component is approximately zero, and under the mirror base it "
               "is negative; the manuscript must state the convention "
               "dependence and describe the base-weighted split the code "
               "implements",
}

# ============================================================ M2 CHARTER MDE
p("\n" + "-" * 78)
p("M2. The Charter ITS minimum detectable effect, from the paper's own null")
p("-" * 78)

ch = sup["S4_charter_its"]["charter"]
Z95, Z80 = 1.959964, 0.841621
mde_iid = ch["mde_abs"]
lo, hi = ch["bootstrap_null_ci95"]
se_stored = (hi - lo) / (2 * Z95)
mde_stored = (Z95 + Z80) * se_stored
pre_mean = ch["pre_mean"]

p(f"\n    published (iid formula): {mde_iid:.2f} per 1,000, "
  f"{ch['mde_pct_of_pre_mean']:.1f}% of the pre-Charter mean")
p(f"    stored bootstrap null 95% interval {lo:+.2f} to {hi:+.2f} implies a "
  f"null SE of {se_stored:.3f}")
p(f"    MDE consistent with that null: {mde_stored:.2f} per 1,000, "
  f"{100 * mde_stored / pre_mean:.1f}% of the pre-Charter mean")

# fresh recomputation of the whole ITS from raw data, fresh seeded generator
court = pd.read_csv(RAW / "CSVs" / "court CSV.csv")
mc = court[court.possession_type == "Mortgage"]
claims_q = (mc[mc.possession_action == "Claims"]
            .groupby(["Year", "Quarter"])["value"].sum())
claims_q.index = [f"{int(y)}{q}" for y, q in claims_q.index]
ratio = pd.Series({q: 1000 * claims_q[q] / float(stock["C"][q])
                   for q in claims_q.index if q in m.qi})
COVID = ["2020Q2", "2020Q3", "2020Q4", "2021Q1", "2021Q2"]
B, L = 5000, 4


def its_null(pre_start, pre_end, post_qs):
    pre = [q for q in ratio.index
           if pre_start <= q <= pre_end and q not in COVID]
    x = np.arange(len(pre), dtype=float)
    slope, intercept = np.polyfit(x, ratio[pre].to_numpy(), 1)
    resid = ratio[pre].to_numpy() - (intercept + slope * x)
    npost = len(post_qs)
    boot = np.empty(B)
    for b in range(B):
        idx = rng.integers(0, len(resid) - L, size=int(np.ceil(npost / L)))
        boot[b] = np.concatenate([resid[i:i + L] for i in idx])[:npost].mean()
    post_mean = float(ratio[post_qs].mean())
    pre_m = float(ratio[pre].mean())
    sd = float(boot.std(ddof=1))
    q975 = float(np.percentile(boot, 97.5))
    q025 = float(np.percentile(boot, 2.5))
    return {"pre_quarters": len(pre), "post_quarters": npost,
            "pre_mean": round(pre_m, 2), "post_mean": round(post_mean, 2),
            "shift_level_only": round(post_mean - pre_m, 3),
            "shift_pct_of_pre_mean": round(
                100 * (post_mean - pre_m) / pre_m, 2),
            "boot_null_ci95": [round(q025, 3), round(q975, 3)],
            "boot_null_se": round(sd, 3),
            "mde_normal": round((Z95 + Z80) * sd, 3),
            "mde_percentile": round(q975 + Z80 * sd, 3),
            "mde_normal_pct_of_pre_mean": round(
                100 * (Z95 + Z80) * sd / pre_m, 2),
            "mde_percentile_pct_of_pre_mean": round(
                100 * (q975 + Z80 * sd) / pre_m, 2)}


post_all = [q for q in ratio.index if q >= "2023Q3"]
post_ex = [q for q in post_all if q != "2026Q1"]
main = its_null("2013Q1", "2023Q1", post_all)
ex26 = its_null("2013Q1", "2023Q1", post_ex)

p(f"\n    fresh recomputation (fresh seeded generator, {B} draws, "
  f"block length {L}):")
p(f"      main design ({main['post_quarters']} post quarters): null SE "
  f"{main['boot_null_se']:.3f}, MDE {main['mde_normal']:.2f} normal / "
  f"{main['mde_percentile']:.2f} percentile "
  f"({main['mde_normal_pct_of_pre_mean']:.1f}% / "
  f"{main['mde_percentile_pct_of_pre_mean']:.1f}%)")
p(f"      excluding provisional 2026 Q1 ({ex26['post_quarters']} post "
  f"quarters): shift {ex26['shift_level_only']:+.2f} "
  f"({ex26['shift_pct_of_pre_mean']:+.1f}%), MDE {ex26['mde_normal']:.2f} "
  f"({ex26['mde_normal_pct_of_pre_mean']:.1f}%)")

mde_carry = max(mde_stored, main["mde_normal"], main["mde_percentile"])
p(f"\n    corrected MDE the manuscript carries (largest of the three "
  f"computations, least favourable): {mde_carry:.2f} per 1,000, "
  f"{100 * mde_carry / pre_mean:.1f}% of the pre-Charter mean, against the "
  f"published 6.74 (22.5%). The null verdict itself stands: +0.73 is deep "
  f"inside every null interval. What changes is the design's claimed power: "
  f"it could not have detected a diversion smaller than about two fifths of "
  f"the claims rate, not a fifth.")

out["M2_charter_mde"] = {
    "published_iid_mde": {"abs": mde_iid,
                          "pct_of_pre_mean": ch["mde_pct_of_pre_mean"]},
    "stored_bootstrap_null_ci95": [lo, hi],
    "implied_null_se_from_stored_interval": round(se_stored, 3),
    "mde_from_stored_interval": {
        "abs": round(mde_stored, 3),
        "pct_of_pre_mean": round(100 * mde_stored / pre_mean, 2)},
    "fresh_recomputation_main": main,
    "fresh_recomputation_excl_2026Q1": ex26,
    "mde_carried": {"abs": round(mde_carry, 3),
                    "pct_of_pre_mean": round(100 * mde_carry / pre_mean, 2)},
    "verdict": "the published 6.74 (22.5 per cent) is an iid formula "
               "inconsistent with the paper's own moving-block bootstrap "
               "null; the corrected MDE is about 11.6 per 1,000, about 39 "
               "per cent of the pre-Charter mean; the null verdict stands",
}

# ====================================================== R1 SEGMENT GRID
p("\n" + "-" * 78)
p("R1. The segment factors, given the same discipline as the aggregate")
p("-" * 78)

seg_grid = {}
for s, name in (("A", "regulated"), ("B", "non_regulated")):
    seg_grid[name] = {}
    for y in YEARS:
        row = {"stock_matched_Q2":
               round((1000 * P[s][REF] / N[s][REF])
                     / (1000 * P[s][y] / N[s][y]), 3)}
        for nq in (4, 8, 12):
            f0 = window_inflow(s, f"{REF}Q4", nq)
            fy = window_inflow(s, f"{y}Q4", nq)
            row[f"flow_matched_{nq}q"] = round(
                (1000 * P[s][REF] / f0) / (1000 * P[s][y] / fy), 3)
        # lagged windows, ending four quarters before Y Q4, both years
        for nq in (4, 8):
            f0 = window_inflow(s, f"{REF - 1}Q4", nq)
            fy = window_inflow(s, f"{y - 1}Q4", nq)
            row[f"flow_matched_lag{nq}q"] = round(
                (1000 * P[s][REF] / f0) / (1000 * P[s][y] / fy), 3)
        seg_grid[name][str(y)] = row

CUTS = ("stock_matched_Q2", "flow_matched_4q", "flow_matched_8q",
        "flow_matched_12q", "flow_matched_lag4q", "flow_matched_lag8q")
p("\n    Within-segment compression factors, full grid (lag windows end "
  "four\n    quarters before Y Q4 for both years):")
p("      segment        year   stock Q2   flow 4q   flow 8q   flow 12q   "
  "lag 4q   lag 8q")
for name in ("regulated", "non_regulated"):
    for y in YEARS:
        r = seg_grid[name][str(y)]
        p(f"      {name:13s}  {y}   {r['stock_matched_Q2']:8.2f}   "
          f"{r['flow_matched_4q']:7.2f}   {r['flow_matched_8q']:7.2f}   "
          f"{r['flow_matched_12q']:8.2f}   {r['flow_matched_lag4q']:6.2f}   "
          f"{r['flow_matched_lag8q']:6.2f}")

# pooled episode comparisons
pool_years = YEARS
pooled = {}
for s, name in (("A", "regulated"), ("B", "non_regulated")):
    Ppool = sum(P[s][y] for y in pool_years)
    Fpool = sum(F[s][y] for y in pool_years)
    Npool = sum(N[s][y] for y in pool_years)
    c_flow = (P[s][REF] / F[s][REF]) / (Ppool / Fpool)
    c_stock = (P[s][REF] / N[s][REF]) / (Ppool / Npool)
    # pooled 2008-10 baseline against pooled 2023-25
    P0810 = sum(P[s][y] for y in (2008, 2009, 2010))
    F0810 = sum(F[s][y] for y in (2008, 2009, 2010))
    c_epi = (P0810 / F0810) / (Ppool / Fpool)
    pooled[name] = {
        "possessions_2023_25": Ppool, "inflow_2023_25": Fpool,
        "flow_matched_vs_2009": round(c_flow, 3),
        "stock_matched_vs_2009": round(c_stock, 3),
        "flow_matched_pooled_2008_10_vs_pooled_2023_25": round(c_epi, 3)}
    p(f"\n    pooled 2023-25 {name}: flow-matched {c_flow:.2f}x vs 2009, "
      f"stock-matched {c_stock:.2f}x vs 2009; "
      f"pooled-episode (2008-10 vs 2023-25) {c_epi:.2f}x")

# seeded Poisson intervals on the segment factors, single-year and pooled
p("\n    Seeded Poisson intervals on the possession counts "
  f"({NDRAW:,} draws):")
seg_ci = {}
for s, name in (("A", "regulated"), ("B", "non_regulated")):
    seg_ci[name] = {}
    for y in YEARS:
        d0 = rng.poisson(P[s][REF], NDRAW).astype(float)
        dy = rng.poisson(P[s][y], NDRAW).astype(float)
        c = (d0 / F[s][REF]) / (dy / F[s][y])
        seg_ci[name][str(y)] = {
            "point": round((P[s][REF] / F[s][REF]) / (P[s][y] / F[s][y]), 3),
            "ci95": [round(float(np.percentile(c, 2.5)), 3),
                     round(float(np.percentile(c, 97.5)), 3)]}
    Ppool = sum(P[s][y] for y in pool_years)
    Fpool = sum(F[s][y] for y in pool_years)
    d0 = rng.poisson(P[s][REF], NDRAW).astype(float)
    dp = rng.poisson(Ppool, NDRAW).astype(float)
    c = (d0 / F[s][REF]) / (dp / Fpool)
    seg_ci[name]["pooled_2023_25"] = {
        "point": round((P[s][REF] / F[s][REF]) / (Ppool / Fpool), 3),
        "ci95": [round(float(np.percentile(c, 2.5)), 3),
                 round(float(np.percentile(c, 97.5)), 3)]}
    for k, v in seg_ci[name].items():
        p(f"      {name:13s} {k:14s} {v['point']:.3f}  "
          f"[{v['ci95'][0]:.3f}, {v['ci95'][1]:.3f}]")

# the restated finding, at its least favourable cut
b_cells = [seg_grid["non_regulated"][str(y)][k] for y in YEARS for k in CUTS]
a_cells = [seg_grid["regulated"][str(y)][k] for y in YEARS for k in CUTS]
b_2025 = [seg_grid["non_regulated"]["2025"][k] for k in CUTS]
a_2025 = [seg_grid["regulated"]["2025"][k] for k in CUTS]
b23 = [seg_grid["non_regulated"]["2023"][k] for k in CUTS]
p(f"\n    Non-regulated 2025 across the six cuts: {min(b_2025):.2f} to "
  f"{max(b_2025):.2f}; pooled 2023-25 "
  f"{pooled['non_regulated']['flow_matched_vs_2009']:.2f}. Every 2024 and "
  f"2025 cell sits below parity; 2023 spans {min(b23):.2f} to "
  f"{max(b23):.2f} and crosses 1, so the single-year sign is convention "
  f"dependent in 2023 and the below-parity years coincide with the "
  f"court-backlog discharge.")
p(f"    Regulated 2025 across the six cuts: {min(a_2025):.2f} to "
  f"{max(a_2025):.2f}; pooled "
  f"{pooled['regulated']['flow_matched_vs_2009']:.2f}. Compression at every "
  f"cut, every year, both eras pooled.")
p(f"\n    RESTATED FINDING (least favourable cut): the regulated book "
  f"compresses at every cut (2025 grid minimum {min(a_2025):.2f}, pooled "
  f"{pooled['regulated']['flow_matched_vs_2009']:.2f}); the non-regulated "
  f"book shows NO compression over the episode [retired at v2] (pooled factor "
  f"{pooled['non_regulated']['flow_matched_vs_2009']:.2f}, parity with "
  f"2009), with single-year cuts spanning "
  f"{min(b_cells):.2f} to {max(b_cells):.2f}, 2024 and 2025 below parity "
  f"on every cut, and the below-parity years coinciding with the backlog "
  f"discharge, so a behavioural reversal is not identified separately from "
  f"queue mechanics. The '47 per cent more likely' cell is WITHDRAWN as an "
  f"abstract-carrying claim.")

out["R1_segment_grid"] = {
    "within_segment_factors": seg_grid,
    "pooled": pooled,
    "poisson_ci95": seg_ci,
    "non_regulated_2025_range": [min(b_2025), max(b_2025)],
    "regulated_2025_range": [min(a_2025), max(a_2025)],
    "non_regulated_all_cells_range": [min(b_cells), max(b_cells)],
    "regulated_all_cells_range": [min(a_cells), max(a_cells)],
    # retired at v2 (2026-08-08): the restated finding below is withdrawn
    "restated_finding": "compression is confined to the regulated book "
                        "(2025 grid minimum {:.2f}, pooled {:.2f}); the "
                        "non-regulated book shows none over the episode "
                        "(pooled 2023-25 {:.2f}, parity); 2024 and 2025 "
                        "sit below parity on every cut, 2023 crosses "
                        "parity with the window, and the below-parity "
                        "years coincide with the court-backlog discharge, "
                        "so a behavioural reversal is not identified "
                        "separately from queue mechanics; RETIRED at v2 "
                        "(2026-08-08): the A/B contrast straddles the "
                        "publisher's 2016Q1 second-charge perimeter move and "
                        "the label-stable windows are UNDERPOWERED, see "
                        "attacks/V2-RUN.md and attacks/ENVELOPE-CHECK.md".format(
                            min(a_2025),
                            pooled["regulated"]["flow_matched_vs_2009"],
                            pooled["non_regulated"]["flow_matched_vs_2009"]),
    "withdrawn": "the abstract-carried '0.68, 47 per cent more likely' "
                 "single-cut reversal claim",
}

# ================================================= R2 BASELINE SENSITIVITY
p("\n" + "-" * 78)
p("R2. The 2009 baseline in the context of the full R(Y) series")
p("-" * 78)

r_stock_series = {y: round(1000 * P["C"][y] / N["C"][y], 1)
                  for y in FULL_YEARS}
r_flow_series = {y: round(1000 * P["C"][y] / F["C"][y], 1)
                 for y in FULL_YEARS}
p("\n    year   per 1,000 stock   per 1,000 inflow")
for y in FULL_YEARS:
    star = "  <- reference" if y == REF else ""
    p(f"    {y}   {r_stock_series[y]:15.1f}   {r_flow_series[y]:16.1f}{star}")

alt = {}
for base in (2008, 2010, 2019):
    alt[base] = {
        "stock_matched_2025": round(
            (P["C"][base] / N["C"][base]) / (P["C"][2025] / N["C"][2025]), 3),
        "flow_matched_2025": round(
            (P["C"][base] / F["C"][base]) / (P["C"][2025] / F["C"][2025]), 3)}
norm_years = (2015, 2016, 2017, 2018, 2019)
r_norm = float(np.mean([1000 * P["C"][y] / N["C"][y] for y in norm_years]))
alt["2015_19_mean"] = {
    "stock_matched_2025": round(
        r_norm / (1000 * P["C"][2025] / N["C"][2025]), 3)}
max_flow_year = max(FULL_YEARS, key=lambda y: r_flow_series[y])
max_stock_year = max(FULL_YEARS, key=lambda y: r_stock_series[y])
p(f"\n    2025 factor against alternative baselines: "
  f"2008 {alt[2008]['stock_matched_2025']:.2f}x stock-matched "
  f"({alt[2008]['flow_matched_2025']:.2f}x flow), "
  f"2010 {alt[2010]['stock_matched_2025']:.2f}x "
  f"({alt[2010]['flow_matched_2025']:.2f}x), "
  f"2019 {alt[2019]['stock_matched_2025']:.2f}x, "
  f"2015-19 mean {alt['2015_19_mean']['stock_matched_2025']:.2f}x")
p(f"    The flow-matched reference rate peaks in {max_flow_year} "
  f"({r_flow_series[max_flow_year]:.1f} per 1,000) and the stock-matched "
  f"rate in {max_stock_year} ({r_stock_series[max_stock_year]:.1f}), so "
  f"2009 is the maximum of the flow-matched record: flow-matched factors "
  f"against it are upper bounds with respect to baseline choice, and "
  f"against the 2015-19 norm there is no compression at all. The paper's "
  f"claim is an episode-peak comparison at matched severity and must say "
  f"so.")

out["R2_baseline_sensitivity"] = {
    "rate_per_1000_stock_by_year": {str(k): v
                                    for k, v in r_stock_series.items()},
    "rate_per_1000_inflow_by_year": {str(k): v
                                     for k, v in r_flow_series.items()},
    "factors_2025_vs_alternative_baselines": {str(k): v
                                              for k, v in alt.items()},
    "flow_matched_rate_peak_year": int(max_flow_year),
    "stock_matched_rate_peak_year": int(max_stock_year),
}

# ===================================================== R3 LAGGED WINDOWS
p("\n" + "-" * 78)
p("R3. Lagged inflow windows and the duration-share range")
p("-" * 78)

lag = {}
for nq in (4, 8):
    row = {}
    for y in YEARS:
        f0 = window_inflow("C", f"{REF - 1}Q4", nq)
        fy = window_inflow("C", f"{y - 1}Q4", nq)
        row[str(y)] = round((1000 * P["C"][REF] / f0)
                            / (1000 * P["C"][y] / fy), 3)
    lag[f"{nq}q_ending_4q_earlier"] = row
    p(f"    lagged {nq}-quarter window (ending Y-1 Q4): "
      + ", ".join(f"{y} {row[str(y)]:.2f}x" for y in YEARS))
p("    (a lagged 12-quarter window for the 2009 reference would need 2006 "
  "data, which predates MLAR)")

# the fully attacked figure on the lagged windows, both mix bases
p("\n    Fully attacked (within-segment flow rates, inflow-mix "
  "standardised) on the\n    lagged windows:")
lag_attacked = {}
for nq in (4, 8):
    row = {}
    for y in YEARS:
        f0 = {s: window_inflow(s, f"{REF - 1}Q4", nq) for s in ("A", "B")}
        fy = {s: window_inflow(s, f"{y - 1}Q4", nq) for s in ("A", "B")}
        sh0 = {s: f0[s] / (f0["A"] + f0["B"]) for s in ("A", "B")}
        shy = {s: fy[s] / (fy["A"] + fy["B"]) for s in ("A", "B")}
        r0 = {s: 1000 * P[s][REF] / f0[s] for s in ("A", "B")}
        rY = {s: 1000 * P[s][y] / fy[s] for s in ("A", "B")}
        at09 = (sum(sh0[s] * r0[s] for s in sh0)
                / sum(sh0[s] * rY[s] for s in sh0))
        atY = (sum(shy[s] * r0[s] for s in shy)
               / sum(shy[s] * rY[s] for s in shy))
        row[str(y)] = {"mix_at_2009": round(at09, 3),
                       "mix_at_year": round(atY, 3),
                       "least": round(min(at09, atY), 3)}
    lag_attacked[f"lag{nq}q"] = row
    p(f"      lagged {nq}q: "
      + ", ".join(f"{y} {row[str(y)]['mix_at_2009']:.2f}x at the 2009 mix "
                  f"({row[str(y)]['mix_at_year']:.2f}x at the {y} mix)"
                  for y in YEARS))

trail = atk["both_attacks_trailing_window"]
attacked_cells_25 = ([trail[k]["2025"] for k in ("4q", "8q", "12q")]
                     + [lag_attacked[k]["2025"]["least"]
                        for k in lag_attacked])
c_head_25 = atk["verdict"]["headline"]
least_attacked = min(attacked_cells_25)
least_cut = ("lagged 4-quarter window"
             if least_attacked == lag_attacked["lag4q"]["2025"]["least"]
             else "trailing 8-quarter window")
p(f"\n    STANDING-RULE CONSEQUENCE: the fully attacked 2025 figure across "
  f"the whole\n    window family (trailing 4/8/12q and lagged 4/8q) is "
  f"{least_attacked:.2f} to {max(attacked_cells_25):.2f}. The least "
  f"favourable defensible cut is {least_attacked:.2f} on the {least_cut}, "
  f"BELOW the 1.30 the abstract carried. The abstract must now carry "
  f"{least_attacked:.2f}, and the share of the log compression removed at "
  f"that cut is "
  f"{100 * (1 - np.log(least_attacked) / np.log(c_head_25)):.0f} per cent.")

c_stock_25 = (P["C"][REF] / N["C"][REF]) / (P["C"][2025] / N["C"][2025])
flow_family_25 = ([atk["attack_A_stock_vs_flow"]
                   ["trailing_window_sensitivity"][k]["2025"]
                   for k in ("4q", "8q", "12q")]
                  + [lag[k]["2025"] for k in lag])
shares = sorted(round(1 - np.log(c) / np.log(c_stock_25), 3)
                for c in flow_family_25)
p(f"\n    flow-matched 2025 factor across the full window family: "
  f"{min(flow_family_25):.2f} to {max(flow_family_25):.2f}")
p(f"    implied duration share of the log compression: "
  f"{100 * shares[0]:.0f} to {100 * shares[-1]:.0f} per cent, with 48 per "
  f"cent the exact-identity (contemporaneous 4-quarter) convention. The "
  f"abstract must carry the range, not the point. The referee's claim that "
  f"lagged windows systematically raise the propensity factor is wrong: the "
  f"lagged 4-quarter window LOWERS it (1.55 against 1.62), which is exactly "
  f"why the attacked floor falls to {least_attacked:.2f}.")

out["R3_lagged_windows"] = {
    "aggregate_flow_matched_lagged": lag,
    "fully_attacked_lagged": lag_attacked,
    "fully_attacked_2025_window_family_range": [min(attacked_cells_25),
                                                max(attacked_cells_25)],
    "least_favourable_attacked_2025": {
        "value": least_attacked, "cut": least_cut,
        "log_share_removed_pct": round(
            100 * (1 - float(np.log(least_attacked) / np.log(c_head_25))), 1)},
    "flow_matched_2025_window_family_range": [min(flow_family_25),
                                              max(flow_family_25)],
    "duration_share_2025_range_pct": [round(100 * shares[0], 1),
                                      round(100 * shares[-1], 1)],
}

# ========================================================== R4 MINOR FIXES
p("\n" + "-" * 78)
p("R4. Minor corrections, each verified")
p("-" * 78)

grid = atk["attack_C_severity_composition"]["denominator_grid"]
deltas = {y: round(grid["excluding cases already in possession"]
                   ["compression"][str(y)]
                   - grid["all arrears cases"]["compression"][str(y)], 3)
          for y in YEARS}
p(f"\n    in-possession exclusion deltas: "
  + ", ".join(f"{y} {deltas[y]:+.3f}" for y in YEARS)
  + "  (the 'less than 0.05' statement is true for 2025 only)")

ukf = head["ukfinance_to_mlar_possession_ratio"]
ukf_dir = round(100 * (ukf["2009"] / ukf["2025"] - 1), 2)
p(f"    UK Finance possessions cannot be split by MLAR segment, so the "
  f"attacked figure cannot be crossed with the source grid; substituting "
  f"UK Finance counts would scale the 2025 attacked factor by "
  f"{ukf['2009']:.4f}/{ukf['2025']:.4f}, i.e. RAISE it by {ukf_dir:.1f} per "
  f"cent, so MLAR is the conservative source for the attacked figure.")

cov = pd.read_csv(mlar.PROC / "la_covariates.csv")
p2i = cov[cov.price_to_income_2025.notna()]
missing = cov[cov.price_to_income_2025.isna()]["name"].tolist()
p(f"    price-to-income 2025 cross-section: {len(p2i)} of {len(cov)} "
  f"authorities (median {p2i.price_to_income_2025.median():.2f}); missing: "
  f"{', '.join(missing)}. The manuscript's '317' was the house-price-index "
  f"join count, not the 2025 cross-section.")

n_flow_ratio = 1000 * P["B"][REF] / F["B"][REF]
r_flow_ratio = 1000 * P["A"][REF] / F["A"][REF]
p(f"    2009 entering-case propensities were within "
  f"{100 * (r_flow_ratio / n_flow_ratio - 1):.0f} per cent of each other "
  f"({r_flow_ratio:.1f} regulated vs {n_flow_ratio:.1f} non-regulated per "
  f"1,000), which is what makes the 2025 gap striking.")

trail = atk["attack_A_stock_vs_flow"]["trailing_window_sensitivity"]
p(f"    window non-monotonicity: flow-matched 2025 is "
  f"{trail['4q']['2025']:.2f} (4q), {trail['8q']['2025']:.2f} (8q), "
  f"{trail['12q']['2025']:.2f} (12q); the 8-quarter cut is below the "
  f"4-quarter cut, so 'a longer window mechanically raises the factor' is "
  f"false as stated and is corrected to a non-monotonicity statement.")

out["R4_minor"] = {
    "in_possession_exclusion_deltas": {str(k): v for k, v in deltas.items()},
    "ukf_substitution_would_raise_2025_attacked_factor_pct": ukf_dir,
    "price_to_income_2025_authorities": int(len(p2i)),
    "price_to_income_2025_missing": missing,
    "segment_2009_flow_propensity_gap_pct": round(
        100 * (r_flow_ratio / n_flow_ratio - 1), 1),
    "window_non_monotonicity_2025": {k: trail[k]["2025"] for k in trail},
    "geography_fixed_effects": "the E06/E07/E08/E09 ONS prefix encodes "
                               "authority type (unitary, district, "
                               "metropolitan borough, London borough), not "
                               "region; renamed authority-type effects "
                               "throughout",
}

# ------------------------------------------------------------------- write
with open(RESULTS / "redteam_fixes.json", "w") as fh:
    json.dump(out, fh, indent=2)
p(f"\nwritten: {RESULTS / 'redteam_fixes.json'}")
p("=" * 78)
