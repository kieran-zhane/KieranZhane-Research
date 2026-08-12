#!/usr/bin/env python3
"""
02_ew_build.py - UK35 G1: England and Wales repeat-certificate pair build
with the characteristics-identical restriction and RdSAP-revision dating.

Two passes over the 16 on-disk certificate files (21 GB, never copied):
  pass 1: usable rows (valid UPRN, date, band), register-wide band and
          property-type distribution (the reweighting target for the
          selection attack), and the set of UPRNs with 2+ certificates;
  pass 2: full characteristic fields for repeat-UPRN rows only, string
          characteristics stored as deterministic 64-bit hashes
          (pandas.util.hash_pandas_object, fixed default key).

RdSAP revision eras, assigned by lodgement date (in-force dates verified
against BRE convention documents and scheme announcements, cited in
RESULTS.md):
  era 0: to 2014-12-07            RdSAP 2009 (v9.90/9.91)
  era 1: 2014-12-08 to 2017-11-18 RdSAP 2012 v9.92
  era 2: 2017-11-19 to 2025-06-14 RdSAP 2012 v9.93/9.94
  era 3: from 2025-06-15          RdSAP 10

Outputs: data/processed/ew_pairs.parquet (consecutive same-UPRN pairs with
characteristic-equality flags), results/ew_build.json.

Assessor-identifier field check: the script records the full column list of
the on-disk register and whether any assessor/inspector identifier exists.

Deterministic: SEED=0, mergesort throughout, fixed hash key.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.csv as pacsv

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parent.parent
PROC = WS / "data" / "processed"
RES = WS / "results"
PROC.mkdir(parents=True, exist_ok=True)

EW_DIR = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/02-datasets/data/raw/epc"
)

BAND = {c: i for i, c in enumerate("ABCDEFG")}
EPOCH = pd.Timestamp("1970-01-01")

ERA_BOUNDS = [
    ("2014-12-08", "RdSAP 2012 v9.92 in force"),
    ("2017-11-19", "RdSAP 2012 v9.93 in force"),
    ("2025-06-15", "RdSAP 10 in force"),
]
ERA_DAYS = [(pd.Timestamp(d) - EPOCH).days for d, _ in ERA_BOUNDS]
ERA_NAMES = ["RdSAP2009", "RdSAP2012_v992", "RdSAP2012_v993_994", "RdSAP10"]


def to_days(dt: pd.Series) -> pd.Series:
    return (dt - EPOCH).dt.days


def era_of(day: np.ndarray) -> np.ndarray:
    e = np.zeros(len(day), dtype=np.int8)
    for i, b in enumerate(ERA_DAYS):
        e[day >= b] = i + 1
    return e


def read_csv_cols(f: Path, cols: list[str],
                  block_size: int = 1 << 25) -> pd.DataFrame:
    kw = dict(
        read_options=pacsv.ReadOptions(block_size=block_size),
        convert_options=pacsv.ConvertOptions(
            include_columns=cols,
            column_types={c: pa.string() for c in cols}),
    )
    try:
        tab = pacsv.read_csv(f, parse_options=pacsv.ParseOptions(
            invalid_row_handler=lambda row: "skip"), **kw)
    except pa.ArrowInvalid:
        tab = pacsv.read_csv(f, parse_options=pacsv.ParseOptions(
            invalid_row_handler=lambda row: "skip",
            newlines_in_values=True), **kw)
    return tab.to_pandas()


def hash_col(s: pd.Series) -> np.ndarray:
    """Deterministic uint64 hash; nulls AND empty strings forced to 0
    (the register stores missing text fields as empty strings)."""
    h = pd.util.hash_pandas_object(s.astype("string"), index=False)
    out = h.to_numpy(dtype=np.uint64, copy=True)
    out[(s.isna() | (s == "")).to_numpy()] = 0
    return out


class Vocab:
    """Global string-to-code mapping, deterministic (insertion by sorted
    new values per chunk). Empty strings are mapped to __NULL__."""

    def __init__(self) -> None:
        self.d: dict[str, int] = {"__NULL__": 0}

    def codes(self, s: pd.Series) -> np.ndarray:
        vals = s.fillna("__NULL__").replace("", "__NULL__")
        new = sorted(set(vals.unique()) - self.d.keys())
        for v in new:
            self.d[v] = len(self.d)
        return vals.map(self.d).to_numpy(dtype=np.int16)


YEARS = list(range(2012, 2027))
P1_COLS = ["uprn", "lodgement_date", "current_energy_rating",
           "property_type"]
P2_COLS = ["uprn", "lodgement_date", "inspection_date",
           "current_energy_rating", "current_energy_efficiency",
           "report_type", "transaction_type", "built_form", "property_type",
           "total_floor_area", "mainheat_description", "walls_description",
           "roof_description", "windows_description"]


def main() -> None:
    t0 = time.time()
    out: dict = {"seed": SEED, "date": time.strftime("%Y-%m-%d")}

    # assessor-identifier field check on the register header
    with open(EW_DIR / "certificates-2020.csv") as fh:
        header = fh.readline().strip().split(",")
    assessor_like = [c for c in header if any(
        k in c.lower() for k in ("assessor", "inspector", "surveyor",
                                 "scheme", "company", "certifier"))
        and "authority" not in c.lower()]
    out["assessor_field_check"] = {
        "n_columns": len(header),
        "assessor_like_columns": assessor_like,
        # The earlier wording asserted an absence. Attack A12 overturned that
        # claim: a name search is not specific enough to license one, and the
        # column-profile rule written to replace it fires on address, place-name
        # and fabric-description columns. The verdict now records only what the
        # search did, which is all it can support.
        "verdict": ("no column name in the published E&W bulk register matches "
                    "the assessor, inspector, surveyor, scheme, company or "
                    "certifier search terms; a name search cannot license an "
                    "absence claim, see attacks/V2-RUN.md A12"
                    if not assessor_like else "present: see list"),
    }

    # ---------------- pass 1: usable rows, register distribution, repeats
    uprns = []
    band_pt: dict[tuple[str, str], int] = {}
    n_rows = 0
    n_usable = 0
    for y in YEARS:
        f = EW_DIR / f"certificates-{y}.csv"
        if not f.exists():
            continue
        d = read_csv_cols(f, P1_COLS)
        n_rows += len(d)
        u = pd.to_numeric(d["uprn"], errors="coerce")
        day = pd.to_datetime(d["lodgement_date"], errors="coerce",
                             format="%Y-%m-%d")
        b = d["current_energy_rating"].map(BAND)
        keep = (u.notna() & day.notna() & b.notna()).to_numpy()
        n_usable += int(keep.sum())
        uprns.append(u.to_numpy(dtype="float64")[keep].astype("int64"))
        ct = (d.loc[keep, ["current_energy_rating", "property_type"]]
              .fillna("__NULL__").value_counts())
        for (bb, pt), n in ct.items():
            band_pt[(bb, pt)] = band_pt.get((bb, pt), 0) + int(n)
        print(f"  pass1 {y}: {len(d):,} rows ({time.time()-t0:.0f}s)",
              flush=True)
    allu = np.concatenate(uprns)
    del uprns
    vc = pd.Series(allu).value_counts()
    repeat = pd.Index(vc.index[vc >= 2].to_numpy(dtype="int64"))
    out["pass1"] = {
        "n_certificate_rows": n_rows,
        "n_usable_rows": n_usable,
        "n_distinct_dwellings": int(len(vc)),
        "n_repeat_dwellings": int(len(repeat)),
    }
    out["register_band_property_counts"] = {
        f"{b}|{p}": n for (b, p), n in sorted(band_pt.items())}
    del allu, vc

    # ---------------- pass 2: characteristics for repeat dwellings
    vocab_txn, vocab_bf, vocab_pt = Vocab(), Vocab(), Vocab()
    parts = []
    for y in YEARS:
        f = EW_DIR / f"certificates-{y}.csv"
        if not f.exists():
            continue
        d = read_csv_cols(f, P2_COLS)
        u = pd.to_numeric(d["uprn"], errors="coerce")
        iu = u.fillna(-1).astype("int64")
        day = pd.to_datetime(d["lodgement_date"], errors="coerce",
                             format="%Y-%m-%d")
        b = d["current_energy_rating"].map(BAND)
        keep = (u.notna() & day.notna() & b.notna()
                & iu.isin(repeat)).to_numpy()
        d = d.loc[keep].reset_index(drop=True)
        insp = pd.to_datetime(d["inspection_date"], errors="coerce",
                              format="%Y-%m-%d")
        score = pd.to_numeric(d["current_energy_efficiency"],
                              errors="coerce")
        tfa = pd.to_numeric(d["total_floor_area"], errors="coerce").round(1)
        parts.append(pd.DataFrame({
            "uprn": u.to_numpy(dtype="float64")[keep].astype("int64"),
            "day": to_days(day[keep]).to_numpy(dtype="int32"),
            "insp_day": to_days(insp).fillna(-1).to_numpy(dtype="int32"),
            "band": b[keep].to_numpy(dtype="int8"),
            "score": score.fillna(-1).to_numpy(dtype="int16"),
            "rt": pd.to_numeric(d["report_type"], errors="coerce")
                    .fillna(-1).to_numpy(dtype="int16"),
            "txn": vocab_txn.codes(d["transaction_type"]),
            "bf": vocab_bf.codes(d["built_form"]),
            "pt": vocab_pt.codes(d["property_type"]),
            "tfa": tfa.to_numpy(dtype="float32"),
            "heat": hash_col(d["mainheat_description"]),
            "walls": hash_col(d["walls_description"]),
            "roof": hash_col(d["roof_description"]),
            "windows": hash_col(d["windows_description"]),
        }))
        print(f"  pass2 {y}: kept {keep.sum():,} repeat-dwelling rows "
              f"({time.time()-t0:.0f}s)", flush=True)
    df = pd.concat(parts, ignore_index=True)
    del parts
    n_before = len(df)
    df = df.drop_duplicates()
    df["era"] = era_of(df["day"].to_numpy())
    out["pass2"] = {
        "n_repeat_rows": n_before,
        "n_after_full_dedup": len(df),
        "rows_by_era": {ERA_NAMES[k]: int(v) for k, v in
                        df["era"].value_counts().sort_index().items()},
        "null_rates": {
            "built_form_missing_or_not_recorded": round(float(
                df["bf"].isin([vocab_bf.d["__NULL__"],
                               vocab_bf.d.get("Not Recorded", -99)])
                .mean()), 4),
            "total_floor_area": round(float(df["tfa"].isna().mean()), 4),
            "mainheat": round(float((df["heat"] == 0).mean()), 4),
            "walls": round(float((df["walls"] == 0).mean()), 4),
            "roof": round(float((df["roof"] == 0).mean()), 4),
            "windows": round(float((df["windows"] == 0).mean()), 4),
            "inspection_date": round(
                float((df["insp_day"] < 0).mean()), 4),
            "score": round(float((df["score"] < 0).mean()), 4),
        },
    }

    # ---------------- consecutive pairs
    df = df.sort_values(["uprn", "day", "insp_day", "band", "score", "rt",
                         "txn"], kind="mergesort").reset_index(drop=True)
    a = df.iloc[:-1].reset_index(drop=True)
    z = df.iloc[1:].reset_index(drop=True)
    same = (a["uprn"].to_numpy() == z["uprn"].to_numpy())
    pairs = pd.DataFrame({
        "uprn": a["uprn"].to_numpy()[same],
        "day0": a["day"].to_numpy()[same],
        "day1": z["day"].to_numpy()[same],
        "gap": (z["day"].to_numpy() - a["day"].to_numpy())[same],
        "insp0": a["insp_day"].to_numpy()[same],
        "insp1": z["insp_day"].to_numpy()[same],
        "band0": a["band"].to_numpy()[same],
        "band1": z["band"].to_numpy()[same],
        "score0": a["score"].to_numpy()[same],
        "score1": z["score"].to_numpy()[same],
        "era0": a["era"].to_numpy()[same],
        "era1": z["era"].to_numpy()[same],
        "rt0": a["rt"].to_numpy()[same],
        "rt1": z["rt"].to_numpy()[same],
        "txn1": z["txn"].to_numpy()[same],
        "pt0": a["pt"].to_numpy()[same],
    })
    # invalid built-form codes: missing and the register's explicit
    # "Not Recorded" (carries no information about the dwelling)
    bad_bf = {vocab_bf.d["__NULL__"]}
    if "Not Recorded" in vocab_bf.d:
        bad_bf.add(vocab_bf.d["Not Recorded"])
    null_pt = vocab_pt.d["__NULL__"]
    bf0 = a["bf"].to_numpy()[same]
    bf1 = z["bf"].to_numpy()[same]
    pt0 = a["pt"].to_numpy()[same]
    pt1 = z["pt"].to_numpy()[same]
    tfa0 = a["tfa"].to_numpy()[same]
    tfa1 = z["tfa"].to_numpy()[same]
    bf_valid = ~np.isin(bf0, list(bad_bf)) & ~np.isin(bf1, list(bad_bf))
    same_bf = (bf0 == bf1) & bf_valid
    same_pt = (pt0 == pt1) & (pt0 != null_pt)
    tfa_ok = ~np.isnan(tfa0) & ~np.isnan(tfa1)
    tfa_strict = tfa_ok & (tfa0 == tfa1)
    tol = np.maximum(3.0, 0.05 * (tfa0 + tfa1) / 2)
    tfa_tol = tfa_ok & (np.abs(tfa1 - tfa0) <= tol)
    fab = np.ones(int(same.sum()), dtype=bool)
    for c in ("heat", "walls", "roof", "windows"):
        c0 = a[c].to_numpy()[same]
        c1 = z[c].to_numpy()[same]
        fab &= (c0 == c1) & (c0 != 0)
    pairs["core_strict"] = same_bf & same_pt & tfa_strict
    pairs["core_tol"] = same_bf & same_pt & tfa_tol
    pairs["fabric_strict"] = pairs["core_strict"].to_numpy() & fab
    pairs["fabric_tol"] = pairs["core_tol"].to_numpy() & fab
    pairs["same_era"] = pairs["era0"].to_numpy() == pairs["era1"].to_numpy()
    pairs["same_rt"] = pairs["rt0"].to_numpy() == pairs["rt1"].to_numpy()
    pairs.to_parquet(PROC / "ew_pairs.parquet", index=False)

    g = pairs["gap"].to_numpy()
    le2 = (g > 0) & (g <= 730)
    out["pairs"] = {
        "n_pairs": len(pairs),
        "n_same_day": int((g == 0).sum()),
        "n_le2y": int(le2.sum()),
        "restriction_waterfall_le2y": {
            "raw": int(le2.sum()),
            "within_method(same_era_and_report_type)": int(
                (le2 & pairs["same_era"] & pairs["same_rt"]).sum()),
            "plus_core_strict": int(
                (le2 & pairs["same_era"] & pairs["same_rt"]
                 & pairs["core_strict"]).sum()),
            "plus_fabric_strict": int(
                (le2 & pairs["same_era"] & pairs["same_rt"]
                 & pairs["fabric_strict"]).sum()),
        },
        "pairs_by_era_pair": {
            f"{ERA_NAMES[i]}->{ERA_NAMES[j]}": int(n) for (i, j), n in
            pairs.groupby(["era0", "era1"]).size().items()},
    }
    out["vocab"] = {"transaction_type": vocab_txn.d,
                    "built_form": vocab_bf.d,
                    "property_type": vocab_pt.d}
    out["era_bounds"] = dict(ERA_BOUNDS)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    (RES / "ew_build.json").write_text(json.dumps(out, indent=2))
    print(f"E&W build done: {len(pairs):,} pairs in "
          f"{time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
