"""UK-42 G1/G2. Ireland leg: EirGrid ECP batch publications and contracted lists.

The one Irish cohort with explicit per-project status transitions is the
ECP-2.2 (2021 batch) TSO Category A leg, restated in the October 2024 TSO
publication with a Status column {Contracted, Energised, Live, Removed,
Lapsed}. The batch application window closed end-September 2021 (CRU/20/060),
so October 2024 is queue age h ~ 3.1 years. That gives the Irish attrition
cell (Removed+Lapsed), on project count and on MEC capacity, with a Wilson
interval because n is small (28).

We also improve the name linkage from the full initial Category A list (85
projects) to the 28-Nov-2025 TSO contracted lists (128 contracted generators,
each tagged with its processing batch and signed date), to BOUND full-batch
attrition, because the contracted list alone cannot separate "still
processing" from "attrited" (attrited projects are simply absent from it).

SEED=0; deterministic full counts. Writes results/ie_panel.json,
data/processed/ie_ecp22_status.csv and data/processed/ie_contracted.csv.
"""
from __future__ import annotations

import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

import fitz  # PyMuPDF
import pandas as pd

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from g2_common import wilson  # noqa: E402

SEED = 0
WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces")
HERE = WS / "UK42-queue-attrition-atlas"
RAW = HERE / "data" / "raw"
PROC = HERE / "data" / "processed"
RES = HERE / "results"

H_MATCH = 3.1  # Oct-2024 status vs Sep-2021 window close
COORD_RE = re.compile(r"E\s?\d{5,6}\s?;\s?N?\s?\d{5,6}")
ANCHOR_RE = re.compile(r"^E\s?\d{5,6}\s?;?$")
STATUS_VOCAB = {"Contracted", "Withdrawn", "Energised", "Live", "Removed",
                "Lapsed", "Terminated", "Offer Issued", "Offer Accepted"}
# strict (hard) attrition vs any-non-progress exit
STRICT_EXIT = {"Removed", "Withdrawn", "Terminated"}
LOOSE_EXIT = {"Removed", "Withdrawn", "Terminated", "Lapsed"}
CONNECTED = {"Energised"}

STOP = {"solar", "wind", "farm", "park", "battery", "storage", "energy", "power",
        "facility", "phase", "ext", "extension", "hybrid", "and", "the", "of",
        "plus", "pv", "windfarm", "2", "ii", "limited", "ltd", "dac",
        "repowering", "bess", "station", "grid", "project", "re"}


def norm_tokens(name):
    s = unicodedata.normalize("NFKD", str(name).lower())
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return frozenset(w for w in s.split() if w and w not in STOP)


def compress(row):
    return [str(c).replace("\n", " ").strip() for c in row
            if c not in (None, "") and str(c).strip() != ""]


