"""UK-37: the repository-wide withdrawal sweep.

Protocol v2: "WITHDRAWAL IS A REPOSITORY-WIDE OPERATION. When a claim is
withdrawn, a script greps the entire workspace for its distinctive numbers and
phrases and reports every surviving instance."

What is withdrawn. The cross-country arm, Ireland against England and Wales,
was overturned three independent ways under adversarial protocol v2 (attacks
A1, A2 and A3, recorded in attacks/V2-RUN.md). Every claim resting on it is
withdrawn, together with the Irish funnel description that existed only to
support it, the composition-null bound that tested it, and the United States
LEVEL contrast, which attack A4 could not separate from a random relabelling
of states.

The distinctive NUMBERS are not typed here. They are harvested from the
artefacts that computed the withdrawn claims, so the register cannot drift
from the thing it withdraws. The distinctive PHRASES are listed, because a
phrase has no artefact to be read off.

Surfaces are classified. CLAIM-BEARING surfaces (the results file, the
manuscript, the response to reviewers, the figure script, the reference audit)
must carry no surviving instance. AUDIT-TRAIL surfaces (the attack register,
the run log, the withdrawn pipeline's own scripts and JSON) are expected to
carry them and are counted rather than cleaned, because they are the record.

Deterministic. Output: results/withdrawal_sweep.json, exit status non-zero if
any claim-bearing surface still carries a withdrawn claim.
"""

import json
import re
import sys
import zipfile
from pathlib import Path

WS = Path(__file__).resolve().parent.parent
RESULTS = WS / "results"

# ---------------------------------------------------------------- the register
# claim -> (artefact, json path to harvest, why withdrawn)
HARVEST = [
    ("W1 the England and Wales over Ireland dispossession-intensity ratio, at "
     "any perimeter, in any year",
     "perimeter_panel.json",
     [("part1_perimeter_crossing", "*", "*", "ew_over_ie"),
      ("part4_year_panel", "*", "#", "ew_over_ie"),
      ("part2_convention_grid_by_perimeter", "*", "*", "#", "ew_over_ie"),
      ("part5_least_favourable", "all_candidates", "*")],
     "A2 min-over-grid below 2.0 in 15 of 16 years and below 1.0 with both "
     "numerators above 30 events in 14 years; A3 between-regime dispersion "
     "below within-regime dispersion in 15 of 15 years"),
    ("W2 the same ratio as reported in the round-1 headline",
     "headline.json",
     [("named_gap_ew_over_ie", "*", "ew_over_ie_ratio"),
      ("ireland", "*", "per_1000_gt90"),
      ("england_wales", "*", "per_1000_arrears")],
     "same three attacks; the round-1 cell is one cell of the overturned "
     "surface"),
    ("W3 the matched-severity cells and their widening",
     "attack.json",
     [("attack1_severity_matching", "cells", "*", "*", "ew_over_ie")],
     "an algebraic identity in the two stock distributions, and in any case a "
     "cell of the withdrawn cross-country surface"),
    ("W4 the composition-null admissibility bound and its verdicts",
     "attack_composition_bound.json",
     [("*", "*", "*", "theta"), ("*", "*", "*", "theta_observed")],
     "it tests the composition confound on the withdrawn cross-country ratio; "
     "with the ratio withdrawn the bound has no claim to bound"),
    ("W5 the Irish funnel stages per 1,000 deep-arrears accounts",
     "support.json",
     [("s1_funnel_stage_matrix", "*", "ireland", "per_1000_gt90", "*")],
     "retained in the round-2 draft only to interpret the cross-country gap; "
     "Ireland now appears solely as a comparison that could not be identified"),
]

# HARD: a claim-bearing surface carrying one of these fails the sweep.
PHRASES_HARD = [
    "three mortgage enforcement systems",
    "three enforcement systems",
    "matched-severity dispossession wedge",
    "England and Wales over Ireland",
    "E&W/Ireland",
    "EW/Ireland",
    "dispossession intensity ratio",
    "order of magnitude",
    "at least 11.6",
    "least favourable defensible cut",
    "conduct-regulated perimeter",
    "post-Dunne",
    "reservoir",
    "saturated, not empty",
    "composition-null admissibility bound",
    "cross-country ratio",
    "the wedge",
    "in legal proceedings",
    "orders granted",
    "evictions per filing",
    "deep-arrears cases",
    "per 1,000 accounts more than 90 days past due",
]
# SOFT: permitted, because Ireland and Spain may be named as comparisons that
# could not be identified. Every occurrence is printed with its line so the
# context can be checked rather than assumed.
PHRASES_SOFT = ["Ireland", "Irish", "Spain", "Spanish", "Circuit Court",
                "Dunne", "Central Bank of Ireland"]

CLAIM_BEARING = [
    "RESULTS.md",
    "manuscript/MANUSCRIPT.md",
    "manuscript/response-to-reviewers.md",
    "code/9v_visual_abstract.py",
    "references/VERIFICATION.md",
]
STALE_BY_INSTRUCTION = ["manuscript/UK37.docx"]
SKIP_DIRS = {"__pycache__", ".git", "data"}
SCAN_SUFFIXES = {".md", ".py", ".txt", ".json", ".csv"}


def walk_json(node, path):
    """Yield leaf values at a wildcard path. '*' any key, '#' any list index."""
    if not path:
        yield node
        return
    head, rest = path[0], path[1:]
    if head == "#":
        if isinstance(node, list):
            for v in node:
                yield from walk_json(v, rest)
        return
    if not isinstance(node, dict):
        return
    if head == "*":
        for v in node.values():
            yield from walk_json(v, rest)
    elif head in node:
        yield from walk_json(node[head], rest)


