"""A4. Manuscript against the results object.

Falsification condition (A4): the traceability claim ("every number in the text
traces to a named CSV in the analysis folder") is OVERTURNED if three or more
distinct numerals in the abstract, section 6 or section 7 fail to match any CSV
value to 0.01; WEAKENED if one or two fail. Separately the GBP 40.5 m headline
(withdrawn at repair 2026-08-07: it carried the halved B1610 unit and is
superseded by GBP 80.96 m; this script tests the Rev 3 text as run) is WEAKENED
if the unrounded sum differs from 40.5 by more than GBP 0.05 m.

Controls: a manuscript copy with exactly three numerals shifted by 0.1 (must flag
exactly those three, OVERTURNED); a synthetic text printed straight out of the
CSVs at the paper's own rounding (must flag zero, SURVIVES).
"""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pandas as pd

from common import ANL, ROOT, SEED, jdump

MS = ROOT / "manuscript" / "MANUSCRIPT.md"
NUM = re.compile(r"[-+]?\d{1,3}(?:,\d{3})*\.\d+")
XREF = re.compile(r"(section|table|figure|appendix|note|eq|equation)\s*$", re.I)
# The analysis CSVs already carry the manuscript's own units (GBPm, GBP_MWh,
# GWh, MW, *_pct, ratios), so the registered rule "match against every value in
# the analysis CSVs" is applied at scale 1, sign-insensitively.
SCALES = [1.0]


def sections(text: str) -> dict:
    lines = text.split("\n")
    idx = {}
    for i, ln in enumerate(lines):
        if ln.startswith("## Abstract"):
            idx["abstract"] = i
        elif ln.startswith("## Highlights"):
            idx["highlights"] = i
        elif ln.startswith("## 1. Introduction"):
            idx["intro"] = i
        elif ln.startswith("## 6. Results"):
            idx["s6"] = i
        elif ln.startswith("## 7. Implications"):
            idx["s7"] = i
        elif ln.startswith("## 8. Limitations"):
            idx["s8"] = i
    return {
        "abstract": "\n".join(lines[idx["abstract"]:idx["highlights"]]),
        "highlights": "\n".join(lines[idx["highlights"]:idx["intro"]]),
        "s6": "\n".join(lines[idx["s6"]:idx["s7"]]),
        "s7": "\n".join(lines[idx["s7"]:idx["s8"]]),
    }


def numerals(txt: str) -> list[tuple[str, str]]:
    out = []
    for m in NUM.finditer(txt):
        pre = txt[max(0, m.start() - 24):m.start()]
        if XREF.search(pre.strip()):
            continue
        tok = m.group(0)
        line_start = txt.rfind("\n", 0, m.start()) + 1
        if txt[line_start:line_start + 1] == "#":      # markdown heading number
            continue
        line_end = txt.find("\n", m.end())
        sent = txt[line_start:line_end if line_end > 0 else len(txt)][:180]
        out.append((tok, sent))
    return out


def csv_pool() -> np.ndarray:
    vals = []
    for f in sorted(ANL.glob("*.csv")):
        d = pd.read_csv(f)
        for c in d.columns:
            v = pd.to_numeric(d[c], errors="coerce").dropna()
            vals.append(v.to_numpy(dtype=float))
    return np.concatenate(vals)


def build_matcher(pool: np.ndarray):
    cache: dict[int, dict] = {}

    def rounded(d: int) -> dict:
        if d not in cache:
            s = set()
            for sc in SCALES:
                r = np.round(pool * sc, d)
                s.update(np.unique(r).tolist())
                s.update(np.unique(-r).tolist())
            cache[d] = s
        return cache[d]

    def match(tok: str) -> bool:
        x = float(tok.replace(",", "").replace("+", ""))
        d = min(len(tok.split(".")[-1]), 6)
        for dd in {d, 2}:
            if round(abs(x), dd) in rounded(dd) or round(x, dd) in rounded(dd):
                return True
        return False

    return match


def check(text_sections: dict, match) -> dict:
    unmatched, seen = [], set()
    for sec in ("abstract", "s6", "s7"):
        for tok, sent in numerals(text_sections[sec]):
            key = (sec, tok)
            if key in seen:
                continue
            seen.add(key)
            if not match(tok):
                unmatched.append(dict(section=sec, numeral=tok, sentence=sent.strip()))
    distinct = sorted({u["numeral"] for u in unmatched})
    n = len(distinct)
    v = "OVERTURNED" if n >= 3 else ("WEAKENED" if n >= 1 else "SURVIVES")
    return dict(n_checked=len(seen), n_unmatched_distinct=n, distinct=distinct,
                unmatched=unmatched, verdict=v)


