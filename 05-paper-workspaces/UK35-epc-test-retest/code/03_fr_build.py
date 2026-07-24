#!/usr/bin/env python3
"""
03_fr_build.py - UK35 G1: full France BAN-key pair build from the
per-departement parquets downloaded by 01_fr_download.py.

Keys:
  maison: identifiant_ban alone (a BAN address is one dwelling for a
          single-family house).
  appartement: identifiant_ban plus the normalised dwelling-level address
          supplement complement_adresse_logement (the disambiguation the
          Stage-0 gate required). Pairs where both certificates carry a
          floor number (numero_etage_appartement) that DISAGREES are
          flagged as key conflicts and excluded from the headline
          population: identical complement with different floors is
          evidence the key spans two dwellings.

Same-day handling: pairs with a zero-day gap on the establishment date are
never in the headline band (which requires gap >= 1 day); they are counted
and characterised separately, including their disagreement rate.

Method sub-era within the post-July-2021 instrument: boundary 2024-07-01,
the in-force date of the March 2024 small-dwelling adjustment. Pairs
straddling the boundary are the instrument-change measurement, reported
separately.

Outputs: data/processed/fr_pairs.parquet, results/fr_build.json.
Deterministic: SEED=0, exhaustive over all downloaded departements,
mergesort, fixed hash key.
"""

from __future__ import annotations

import json
import re
import time
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parent.parent
RAW = WS / "data" / "raw" / "fr_dpe"
PROC = WS / "data" / "processed"
RES = WS / "results"
PROC.mkdir(parents=True, exist_ok=True)

BAND = {c: i for i, c in enumerate("ABCDEFG")}
EPOCH = pd.Timestamp("1970-01-01")
ERA_BOUNDARY = (pd.Timestamp("2024-07-01") - EPOCH).days  # small-dwelling
_ws = re.compile(r"[^0-9A-Z]+")


def norm_text(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).upper()
    return _ws.sub(" ", s).strip()


def hash_col(s: pd.Series) -> np.ndarray:
    """Deterministic uint64 hash; nulls and empty strings forced to 0."""
    h = pd.util.hash_pandas_object(s.astype("string"), index=False)
    out = h.to_numpy(dtype=np.uint64, copy=True)
    out[(s.isna() | (s.astype("string") == "")).to_numpy()] = 0
    return out


def build_dept(f: Path) -> tuple[pd.DataFrame, dict]:
    df = pd.read_parquet(f)
    stats: dict = {"rows": len(df)}
    dt = pd.to_datetime(df["date_etablissement_dpe"], errors="coerce",
                        format="mixed")
    dv = pd.to_datetime(df["date_visite_diagnostiqueur"], errors="coerce",
                        format="mixed")
    df["band"] = df["etiquette_dpe"].map(BAND)
    usable = dt.notna() & df["band"].notna()
    df = df.loc[usable].copy()
    dt, dv = dt[usable], dv[usable]
    df["day"] = ((dt - EPOCH).dt.days).astype("int32")
    df["vday"] = ((dv - EPOCH).dt.days).fillna(-1).astype("int32")
    stats["usable"] = len(df)

    # one row per certificate number, deterministic keep-first
    df = df.sort_values(["numero_dpe", "day"], kind="mergesort")
    n0 = len(df)
    df = df.drop_duplicates(subset="numero_dpe", keep="first")
    stats["dup_numero_dpe_dropped"] = int(n0 - len(df))

    df["band"] = df["band"].astype("int8")
    df["surface"] = pd.to_numeric(df["surface_habitable_logement"],
                                  errors="coerce").round(1)
    df["era"] = (df["day"].to_numpy() >= ERA_BOUNDARY).astype("int8")
    df["per_h"] = hash_col(df["periode_construction"])
    df["hen_h"] = hash_col(df["type_energie_principale_chauffage"])
    df["hgen_h"] = hash_col(df["type_generateur_chauffage_principal"])
    df["ver_h"] = hash_col(df["version_dpe"])
    et = pd.to_numeric(df["numero_etage_appartement"], errors="coerce")
    df["etage"] = et.fillna(-1).astype("int16")

    # register-wide distribution for the selection attack
    tb = df["type_batiment"].fillna("__NULL__")
    stats["band_by_type"] = {
        f"{'ABCDEFG'[int(b)]}|{t}": int(n) for (b, t), n in
        pd.crosstab(df["band"], tb).stack().items() if n > 0}

    ban = df["identifiant_ban"]
    is_m = (df["type_batiment"] == "maison") & ban.notna()
    is_a = (df["type_batiment"] == "appartement") & ban.notna()
    comp = df["complement_adresse_logement"].map(
        lambda x: norm_text(x) if isinstance(x, str) else "")
    has_comp = comp != ""
    stats["n_maison_with_ban"] = int(is_m.sum())
    stats["n_appart_with_ban"] = int(is_a.sum())
    stats["n_appart_with_complement"] = int((is_a & has_comp).sum())

    frames = []
    for label, mask, key in (
        ("maison", is_m, "M|" + ban.astype("string")),
        ("appart", is_a & has_comp,
         "A|" + ban.astype("string") + "|" + comp.astype("string")),
    ):
        sub = df.loc[mask, ["day", "vday", "band", "surface", "era",
                            "per_h", "hen_h", "hgen_h", "ver_h",
                            "etage"]].copy()
        sub["key"] = key[mask]
        sub = sub.sort_values(["key", "day", "vday", "band"],
                              kind="mergesort").reset_index(drop=True)
        a = sub.iloc[:-1].reset_index(drop=True)
        z = sub.iloc[1:].reset_index(drop=True)
        same = a["key"].to_numpy() == z["key"].to_numpy()
        if not same.any():
            continue
        p = pd.DataFrame({
            "kind": label,
            "dept": f.stem.replace("dept_", ""),
            "day0": a["day"].to_numpy()[same],
            "day1": z["day"].to_numpy()[same],
            "gap": (z["day"].to_numpy() - a["day"].to_numpy())[same],
            "vday0": a["vday"].to_numpy()[same],
            "vday1": z["vday"].to_numpy()[same],
            "band0": a["band"].to_numpy()[same],
            "band1": z["band"].to_numpy()[same],
            "surf0": a["surface"].to_numpy()[same],
            "surf1": z["surface"].to_numpy()[same],
            "era0": a["era"].to_numpy()[same],
            "era1": z["era"].to_numpy()[same],
            "per0": a["per_h"].to_numpy()[same],
            "per1": z["per_h"].to_numpy()[same],
            "hen0": a["hen_h"].to_numpy()[same],
            "hen1": z["hen_h"].to_numpy()[same],
            "hgen0": a["hgen_h"].to_numpy()[same],
            "hgen1": z["hgen_h"].to_numpy()[same],
            "ver0": a["ver_h"].to_numpy()[same],
            "ver1": z["ver_h"].to_numpy()[same],
            "et0": a["etage"].to_numpy()[same],
            "et1": z["etage"].to_numpy()[same],
        })
        p["key_hash"] = pd.util.hash_pandas_object(
            a["key"][same].astype("string"), index=False).to_numpy()
        frames.append(p)
    pairs = (pd.concat(frames, ignore_index=True) if frames
             else pd.DataFrame())
    stats["n_pairs"] = len(pairs)
    return pairs, stats


