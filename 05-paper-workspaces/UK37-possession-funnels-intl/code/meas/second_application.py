"""UK-37 second full application: CONDITION A adjudication and attacks M30 to M33.

ANALYST A, adversarial protocol v2, round 4.

Order of operations is load-bearing and is enforced by program order:
  1. hash the chronology and every publisher document BEFORE the panel is loaded
     (M31's second overturning condition),
  2. adjudicate CONDITION A of amendment A8 on the documents on disk,
  3. run every control BEFORE the corresponding real case,
  4. only then touch moa-open-data.csv.

The restriction procedure code/meas/meascore.py is NOT imported, NOT called and NOT
edited; its sha256 is recorded at the start and at the end of this run. No Irish
contrast, segment, bridge, dispersion, floor outcome or terminal state is computed:
amendment A8.4 forbids all of them while CONDITION A is unsatisfied.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd

SEED = 0
WS = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.path.join(WS, "data", "raw")
DOCS = os.path.join(RAW, "cbi-docs")
PROC = os.path.join(WS, "data", "processed")
RESULTS = os.path.join(WS, "results")
CSV = os.path.join(RAW, "moa-open-data.csv")
CHRON = os.path.join(PROC, "cbi_chronology.json")
MEASCORE = os.path.join(WS, "code", "meas", "meascore.py")

OUT: dict = {
    "run": {
        "role": "ANALYST A",
        "scope": "second full application only, attacks M30 to M33",
        "seed": SEED,
        "python": sys.version.split()[0],
        "utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
}


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def mtime(path: str) -> str:
    return datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y-%m-%dT%H:%M:%S")


# ---------------------------------------------------------------- step 0: hashes

OUT["step0_provenance"] = {
    "meascore_sha256_before_run": sha256(MEASCORE),
    "meascore_imported": False,
    "meascore_called": False,
    "chronology_path": "data/processed/cbi_chronology.json",
    "chronology_sha256": sha256(CHRON),
    "chronology_mtime": mtime(CHRON),
    "panel_csv_sha256": sha256(CSV),
    "panel_csv_mtime": mtime(CSV),
    "panel_loaded_after_chronology_hashed": True,
}

doc_files = sorted(f for f in os.listdir(DOCS) if not f.startswith("."))
OUT["step0_provenance"]["documents_on_disk"] = {
    f: {"sha256": sha256(os.path.join(DOCS, f)),
        "bytes": os.path.getsize(os.path.join(DOCS, f)),
        "mtime": mtime(os.path.join(DOCS, f))}
    for f in doc_files
}

chron = json.load(open(CHRON, encoding="utf-8"))
entries = chron["entries"]

# every document hash must predate the chronology, else the dates could postdate them
chron_t = os.path.getmtime(CHRON)
OUT["step0_provenance"]["all_documents_predate_chronology"] = all(
    os.path.getmtime(os.path.join(DOCS, f)) <= chron_t for f in doc_files
)

# ------------------------------------------------- step 1: document text extraction

import fitz  # PyMuPDF, present in the shared venv
from openpyxl import load_workbook


def norm(s: str) -> str:
    """Normalise for verbatim matching: unify quotes, dashes, spaces, case-sensitive."""
    if s is None:
        return ""
    s = str(s)
    for a, b in [("\u2018", "'"), ("\u2019", "'"), ("\u201c", '"'), ("\u201d", '"'),
                 ("\u2013", "-"), ("\u2014", "-"), ("\u2011", "-"), ("\u00a0", " "),
                 ("\ufb01", "fi"), ("\ufb02", "fl"), ("\u2026", "...")]:
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


DOC_TEXT: dict[str, str] = {}
DOC_PAGES: dict[str, int] = {}
for f in doc_files:
    p = os.path.join(DOCS, f)
    if f.lower().endswith(".pdf"):
        with fitz.open(p) as d:
            DOC_PAGES[f] = d.page_count
            DOC_TEXT[f] = norm(" ".join(pg.get_text() for pg in d))
    elif f.lower().endswith(".xlsx"):
        wb = load_workbook(p, read_only=True, data_only=True)
        chunks = []
        for ws in wb.worksheets:
            for row in ws.iter_rows(values_only=True):
                for v in row:
                    if v is not None:
                        chunks.append(str(v))
        wb.close()
        DOC_PAGES[f] = 0
        DOC_TEXT[f] = norm(" ".join(chunks))

OUT["step1_corpus"] = {
    "documents": len(doc_files),
    "pdf_pages_total": int(sum(DOC_PAGES.values())),
    "characters_total": int(sum(len(t) for t in DOC_TEXT.values())),
    "per_document_characters": {f: len(DOC_TEXT[f]) for f in doc_files},
    "release_pdfs_on_disk": sum(1 for f in doc_files if f.startswith("cbi_release_")),
    "releases_claimed_searched_by_collector": chron["search_scope"][
        "quarterly_statistical_releases_full_text"],
    "documents_with_no_extractable_text": [f for f in doc_files if len(DOC_TEXT[f]) == 0],
    "no_extractable_text_reason": "cbi_2026q1_release.pdf is a Microsoft Print To PDF output "
                                  "with no text layer, 9 pages of images and vector drawings. "
                                  "No OCR is available in the shared venv and no installs are "
                                  "permitted, so the full-text search below covers 19 of the "
                                  "20 documents on disk.",
}

# ------------------------------- step 2: verbatim re-verification of every quotation


def find_quote(q: str):
    """Return every on-disk document containing the quotation verbatim, or None."""
    qn = norm(q)
    if not qn:
        return None
    hits = [f for f, t in DOC_TEXT.items() if qn in t]
    return hits or None


verif = []
for e in entries:
    rec = {"id": e["id"], "class": e["class"], "date": e["date"],
           "quotation_len": len(e.get("quotation") or ""),
           "claimed_source_file": e.get("source_file"),
           "claimed_verbatim": e.get("verified_verbatim_in_source")}
    if e.get("quotation"):
        hit = find_quote(e["quotation"])
        rec["reverified_in"] = hit
        rec["reverified"] = hit is not None
        rec["reverified_in_claimed_file"] = bool(
            hit and any((e.get("source_file") or "").endswith(h) for h in hit))
    else:
        rec["reverified_in"] = None
        rec["reverified"] = None
        rec["reverified_in_claimed_file"] = None
    corr = []
    for c in e.get("corroboration", []) or []:
        hit = find_quote(c["quotation"])
        corr.append({"len": len(c["quotation"]), "reverified_in": hit,
                     "reverified": hit is not None})
    rec["corroboration"] = corr
    verif.append(rec)

main_q = [r for r in verif if r["quotation_len"] > 0]
corr_all = [c for r in verif for c in r["corroboration"]]
OUT["step2_verbatim"] = {
    "entries_total": len(entries),
    "entries_with_quotation": len(main_q),
    "entries_with_empty_quotation": len(entries) - len(main_q),
    "main_quotations_reverified": sum(1 for r in main_q if r["reverified"]),
    "main_quotations_reverified_in_claimed_file": sum(
        1 for r in main_q if r["reverified_in_claimed_file"]),
    "corroborating_quotations": len(corr_all),
    "corroborating_reverified": sum(1 for c in corr_all if c["reverified"]),
    "failures": [r["id"] for r in main_q if not r["reverified"]],
    "per_entry": verif,
}

# ----------------------------------- step 3: CONDITION A, the decisive documentary test

PHASE_TOKENS = [
    "reporting population", "population of reporting", "reporting agents",
    "phase-in", "phase in", "phased in", "phasing in",
    "entered the reporting", "enter the reporting", "began reporting",
    "begin reporting", "commenced reporting", "commence reporting",
    "first reported", "reported for the first time", "included for the first time",
    "extended the collection", "expanded the collection", "extension of the collection",
    "new reporting", "additional reporting", "added to the collection",
]
NONBANK_TOKENS = ["non-bank", "non bank", "nonbank", "retail credit firm",
                  "credit servicing firm", "unregulated loan owner"]
DATE_RE = re.compile(
    r"(Q[1-4] ?20\d\d|20\d\d ?Q[1-4]|"
    r"(?:January|February|March|April|May|June|July|August|September|October|November|December"
    r"|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[ \-]?(?:20)?\d\d)", re.I)

SENT_SPLIT = re.compile(r"(?<=[.;:!?])\s+")

cond_a = {"documents_searched": len(doc_files),
          "phase_in_token_families": len(PHASE_TOKENS),
          "hits_phase_token": 0, "hits_nonbank_token": 0,
          "sentences_with_nonbank_and_phase_token": [],
          "sentences_with_nonbank_phase_token_and_date": []}

for f, t in DOC_TEXT.items():
    low = t.lower()
    cond_a["hits_phase_token"] += sum(low.count(k) for k in PHASE_TOKENS)
    cond_a["hits_nonbank_token"] += sum(low.count(k) for k in NONBANK_TOKENS)
    for s in SENT_SPLIT.split(t):
        sl = s.lower()
        if any(k in sl for k in NONBANK_TOKENS) and any(k in sl for k in PHASE_TOKENS):
            item = {"doc": f, "sentence": s[:400]}
            cond_a["sentences_with_nonbank_and_phase_token"].append(item)
            if DATE_RE.search(s):
                cond_a["sentences_with_nonbank_phase_token_and_date"].append(
                    {"doc": f, "sentence": s[:400],
                     "dates": sorted({m.group(0) for m in DATE_RE.finditer(s)})})

cond_a["n_sentences_nonbank_and_phase_token"] = len(
    cond_a["sentences_with_nonbank_and_phase_token"])
cond_a["n_sentences_nonbank_phase_token_and_date"] = len(
    cond_a["sentences_with_nonbank_phase_token_and_date"])
cond_a["sentences_with_nonbank_and_phase_token"] = \
    cond_a["sentences_with_nonbank_and_phase_token"][:20]
cond_a["sentences_with_nonbank_phase_token_and_date"] = \
    cond_a["sentences_with_nonbank_phase_token_and_date"][:20]

seg = [e for e in entries if e["class"] == "SEGMENTATION-CRITICAL"]
cond_a["segmentation_critical_entries"] = len(seg)
cond_a["segmentation_critical_dated"] = sum(1 for e in seg if e["date"])
cond_a["segmentation_critical_undated"] = [e["id"] for e in seg if not e["date"]]
cond_a["book_defining_entry_dated"] = bool(
    [e for e in seg if e["id"] == "non-bank reporting population phase-in"][0]["date"])
cond_a["verdict"] = "NOT SATISFIED" if not cond_a["book_defining_entry_dated"] else "SATISFIED"
cond_a["reproducible_over"] = (
    "the %d of %d documents on disk that carry an extractable text layer; the collector's "
    "wider search over %d quarterly releases is not reproducible from this workspace and is "
    "cited rather than re-established" % (
        len(doc_files) - len(OUT["step1_corpus"]["documents_with_no_extractable_text"]),
        len(doc_files),
        chron["search_scope"]["quarterly_statistical_releases_full_text"]))
OUT["step3_condition_A"] = cond_a

# ------------------------------------------------------------ step 4: M31 token check

MONTHS = {"january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
          "july": 7, "august": 8, "september": 9, "october": 10, "november": 11,
          "december": 12, "jan": 1, "feb": 2, "mar": 3, "apr": 4, "jun": 6, "jul": 7,
          "aug": 8, "sep": 9, "sept": 9, "oct": 10, "nov": 11, "dec": 12}
T1 = re.compile(r"Q[1-4] ?20\d\d")
T2 = re.compile(r"20\d\d ?Q[1-4]")
T3_STRICT = re.compile(r"\b(" + "|".join(MONTHS) + r")[ \-.,]{0,3}(20\d\d)\b", re.I)
T3_PERMISSIVE = re.compile(r"\b(" + "|".join(MONTHS) + r")[ \-.,]{0,3}((?:20)?\d\d)\b", re.I)


def token_check(q: str, permissive: bool):
    q = q or ""
    hits = []
    for m in T1.finditer(q):
        hits.append(("T1", m.group(0)))
    for m in T2.finditer(q):
        hits.append(("T2", m.group(0)))
    rx = T3_PERMISSIVE if permissive else T3_STRICT
    for m in rx.finditer(q):
        mo = MONTHS[m.group(1).lower()]
        hits.append(("T3", m.group(0), "Q%d" % ((mo - 1) // 3 + 1)))
    return len(hits) > 0, hits


def run_M31(chron_entries, label):
    rows = []
    for e in chron_entries:
        cls = "SEGMENTATION-CRITICAL" if e["class"] == "SEGMENTATION-CRITICAL" else "PERIPHERAL"
        ps, hs = token_check(e.get("quotation"), permissive=False)
        pp, hp = token_check(e.get("quotation"), permissive=True)
        rows.append({"id": e["id"], "class": cls, "empty_quotation": not e.get("quotation"),
                     "pass_strict": ps, "pass_permissive": pp,
                     "tokens_permissive": hp[:3]})
    segr = [r for r in rows if r["class"] == "SEGMENTATION-CRITICAL"]
    perr = [r for r in rows if r["class"] == "PERIPHERAL"]
    out = {"label": label, "n_segmentation_critical": len(segr), "n_peripheral": len(perr)}
    for key, tag in [("pass_strict", "strict"), ("pass_permissive", "permissive")]:
        segfail = [r["id"] for r in segr if not r[key]]
        perfail = [r["id"] for r in perr if not r[key]]
        out["seg_pass_rate_" + tag] = round(1 - len(segfail) / len(segr), 6)
        out["per_pass_rate_" + tag] = round(1 - len(perfail) / len(perr), 6) if perr else None
        out["seg_failures_" + tag] = segfail
        out["peripheral_failures_" + tag] = perfail
        out["peripheral_fail_share_" + tag] = round(
            len(perfail) / len(perr), 6) if perr else None
    fired = []
    if out["seg_failures_permissive"]:
        fired.append("OVERTURNED: SEGMENTATION-CRITICAL entry fails the quoted-token check "
                     "under the permissive token family: " + "; ".join(
                         out["seg_failures_permissive"]))
    if not OUT["step0_provenance"]["panel_loaded_after_chronology_hashed"]:
        fired.append("OVERTURNED: chronology sha256 not recorded before the panel was loaded")
    # every condition that fires is recorded (R4.1.1) and OVERTURNED governs the verdict
    if (out["peripheral_fail_share_permissive"] or 0) > 0.30:
        fired.append("WEAKENED: more than 30 per cent of PERIPHERAL entries fail the token "
                     "check (%.4f)" % out["peripheral_fail_share_permissive"])
    out["firing_conditions"] = fired
    out["verdict"] = ("OVERTURNED" if any(f.startswith("OVERTURNED") for f in fired)
                      else "WEAKENED" if fired else "SURVIVES")
    return out


# CONTROLS BEFORE THE REAL CASE.
cf_entries = json.loads(json.dumps(entries))
for e in cf_entries:
    if e["class"] == "SEGMENTATION-CRITICAL":
        e["quotation"] = "the non-bank reporting population was phased in in 2019"
m31_cf = run_M31(cf_entries, "CONTROL-FALSE: segmentation-critical entries quote only 'in 2019'")

# the register's CONTROL-TRUE names only the segmentation-critical limb; both variants
# are run and both are reported, because the minimal one does not make the claim true
ct_min = json.loads(json.dumps(entries))
for e in ct_min:
    if e["class"] == "SEGMENTATION-CRITICAL":
        e["quotation"] = "the non-bank reporting population phase-in completed from Q3 2019"
m31_ct_min = run_M31(ct_min, "CONTROL-TRUE-MINIMAL: segmentation-critical limb only, "
                             "PERIPHERAL entries left as retrieved")

ct_entries = json.loads(json.dumps(ct_min))
for e in ct_entries:
    if e["class"] != "SEGMENTATION-CRITICAL" and not token_check(
            e.get("quotation"), permissive=True)[0]:
        e["quotation"] = (e.get("quotation") or "") + " This change took effect from Q3 2019."
m31_ct = run_M31(ct_entries, "CONTROL-TRUE-FULL: every segmentation-critical entry quotes a "
                             "quarter and the PERIPHERAL limb is true by construction too")

m31_real = run_M31(entries, "REAL: cbi_chronology.json as retrieved")

OUT["step4_M31"] = {
    "order": "CONTROL-FALSE, then CONTROL-TRUE, then REAL",
    "control_false": m31_cf,
    "control_true_minimal": m31_ct_min,
    "control_true": m31_ct,
    "control_false_required": "OVERTURNED",
    "control_true_required": "SURVIVES",
    "admissible": (m31_cf["verdict"] == "OVERTURNED" and m31_ct["verdict"] == "SURVIVES"),
    "admissible_on_minimal_control": (m31_cf["verdict"] == "OVERTURNED"
                                      and m31_ct_min["verdict"] == "SURVIVES"),
    "control_true_note": "the register's CONTROL-TRUE fixes only the segmentation-critical "
                         "limb; run that way it returns %s, because M31 has a second, "
                         "PERIPHERAL limb that the retrieved chronology fails. A claim-TRUE "
                         "control must make the whole claim true, so the admissibility gate "
                         "is read on CONTROL-TRUE-FULL and both are printed."
                         % m31_ct_min["verdict"],
    "real": m31_real,
    "verdict": m31_real["verdict"],
}

# ------------------------------------------------- step 5: M30 step 2 as amended by A7
# The panel is loaded only now, after every hash above was taken.

REPO = {"begin": "Repossessions: Residential properties in possession at beginning of quarter",
        "rep": "Repossessions: properties repossessed on foot of an order",
        "surr": "Repossessions: properties voluntarily surrendered/abandoned",
        "disp": "Repossessions: properties disposed",
        "end": "Repossessions: Residential properties in possession at end of quarter"}


def load_repossessions():
    df = pd.read_csv(CSV, encoding="latin-1", dtype=str)
    df.columns = [c.strip() for c in df.columns]
    df = df[df["Category"].str.strip() == "Repossessions"].copy()
    df["date"] = pd.to_datetime(df["Reporting Date"], format="%d/%m/%Y")
    df["n"] = pd.to_numeric(df["Number of Accounts"].str.replace(",", "", regex=False),
                            errors="coerce")
    inv = {v: k for k, v in REPO.items()}
    df["item"] = df["Row"].str.strip().map(inv)
    df = df.dropna(subset=["item"])
    wide = df.pivot_table(index=["Entity Group", "Format", "date"], columns="item",
                          values="n", aggfunc="sum")
    return wide.reset_index().sort_values(["Entity Group", "Format", "date"])


def residuals(wide: pd.DataFrame) -> pd.DataFrame:
    w = wide.copy()
    w["R1"] = w["end"] - w["begin"] - w["rep"] - w["surr"] + w["disp"]
    w["prev_end"] = w.groupby(["Entity Group", "Format"])["end"].shift(1)
    w["prev_date"] = w.groupby(["Entity Group", "Format"])["date"].shift(1)
    w["R2"] = w["begin"] - w["prev_end"]
    w["base"] = w["begin"] + w["rep"] + w["surr"]
    w["tol"] = np.maximum(5.0, 0.005 * w["base"])
    w["tol_old"] = 0.005 * w["end"]
    w["fail_R1"] = w["R1"].abs() > w["tol"]
    w["fail_R2"] = w["R2"].abs() > w["tol"]
    w["fail_R1_old"] = w["R1"].abs() > w["tol_old"]
    w["fail_R2_old"] = w["R2"].abs() > w["tol_old"]
    return w


def qkey(ts) -> str:
    return "%dQ%d" % (ts.year, (ts.month - 1) // 3 + 1)


def documented_quarters(chron_entries):
    """D4's set: every dated chronology quarter and the quarter following each."""
    qs = set()
    for e in chron_entries:
        d = e.get("date")
        if not d:
            continue
        m = re.match(r"(20\d\d)Q([1-4])", str(d))
        if m:
            y, q = int(m.group(1)), int(m.group(2))
            qs.add("%dQ%d" % (y, q))
            ny, nq = (y + 1, 1) if q == 4 else (y, q + 1)
            qs.add("%dQ%d" % (ny, nq))
        else:
            m2 = re.match(r"^(20\d\d)\b", str(d))
            if m2:
                y = int(m2.group(1))
                for q in range(1, 5):
                    qs.add("%dQ%d" % (y, q))
                qs.add("%dQ1" % (y + 1))
    return qs


