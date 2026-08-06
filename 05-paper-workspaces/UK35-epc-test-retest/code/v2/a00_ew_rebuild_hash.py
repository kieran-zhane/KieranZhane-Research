#!/usr/bin/env python3
"""Rebuild the England and Wales pair panel with the certificate-hash tie-break
required by ATTACK-REGISTER-V2.md section 2.3, for A4 and A7.

Identical to code/02_ew_build.py except that the within-dwelling sort key is
(uprn, lodgement day, inspection day, certificate hash) instead of
(uprn, lodgement day, inspection day, band, score, report type, transaction
type). No ordering is a function of the measured outcome.

Output: data/processed/ew_pairs_hash.parquet, results/v2/a00_ew_rebuild.json
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.csv as pacsv

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2lib import PROC, RESV2, SEED

np.random.seed(SEED)
EW_DIR = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/02-datasets/data/raw/epc")
BAND = {c: i for i, c in enumerate("ABCDEFG")}
EPOCH = pd.Timestamp("1970-01-01")
ERA_DAYS = [(pd.Timestamp(d) - EPOCH).days
            for d in ("2014-12-08", "2017-11-19", "2025-06-15")]
YEARS = list(range(2012, 2027))
P1 = ["uprn", "lodgement_date", "current_energy_rating"]
P2 = ["certificate_number", "uprn", "lodgement_date", "inspection_date",
      "current_energy_rating", "current_energy_efficiency", "report_type",
      "transaction_type", "built_form", "property_type", "total_floor_area",
      "mainheat_description", "walls_description", "roof_description",
      "windows_description"]


def read_cols(f, cols):
    kw = dict(read_options=pacsv.ReadOptions(block_size=1 << 25),
              convert_options=pacsv.ConvertOptions(
                  include_columns=cols,
                  column_types={c: pa.string() for c in cols}))
    try:
        t = pacsv.read_csv(f, parse_options=pacsv.ParseOptions(
            invalid_row_handler=lambda r: "skip"), **kw)
    except pa.ArrowInvalid:
        t = pacsv.read_csv(f, parse_options=pacsv.ParseOptions(
            invalid_row_handler=lambda r: "skip", newlines_in_values=True), **kw)
    return t.to_pandas()


def hash_col(s):
    h = pd.util.hash_pandas_object(s.astype("string"), index=False)
    o = h.to_numpy(dtype=np.uint64, copy=True)
    o[(s.isna() | (s == "")).to_numpy()] = 0
    return o


def blake_hash(s):
    return np.array([int.from_bytes(
        hashlib.blake2b(str(x).encode(), digest_size=8).digest(), "big")
        for x in s.fillna("").to_numpy()], dtype=np.uint64)


class Vocab:
    def __init__(self):
        self.d = {"__NULL__": 0}

    def codes(self, s):
        v = s.fillna("__NULL__").replace("", "__NULL__")
        for x in sorted(set(v.unique()) - self.d.keys()):
            self.d[x] = len(self.d)
        return v.map(self.d).to_numpy(dtype=np.int16)


def main():
    t0 = time.time()
    uprns = []
    for y in YEARS:
        f = EW_DIR / f"certificates-{y}.csv"
        if not f.exists():
            continue
        d = read_cols(f, P1)
        u = pd.to_numeric(d["uprn"], errors="coerce")
        day = pd.to_datetime(d["lodgement_date"], errors="coerce",
                             format="%Y-%m-%d")
        b = d["current_energy_rating"].map(BAND)
        k = (u.notna() & day.notna() & b.notna()).to_numpy()
        uprns.append(u.to_numpy("float64")[k].astype("int64"))
        print(f"  p1 {y} ({time.time()-t0:.0f}s)", flush=True)
    allu = np.concatenate(uprns); del uprns
    vc = pd.Series(allu).value_counts()
    repeat = pd.Index(vc.index[vc >= 2].to_numpy(dtype="int64"))
    del allu, vc

    vt, vb, vp = Vocab(), Vocab(), Vocab()
    parts = []
    for y in YEARS:
        f = EW_DIR / f"certificates-{y}.csv"
        if not f.exists():
            continue
        d = read_cols(f, P2)
        u = pd.to_numeric(d["uprn"], errors="coerce")
        iu = u.fillna(-1).astype("int64")
        day = pd.to_datetime(d["lodgement_date"], errors="coerce",
                             format="%Y-%m-%d")
        b = d["current_energy_rating"].map(BAND)
        k = (u.notna() & day.notna() & b.notna() & iu.isin(repeat)).to_numpy()
        d = d.loc[k].reset_index(drop=True)
        insp = pd.to_datetime(d["inspection_date"], errors="coerce",
                              format="%Y-%m-%d")
        parts.append(pd.DataFrame({
            "uprn": u.to_numpy("float64")[k].astype("int64"),
            "day": (day[k] - EPOCH).dt.days.to_numpy("int32"),
            "insp_day": (insp - EPOCH).dt.days.fillna(-1).to_numpy("int32"),
            "band": b[k].to_numpy("int8"),
            "score": pd.to_numeric(d["current_energy_efficiency"],
                                   errors="coerce").fillna(-1).to_numpy("int16"),
            "rt": pd.to_numeric(d["report_type"], errors="coerce")
                    .fillna(-1).to_numpy("int16"),
            "txn": vt.codes(d["transaction_type"]),
            "bf": vb.codes(d["built_form"]),
            "pt": vp.codes(d["property_type"]),
            "tfa": pd.to_numeric(d["total_floor_area"],
                                 errors="coerce").round(1).to_numpy("float32"),
            "heat": hash_col(d["mainheat_description"]),
            "walls": hash_col(d["walls_description"]),
            "roof": hash_col(d["roof_description"]),
            "windows": hash_col(d["windows_description"]),
            "cert_hash": blake_hash(d["certificate_number"]),
        }))
        print(f"  p2 {y} kept {int(k.sum()):,} ({time.time()-t0:.0f}s)",
              flush=True)
    df = pd.concat(parts, ignore_index=True); del parts
    payload = [c for c in df.columns if c != "cert_hash"]
    n_before = len(df)
    # dedup on the ORIGINAL payload columns so the population matches
    # 02_ew_build.py exactly; among exact duplicates keep the smallest hash
    df = (df.sort_values(payload + ["cert_hash"], kind="mergesort")
            .drop_duplicates(subset=payload, keep="first")
            .reset_index(drop=True))
    era = np.zeros(len(df), dtype=np.int8)
    for i, bnd in enumerate(ERA_DAYS):
        era[df["day"].to_numpy() >= bnd] = i + 1
    df["era"] = era

    # ---- the only change: hash tie-break, no outcome in the sort key
    df = df.sort_values(["uprn", "day", "insp_day", "cert_hash"],
                        kind="mergesort").reset_index(drop=True)
    a = df.iloc[:-1].reset_index(drop=True)
    z = df.iloc[1:].reset_index(drop=True)
    same = a["uprn"].to_numpy() == z["uprn"].to_numpy()
    P = pd.DataFrame({
        "uprn": a["uprn"].to_numpy()[same],
        "day0": a["day"].to_numpy()[same], "day1": z["day"].to_numpy()[same],
        "gap": (z["day"].to_numpy() - a["day"].to_numpy())[same],
        "insp0": a["insp_day"].to_numpy()[same],
        "insp1": z["insp_day"].to_numpy()[same],
        "band0": a["band"].to_numpy()[same], "band1": z["band"].to_numpy()[same],
        "era0": a["era"].to_numpy()[same], "era1": z["era"].to_numpy()[same],
        "rt0": a["rt"].to_numpy()[same], "rt1": z["rt"].to_numpy()[same],
        "txn1": z["txn"].to_numpy()[same], "pt0": a["pt"].to_numpy()[same],
        "hash0": a["cert_hash"].to_numpy()[same],
        "hash1": z["cert_hash"].to_numpy()[same],
    })
    bad = {vb.d["__NULL__"]}
    if "Not Recorded" in vb.d:
        bad.add(vb.d["Not Recorded"])
    bf0, bf1 = a["bf"].to_numpy()[same], z["bf"].to_numpy()[same]
    pt0, pt1 = a["pt"].to_numpy()[same], z["pt"].to_numpy()[same]
    t0a, t1a = a["tfa"].to_numpy()[same], z["tfa"].to_numpy()[same]
    same_bf = (bf0 == bf1) & ~np.isin(bf0, list(bad)) & ~np.isin(bf1, list(bad))
    same_pt = (pt0 == pt1) & (pt0 != vp.d["__NULL__"])
    tok = ~np.isnan(t0a) & ~np.isnan(t1a)
    fab = np.ones(int(same.sum()), bool)
    for c in ("heat", "walls", "roof", "windows"):
        c0, c1 = a[c].to_numpy()[same], z[c].to_numpy()[same]
        fab &= (c0 == c1) & (c0 != 0)
    P["core_strict"] = same_bf & same_pt & tok & (t0a == t1a)
    P["fabric_strict"] = P["core_strict"].to_numpy() & fab
    P["same_era"] = P["era0"].to_numpy() == P["era1"].to_numpy()
    P["same_rt"] = P["rt0"].to_numpy() == P["rt1"].to_numpy()
    P.to_parquet(PROC / "ew_pairs_hash.parquet", index=False)

    g = P["gap"].to_numpy()
    head = ((g >= 1) & (g <= 730) & P["same_era"].to_numpy()
            & P["same_rt"].to_numpy() & P["fabric_strict"].to_numpy())
    dis = P["band0"].to_numpy() != P["band1"].to_numpy()
    old = pd.read_parquet(PROC / "ew_pairs.parquet",
                          columns=["gap", "band0", "band1", "same_era",
                                   "same_rt", "fabric_strict"])
    og = old["gap"].to_numpy()
    ohead = ((og >= 1) & (og <= 730) & old["same_era"].to_numpy()
             & old["same_rt"].to_numpy() & old["fabric_strict"].to_numpy())
    odis = old["band0"].to_numpy() != old["band1"].to_numpy()
    out = {"seed": SEED, "rows_pass2": n_before, "rows_after_dedup": len(df),
           "pairs": int(len(P)),
           "sort_key": "uprn, lodgement day, inspection day, certificate hash",
           "headline_n_hash": int(head.sum()),
           "headline_rate_hash": round(float(dis[head].mean()), 6),
           "headline_n_original": int(ohead.sum()),
           "headline_rate_original": round(float(odis[ohead].mean()), 6),
           "runtime_s": round(time.time() - t0, 1)}
    (RESV2 / "a00_ew_rebuild.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out))


if __name__ == "__main__":
    main()