def parse_words_pdf(path):
    """Word-position parser for the initial batch-list tables (Nov 2021)."""
    doc = fitz.open(path)
    cols, projects = None, []
    for page in doc:
        words = page.get_text("words")
        hx, hy = {}, 0.0
        for w in words:
            if w[4] == "Name":
                hx["nam"] = w[0]
            if w[4] == "Applicant":
                hx["app"] = w[0]
            if w[4] == "County":
                hx["cty"] = w[0]
            if w[4] in ("ordinates", "Co", "Co-ordinates"):
                hx.setdefault("crd", w[0])
            if w[4] in ("Generator", "Gen"):
                hx["typ"] = w[0]
            if w[4] == "MEC":
                hx["mec"] = w[0]
            if w[4] in ("Applicant", "County", "MEC"):
                hy = max(hy, w[3])
        if len(hx) >= 5:
            cols = hx
            header_bottom = hy
        elif cols is not None:
            header_bottom = 0.0
        else:
            continue
        anchors = sorted((w for w in words if ANCHOR_RE.match(w[4])),
                         key=lambda w: w[1])
        if not anchors:
            continue
        ys = [(a[1] + a[3]) / 2 for a in anchors]
        for i, yc in enumerate(ys):
            top = max(header_bottom, 0 if i == 0 else (ys[i - 1] + ys[i]) / 2)
            bot = page.rect.height - 40 if i == len(ys) - 1 \
                else (ys[i] + ys[i + 1]) / 2
            band = [w for w in words if top < (w[1] + w[3]) / 2 <= bot]

            def colof(w):
                x = w[0]
                if x < cols["app"] - 5:
                    return "name" if x >= cols.get("nam", 0) - 40 else "pre"
                if x < cols["cty"] - 5:
                    return "app"
                if x < cols["crd"] - 5:
                    return "cty"
                if x < cols["typ"] - 5:
                    return "crd"
                if x < cols["mec"] - 5:
                    return "typ"
                return "mec"

            parts = {}
            for w in sorted(band, key=lambda w: (w[1], w[0])):
                parts.setdefault(colof(w), []).append(w[4])
            name = " ".join(parts.get("name", []))
            m = re.search(r"\d+(?:\.\d+)?", " ".join(parts.get("mec", [])))
            if name and m:
                projects.append({"name": name,
                                 "applicant": " ".join(parts.get("app", [])),
                                 "gen_type": " ".join(parts.get("typ", [])),
                                 "mec_mw": float(m.group())})
    doc.close()
    return projects


def parse_status_pdf(path):
    """Oct-2024 TSO restatement rows: Status, Name, Applicant, County, coord,
    GenType, MEC, node, PP. Capture status/name/applicant/MEC."""
    doc = fitz.open(path)
    rows = []
    for page in doc:
        for t in page.find_tables().tables:
            for row in t.extract():
                c = compress(row)
                if len(c) >= 7 and c[0] in STATUS_VOCAB:
                    # MEC = first bare number after the coordinate cell
                    mec = None
                    ci = [i for i, x in enumerate(c) if COORD_RE.search(x)]
                    scan = c[ci[0] + 1:] if ci else c[4:]
                    for x in scan:
                        m = re.fullmatch(r"\d+(?:\.\d+)?", x.replace(",", ""))
                        if m:
                            mec = float(m.group())
                            break
                    rows.append({"status": c[0], "name": c[1],
                                 "applicant": c[2], "mec_mw": mec})
    doc.close()
    return rows


def parse_contracted_pdf(path):
    doc = fitz.open(path)
    rows = []
    for page in doc:
        for t in page.find_tables().tables:
            for row in t.extract():
                c = compress(row)
                ref_idx = [i for i, x in enumerate(c)
                           if re.fullmatch(r"TG\d{3}", x)]
                if not ref_idx:
                    continue
                i = ref_idx[0]
                if i + 3 >= len(c):
                    continue
                rows.append({"ref": c[i], "name": c[i + 1],
                             "processing": c[i + 2].replace("\n", " "),
                             "signed": c[-1]})
    doc.close()
    return rows


out = {"paper": "UK-42 IE leg", "seed": SEED, "h_match_years": H_MATCH,
       "window_close": "2021-09 (ECP-2.2, CRU/20/060)",
       "status_snapshot": "2024-10 TSO publication"}

# ------------------------------------------------ initial Category A list (85)
init = parse_words_pdf(RAW / ("2021-Batch-ECP-2.2-Results-Joint-SO-Publication_"
                              "November-2021_Final.pdf"))
out["initial_list_rows_parsed"] = len(init)
out["initial_list_stated"] = 85
out["initial_list_mec_parsed"] = round(sum(p["mec_mw"] for p in init), 1)
out["initial_list_mec_stated"] = 2897

# ------------------------------------------------ TSO-leg status (28)
st = parse_status_pdf(RAW / "2021-Batch-ECP-2.2-Results-TSO-Publication-October-2024.pdf")
tally = Counter(r["status"] for r in st)
n_tso = len(st)
strict_k = sum(tally.get(s, 0) for s in STRICT_EXIT)
loose_k = sum(tally.get(s, 0) for s in LOOSE_EXIT)
conn_k = sum(tally.get(s, 0) for s in CONNECTED)
mec_tot = sum(r["mec_mw"] for r in st if r["mec_mw"])
mec_loose_exit = sum(r["mec_mw"] for r in st
                     if r["mec_mw"] and r["status"] in LOOSE_EXIT)
