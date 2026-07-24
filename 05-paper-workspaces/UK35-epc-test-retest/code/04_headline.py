#!/usr/bin/env python3
"""
04_headline.py - UK35 G2: the named statistic, computed before the attack.

THE STATISTIC THAT CARRIES THE ABSTRACT, named here before any attack is
run (G2 rule): the short-interval (1 to 730 days) same-dwelling
band-disagreement rate on WITHIN-METHOD, CHARACTERISTICS-IDENTICAL repeat
pairs, per register, with its translation into statutory-threshold
misclassification (the share of pairs, and of dwellings, whose mandate
status flips between the two certificates).

Definitions fixed in this file:
  England and Wales: pairs with 1 <= gap <= 730 days between lodgements,
    same RdSAP era AND same report type, and identical recorded
    characteristics (same built form, same property type, same recorded
    floor area to 0.1 m2, same main-heating, walls, roof and windows
    descriptions, all informative). Thresholds: proposed PRS EPC C floor
    (C or better against D or worse) and the in-force MEES E floor
    (E or better against F or G).
  France: pairs with 1 <= gap <= 730 days between establishment dates,
    both certificates on the same side of the 2024-07-01 small-dwelling
    adjustment, no appartement key conflict, and identical recorded
    characteristics (same habitable surface to 0.1 m2, same construction
    period, same main heating energy and same main heating generator
    type, all non-missing). Thresholds: the loi Climat et Resilience
    rental bans (G from 2025, F from 2028, E from 2034).

Outputs: results/headline.json. Wilson 95 per cent intervals throughout.
Deterministic: SEED=0, no sampling.
"""

from __future__ import annotations

import json
import math
import time
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parent.parent
PROC = WS / "data" / "processed"
RES = WS / "results"

Z = 1.959963984540054


def wilson(k: int, n: int) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + Z * Z / n
    c = p + Z * Z / (2 * n)
    half = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n))
    return (round((c - half) / d, 5), round((c + half) / d, 5))


def rate_block(dis: np.ndarray, b0: np.ndarray, b1: np.ndarray,
               dwelling: np.ndarray | None = None,
               flips: dict[str, np.ndarray] | None = None) -> dict:
    n = int(len(dis))
    k = int(dis.sum())
    out = {
        "n_pairs": n,
        "n_disagree": k,
        "disagree_rate": round(k / n, 5) if n else None,
        "wilson95": wilson(k, n),
        "share_towards_A": round(float((b1 < b0).mean()), 5) if n else None,
        "share_towards_G": round(float((b1 > b0).mean()), 5) if n else None,
        "share_2plus_classes": round(
            float((np.abs(b1.astype(int) - b0.astype(int)) >= 2).mean()),
            5) if n else None,
    }
    if dwelling is not None and n:
        dd = pd.DataFrame({"d": dwelling, "dis": dis})
        per = dd.groupby("d")["dis"].max()
        out["n_dwellings"] = int(len(per))
        out["share_dwellings_any_disagree"] = round(float(per.mean()), 5)
    if flips:
        for name, fl in flips.items():
            kk = int(fl.sum())
            blk = {"n_flip": kk,
                   "flip_share": round(kk / n, 5) if n else None,
                   "wilson95": wilson(kk, n)}
            if dwelling is not None and n:
                dd = pd.DataFrame({"d": dwelling, "f": fl})
                per = dd.groupby("d")["f"].max()
                blk["share_dwellings_flip"] = round(float(per.mean()), 5)
            out[f"threshold_{name}"] = blk
    return out


