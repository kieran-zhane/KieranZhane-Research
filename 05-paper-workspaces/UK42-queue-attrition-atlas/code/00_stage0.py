"""UK-42 (INT-3) The Attrition Atlas. Stage-0 identification gate.

Five named checks on real downloaded data:
  (1) US: LBNL request-level compilation through 2025 loads; status counts and the
      2000-2020 cohort completion/withdrawal capacity rates reproduce the published
      headline (13 percent operational, 75 percent withdrawn, 10 percent active).
  (2) IE: EirGrid ECP batch publications parse at project level; batch list to
      later-status and contracted-list linkage demonstrated on real rows.
  (3) GB: UK-22 TEC snapshot panel loads; entry, exit and connection observable
      across snapshots.
  (4) Institutional coding table: drafted in SPEC.md (documented here as a flag).
  (5) Common estimand instantiated: one vintage-horizon cell per jurisdiction.

All numbers printed are computed from the raw files on disk. SEED=0 (no sampling
is actually needed; everything is a full count).
"""

import hashlib
import json
import re
import unicodedata
from pathlib import Path

import fitz  # PyMuPDF
import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces")
RAW = WS / "UK42-queue-attrition-atlas" / "data" / "raw"
RES = WS / "UK42-queue-attrition-atlas" / "results"
UK22 = WS / "UK22-zombie-queue" / "data" / "processed"

out = {"paper": "UK-42 (INT-3) The Attrition Atlas", "stage": "Stage-0 gate",
       "seed": SEED, "run_date": "2026-07-23", "checks": {}}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- manifest hashes
print("=" * 78)
print("RAW FILE INVENTORY (for MANIFEST.md)")
inv = []
for p in sorted(RAW.glob("*")):
    if p.name.startswith(".") or p.name == "MANIFEST.md":
        continue
    e = {"file": p.name, "bytes": p.stat().st_size, "sha256": sha256(p)}
    inv.append(e)
    print(f"  {e['bytes']:>10,}  {e['sha256'][:16]}...  {e['file']}")
out["raw_inventory"] = inv

# ================================================================ CHECK 1: US
print("=" * 78)
print("CHECK 1  US: LBNL complete interconnection-request dataset through 2025")
lbnl = pd.read_excel(RAW / "LBNL_Ix_Queue_Data_File_thru2025.xlsx",
                     sheet_name="03. Complete Queue Data", skiprows=1)
lbnl["mw_total"] = lbnl[["mw_1", "mw_2", "mw_3"]].sum(axis=1, min_count=1)
n_all = len(lbnl)
status_counts = lbnl["q_status"].value_counts()
status_gw = (lbnl.groupby("q_status")["mw_total"].sum() / 1000).round(1)
print(f"  request-level rows: {n_all:,}")
print("  counts by q_status:", status_counts.to_dict())
print("  capacity GW by q_status:", status_gw.to_dict())

# generation projects only, as in the Queued Up completion-rate convention
gen = lbnl[lbnl["project_type"].isin(["Generation"]) | lbnl["project_type"].isna()]
coh = gen[(gen["q_year"] >= 2000) & (gen["q_year"] <= 2020)].copy()
cap = coh.groupby("q_status")["mw_total"].sum()
cap_tot = cap.sum()
shares_cap = {k: round(float(v / cap_tot), 4) for k, v in cap.items()}
cnt = coh["q_status"].value_counts()
shares_cnt = {k: round(float(v / len(coh)), 4) for k, v in cnt.items()}
print(f"  2000-2020 entry cohort (Generation): {len(coh):,} requests, "
      f"{cap_tot/1000:,.0f} GW requested")