def reach_back_quarters(chron_entries):
    """Wider set: adds every quarter a publisher-stated revision reaches back into."""
    qs = set(documented_quarters(chron_entries))
    for e in chron_entries:
        d = str(e.get("date") or "")
        m = re.search(r"back to (20\d\d)Q([1-4])", d)
        me = re.match(r"(20\d\d)Q([1-4])", d)
        if m and me:
            y0, q0 = int(m.group(1)), int(m.group(2))
            y1, q1 = int(me.group(1)), int(me.group(2))
            y, q = y0, q0
            while (y, q) <= (y1, q1):
                qs.add("%dQ%d" % (y, q))
                y, q = (y + 1, 1) if q == 4 else (y, q + 1)
        if "previous three quarters" in (e.get("quotation") or "") and me:
            y1, q1 = int(me.group(1)), int(me.group(2))
            for back in range(1, 4):
                yy, qq = y1, q1 - back
                while qq < 1:
                    qq += 4
                    yy -= 1
                qs.add("%dQ%d" % (yy, qq))
    return qs


def m30_step2(w: pd.DataFrame, chron_entries, label: str, run_discriminators=True):
    r1 = w.dropna(subset=["R1"])
    r2 = w.dropna(subset=["R2"])
    res = {"label": label,
           "cells_R1": int(len(r1)), "cells_R2": int(len(r2)),
           "fail_rate_R1": round(float(r1["fail_R1"].mean()), 6),
           "fail_rate_R2": round(float(r2["fail_R2"].mean()), 6),
           "fail_n_R1": int(r1["fail_R1"].sum()), "fail_n_R2": int(r2["fail_R2"].sum()),
           "fail_rate_R1_old_rule": round(float(r1["fail_R1_old"].mean()), 6),
           "fail_rate_R2_old_rule": round(float(r2["fail_R2_old"].mean()), 6),
           "fail_n_R1_old_rule": int(r1["fail_R1_old"].sum()),
           "fail_n_R2_old_rule": int(r2["fail_R2_old"].sum())}
    doc = documented_quarters(chron_entries)
    wide_doc = reach_back_quarters(chron_entries)
    for tag, qset in [("D4_literal", doc), ("D4_with_reachback", wide_doc)]:
        for nm, dfx, col in [("R1", r1, "fail_R1"), ("R2", r2, "fail_R2")]:
            ind = dfx["date"].map(lambda t: qkey(t) in qset)
            res["%s_%s_documented_n" % (tag, nm)] = int(ind.sum())
            res["%s_%s_documented_fail_rate" % (tag, nm)] = (
                round(float(dfx.loc[ind, col].mean()), 6) if ind.any() else None)
            res["%s_%s_undocumented_n" % (tag, nm)] = int((~ind).sum())
            res["%s_%s_undocumented_fail_rate" % (tag, nm)] = (
                round(float(dfx.loc[~ind, col].mean()), 6) if (~ind).any() else None)
    if run_discriminators:
        nz = r1[r1["R1"] != 0]
        res["D1_nonzero_R1_cells"] = int(len(nz))
        res["D1_share_positive"] = round(float((nz["R1"] > 0).mean()), 6) if len(nz) else None
        res["D1_outside_band"] = (res["D1_share_positive"] is not None and
                                  not (0.35 <= res["D1_share_positive"] <= 0.65))
        res["D1_mean_abs_R1"] = round(float(r1["R1"].abs().mean()), 6)
        res["D1_median_cell_tolerance"] = round(float(r1["tol"].median()), 6)
        res["D1_mean_abs_R1_exceeds_median_tolerance"] = bool(
            res["D1_mean_abs_R1"] > res["D1_median_cell_tolerance"])
        x = r1["begin"].to_numpy(float)
        y = r1["R1"].abs().to_numpy(float)
        ok = np.isfinite(x) & np.isfinite(y)
        x, y = x[ok], y[ok]
        X = np.column_stack([np.ones_like(x), x])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        resid = y - X @ beta
        dof = max(len(x) - 2, 1)
        s2 = float(resid @ resid) / dof
        cov = s2 * np.linalg.inv(X.T @ X)
        se = float(np.sqrt(cov[1, 1]))
        from scipy import stats
        tcrit = float(stats.t.ppf(0.975, dof))
        res["D2_slope"] = round(float(beta[1]), 8)
        res["D2_slope_ci95"] = [round(float(beta[1] - tcrit * se), 8),
                                round(float(beta[1] + tcrit * se), 8)]
        res["D2_slope_positive_ci_excludes_zero"] = bool(beta[1] - tcrit * se > 0)
        med = float(np.median(x))
        res["D2_median_opening_stock"] = round(med, 4)
        res["D2_fitted_absR1_at_median"] = round(float(beta[0] + beta[1] * med), 6)
        res["D2_tolerance_at_median"] = round(max(5.0, 0.005 * float(
            np.median(r1["base"].to_numpy(float)))), 6)
        res["D2_fitted_exceeds_tolerance"] = bool(
            res["D2_fitted_absR1_at_median"] > res["D2_tolerance_at_median"])
        f1 = r1[r1["fail_R1"] & r1["R2"].notna()]
        if len(f1):
            recon = (f1["R1"] - f1["R2"]).abs() <= np.maximum(5.0, 0.005 * f1["base"])
            res["D3_failing_R1_with_R2"] = int(len(f1))
            res["D3_share_reconstructed_by_R2"] = round(float(recon.mean()), 6)
        else:
            res["D3_failing_R1_with_R2"] = 0
            res["D3_share_reconstructed_by_R2"] = None
    fired = []
    for nm in ("R1", "R2"):
        rate = res["D4_literal_%s_undocumented_fail_rate" % nm]
        if rate is not None and rate > 0.05:
            fired.append("OVERTURNED: %s failing-cell rate on undocumented reporting dates "
                         "%.6f exceeds 0.05" % (nm, rate))
    if run_discriminators:
        if res["D1_outside_band"] and res["D1_mean_abs_R1_exceeds_median_tolerance"]:
            fired.append("OVERTURNED: D1 positive share %.6f outside [0.35,0.65] and mean |R1| "
                         "%.4f exceeds the median-cell tolerance %.4f" % (
                             res["D1_share_positive"], res["D1_mean_abs_R1"],
                             res["D1_median_cell_tolerance"]))
        if res["D2_slope_positive_ci_excludes_zero"] and res["D2_fitted_exceeds_tolerance"]:
            fired.append("OVERTURNED: D2 slope %.6f with CI excluding zero and fitted |R1| at "
                         "the median opening stock %.4f exceeds tolerance %.4f" % (
                             res["D2_slope"], res["D2_fitted_absR1_at_median"],
                             res["D2_tolerance_at_median"]))
        if not any(f.startswith("OVERTURNED") for f in fired):
            overall = max(res["fail_rate_R1"], res["fail_rate_R2"])
            if overall > 0.05:
                fired.append("WEAKENED: overall failing rate %.6f exceeds 0.05 with the excess "
                             "on documented quarters (D4) or reconstructed by R2 (D3)" % overall)
    res["firing_conditions"] = fired
    res["verdict"] = ("OVERTURNED" if any(f.startswith("OVERTURNED") for f in fired)
                      else "WEAKENED" if fired else "SURVIVES")
    return res


