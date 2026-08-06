#!/usr/bin/env python3
"""A12 for K12. An assessor identifier is present under a name nobody searched
for. Every column profiled; no hand-written field list anywhere.
"""
from __future__ import annotations

import re
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.compute as pac
import pyarrow.csv as pacsv
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2lib import SEED, admissible, dump

WS = Path(__file__).resolve().parent.parent.parent
EW = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/02-datasets/data/raw/epc")
CAP = 200001
SAMPLE_PER_COL = 200000
GEO = [re.compile(r"^[ENSWKJLM]\d{8}$"),                       # ONS GSS code
       re.compile(r"^[A-Z]{1,2}\d[A-Z\d]?\s*\d[A-Z]{2}$"),     # UK postcode
       re.compile(r"^(2A|2B|\d{1,3})$"),                       # INSEE dept
       re.compile(r"^\d{5}$")]                                 # INSEE commune


def gini(counts):
    c = np.sort(np.asarray(counts, float))
    n = len(c)
    if n <= 1 or c.sum() == 0:
        return 0.0
    idx = np.arange(1, n + 1)
    return float((2 * (idx * c).sum()) / (n * c.sum()) - (n + 1) / n)


def parse_rates(vals):
    s = pd.Series(vals, dtype="object").astype(str)
    num = pd.to_numeric(s, errors="coerce").notna().mean()
    with pd.option_context("mode.chained_assignment", None):
        dt = pd.to_datetime(s, errors="coerce", format="mixed").notna().mean()
    return float(dt), float(num)


def geo_share(vals):
    v = [str(x).strip().upper() for x in vals]
    if not v:
        return 0.0
    hit = sum(1 for x in v if any(p.match(x) for p in GEO))
    return hit / len(v)


class Profile:
    def __init__(self, cols):
        self.c = {k: Counter() for k in cols}
        self.over = {k: False for k in cols}
        self.n = {k: 0 for k in cols}
        self.samp = {k: [] for k in cols}

    def add(self, name, arr):
        """arr is a pyarrow Array (or list). Counting is done with pyarrow's
        value_counts so that only distinct values cross into Python."""
        if isinstance(arr, list):
            arr = pa.array([str(x) if x is not None else None for x in arr],
                           type=pa.string())
        arr = arr.combine_chunks() if isinstance(arr, pa.ChunkedArray) else arr
        vc = pac.value_counts(arr)
        vals = vc.field("values").to_pylist()
        cnts = vc.field("counts").to_pylist()
        pairs = [(v, c) for v, c in zip(vals, cnts)
                 if v is not None and v != ""]
        self.n[name] += sum(c for _, c in pairs)
        if len(self.samp[name]) < 20000:
            for v, c in pairs[:4000]:
                self.samp[name].extend([v] * min(c, 3))
        if self.over[name]:
            return
        for v, c in pairs:
            self.c[name][v] += c
        if len(self.c[name]) > CAP:
            self.over[name] = True
            self.c[name] = Counter()

    def table(self):
        rows = {}
        for k in self.c:
            if self.over[k]:
                rows[k] = {"non_null": self.n[k], "distinct": ">%d" % CAP,
                           "modal_frequency": None, "gini": None,
                           "date_parse_rate": None, "numeric_parse_rate": None,
                           "geography_share": None, "flagged": False,
                           "reason": "cardinality above the flag window"}
                continue
            cnt = self.c[k]
            d = len(cnt)
            if d == 0:
                rows[k] = {"non_null": 0, "distinct": 0, "flagged": False,
                           "reason": "empty column"}
                continue
            g = gini(list(cnt.values()))
            dt, num = parse_rates(self.samp[k][:20000])
            gs = geo_share(list(cnt.keys())[:20000])
            flag = (100 <= d <= 200000 and g > 0.30 and dt < 0.5 and num < 0.5
                    and gs < 0.90)
            rows[k] = {"non_null": self.n[k], "distinct": d,
                       "modal_frequency": int(max(cnt.values())),
                       "gini": round(g, 4), "date_parse_rate": round(dt, 4),
                       "numeric_parse_rate": round(num, 4),
                       "geography_share": round(gs, 4), "flagged": bool(flag)}
        return rows


