"""A8. VERBATIM REGULATORY QUOTATION AT THE CITED ANCHOR. Targets C7."""
import json
import re
import time
import urllib.request

import fitz

import common as C

t0 = time.time()
URLS = {
    "2": "https://www.eba.europa.eu/sites/default/files/document_library/"
         "Publications/Reports/2023/1061483/Follow-up%20report%20on%20machine%20"
         "learning%20for%20IRB%20models.pdf",
    "3": "https://www.bankingsupervision.europa.eu/ecb/pub/pdf/"
         "ssm.supervisory_guide202507.en.pdf",
}
NAMES = {"2": "EBA/REP/2023/28", "3": "ECB Guide to Internal Models, July 2025"}


def norm(s):
    s = (s.replace("“", '"').replace("”", '"').replace("‘", "'")
          .replace("’", "'").replace("–", "-").replace("—", "-")
          .replace("­", "").replace("ﬁ", "fi").replace("ﬂ", "fl"))
    s = re.sub(r"-\s*\n\s*", "", s)
    return re.sub(r"\s+", " ", s).strip()


def get_pdf(doc_id):
    p = C.CACHE / f"{doc_id}.pdf"
    if not p.exists():
        req = urllib.request.Request(URLS[doc_id], headers={"User-Agent": "Mozilla/5.0"})
        p.write_bytes(urllib.request.urlopen(req, timeout=90).read())
    d = fitz.open(p)
    pages = [norm(pg.get_text()) for pg in d]
    return pages, norm(" ".join(pages))


def extract_clauses(md):
    """Quoted span immediately followed by a bracketed [2,...] or [3,...] cite."""
    txt = md.replace("“", '"').replace("”", '"')
    out = []
    for m in re.finditer(r'"([^"\n]{8,400})"\s*\[([23])([^\]]*)\]', txt):
        out.append({"clause": norm(m.group(1)), "doc": m.group(2),
                    "anchor": m.group(3).strip(" ,")})
    return out


def anchor_bits(anchor):
    pg = re.search(r"page\s+(\d+)", anchor)
    para = re.search(r"paragraph\s+(\d+)", anchor)
    sec = re.search(r"section\s+([\d.]+)", anchor)
    annex = re.search(r"Annex\s+([IVX]+)", anchor, re.I)
    return (int(pg.group(1)) if pg else None,
            para.group(1) if para else None,
            sec.group(1) if sec else None,
            annex.group(1) if annex else None)


def strip_footnote_markers(s):
    """DIAGNOSTIC ONLY: remove inline footnote superscripts glued to a word end."""
    return re.sub(r"(?<=[a-z])\d{1,3}(?=[ ,.;])", "", s)


def annex_span(full, annex):
    """Character span of the 'Annex <N>' HEADING (last heading-style match)."""
    head = r"Annex\s+%s\s*[-–—:]"
    tgt = [m.start() for m in re.finditer(head % annex, full)]
    if not tgt:
        return None
    s = tgt[-1]
    nxt = [m.start() for m in re.finditer(head % r"[IVX]+", full) if m.start() > s]
    return (s, min(nxt) if nxt else len(full))


def check(clause, doc, anchor, pages, full):
    found = clause in full
    ci = clause.lower() in full.lower()
    fullS = strip_footnote_markers(full)
    clauseS = strip_footnote_markers(clause)
    found_fn = clauseS in fullS
    pagesS = [strip_footnote_markers(p) for p in pages]
    hit_pages = [i + 1 for i, p in enumerate(pagesS) if clauseS in p]
    if not hit_pages:
        hit_pages = [i + 1 for i, p in enumerate(pagesS)
                     if clauseS.lower() in p.lower()]
    pg, para, sec, annex = anchor_bits(anchor)
    at_page = (pg in hit_pages) if (pg and hit_pages) else None
    para_ok = None
    if para and hit_pages:
        p = pagesS[hit_pages[0] - 1]
        i = p.lower().find(clauseS.lower())
        marks = re.findall(r"(?:^|\s)(\d{1,3})\.\s", p[:i])
        para_ok = bool(marks) and marks[-1] == para
    annex_ok = None
    if annex:
        sp = annex_span(fullS, annex)
        if sp:
            j = fullS.lower().find(clauseS.lower())
            annex_ok = bool(j >= 0 and sp[0] <= j < sp[1])
    # registered anchor = paragraph, section or annex (pages are a secondary aid)
    anchor_ok = para_ok if para_ok is not None else annex_ok
    return {"clause": clause[:120], "doc": NAMES[doc], "anchor": anchor,
            "found_verbatim": bool(found), "found_case_insensitive": bool(ci),
            "found_footnote_stripped": bool(found_fn),
            "pages_found": hit_pages[:5], "cited_page": pg,
            "at_cited_page": at_page, "cited_paragraph": para,
            "paragraph_marker_matches": para_ok,
            "cited_section": sec, "cited_annex": annex, "annex_ok": annex_ok,
            "at_cited_anchor": anchor_ok}