print("  capacity shares by end-2025:", shares_cap)
print("  project-count shares by end-2025:", shares_cnt)
pub = {"operational": 0.13, "withdrawn": 0.75, "active": 0.10}
dev = {k: round(abs(shares_cap.get(k, 0.0) - v), 3) for k, v in pub.items()}
print(f"  published Queued Up 2026 headline: {pub}; abs deviation: {dev}")
us_ok = all(v <= 0.03 for v in dev.values())
print(f"  reproduces published rates within 3pp: {us_ok}")
out["checks"]["1_us_lbnl"] = {
    "rows": int(n_all),
    "status_counts": {k: int(v) for k, v in status_counts.items()},
    "status_gw": {k: float(v) for k, v in status_gw.items()},
    "cohort_2000_2020_generation": {
        "n_requests": int(len(coh)),
        "gw_requested": round(float(cap_tot / 1000), 1),
        "capacity_shares": shares_cap,
        "count_shares": shares_cnt,
        "published_headline": pub,
        "abs_deviation": dev,
        "reproduces_within_3pp": bool(us_ok),
    },
}

# ================================================================ CHECK 2: IE
print("=" * 78)
print("CHECK 2  IE: EirGrid ECP batch publications and contracted lists")

COORD_RE = re.compile(r"E\s?\d{5,6}\s?;\s?N?\s?\d{5,6}")


def compress(row):
    return [str(c).replace("\n", " ").strip() for c in row
            if c not in (None, "") and str(c).strip() != ""]


def parse_batch_pdf(path):
    """Project rows located by the coordinate cell (E...; N...), fields taken
    relative to it: name at -3, applicant at -2, county at -1, type at +1,
    MEC at +2. Fragmented rows (multi-line names split off by the table
    detector) are merged with the preceding fragment. Also counts coordinate
    hits across all table cells as the parse-completeness denominator."""
    doc = fitz.open(path)
    projects, n_coord_hits = [], 0
    for page in doc:
        for t in page.find_tables().tables:
            buffer = []
            for row in t.extract():
                cells = compress(row)
                if not cells:
                    continue
                coord_idx = [i for i, c in enumerate(cells) if COORD_RE.search(c)]
                if not coord_idx:
                    buffer = cells if len(cells) <= 3 else []
                    continue
                n_coord_hits += 1
                i = coord_idx[0]
                if i < 3 and buffer:
                    cells = buffer + cells
                    i = [j for j, c in enumerate(cells) if COORD_RE.search(c)][0]
                buffer = []
                if i < 3 or i + 2 >= len(cells):
                    continue
                try:
                    mec = float(re.sub(r"[^\d.]", "", cells[i + 2]))
                except ValueError:
                    continue
                projects.append({"name": cells[i - 3], "applicant": cells[i - 2],
                                 "gen_type": cells[i + 1], "mec_mw": mec})
    doc.close()
    return projects, n_coord_hits


ANCHOR_RE = re.compile(r"^E\s?\d{5,6}\s?;?$")


def parse_words_pdf(path):
    """Word-position parser for the batch-list tables whose rows the table
    detector drops. Columns are cut at the x positions of the header words
    (Name of Facility, Applicant, County, Co ordinates, Generator Type, MEC);
    rows are bands around each coordinate anchor word (E......;). Header
    words are excluded by y-position."""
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
            top = max(header_bottom,
                      0 if i == 0 else (ys[i - 1] + ys[i]) / 2)
            bot = page.rect.height - 40 if i == len(ys) - 1 \
                else (ys[i] + ys[i + 1]) / 2
            band = [w for w in words
                    if top < (w[1] + w[3]) / 2 <= bot]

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


EAST_RE = re.compile(r"^\d{5,6}$")


def parse_easting_pdf(path):
    """ECP-2.5 format: separate Eastings and Northings numeric columns.
    Fields relative to the easting cell e: name at e-3, applicant at e-2,
    county at e-1, type at e+2, MEC at e+3."""
    doc = fitz.open(path)
    projects, n_pairs = [], 0
    for page in doc:
        for t in page.find_tables().tables:
            for row in t.extract():
                cells = compress(row)
                if len(cells) < 7:
                    continue
                pair = [i for i in range(len(cells) - 1)
                        if EAST_RE.match(cells[i]) and EAST_RE.match(cells[i + 1])]
                if not pair:
                    continue
                e = pair[0]
                if e < 3 or e + 3 >= len(cells):
                    continue
                n_pairs += 1
                try:
                    mec = float(re.sub(r"[^\d.]", "", cells[e + 3]))
                except ValueError:
                    continue
                projects.append({"name": cells[e - 3], "applicant": cells[e - 2],
                                 "gen_type": cells[e + 2], "mec_mw": mec})
    doc.close()
    return projects, n_pairs


