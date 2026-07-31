"""UK-37: the mechanical Methods-versus-code check.

Protocol v2: "METHODS ARE CHECKED AGAINST CODE MECHANICALLY. Every statistic
named in Methods carries the script and line that computes it, and a check
confirms the description and the computation agree on scale, estimator and
window."

Each entry below names a statistic as the manuscript's Method section states
it, and an ANCHOR, a regular expression that must match exactly one line of
one source file. The script resolves the anchor to a line number at run time,
so the map cannot go stale silently: if the code moves, the anchor still finds
it; if the code changes shape, the anchor fails and the check fails.

Two entries carry a CORRECTION field. Those are the two statistics the
round-2 Methods described differently from the way the code computes them.
Both are in the United States arm, which this draft retains only as a
secondary and explicitly weakened contrast.

Deterministic. Output: results/methods_code_map.json, exit status non-zero if
any anchor fails to resolve to exactly one line.
"""

import json
import re
import sys
from pathlib import Path

WS = Path(__file__).resolve().parent.parent
RESULTS = WS / "results"
SHARED = (WS.parent / "_shared-credit-data")

MAP = [
    # ------------------------------------------------ the surviving claim
    dict(stat="Possession flow numerator: the four quarter-end values of the "
              "chosen possession item summed over the calendar year",
         file="code/12_within_perimeter.py",
         anchor=r'^\s+return \{"poss": float\(flow\.sum\(\)\)',
         computes="sum over the four quarters of the calendar year of MLAR "
                  "item 29 (new possessions in quarter), or of item 30 "
                  "(possession sales in quarter) when the numerator dimension "
                  "is varied"),
    dict(stat="Arrears denominator: the MEAN of the four quarter-end arrears "
              "stocks, not the fourth-quarter stock",
         file="code/12_within_perimeter.py",
         anchor=r'^\s+"den": float\(den\.mean\(\)\)',
         computes="mean over the quarters selected by the convention "
                  "dimension of the denominator base; at the registered "
                  "convention that is the mean of the four quarter-end values "
                  "of MLAR item 5"),
    dict(stat="Severity band shares: the mean over the year's quarters of the "
              "quarterly band shares, not the shares of the annual totals",
         file="code/12_within_perimeter.py",
         anchor=r'^\s+w = np\.array\(\[float\(d\.loc\[dq, f"w\{it\}"\]\.mean\(\)\)',
         computes="each band's count divided by the sum of the five band "
                  "counts in the quarter, then averaged over the quarters"),
    dict(stat="Band counts are reconstructed, not published: each band is a "
              "percentage of the loan book multiplied by the loan-book count",
         file="code/v2/v2common.py",
         anchor=r"^\s+return self\.item\(section, band_item\) / 100\.0 "
                r"\* self\.item\(section, 35\)",
         computes="MLAR items 21 to 25 are percentages of item 35, so a band "
                  "count is item/100 times item 35 and is fractional"),
    dict(stat="The compression ratio Q(Y) = CF_reg(Y) / CF_nonreg(Y)",
         file="code/v2/a5_ew_perimeter.py",
         anchor=r"^\s+v = \(R_r09 / R_rY\) / \(R_n09 / R_nY\)",
         computes="the regulated book's 2009 rate divided by its year-Y rate, "
                  "divided by the same ratio for the non-regulated book"),
    dict(stat="Intervals: a Poisson bootstrap redrawing BOTH the possession "
              "counts and the arrears stocks, 2,000 draws, seed 0",
         file="code/v2/a5_ew_perimeter.py",
         anchor=r"^\s+draws\.append\(rng\.poisson\(max\(v, 0\), boot\)"
                r"\.astype\(float\)\)",
         computes="all eight inputs are redrawn Poisson at their observed "
                  "values and the 2.5th and 97.5th percentiles of the "
                  "resulting Q are reported"),
    dict(stat="Severity standardisation is a multiplicative composition "
              "adjustment under a common band schedule, not a textbook direct "
              "standardisation",
         file="code/12_within_perimeter.py",
         anchor=r"^\s+adj\[i\] = den / own$",
         computes="each book-year's rate is multiplied by (reference band "
                  "distribution dotted with the schedule) divided by (its own "
                  "band distribution dotted with the schedule); MLAR does not "
                  "publish possessions by band, so a direct standardisation "
                  "is not computable"),
    dict(stat="The common band schedule is identified by non-negative least "
              "squares on the pooled two-book panel, weighted by the square "
              "root of the possession count",
         file="code/12_within_perimeter.py",
         anchor=r"^\s+s, _ = nnls\(X \* wts\[:, None\], y \* wts\)",
         computes="regression of the aggregate possession rate on the five "
                  "band shares across both books and all covered years, "
                  "constrained non-negative"),
    dict(stat="Geographic bound: a fraction f of the regulated book's "
              "possessions is moved into the non-regulated numerator in every "
              "year including the 2009 base year",
         file="code/12_within_perimeter.py",
         anchor=r'^\s+m = f \* reg\["poss"\]',
         computes="the same absolute count is subtracted from the regulated "
                  "numerator and added to the non-regulated one; the "
                  "denominators are untouched"),
    dict(stat="Product-mix bound: each book-year is reweighted to the 2009 "
              "regulated buy-to-let share under an assumed buy-to-let rate "
              "multiplier k",
         file="code/12_within_perimeter.py",
         anchor=r"^\s+adj\[i\] \*= \(1 \+ \(k - 1\) \* star\) / "
                r"\(1 \+ \(k - 1\) \* w\)",
         computes="the buy-to-let share is the share of BALANCES from MLAR "
                  "table 1.33 (item 16 regulated, item 13 non-regulated), not "
                  "of arrears cases, which MLAR does not publish"),
    dict(stat="The 2016Q2 regulatory-boundary break: a level dummy from "
              "2016Q2 onward in log possessions per arrears case against a "
              "linear quarterly trend",
         file="code/12_within_perimeter.py",
         anchor=r"^\s+bk = np\.array\(\[1\.0 if \(int\(q\[:4\]\) > 2016 or",
         computes="ordinary least squares on the quarterly series per book, "
                  "with a homoscedastic t interval on the break coefficient"),
    dict(stat="The least-favourable cut is the minimum of Q over the "
              "enumerated candidate space, and the winning cut is printed "
              "beside it",
         file="code/12_within_perimeter.py",
         anchor=r"^\s+if best is None or v < best\[0\]:",
         computes="a running minimum over every admissible cell for the year, "
                  "the cell recorded and relabelled by cut_label"),
    dict(stat="The candidate space is derived by parsing the pipeline sources "
              "rather than listed",
         file="code/12_within_perimeter.py",
         anchor=r"^def discover_candidate_space\(\):",
         computes="dimension levels are read out of the source with `ast`: "
                  "module constants, literal for-loop iterables, keyword "
                  "arguments and function-argument defaults"),
    # ------------------------------------------ the secondary United States arm
    dict(stat="United States severity entry is the first credit-event month, "
              "which is the earlier of the first month at 180 days past due "
              "and the first month carrying a credit-event zero-balance code",
         file="../_shared-credit-data/code/gse_freddie.py",
         anchor=r"^\s+default_period\s+: Int64 YYYYMM of the FIRST "
                r"credit-event month",
         computes="the shared builder's default_period; on the ever-180-day "
                  "restriction used here it is at or before the 180-day month, "
                  "so the duration window opens at or before 180-day entry",
         correction="The round-2 Methods said the duration runs from the "
                    "month the loan reaches 180 days past due. The code runs "
                    "it from default_period, which is the earlier of that "
                    "month and the first credit-event zero-balance month. The "
                    "window is corrected in Methods."),
    dict(stat="United States delay: the median months from severity entry to "
              "forced sale among loans completing a forced sale within 60 "
              "months, on the follow-up-equalised frame",
         file="code/v2/a4_us_censoring.py",
         anchor=r'^\s+r\[f"med_\{tag\}"\] = float\(np\.median\(f\)\) '
                r'if len\(f\) else np\.nan',
         computes="f is the months-to-termination of loans with forced_60 "
                  "true; the ratio is the judicial median over the "
                  "non-judicial median, entry year by entry year"),
    dict(stat="United States follow-up equalisation: only loans whose "
              "severity entry is at least 60 months before the panel end "
              "enter the frame",
         file="code/v2/a4_us_censoring.py",
         anchor=r'^\s+eq = df\[df\["entry_idx"\] <= pe_idx - H_MONTHS\]\.copy\(\)',
         computes="panel end 202509; the restriction removes the differential "
                  "right censoring that a fixed data cut imposes on the "
                  "slower group"),
    dict(stat="The lower completion quantile reported in the round-2 draft is "
              "SELECTED, not fixed: the code takes the highest candidate "
              "quantile reached in both arms",
         file="code/09_us_km.py",
         anchor=r"^FALLBACK_Q_CANDIDATES = \[0\.40, 0\.25\]",
         computes="candidates 0.40 then 0.25; the first reached in both arms "
                  "at the point estimate is used, which on this panel is 0.40",
         correction="The round-2 Methods named the 40th percentile as the "
                    "estimand. The code applies a data-adaptive selection rule "
                    "over a candidate set. This draft does not report that "
                    "quantile at all, and Methods records the rule rather than "
                    "the realised value."),
]


