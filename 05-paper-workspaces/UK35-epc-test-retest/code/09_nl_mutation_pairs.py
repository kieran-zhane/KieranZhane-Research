"""UK-35: reconstruct Dutch same-dwelling repeat certificate pairs from the
EP-Online mutation feed replayed against the monthly complete file.

Design. The complete file (totaalbestand) v20260701 is the register state as at
1 July 2026: one certificate per building, superseded certificates purged (see
results/nl_totaalbestand_keycensus.json). The daily mutation files d20260701 to
d20260729 are an event stream over that state: stuurcode 1 adds a certificate,
stuurcode 2 removes one. When a dwelling is re-certified, the new certificate
arrives as a stuurcode-1 record carrying its full payload, while the certificate
it replaces is still held, in full, in the 1 July complete file.

Baseline alignment (load-bearing). The complete file's second metadata line
carries LaatstVerwerkteMutatievolgnummer, the last mutation sequence number
already folded into it. The retained mutation set begins with the previous
month's last file (d20260630), whose records are therefore ALREADY in the 1 July
state; replaying them re-adds certificates the baseline already holds and
manufactures spurious self-pairs. Every event with a sequence number at or below
the header value is dropped before replay, so the replayed window is exactly the
29 days 2026-07-01 to 2026-07-29 that the design claims. The unfiltered replay is
still computed and written as a diagnostic so the size of the contamination is on
the record rather than merely asserted.

So each add whose BAG addressable-object key is already present in the 1 July
state is an observed supersession, and the (old, new) pair is a genuine
same-dwelling repeat pair with both labels, both observation dates and both sets
of recorded characteristics. This is an inflow sample: every supersession that
occurred in the register during the 29-day window, not a stock sample of all
historical repeats.

Estimand mirrors code/04_headline.py for England and Wales and France: the
short-interval (1 to 730 day) same-dwelling band-disagreement rate, on
within-method and then characteristics-identical pairs.

SEED=0, deterministic; no sampling anywhere.

Usage: python 09_nl_mutation_pairs.py
"""
from __future__ import annotations

import csv
import io
import json
import math
import os
import time
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from datetime import date

SEED = 0
HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
WS = os.path.dirname(PAPER)
TOTAL_ZIP = os.path.join(
    WS, "UK36-label-credit-gradient", "data", "raw", "ep-online", "v20260701_v4_csv.zip"
)
MUT_DIR = os.path.join(PAPER, "data", "raw", "ep-online-mutaties")
NS = "{http://schemas.ep-online.nl/EpbdExportTypesV4}"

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