def parse_summary_counts(path):
    """The per-type summary table (Generator Type, Total Applications,
    Total MEC) printed at the front of each batch publication."""
    doc = fitz.open(path)
    rows = {}
    for page in doc:
        for t in page.find_tables().tables:
            for row in t.extract():
                cells = compress(row)
                if len(cells) < 3:
                    continue
                try:
                    n = int(cells[1])
                except ValueError:
                    continue
                if n <= 0 or n > 500 or not re.match(r"^[A-Za-z]", cells[0]):
                    continue
                m = re.match(r"[\d,]+(?:\.\d+)?", cells[2].replace(",", ""))
                rows[cells[0]] = {"n": n,
                                  "mw": float(m.group()) if m else None}
    doc.close()
    return rows


def parse_status_pdf(path, status_vocab):
    """Rows of the later-publication format: Status, name, applicant, ..., MEC."""
    doc = fitz.open(path)
    rows, tallies = [], {}
    for page in doc:
        for t in page.find_tables().tables:
            for row in t.extract():
                cells = compress(row)
                if len(cells) >= 6 and cells[0] in status_vocab:
                    rows.append({"status": cells[0], "name": cells[1],
                                 "applicant": cells[2]})
                    tallies[cells[0]] = tallies.get(cells[0], 0) + 1
    doc.close()
    return rows, tallies


def parse_contracted_pdf(path):
    """Contracted report rows keyed on TSO ref TG###."""
    doc = fitz.open(path)
    rows = []
    for page in doc:
        for t in page.find_tables().tables:
            for row in t.extract():
                cells = compress(row)
                ref_idx = [i for i, c in enumerate(cells)
                           if re.fullmatch(r"TG\d{3}", c)]
                if not ref_idx:
                    continue
                i = ref_idx[0]
                if i + 3 >= len(cells):
                    continue
                rows.append({"ref": cells[i], "name": cells[i + 1],
                             "processing": cells[i + 2],
                             "signed": cells[-1]})
    doc.close()
    return rows


STOP = {"solar", "wind", "farm", "park", "battery", "storage", "energy", "power",
        "facility", "phase", "ext", "extension", "hybrid", "and", "the", "of",
        "plus", "pv", "windfarm", "2", "ii", "limited", "ltd", "dac", "repowering"}


def norm_tokens(name):
    s = unicodedata.normalize("NFKD", name.lower())
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return frozenset(w for w in s.split() if w and w not in STOP)


ecp22_pdf = RAW / ("2021-Batch-ECP-2.2-Results-Joint-SO-Publication_"
                   "November-2021_Final.pdf")
ecp22_tab, ecp22_coord_hits = parse_batch_pdf(ecp22_pdf)
ecp22_init = parse_words_pdf(ecp22_pdf)
ecp22_summary = parse_summary_counts(ecp22_pdf)
mec_sum = sum(p["mec_mw"] for p in ecp22_init)
print(f"  ECP-2.2 initial Category A list (Nov 2021): words-parser rows "
      f"{len(ecp22_init)} (table parser {len(ecp22_tab)}), stated list size "
      f"85, parsed MEC sum {mec_sum:,.1f} MW (stated total 2,897 MW)")
print(f"  ECP-2.2 summary table (type: n, MW): {ecp22_summary}")

# TSO-leg baseline (May 2022) and its 2024 restatement with per-project status
ecp22_tso0, ecp22_tso0_hits = parse_batch_pdf(
    RAW / "2021-Batch-ECP-2.2-Results-TSO-Publication_May-2022_Final.pdf")