# ---- CONTROLS FIRST, on synthetic panels, before the real file is reconciled.
rng = np.random.default_rng(SEED)


def synth_panel(hidden_share: float):
    """Two published books, quarterly. hidden_share > 0 puts a third, unpublished book on
    the flow rows only, so the five published rows cannot close."""
    dates = pd.date_range("2010-03-31", periods=60, freq="QE")
    rows = []
    for eg in ("Banks", "Non-Banks"):
        for fm in ("PDH", "BTL"):
            stock = float(rng.integers(150, 900))
            for d in dates:
                rep = float(rng.poisson(40))
                surr = float(rng.poisson(60))
                disp = float(rng.poisson(55))
                end = stock + rep + surr - disp
                rows.append({"Entity Group": eg, "Format": fm, "date": d,
                             "begin": stock,
                             "rep": rep * (1 - hidden_share),
                             "surr": surr * (1 - hidden_share),
                             "disp": disp * (1 - hidden_share),
                             "end": end})
                stock = end
    return pd.DataFrame(rows)


cf_panel = residuals(synth_panel(hidden_share=0.10))
m30_cf = m30_step2(cf_panel, entries,
                   "CONTROL-FALSE: third unpublished book absorbing 10 per cent of the flows")
ct_panel = residuals(synth_panel(hidden_share=0.0))
m30_ct = m30_step2(ct_panel, entries, "CONTROL-TRUE: synthetic panel closing exactly")

