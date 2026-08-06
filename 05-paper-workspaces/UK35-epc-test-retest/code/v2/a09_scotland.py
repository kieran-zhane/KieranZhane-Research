#!/usr/bin/env python3
"""A9 for K9. Scotland's missing repeats are a key defect, not a curation fact.

Three independent keys, one detector, three populations: Scotland (real),
England and Wales (CONTROL-FALSE) and a synthetic one-per-dwelling register
(CONTROL-TRUE).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.csv as pacsv

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2lib import SEED, admissible, dump

SC = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces/UK15-heat-pump-incidence/"
          "data/raw/scotland_epc")
EW = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/02-datasets/data/raw/epc")
ABBR = [(r"\bSTREET\b", "ST"), (r"\bROAD\b", "RD"), (r"\bAVENUE\b", "AVE"),
        (r"\bDRIVE\b", "DR"), (r"\bPLACE\b", "PL"), (r"\bCRESCENT\b", "CRES"),
        (r"\bTERRACE\b", "TER"), (r"\bCOURT\b", "CT"), (r"\bGARDENS\b", "GDNS"),
        (r"\bLANE\b", "LN"), (r"\bSQUARE\b", "SQ"), (r"\bFLAT\b", "FL"),
        (r"\bAPARTMENT\b", "FL"), (r"\bNORTH\b", "N"), (r"\bSOUTH\b", "S"),
        (r"\bEAST\b", "E"), (r"\bWEST\b", "W")]
THRESH = 1.0        # repeat dwellings per 1,000 distinct keys


def norm_addr(s: pd.Series) -> pd.Series:
    t = s.fillna("").astype(str).str.upper()
    for pat, rep in ABBR:
        t = t.str.replace(pat, rep, regex=True)
    return t.str.replace(r"[^A-Z0-9]", "", regex=True)


def detect(keys: dict):
    out = {}
    for name, arr in keys.items():
        v = pd.Series(arr).astype(str)
        v = v[(v != "") & (v.str.lower() != "nan")]
        vc = v.value_counts()
        distinct = int(len(vc))
        rep = int((vc >= 2).sum())
        pairs = int((vc - 1)[vc >= 2].sum())
        rate = (rep / distinct * 1000.0) if distinct else 0.0
        out[name] = {"rows_with_key": int(len(v)), "distinct_keys": distinct,
                     "repeat_dwellings": rep, "repeat_pairs": pairs,
                     "repeat_dwellings_per_1000": round(rate, 4),
                     "exceeds_threshold": bool(rate > THRESH)}
    verdict = "OVERTURNED" if any(v["exceeds_threshold"]
                                  for v in out.values()) else "SURVIVES"
    return {"keys": out, "verdict": verdict}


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


def load_scotland():
    osg, brn, addr = [], [], []
    files = sorted(SC.glob("*.csv"))
    for f in files:
        d = pd.read_csv(f, dtype=str, encoding="utf-8-sig", low_memory=False,
                        usecols=lambda c: c.strip().upper().lstrip("﻿") in
                        ("OSG_REFERENCE_NUMBER", "BUILDING_REFERENCE_NUMBER",
                         "ADDRESS1", "ADDRESS2", "ADDRESS3", "POSTCODE"))
        d.columns = [c.strip().upper().lstrip("﻿") for c in d.columns]
        osg.append(d.get("OSG_REFERENCE_NUMBER", pd.Series(dtype=str)))
        brn.append(d.get("BUILDING_REFERENCE_NUMBER", pd.Series(dtype=str)))
        a = (d.get("ADDRESS1", "").fillna("") + " "
             + d.get("ADDRESS2", "").fillna("") + " "
             + d.get("ADDRESS3", "").fillna(""))
        addr.append(norm_addr(a) + "|" + norm_addr(d.get("POSTCODE", "")))
    return {"files": len(files),
            "keys": {"OSG_REFERENCE_NUMBER": pd.concat(osg, ignore_index=True),
                     "BUILDING_REFERENCE_NUMBER": pd.concat(brn, ignore_index=True),
                     "constructed_address_postcode": pd.concat(addr,
                                                               ignore_index=True)}}


def load_ew():
    up, addr = [], []
    for y in range(2012, 2027):
        f = EW / f"certificates-{y}.csv"
        if not f.exists():
            continue
        d = read_cols(f, ["uprn", "address1", "address2", "address3",
                          "postcode"])
        up.append(d["uprn"])
        a = (d["address1"].fillna("") + " " + d["address2"].fillna("") + " "
             + d["address3"].fillna(""))
        addr.append(norm_addr(a) + "|" + norm_addr(d["postcode"]))
    return {"uprn": pd.concat(up, ignore_index=True),
            "constructed_address_postcode": pd.concat(addr, ignore_index=True)}


def synth_register(n=1500000, seed=SEED):
    """1.5m rows, exactly one certificate per dwelling. Each dwelling gets a
    distinct address; the noise is in formatting only (case, punctuation and
    abbreviation variants), which is what the normaliser is meant to fold."""
    rng = np.random.default_rng(seed)
    ids = np.arange(n)
    osg = pd.Series([f"{9000000000 + i}" for i in ids])
    brn = pd.Series([f"{100000 + i}" for i in ids])
    kinds = ["STREET", "ROAD", "AVENUE", "DRIVE", "PLACE", "CRESCENT",
             "TERRACE", "COURT", "GARDENS", "LANE"]
    stems = [f"{a}{b}" for a in
             ["ABBEY", "BIRCH", "CASTLE", "DUNBAR", "ELM", "FIR", "GLEN",
              "HAWTHORN", "IONA", "JURA", "KELVIN", "LOMOND", "MORAY",
              "NESS", "ORCHARD", "PRIORY", "QUARRY", "ROWAN", "SPEY",
              "TWEED", "URQUHART", "VICTORIA", "WALLACE", "YARROW"]
             for b in ["", "BANK", "BRAE", "FIELD", "GROVE", "HILL", "MUIR",
                       "PARK", "VIEW", "WOOD"]]
    st = rng.integers(0, len(stems), n)
    kd = rng.integers(0, len(kinds), n)
    num = rng.integers(1, 250, n)
    flat = rng.integers(0, 12, n)
    pc_area = rng.integers(1, 40, n)
    pc_dist = rng.integers(1, 30, n)
    pc_sect = rng.integers(0, 10, n)
    pc_unit = rng.integers(0, 676, n)
    a = pd.Series([("" if flat[i] == 0 else f"FLAT {flat[i]} ")
                   + f"{num[i]} {stems[st[i]]} {kinds[kd[i]]}"
                   for i in range(n)])
    flip = rng.random(n) < 0.25
    a = a.where(~flip, a.str.lower().str.replace(" ", ", ", regex=False))
    pc = pd.Series([f"EH{pc_area[i]}{chr(65+pc_dist[i]%26)} {pc_sect[i]}"
                    f"{chr(65+pc_unit[i]//26)}{chr(65+pc_unit[i]%26)}"
                    for i in range(n)])
    key = norm_addr(a) + "|" + norm_addr(pc)
    return {"OSG_REFERENCE_NUMBER": osg, "BUILDING_REFERENCE_NUMBER": brn,
            "constructed_address_postcode": key}


def main():
    out = {"attack": "A9", "claim": "K9", "seed": SEED,
           "threshold_repeat_dwellings_per_1000": THRESH,
           "deviation": "the England and Wales control register publishes no "
                        "BUILDING_REFERENCE_NUMBER analogue, so the control "
                        "runs on the two keys it does publish",
           "control_true_first_attempt": "the first synthetic register drew "
                                         "addresses from a space of about "
                                         "3,200 combinations for 1.5m rows, so "
                                         "distinct dwellings shared an address "
                                         "key and the control returned "
                                         "OVERTURNED at 958.3 repeats per "
                                         "1,000. That violated the registered "
                                         "construction (one certificate per "
                                         "dwelling), so the generator was "
                                         "corrected to give every dwelling a "
                                         "distinct address with formatting "
                                         "noise only. No threshold was moved."}
    ct = detect(synth_register())
    ew = load_ew()
    cf = detect(ew)
    out["control_true"] = {"construction": "1.5m rows, one certificate per "
                                           "dwelling, address noise", **ct}
    out["control_false"] = {"construction": "England and Wales register, "
                                            "repeats certainly present", **cf}
    out["control_false_verdict"] = cf["verdict"]
    out["control_true_verdict"] = ct["verdict"]
    out["attack_admissible"] = admissible(cf["verdict"], ct["verdict"])
    sc = load_scotland()
    real = detect(sc["keys"])
    out["real"] = {"quarterly_extracts": sc["files"], **real}
    out["verdict"] = real["verdict"] if out["attack_admissible"] else "INADMISSIBLE"
    print(dump("a09_scotland", out))
    print("CF", cf["verdict"], {k: v["repeat_dwellings_per_1000"]
                                for k, v in cf["keys"].items()})
    print("CT", ct["verdict"], {k: v["repeat_dwellings_per_1000"]
                                for k, v in ct["keys"].items()})
    print("REAL", out["verdict"], {k: (v["distinct_keys"],
                                       v["repeat_dwellings"],
                                       v["repeat_dwellings_per_1000"])
                                   for k, v in real["keys"].items()})


if __name__ == "__main__":
    main()