print(f"  ECP-2.2 TSO-leg baseline list (May 2022): parsed rows "
      f"{len(ecp22_tso0)}, coordinate hits {ecp22_tso0_hits}")

STATUS_VOCAB = {"Contracted", "Withdrawn", "In Progress", "Processing",
                "Offer Issued", "Offer Accepted", "Connected", "Terminated",
                "Inactive", "Under Offer", "Energised", "Live", "Removed",
                "Lapsed"}
ecp22_2024_rows, ecp22_2024_tally = parse_status_pdf(
    RAW / "2021-Batch-ECP-2.2-Results-TSO-Publication-October-2024.pdf",
    STATUS_VOCAB)
print(f"  ECP-2.2 TSO publication (Oct 2024): {len(ecp22_2024_rows)} project rows "
      f"with explicit per-project Status; tally {ecp22_2024_tally}")

ecp23_pdf = RAW / ("2022-Batch-ECP-2.3-Results-Joint-SO-Publication_"
                   "June-2023_Final.pdf")
ecp23_tab, ecp23_coord_hits = parse_batch_pdf(ecp23_pdf)
ecp23_init = parse_words_pdf(ecp23_pdf) or ecp23_tab
ecp23_summary = parse_summary_counts(ecp23_pdf)
ecp25_init, ecp25_pairs = parse_easting_pdf(
    RAW / "2024-Batch-ECP-2.5-Results-JSO-Publication-January-2025.pdf")
ecp25_summary = parse_summary_counts(
    RAW / "2024-Batch-ECP-2.5-Results-JSO-Publication-January-2025.pdf")
print(f"  ECP-2.3 batch publication (Jun 2023): parsed rows {len(ecp23_init)}, "
      f"coordinate hits {ecp23_coord_hits}; summary {ecp23_summary}")
print(f"  ECP-2.5 batch publication (Jan 2025): parsed rows {len(ecp25_init)}, "
      f"easting-northing pairs {ecp25_pairs}; summary {ecp25_summary}")

con_nw = parse_contracted_pdf(RAW / "TSO-Contracted-Non-Wind-Report-28-11-2025.pdf")
con_w = parse_contracted_pdf(RAW / "TSO-Contracted-Wind-Report-28-11-2025.pdf")
contracted = con_nw + con_w
proc_tally = {}
for r in contracted:
    key = r["processing"].replace("\n", " ")
    proc_tally[key] = proc_tally.get(key, 0) + 1
print(f"  TSO contracted lists (28 Nov 2025): {len(con_nw)} non-wind + "
      f"{len(con_w)} wind = {len(contracted)} projects")
print(f"  contracted by processing batch: "
      f"{dict(sorted(proc_tally.items(), key=lambda x: -x[1]))}")

# linkage: ECP-2.2 initial list -> contracted list (name match)
con_tokens = [(r, norm_tokens(r["name"])) for r in contracted]
matches = []
for p in ecp22_init:
    pt = norm_tokens(p["name"])
    if not pt:
        continue
    for r, rt in con_tokens:
        if not rt:
            continue
        inter = len(pt & rt)
        if inter and (inter / len(pt | rt) >= 0.5 or pt <= rt or rt <= pt):
            matches.append((p["name"], r["name"], r["processing"], r["signed"]))
            break
n_m = len(matches)
n_m_22 = sum(1 for m in matches if "ECP-2.2" in m[2])
print(f"  linkage: {n_m} of {len(ecp22_init)} ECP-2.2 initial-list names match a "
      f"contracted-list entry ({n_m_22} carrying processing type ECP-2.2)")
for m in matches[:5]:
    print(f"    e.g. {m[0]!r} -> {m[1]!r} [{m[2]}, signed {m[3]}]")

withdraw_like = (ecp22_2024_tally.get("Removed", 0)
                 + ecp22_2024_tally.get("Lapsed", 0)
                 + ecp22_2024_tally.get("Withdrawn", 0))