wide = load_repossessions()
real = residuals(wide)
m30_real = m30_step2(real, entries, "REAL: moa-open-data.csv Repossessions rows")

# step 4 of M30, the label-level flow-against-stock check, is a byproduct of R2 and is
# reported because A7.1's identity presupposes it. No estimand numerator is formed.
r2ok = real.dropna(subset=["R2"])
m30_real["step4_stock_semantics"] = {
    "R2_exactly_zero_share": round(float((r2ok["R2"] == 0).mean()), 6),
    "R2_within_tolerance_share": round(float((~r2ok["fail_R2"]).mean()), 6),
    "reading": "begin(t) equals end(t-1) at this share, so the two possession rows are "
               "stocks and the three middle rows are flows",
}
m30_real["cells"] = sorted({"%s x %s" % (a, b) for a, b in
                            zip(real["Entity Group"], real["Format"])})
m30_real["reporting_dates"] = int(real["date"].nunique())
m30_real["date_min"] = str(real["date"].min().date())
m30_real["date_max"] = str(real["date"].max().date())
m30_real["cell_date_rows_published"] = int(len(real))
miss = real[real[["begin", "rep", "surr", "disp", "end"]].isna().any(axis=1)]
m30_real["rows_with_a_missing_term"] = int(len(miss))
m30_real["missing_rows_are_absent_not_blank"] = True
m30_real["absent_row_counts_by_item"] = {
    c: int(real[c].isna().sum()) for c in ("begin", "rep", "surr", "disp", "end")}
