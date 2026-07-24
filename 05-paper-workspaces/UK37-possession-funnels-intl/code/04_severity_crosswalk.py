"""UK-37 G1: the severity crosswalk between MLAR's balance-based arrears
metric and days-past-due, published with sensitivity bounds.

MLAR table 1.7 reports arrears cases in bands of arrears balance as a
percentage of outstanding loan balance (1.5-2.5, 2.5-5.0, 5.0-7.5,
7.5-10, 10+). The CBI and SFLLD report days past due. The bridge is the
monthly contractual payment as a share of outstanding balance, m(r, n),
annuity arithmetic on interest rate r and remaining term n:

    m(r, n) = (r/12) / (1 - (1 + r/12)^(-n))
    days-equivalent of arrears share b = 30.44 * b / m

Interpretation pinned before use: an account whose arrears balance is b per
cent of loan balance has been accruing arrears for AT LEAST b/m months
(equality when payments stop entirely; partial payment slows balance
accrual and lengthens time past due). A balance band therefore maps to a
MINIMUM days-past-due, so matching E&W balance bands to Irish days buckets
by this mapping puts shallower-than-matched loans into the E&W denominator
if anything, which understates the E&W intensity and is conservative for
the paper's gap claim.

Grid: r in 2-6 per cent, n in 10-25 remaining years, spanning UK mortgage
conditions 2007-2026 (effective rates on the outstanding stock ran 2.4-3.8
per cent 2016-2022 and above 5 per cent for arrears-prone SVR books in
2023-25). Central case r = 4 per cent, n = 20 years.

Output: data/processed/severity_crosswalk.csv (band edge x grid cell ->
days-equivalent) and results/crosswalk.json (the matched-cut table used by
the attack script, with least and most favourable variants named).
"""

import json

import numpy as np
import pandas as pd

from common37 import PROC, RESULTS

DAYS_PER_MONTH = 30.44
RATES = [0.02, 0.03, 0.04, 0.05, 0.06]
TERMS_Y = [10, 15, 20, 25]
CENTRAL = (0.04, 20)
BAND_EDGES = [1.5, 2.5, 5.0, 7.5, 10.0]


def m_share(r: float, n_months: int) -> float:
    """Monthly annuity payment as a share of outstanding balance."""
    i = r / 12.0
    return i / (1.0 - (1.0 + i) ** (-n_months))


rows = []
for r in RATES:
    for ty in TERMS_Y:
        m = m_share(r, ty * 12)
        for b in BAND_EDGES:
            rows.append({
                "rate": r, "remaining_term_years": ty,
                "monthly_payment_pct_of_balance": round(100 * m, 4),
                "band_edge_pct": b,
                "months_equivalent": round(b / (100 * m), 2),
                "days_equivalent_min": round(DAYS_PER_MONTH * b / (100 * m), 0),
            })
xw = pd.DataFrame(rows)
PROC.mkdir(parents=True, exist_ok=True)
xw.to_csv(PROC / "severity_crosswalk.csv", index=False)

cm = m_share(CENTRAL[0], CENTRAL[1] * 12)
print(f"central case r={CENTRAL[0]:.0%}, n={CENTRAL[1]}y: monthly payment "
      f"{100*cm:.3f}% of balance")
print(f"{'band edge':>10} {'days central':>13} {'days min grid':>14} "
      f"{'days max grid':>14}")
edge_days = {}
for b in BAND_EDGES:
    sub = xw[xw["band_edge_pct"] == b]
    d_c = DAYS_PER_MONTH * b / (100 * cm)
    edge_days[b] = {"central": round(d_c, 0),
                    "grid_min": float(sub["days_equivalent_min"].min()),
                    "grid_max": float(sub["days_equivalent_min"].max())}
    print(f"{b:>9}% {d_c:>13.0f} {edge_days[b]['grid_min']:>14.0f} "
          f"{edge_days[b]['grid_max']:>14.0f}")

# thresholds the Irish buckets use, and their balance-share equivalents
print(f"\n{'dpd threshold':>13} {'balance% central':>17} "
      f"{'grid min':>9} {'grid max':>9}")
thr_share = {}
for dpd in [90, 180, 720]:
    months = dpd / DAYS_PER_MONTH
    shares = [100 * months * m_share(r, ty * 12)
              for r in RATES for ty in TERMS_Y]
    thr_share[dpd] = {"central": round(100 * months * cm, 2),
                      "grid_min": round(min(shares), 2),
                      "grid_max": round(max(shares), 2)}
    print(f"{dpd:>13} {thr_share[dpd]['central']:>16.2f}% "
          f"{thr_share[dpd]['grid_min']:>8.2f}% "
          f"{thr_share[dpd]['grid_max']:>8.2f}%")

# The matched-cut table, fixed here before the attack is run.
# For each Irish days threshold: the MLAR band cut whose lower edge
# brackets the central-case balance equivalent, with the adjacent cut as
# the sensitivity variant. Band items refer to MLAR table 1.7 items 21-25.
matched_cuts = {
    "gt90": {
        "central_share_pct": thr_share[90]["central"],
        "variant_loose": {"cut": ">=1.5%", "band_items": [21, 22, 23, 24, 25],
                          "note": "90dpd central equivalent 1.79% sits inside "
                                  "the 1.5-2.5 band; the loose cut includes "
                                  "the whole band"},
        "variant_tight": {"cut": ">=2.5%", "band_items": [22, 23, 24, 25],
                          "note": "drops the straddling band entirely"},
    },
    "gt180": {
        "central_share_pct": thr_share[180]["central"],
        "variant_loose": {"cut": ">=2.5%", "band_items": [22, 23, 24, 25],
                          "note": "180dpd central equivalent 3.58% sits "
                                  "inside the 2.5-5.0 band"},
        "variant_tight": {"cut": ">=5.0%", "band_items": [23, 24, 25]},
    },
    "gt720": {
        "central_share_pct": thr_share[720]["central"],
        "variant_only": {"cut": ">=10%", "band_items": [25],
                         "note": "720dpd central equivalent 14.3% exceeds "
                                 "the top published edge; the 10%+ band is "
                                 "the only available cut and includes loans "
                                 "from about 500dpd (central), overstating "
                                 "the matched denominator and understating "
                                 "the E&W intensity: conservative for the "
                                 "gap claim"},
    },
}

out = {"script": "04_severity_crosswalk.py", "seed": 0,
       "mapping": "days_min = 30.44 * (arrears_balance_share) / m(r, n); "
                  "m = annuity payment share of balance",
       "interpretation": "balance share b implies AT LEAST b/m months past "
                         "due (equality when payments stop entirely)",
       "central_case": {"rate": CENTRAL[0], "remaining_term_years": CENTRAL[1],
                        "monthly_payment_pct": round(100 * cm, 3)},
       "grid": {"rates": RATES, "terms_years": TERMS_Y},
       "band_edge_days_equivalent": {str(k): v for k, v in edge_days.items()},
       "dpd_threshold_balance_share": {str(k): v for k, v in thr_share.items()},
       "matched_cuts": matched_cuts,
       "csv": "data/processed/severity_crosswalk.csv",
       "limit": "no loan-level UK data exists to validate the mapping "
                "empirically; the grid bounds stand in for that validation "
                "and every downstream figure is reported across the bounds",
       "pass": True}
with open(RESULTS / "crosswalk.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"\nwritten: {RESULTS / 'crosswalk.json'} and "
      f"{PROC / 'severity_crosswalk.csv'}")
