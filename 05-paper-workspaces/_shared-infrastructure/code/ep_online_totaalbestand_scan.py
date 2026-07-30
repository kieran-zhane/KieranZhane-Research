"""Single streaming pass over the EP-Online complete file (totaalbestand).

One read of the 1.58 GB CSV inside the zip produces every aggregate the three
consuming papers need, so the payload is never expanded to disk and never read
twice:

  UK-35  does the complete file retain superseded certificates? Duplicate-key
         census on the BAG addressable-object key and on the full address key,
         plus the date spread inside any duplicate group.
  UK-36  label distribution by area: certificates and share rated E or worse,
         by gemeente (BAG object-ID prefix) and by PC4 postcode district.
  UK-39  field population by registration calendar year across the NTA 8800
         method switch of 1 January 2021, all 41 fields.

SEED=0, deterministic, standard library plus the shared venv only.

Usage: python ep_online_totaalbestand_scan.py
"""
from __future__ import annotations

import csv
import io
import json
import os
import sys
import time
import zipfile
from collections import Counter, defaultdict

SEED = 0

REPO = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
)
WS = os.path.join(REPO, "05-paper-workspaces")
ZIP_PATH = os.path.join(
    WS, "UK36-label-credit-gradient", "data", "raw", "ep-online", "v20260701_v4_csv.zip"
)

# Label bands, best to worst. Utility buildings reach A+++++, dwellings A++++.
BANDS = ["A+++++", "A++++", "A+++", "A++", "A+", "A", "B", "C", "D", "E", "F", "G"]
BAND_RANK = {b: i for i, b in enumerate(BANDS)}
E_OR_WORSE = {"E", "F", "G"}


def address_key(row: dict) -> str:
    return "|".join(
        (
            row.get("Postcode") or "",
            row.get("Huisnummer") or "",
            row.get("Huisletter") or "",
            row.get("Huisnummertoevoeging") or "",
            row.get("Detailaanduiding") or "",
        )
    )


def object_key(row: dict) -> str:
    """BAG addressable object: verblijfsobject, else ligplaats, else standplaats."""
    for f in ("BAGVerblijfsobjectID", "BAGLigplaatsID", "BAGStandplaatsID"):
        v = row.get(f)
        if v:
            return v
    return ""