def harvest_numbers():
    reg = {}
    for claim, artefact, paths, why in HARVEST:
        p = RESULTS / artefact
        if not p.exists():
            reg[claim] = {"artefact": artefact, "why": why, "numbers": [],
                          "note": "artefact absent"}
            continue
        doc = json.loads(p.read_text())
        vals = set()
        for path in paths:
            for v in walk_json(doc, list(path)):
                if isinstance(v, (int, float)) and 0.05 < abs(v) < 1e5:
                    vals.add(round(float(v), 2))
                elif isinstance(v, dict):
                    for x in v.values():
                        if isinstance(x, (int, float)) and 0.05 < abs(x) < 1e5:
                            vals.add(round(float(x), 2))
        reg[claim] = {"artefact": artefact, "why": why,
                      "numbers": sorted(vals)}
    return reg


def tokens_for(numbers):
    """Distinctive string forms of a harvested number.

    Two decimal places always, one decimal place only at ten or above. A
    one-decimal token below ten collides with section numbers and with the
    return's own band edges, which are structural rather than claim-bearing,
    so small values are caught by the phrase register instead.
    """
    toks = set()
    for v in numbers:
        if abs(v) < 1.0:
            continue
        toks.add(f"{v:.2f}")
        if abs(v) >= 10.0:
            toks.add(f"{v:.1f}")
    return toks


def read_text(p):
    if p.suffix == ".docx":
        try:
            with zipfile.ZipFile(p) as z:
                xml = z.read("word/document.xml").decode("utf-8", "replace")
            return re.sub(r"<[^>]+>", "", xml)
        except (OSError, KeyError, zipfile.BadZipFile):
            return ""
    try:
        return p.read_text(errors="replace")
    except OSError:
        return ""


def main():
    reg = harvest_numbers()
    all_tokens = set()
    for claim, r in reg.items():
        r["tokens"] = sorted(tokens_for(r["numbers"]))
        all_tokens |= set(r["tokens"])
    print("=" * 76)
    print("WITHDRAWAL REGISTER, numbers harvested from the artefacts that "
          "computed them")
    print("=" * 76)
    for claim, r in reg.items():
        print(f"  {claim}\n    artefact results/{r['artefact']}, "
              f"{len(r['numbers'])} distinct values, {len(r['tokens'])} "
              f"string tokens\n    reason: {r['why']}")

    targets = []
    for p in sorted(WS.rglob("*")):
        if not p.is_file():
            continue
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.suffix not in SCAN_SUFFIXES and p.suffix != ".docx":
            continue
        targets.append(p)

    hits = {"claim_bearing": {}, "stale_by_instruction": {}, "audit_trail": {}}
    for p in targets:
        rel = str(p.relative_to(WS))
        if rel == "code/13_withdrawal_sweep.py":
            continue
        text = read_text(p)
        if not text:
            continue
        found_num = sorted(t for t in all_tokens
                           if re.search(r"(?<![\d.])" + re.escape(t)
                                        + r"(?![\d])", text))
        found_hard = sorted(ph for ph in PHRASES_HARD
                            if ph.lower() in text.lower())
        soft = {}
        lines = text.splitlines()
        for ph in PHRASES_SOFT:
            where = [i + 1 for i, ln in enumerate(lines)
                     if ph.lower() in ln.lower()]
            if where:
                soft[ph] = where
        if not found_num and not found_hard and not soft:
            continue
        bucket = ("claim_bearing" if rel in CLAIM_BEARING
                  else "stale_by_instruction" if rel in STALE_BY_INSTRUCTION
                  else "audit_trail")
        hits[bucket][rel] = {"numbers": found_num[:40],
                             "n_numbers": len(found_num),
                             "hard_phrases": found_hard,
                             "soft_phrases": {k: v[:30] for k, v in soft.items()}}

    print("\n" + "=" * 76)
    print("SWEEP")
    print("=" * 76)
    for bucket in ["claim_bearing", "stale_by_instruction", "audit_trail"]:
        print(f"\n[{bucket}] {len(hits[bucket])} files carrying a withdrawn "
              f"number or phrase")
        for rel, h in sorted(hits[bucket].items()):
            print(f"  {rel}: {h['n_numbers']} numeric tokens "
                  f"{h['numbers'][:12]}{' ...' if h['n_numbers'] > 12 else ''}")
            if h["hard_phrases"]:
                print(f"      HARD phrases: {h['hard_phrases']}")
            if bucket == "claim_bearing" and h["soft_phrases"]:
                print("      soft (permitted, context printed): "
                      + "; ".join(f"{k} at lines {v}"
                                  for k, v in h["soft_phrases"].items()))

    clean = all(not h["numbers"] and not h["hard_phrases"]
                for h in hits["claim_bearing"].values())
    print(f"\nCLAIM-BEARING SURFACES CLEAN: {clean}")
    if hits["stale_by_instruction"]:
        print("STALE BY INSTRUCTION (not regenerated, flagged in RESULTS.md "
              "and in the response to reviewers): "
              + ", ".join(sorted(hits['stale_by_instruction'])))
    out = {"script": "13_withdrawal_sweep.py", "register": reg,
           "phrases_hard": PHRASES_HARD,
           "phrases_soft": PHRASES_SOFT, "n_files_scanned": len(targets),
           "hits": hits, "claim_bearing_clean": clean,
           "claim_bearing_surfaces": CLAIM_BEARING,
           "stale_by_instruction": STALE_BY_INSTRUCTION}
    with open(RESULTS / "withdrawal_sweep.json", "w") as f:
        json.dump(out, f, indent=1)
    print(f"written: {RESULTS / 'withdrawal_sweep.json'}")
    return 0 if clean else 1


if __name__ == "__main__":
    sys.exit(main())