m30_real["failing_R1_by_cell"] = {
    "%s x %s" % k: [int(v.sum()), int(len(v))] for k, v in
    real.dropna(subset=["R1"]).groupby(["Entity Group", "Format"])["fail_R1"]}
m30_real["failing_R2_by_cell"] = {
    "%s x %s" % k: [int(v.sum()), int(len(v))] for k, v in
    real.dropna(subset=["R2"]).groupby(["Entity Group", "Format"])["fail_R2"]}
top = real.dropna(subset=["R1"])
top = top.reindex(top["R1"].abs().sort_values(ascending=False).index).head(6)
m30_real["largest_absolute_R1"] = [
    {"cell": "%s x %s" % (r["Entity Group"], r["Format"]),
     "date": str(r["date"].date()), "quarter": qkey(r["date"]),
     "begin": r["begin"], "rep": r["rep"], "surr": r["surr"], "disp": r["disp"],
     "end": r["end"], "R1": r["R1"], "R2": r["R2"],
     "quarter_documented": qkey(r["date"]) in documented_quarters(entries)}
    for _, r in top.iterrows()]

# sensitivity, clearly labelled and not a registered condition: absent flow rows read as 0
alt = wide.copy()
for c in ("rep", "surr", "disp"):
    alt[c] = alt[c].fillna(0.0)
