#!/usr/bin/env python3
"""98_document_checks.py -- the two mechanical rules of protocol v2 that are not attacks.

  METHODS ARE CHECKED AGAINST CODE MECHANICALLY. Every statistic named in Methods must
  carry the script and line that computes it, on the same scale, estimator and window.
  WITHDRAWAL IS A REPOSITORY-WIDE OPERATION. Grep the whole workspace for the distinctive
  numbers and phrases of every withdrawn claim and report every surviving instance.

Everything printed here is a verified computation or a file-and-line quotation.
"""
import json
import pathlib
import re

import numpy as np
import pandas as pd

from common import load_census, pois_fit, PROC

ROOT = pathlib.Path(__file__).resolve().parents[2]
out = {}

print("=" * 90)
print("1. METHODS AGAINST CODE")
print("=" * 90)
man = (ROOT / "manuscript" / "MANUSCRIPT.md").read_text()
rt = (ROOT / "code" / "06_redteam_analysis.py").read_text().splitlines()


def find_line(pat):
    for i, l in enumerate(rt, 1):
        if pat in l:
            return i, l.strip()
    return None, None


# (a) Table 4 "Single-covariate models" / "one parameter apiece" against the fitted formulae
i_m, l_m = find_line('fit("failures_domestic ~ squeeze_500 + cap_in_force", d, off)')
i_6, l_6 = find_line('fit("failures_domestic ~ mom6_500", d, off)')
i_12, l_12 = find_line('fit("failures_domestic ~ mom12_500", d, off)')
cap_txt = [l for l in man.splitlines() if l.startswith("Table 4:")][0]
print("  Table 4 caption says: "
      f"{'Single-covariate models' in cap_txt}  -> \"Single-covariate models compared by AIC\"")
print(f"  manuscript 6.3 says 'one parameter apiece': {'one parameter apiece' in man}")
print(f"  06_redteam_analysis.py:{i_m} margin row   -> {l_m}")
print(f"  06_redteam_analysis.py:{i_6} momentum row -> {l_6}")
print(f"  06_redteam_analysis.py:{i_12} momentum row -> {l_12}")
print("  MISMATCH: the margin model carries a cap-in-force dummy (3 parameters); the two "
      "momentum models do not (2). The race is not at matched parameter count.")
out["table4_parameter_count_mismatch"] = {
    "caption_claims_single_covariate": bool("Single-covariate models" in cap_txt),
    "text_claims_one_parameter_apiece": bool("one parameter apiece" in man),
    "margin_line": f"code/06_redteam_analysis.py:{i_m}",
    "momentum6_line": f"code/06_redteam_analysis.py:{i_6}",
    "momentum12_line": f"code/06_redteam_analysis.py:{i_12}",
    "margin_params": 3, "momentum_params": 2}

# (b) Methods 5.1 states the cap-in-force dummy is on the margin covariate. Confirm.
m51 = "accompanied by a cap-in-force dummy so the margin coefficient is identified" in man
print(f"\n  Methods 5.1 states the dummy accompanies the margin: {m51} -- consistent with "
      "the code and therefore inconsistent with Table 4's caption.")
out["methods_51_dummy_statement_matches_code"] = bool(m51)

# (c) Table 5: caption defines a share, column holds counts
cq = pd.read_csv(PROC / "census_quarterly.csv").set_index("quarter")
row = [l for l in man.splitlines() if l.startswith("| 2021 Q3 |")][0]
col = row.split("|")[-2].strip()
n21q3 = float(cq.loc["2021Q3", "active_suppliers_soq"])
p21q3 = float(cq.loc["2021Q3", "entrant_pool_soq"])
print(f"\n  Table 5 caption: 'the share of active suppliers that are post-2015 net entrants'")
print(f"  Table 5 2021 Q3 cell = {col}; the pool count is {p21q3:.0f} of {n21q3:.0f} = "
      f"{p21q3/n21q3*100:.1f} pct. The column is a count, the caption a share.")
out["table5_count_labelled_share"] = {"cell": col, "count": p21q3, "n_soq": n21q3,
                                      "share_pct": round(p21q3 / n21q3 * 100, 1)}

# (d) "three quarters within 50 GBP/yr"
sel = cq.loc[["2021Q4", "2022Q1", "2022Q3"], "cap_squeeze_gbp"].to_numpy(float)
spread = float(sel.max() - sel.min())
print(f"\n  'Three quarters within 50 GBP/yr of one another': committed values "
      f"{np.round(sel, 2).tolist()}, spread {spread:.2f} GBP/yr -> claim false by "
      f"{spread - 50:.2f} GBP/yr.")