def main() -> int:
    t0 = time.time()

    # ---------- 1. parse every mutation file ---------------------------------
    files = sorted(f for f in os.listdir(MUT_DIR) if f.endswith(".zip"))
    events = []  # (volgnummer, stuurcode, key, payload_or_None, mutatiedatum)
    per_file = {}
    for fn in files:
        z = zipfile.ZipFile(os.path.join(MUT_DIR, fn))
        member = z.infolist()[0].filename
        with z.open(member) as fh:
            root = ET.parse(fh).getroot()
        mdate = root.findtext("{http://schemas.ep-online.nl/EpbdMutatiesetV4}Mutatiedatum") or ""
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
        per_file[fn] = {"mutatiedatum": mdate, "adds": n_add, "deletes": n_del}
        print(f"[mut] {fn} {mdate} adds={n_add:,} deletes={n_del:,}")

    events.sort(key=lambda e: e[0])
    all_events = events
    print(f"[mut] {len(all_events):,} records read, volgnummer "
          f"{all_events[0][0]:,} to {all_events[-1][0]:,}, {time.time() - t0:.0f}s")

    touched = {e[2] for e in all_events if e[2]}
    print(f"[mut] {len(touched):,} distinct BAG addressable-object keys touched")

    # ---------- 2. load the 1 July state for the touched keys only ----------
    state0 = {}
    z = zipfile.ZipFile(TOTAL_ZIP)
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
    print(f"[total] {total_rows:,} rows read, {len(state0):,} touched keys resolved "
          f"({pub}; {seq}), {time.time() - t0:.0f}s")

    # the baseline's own high-water mark: every event at or below it is already
    # folded into the complete file and must not be replayed over it
    anchor_vol = int(seq.split(";")[1])
    events = [e for e in all_events if e[0] > anchor_vol]
    dropped = [e for e in all_events if e[0] <= anchor_vol]
    print(f"[anchor] LaatstVerwerkteMutatievolgnummer {anchor_vol:,}; "
          f"{len(dropped):,} already-incorporated records dropped, "
          f"{len(events):,} replayed")

    # ---------- 3. replay ----------------------------------------------------
    def replay(evs):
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

    pairs, unmatched_adds, delete_then_add = replay(events)
    print(f"[replay] {len(pairs):,} supersession pairs, {unmatched_adds:,} adds with no "
          f"incumbent (first-ever certificate for that object), {time.time() - t0:.0f}s")
    contaminated_pairs, _, _ = replay(all_events)
    print(f"[replay] unfiltered diagnostic: {len(contaminated_pairs):,} pairs")

    adds = [e for e in events if e[1] == 1]
    dels = [e for e in events if e[1] == 2]

    # ---------- 4. the estimand ---------------------------------------------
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

    banded, ladder, r4, r4b, r5 = build_ladder(pairs)
    c_banded, c_ladder, _, _, _ = build_ladder(contaminated_pairs)

    bands_hist = Counter(
        "negative" if p["days"] < 0 else
        "same day" if p["days"] == 0 else
        "1-365" if p["days"] <= 365 else
        "366-730" if p["days"] <= 730 else
        "731-1825" if p["days"] <= 1825 else
        "1826-3650" if p["days"] <= 3650 else ">10y"
        for p in banded
    )

    # statutory threshold flips: the Dutch rental-sector reference is the
    # woningwaarderingsstelsel label points; report the E-or-worse boundary used
    # by UK-36 and the C boundary used in the E&W comparison
    def flips(sel, worse_set):
        n = len(sel)
        f = sum(1 for p in sel
                if (p["band_1"] in worse_set) != (p["band_2"] in worse_set))
        lo, hi = wilson(f, n)
        return {"pairs": n, "flips": f, "share": round(f / n, 6) if n else None,
                "wilson95_lo": lo, "wilson95_hi": hi}

    out = {
        "seed": SEED,
        "generated": time.strftime("%Y-%m-%d", time.gmtime()),
        "design": (
            "EP-Online daily mutation feed d20260701-d20260729 replayed against the "
            "v20260701 complete file; each stuurcode-1 add on a BAG addressable-object "
            "key already carrying a certificate is an observed supersession. Events at "
            "or below the complete file's LaatstVerwerkteMutatievolgnummer are already "
            "in the baseline and are dropped before replay."
        ),
        "window": {"from": "2026-07-01", "to": "2026-07-29", "days": 29},
        "mutation_files": per_file,
        "baseline_last_processed_volgnummer": anchor_vol,
        "records_dropped_as_already_in_baseline": len(dropped),
        "mutation_records": len(events),
        "mutation_adds": len(adds),
        "mutation_deletes": len(dels),
        "volgnummer_first": events[0][0], "volgnummer_last": events[-1][0],
        "volgnummer_gaps": sum(
            1 for a, b in zip(events, events[1:]) if b[0] != a[0] + 1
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
            r4b, "short interval, same class, both NTA 8800 (any release), characteristics identical"
        ),
        "threshold_flip_E_or_worse": flips(r4, {"E", "F", "G"}),
        "threshold_flip_C_or_better": flips(r4, {"D", "E", "F", "G"}),
        "least_favourable_cut_existing_stock_only": rate(
            r5, "+ both certificates existing-stock (Status Bestaand)"
        ),
        "anchor_contamination_diagnostic": {
            "note": (
                "replaying the retained d20260630 file, whose records the v20260701 "
                "complete file has already absorbed, re-adds certificates the baseline "
                "already holds and manufactures self-pairs; these are the figures that "
                "unfiltered replay produces and they are NOT used anywhere"
            ),
            "supersession_pairs": len(contaminated_pairs),
            "restriction_ladder": c_ladder,
        },
        "runtime_s": round(time.time() - t0, 1),
    }
    dest = os.path.join(PAPER, "results", "nl_mutation_pairs.json")
    with open(dest, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)

    # the pair-level panel, for the paper's build stage
    pdest = os.path.join(PAPER, "data", "processed", "nl_repeat_pairs_202607.csv")
    os.makedirs(os.path.dirname(pdest), exist_ok=True)
    with open(pdest, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(pairs[0].keys()))
        w.writeheader()
        for p in sorted(pairs, key=lambda r: (r["key"], r["opnamedatum_2"])):
            w.writerow(p)

    print(json.dumps({k: v for k, v in out.items() if k != "mutation_files"},
                     indent=1, ensure_ascii=False))
    print(f"[out] {dest}")
    print(f"[out] {pdest} ({len(pairs):,} pairs)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
