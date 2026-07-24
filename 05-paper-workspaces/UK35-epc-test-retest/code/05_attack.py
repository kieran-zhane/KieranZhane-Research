#!/usr/bin/env python3
"""
05_attack.py - UK35 G2: the two pre-specified attacks on the named
statistic, run AFTER 04_headline.py fixed the statistic and BEFORE any
defence was written.

Attack 1, renovation contamination: works done between certificates
masquerade as noise. Pre-registered requirement: the raw short-interval
disagreement rate (51.4 per cent at Stage-0) must fall materially under
the characteristics-identical restriction, or the measure is confounded
and the design fails. Instruments: the restriction ladder, the
directional-asymmetry decomposition (genuine renovation moves labels
towards A; symmetric assessor noise moves them both ways equally, so
2 x min(up, down) bounds the symmetric-noise component from below),
transaction-type cuts (E&W), and the SAP-score drift.

Attack 2, selection into re-certification: dwellings recertified quickly
are not random. Instruments: observable contrasts between the headline
pair population and the full register (first-certificate band,
property type), reweighting of the headline pairs to the register
distribution (Kish effective-n Wilson intervals), and the interval
gradient within the headline window.

Outputs: results/attack.json. Deterministic: SEED=0, no sampling.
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


def wilson(k: float, n: float) -> tuple[float, float]:
    if n <= 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + Z * Z / n
    c = p + Z * Z / (2 * n)
    half = Z * math.sqrt(max(p * (1 - p), 0) / n + Z * Z / (4 * n * n))
    return (round((c - half) / d, 5), round((c + half) / d, 5))


def simple(dis: np.ndarray) -> dict:
    n = int(len(dis))
    k = int(dis.sum())
    return {"n": n, "rate": round(k / n, 5) if n else None,
            "wilson95": wilson(k, n)}


def direction(b0: np.ndarray, b1: np.ndarray) -> dict:
    n = len(b0)
    up = float((b1 < b0).mean()) if n else float("nan")
    down = float((b1 > b0).mean()) if n else float("nan")
    return {
        "share_towards_A": round(up, 5),
        "share_towards_G": round(down, 5),
        "symmetric_noise_floor_2min": round(2 * min(up, down), 5),
        "asymmetric_excess": round(abs(up - down), 5),
        "asymmetry_index": round((up - down) / (up + down), 4)
        if up + down > 0 else None,
    }


def reweight(dis: np.ndarray, cells: pd.Series,
             target: dict[str, float]) -> dict:
    """Reweight pairs so cell shares match the register target; cells
    absent from the pairs are dropped from the target and the retained
    register mass is reported."""
    tab = pd.DataFrame({"cell": cells.to_numpy(), "dis": dis})
    pair_share = tab["cell"].value_counts(normalize=True)
    tgt = pd.Series(target, dtype=float)
    tgt = tgt[tgt.index.isin(pair_share.index)]
    covered = float(tgt.sum())
    tgt = tgt / tgt.sum()
    w = (tgt / pair_share[tgt.index]).to_dict()
    ww = tab["cell"].map(w).fillna(0.0).to_numpy()
    rate = float((ww * tab["dis"]).sum() / ww.sum())
    neff = float(ww.sum() ** 2 / (ww ** 2).sum())
    return {
        "reweighted_rate": round(rate, 5),
        "kish_neff": int(neff),
        "wilson95_at_neff": wilson(rate * neff, neff),
        "register_mass_covered": round(covered, 4),
        "n_cells": int(len(tgt)),
    }


def main() -> None:
    t0 = time.time()
    out: dict = {"seed": SEED, "date": time.strftime("%Y-%m-%d")}
    ewb = json.loads((RES / "ew_build.json").read_text())
    frb = json.loads((RES / "fr_build.json").read_text())

    # ============================================ England and Wales
    ew = pd.read_parquet(PROC / "ew_pairs.parquet")
    g = ew["gap"].to_numpy()
    wm = (ew["same_era"] & ew["same_rt"]).to_numpy()
    fs = ew["fabric_strict"].to_numpy()
    cs = ew["core_strict"].to_numpy()
    b0 = ew["band0"].to_numpy()
    b1 = ew["band1"].to_numpy()
    dis = b0 != b1
    le2 = (g >= 1) & (g <= 730)
    head = le2 & wm & fs

    ladder = {
        "raw_le2y": simple(dis[le2]),
        "within_method": simple(dis[le2 & wm]),
        "within_method_core_strict": simple(dis[le2 & wm & cs]),
        "within_method_fabric_strict_HEADLINE": simple(dis[head]),
    }
    raw_rate = ladder["raw_le2y"]["rate"]
    head_rate = ladder["within_method_fabric_strict_HEADLINE"]["rate"]
    ladder["relative_fall_vs_raw"] = round(
        (raw_rate - head_rate) / raw_rate, 4)
    a1: dict = {"restriction_ladder": ladder,
                "direction_headline": direction(b0[head], b1[head])}

    # transaction-type cuts within the headline population
    tv = {v: k for k, v in ewb["vocab"]["transaction_type"].items()}
    txn1 = ew["txn1"].to_numpy()
    lower = {c: tv[c].strip().lower() for c in np.unique(txn1)}
    retrofit_terms = ("green deal", "eco assessment", "rhi application",
                      "fit application", "grant scheme",
                      "stock condition survey")
    retro_codes = [c for c, s in lower.items()
                   if any(t in s for t in retrofit_terms)]
    sale_codes = [c for c, s in lower.items() if s == "marketed sale"]
    rental_codes = [c for c, s in lower.items() if s.startswith("rental")]
    is_retro = np.isin(txn1, retro_codes)
    a1["txn_cuts_headline"] = {
        "share_second_cert_retrofit_programme": round(
            float(is_retro[head].mean()), 5),
        "excl_retrofit_programme_types": simple(dis[head & ~is_retro]),
        "marketed_sale_second_cert_only": simple(
            dis[head & np.isin(txn1, sale_codes)]),
        "rental_second_cert_only": simple(
            dis[head & np.isin(txn1, rental_codes)]),
    }
    ds = (ew["score1"].to_numpy() - ew["score0"].to_numpy())[head]
    a1["sap_score_drift_headline"] = {
        "mean_signed": round(float(ds.mean()), 3),
        "median_signed": float(np.median(ds)),
        "p10": float(np.percentile(ds, 10)),
        "p90": float(np.percentile(ds, 90)),
        "mean_abs": round(float(np.abs(ds).mean()), 3),
    }
    out["attack1_england_wales"] = a1

    # selection attack, E&W
    reg = {}
    for k, v in ewb["register_band_property_counts"].items():
        band, pt = k.split("|", 1)
        reg[(band, pt)] = reg.get((band, pt), 0) + v
    tot = sum(reg.values())
    reg_band = {}
    for (band, pt), v in reg.items():
        reg_band[band] = reg_band.get(band, 0) + v
    reg_band = {k: v / tot for k, v in reg_band.items()}
    ptv = {v: k for k, v in ewb["vocab"]["property_type"].items()}
    letters = np.array(list("ABCDEFG"))
    cells_band = pd.Series(letters[b0[head]])
    pair_band = cells_band.value_counts(normalize=True).to_dict()
    a2: dict = {
        "first_cert_band_share_pairs_vs_register": {
            b: {"pairs": round(pair_band.get(b, 0.0), 4),
                "register": round(reg_band.get(b, 0.0), 4)}
            for b in "ABCDEFG"},
        "reweight_band": reweight(dis[head], cells_band, reg_band),
    }
    reg_bp = {f"{b}|{p}": v / tot for (b, p), v in reg.items()}
    pt_str = pd.Series(ew["pt0"].to_numpy()[head]).map(ptv).fillna("")
    cells_bp = pd.Series(letters[b0[head]]) + "|" + pt_str.to_numpy()
    a2["reweight_band_x_property_type"] = reweight(
        dis[head], cells_bp, reg_bp)
    # the combined least favourable defensible cut of the same estimand:
    # register-reweighted (band x property type) AND second certificate
    # not lodged under a retrofit-programme transaction type
    comb = head & ~is_retro
    pt_str_c = pd.Series(ew["pt0"].to_numpy()[comb]).map(ptv).fillna("")
    cells_c = pd.Series(letters[b0[comb]]) + "|" + pt_str_c.to_numpy()
    fC = (b0[comb] <= 2) != (b1[comb] <= 2)
    fE = (b0[comb] <= 4) != (b1[comb] <= 4)
    a2["least_favourable_combined_reweighted_excl_retrofit"] = {
        "disagree": reweight(dis[comb], cells_c, reg_bp),
        "flip_PRS_C_2030": reweight(fC, cells_c, reg_bp),
        "flip_MEES_E": reweight(fE, cells_c, reg_bp),
        "unweighted": simple(dis[comb]),
    }
    gaps = g[head]
    a2["interval_gradient_headline"] = {
        "1_90_days": simple(dis[head][ (gaps >= 1) & (gaps <= 90)]),
        "91_365_days": simple(dis[head][(gaps >= 91) & (gaps <= 365)]),
        "366_730_days": simple(dis[head][(gaps >= 366) & (gaps <= 730)]),
    }
    out["attack2_england_wales"] = a2

    # ============================================ France
    fr = pd.read_parquet(PROC / "fr_pairs.parquet")
    g = fr["gap"].to_numpy()
    same_era = (fr["era0"] == fr["era1"]).to_numpy()
    surf0 = fr["surf0"].to_numpy()
    surf1 = fr["surf1"].to_numpy()
    s_ok = ~np.isnan(surf0) & ~np.isnan(surf1)
    surf_strict = s_ok & (surf0 == surf1)
    chr_ok = np.ones(len(fr), dtype=bool)
    for c in ("per", "hen"):
        c0 = fr[f"{c}0"].to_numpy()
        c1 = fr[f"{c}1"].to_numpy()
        chr_ok &= (c0 == c1) & (c0 != 0)
    hg0 = fr["hgen0"].to_numpy()
    hg1 = fr["hgen1"].to_numpy()
    chr_ok &= (hg0 == hg1) | (hg0 == 0) | (hg1 == 0)
    full_strict = surf_strict & chr_ok
    ok_key = ~fr["key_conflict"].to_numpy()
    b0 = fr["band0"].to_numpy()
    b1 = fr["band1"].to_numpy()
    dis = b0 != b1
    kind = fr["kind"].to_numpy()
    le2 = (g >= 1) & (g <= 730)
    head = le2 & same_era & ok_key & full_strict

    ladder = {
        "raw_le2y": simple(dis[le2]),
        "within_era_key_ok": simple(dis[le2 & same_era & ok_key]),
        "plus_surface_strict": simple(
            dis[le2 & same_era & ok_key & surf_strict]),
        "plus_char_full_strict_HEADLINE": simple(dis[head]),
    }
    raw_rate = ladder["raw_le2y"]["rate"]
    head_rate = ladder["plus_char_full_strict_HEADLINE"]["rate"]
    ladder["relative_fall_vs_raw"] = round(
        (raw_rate - head_rate) / raw_rate, 4)
    out["attack1_france"] = {
        "restriction_ladder": ladder,
        "direction_headline": direction(b0[head], b1[head]),
        "direction_headline_maison": direction(
            b0[head & (kind == "maison")], b1[head & (kind == "maison")]),
        "direction_headline_appart": direction(
            b0[head & (kind == "appart")], b1[head & (kind == "appart")]),
    }

    # selection attack, FR: reweight to register band x type distribution
    reg_bt = {k: v for k, v in frb["register_band_by_type"].items()
              if k.split("|")[1] in ("maison", "appartement")}
    tot = sum(reg_bt.values())
    reg_bt = {k: v / tot for k, v in reg_bt.items()}
    letters = np.array(list("ABCDEFG"))
    kd = pd.Series(kind[head]).map(
        {"maison": "maison", "appart": "appartement"})
    cells = pd.Series(letters[b0[head]]) + "|" + kd.to_numpy()
    reg_band = {}
    for k, v in reg_bt.items():
        reg_band[k.split("|")[0]] = reg_band.get(k.split("|")[0], 0) + v
    pair_band = pd.Series(letters[b0[head]]).value_counts(
        normalize=True).to_dict()
    out["attack2_france"] = {
        "first_cert_band_share_pairs_vs_register": {
            b: {"pairs": round(pair_band.get(b, 0.0), 4),
                "register": round(reg_band.get(b, 0.0), 4)}
            for b in "ABCDEFG"},
        "reweight_band_x_type": reweight(dis[head], cells, reg_bt),
        "reweight_band": reweight(
            dis[head], pd.Series(letters[b0[head]]), reg_band),
        "interval_gradient_headline": {
            "1_90_days": simple(dis[head][(g[head] >= 1)
                                          & (g[head] <= 90)]),
            "91_365_days": simple(dis[head][(g[head] >= 91)
                                            & (g[head] <= 365)]),
            "366_730_days": simple(dis[head][(g[head] >= 366)
                                             & (g[head] <= 730)]),
        },
    }
    # least-favourable defensible cut for France: register-reweighted
    # (band x building type) disagreement and rental-ban flip shares,
    # mirroring the England and Wales treatment.
    fG = (b0[head] == 6) != (b1[head] == 6)
    fF = (b0[head] >= 5) != (b1[head] >= 5)
    fE = (b0[head] >= 4) != (b1[head] >= 4)
    out["attack2_france"]["least_favourable_reweighted"] = {
        "disagree": reweight(dis[head], cells, reg_bt),
        "flip_G_ban_2025": reweight(fG, cells, reg_bt),
        "flip_F_ban_2028": reweight(fF, cells, reg_bt),
        "flip_E_ban_2034": reweight(fE, cells, reg_bt),
    }
    hm = head & (kind == "maison")
    out["attack2_france"]["maison_only_headline"] = {
        "disagree": simple(dis[hm]),
        "flip_G_ban_2025": simple((b0[hm] == 6) != (b1[hm] == 6)),
        "flip_F_ban_2028": simple((b0[hm] >= 5) != (b1[hm] >= 5)),
        "flip_E_ban_2034": simple((b0[hm] >= 4) != (b1[hm] >= 4)),
    }

    out["runtime_seconds"] = round(time.time() - t0, 1)
    (RES / "attack.json").write_text(json.dumps(out, indent=2))
    print(json.dumps({
        "ew_ladder": out["attack1_england_wales"]["restriction_ladder"],
        "fr_ladder": out["attack1_france"]["restriction_ladder"]},
        indent=1))
    print(f"done in {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