def main() -> None:
    t0 = time.time()
    # G2 analysis set: the pre-registered deterministic subset, the first
    # 34 departement codes in lexicographic order (codes <= "33",
    # including 2A and 2B). Fixed before any pair statistic was computed
    # on it; the downloader continues towards the full census and the
    # build extends by widening this rule.
    files = [f for f in sorted(RAW.glob("dept_*.parquet"))
             if f.stem.replace("dept_", "") <= "33"]
    if len(files) < 34:
        raise SystemExit(f"only {len(files)} of the 34 pre-registered "
                         "G2-subset departements are downloaded; run "
                         "01_fr_download.py further first")
    out: dict = {"seed": SEED, "date": time.strftime("%Y-%m-%d"),
                 "g2_subset_rule":
                     "code_departement_ban <= '33' (lexicographic), "
                     "34 departements, pre-registered before any pair "
                     "statistic was computed on the subset",
                 "n_departement_files": len(files),
                 "departements": [f.stem.replace("dept_", "")
                                  for f in files]}
    all_pairs = []
    per_dept: dict = {}
    band_by_type: dict[str, int] = {}
    tot = {"rows": 0, "usable": 0, "n_maison_with_ban": 0,
           "n_appart_with_ban": 0, "n_appart_with_complement": 0,
           "dup_numero_dpe_dropped": 0}
    for f in files:
        pairs, stats = build_dept(f)
        if len(pairs):
            all_pairs.append(pairs)
        for k, v in stats.pop("band_by_type", {}).items():
            band_by_type[k] = band_by_type.get(k, 0) + v
        for k in tot:
            tot[k] += stats.get(k, 0)
        per_dept[f.stem.replace("dept_", "")] = stats
        if len(per_dept) % 20 == 0:
            print(f"  {len(per_dept)} departements "
                  f"({time.time()-t0:.0f}s)", flush=True)
    pairs = pd.concat(all_pairs, ignore_index=True)
    del all_pairs

    # appartement key-conflict flag: both floors recorded and different
    conflict = ((pairs["kind"] == "appart")
                & (pairs["et0"] >= 0) & (pairs["et1"] >= 0)
                & (pairs["et0"] != pairs["et1"]))
    pairs["key_conflict"] = conflict.to_numpy()
    pairs.to_parquet(PROC / "fr_pairs.parquet", index=False)

    g = pairs["gap"].to_numpy()
    out["totals"] = tot
    out["register_band_by_type"] = band_by_type
    out["pairs"] = {
        "n_pairs": len(pairs),
        "by_kind": {k: int(v) for k, v in
                    pairs["kind"].value_counts().items()},
        "n_same_day": int((g == 0).sum()),
        "n_le2y": int(((g > 0) & (g <= 730)).sum()),
        "n_over_2y": int((g > 730).sum()),
        "n_appart_key_conflicts": int(conflict.sum()),
        "same_day_disagree_rate": round(float(
            (pairs.loc[g == 0, "band0"]
             != pairs.loc[g == 0, "band1"]).mean()), 4),
        "cross_era_pairs": int(
            (pairs["era0"] != pairs["era1"]).sum()),
    }
    out["per_departement"] = per_dept
    out["assessor_field_check"] = {
        "verdict": ("absent: the dpe03existant open schema (230 fields) "
                    "carries no assessor identifier; only "
                    "date_visite_diagnostiqueur (visit date) refers to "
                    "the diagnostician")}
    out["runtime_seconds"] = round(time.time() - t0, 1)
    (RES / "fr_build.json").write_text(json.dumps(out, indent=2))
    print(f"FR build done: {len(pairs):,} pairs in "
          f"{time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
