"""UK-37 G1: judicial versus non-judicial classification pinned, and the
US loan-level leg computed under every defensible classification cut.

The baseline classification is Ghent and Kudlyak (2011, Review of Financial
Studies 24(9), table 1): 21 judicial states, five ambiguous or
mixed-practice states {HI, MA, MD, NE, RI} held out. Each state's row in
data/processed/us_state_classification.csv carries the statutory anchor of
its dominant foreclosure route (the primary-source pin) and the alternative
assignment used in the sensitivity re-runs. The ambiguous five are the
states where the dominant route is contested in the literature; they are
excluded from the two-way contrast at baseline and reassigned across S1-S3.

Computed on the on-disk Freddie SFLLD shared sample (5.35m loans):
  per regime: P(ever D180), P(forced sale | D180) with Wilson intervals,
  median months D180 to completed forced sale with a seeded bootstrap CI,
  completions per 1,000 loan-years of post-D180 exposure (the flow-over-
  stock intensity in the same unit as the Irish and E&W legs).
Sensitivity: S1 ambiguous assigned per practice convention, S2 all five to
judicial, S3 all five to non-judicial, S4 excluding COVID-era D180 entries
(2020Q2-2021Q4), S5 GFC-era entries only (2007-2012).
"""

import json

import numpy as np
import pandas as pd

from common37 import (PROC, RESULTS, SEED, JUDICIAL, AMBIGUOUS, TERRITORY,
                      load_freddie, months_between, wilson)

rng = np.random.default_rng(SEED)

# state -> (gk2011 class, statutory anchor of dominant route, alt class)
# Statutory anchors are the primary-source pin demanded at G1; the annual
# codified citation is the anchor, not a page image. Alt class follows the
# practice conventions used by RealtyTrac and by Rao and Walsh (2012) for
# the five contested states.
CLASSIFICATION = {
    # judicial per GK2011 table 1
    "CT": ("judicial", "Conn. Gen. Stat. ch. 846 (strict foreclosure/judicial sale)", "judicial"),
    "DE": ("judicial", "10 Del. C. ch. 49 (scire facias sur mortgage)", "judicial"),
    "FL": ("judicial", "Fla. Stat. ch. 702 (foreclosure in equity)", "judicial"),
    "IL": ("judicial", "735 ILCS 5/15-1101 ff (Illinois Mortgage Foreclosure Law)", "judicial"),
    "IN": ("judicial", "Ind. Code 32-30-10 (foreclosure by court action)", "judicial"),
    "IA": ("judicial", "Iowa Code ch. 654 (equitable foreclosure)", "judicial"),
    "KS": ("judicial", "Kan. Stat. 60-2410 (judicial sale)", "judicial"),
    "KY": ("judicial", "Ky. Rev. Stat. ch. 426 (judicial sale)", "judicial"),
    "LA": ("judicial", "La. Code Civ. Proc. art. 2631 ff (executory process)", "judicial"),
    "ME": ("judicial", "14 M.R.S. 6321 ff (civil-action foreclosure)", "judicial"),
    "NJ": ("judicial", "N.J. Stat. 2A:50-53 ff (Fair Foreclosure Act); N.J. Ct. R. 4:64", "judicial"),
    "NM": ("judicial", "N.M. Stat. 39-5-1 ff (judicial sale)", "judicial"),
    "NY": ("judicial", "N.Y. RPAPL art. 13 (judicial foreclosure)", "judicial"),
    "ND": ("judicial", "N.D. Cent. Code ch. 32-19 (action to foreclose)", "judicial"),
    "OH": ("judicial", "Ohio Rev. Code 2323.07 (judicial sale)", "judicial"),
    "OK": ("judicial", "Okla. Stat. tit. 12, 686 (judicial; borrower may compel)", "judicial"),
    "PA": ("judicial", "Pa. R. Civ. P. 1141 ff; 41 Pa. Stat. 101 ff (Act 6)", "judicial"),
    "SC": ("judicial", "S.C. Code 29-3-630 ff (judicial sale)", "judicial"),
    "SD": ("judicial", "S.D. Codified Laws ch. 21-47 (judicial; 21-48 borrower election)", "judicial"),
    "VT": ("judicial", "12 V.S.A. 4941 ff (strict foreclosure/judicial)", "judicial"),
    "WI": ("judicial", "Wis. Stat. ch. 846 (judicial foreclosure)", "judicial"),
    # ambiguous five: dominant route contested; alt = practice convention
    "HI": ("ambiguous", "Haw. Rev. Stat. ch. 667 pt I (judicial) and former pt II power of sale", "nonjudicial_pre2011_practice"),
    "MA": ("ambiguous", "Mass. Gen. Laws ch. 244 s.14 (power of sale) with s.35A-35C and Servicemembers proceeding", "non_judicial"),
    "MD": ("ambiguous", "Md. Rule 14-201 ff (order to docket; quasi-judicial)", "judicial"),
    "NE": ("ambiguous", "Neb. Rev. Stat. 76-1005 ff (trust deeds, power of sale) vs 25-2137 (judicial mortgage)", "non_judicial"),
    "RI": ("ambiguous", "R.I. Gen. Laws 34-27-4 (statutory power of sale)", "non_judicial"),
}
ALT_ASSIGN = {"HI": "non_judicial", "MA": "non_judicial", "MD": "judicial",
              "NE": "non_judicial", "RI": "non_judicial"}