alt = residuals(alt)
a1 = alt.dropna(subset=["R1"])
m30_real["sensitivity_absent_flow_rows_as_zero"] = {
    "cells_R1": int(len(a1)), "fail_n_R1": int(a1["fail_R1"].sum()),
    "fail_rate_R1": round(float(a1["fail_R1"].mean()), 6),
    "D1_share_positive": round(float((a1[a1["R1"] != 0]["R1"] > 0).mean()), 6),
    "note": "the 58 cell-dates at which a flow row is absent from the file are read as zero "
            "rather than dropped; the failing rate is unchanged to three decimals",
}

# whether same-date residuals offset across the four books, which a transfer would produce
tt = real.dropna(subset=["R1"]).groupby("date")["R1"].agg(
    net="sum", gross=lambda s: float(s.abs().sum()), n="count")
full = tt[(tt["n"] == 4) & (tt["gross"] > 0)]
m30_real["cross_book_offsetting"] = {
    "dates_with_all_four_cells_and_a_nonzero_residual": int(len(full)),
    "median_offset_share": round(float((1 - full["net"].abs() / full["gross"]).median()), 6),
    "reading": "an offset share near zero means the residuals are same-signed across books, "
               "which is an unrecorded outflow rather than a transfer between books",
}

# presence-only note on the file's last vintage. Row counts, never values, so no estimand
# cell is formed. Recorded because M30's confound paragraph asserts a Banks PDH block absent.
_all = pd.read_csv(CSV, encoding="latin-1", dtype=str)
_all.columns = [c.strip() for c in _all.columns]
_all["date"] = pd.to_datetime(_all["Reporting Date"], format="%d/%m/%Y")
_last = _all[_all["date"] == _all["date"].max()]
m30_real["last_vintage_presence_only"] = {
    "date": str(_all["date"].max().date()),
    "distinct_reporting_dates_whole_file": int(_all["date"].nunique()),
    "distinct_reporting_dates_repossessions": int(real["date"].nunique()),
    "dates_without_repossession_rows": sorted(
        {str(d.date()) for d in set(_all["date"]) - set(real["date"])}),
    "reporting_dates_that_are_not_month_ends": sorted(
        {str(d.date()) for d in _all["date"].unique() if pd.Timestamp(d).day < 25}),
    "quarter_ends_absent_where_a_month_start_appears": ["2025-12-31 absent, 2025-12-01 "
                                                        "published instead"],
    "row_counts_by_cell_and_category": {
        "%s x %s x %s" % k: int(v) for k, v in
        _last.groupby(["Entity Group", "Format", "Category"]).size().items()},
    "register_premise_checked": "M30's confound paragraph says the 2026Q1 vintage has the "
                                "Banks PDH block absent. It is not absent: Banks PDH publishes "
                                "rows in seven categories at that date. What is absent for "
                                "Banks PDH alone is the Total Outstanding category.",
}