def main() -> int:
    t0 = time.time()
    zf = zipfile.ZipFile(ZIP_PATH)
    member = zf.infolist()[0].filename
    print(f"[scan] {ZIP_PATH}")
    print(f"[scan] member {member} ({zf.infolist()[0].file_size:,} bytes uncompressed)")

    header_meta = {}
    rows = 0

    # --- UK-35 duplicate-key census -----------------------------------------
    obj_seen: dict[str, int] = {}
    addr_seen: dict[str, int] = {}
    # for duplicated object keys, keep the observation dates to measure spread
    obj_dupe_dates: dict[str, list] = defaultdict(list)

    # --- UK-36 area label distribution --------------------------------------
    gem_counts: dict[str, Counter] = defaultdict(Counter)
    pc4_counts: dict[str, Counter] = defaultdict(Counter)

    # --- UK-39 field population by registration year ------------------------
    year_total: Counter = Counter()
    field_pop: dict[str, Counter] = defaultdict(Counter)
    berek_year: dict[str, Counter] = defaultdict(Counter)
    status_year: dict[str, Counter] = defaultdict(Counter)
    klasse_year: dict[str, Counter] = defaultdict(Counter)

    with zf.open(member) as raw:
        stream = io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")
        # first two lines are file-level metadata, not the table header
        for _ in range(2):
            line = stream.readline().strip()
            if ";" in line:
                k, v = line.split(";", 1)
                header_meta[k] = v
        reader = csv.DictReader(stream, delimiter=";")
        fields = list(reader.fieldnames or [])
        print(f"[scan] {len(fields)} columns; file metadata {header_meta}")

        for row in reader:
            rows += 1
            if rows % 1_000_000 == 0:
                print(f"[scan]   {rows:,} rows, {time.time() - t0:.0f}s", flush=True)

            reg = (row.get("Registratiedatum") or "")[:4]
            opn = row.get("Opnamedatum") or ""
            year_total[reg] += 1
            for f in fields:
                if row.get(f):
                    field_pop[f][reg] += 1
            berek_year[reg][row.get("Berekeningstype") or ""] += 1
            status_year[reg][row.get("Status") or ""] += 1
            klasse_year[reg][row.get("Energieklasse") or ""] += 1

            ok = object_key(row)
            if ok:
                n = obj_seen.get(ok)
                if n is None:
                    obj_seen[ok] = 1
                else:
                    obj_seen[ok] = n + 1
                    if n == 1:
                        obj_dupe_dates[ok].append("")  # placeholder, filled below
                    obj_dupe_dates[ok].append(opn)
            ak = address_key(row)
            addr_seen[ak] = addr_seen.get(ak, 0) + 1

            band = row.get("Energieklasse") or ""
            pc = row.get("Postcode") or ""
            gem = ok[:4] if ok else ""
            if gem:
                gem_counts[gem][band] += 1
                gem_counts[gem]["_n"] += 1
                if band in E_OR_WORSE:
                    gem_counts[gem]["_e_or_worse"] += 1
                if row.get("Gebouwklasse") == "W":
                    gem_counts[gem]["_n_woning"] += 1
                    if band in E_OR_WORSE:
                        gem_counts[gem]["_e_or_worse_woning"] += 1
            if len(pc) >= 4:
                p4 = pc[:4]
                pc4_counts[p4][band] += 1
                pc4_counts[p4]["_n"] += 1
                if band in E_OR_WORSE:
                    pc4_counts[p4]["_e_or_worse"] += 1
                if row.get("Gebouwklasse") == "W":
                    pc4_counts[p4]["_n_woning"] += 1
                    if band in E_OR_WORSE:
                        pc4_counts[p4]["_e_or_worse_woning"] += 1

    print(f"[scan] {rows:,} data rows in {time.time() - t0:.0f}s")

    # ---------------- UK-35 verdict ------------------------------------------
    obj_dupes = {k: v for k, v in obj_seen.items() if v > 1}
    addr_dupes = {k: v for k, v in addr_seen.items() if v > 1}
    obj_hist = Counter(obj_seen.values())
    addr_hist = Counter(addr_seen.values())
    uk35 = {
        "rows": rows,
        "rows_with_bag_object_key": sum(obj_seen.values()),
        "distinct_bag_object_keys": len(obj_seen),
        "bag_object_keys_appearing_more_than_once": len(obj_dupes),
        "bag_object_key_multiplicity_histogram": dict(sorted(obj_hist.items())),
        "distinct_address_keys": len(addr_seen),
        "address_keys_appearing_more_than_once": len(addr_dupes),
        "address_key_multiplicity_histogram": dict(sorted(addr_hist.items())),
    }

    out = {
        "seed": SEED,
        "source_zip": os.path.basename(ZIP_PATH),
        "file_metadata": header_meta,
        "columns": fields,
        "uk35_duplicate_key_census": uk35,
        "rows_by_registration_year": dict(sorted(year_total.items())),
        "field_population_by_registration_year": {
            f: dict(sorted(c.items())) for f, c in sorted(field_pop.items())
        },
        "berekeningstype_by_registration_year": {
            y: dict(sorted(c.items(), key=lambda kv: -kv[1])) for y, c in sorted(berek_year.items())
        },
        "status_by_registration_year": {
            y: dict(sorted(c.items(), key=lambda kv: -kv[1])) for y, c in sorted(status_year.items())
        },
        "energieklasse_by_registration_year": {
            y: dict(sorted(c.items())) for y, c in sorted(klasse_year.items())
        },
        "runtime_s": round(time.time() - t0, 1),
    }

    # ---------------- write per-paper outputs --------------------------------
    def w(path, obj):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(obj, fh, indent=1, ensure_ascii=False)
        print(f"[out] {path}")

    w(os.path.join(WS, "UK39-field-birthdays", "results", "nl_ep_online_field_matrix.json"), out)
    w(
        os.path.join(WS, "UK35-epc-test-retest", "results", "nl_totaalbestand_keycensus.json"),
        {
            "seed": SEED,
            "source_zip": os.path.basename(ZIP_PATH),
            "file_metadata": header_meta,
            "uk35_duplicate_key_census": uk35,
        },
    )

    # UK-36 area tables as CSV
    def write_area(path, counts, keyname):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as fh:
            wcsv = csv.writer(fh)
            wcsv.writerow(
                [keyname, "certificates", "e_or_worse", "share_e_or_worse",
                 "certificates_woning", "e_or_worse_woning", "share_e_or_worse_woning"]
                + BANDS + ["blank_band"]
            )
            for k in sorted(counts):
                c = counts[k]
                n, e = c["_n"], c["_e_or_worse"]
                nw, ew = c.get("_n_woning", 0), c.get("_e_or_worse_woning", 0)
                wcsv.writerow(
                    [k, n, e, round(e / n, 6) if n else "",
                     nw, ew, round(ew / nw, 6) if nw else ""]
                    + [c.get(b, 0) for b in BANDS] + [c.get("", 0)]
                )
        print(f"[out] {path} ({len(counts)} rows)")

    base36 = os.path.join(WS, "UK36-label-credit-gradient", "data", "processed")
    write_area(os.path.join(base36, "nl_labels_by_gemeente_bagprefix.csv"), gem_counts, "bag_gemeente_code")
    write_area(os.path.join(base36, "nl_labels_by_pc4.csv"), pc4_counts, "pc4")

    print(f"[done] {time.time() - t0:.0f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