def main() -> None:
    t0 = time.time()
    out: dict = {
        "seed": SEED,
        "date": time.strftime("%Y-%m-%d"),
        "named_statistic": (
            "Short-interval (1-730 days) same-dwelling band-disagreement "
            "rate on within-method, characteristics-identical repeat "
            "pairs, per register (E&W, FR), with statutory-threshold "
            "flip shares on the same pairs. Named and computed BEFORE "
            "the pre-specified attacks in 05_attack.py were run."),
    }

    # ---------------- England and Wales
    ew = pd.read_parquet(PROC / "ew_pairs.parquet")
    g = ew["gap"].to_numpy()
    wm = (ew["same_era"] & ew["same_rt"]).to_numpy()
    fs = ew["fabric_strict"].to_numpy()
    ft = ew["fabric_tol"].to_numpy()
    cs = ew["core_strict"].to_numpy()
    b0 = ew["band0"].to_numpy()
    b1 = ew["band1"].to_numpy()
    dis = b0 != b1
    u = ew["uprn"].to_numpy()

    def ew_flips(m: np.ndarray) -> dict[str, np.ndarray]:
        return {
            "PRS_C_2030": (b0[m] <= 2) != (b1[m] <= 2),
            "MEES_E": (b0[m] <= 4) != (b1[m] <= 4),
        }

    ew_out = {}
    variants = {
        "HEADLINE_le2y_within_method_fabric_strict":
            (g >= 1) & (g <= 730) & wm & fs,
        "le1y_within_method_fabric_strict":
            (g >= 1) & (g <= 365) & wm & fs,
        "le2y_within_method_fabric_tolerant":
            (g >= 1) & (g <= 730) & wm & ft,
        "le2y_within_method_core_strict":
            (g >= 1) & (g <= 730) & wm & cs,
        "le2y_within_method_unrestricted":
            (g >= 1) & (g <= 730) & wm,
        "le2y_raw": (g >= 1) & (g <= 730),
        "same_day_raw": g == 0,
        "same_day_fabric_strict": (g == 0) & fs,
    }
    for name, m in variants.items():
        ew_out[name] = rate_block(dis[m], b0[m], b1[m], u[m], ew_flips(m))
    # instrument-change measurement, reported separately (never pooled):
    cross = (g >= 1) & (g <= 730) & (~ew["same_era"].to_numpy()) & fs
    ew_out["cross_era_le2y_fabric_strict_SEPARATE"] = rate_block(
        dis[cross], b0[cross], b1[cross], u[cross], ew_flips(cross))
    to10 = cross & (ew["era1"].to_numpy() == 3)
    ew_out["cross_into_RdSAP10_le2y_fabric_strict_SEPARATE"] = rate_block(
        dis[to10], b0[to10], b1[to10], u[to10], ew_flips(to10))
    out["england_wales"] = ew_out

    # ---------------- France
    fr = pd.read_parquet(PROC / "fr_pairs.parquet")
    g = fr["gap"].to_numpy()
    same_era = (fr["era0"] == fr["era1"]).to_numpy()
    surf0 = fr["surf0"].to_numpy()
    surf1 = fr["surf1"].to_numpy()
    s_ok = ~np.isnan(surf0) & ~np.isnan(surf1)
    surf_strict = s_ok & (surf0 == surf1)
    tol = np.maximum(3.0, 0.05 * (surf0 + surf1) / 2)
    surf_tol = s_ok & (np.abs(surf1 - surf0) <= tol)
    # periode_construction and main heating energy are near-complete and
    # required non-missing and equal; the generator-type field is 79 per
    # cent missing in the open data, so it is required not to CONTRADICT
    # (equal whenever both certificates record it), with the all-present
    # strict variant reported as a sensitivity.
    chr_ok = np.ones(len(fr), dtype=bool)
    for c in ("per", "hen"):
        c0 = fr[f"{c}0"].to_numpy()
        c1 = fr[f"{c}1"].to_numpy()
        chr_ok &= (c0 == c1) & (c0 != 0)
    hg0 = fr["hgen0"].to_numpy()
    hg1 = fr["hgen1"].to_numpy()
    hgen_nc = (hg0 == hg1) | (hg0 == 0) | (hg1 == 0)
    hgen_strict = (hg0 == hg1) & (hg0 != 0)
    chr_ok &= hgen_nc
    full_strict = surf_strict & chr_ok
    full_tol = surf_tol & chr_ok
    ver_same = ((fr["ver0"] == fr["ver1"])
                & (fr["ver0"] != 0)).to_numpy()
    ok_key = ~fr["key_conflict"].to_numpy()
    b0 = fr["band0"].to_numpy()
    b1 = fr["band1"].to_numpy()
    dis = b0 != b1
    key = fr["key_hash"].to_numpy()
    kind = fr["kind"].to_numpy()

    def fr_flips(m: np.ndarray) -> dict[str, np.ndarray]:
        return {
            "G_ban_2025": (b0[m] == 6) != (b1[m] == 6),
            "F_ban_2028": (b0[m] >= 5) != (b1[m] >= 5),
            "E_ban_2034": (b0[m] >= 4) != (b1[m] >= 4),
        }

    fr_out = {}
    base = (g >= 1) & (g <= 730) & same_era & ok_key
    variants = {
        "HEADLINE_le2y_within_era_char_full_strict": base & full_strict,
        "le1y_within_era_char_full_strict":
            (g >= 1) & (g <= 365) & same_era & ok_key & full_strict,
        "le2y_within_era_char_full_tolerant": base & full_tol,
        "le2y_within_era_surface_strict_only": base & surf_strict,
        "le2y_within_era_same_version_char_full_strict":
            base & full_strict & ver_same,
        "le2y_within_era_char_full_plus_generator_strict":
            base & full_strict & hgen_strict,
        "le2y_within_era_unrestricted": base,
        "le2y_raw": (g >= 1) & (g <= 730),
        "same_day_raw": g == 0,
        "same_day_char_full_strict": (g == 0) & ok_key & full_strict,
    }
    for name, m in variants.items():
        blk = rate_block(dis[m], b0[m], b1[m], key[m], fr_flips(m))
        for kd in ("maison", "appart"):
            mk = m & (kind == kd)
            blk[kd] = rate_block(dis[mk], b0[mk], b1[mk], key[mk],
                                 fr_flips(mk))
        fr_out[name] = blk
    cross = (g >= 1) & (g <= 730) & (~same_era) & ok_key & full_strict
    fr_out["cross_2024_adjustment_le2y_char_full_strict_SEPARATE"] = \
        rate_block(dis[cross], b0[cross], b1[cross], key[cross],
                   fr_flips(cross))
    out["france"] = fr_out

    out["runtime_seconds"] = round(time.time() - t0, 1)
    (RES / "headline.json").write_text(json.dumps(out, indent=2))
    hw = out["england_wales"][
        "HEADLINE_le2y_within_method_fabric_strict"]
    hf = out["france"]["HEADLINE_le2y_within_era_char_full_strict"]
    print("E&W headline:", hw["n_pairs"], hw["disagree_rate"],
          hw["wilson95"])
    print("FR headline:", hf["n_pairs"], hf["disagree_rate"],
          hf["wilson95"])
    print(f"done in {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