def resolve(entry):
    root = SHARED.parent if entry["file"].startswith("..") else WS
    p = (root / entry["file"].replace("../", "")).resolve()
    if not p.exists():
        return None, f"missing file {p}"
    lines = p.read_text().splitlines()
    rx = re.compile(entry["anchor"])
    hits = [i + 1 for i, ln in enumerate(lines) if rx.search(ln)]
    if len(hits) != 1:
        return None, f"anchor matched {len(hits)} lines in {entry['file']}"
    return (hits[0], lines[hits[0] - 1].strip()), None


def main():
    rows, bad = [], []
    print("=" * 76)
    print("METHODS-VERSUS-CODE MAP")
    print("=" * 76)
    for e in MAP:
        got, err = resolve(e)
        if err:
            bad.append((e["stat"], err))
            print(f"  FAIL  {e['stat'][:60]}: {err}")
            continue
        line, src = got
        rows.append({"statistic": e["stat"], "script": e["file"],
                     "line": line, "source": src, "computes": e["computes"],
                     "correction": e.get("correction")})
        flag = "  [CORRECTED]" if e.get("correction") else ""
        print(f"  {e['file']}:{line}{flag}\n    {e['stat']}\n    code: {src}")
        if e.get("correction"):
            print(f"    correction: {e['correction']}")
    ok = not bad
    print(f"\nALL ANCHORS RESOLVED: {ok}  "
          f"({len(rows)} statistics, "
          f"{sum(1 for r in rows if r['correction'])} corrected)")
    with open(RESULTS / "methods_code_map.json", "w") as f:
        json.dump({"script": "14_methods_code_check.py", "n": len(rows),
                   "all_anchors_resolved": ok, "failures": bad,
                   "map": rows}, f, indent=1)
    print(f"written: {RESULTS / 'methods_code_map.json'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
