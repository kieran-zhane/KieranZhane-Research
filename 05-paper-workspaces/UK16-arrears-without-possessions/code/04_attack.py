"""UK16 G2 step 2: attack the named statistic.

The statistic is fixed in 03_headline.py and is not touched here. Two confounds
are attacked. The Stage-0 gate named severity and scope as robustness axes;
stock-flow matching and segment composition were specified at the design of
this step, after the statistic was fixed and before these decompositions were
computed, and the record should not call them gate-named. Both are
decompositions of the headline itself, so neither can be accused of answering
a different question, and both are exact: the identities below hold to
floating point on the published data.

ATTACK A. Stock versus flow matching.

  The headline divides a FLOW of possessions during a year by a STOCK of
  arrears cases at a point in that year. If an arrears case now survives longer
  before it resolves, the stock swells relative to the number of borrowers
  entering arrears, and possessions per arrears case falls for reasons that
  have nothing to do with how likely an entering borrower is to lose the house.
  The exact identity is

      possessions / stock = (possessions / inflow) x (inflow / stock)
                          = flow-matched rate / mean arrears duration

  with duration measured in quarters as stock divided by quarterly inflow. So

      C_stock(Y) = C_flow(Y) x  D(Y) / D(2009)

  and the compression factor splits, multiplicatively and without residual,
  into a change in the propensity of an entering arrears case to end in
  possession and a change in how long arrears cases persist. Both are
  forbearance outcomes. They are not the same claim, and the paper's
  loss-given-default argument needs the first, not the second.

  Timing sensitivity: possessions in year Y come from cohorts that entered
  arrears over the preceding years, not only during Y. The inflow denominator
  is therefore recomputed over trailing windows of 4, 8 and 12 quarters. The
  effect of window length is NOT monotone (for 2025 the 8-quarter factor sits
  below the 4-quarter one), so the sensitivity is run and reported in full
  rather than stopping at any single window; lagged windows are added in
  9x_redteam_fixes.py.

ATTACK B. Regulated versus non-regulated composition.

  MLAR splits the same book into section A regulated and section B
  non-regulated lending. The arrears book has shifted heavily towards the
  regulated segment since 2009. If the two segments have different possession
  propensities, part of the aggregate compression is that mix shift rather than
  a change in behaviour anywhere. Attacked by a decomposition of the change in
  the aggregate rate into a within-segment rate component and a between-segment
  mix component, computed here as a base-weighted (Laspeyres) split: 2009
  shares on the rate component, year-Y rates on the mix component. Because the
  segment rates cross between 2009 and 2025 the mix share is convention
  dependent; the symmetric and mirror conventions are computed in
  9x_redteam_fixes.py and the manuscript reports the range, not a point. The
  compression factor is also re-computed with the segment mix held fixed at
  2009 and at year Y, which is convention-explicit and unaffected.

  The A/B boundary is itself checked for a definitional break, because if MLAR
  moved loans between sections the decomposition would be measuring a
  reclassification.

BOTH TOGETHER give the fully attacked figure: flow-matched and mix-standardised.

Uncertainty on the attacked figures is a seeded Poisson simulation over the
possession counts, 10,000 draws, SEED=0.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mlar                                              # noqa: E402
from mlar import RESULTS                                 # noqa: E402

SEED = 0
rng = np.random.default_rng(SEED)
np.random.seed(SEED)

REF = 2009
YEARS = (2023, 2024, 2025)
NDRAW = 10000

out = {"script": "04_attack.py", "seed": SEED, "n_draws": NDRAW}


def p(s=""):
    print(s, flush=True)


p("=" * 78)
p("UK16 G2.2  THE ATTACK")
p("=" * 78)

m = mlar.load()
head = json.load(open(RESULTS / "headline.json"))
C_HEAD = {int(k): v for k, v in head["named_statistic"]["compression"].items()}
p(f"\nheadline under attack (from 03_headline.py): "
  + ", ".join(f"{y} {C_HEAD[y]:.2f}x" for y in YEARS))

SEC = {"A": "regulated", "B": "non-regulated", "C": "all"}
poss = {s: m.item(s, 29) for s in SEC}
stock = {s: m.item(s, 5) for s in SEC}
inflow = {s: m.item(s, 1) for s in SEC}
book = {s: m.item(s, 35) for s in SEC}

P = {s: {y: m.year_sum(poss[s], y) for y in (REF,) + YEARS} for s in SEC}
N = {s: {y: float(stock[s][f"{y}Q2"]) for y in (REF,) + YEARS} for s in SEC}
F = {s: {y: m.year_sum(inflow[s], y) for y in (REF,) + YEARS} for s in SEC}

# ============================================================ ATTACK A
p("\n" + "-" * 78)
p("ATTACK A. Stock versus flow matching")
p("-" * 78)

r_stock = {y: 1000 * P["C"][y] / N["C"][y] for y in (REF,) + YEARS}
r_flow = {y: 1000 * P["C"][y] / F["C"][y] for y in (REF,) + YEARS}
# Duration is defined on the SAME stock convention the headline uses (end
# Q2), so that the decomposition is an exact identity rather than an
# approximation. The four-quarter-average version is reported beside it.
dur = {y: N["C"][y] / (F["C"][y] / 4) for y in (REF,) + YEARS}
dur_mean4 = {y: m.year_mean(stock["C"], y) / (F["C"][y] / 4)
             for y in (REF,) + YEARS}

p(f"\n    year   possessions   arrears stock   arrears inflow   "
  f"per 1,000 stock   per 1,000 inflow   duration (qtrs)")
for y in (REF,) + YEARS:
    p(f"    {y}   {P['C'][y]:11,.0f}   {N['C'][y]:13,.0f}   "
      f"{F['C'][y]:14,.0f}   {r_stock[y]:15.1f}   {r_flow[y]:16.1f}   "
      f"{dur[y]:15.2f}")

attackA = {}
for y in YEARS:
    c_stock = r_stock[REF] / r_stock[y]
    c_flow = r_flow[REF] / r_flow[y]
    dratio = dur[y] / dur[REF]
    # exact identity: C_stock = C_flow x D(Y) / D(2009) on the Q2 convention
    ident = c_flow * dratio
    attackA[y] = {
        "compression_stock_matched": round(c_stock, 3),
        "compression_flow_matched": round(c_flow, 3),
        "duration_quarters_2009": round(dur[REF], 3),
        "duration_quarters_year": round(dur[y], 3),
        "duration_ratio": round(dratio, 3),
        "duration_quarters_2009_mean4Q": round(dur_mean4[REF], 3),
        "duration_quarters_year_mean4Q": round(dur_mean4[y], 3),
        "duration_ratio_mean4Q": round(dur_mean4[y] / dur_mean4[REF], 3),
        "share_of_log_compression_that_is_duration": round(
            float(np.log(dratio) / np.log(c_stock)), 4),
        "identity_check_ratio": round(float(ident / c_stock), 9),
    }
    p(f"\n    {y}: stock-matched {c_stock:.2f}x  ->  flow-matched "
      f"{c_flow:.2f}x")
    p(f"        mean arrears duration {dur[REF]:.2f} quarters in 2009 against "
      f"{dur[y]:.2f} in {y}, a factor of {dratio:.2f}")
    p(f"        identity check, C_flow x duration ratio over C_stock: "
      f"{ident / c_stock:.9f}")
    p(f"        {100 * np.log(dratio) / np.log(c_stock):.0f} per cent of the "
      f"log compression factor is duration, not possession propensity")

# timing sensitivity: trailing inflow windows
p("\n    Timing sensitivity: the inflow denominator over trailing windows")
qs = m.q
qidx = {q: i for i, q in enumerate(qs)}


def trailing_inflow(sec, y, nq):
    end = qidx[f"{y}Q4"]
    start = end - nq + 1
    if start < 0:
        return np.nan
    v = inflow[sec].iloc[start:end + 1]
    return float(v.sum()) * 4.0 / nq          # annualised


lagged = {}
for nq in (4, 8, 12):
    row = {}
    for y in (REF,) + YEARS:
        f = trailing_inflow("C", y, nq)
        row[y] = 1000 * P["C"][y] / f if np.isfinite(f) else np.nan
    lagged[nq] = {str(y): round(row[REF] / row[y], 3) for y in YEARS}
    p(f"      trailing {nq:2d} quarters: "
      + ", ".join(f"{y} {row[REF] / row[y]:.2f}x" for y in YEARS))
p("      the window effect is not monotone: for 2025 the 8-quarter factor "
  "(1.58) sits below the 4-quarter one (1.62) and the 12-quarter one (1.75) "
  "above it, so the full family is reported and the least favourable cut is "
  "taken from the whole of it.")

out["attack_A_stock_vs_flow"] = {
    "counts": {"possessions": {str(y): P["C"][y] for y in (REF,) + YEARS},
               "arrears_stock_Q2": {str(y): N["C"][y] for y in (REF,) + YEARS},
               "arrears_inflow_year": {str(y): F["C"][y]
                                       for y in (REF,) + YEARS}},
    "rate_per_1000_stock": {str(y): round(r_stock[y], 2)
                            for y in (REF,) + YEARS},
    "rate_per_1000_inflow": {str(y): round(r_flow[y], 2)
                             for y in (REF,) + YEARS},
    "mean_arrears_duration_quarters_Q2_convention":
        {str(y): round(dur[y], 3) for y in (REF,) + YEARS},
    "mean_arrears_duration_quarters_mean4Q_convention":
        {str(y): round(dur_mean4[y], 3) for y in (REF,) + YEARS},
    "by_year": {str(y): attackA[y] for y in YEARS},
    "trailing_window_sensitivity": {f"{k}q": v for k, v in lagged.items()},
}

# ============================================================ ATTACK B
p("\n" + "-" * 78)
p("ATTACK B. Regulated versus non-regulated composition")
p("-" * 78)

p("\n    First, is the A/B boundary stable? A definitional move of loans "
  "between\n    sections would make the decomposition measure a "
  "reclassification.")
regshare_book = (book["A"] / book["C"])
jumps = regshare_book.diff().abs().sort_values(ascending=False)
top = [(q, round(float(jumps[q]), 4)) for q in jumps.index[:5]]
p(f"      largest quarterly moves in the regulated share of the loan book: "
  f"{top}")
p(f"      all of them fall in {min(int(q[:4]) for q, _ in top)}-"
  f"{max(int(q[:4]) for q, _ in top)}, the period of rapid book growth, not "
  f"at the 2014 mortgage market review or the 2016 mortgage credit directive; "
  f"no definitional break is visible on that series [superseded at v2: "
  f"the arrears-case share, the series the claim uses, steps 25.55x its "
  f"noise floor at 2016Q1; attacks/V2-RUN.md].")
mmr = float(abs(regshare_book["2014Q2"] - regshare_book["2014Q1"]))
mcd = float(abs(regshare_book["2016Q2"] - regshare_book["2016Q1"]))
p(f"      moves at the two regulatory dates: 2014 Q1 to Q2 {mmr:.4f}, "
  f"2016 Q1 to Q2 {mcd:.4f}, against a series standard deviation of "
  f"{float(regshare_book.diff().std()):.4f}")

p(f"\n      the non-regulated book is nonetheless shrinking and ageing: "
  f"{book['B'][m.q[0]]:,.0f} loan accounts at {m.q[0]} against "
  f"{book['B'][m.q[-1]]:,.0f} at {m.q[-1]}, "
  f"{100 * (1 - book['B'][m.q[-1]] / book['B'][m.q[0]]):.0f} per cent "
  f"smaller, against {book['A'][m.q[0]]:,.0f} and "
  f"{book['A'][m.q[-1]]:,.0f} for the regulated book")

s_stock = {y: {s: N[s][y] / (N["A"][y] + N["B"][y]) for s in ("A", "B")}
           for y in (REF,) + YEARS}
s_flow = {y: {s: F[s][y] / (F["A"][y] + F["B"][y]) for s in ("A", "B")}
          for y in (REF,) + YEARS}
rs = {y: {s: 1000 * P[s][y] / N[s][y] for s in ("A", "B")}
      for y in (REF,) + YEARS}
rf = {y: {s: 1000 * P[s][y] / F[s][y] for s in ("A", "B")}
      for y in (REF,) + YEARS}

p("\n    Segment rates, possessions per 1,000 arrears cases (Q2 stock):")
p("      year   regulated   non-regulated   regulated share of arrears cases")
for y in (REF,) + YEARS:
    p(f"      {y}   {rs[y]['A']:9.1f}   {rs[y]['B']:13.1f}   "
      f"{s_stock[y]['A']:32.3f}")
p("\n    Segment rates, possessions per 1,000 NEW arrears cases (flow):")
p("      year   regulated   non-regulated   regulated share of inflow")
for y in (REF,) + YEARS:
    p(f"      {y}   {rf[y]['A']:9.1f}   {rf[y]['B']:13.1f}   "
      f"{s_flow[y]['A']:25.3f}")

p("\n    Within-segment compression factors:")
for y in YEARS:
    p(f"      {y}: stock-matched regulated "
      f"{rs[REF]['A'] / rs[y]['A']:.2f}x, non-regulated "
      f"{rs[REF]['B'] / rs[y]['B']:.2f}x   |   flow-matched regulated "
      f"{rf[REF]['A'] / rf[y]['A']:.2f}x, non-regulated "
      f"{rf[REF]['B'] / rf[y]['B']:.2f}x")


def kitagawa(sh0, r0, sh1, r1):
    """Change in an aggregate rate split into rate and mix components."""
    total = sum(sh0[s] * r0[s] for s in sh0) - sum(sh1[s] * r1[s] for s in sh1)
    rate_eff = sum(sh0[s] * (r0[s] - r1[s]) for s in sh0)
    mix_eff = sum((sh0[s] - sh1[s]) * r1[s] for s in sh0)
    return total, rate_eff, mix_eff


attackB = {}
for y in YEARS:
    tot, rate_eff, mix_eff = kitagawa(s_stock[REF], rs[REF], s_stock[y], rs[y])
    # mix-standardised compression: hold shares at 2009, and at year Y
    agg09 = sum(s_stock[REF][s] * rs[REF][s] for s in ("A", "B"))
    aggY_at09 = sum(s_stock[REF][s] * rs[y][s] for s in ("A", "B"))
    agg09_atY = sum(s_stock[y][s] * rs[REF][s] for s in ("A", "B"))
    aggY = sum(s_stock[y][s] * rs[y][s] for s in ("A", "B"))
    c_at09 = agg09 / aggY_at09
    c_atY = agg09_atY / aggY
    attackB[y] = {
        "aggregate_rate_2009": round(agg09, 2),
        "aggregate_rate_year": round(aggY, 2),
        "kitagawa_total_fall": round(tot, 3),
        "kitagawa_within_segment_rate_component": round(rate_eff, 3),
        "kitagawa_between_segment_mix_component": round(mix_eff, 3),
        "mix_share_of_fall_pct": round(100 * mix_eff / tot, 1),
        "compression_stock_matched": round(agg09 / aggY, 3),
        "compression_mix_held_at_2009": round(c_at09, 3),
        "compression_mix_held_at_year": round(c_atY, 3),
        "within_segment_compression_regulated":
            round(rs[REF]["A"] / rs[y]["A"], 3),
        "within_segment_compression_non_regulated":
            round(rs[REF]["B"] / rs[y]["B"], 3),
    }
    p(f"\n    {y} Kitagawa on the stock-matched rate: total fall "
      f"{tot:.1f} per 1,000")
    p(f"        within-segment rate component {rate_eff:.1f} "
      f"({100 * rate_eff / tot:.0f}%), between-segment mix component "
      f"{mix_eff:.1f} ({100 * mix_eff / tot:.0f}%)")
    p(f"        mix-standardised compression: {c_at09:.2f}x holding the 2009 "
      f"mix, {c_atY:.2f}x holding the {y} mix (headline {C_HEAD[y]:.2f}x)")

# ============================================================ ATTACK C
p("\n" + "-" * 78)
p("ATTACK C. Severity composition. Run because the gate named it; it fails")
p("-" * 78)
p("\n    If today's arrears book were simply shallower, fewer possessions per "
  "arrears\n    case would follow with no change in behaviour. MLAR publishes "
  "the case count\n    in each severity band, so the denominator can be cut "
  "at successively deeper\n    thresholds and the compression factor "
  "recomputed.")

n35 = {s: m.item(s, 35) for s in SEC}
DEN_SEV = {
    "all arrears cases": lambda y: float(stock["C"][f"{y}Q2"]),
    "excluding the 1.5-2.5 band":
        lambda y: float((m.item("C", 28) / 100 * n35["C"])[f"{y}Q2"]),
    "2.5 per cent or more":
        lambda y: float((sum(m.item("C", i) for i in (22, 23, 24, 25))
                         / 100 * n35["C"])[f"{y}Q2"]),
    "5 per cent or more":
        lambda y: float((sum(m.item("C", i) for i in (23, 24, 25))
                         / 100 * n35["C"])[f"{y}Q2"]),
    "10 per cent or more":
        lambda y: float((m.item("C", 25) / 100 * n35["C"])[f"{y}Q2"]),
    "excluding cases already in possession":
        lambda y: float(stock["C"][f"{y}Q2"])
        - float(m.item("C", 31)[f"{y}Q2"]),
}
sev_grid = {}
p("\n      denominator                              2009    2023    2024    "
  "2025   |  compression 2023 / 2024 / 2025")
for name, fn in DEN_SEV.items():
    r = {y: 1000 * P["C"][y] / fn(y) for y in (REF,) + YEARS}
    sev_grid[name] = {"rate_per_1000": {str(y): round(r[y], 1)
                                        for y in (REF,) + YEARS},
                      "compression": {str(y): round(r[REF] / r[y], 3)
                                      for y in YEARS}}
    p(f"      {name:38s} {r[REF]:7.1f} {r[2023]:7.1f} {r[2024]:7.1f} "
      f"{r[2025]:6.1f}   |  "
      + " / ".join(f"{r[REF] / r[y]:.2f}x" for y in YEARS))

mix = {y: {mlar.BANDS[i]: float((m.item("C", i) / 100 * n35["C"])[f"{y}Q2"])
           / float(stock["C"][f"{y}Q2"]) for i in range(21, 27)}
       for y in (REF,) + YEARS}
p("\n      severity mix of the arrears book, share of cases in each band at "
  "Q2:")
p("      year   " + "  ".join(f"{b:>13s}" for b in mlar.BANDS.values()))
for y in (REF,) + YEARS:
    p(f"      {y}   "
      + "  ".join(f"{mix[y][b]:13.3f}" for b in mlar.BANDS.values()))
p(f"\n      The 10-per-cent-or-more band holds {mix[REF]['10+']:.1%} of "
  f"arrears cases in 2009 and {mix[2025]['10+']:.1%} in 2025. Today's arrears "
  f"book is DEEPER,\n      not shallower, so conditioning on severity raises "
  f"the compression factor\n      instead of removing it: "
  f"{sev_grid['10 per cent or more']['compression']['2025']:.2f}x on the "
  f"10-per-cent-or-more denominator against "
  f"{C_HEAD[2025]:.2f}x on the headline.\n      This attack does not "
  f"overturn the statistic. It is reported because it was\n      "
  f"pre-registered at the gate and because a referee will run it.")
p(f"      Caveat that keeps it honest: the severity mix is itself an outcome "
  f"of the\n      wedge. A case that would have been repossessed stays in "
  f"the book and\n      accumulates arrears, so the deeper mix is partly the "
  f"phenomenon and not an\n      independent confound. That is why attack C "
  f"is not counted as evidence FOR\n      the headline either.")
out["attack_C_severity_composition"] = {
    "denominator_grid": sev_grid,
    "severity_mix_of_arrears_cases_Q2": {
        str(y): {k: round(v, 4) for k, v in mix[y].items()}
        for y in (REF,) + YEARS},
    "outcome": "fails to overturn; conditioning on deeper arrears raises the "
               "compression factor because the 2023-25 arrears book is more "
               "severe than 2009, not less",
    "caveat": "the severity mix is endogenous to the wedge being measured",
}

# ======================================================== BOTH TOGETHER
p("\n" + "-" * 78)
p("BOTH ATTACKS TOGETHER: flow-matched and mix-standardised")
p("-" * 78)

combined, combined_raw = {}, {}
for y in YEARS:
    agg09 = sum(s_flow[REF][s] * rf[REF][s] for s in ("A", "B"))
    aggY = sum(s_flow[y][s] * rf[y][s] for s in ("A", "B"))
    c_at09 = agg09 / sum(s_flow[REF][s] * rf[y][s] for s in ("A", "B"))
    c_atY = sum(s_flow[y][s] * rf[REF][s] for s in ("A", "B")) / aggY
    combined_raw[y] = {"at09": c_at09, "atY": c_atY,
                       "least": min(c_at09, c_atY)}
    combined[y] = {"compression_flow_matched_mix_at_2009": round(c_at09, 3),
                   "compression_flow_matched_mix_at_year": round(c_atY, 3),
                   "compression_flow_matched_unstandardised":
                       round(agg09 / aggY, 3),
                   "least_favourable": round(min(c_at09, c_atY), 3)}
    p(f"    {y}: {c_at09:.2f}x holding the 2009 inflow mix, {c_atY:.2f}x "
      f"holding the {y} inflow mix   (headline {C_HEAD[y]:.2f}x)")

p("\n    The same, with the inflow denominator taken over trailing windows so "
  "that\n    the cohort-timing objection to attack A is answered inside the "
  "combined figure:")
combined_lag = {}
for nq in (4, 8, 12):
    row = {}
    for y in YEARS:
        fl = {s: {yy: trailing_inflow(s, yy, nq) for yy in (REF, y)}
              for s in ("A", "B")}
        sh09 = {s: fl[s][REF] / (fl["A"][REF] + fl["B"][REF])
                for s in ("A", "B")}
        r09 = {s: 1000 * P[s][REF] / fl[s][REF] for s in ("A", "B")}
        rY = {s: 1000 * P[s][y] / fl[s][y] for s in ("A", "B")}
        row[y] = (sum(sh09[s] * r09[s] for s in ("A", "B"))
                  / sum(sh09[s] * rY[s] for s in ("A", "B")))
    combined_lag[nq] = {str(y): round(float(row[y]), 3) for y in YEARS}
    p(f"      trailing {nq:2d} quarters, 2009 mix: "
      + ", ".join(f"{y} {row[y]:.2f}x" for y in YEARS))
lag_vals_2025 = [combined_lag[nq]["2025"] for nq in (4, 8, 12)]
p(f"      the 2025 fully attacked factor lies between "
  f"{min(lag_vals_2025):.2f}x and {max(lag_vals_2025):.2f}x across the three "
  f"windows")

# ------------------------------------------------- uncertainty by simulation
p("\n    Poisson simulation on the possession counts, "
  f"{NDRAW:,} draws, SEED=0")
sim = {}
for y in YEARS:
    draws = {}
    for s in ("A", "B"):
        draws[(s, REF)] = rng.poisson(P[s][REF], NDRAW).astype(float)
        draws[(s, y)] = rng.poisson(P[s][y], NDRAW).astype(float)
    rf09 = {s: 1000 * draws[(s, REF)] / F[s][REF] for s in ("A", "B")}
    rfY = {s: 1000 * draws[(s, y)] / F[s][y] for s in ("A", "B")}
    num = sum(s_flow[REF][s] * rf09[s] for s in ("A", "B"))
    den = sum(s_flow[REF][s] * rfY[s] for s in ("A", "B"))
    c = num / den
    sim[y] = {"median": round(float(np.median(c)), 3),
              "ci95": [round(float(np.percentile(c, 2.5)), 3),
                       round(float(np.percentile(c, 97.5)), 3)],
              "pr_below_1": round(float((c < 1).mean()), 4),
              "pr_below_2": round(float((c < 2).mean()), 4)}
    p(f"      {y}: fully attacked {combined[y]['compression_flow_matched_mix_at_2009']:.2f}x, "
      f"simulated 95% interval {sim[y]['ci95'][0]:.2f} to "
      f"{sim[y]['ci95'][1]:.2f}, P(factor < 2) = {sim[y]['pr_below_2']:.3f}")

# ---------------------------------------------------------------- verdict
p("\n" + "-" * 78)
p("VERDICT")
p("-" * 78)

y = 2025                                   # the dated least favourable year
c_head = C_HEAD[y]
c_flow = r_flow[REF] / r_flow[y]
c_mix = min(sum(s_stock[REF][s] * rs[REF][s] for s in ("A", "B"))
            / sum(s_stock[REF][s] * rs[y][s] for s in ("A", "B")),
            sum(s_stock[y][s] * rs[REF][s] for s in ("A", "B"))
            / sum(s_stock[y][s] * rs[y][s] for s in ("A", "B")))
c_both = combined_raw[y]["least"]
lost = 1 - np.log(c_both) / np.log(c_head)
p(f"\n    Against 2025, the dated least favourable comparison year:")
p(f"      headline (stock-matched, unstandardised)  {c_head:.2f}x")
p(f"      after attack A alone (flow-matched)       {c_flow:.2f}x")
p(f"      after attack B alone (mix-standardised)   {c_mix:.2f}x")
p(f"      after both                                {c_both:.2f}x")
p(f"      share of the log compression removed      {100 * lost:.0f}%")
p(f"      after both, across trailing inflow windows "
  f"{min(lag_vals_2025):.2f}x to {max(lag_vals_2025):.2f}x")
p(f"\n    The attacked series also narrows faster than the headline: "
  f"{combined_raw[2023]['at09']:.2f}x in 2023 to "
  f"{combined_raw[2025]['at09']:.2f}x in 2025, a fall of "
  f"{100 * (1 - combined_raw[2025]['at09'] / combined_raw[2023]['at09']):.0f} "
  f"per cent against {100 * (1 - C_HEAD[2025] / C_HEAD[2023]):.0f} per cent "
  f"for the headline.")

reversal = {y: combined[y]["least_favourable"] < 1.0 for y in YEARS}
seg_reversal = {y: rf[REF]["B"] / rf[y]["B"] < 1.0 for y in YEARS}
p(f"\n    Does the factor reverse in aggregate? {reversal}")
p(f"    Does it reverse inside the non-regulated segment (flow-matched)? "
  f"{seg_reversal}")
for yy in YEARS:
    p(f"      non-regulated flow-matched: {rf[REF]['B']:.0f} per 1,000 in "
      f"2009 against {rf[yy]['B']:.0f} in {yy} = "
      f"{rf[REF]['B'] / rf[yy]['B']:.2f}x")

c_both_least = min([c_both] + lag_vals_2025)
p(f"    Least favourable fully attacked 2025 figure across every cut: "
  f"{c_both_least:.2f}x. Under the standing rule that is the figure the "
  f"abstract carries.")

if c_both_least < 1.0 or sim[y]["ci95"][0] < 1.0:
    verdict = "OVERTURNED"
elif c_both_least < 0.6 * c_head:
    verdict = "WEAKENED"
else:
    verdict = "SURVIVES"
p(f"\n    ATTACK OUTCOME: {verdict}")
p(f"    The wedge does not disappear in aggregate, but the fully attacked "
  f"2025 factor is {c_both:.2f}x rather than {c_head:.2f}x, and inside the "
  f"non-regulated book it reverses: an entering non-regulated arrears case "
  f"was MORE likely to end in possession in 2024 and 2025 than in 2009.")

out["attack_B_segment_composition"] = {
    "boundary_stability": {
        "largest_quarterly_moves_in_regulated_share_of_book": top,
        "move_at_2014Q1_to_Q2": round(mmr, 5),
        "move_at_2016Q1_to_Q2": round(mcd, 5),
        "series_sd_of_quarterly_moves":
            round(float(regshare_book.diff().std()), 5),
        "loan_accounts_first_quarter": {s: float(book[s][m.q[0]])
                                        for s in ("A", "B")},
        "loan_accounts_last_quarter": {s: float(book[s][m.q[-1]])
                                       for s in ("A", "B")}},
    "segment_rates_per_1000_stock": {
        str(y2): {s: round(rs[y2][s], 2) for s in ("A", "B")}
        for y2 in (REF,) + YEARS},
    "segment_rates_per_1000_inflow": {
        str(y2): {s: round(rf[y2][s], 2) for s in ("A", "B")}
        for y2 in (REF,) + YEARS},
    "regulated_share_of_arrears_stock": {
        str(y2): round(s_stock[y2]["A"], 4) for y2 in (REF,) + YEARS},
    "regulated_share_of_arrears_inflow": {
        str(y2): round(s_flow[y2]["A"], 4) for y2 in (REF,) + YEARS},
    "by_year": {str(y2): attackB[y2] for y2 in YEARS},
    "within_segment_flow_matched_compression": {
        str(y2): {"regulated": round(rf[REF]["A"] / rf[y2]["A"], 3),
                  "non_regulated": round(rf[REF]["B"] / rf[y2]["B"], 3)}
        for y2 in YEARS},
}
out["both_attacks"] = {str(y2): combined[y2] for y2 in YEARS}
out["both_attacks_trailing_window"] = {f"{k}q": v
                                       for k, v in combined_lag.items()}
out["both_attacks_2025_window_range"] = [min(lag_vals_2025),
                                         max(lag_vals_2025)]
out["narrowing"] = {
    "headline_2023_to_2025_pct": round(
        100 * (1 - C_HEAD[2025] / C_HEAD[2023]), 1),
    "fully_attacked_2023_to_2025_pct": round(
        100 * (1 - combined_raw[2025]["at09"] / combined_raw[2023]["at09"]), 1),
}
out["simulation"] = {str(y2): sim[y2] for y2 in YEARS}
out["verdict"] = {
    "outcome": verdict,
    "dated_year": y,
    "headline": round(float(c_head), 3),
    "after_attack_A_flow_matched": round(float(c_flow), 3),
    "after_attack_B_mix_standardised": round(float(c_mix), 3),
    "after_both": round(float(c_both), 3),
    "after_both_least_favourable_any_cut": round(float(c_both_least), 3),
    "log_share_of_compression_removed": round(float(lost), 4),
    "log_share_removed_at_least_favourable_cut": round(
        float(1 - np.log(c_both_least) / np.log(c_head)), 4),
    "aggregate_reversal": {str(k): bool(v) for k, v in reversal.items()},
    "non_regulated_segment_reversal": {str(k): bool(v)
                                       for k, v in seg_reversal.items()},
}

with open(RESULTS / "attack.json", "w") as fh:
    json.dump(out, fh, indent=2)
p(f"\nwritten: {RESULTS / 'attack.json'}")
p("=" * 78)
