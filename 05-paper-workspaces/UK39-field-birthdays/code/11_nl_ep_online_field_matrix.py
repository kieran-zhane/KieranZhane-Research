"""UK-39: the Netherlands arm. Field population by registration month across the
NTA 8800 method switch of 1 January 2021.

Source: EP-Online complete file v20260701_v4_csv.zip (6,185,693 certificates,
42 columns), read in place from the zip. This is the fourth country and the
fifth register generation in the paper's cross-register field-birthday table,
and it mirrors the France DPE July 2021 re-versioning analysis.

Register-specific caveat, stated in the output and carried into the paper: the
complete file is a current-label snapshot. It holds the most recent certificate
per building and purges superseded ones, so counts by registration month are
survivors, not lodgements, and older months are attenuated by supersession and
by the ten-year certificate validity. Population SHARES within a month are
unaffected by that attenuation in the relevant sense: a field that does not
exist in a method cannot be populated on any certificate written under it, and
the observed discontinuities are zero to one hundred per cent.

SEED=0, deterministic, no sampling.

Usage: python 11_nl_ep_online_field_matrix.py
"""
from __future__ import annotations

import csv
import io
import json
import os
import time
import zipfile
from collections import Counter, defaultdict

SEED = 0
HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
WS = os.path.dirname(PAPER)
ZIP_PATH = os.path.join(
    WS, "UK36-label-credit-gradient", "data", "raw", "ep-online", "v20260701_v4_csv.zip"
)
EVENT = "2021-01"  # NTA 8800 in force for registrations from 1 January 2021


def main() -> int:
    t0 = time.time()
    zf = zipfile.ZipFile(ZIP_PATH)
    member = zf.infolist()[0].filename

    month_total = Counter()
    field_pop = defaultdict(Counter)
    method_family = defaultdict(Counter)
    rows = 0

    with zf.open(member) as raw:
        stream = io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")
        meta = {}
        for _ in range(2):
            line = stream.readline().strip()
            if ";" in line:
                k, v = line.split(";", 1)
                meta[k] = v
        rd = csv.DictReader(stream, delimiter=";")
        fields = list(rd.fieldnames or [])
        for row in rd:
            rows += 1
            reg = row.get("Registratiedatum") or ""
            if len(reg) != 8 or not reg.isdigit():
                continue
            m = f"{reg[:4]}-{reg[4:6]}"
            month_total[m] += 1
            for f in fields:
                if row.get(f):
                    field_pop[f][m] += 1
            bt = row.get("Berekeningstype") or ""
            fam = "NTA 8800" if bt.startswith("NTA 8800") else ("pre-NTA 8800" if bt else "blank")
            method_family[m][fam] += 1

    months = sorted(month_total)
    print(f"[scan] {rows:,} rows, {len(months)} registration months "
          f"{months[0]} to {months[-1]}, {time.time() - t0:.0f}s")

    # --- births and deaths at the event -------------------------------------
    pre = [m for m in months if m < EVENT]
    post = [m for m in months if m >= EVENT]

    def share(f, ms):
        n = sum(month_total[m] for m in ms)
        k = sum(field_pop[f].get(m, 0) for m in ms)
        return (k / n) if n else 0.0

    births, deaths, stable = [], [], []
    for f in fields:
        a, b = share(f, pre), share(f, post)
        rec = {"field": f, "share_pre_2021": round(a, 6), "share_post_2021": round(b, 6),
               "change_pp": round((b - a) * 100, 4)}
        if a < 0.01 and b > 0.50:
            births.append(rec)
        elif a > 0.10 and b < 0.01:
            deaths.append(rec)
        else:
            stable.append(rec)

    # --- month-level break location for each born and dead field ------------
    def locate(f):
        s = {m: (field_pop[f].get(m, 0) / month_total[m]) for m in months}
        best_m, best_j = None, 0.0
        for prev, cur in zip(months, months[1:]):
            j = abs(s[cur] - s[prev])
            if j > best_j:
                best_j, best_m = j, cur
        return {"field": f, "largest_month_on_month_jump_at": best_m,
                "jump_pp": round(best_j * 100, 4),
                "share_2020_12": round(s.get("2020-12", 0.0), 6),
                "share_2021_01": round(s.get("2021-01", 0.0), 6)}

    located = [locate(r["field"]) for r in births + deaths]
    at_event = sum(1 for r in located if r["largest_month_on_month_jump_at"] == EVENT)

    out = {
        "seed": SEED,
        "register": "EP-Online (Netherlands national energy-label register)",
        "source_file": os.path.basename(ZIP_PATH),
        "file_metadata": meta,
        "documented_event": {
            "event": "NTA 8800 becomes the mandatory calculation method",
            "date": "2021-01-01",
            "effect": "energy index (EI) replaced by kWh/m2/yr indicators; new BENG fields",
        },
        "rows": rows,
        "columns": len(fields),
        "registration_months": {"n": len(months), "first": months[0], "last": months[-1]},
        "rows_by_month": {m: month_total[m] for m in months},
        "method_family_by_month": {m: dict(method_family[m]) for m in months},
        "fields_born_at_event": births,
        "fields_died_at_event": deaths,
        "fields_stable": stable,
        "break_location": located,
        "born_or_dead_fields_whose_largest_jump_is_at_the_event": at_event,
        "born_or_dead_fields_total": len(located),
        "snapshot_caveat": (
            "current-label snapshot: superseded certificates are purged, so monthly "
            "counts are survivors and pre-2021 months are attenuated; population "
            "shares within a month are the measurement used"
        ),
        "runtime_s": round(time.time() - t0, 1),
    }
    dest = os.path.join(PAPER, "results", "nl_ep_online_field_matrix_monthly.json")
    with open(dest, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)

    # the monthly matrix as CSV for the break battery
    cdest = os.path.join(PAPER, "data", "processed", "nl_ep_online_field_matrix_monthly.csv")
    os.makedirs(os.path.dirname(cdest), exist_ok=True)
    with open(cdest, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["month", "certificates"] + fields)
        for m in months:
            w.writerow([m, month_total[m]]
                       + [round(field_pop[f].get(m, 0) / month_total[m], 6) for f in fields])

    print(json.dumps({k: v for k, v in out.items()
                      if k not in ("rows_by_month", "method_family_by_month", "fields_stable")},
                     indent=1, ensure_ascii=False))
    print(f"[out] {dest}")
    print(f"[out] {cdest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
