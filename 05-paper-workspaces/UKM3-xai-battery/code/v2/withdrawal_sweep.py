"""withdrawal_sweep.py -- repository-wide grep for the numbers and phrases of
every claim this run overturned or left untested (protocol v2, rule 5).
"""
import json
import re
import subprocess
import sys

import common as C

TARGETS = {
    "C1 sigma multiples": ["about eighteen", "eighteen bootstrap standard",
                           "about two", "only about two", "17.9", "0.943"],
    "C1 two raw drops": ["0.429", "0.420", "0.180", "0.187", "0.266", "0.254"],
    "C2 pooled matched range": ["0.125 to 0.253", "threshold-independent collapse",
                                "33 to 44"],
    "C3 one in seven": ["one in seven", "different principal reason"],
    "C6 same applicants": ["forced to decline the same applicants",
                           "the same applicants as the calm-era"],
    "C7 verbatim anchor": ["verbatim, page-anchored", "page-anchored sentence",
                           "hyperparameters selected and the randomness"],
    "U1 superlative": ["axis least covered", "least covered as a supervisory"],
}
FILES = ["manuscript/MANUSCRIPT.md", "RESULTS.md", "manuscript/DRAFT-STATUS.md",
         "manuscript/response-to-reviewers.md", "manuscript/cover-letter.md",
         "code/battery_spec.md", "code/BUILD-STATUS.md", "code/README.md",
         "code/make_temporal_figures.py", "code/make_visual_abstract.py",
         "SPEC.md"]


def docx_text():
    import zipfile
    p = C.WS / "manuscript/UKM3.docx"
    if not p.exists():
        return ""
    with zipfile.ZipFile(p) as z:
        xml = z.read("word/document.xml").decode("utf8", "ignore")
    return re.sub(r"<[^>]+>", "", xml)


def main():
    out = {}
    dx = docx_text()
    for label, pats in TARGETS.items():
        hits = {}
        for pat in pats:
            n = 0
            for f in FILES:
                p = C.WS / f
                if not p.exists():
                    continue
                c = p.read_text(errors="ignore").count(pat)
                if c:
                    hits.setdefault(pat, {})[f] = c
                    n += c
            d = dx.count(pat)
            if d:
                hits.setdefault(pat, {})["manuscript/UKM3.docx"] = d
        out[label] = hits
    (C.ATT / "out").mkdir(exist_ok=True)
    (C.ATT / "out" / "withdrawal_sweep.json").write_text(
        json.dumps(out, indent=2))
    for label, hits in out.items():
        tot = sum(sum(v.values()) for v in hits.values())
        files = sorted({f for v in hits.values() for f in v})
        print(f"{label}: {tot} surviving instances across {len(files)} files")
        for f in files:
            print(f"    {f}")


if __name__ == "__main__":
    main()