ie_ok = (len(ecp22_init) >= 80  # words parser vs the stated 85
         and len(ecp22_tso0) >= 25
         and len(ecp22_2024_rows) >= 25
         and withdraw_like >= 1
         and len(contracted) >= 80 and n_m >= 10)
out["checks"]["2_ie_ecp"] = {
    "ecp22_initial_rows_words_parser": len(ecp22_init),
    "ecp22_initial_rows_table_parser": len(ecp22_tab),
    "ecp22_initial_stated_size": 85,
    "ecp22_initial_mec_mw_parsed": round(mec_sum, 1),
    "ecp22_initial_mec_mw_stated": 2897,
    "ecp22_summary_by_type": ecp22_summary,
    "ecp22_tso_baseline_may2022_rows": len(ecp22_tso0),
    "ecp22_oct2024_status_rows": len(ecp22_2024_rows),
    "ecp22_oct2024_status_tally": ecp22_2024_tally,
    "ecp23_rows_parsed": len(ecp23_init),
    "ecp23_summary_by_type": ecp23_summary,
    "ecp25_rows_parsed": len(ecp25_init), "ecp25_pairs": ecp25_pairs,
    "ecp25_summary_by_type": ecp25_summary,
    "tso_contracted_nonwind": len(con_nw), "tso_contracted_wind": len(con_w),
    "contracted_by_processing_batch": proc_tally,
    "ecp22_matched_to_contracted": n_m,
    "ecp22_matched_with_ecp22_tag": n_m_22,
    "transitions_recoverable": bool(ie_ok),
}
print(f"  IE status transitions recoverable at project level: {ie_ok}")

# ================================================================ CHECK 3: GB
print("=" * 78)
print("CHECK 3  GB: UK-22 TEC register snapshot panel (owned, complete)")
tec = pd.read_parquet(UK22 / "tec_panel.parquet")
snaps = sorted(tec["snapshot"].unique())
per_snap = tec.groupby("snapshot")["pid"].nunique()
print(f"  snapshots: {snaps}")
print(f"  projects per snapshot: {per_snap.to_dict()}")
first_seen = tec.groupby("pid")["snapshot"].min()
last_seen = tec.groupby("pid")["snapshot"].max()
ever_built = tec.assign(built=tec["status"].eq("Built")
                        | (tec["mw_connected"].fillna(0) > 0)) \
                .groupby("pid")["built"].any()
final = snaps[-1]
n_pids = len(first_seen)
print(f"  distinct projects across panel: {n_pids:,}")

gb_cohorts = {}
for s in snaps[:-1]:
    pids = first_seen[first_seen == s].index
    sub_last = last_seen.loc[pids]
    sub_built = ever_built.loc[pids]
    exited = ((sub_last != final) & ~sub_built).sum()
    built = sub_built.sum()
    still = ((sub_last == final) & ~sub_built).sum()
    gb_cohorts[str(s)] = {"n": int(len(pids)), "exited_not_built": int(exited),
                          "built": int(built), "still_queued": int(still)}
print("  first-seen cohorts -> outcome by final snapshot "
      f"({final}): exited-without-built / built / still queued")
for k, v in gb_cohorts.items():
    print(f"    {k}: n={v['n']:>5}  exited={v['exited_not_built']:>4}  "
          f"built={v['built']:>4}  still={v['still_queued']:>5}")
gb_ok = n_pids > 2000 and len(snaps) >= 5
out["checks"]["3_gb_uk22"] = {
    "snapshots": [str(s) for s in snaps],
    "projects_per_snapshot": {str(k): int(v) for k, v in per_snap.items()},
    "distinct_projects": int(n_pids),
    "first_seen_cohort_outcomes": gb_cohorts,
    "panel_loads_and_transitions_observable": bool(gb_ok),
}