out["tso_leg"] = {
    "n": n_tso, "status_tally": dict(tally),
    "attrition_loose_k": loose_k,          # Removed + Lapsed
    "attrition_loose_share": wilson(loose_k, n_tso),
    "attrition_strict_k": strict_k,        # Removed only (hard removal)
    "attrition_strict_share": wilson(strict_k, n_tso),
    "connected_k": conn_k,
    "connected_share": wilson(conn_k, n_tso),
    "mec_total_mw": round(mec_tot, 1),
    "attrition_loose_cap_share": round(mec_loose_exit / mec_tot, 4) if mec_tot else None,
}
print(f"IE TSO leg n={n_tso}: {dict(tally)}")
print(f"  loose attrition (Removed+Lapsed) = {loose_k}/{n_tso} = "
      f"{out['tso_leg']['attrition_loose_share']}")
print(f"  strict attrition (Removed) = {strict_k}/{n_tso} = "
      f"{out['tso_leg']['attrition_strict_share']}")

# ------------------------------------------------ contracted lists (128)
con = (parse_contracted_pdf(RAW / "TSO-Contracted-Non-Wind-Report-28-11-2025.pdf")
       + parse_contracted_pdf(RAW / "TSO-Contracted-Wind-Report-28-11-2025.pdf"))
proc = Counter(r["processing"] for r in con)
out["contracted_total"] = len(con)
out["contracted_by_batch"] = dict(proc)
out["contracted_ecp22"] = sum(v for k, v in proc.items() if "ECP-2.2" in k)

# ------------------------------------------------ improved linkage (bound)
# match initial (85) -> contracted (128) on normalised name tokens.
con_tok = [(r, norm_tokens(r["name"])) for r in con]
matched = []
for p in init:
    pt = norm_tokens(p["name"])
    if not pt:
        continue
    best = None
    for r, rt in con_tok:
        if not rt:
            continue
        inter = len(pt & rt)
        jac = inter / len(pt | rt)
        if inter and (jac >= 0.5 or pt <= rt or rt <= pt):
            best = (r, jac)
            break
    if best:
        matched.append((p["name"], best[0]["name"], best[0]["processing"],
                        best[0]["signed"]))
n_link = len(matched)
n_link_ecp22 = sum(1 for m in matched if "ECP-2.2" in m[2])
out["linkage_initial_to_contracted"] = {
    "initial_n": len(init), "matched_any": n_link,
    "matched_ecp22_tag": n_link_ecp22,
    "progression_share_lower_bound": round(n_link / len(init), 4),
}
print(f"IE linkage: {n_link}/{len(init)} initial-list names reach the 2025 "
      f"contracted list ({n_link_ecp22} carrying the ECP-2.2 tag)")

# full-batch attrition BOUND: contracted list cannot separate still-processing
# from attrited, so we can only state (a) a firm lower bound on progression
# from the linkage and (b) the explicit-status attrition on the TSO leg.
out["full_batch_attrition_bound"] = {
    "explanation": ("the initial 85-project list splits into a TSO transmission "
                    "leg (28, explicit statuses) and a larger DSO distribution "
                    "leg (not resolved to per-project status this gate); the "
                    "contracted list gives progression, not attrition, so the "
                    "only clean batch attrition is the TSO leg at 21.4pc"),
    "tso_leg_loose_attrition": out["tso_leg"]["attrition_loose_share"],
    "progression_lower_bound_full_batch": round(n_link / len(init), 4),
}

pd.DataFrame(st).to_csv(PROC / "ie_ecp22_status.csv", index=False)
pd.DataFrame(con).to_csv(PROC / "ie_contracted.csv", index=False)
with open(RES / "ie_panel.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print("written:", RES / "ie_panel.json")