def verdict(tables):
    flagged = [f"{reg}::{c}" for reg, t in tables.items()
               for c, v in t.items() if v.get("flagged")]
    return ("OVERTURNED" if flagged else "SURVIVES"), flagged


def profile_ew(limit_files=None):
    files = sorted(EW.glob("certificates-*.csv"))
    if limit_files:
        files = files[:limit_files]
    with open(files[0]) as fh:
        cols = fh.readline().strip().split(",")
    p = Profile(cols)
    t0 = time.time()
    for f in files:
        rd = pacsv.open_csv(
            f, read_options=pacsv.ReadOptions(block_size=1 << 26),
            parse_options=pacsv.ParseOptions(
                invalid_row_handler=lambda r: "skip"),
            convert_options=pacsv.ConvertOptions(
                column_types={c: pa.string() for c in cols}))
        for batch in rd:
            for name in batch.schema.names:
                p.add(name, batch.column(name))
        print(f"  {f.name} ({time.time()-t0:.0f}s)", flush=True)
    return p.table()


def profile_fr():
    files = sorted((WS / "data" / "raw" / "fr_dpe").glob("*.parquet"))
    cols = pq.ParquetFile(files[0]).schema_arrow.names
    p = Profile(cols)
    for f in files:
        t = pq.read_table(f)
        for name in cols:
            p.add(name, t.column(name).cast(pa.string()))
    return p.table()


def synth_panel(with_assessor, n=400000, seed=SEED):
    rng = np.random.default_rng(seed)
    cols = {
        "uprn": [str(10000000000 + i) for i in rng.integers(0, 5_000_000, n)],
        "postcode": [f"SW{i % 20 + 1} {i % 9}AB" for i in
                     rng.integers(0, 200000, n)],
        "total_floor_area": [f"{x:.1f}" for x in 40 + 120 * rng.random(n)],
        "lodgement_date": [f"20{15 + i % 10}-0{1 + i % 9}-1{i % 9}" for i in
                           rng.integers(0, 100000, n)],
    }
    if with_assessor:
        z = rng.zipf(1.2, n) % 5000
        cols["scheme_reference"] = [f"ASSR{v:05d}" for v in z]
    p = Profile(list(cols))
    for k, v in cols.items():
        p.add(k, v)
    return p.table()


def main():
    out = {"attack": "A12", "claim": "K12", "seed": SEED,
           "flag_rule": "distinct in [100, 200000] and gini > 0.30 and date "
                        "parse < 0.5 and numeric parse < 0.5 and geography "
                        "share < 0.90",
           "deviation": "the French side profiles the seventeen dpe03existant "
                        "columns held on disk; the remaining published columns "
                        "were never downloaded"}
    cf_t = {"england_wales_panel_with_injected_assessor":
            synth_panel(True)}
    ct_t = {"nuisance_panel_no_assessor": synth_panel(False)}
    cfv, cfl = verdict(cf_t)
    ctv, ctl = verdict(ct_t)
    out["control_false"] = {"construction": "5,000 Zipf(1.2) assessor "
                                            "identifiers injected",
                            "flagged": cfl, "profile": cf_t, "verdict": cfv}
    out["control_true"] = {"construction": "uprn, postcode, floor area, "
                                           "lodgement date only",
                           "flagged": ctl, "profile": ct_t, "verdict": ctv}
    out["control_false_verdict"] = cfv
    out["control_true_verdict"] = ctv
    out["attack_admissible"] = admissible(cfv, ctv)

    tables = {"england_wales": profile_ew(), "france_dpe03existant": profile_fr()}
    rv, fl = verdict(tables)
    out["real"] = {"flagged_columns": fl, "profile": tables, "verdict": rv}
    out["verdict"] = rv if out["attack_admissible"] else "INADMISSIBLE"
    print(dump("a12_assessor_profile", out))
    print("CF", cfv, cfl, "| CT", ctv, ctl, "| ADM", out["attack_admissible"],
          "REAL", out["verdict"])
    print("flagged:", fl)


if __name__ == "__main__":
    main()
