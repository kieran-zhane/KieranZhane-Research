"""Derive, from the CBI chronology JSON alone, the maximal label-stable runs of
complete calendar years and the k that each admissible segment pair would force.

Reads documentation only. Touches no Irish panel value. Written by the ADVERSARY
for round 4 of ATTACK-REGISTER-MEASUREMENT.md, section R4.4, so that the register's
segment-window claim is DERIVED and not hand-listed (protocol v2 mechanical rule 1).

SEED is irrelevant: the computation is deterministic.
"""
import json
import re
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
CHRON = WS / "data" / "processed" / "cbi_chronology.json"

# Complete calendar years in the published span 2009-09-30 to 2026-03-31.
# 2009 carries two quarters only and 2026 one, so both are excluded.
FIRST_COMPLETE_YEAR, LAST_COMPLETE_YEAR = 2010, 2025

# Publisher-stated back-revision reaches, read out of the quotations, not inferred.
# entry 6  : "Arrears figures for the previous three quarters have been revised
#             downwards" at 2012Q3, so 2011Q4, 2012Q1, 2012Q2 -> touches 2011
# entry 11 : "The revisions date back to Q1 2017" at 2018Q3 -> touches 2017
# entry 15 : "Revisions for previous reporting periods back to Q2 2018" at 2019Q3
#             -> touches 2018
BACK_REACH = {6: [2011], 11: [2017], 15: [2018]}

# Entries the publisher's own words place outside the estimand. Reading B excludes
# them; reading A excludes nothing. Both readings are printed and neither is
# privileged.
#   11 arrears VALUES only, publisher states account numbers are unaffected
#   14 legal proceedings definitions
#   16 withdrawn cases removed from Legal Proceedings In Progress
#   17 one bank reclassifying withdrawn court cases
#   18 borrower engagement section
NOT_ESTIMAND_RELEVANT = {11, 14, 16, 17, 18}

MLAR_K = 16 / 13


def touched_years(entries, exclude):
    out = set()
    for i, e in enumerate(entries):
        if i in exclude:
            continue
        ds = e.get("date")
        if not ds:
            continue
        for m in re.finditer(r"(20\d\d)", ds):
            out.add(int(m.group(1)))
        for y in BACK_REACH.get(i, []):
            out.add(y)
    return out


def maximal_runs(touched):
    runs, cur = [], []
    for y in range(FIRST_COMPLETE_YEAR, LAST_COMPLETE_YEAR + 1):
        if y in touched:
            if cur:
                runs.append(cur)
            cur = []
        else:
            cur.append(y)
    if cur:
        runs.append(cur)
    return runs


def main():
    chron = json.loads(CHRON.read_text())
    entries = chron["entries"]
    undated = [e["id"] for e in entries if not e.get("date")]
    print("chronology entries:", len(entries))
    print("undated entries:", undated)
    for label, exclude in (
        ("A  every dated entry contaminates its year", set()),
        ("B  estimand-relevant dated entries only", NOT_ESTIMAND_RELEVANT),
    ):
        touched = touched_years(entries, exclude)
        runs = maximal_runs(touched)
        print("\nreading", label)
        print("  contaminated years:", sorted(touched))
        print("  label-stable runs :", runs)
        print("  longest run       :", max(len(r) for r in runs), "complete calendar years")
        usable = [r for r in runs if len(r) >= 2]
        if len(usable) >= 2:
            pre, post = usable[-2], usable[-1]
            l_pre, l_post = pre[-1] - pre[0], post[-1] - post[0]
            span = post[-1] - pre[0]
            k = span / (l_pre + l_post)
            print(
                f"  best pair: pre {pre[0]}-{pre[-1]} post {post[0]}-{post[-1]}"
                f"  L_pre={l_pre} L_post={l_post} S={span} k={k:.6f}"
            )
            print(f"  width-floor allowance penalty against MLAR k={MLAR_K:.6f}: "
                  f"{(k / MLAR_K) ** 2:.6f}")
        else:
            print("  no admissible segment pair: fewer than two runs of length 2 or more")


if __name__ == "__main__":
    main()