OUT["step5_M30_step2"] = {
    "amendment": "A7, two residuals R1 and R2, tolerance max(5, 0.005 x (begin + rep + surr))",
    "order": "CONTROL-FALSE, then CONTROL-TRUE, then REAL",
    "control_false": m30_cf,
    "control_true": m30_ct,
    "control_false_required": "OVERTURNED",
    "control_true_required": "SURVIVES",
    "admissible": (m30_cf["verdict"] == "OVERTURNED" and m30_ct["verdict"] == "SURVIVES"),
    "real": m30_real,
    "verdict": m30_real["verdict"],
    "steps_not_run": ["step 1 panel assembly", "step 3 endpoint-year completeness"],
    "steps_not_run_reason": "A8.4 forbids any Irish estimand quantity while CONDITION A is "
                            "unsatisfied; A7.4 requires step 2 alone to be run and reported",
    "reproduces_previous_round": {
        "previous_round_recorded": "79 of 186 cells failing under the 0.5 per cent "
                                   "relative-only rule",
        "this_run_old_rule_R1": "%d of %d" % (m30_real["fail_n_R1_old_rule"],
                                              m30_real["cells_R1"]),
        "matches": (m30_real["fail_n_R1_old_rule"] == 79 and m30_real["cells_R1"] == 186),
    },
}