rows = []
for st, (cls, cite, _) in sorted(CLASSIFICATION.items()):
    rows.append({"state": st, "gk2011_class": cls, "statutory_anchor": cite,
                 "alt_assignment": ALT_ASSIGN.get(st, cls)})
# every other state is non-judicial per GK2011
ALL_STATES = set("AL AK AZ AR CA CO GA ID MN MS MO MT NV NH NC OR TN TX UT "
                 "VA WA WV WY DC".split())
for st in sorted(ALL_STATES):
    rows.append({"state": st, "gk2011_class": "non_judicial",
                 "statutory_anchor": "power-of-sale/trust-deed route dominant "
                 "per Ghent and Kudlyak (2011) table 1",
                 "alt_assignment": "non_judicial"})
cls_tab = pd.DataFrame(rows).sort_values("state")
PROC.mkdir(parents=True, exist_ok=True)
cls_tab.to_csv(PROC / "us_state_classification.csv", index=False)
print(f"classification table written: {len(cls_tab)} states "
      f"({(cls_tab['gk2011_class'] == 'judicial').sum()} judicial, "
      f"{(cls_tab['gk2011_class'] == 'ambiguous').sum()} ambiguous)")

# ------------------------------------------------------------------ freddie
fr = load_freddie()
fr["completion"] = fr["terminal_zb"].isin(["02", "09"])
print(f"freddie sample: {len(fr):,} loans")


def classify(scheme: str) -> pd.Series:
    jud = set(JUDICIAL)
    non = ALL_STATES - jud
    if scheme == "S1_alt_practice":
        jud = jud | {s for s, a in ALT_ASSIGN.items() if a == "judicial"}
    if scheme == "S2_amb_judicial":
        jud = jud | AMBIGUOUS
    if scheme == "S3_amb_nonjudicial":
        pass  # ambiguous fall through to non-judicial by default below

    def f(st):
        if st in TERRITORY:
            return "territory"
        if scheme in ("S0_baseline", "S4_ex_covid", "S5_gfc_only") \
                and st in AMBIGUOUS:
            return "ambiguous"
        if scheme == "S1_alt_practice" and st in ALT_ASSIGN \
                and ALT_ASSIGN[st] == "non_judicial":
            return "non_judicial"
        return "judicial" if st in jud else "non_judicial"
    return fr["property_state"].map(f)


def boot_median_ci(x: np.ndarray, n_boot=2000, level=0.95):
    idx = rng.integers(0, len(x), size=(n_boot, len(x)))
    meds = np.median(x[idx], axis=1)
    a = (1 - level) / 2
    return (float(np.quantile(meds, a)), float(np.quantile(meds, 1 - a)))