def main():
    md = (C.WS / "manuscript/MANUSCRIPT.md").read_text()
    clauses = extract_clauses(md)
    print(f"extracted {len(clauses)} quoted+cited clauses by regex")
    pdfs = {d: get_pdf(d) for d in URLS}
    res = {"n_clauses": len(clauses), "clauses": [],
           "sources": {d: {"name": NAMES[d], "url": URLS[d],
                           "pages": len(pdfs[d][0])} for d in URLS}}
    for c in clauses:
        pages, full = pdfs[c["doc"]]
        r = check(c["clause"], c["doc"], c["anchor"], pages, full)
        res["clauses"].append(r)
        print(f"  [{r['doc'][:3]}] found={r['found_verbatim']} "
              f"page(s)={r['pages_found']} cited={r['cited_page']} "
              f"at_anchor={r['at_cited_page']}/{r['paragraph_marker_matches']} "
              f":: {r['clause'][:70]}")

    # CONTROL 1 (claim FALSE): known-absent phrase attributed to the ECB Guide.
    pages, full = pdfs["3"]
    c1 = check("adequately explainable", "3", "section 9.7.2, paragraph 62, page 23",
               pages, full)
    res["control1_claim_false"] = c1
    res["control1_pass"] = not c1["found_verbatim"]
    # CONTROL 2 (claim TRUE): known-present phrase at its anchor.
    c2 = check("plausible and intuitive", "3", "section 9.7.2, paragraph 62, page 23",
               pages, full)
    res["control2_claim_true"] = c2
    res["control2_pass"] = bool(c2["found_verbatim"] and
                                (c2["at_cited_page"] or c2["paragraph_marker_matches"]))
    print(f"CTRL1 'adequately explainable' found={c1['found_verbatim']} "
          f"-> pass={res['control1_pass']}")
    print(f"CTRL2 'plausible and intuitive' found={c2['found_verbatim']} "
          f"pages={c2['pages_found']} cited={c2['cited_page']} "
          f"para_ok={c2['paragraph_marker_matches']} -> pass={res['control2_pass']}")
    res["admissible"] = bool(res["control1_pass"] and res["control2_pass"])

    if res["admissible"]:
        absent = [r for r in res["clauses"] if not r["found_verbatim"]]
        offanchor = [r for r in res["clauses"]
                     if r["found_verbatim"] and r["at_cited_anchor"] is False]
        badpage = [r for r in res["clauses"] if r["at_cited_page"] is False]
        res["n_absent"] = len(absent)
        res["n_off_anchor"] = len(offanchor)
        res["n_page_mismatch"] = len(badpage)
        res["absent_clauses"] = [r["clause"] for r in absent]
        res["absent_but_present_footnote_stripped"] = [
            r["clause"] for r in absent if r["found_footnote_stripped"]]
        res["page_mismatch"] = [
            {"clause": r["clause"][:60], "doc": r["doc"][:3],
             "cited_page": r["cited_page"], "pages_found": r["pages_found"]}
            for r in badpage]
        res["verdict"] = ("OVERTURNED" if absent
                          else ("WEAKENED" if offanchor else "SURVIVES"))
        # diagnostic, does not change the registered verdict
        res["diagnostic_verdict_footnote_stripped"] = (
            "OVERTURNED" if any(not r["found_footnote_stripped"]
                                for r in res["clauses"])
            else ("WEAKENED" if offanchor or badpage else "SURVIVES"))
        print(f"absent={len(absent)} off-anchor={len(offanchor)} "
              f"page-mismatch={len(badpage)}")
        print("A8 VERDICT:", res["verdict"],
              " diagnostic(footnote-stripped):",
              res["diagnostic_verdict_footnote_stripped"])
    else:
        res["verdict"] = "INADMISSIBLE"
        print("A8 INADMISSIBLE")
    (C.ATT / "out").mkdir(exist_ok=True)
    (C.ATT / "out" / "a8.json").write_text(json.dumps(res, indent=2, default=float))
    print(f"done {round(time.time()-t0,1)}s")


if __name__ == "__main__":
    main()