# ================================================================ CHECK 4: coding table
print("=" * 78)
print("CHECK 4  Institutional coding table drafted in SPEC.md (GB pre/post Gate 2,")
print("         US Order 2003 serial vs Order 2023 clusters, IE ECP batches),")
print("         citing CRU/20/060, FERC Order No. 2023 and 2023-A, Ofgem TMO4+")
print("         decision, CUSC CMP434/435, LBNL codebook. Verification at G1/G3.")
out["checks"]["4_coding_table"] = {"drafted_in_spec": True,
                                   "verification_due": "G1/G3"}

# ================================================================ CHECK 5: estimand
print("=" * 78)
print("CHECK 5  Common estimand instantiated: horizon-limited cohort attrition")
print("  A_j(v,h) = share of vintage-v entered capacity/projects exited without")
print("  connection by queue age h; C_j(v,h) = share connected; active censored.")

cells = {}
# US cell: generation requests entering 2021, observed to end-2025 (h ~ 4.0-4.5 y)
us_c = gen[gen["q_year"] == 2021]
us_cap = us_c.groupby("q_status")["mw_total"].sum()
us_tot = float(us_cap.sum())
cells["US_v2021_h4.5"] = {
    "n": int(len(us_c)), "gw": round(us_tot / 1000, 1),
    "A_withdrawn_cap": round(float(us_cap.get("withdrawn", 0)) / us_tot, 4),
    "C_operational_cap": round(float(us_cap.get("operational", 0)) / us_tot, 4),
    "censored_active_cap": round(float(us_cap.get("active", 0)
                                       + us_cap.get("suspended", 0)) / us_tot, 4),
}
# IE cell: ECP-2.2 batch (window closed Sep 2021), TSO Category A leg, status
# at Oct 2024 (h ~ 3.1 y) from the published per-project Status column.
# Exit without connection = Removed or Lapsed; connection = Energised;
# Contracted and Live are censored (still in process, with the signed
# agreement as an observable intermediate milestone).
tal = ecp22_2024_tally
tso_n = sum(tal.values())
if tso_n:
    a_exit = tal.get("Removed", 0) + tal.get("Lapsed", 0) + tal.get("Withdrawn", 0)
    cells["IE_ECP22_TSOleg_h3.1"] = {
        "n": tso_n,
        "A_removed_lapsed_proj": round(a_exit / tso_n, 4),
        "C_energised_proj": round(tal.get("Energised", 0) / tso_n, 4),
        "censored_contracted_live_proj": round(
            (tal.get("Contracted", 0) + tal.get("Live", 0)) / tso_n, 4),
        "status_tally": tal,
    }
# GB cell: entrants first seen 2023-12-08 (entered Feb-Dec 2023), observed to
# final snapshot (h ~ 2.9 y)
s2 = str(snaps[1])
c = gb_cohorts[s2]
cells[f"GB_firstseen_{s2}_h2.9"] = {
    "n": c["n"],
    "A_exited_proj": round(c["exited_not_built"] / c["n"], 4) if c["n"] else None,
    "C_built_proj": round(c["built"] / c["n"], 4) if c["n"] else None,
    "censored_proj": round(c["still_queued"] / c["n"], 4) if c["n"] else None,
}
for k, v in cells.items():
    print(f"  {k}: {v}")
est_ok = len(cells) == 3 and all(v.get("n", 0) > 0 for v in cells.values())
print(f"  one real vintage-horizon cell per jurisdiction at h in [2.9, 4.5]: {est_ok}")
out["checks"]["5_estimand_cells"] = cells
out["checks"]["5_estimand_instantiated"] = bool(est_ok)

# ================================================================ verdict inputs
print("=" * 78)
gate = {"us": bool(us_ok), "ie": bool(ie_ok), "gb": bool(gb_ok),
        "coding_table": True, "estimand": bool(est_ok)}
print("GATE INPUTS:", gate)
out["gate_inputs"] = gate

RES.mkdir(parents=True, exist_ok=True)
with open(RES / "stage0.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print(f"written: {RES / 'stage0.json'}")
