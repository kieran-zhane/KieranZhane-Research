"""Repository-wide withdrawal sweep for the claims dropped in section 2 of
attacks/ATTACK-REGISTER-V2.md, plus the claims whose attacks came back
inadmissible. Reports every surviving instance; changes nothing."""

import os
import re

from v2common import BASE, banner, write_part

TARGETS = {
    "MDE-as-informativeness": [r"2\.802", r"MDE\b.{0,40}0\.58", r"1\.117",
                               r"MDE 0\.58", r"informative"],
    "rank-residual flagged-not-claimed": [r"flagged,? not claimed",
                                          r"unstable across cuts"],
    "hand-written least-favourable rule": [r"least[- ]favourable"],
    "Finding 6 binary contingency": [r"MDEs? of 0\.46", r"\+0\.46 and \+0\.34",
                                     r"binary (design|null|contingency)"],
    "Finding 7 self-defeating prophecy": [r"self[- ]defeating"],
    "Finding 4 dose-response": [r"0\.544", r"rho 0\.61", r"warning[- ]intensity"],
    "first-ness and novelty": [r"\bfirst backtest\b", r"defensible as first",
                               r"first confrontation", r"\bthe first\b"],
    "Berger Davies Flannery transfer": [r"Berger", r"Flannery"],
    "Rose Spiegel Frankel Saravelos power comparison":
        [r"Rose", r"Spiegel", r"Frankel", r"Saravelos"],
    "policy implications as claims": [r"implications for macroprudential"],
    "thin horse-race rows (DSR n 11-12, MIR n 15-18)":
        [r"DSR column runs on", r"n 11-12", r"11-12 countries"],
    "Appendix B starting-level strata as estimation": [r"t0_stratum",
                                                       r"starting-level strata"],
    "C8 vintage claim (attack not implementable)":
        [r"vintage", r"hindsight"],
    "C2 C3 C5 C7 claims whose attacks were inadmissible":
        [r"only one whose association", r"conditioner subset",
         r"harsher shock"],
}
SCAN = ["RESULTS.md", "SPEC.md", "STAGE0.md", "manuscript/MANUSCRIPT.md"]


if __name__ == "__main__":
    banner("Withdrawal sweep")
    files = []
    for rel in SCAN:
        p = os.path.join(BASE, rel)
        if os.path.exists(p):
            files.append(rel)
    for root, _, names in os.walk(os.path.join(BASE, "manuscript")):
        for n in names:
            rel = os.path.relpath(os.path.join(root, n), BASE)
            if n.endswith((".md", ".txt")) and rel not in files:
                files.append(rel)

    hits = {}
    total = 0
    for label, pats in TARGETS.items():
        rows = []
        for rel in files:
            try:
                text = open(os.path.join(BASE, rel), encoding="utf-8",
                            errors="replace").read().splitlines()
            except OSError:
                continue
            for i, line in enumerate(text, 1):
                for pat in pats:
                    if re.search(pat, line, re.I):
                        rows.append({"file": rel, "line": i,
                                     "pattern": pat,
                                     "text": line.strip()[:150]})
                        break
        hits[label] = rows
        total += len(rows)
        print(f"  {label}: {len(rows)} surviving instance(s)")
        for r in rows[:4]:
            print(f"      {r['file']}:{r['line']}  {r['text'][:110]}")
        if len(rows) > 4:
            print(f"      ... and {len(rows) - 4} more")
    print(f"  TOTAL surviving instances to sweep: {total}")
    write_part("sweep", {"files_scanned": files, "total_instances": total,
                         "by_claim": {k: len(v) for k, v in hits.items()},
                         "instances": hits})