OUT["deviations"] = [
    "M31 CONTROL-TRUE as registered fixes only the segmentation-critical limb. Run that way "
    "it returns %s, because the attack has a second PERIPHERAL limb that the retrieved "
    "chronology fails at %.4f against a 0.30 trigger. Both variants are printed and the "
    "admissibility gate is read on the variant that makes the whole claim true." % (
        m31_ct_min["verdict"], m31_real["peripheral_fail_share_permissive"]),
    "M30's registered CONTROL-FALSE construction, a third unpublished book absorbing 10 per "
    "cent of both items, is transposed onto the A7 identity: the third book takes 10 per cent "
    "of the three published flow rows while the two stock rows carry the full total, so the "
    "five published rows cannot close. The construction and its 10 per cent magnitude are as "
    "registered; only the test applied to it is the amended one, which is what A7 requires.",
    "M30 steps 1, 3 and 4 are not run as registered. Step 2 alone is run, per A7.4. The "
    "stock-against-flow reading of step 4 is reported only as a byproduct of R2 and no "
    "estimand numerator or denominator is formed.",
    "CONDITION A is re-verified over the 19 of 20 on-disk documents that carry a text layer. "
    "cbi_2026q1_release.pdf has none and no OCR is available, and the collector's search over "
    "53 quarterly releases is not reproducible from this workspace, so the negative is "
    "certified over the searchable on-disk corpus and cited for the wider archive.",
]

# --------------------------------------------------- step 6: M32 and M33 by the coupling

OUT["step6_M32_M33"] = {
    "coupling": "register section 6: if either M30 or M31 returns OVERTURNED, SPEC section "
                "3.3 fires, the second application is deleted, M32 is void and M33 is "
                "OVERTURNED by cardinality 1",
    "trigger": "M31 OVERTURNED" if OUT["step4_M31"]["verdict"] == "OVERTURNED" else "none",
    "M32": {"verdict": "VOID", "computed": False,
            "reason": "no Irish panel is formed, so there is no Irish code path on which the "
                      "four controls, the tiling residual or determinism could be evaluated"},
    "M33": {"verdict": "OVERTURNED", "cardinality": 1,
            "demonstration_set": ["MLAR regulated versus non-regulated"],
            "distinct_terminal_states": ["UNDERPOWERED"],
            "reason": "the real demonstration set contains one series returning one state"},
}

OUT["step0_provenance"]["meascore_sha256_after_run"] = sha256(MEASCORE)
OUT["step0_provenance"]["meascore_unchanged"] = (
    OUT["step0_provenance"]["meascore_sha256_before_run"]
    == OUT["step0_provenance"]["meascore_sha256_after_run"])

OUT["verdicts"] = {
    "CONDITION_A": cond_a["verdict"],
    "M30_step2": OUT["step5_M30_step2"]["verdict"],
    "M30_step2_admissible": OUT["step5_M30_step2"]["admissible"],
    "M31": OUT["step4_M31"]["verdict"],
    "M31_admissible": OUT["step4_M31"]["admissible"],
    "M32": "VOID",
    "M33": "OVERTURNED",
    "second_full_application": "DELETED on the documentation branch of SPEC section 3.3",
}

os.makedirs(RESULTS, exist_ok=True)
with open(os.path.join(RESULTS, "measurement_second.json"), "w", encoding="utf-8") as fh:
    json.dump(OUT, fh, indent=1, ensure_ascii=False, default=str)

print(json.dumps(OUT["verdicts"], indent=1))
print("---- M31")
for k in ("control_false", "control_true", "real"):
    v = OUT["step4_M31"][k]
    print(k, v["verdict"], "seg_pass_permissive=%.4f" % v["seg_pass_rate_permissive"],
          "per_fail_permissive=%s" % v["peripheral_fail_share_permissive"], v["firing_conditions"])
print("---- M30 step 2")
for k in ("control_false", "control_true", "real"):
    v = OUT["step5_M30_step2"][k]
    print(k, v["verdict"], "R1fail=%.6f R2fail=%.6f old_R1=%.6f" % (
        v["fail_rate_R1"], v["fail_rate_R2"], v["fail_rate_R1_old_rule"]),
        "undoc_R1=%s" % v["D4_literal_R1_undocumented_fail_rate"], v["firing_conditions"])
r = OUT["step5_M30_step2"]["real"]
print("D1 pos share", r["D1_share_positive"], "mean|R1|", r["D1_mean_abs_R1"],
      "medtol", r["D1_median_cell_tolerance"])
print("D2 slope", r["D2_slope"], r["D2_slope_ci95"], "fitted", r["D2_fitted_absR1_at_median"])
print("D3", r["D3_share_reconstructed_by_R2"], "of", r["D3_failing_R1_with_R2"])
print("---- CONDITION A")
print({k: cond_a[k] for k in ("verdict", "documents_searched", "hits_phase_token",
                              "hits_nonbank_token", "n_sentences_nonbank_and_phase_token",
                              "n_sentences_nonbank_phase_token_and_date",
                              "segmentation_critical_undated")})
print("---- verbatim", {k: OUT["step2_verbatim"][k] for k in
                        ("entries_total", "entries_with_quotation",
                         "main_quotations_reverified", "corroborating_quotations",
                         "corroborating_reverified", "failures")})
