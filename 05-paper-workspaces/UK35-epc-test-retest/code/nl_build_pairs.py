"""UK-35: rebuild the Dutch repeat-pair panel from the captured mutation archive,
for any date range, against any complete-file baseline.

WHY THIS EXISTS. The paper's Dutch leg was built by `09_nl_mutation_pairs.py`
from a one-off pull into the paper's own `data/raw/ep-online-mutaties/`. That pull
is not repeatable: EP-Online retains roughly thirty days of daily mutation files
and then discards them, so re-running the one-off fetch on any later date returns
a different and shorter set of days. What is repeatable is the archive. A daily
GitHub Actions capture (`_shared-infrastructure/code/capture_ep_online.py`) writes
every retained day to
`_shared-infrastructure/data/snapshots/ep_online/mutations/YYYY/YYYY-MM-DD.zip`
with a sha256 in `MANIFEST.jsonl`, and that archive only grows. This script reads
the archive rather than the paper's raw directory, so the published window can be
rebuilt from an auditable, checksummed store, and any longer window can be built
from the same code as the archive extends.

WHAT IT DOES. Selects the captured mutation zips whose file date falls in
[--from, --to], parses them in mutation-sequence order, loads the complete-file
baseline for the keys those files touch, drops every event at or below the
baseline's own LaatstVerwerkteMutatievolgnummer (the alignment correction, see
below), replays the remainder, and emits the same-dwelling repeat-pair panel plus
the restriction ladder with counts, disagreement rates and Wilson 95 per cent
intervals at each rung.

BASELINE ALIGNMENT, LOAD-BEARING. The complete file's second metadata line carries
the last mutation sequence number already folded into it. The retained feed always
begins with the previous month's final file, whose records the complete file has
therefore already absorbed; replaying them re-adds certificates the baseline
already holds and manufactures spurious self-pairs that are agreements by
construction. Filtering on the register's own high-water mark is what makes the
replay correct, and it is applied by default whatever date range is asked for, so
a range that includes the anchor day gives the same answer as one that does not.
`--replay-all` disables the filter and reproduces the pre-correction figures; it
is a diagnostic and nothing in the paper uses it.

REPRODUCTION. `--verify` checks the rebuild against the figures published in
`RESULTS.md` and `results/nl_mutation_pairs.json`, rung by rung, and against the
superseded pre-correction ladder under `--replay-all`. Any mismatch is reported
and the script exits non-zero; it never adjusts a target.

BASELINE FETCH. The baseline complete file is read from disk. It is fetched only
if it is absent and `--fetch-baseline` is passed, in which case the API key is
read from EP_ONLINE_KEY or `.secrets/ep_online_key`. The key is never printed,
never written to any output and never appears in this file.

SEED=0, deterministic; no sampling anywhere. Pure function of the archive zips and
the baseline file.

Usage:
    python nl_build_pairs.py                       # the published window
    python nl_build_pairs.py --verify              # and check every published figure
    python nl_build_pairs.py --from 2026-07-01 --to 2026-12-31
    python nl_build_pairs.py --replay-all --verify # the superseded diagnostic
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import os
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from datetime import date, datetime, timedelta, timezone

SEED = 0

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
WS = os.path.dirname(PAPER)
ROOT = os.path.dirname(WS)

ARCHIVE = os.path.join(WS, "_shared-infrastructure", "data", "snapshots",
                       "ep_online", "mutations")
BASELINE = os.path.join(WS, "UK36-label-credit-gradient", "data", "raw",
                        "ep-online", "v20260701_v4_csv.zip")

API = "https://public.ep-online.nl/api/v5"
UA = "KieranZhane-Research/1.0 (PhD research rebuild; contact kieranzhane@gmail.com)"

NS = "{http://schemas.ep-online.nl/EpbdExportTypesV4}"
NS_SET = "{http://schemas.ep-online.nl/EpbdMutatiesetV4}"

BANDS = ["A+++++", "A++++", "A+++", "A++", "A+", "A", "B", "C", "D", "E", "F", "G"]
RANK = {b: i for i, b in enumerate(BANDS)}

# fields carried for both sides of a pair
COLS = ["Opnamedatum", "Registratiedatum", "Status", "Berekeningstype", "Gebouwklasse",
        "Gebouwtype", "Gebouwsubtype", "Bouwjaar", "GebruiksoppervlakteThermischeZone",
        "Energieklasse", "Postcode", "SoortOpname"]
# XML element names differ from the CSV column names for two fields
XML_NAME = {
    "SoortOpname": "Soort_opname",
    "GebruiksoppervlakteThermischeZone": "Gebruiksoppervlakte_thermische_zone",
}

# The published window: the whole of Dutch repeat-pair history that existed when
# the paper was built, and the window every published Dutch figure rests on.
PUBLISHED_FROM, PUBLISHED_TO = "2026-07-01", "2026-07-29"

# The published figures, from results/nl_mutation_pairs.json and RESULTS.md.
# Rates and interval bounds are proportions rounded to six decimals, exactly as
# the results file stores them. These are targets and are never adjusted.
PUBLISHED = {
    "supersession_pairs": 41288,
    "mutation_records": 129908,
    "baseline_last_processed_volgnummer": 19743253,
    "volgnummer_gaps": 0,
    "ladder": [
        ("all pairs", 39613, 32919, 0.698382, 0.693843, 0.702882),
        ("short interval 1-730d", 3418, 3109, 0.673201, 0.657289, 0.688723),
        ("+ same building class", 3401, 3092, 0.671861, 0.655895, 0.687440),
        ("+ within method", 676, 590, 0.383136, 0.347247, 0.420346),
        ("+ characteristics identical", 443, 403, 0.275395, 0.235862, 0.318790),
        ("+ both existing stock", 350, 336, 0.274286, 0.230185, 0.323287),
    ],
}

# The SUPERSEDED pre-correction ladder, produced by an unfiltered replay that
# included the anchor day the baseline had already absorbed. Retained under
# `anchor_contamination_diagnostic` in results/nl_mutation_pairs.json and still
# quoted in some working notes. Nothing in the paper uses these figures; they are
# checked here only so that the size and shape of the error stays on the record.
SUPERSEDED = {
    "supersession_pairs": 45837,
    "ladder": [
        ("all pairs", 44128, 36979, 0.631889, 0.627378, 0.636377),
        ("short interval 1-730d", 3458, 3140, 0.672643, 0.656819, 0.688084),
        ("+ same building class", 3441, 3123, 0.671316, 0.655438, 0.686813),
        ("+ within method", 703, 608, 0.388336, 0.353008, 0.424877),
        ("+ characteristics identical", 458, 411, 0.277293, 0.238276, 0.320014),
        ("+ both existing stock", 361, 343, 0.268698, 0.225582, 0.316685),
    ],
}


# ---------------------------------------------------------------- helpers ----
def to_date(s):
    if not s or len(s) != 8 or not s.isdigit():
        return None
    try:
        return date(int(s[:4]), int(s[4:6]), int(s[6:8]))
    except ValueError:
        return None


def norm_area(s):
    """Normalise the thermal-zone floor area: CSV uses a decimal comma, XML a point."""
    if not s:
        return ""
    try:
        return f"{float(s.replace(',', '.')):.2f}"
    except ValueError:
        return s


def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return (None, None)
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round((c - h) / d, 6), round((c + h) / d, 6))


def obj_key_csv(row):
    for f in ("BAGVerblijfsobjectID", "BAGLigplaatsID", "BAGStandplaatsID"):
        v = row.get(f)
        if v:
            return v
    return ""


def obj_key_xml(cert):
    for f in ("BAGVerblijfsobjectID", "BAGLigplaatsID", "BAGStandplaatsID"):
        e = cert.find(NS + f)
        if e is not None and e.text:
            return e.text.strip()
    return ""


def sha256_of(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(chunk), b""):
            h.update(blk)
    return h.hexdigest()


def daterange(a: date, b: date):
    d = a
    while d <= b:
        yield d
        d += timedelta(days=1)


# ------------------------------------------------------- baseline fetching ---
def read_key() -> str:
    """Read the EP-Online key. Never printed, never stored, never logged."""
    env = os.environ.get("EP_ONLINE_KEY", "").strip()
    if env:
        return env
    f = os.path.join(ROOT, ".secrets", "ep_online_key")
    if os.path.exists(f):
        with open(f) as fh:
            k = fh.read().strip()
        if k:
            return k
    raise SystemExit(
        "ERROR: no EP-Online API key. Set EP_ONLINE_KEY or create "
        ".secrets/ep_online_key. The key is needed only to fetch a missing baseline."
    )


def fetch_baseline(dest: str) -> None:
    """Fetch the current complete file. Only ever called with --fetch-baseline.

    Note the register publishes ONE complete file, the current month's. An older
    baseline cannot be requested, so a rebuild of a historical window needs the
    baseline that was captured at the time; this path exists for the forward case,
    where the archive has outrun the baseline on disk.
    """
    key = read_key()
    req = urllib.request.Request(
        f"{API}/Mutatiebestand/DownloadInfo?fileType=csv&xmlVersion=4",
        headers={"User-Agent": UA},
    )
    req.add_header("Authorization", key)          # raw key, no scheme prefix
    with urllib.request.urlopen(req, timeout=120) as r:
        info = json.loads(r.read())
    url = info.get("downloadUrl") or info.get("DownloadUrl")
    if not url:
        raise SystemExit("ERROR: DownloadInfo carried no downloadUrl")
    print(f"[baseline] fetching {info.get('bestandsnaam', 'complete file')} "
          f"-> {dest}")                            # the signed URL is not printed
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with urllib.request.urlopen(
        urllib.request.Request(url, headers={"User-Agent": UA}), timeout=1800
    ) as r, open(dest + ".part", "wb") as fh:
        while True:
            blk = r.read(1 << 20)
            if not blk:
                break
            fh.write(blk)
    os.replace(dest + ".part", dest)


# ------------------------------------------------------------- the rebuild ---
def select_files(archive: str, d_from: date, d_to: date):
    """-> (used, missing). used is [(date, path)] in date order."""
    used, missing = [], []
    for d in daterange(d_from, d_to):
        p = os.path.join(archive, str(d.year), f"{d.isoformat()}.zip")
        if os.path.exists(p) and os.path.getsize(p) > 0:
            used.append((d, p))
        else:
            missing.append(d.isoformat())
    return used, missing


def load_manifest(archive: str):
    """date -> {bytes, sha256, retrieved_utc}. Last line for a date wins."""
    m = {}
    p = os.path.join(archive, "MANIFEST.jsonl")
    if not os.path.exists(p):
        return m
    with open(p) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if "date" in r:
                m[r["date"]] = r
    return m


def parse_mutations(used):
    """Parse the selected zips. -> (events, per_file). Events unsorted."""
    events = []
    per_file = {}
    for d, path in used:
        z = zipfile.ZipFile(path)
        member = z.infolist()[0].filename
        with z.open(member) as fh:
            root = ET.parse(fh).getroot()
        mdate = root.findtext(NS_SET + "Mutatiedatum") or ""
        n_add = n_del = 0
        for m in root.iter(NS + "Mutatiebericht"):
            vol = int(m.findtext(NS + "Mutatievolgnummer"))
            code = m.findtext(NS + "Stuurcode")
            cert = m.find(NS + "Pandcertificaat")
            key = obj_key_xml(cert) if cert is not None else ""
            if code == "1":
                n_add += 1
                payload = {}
                for c in COLS:
                    e = cert.find(NS + XML_NAME.get(c, c))
                    payload[c] = (e.text or "").strip() if e is not None and e.text else ""
                payload["GebruiksoppervlakteThermischeZone"] = norm_area(
                    payload["GebruiksoppervlakteThermischeZone"]
                )
                events.append((vol, 1, key, payload, mdate))
            else:
                n_del += 1
                events.append((vol, 2, key, None, mdate))
        per_file[d.isoformat()] = {
            "file": os.path.basename(path), "mutatiedatum": mdate,
            "adds": n_add, "deletes": n_del, "bytes": os.path.getsize(path),
        }
        print(f"[mut] {d} {os.path.basename(path)} adds={n_add:,} deletes={n_del:,}")
    return events, per_file


def load_baseline(baseline: str, touched: set):
    """-> (state0, total_rows, pub_line, seq_line). One record per touched key."""
    state0 = {}
    z = zipfile.ZipFile(baseline)
    member = z.infolist()[0].filename
    total_rows = 0
    with z.open(member) as raw:
        stream = io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")
        pub = stream.readline().strip()
        seq = stream.readline().strip()
        rd = csv.DictReader(stream, delimiter=";")
        for row in rd:
            total_rows += 1
            k = obj_key_csv(row)
            if not k or k not in touched:
                continue
            rec = {c: (row.get(c) or "") for c in COLS}
            rec["GebruiksoppervlakteThermischeZone"] = norm_area(
                rec["GebruiksoppervlakteThermischeZone"]
            )
            # a key can carry more than one certificate in the complete file
            # (mixed dwelling/utility, multiple new-build completions); keep the
            # most recently observed one as the incumbent
            prev = state0.get(k)
            if prev is None or (rec["Opnamedatum"] or "") > (prev["Opnamedatum"] or ""):
                state0[k] = rec
    return state0, total_rows, pub, seq


def replay(state0, evs):
    """Replay events over the baseline. -> (pairs, unmatched_adds, delete_then_add)."""
    state = dict(state0)
    pairs = []
    unmatched_adds = 0
    delete_then_add = 0
    tombstone = {}
    for vol, code, key, payload, mdate in evs:
        if not key:
            continue
        if code == 2:
            rec = state.pop(key, None)
            if rec is not None:
                tombstone[key] = rec
            continue
        prev = state.get(key) or tombstone.pop(key, None)
        if prev is None:
            unmatched_adds += 1
        else:
            if key not in state:
                delete_then_add += 1
            d1, d2 = to_date(prev["Opnamedatum"]), to_date(payload["Opnamedatum"])
            pairs.append({
                "key": key,
                "days": (d2 - d1).days if (d1 and d2) else None,
                "opnamedatum_1": prev["Opnamedatum"], "opnamedatum_2": payload["Opnamedatum"],
                "registratiedatum_2": payload["Registratiedatum"],
                "mutatiedatum_2": mdate,
                "band_1": prev["Energieklasse"], "band_2": payload["Energieklasse"],
                "berek_1": prev["Berekeningstype"], "berek_2": payload["Berekeningstype"],
                "klasse_1": prev["Gebouwklasse"], "klasse_2": payload["Gebouwklasse"],
                "type_1": prev["Gebouwtype"], "type_2": payload["Gebouwtype"],
                "subtype_1": prev["Gebouwsubtype"], "subtype_2": payload["Gebouwsubtype"],
                "bouwjaar_1": prev["Bouwjaar"], "bouwjaar_2": payload["Bouwjaar"],
                "area_1": prev["GebruiksoppervlakteThermischeZone"],
                "area_2": payload["GebruiksoppervlakteThermischeZone"],
                "status_1": prev["Status"], "status_2": payload["Status"],
                "soort_1": prev["SoortOpname"], "soort_2": payload["SoortOpname"],
                "pc4": (prev["Postcode"] or payload["Postcode"] or "")[:4],
            })
        state[key] = payload
    return pairs, unmatched_adds, delete_then_add


def rate(sel, label):
    n = len(sel)
    dis = sum(1 for p in sel if p["band_1"] != p["band_2"])
    up = sum(1 for p in sel if RANK[p["band_2"]] < RANK[p["band_1"]])
    dn = sum(1 for p in sel if RANK[p["band_2"]] > RANK[p["band_1"]])
    two = sum(1 for p in sel if abs(RANK[p["band_2"]] - RANK[p["band_1"]]) >= 2)
    lo, hi = wilson(dis, n)
    return {
        "restriction": label, "pairs": n, "dwellings": len({p["key"] for p in sel}),
        "disagree": dis,
        "rate": round(dis / n, 6) if n else None,
        "wilson95_lo": lo, "wilson95_hi": hi,
        "towards_A": round(up / n, 6) if n else None,
        "towards_G": round(dn / n, 6) if n else None,
        "two_or_more_bands": round(two / n, 6) if n else None,
        "symmetric_noise_floor_2x_towards_G": round(2 * dn / n, 6) if n else None,
    }


def build_ladder(src):
    """The restriction ladder, identical rung for rung to 09_nl_mutation_pairs.py."""
    banded = [p for p in src if p["band_1"] in RANK and p["band_2"] in RANK
              and p["days"] is not None]
    lad = []
    r0 = banded
    lad.append(rate(r0, "all pairs with two valid bands and two valid dates"))
    r1 = [p for p in r0 if 1 <= p["days"] <= 730]
    lad.append(rate(r1, "short interval, 1 to 730 days"))
    r2 = [p for p in r1 if p["klasse_1"] == p["klasse_2"]]
    lad.append(rate(r2, "+ same building class (W/U)"))
    r3 = [p for p in r2 if p["berek_1"] == p["berek_2"]]
    lad.append(rate(r3, "+ within method (identical Berekeningstype)"))
    r4 = [p for p in r3 if p["type_1"] == p["type_2"] and p["subtype_1"] == p["subtype_2"]
          and p["bouwjaar_1"] == p["bouwjaar_2"] and p["area_1"] == p["area_2"]]
    lad.append(rate(r4, "+ characteristics identical (type, subtype, build year, area)"))
    r5 = [p for p in r4 if p["status_1"] == "Bestaand" and p["status_2"] == "Bestaand"]
    lad.append(rate(r5, "+ both certificates existing-stock (Status Bestaand)"))
    # same-method-family variant: both NTA 8800 but any release year
    r3b = [p for p in r2 if p["berek_1"].startswith("NTA 8800")
           and p["berek_2"].startswith("NTA 8800")]
    r4b = [p for p in r3b if p["type_1"] == p["type_2"]
           and p["subtype_1"] == p["subtype_2"]
           and p["bouwjaar_1"] == p["bouwjaar_2"] and p["area_1"] == p["area_2"]]
    return banded, lad, r4, r4b, r5


def flips(sel, worse_set):
    n = len(sel)
    f = sum(1 for p in sel
            if (p["band_1"] in worse_set) != (p["band_2"] in worse_set))
    lo, hi = wilson(f, n)
    return {"pairs": n, "flips": f, "share": round(f / n, 6) if n else None,
            "wilson95_lo": lo, "wilson95_hi": hi}


# ------------------------------------------------------------ verification ---
def verify(out, targets, name):
    """Compare the rebuild against a fixed target set. -> list of failures."""
    fails = []

    def chk(what, got, want):
        if got != want:
            fails.append(f"{name}: {what}: rebuilt {got} against published {want}")

    chk("supersession_pairs", out["supersession_pairs"], targets["supersession_pairs"])
    for k in ("mutation_records", "baseline_last_processed_volgnummer", "volgnummer_gaps"):
        if k in targets:
            chk(k, out[k], targets[k])
    lad = out["restriction_ladder"]
    if len(lad) != len(targets["ladder"]):
        fails.append(f"{name}: ladder has {len(lad)} rungs against "
                     f"{len(targets['ladder'])} published")
        return fails
    for got, (lbl, n, dw, r, lo, hi) in zip(lad, targets["ladder"]):
        chk(f"{lbl} pairs", got["pairs"], n)
        chk(f"{lbl} dwellings", got["dwellings"], dw)
        chk(f"{lbl} rate", got["rate"], r)
        chk(f"{lbl} wilson lo", got["wilson95_lo"], lo)
        chk(f"{lbl} wilson hi", got["wilson95_hi"], hi)
    return fails


# -------------------------------------------------------------------- main ---
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Rebuild the Dutch repeat-pair panel from the captured "
                    "EP-Online mutation archive.")
    ap.add_argument("--from", dest="d_from", default=PUBLISHED_FROM,
                    help="first mutation file date, YYYY-MM-DD")
    ap.add_argument("--to", dest="d_to", default=PUBLISHED_TO,
                    help="last mutation file date, YYYY-MM-DD")
    ap.add_argument("--archive", default=ARCHIVE,
                    help="captured mutation archive root (YYYY/YYYY-MM-DD.zip)")
    ap.add_argument("--baseline", default=BASELINE,
                    help="complete-file (totaalbestand) zip to replay against")
    ap.add_argument("--fetch-baseline", action="store_true",
                    help="fetch the current complete file if the baseline is absent "
                         "(reads the API key; never prints it)")
    ap.add_argument("--replay-all", action="store_true",
                    help="DIAGNOSTIC: skip the baseline high-water-mark filter and "
                         "replay every selected event, reproducing the superseded "
                         "pre-correction figures. Nothing in the paper uses this.")
    ap.add_argument("--verify", action="store_true",
                    help="check the rebuild against the published figures and exit "
                         "non-zero on any mismatch")
    ap.add_argument("--out", default=None, help="results JSON path")
    ap.add_argument("--panel", default=None, help="pair-panel CSV path")
    ap.add_argument("--no-panel", action="store_true", help="skip writing the CSV panel")
    a = ap.parse_args(argv)

    t0 = time.time()
    d_from = date.fromisoformat(a.d_from)
    d_to = date.fromisoformat(a.d_to)
    if d_to < d_from:
        raise SystemExit(f"ERROR: --to {d_to} precedes --from {d_from}")

    tag = f"{d_from.isoformat()}_{d_to.isoformat()}"
    out_path = a.out or os.path.join(PAPER, "results", "nl_build_pairs.json")
    panel_path = a.panel or os.path.join(PAPER, "data", "processed",
                                         f"nl_repeat_pairs_{tag}.csv")

    # ---------- 1. select the captured files -------------------------------
    used, missing = select_files(a.archive, d_from, d_to)
    if not used:
        raise SystemExit(
            f"ERROR: the archive at {a.archive} holds no mutation file in "
            f"{d_from} to {d_to}. Days not captured before the register discarded "
            f"them are permanently unrecoverable."
        )
    manifest = load_manifest(a.archive)
    print(f"[archive] {len(used)} of {(d_to - d_from).days + 1} days present"
          + (f", {len(missing)} absent: {', '.join(missing[:8])}"
             + (" ..." if len(missing) > 8 else "") if missing else ""))

    # verify every file used against the capture manifest
    checksums, unmanifested, corrupt = {}, [], []
    for d, p in used:
        h = sha256_of(p)
        checksums[d.isoformat()] = {"file": os.path.basename(p),
                                    "bytes": os.path.getsize(p), "sha256": h}
        rec = manifest.get(d.isoformat())
        if rec is None:
            unmanifested.append(d.isoformat())
        elif rec.get("sha256") != h:
            corrupt.append(d.isoformat())
    if corrupt:
        raise SystemExit(
            "ERROR: archive files disagree with the capture manifest sha256 for "
            + ", ".join(corrupt) + "; the archive is not trustworthy, stopping."
        )
    print(f"[archive] {len(used)} files verified against MANIFEST.jsonl"
          + (f", {len(unmanifested)} not in the manifest" if unmanifested else ""))

    # ---------- 2. parse the mutation files --------------------------------
    events, per_file = parse_mutations(used)
    events.sort(key=lambda e: e[0])
    all_events = events
    print(f"[mut] {len(all_events):,} records read, volgnummer "
          f"{all_events[0][0]:,} to {all_events[-1][0]:,}, {time.time() - t0:.0f}s")

    touched = {e[2] for e in all_events if e[2]}
    print(f"[mut] {len(touched):,} distinct BAG addressable-object keys touched")

    # ---------- 3. the baseline --------------------------------------------
    if not os.path.exists(a.baseline):
        if a.fetch_baseline:
            fetch_baseline(a.baseline)
        else:
            raise SystemExit(
                f"ERROR: baseline complete file not found at {a.baseline}. Pass "
                f"--fetch-baseline to retrieve the current one (needs the API key), "
                f"but note the register publishes only the current month's complete "
                f"file, so a historical window needs the baseline captured at the time."
            )
    state0, total_rows, pub, seq = load_baseline(a.baseline, touched)
    print(f"[total] {total_rows:,} rows read, {len(state0):,} touched keys resolved "
          f"({pub}; {seq}), {time.time() - t0:.0f}s")

    anchor_vol = int(seq.split(";")[1])
    if a.replay_all:
        replayed, dropped = all_events, []
        print(f"[anchor] DIAGNOSTIC --replay-all: high-water mark {anchor_vol:,} "
              f"IGNORED, all {len(replayed):,} records replayed")
    else:
        replayed = [e for e in all_events if e[0] > anchor_vol]
        dropped = [e for e in all_events if e[0] <= anchor_vol]
        print(f"[anchor] LaatstVerwerkteMutatievolgnummer {anchor_vol:,}; "
              f"{len(dropped):,} already-incorporated records dropped, "
              f"{len(replayed):,} replayed")
    if not replayed:
        raise SystemExit(
            f"ERROR: every selected event sits at or below the baseline's "
            f"high-water mark {anchor_vol:,}; the baseline is newer than the window. "
            f"Use a baseline published no later than {d_from}."
        )

    # Continuity guard. Replay is sequential: the incumbent certificate for a
    # supersession is whatever the evolving state holds at that moment. If any
    # mutation between the baseline's high-water mark and the first replayed event
    # is missing, the incumbent is stale, and the panel is silently wrong rather
    # than merely short. A window later than the baseline must therefore be
    # replayed FROM the baseline forward, not from its own first day; the panel's
    # mutatiedatum_2 column dates each pair's second certificate, so a sub-window
    # is sliced from the panel afterwards rather than by starting the replay late.
    baseline_gap = replayed[0][0] - anchor_vol - 1
    if baseline_gap > 0 and not a.replay_all:
        raise SystemExit(
            f"ERROR: {baseline_gap:,} mutation sequence numbers sit between the "
            f"baseline high-water mark {anchor_vol:,} and the first replayed event "
            f"{replayed[0][0]:,}. The baseline state is stale for this window and the "
            f"incumbent certificates would be wrong. Replay from the baseline forward "
            f"(--from the day after the baseline's publication) and slice the window "
            f"from the panel's mutatiedatum_2 column."
        )

    # ---------- 4. replay ---------------------------------------------------
    pairs, unmatched_adds, delete_then_add = replay(state0, replayed)
    print(f"[replay] {len(pairs):,} supersession pairs, {unmatched_adds:,} adds with no "
          f"incumbent (first-ever certificate for that object), {time.time() - t0:.0f}s")

    adds = [e for e in replayed if e[1] == 1]
    dels = [e for e in replayed if e[1] == 2]

    # ---------- 5. the estimand --------------------------------------------
    banded, ladder, r4, r4b, r5 = build_ladder(pairs)

    bands_hist = Counter(
        "negative" if p["days"] < 0 else
        "same day" if p["days"] == 0 else
        "1-365" if p["days"] <= 365 else
        "366-730" if p["days"] <= 730 else
        "731-1825" if p["days"] <= 1825 else
        "1826-3650" if p["days"] <= 3650 else ">10y"
        for p in banded
    )

    window_days = (d_to - d_from).days + 1
    captured_days = len(used)
    archive_bytes = sum(v["bytes"] for v in checksums.values())

    out = {
        "seed": SEED,
        "generated": time.strftime("%Y-%m-%d", time.gmtime()),
        "script": "nl_build_pairs.py",
        "design": (
            "EP-Online daily mutation files, read from the shared capture archive, "
            "replayed against a complete-file baseline; each stuurcode-1 add on a BAG "
            "addressable-object key already carrying a certificate is an observed "
            "supersession. Events at or below the baseline's "
            "LaatstVerwerkteMutatievolgnummer are already in the baseline and are "
            "dropped before replay unless --replay-all is passed."
        ),
        "window": {"from": d_from.isoformat(), "to": d_to.isoformat(),
                   "days_requested": window_days, "days_captured": captured_days,
                   "days_absent": missing},
        "archive": {
            "root": os.path.relpath(a.archive, ROOT),
            "files_used": captured_days,
            "bytes_used": archive_bytes,
            "bytes_per_captured_day": round(archive_bytes / captured_days, 1),
            "verified_against_manifest": len(used) - len(unmanifested),
            "not_in_manifest": unmanifested,
            "sha256": checksums,
        },
        "baseline": {
            "path": os.path.relpath(a.baseline, ROOT),
            "bytes": os.path.getsize(a.baseline),
            "sha256": sha256_of(a.baseline),
            "publication_line": pub,
            "sequence_line": seq,
            "rows": total_rows,
        },
        "anchor_filter_applied": not a.replay_all,
        "baseline_to_window_sequence_gap": baseline_gap,
        "mutation_files": per_file,
        "baseline_last_processed_volgnummer": anchor_vol,
        "records_dropped_as_already_in_baseline": len(dropped),
        "mutation_records": len(replayed),
        "mutation_adds": len(adds),
        "mutation_deletes": len(dels),
        "volgnummer_first": replayed[0][0], "volgnummer_last": replayed[-1][0],
        "volgnummer_gaps": sum(
            1 for x, y in zip(replayed, replayed[1:]) if y[0] != x[0] + 1
        ),
        "totaalbestand_rows": total_rows,
        "distinct_keys_touched": len(touched),
        "supersession_pairs": len(pairs),
        "adds_with_no_incumbent": unmatched_adds,
        "pairs_arriving_as_delete_then_add": delete_then_add,
        "interval_band_histogram": dict(bands_hist),
        "restriction_ladder": ladder,
        "headline_short_within_method_characteristics_identical": ladder[4],
        "variant_any_nta8800_release_characteristics_identical": rate(
            r4b, "short interval, same class, both NTA 8800 (any release), "
                 "characteristics identical"
        ),
        "threshold_flip_E_or_worse": flips(r4, {"E", "F", "G"}),
        "threshold_flip_C_or_better": flips(r4, {"D", "E", "F", "G"}),
        "least_favourable_cut_existing_stock_only": rate(
            r5, "+ both certificates existing-stock (Status Bestaand)"
        ),
        # what one further captured day is worth, for the extended-window plan
        "accrual_per_captured_day": {
            "archive_bytes": round(archive_bytes / captured_days, 1),
            "supersession_pairs": round(len(pairs) / captured_days, 2),
            "all_pairs_two_valid_bands": round(ladder[0]["pairs"] / captured_days, 2),
            "short_interval_pairs": round(ladder[1]["pairs"] / captured_days, 2),
            "within_method_pairs": round(ladder[3]["pairs"] / captured_days, 2),
            "characteristics_identical_pairs": round(ladder[4]["pairs"] / captured_days, 2),
        },
        "runtime_s": round(time.time() - t0, 1),
    }

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)

    if not a.no_panel and pairs:
        os.makedirs(os.path.dirname(panel_path), exist_ok=True)
        with open(panel_path, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(pairs[0].keys()))
            w.writeheader()
            for p in sorted(pairs, key=lambda r: (r["key"], r["opnamedatum_2"])):
                w.writerow(p)

    for rung in ladder:
        print(f"[ladder] {rung['pairs']:>7,}  {rung['rate'] * 100:6.2f}%  "
              f"[{rung['wilson95_lo'] * 100:5.2f}, {rung['wilson95_hi'] * 100:5.2f}]  "
              f"{rung['restriction']}")
    print(f"[out] {out_path}")
    if not a.no_panel and pairs:
        print(f"[out] {panel_path} ({len(pairs):,} pairs)")

    # ---------- 6. verification --------------------------------------------
    if a.verify:
        if (d_from.isoformat(), d_to.isoformat()) != (PUBLISHED_FROM, PUBLISHED_TO) \
                and not a.replay_all:
            print(f"[verify] SKIPPED: --verify compares against the published window "
                  f"{PUBLISHED_FROM} to {PUBLISHED_TO}; this run covers "
                  f"{d_from} to {d_to}.")
            return 0
        if a.replay_all:
            targets, name = SUPERSEDED, "superseded pre-correction ladder"
        else:
            targets, name = PUBLISHED, "published figures"
        fails = verify(out, targets, name)
        if fails:
            print(f"\n[verify] STOP. {len(fails)} figure(s) did not reproduce against "
                  f"the {name}; the targets have NOT been adjusted:", file=sys.stderr)
            for f in fails:
                print(f"  {f}", file=sys.stderr)
            return 1
        n = 1 + sum(1 for k in ("mutation_records", "baseline_last_processed_volgnummer",
                                "volgnummer_gaps") if k in targets) \
            + 5 * len(targets["ladder"])
        print(f"\n[verify] PASS: all {n} checked figures reproduce exactly against "
              f"the {name}, rebuilt from the capture archive.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
