"""UK-35: classify the duplicate-key groups in the EP-Online complete file.

The complete file (totaalbestand) is documented to retain only the most recent
certificate per building, and the key census in
results/nl_totaalbestand_keycensus.json confirms it: 5,609,679 of 5,668,514
BAG addressable-object keys carry exactly one certificate. This script asks what
the residual 58,835 multi-certificate keys actually are, and whether any of them
constitute usable same-dwelling repeat pairs for the test-retest design.

Second streaming pass, restricted to the duplicated keys found by the shared
scan. SEED=0, deterministic.

Usage: python 08_nl_totaalbestand_duplicates.py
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
from datetime import date

SEED = 0
HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
WS = os.path.dirname(PAPER)
ZIP_PATH = os.path.join(
    WS, "UK36-label-credit-gradient", "data", "raw", "ep-online", "v20260701_v4_csv.zip"
)

BANDS = ["A+++++", "A++++", "A+++", "A++", "A+", "A", "B", "C", "D", "E", "F", "G"]
RANK = {b: i for i, b in enumerate(BANDS)}

KEEP = [
    "Registratiedatum", "Opnamedatum", "SoortOpname", "Status", "Berekeningstype",
    "Gebouwklasse", "Gebouwtype", "Gebouwsubtype", "Postcode", "Huisnummer",
    "Huisletter", "Huisnummertoevoeging", "Detailaanduiding", "BAGVerblijfsobjectID",
    "BAGLigplaatsID", "BAGStandplaatsID", "Bouwjaar",
    "GebruiksoppervlakteThermischeZone", "Energieklasse", "EnergieIndex",
]


def object_key(row):
    for f in ("BAGVerblijfsobjectID", "BAGLigplaatsID", "BAGStandplaatsID"):
        v = row.get(f)
        if v:
            return v
    return ""


def to_date(s):
    if not s or len(s) != 8 or not s.isdigit():
        return None
    try:
        return date(int(s[:4]), int(s[4:6]), int(s[6:8]))
    except ValueError:
        return None


def main() -> int:
    t0 = time.time()
    census = json.load(
        open(os.path.join(PAPER, "results", "nl_totaalbestand_keycensus.json"), encoding="utf-8")
    )["uk35_duplicate_key_census"]
    print(f"[in] {census['bag_object_keys_appearing_more_than_once']:,} duplicated object keys expected")

    zf = zipfile.ZipFile(ZIP_PATH)
    member = zf.infolist()[0].filename

    # pass A: identify duplicated keys (cheap: only the key column matters)
    seen, dupes = set(), set()
    with zf.open(member) as raw:
        stream = io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")
        for _ in range(2):
            stream.readline()
        rd = csv.DictReader(stream, delimiter=";")
        for row in rd:
            k = object_key(row)
            if not k:
                continue
            if k in seen:
                dupes.add(k)
            else:
                seen.add(k)
    del seen
    print(f"[passA] {len(dupes):,} duplicated keys, {time.time() - t0:.0f}s")

    # pass B: collect the full rows for those keys
    groups = defaultdict(list)
    with zf.open(member) as raw:
        stream = io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")
        for _ in range(2):
            stream.readline()
        rd = csv.DictReader(stream, delimiter=";")
        for row in rd:
            k = object_key(row)
            if k and k in dupes:
                groups[k].append({f: row.get(f) or "" for f in KEEP})
    print(f"[passB] {len(groups):,} groups, {sum(len(v) for v in groups.values()):,} rows, {time.time() - t0:.0f}s")

    # --- classify -----------------------------------------------------------
    cls = Counter()
    status_pairs = Counter()
    klasse_pairs = Counter()
    berek_pairs = Counter()
    same_addr_same_klasse = 0
    pairs_usable = []  # candidate repeat pairs

    for k, rws in groups.items():
        klassen = {r["Gebouwklasse"] for r in rws}
        statuses = tuple(sorted({r["Status"] for r in rws}))
        addrs = {(r["Postcode"], r["Huisnummer"], r["Huisletter"],
                  r["Huisnummertoevoeging"], r["Detailaanduiding"]) for r in rws}
        cls["groups"] += 1
        cls["n_rows"] += len(rws)
        if len(klassen) > 1:
            cls["mixed_W_and_U"] += 1
        if len(addrs) > 1:
            cls["multiple_distinct_addresses_on_one_bag_object"] += 1
        status_pairs[statuses] += 1
        klasse_pairs[tuple(sorted(klassen))] += 1
        berek_pairs[tuple(sorted({r["Berekeningstype"] for r in rws}))] += 1

        if len(klassen) == 1 and len(addrs) == 1:
            same_addr_same_klasse += 1
            # order by observation date; consecutive pairs
            dated = sorted(
                [r for r in rws if to_date(r["Opnamedatum"])],
                key=lambda r: (to_date(r["Opnamedatum"]), r["Registratiedatum"]),
            )
            for a, b in zip(dated, dated[1:]):
                da, db = to_date(a["Opnamedatum"]), to_date(b["Opnamedatum"])
                if a["Energieklasse"] not in RANK or b["Energieklasse"] not in RANK:
                    continue
                pairs_usable.append(
                    {
                        "key": k,
                        "days": (db - da).days,
                        "band_1": a["Energieklasse"],
                        "band_2": b["Energieklasse"],
                        "status_1": a["Status"],
                        "status_2": b["Status"],
                        "berek_1": a["Berekeningstype"],
                        "berek_2": b["Berekeningstype"],
                        "type_1": a["Gebouwtype"],
                        "type_2": b["Gebouwtype"],
                        "area_1": a["GebruiksoppervlakteThermischeZone"],
                        "area_2": b["GebruiksoppervlakteThermischeZone"],
                        "bouwjaar_1": a["Bouwjaar"],
                        "bouwjaar_2": b["Bouwjaar"],
                    }
                )

    cls["groups_same_class_same_address"] = same_addr_same_klasse

    # --- what would a test-retest read of these pairs give? -----------------
    def rate(sel):
        n = len(sel)
        d = sum(1 for p in sel if p["band_1"] != p["band_2"])
        up = sum(1 for p in sel if RANK[p["band_2"]] < RANK[p["band_1"]])
        dn = sum(1 for p in sel if RANK[p["band_2"]] > RANK[p["band_1"]])
        return {
            "pairs": n,
            "disagree": d,
            "rate": round(d / n, 6) if n else None,
            "towards_A": round(up / n, 6) if n else None,
            "towards_G": round(dn / n, 6) if n else None,
        }

    short = [p for p in pairs_usable if 1 <= p["days"] <= 730]
    short_same_method = [p for p in short if p["berek_1"] == p["berek_2"]]
    short_char_id = [
        p for p in short_same_method
        if p["type_1"] == p["type_2"] and p["area_1"] == p["area_2"]
        and p["bouwjaar_1"] == p["bouwjaar_2"]
    ]

    out = {
        "seed": SEED,
        "source_zip": os.path.basename(ZIP_PATH),
        "classification": dict(cls),
        "status_combinations_top20": {
            " + ".join(k): v for k, v in status_pairs.most_common(20)
        },
        "gebouwklasse_combinations": {" + ".join(k): v for k, v in klasse_pairs.most_common()},
        "berekeningstype_combinations_top15": {
            " + ".join(k): v for k, v in berek_pairs.most_common(15)
        },
        "candidate_pairs_total": len(pairs_usable),
        "interval_bands": dict(
            Counter(
                "same day" if p["days"] == 0 else
                "1-365" if 1 <= p["days"] <= 365 else
                "366-730" if p["days"] <= 730 else
                "731-1825" if p["days"] <= 1825 else
                "1826-3650" if p["days"] <= 3650 else
                ">10y" if p["days"] > 3650 else "negative"
                for p in pairs_usable
            )
        ),
        "disagreement_all_pairs": rate(pairs_usable),
        "disagreement_short_1_730": rate(short),
        "disagreement_short_within_method": rate(short_same_method),
        "disagreement_short_within_method_characteristics_identical": rate(short_char_id),
        "runtime_s": round(time.time() - t0, 1),
    }
    dest = os.path.join(PAPER, "results", "nl_totaalbestand_duplicates.json")
    with open(dest, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False)[:4000])
    print(f"[out] {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