def leg(mask_extra=None, scheme="S0_baseline"):
    reg = classify(scheme)
    res = {}
    for rg in ["judicial", "non_judicial"]:
        m = (reg == rg)
        if mask_extra is not None:
            m &= mask_extra
        g = fr[m]
        d = g[g["ever_d180"]]
        n, nd = int(len(g)), int(len(d))
        k = int(d["completion"].sum())
        p = k / nd
        w_lo, w_hi = wilson(k, nd)
        comp = d[d["completion"] & d["default_period"].notna()]
        mo = months_between(comp["default_period"].astype(int),
                            comp["last_reporting"].astype(int)).to_numpy()
        med = float(np.median(mo))
        ci = boot_median_ci(mo)
        # post-D180 exposure in loan-years; events = completions
        dd = d[d["default_period"].notna()]
        expo = months_between(dd["default_period"].astype(int),
                              dd["last_reporting"].astype(int)).clip(lower=1)
        ly = float(expo.sum()) / 12.0
        res[rg] = {
            "loans": n, "ever_d180": nd, "completions": k,
            "p_completion_given_d180": round(p, 4),
            "p_completion_wilson95": [round(w_lo, 4), round(w_hi, 4)],
            "median_months_d180_to_completion": med,
            "median_months_boot95": [round(ci[0], 1), round(ci[1], 1)],
            "completions_per_1000_loanyears_postD180":
                round(1000.0 * k / ly, 1),
            "loanyears_postD180": round(ly, 0),
        }
    res["delay_ratio_median_months"] = round(
        res["judicial"]["median_months_d180_to_completion"]
        / res["non_judicial"]["median_months_d180_to_completion"], 2)
    res["level_gap_p_completion"] = round(
        res["judicial"]["p_completion_given_d180"]
        - res["non_judicial"]["p_completion_given_d180"], 4)
    res["intensity_ratio_per_loanyear"] = round(
        res["judicial"]["completions_per_1000_loanyears_postD180"]
        / res["non_judicial"]["completions_per_1000_loanyears_postD180"], 3)
    return res


out = {"script": "03_us_classification.py", "seed": SEED,
       "classification_csv": "data/processed/us_state_classification.csv",
       "baseline_source": "Ghent and Kudlyak (2011, RFS 24(9)) table 1; "
                          "statutory anchors per state in the CSV",
       "schemes": {}}

dp = fr["default_period"]
covid_entry = dp.notna() & (dp >= 202004) & (dp <= 202112)
gfc_entry = dp.notna() & (dp >= 200701) & (dp <= 201212)

for scheme, mask in [("S0_baseline", None),
                     ("S1_alt_practice", None),
                     ("S2_amb_judicial", None),
                     ("S3_amb_nonjudicial", None),
                     ("S4_ex_covid", ~covid_entry),
                     ("S5_gfc_only", gfc_entry)]:
    r = leg(mask, scheme)
    out["schemes"][scheme] = r
    j, n = r["judicial"], r["non_judicial"]
    print(f"\n{scheme}: jud D180={j['ever_d180']:,} "
          f"P(compl)={j['p_completion_given_d180']:.3f} "
          f"med={j['median_months_d180_to_completion']:.0f}mo | nonjud "
          f"D180={n['ever_d180']:,} P={n['p_completion_given_d180']:.3f} "
          f"med={n['median_months_d180_to_completion']:.0f}mo | "
          f"delay ratio {r['delay_ratio_median_months']:.2f}x, "
          f"level gap {r['level_gap_p_completion']:+.3f}, "
          f"hazard/1000ly {j['completions_per_1000_loanyears_postD180']:.0f} "
          f"vs {n['completions_per_1000_loanyears_postD180']:.0f}")

ratios = [out["schemes"][s]["delay_ratio_median_months"]
          for s in ["S0_baseline", "S1_alt_practice", "S2_amb_judicial",
                    "S3_amb_nonjudicial"]]
out["delay_ratio_range_across_classifications"] = [min(ratios), max(ratios)]
out["pass"] = bool(min(ratios) >= 1.5)
print(f"\ndelay ratio across classification schemes: "
      f"{min(ratios):.2f} to {max(ratios):.2f}")

with open(RESULTS / "us_leg.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"written: {RESULTS / 'us_leg.json'}  pass={out['pass']}")