def main() -> dict:
    text = MS.read_text()
    secs = sections(text)
    pool = csv_pool()
    match = build_matcher(pool)

    # ---- control, claim TRUE: text printed straight out of the CSVs ---------
    prem = pd.read_csv(ANL / "ar3_premium_by_plant.csv")
    cap = pd.read_csv(ANL / "capture_ratios.csv")
    lines = ["## 6. Results"]
    for _, r in prem.iterrows():
        lines.append(f"The premium was {r['premium_GBPm']:.2f} m at "
                     f"{r['capture_price_GBP_MWh']:.2f} against "
                     f"{r['gw_strike_nominal_GBP_MWh']:.2f}.")
    for _, r in cap.head(12).iterrows():
        lines.append(f"Capture ratio {r['capture_ratio']:.3f} on "
                     f"{r['capture_price_GBP_MWh']:.2f}.")
    synth = {"abstract": "## Abstract\n" + lines[1], "s6": "\n".join(lines),
             "s7": "## 7.\nNo numerals here."}
    ct = check(synth, match)

    # ---- control, claim FALSE: exactly three numerals shifted by 0.1 --------
    base = check(secs, match)
    base_set = {(u["section"], u["numeral"]) for u in base["unmatched"]}
    # deterministic choice: the first three distinct MATCHED decimal numerals in
    # the ABSTRACT, the section the register puts in scope and where the
    # headline lives.
    picked, shifted_secs = [], dict(secs)
    ab = secs["abstract"]
    for tok, _ in numerals(ab):
        if len(picked) == 3:
            break
        if match(tok) and tok not in picked:
            picked.append(tok)
    for tok in picked:
        d = len(tok.split(".")[-1])
        new = f"{float(tok.replace(',', '')) + 0.1:.{d}f}"
        ab = ab.replace(tok, new, 1)
    shifted_secs["abstract"] = ab
    cf = check(shifted_secs, match)
    cf_set = {(u["section"], u["numeral"]) for u in cf["unmatched"]}
    new_flags = sorted({t for _, t in (cf_set - base_set)})
    expected = sorted({f"{float(t.replace(',', '')) + 0.1:.{len(t.split('.')[-1])}f}"
                       for t in picked})
    ctl = dict(
        claim_false_shifted=picked, claim_false_expected_flags=expected,
        claim_false_new_flags=new_flags, claim_false_verdict=cf["verdict"],
        claim_false_pass=bool(cf["verdict"] == "OVERTURNED" and new_flags == expected),
        claim_true_n_checked=ct["n_checked"], claim_true_unmatched=ct["distinct"],
        claim_true_verdict=ct["verdict"],
        claim_true_pass=bool(ct["verdict"] == "SURVIVES"))
    admissible = bool(ctl["claim_false_pass"] and ctl["claim_true_pass"])
    out = dict(attack="A4", seed=SEED, controls=ctl, admissible=admissible)
    if not admissible:
        out["verdict"] = "INADMISSIBLE"
        return out

    # ---- real attack --------------------------------------------------------
    out.update(traceability=dict(n_checked=base["n_checked"],
                                 n_unmatched_distinct=base["n_unmatched_distinct"],
                                 distinct=base["distinct"],
                                 examples=base["unmatched"][:25]),
               verdict_traceability=base["verdict"])

    # the two named reads
    unrounded = float(prem["premium_GBPm"].sum())
    rounded_parts = float(prem["premium_GBPm"].round(1).sum())
    out["headline_sum"] = dict(unrounded_sum_GBPm=unrounded,
                               rounded_parts_sum_GBPm=rounded_parts,
                               stated=40.5, abs_diff=abs(unrounded - 40.5),
                               verdict="WEAKENED" if abs(unrounded - 40.5) > 0.05 else "SURVIVES")
    rs = pd.read_csv(ANL / "realized_strike_vs_reference.csv")
    ar2 = rs[(rs.get("Allocation_round", pd.Series(dtype=str)).astype(str).str.contains("Round 2"))
             & (rs["year"] == 2026)] if "year" in rs.columns else pd.DataFrame()
    out["ar2_h1_2026_gap"] = (ar2.to_dict("records") if len(ar2) else
                              "column layout differs; see realized_strike_vs_reference.csv")
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(jdump(main()), indent=1)[:7000])
