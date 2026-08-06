"""UK-39 v2 prep: Netherlands EP-Online population history by registration month.

Serves the Dutch legs of A1 and A3, and all of A5 and A6.

Reads data/raw/ep-online/v20260701_v4_csv.zip in place. Field set is the file
header (42 columns), enumerated from the file and not from a list.

Emits: per registration month, the certificate count, the populated count of
every column, and the value counts of Berekeningstype; and over the whole file
the cross-tabulation of populated status by method family for every column.
Deterministic, full file. Output: results/v2_prep_nl.json
"""
import csv
import io
import json
import sys
import time
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

csv.field_size_limit(10_000_000)
ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
WS = ROOT / "05-paper-workspaces/UK39-field-birthdays"
ZIP_PATH = WS / "data/raw/ep-online/v20260701_v4_csv.zip"
OUT = WS / "results"

t0 = time.time()
zf = zipfile.ZipFile(ZIP_PATH)
member = zf.infolist()[0].filename
with zf.open(member) as raw:
    stream = io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")
    meta = {}
    for _ in range(2):
        line = stream.readline().strip()
        if ";" in line:
            k, v = line.split(";", 1)
            meta[k] = v
    rd = csv.reader(stream, delimiter=";")
    header = next(rd)
    nc = len(header)
    i_reg = header.index("Registratiedatum")
    i_ber = header.index("Berekeningstype")
    month_total = Counter()
    month_pop = defaultdict(lambda: [0] * nc)
    month_ber = defaultdict(Counter)
    ber_values = Counter()
    # whole-file cross-tab: family -> [populated counts per column], family totals
    fam_pop = {"new": [0] * nc, "old": [0] * nc}
    fam_tot = Counter()
    rows = 0
    bad = 0
    for row in rd:
        rows += 1
        if len(row) != nc:
            bad += 1
            continue
        bt = row[i_ber]
        ber_values[bt] += 1
        fam = "new" if bt.startswith("NTA 8800") else "old"
        fam_tot[fam] += 1
        fp = fam_pop[fam]
        reg = row[i_reg]
        ok_m = len(reg) == 8 and reg.isdigit()
        if ok_m:
            m = reg[:4] + "-" + reg[4:6]
            month_total[m] += 1
            month_ber[m][bt] += 1
            mp = month_pop[m]
        for j in range(nc):
            if row[j] != "":
                fp[j] += 1
                if ok_m:
                    mp[j] += 1

months = sorted(month_total)
out = {
    "seed": 0,
    "source_file": str(ZIP_PATH.name),
    "file_meta": meta,
    "rows": rows,
    "malformed_rows": bad,
    "columns": header,
    "months": months,
    "certificates_by_month": {m: month_total[m] for m in months},
    "populated_by_month": {header[j]: {m: month_pop[m][j] for m in months}
                           for j in range(nc)},
    "berekeningstype_by_month": {m: dict(month_ber[m]) for m in months},
    "berekeningstype_values": dict(ber_values),
    "family_rule": "new = Berekeningstype starts with 'NTA 8800', old = everything else",
    "family_totals": dict(fam_tot),
    "family_populated": {header[j]: {"old": fam_pop["old"][j],
                                     "new": fam_pop["new"][j]}
                         for j in range(nc)},
    "elapsed_s": round(time.time() - t0, 1),
}
with open(OUT / "v2_prep_nl.json", "w") as f:
    json.dump(out, f)
print(f"rows {rows:,} months {len(months)} {months[0]}..{months[-1]} "
      f"{out['elapsed_s']}s", flush=True)