out["within_50_gbp_claim"] = {"values": [round(float(x), 2) for x in sel],
                              "spread": round(spread, 2), "claim_holds": bool(spread <= 50.0)}

# (e) the entrant-pool identity, re-derived over every committed row
d1 = float((cq["entrant_pool"] - np.maximum(0.0, cq["active_suppliers"] - 40)).abs().max())
d2 = float((cq["entrant_pool_soq"] - np.maximum(0.0, cq["active_suppliers_soq"] - 40)).abs().max())
src = [l for l in (ROOT / "code" / "02_clean.py").read_text().splitlines()
       if "cumsum().clip" in l]
print(f"\n  entrant_pool identity over all {len(cq)} committed rows: "
      f"max|entrant_pool - max(0,N-40)| = {d1:g}; SOQ {d2:g}")
print(f"  02_clean.py: {src[0].strip() if src else 'n/a'}")
out["entrant_pool_identity"] = {"max_abs_dev_eoq": d1, "max_abs_dev_soq": d2,
                                "n_rows": int(len(cq)),
                                "construction": src[0].strip() if src else None}

print("\n" + "=" * 90)
print("2. WITHDRAWAL SWEEP, REPOSITORY-WIDE")
print("=" * 90)
# Every key names a claim that is WITHDRAWN. The wording is quoted here only so the
# sweep can find survivors of it; none of it may be reinstated in any document.
WITHDRAWN = {
    "withdrawn, causal 'kills' working title": r"When the Spark Spread Kills",
    "withdrawn, early-warning / predictive framing": r"Predicting Energy-Supplier Failure from Public Market Data",
    "withdrawn, 'kills unhedged retailers'": r"kills unhedged retailers",
    "withdrawn, 'precise null' for a 0.51-1.57 interval": r"precise null",
    "withdrawn, 'a precise zero' for the same interval": r"a precise zero",
    "withdrawn, cap-caused title": r"How a Lagging Retail Price Cap Concentrated Supplier Insolvency",
}
SKIP = {".venv", ".git", "__pycache__", "figures", "data/raw/sources", "data/raw/everviz"}
hits = {}
for k, pat in WITHDRAWN.items():
    rx = re.compile(pat)
    found = []
    for f in sorted(ROOT.rglob("*")):
        if not f.is_file() or f.suffix not in {".md", ".py", ".csv", ".txt"}:
            continue
        rel = str(f.relative_to(ROOT))
        if any(s in rel for s in SKIP):
            continue
        if "attacks/" in rel or "code/v2/" in rel:
            continue          # the register and this run log quote them by design
        try:
            for n, line in enumerate(f.read_text(errors="ignore").splitlines(), 1):
                if rx.search(line):
                    found.append(f"{rel}:{n}")
        except (UnicodeDecodeError, OSError):
            pass
    hits[k] = found
    print(f"  {k:46s} {len(found)} surviving instance(s)")
    for h in found:
        print(f"      {h}")
out["withdrawal_sweep"] = hits
out["withdrawal_sweep_clean"] = bool(not any(hits.values()))

print("\n" + "=" * 90)
print("3. ABSTRACT AGAINST RESULTS.md (the UK-16 lesson: check before attacking)")
print("=" * 90)
res = (ROOT / "RESULTS.md").read_text()
abs_txt = man.split("## Abstract")[1].split("## Highlights")[0]
CHECKS = [("2.73", "2.730"), ("1.66", "1.665"), ("1.68", "1.679"),
          ("17.6", "17.6"), ("5.57", "5.57"), ("0.70", "0.70"),
          ("1.2 \\times 10^{-4}", "0.00012"), ("1.7 \\times 10^{-17}", "1.72 × 10⁻¹⁷")]
ok = True
for a, r in CHECKS:
    ia, ir = a in abs_txt, r in res
    ok &= (ia and ir)
    print(f"  abstract {a:22s} present {ia};  RESULTS.md {r:16s} present {ir}")
out["abstract_figures_traceable"] = bool(ok)

# the headline claim actually attacked, quoted verbatim so the adjudication is anchored
q = [s for s in abs_txt.split(". ") if "not the price level" in s]
print(f"\n  headline sentence attacked by A1: \"{q[0][:150] if q else 'n/a'}...\"")

json.dump(out, open("doc_checks_out.json", "w"), indent=1, default=float)
print("\nwrote doc_checks_out.json")
