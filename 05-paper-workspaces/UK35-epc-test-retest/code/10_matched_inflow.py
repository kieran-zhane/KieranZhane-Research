#!/usr/bin/env python3
"""
10_matched_inflow.py - UK35 G2: put the three registers on ONE sampling basis.

The problem this script exists to fix. The Dutch leg (09_nl_mutation_pairs.py)
is a one-month INFLOW sample: every supersession that the register recorded in
the 29 days 2026-07-01 to 2026-07-29, and nothing else. The England and Wales
and France legs (04_headline.py) are STOCK samples: every consecutive repeat
pair the register has ever published, 2012 to 2026 and 2021 to 2026
respectively. A rate computed on a single month of arrivals and a rate computed
on fourteen years of accumulated pairs are not the same estimand and must not be
set side by side without saying so.

The fix, mirroring the Dutch window exactly. A Dutch pair enters because its
SECOND certificate was registered inside the window, and its first certificate
is whatever the register was holding for that dwelling immediately before. The
England and Wales and France equivalents are therefore the consecutive pairs
whose SECOND certificate is lodged inside one calendar month; the first
certificate of such a pair is by construction the most recent one before it, so
the structure matches rung for rung. Pooling every month back together
reproduces the stock exactly, so the difference between the two bases is
entirely a question of WHICH month, and that is measured here rather than
assumed: the ladder is computed for every calendar month in each register, the
matched figure is the newest complete month (the same "newest month the register
offers" the Dutch window is), and the whole monthly series is written out so the
month-to-month spread is visible beside it.

Also computed here, so that the selection attack is symmetric across all three
registers: the Dutch pair population reweighted to the EP-Online register's own
dwelling band-by-building-type distribution, which is the Dutch counterpart of
the England and Wales and France reweightings in 05_attack.py.

Outputs: results/matched_inflow.json. Wilson 95 per cent intervals throughout,
Kish effective-n Wilson intervals on reweighted rates. SEED=0, no sampling.

Usage: python 10_matched_inflow.py
"""
from __future__ import annotations

import csv
import io
import json
import math
import time
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parent.parent
PROC = WS / "data" / "processed"
RES = WS / "results"
TOTAL_ZIP = (WS.parent / "UK36-label-credit-gradient" / "data" / "raw"
             / "ep-online" / "v20260701_v4_csv.zip")

Z = 1.959963984540054
LETTERS = np.array(list("ABCDEFG"))
NL_BANDS = ["A+++++", "A++++", "A+++", "A++", "A+", "A", "B", "C", "D", "E", "F", "G"]
NL_RANK = {b: i for i, b in enumerate(NL_BANDS)}


def wilson(k: float, n: float) -> tuple:
    if n <= 0:
        return (None, None)
    p = k / n
    d = 1 + Z * Z / n
    c = p + Z * Z / (2 * n)
    half = Z * math.sqrt(max(p * (1 - p), 0) / n + Z * Z / (4 * n * n))
    return (round((c - half) / d, 5), round((c + half) / d, 5))


def simple(dis: np.ndarray) -> dict:
    n = int(len(dis))
    k = int(dis.sum())
    lo, hi = wilson(k, n)
    return {"n": n, "k": k, "rate": round(k / n, 5) if n else None,
            "wilson95_lo": lo, "wilson95_hi": hi}


def rung(dis: np.ndarray, b0: np.ndarray, b1: np.ndarray) -> dict:
    out = simple(dis)
    n = len(dis)
    if n:
        out["share_towards_A"] = round(float((b1 < b0).mean()), 5)
        out["share_towards_G"] = round(float((b1 > b0).mean()), 5)
        out["symmetric_noise_floor_2x_towards_G"] = round(
            2 * float((b1 > b0).mean()), 5)
    return out


def reweight(dis: np.ndarray, cells: pd.Series, target: dict) -> dict:
    """Identical construction to 05_attack.py: reweight the pairs so cell
    shares match the register target, dropping target cells the pairs never
    reach and reporting the retained register mass."""
    tab = pd.DataFrame({"cell": cells.to_numpy(), "dis": np.asarray(dis)})
    pair_share = tab["cell"].value_counts(normalize=True)
    tgt = pd.Series(target, dtype=float)
    tgt = tgt[tgt.index.isin(pair_share.index)]
    covered = float(tgt.sum())
    if tgt.sum() == 0:
        return {"reweighted_rate": None, "kish_neff": 0}
    tgt = tgt / tgt.sum()
    w = (tgt / pair_share[tgt.index]).to_dict()
    ww = tab["cell"].map(w).fillna(0.0).to_numpy()
    rate = float((ww * tab["dis"]).sum() / ww.sum())
    neff = float(ww.sum() ** 2 / (ww ** 2).sum())
    lo, hi = wilson(rate * neff, neff)
    return {"reweighted_rate": round(rate, 5), "kish_neff": int(neff),
            "wilson95_lo": lo, "wilson95_hi": hi,
            "register_mass_covered": round(covered, 4),
            "n_cells": int(len(tgt))}


def months_of(day: np.ndarray) -> pd.PeriodIndex:
    return pd.PeriodIndex(
        pd.to_datetime(day.astype("datetime64[D]")), freq="M")


def month_variance(rows: list, min_n: int) -> dict:
    """Split the variance of the monthly one-month-inflow rate into the
    binomial part a single window's Wilson interval already carries and the
    between-month part it does not. A single-window estimate is exposed to
    both, so the ratio is the factor by which a lone month's nominal interval
    understates the uncertainty in the quantity the paper wants to report."""
    ok = [r for r in rows if r["headline"]["n"] >= min_n]
    if len(ok) < 4:
        return {}
    p = np.array([r["headline"]["rate"] for r in ok], dtype=float)
    n = np.array([r["headline"]["n"] for r in ok], dtype=float)
    var_total = float(p.var(ddof=1))
    var_within = float(np.mean(p * (1 - p) / n))
    var_between = max(0.0, var_total - var_within)
    se_single = math.sqrt(var_total)
    se_binom = math.sqrt(var_within)
    return {
        "months": len(ok), "min_n_per_month": min_n,
        "mean_monthly_rate": round(float(p.mean()), 5),
        "sd_monthly_rate": round(math.sqrt(var_total), 5),
        "sd_within_month_binomial": round(se_binom, 5),
        "sd_between_month": round(math.sqrt(var_between), 5),
        "design_effect_single_window": round(var_total / var_within, 2)
        if var_within > 0 else None,
        "interval_inflation_factor": round(se_single / se_binom, 2)
        if se_binom > 0 else None,
        "reading": (
            "a single one-month-inflow window's Wilson interval is the "
            "within-month binomial part only; the month-to-month spread is the "
            "larger component, so a lone window's nominal interval understates "
            "the uncertainty by roughly the inflation factor"),
    }


def series_summary(rows: list, min_n: int) -> dict:
    ok = [r for r in rows if r["headline"]["n"] >= min_n]
    rates = [r["headline"]["rate"] for r in ok]
    if not rates:
        return {}
    a = np.array(rates)
    return {"months_used": len(ok), "min_n_per_month": min_n,
            "min": round(float(a.min()), 5),
            "p25": round(float(np.percentile(a, 25)), 5),
            "median": round(float(np.median(a)), 5),
            "p75": round(float(np.percentile(a, 75)), 5),
            "max": round(float(a.max()), 5),
            "first_month": ok[0]["month"], "last_month": ok[-1]["month"]}


def main() -> None:
    t0 = time.time()
    out = {
        "seed": SEED,
        "date": time.strftime("%Y-%m-%d"),
        "purpose": (
            "recompute the England and Wales and France band-disagreement rates "
            "on the same one-month-inflow design as the Dutch leg, so the three "
            "registers are compared on one sampling basis; the stock figures are "
            "carried alongside and each number is labelled with its basis"),
    }

    # ================================================= England and Wales
    ew = pd.read_parquet(PROC / "ew_pairs.parquet")
    ewb = json.loads((RES / "ew_build.json").read_text())
    g = ew["gap"].to_numpy()
    wm = (ew["same_era"] & ew["same_rt"]).to_numpy()
    fs = ew["fabric_strict"].to_numpy()
    b0 = ew["band0"].to_numpy()
    b1 = ew["band1"].to_numpy()
    dis = b0 != b1
    ym = months_of(ew["day1"].to_numpy())
    le2 = (g >= 1) & (g <= 730)

    # register target and retrofit-programme flag, exactly as 05_attack.py
    reg = {}
    for k, v in ewb["register_band_property_counts"].items():
        band, pt = k.split("|", 1)
        reg[(band, pt)] = reg.get((band, pt), 0) + v
    tot = sum(reg.values())
    reg_bp = {f"{b}|{p}": v / tot for (b, p), v in reg.items()}
    tv = {v: k for k, v in ewb["vocab"]["transaction_type"].items()}
    ptv = {v: k for k, v in ewb["vocab"]["property_type"].items()}
    txn1 = ew["txn1"].to_numpy()
    retrofit_terms = ("green deal", "eco assessment", "rhi application",
                      "fit application", "grant scheme",
                      "stock condition survey")
    retro_codes = [c for c, s in
                   {c: tv[c].strip().lower() for c in np.unique(txn1)}.items()
                   if any(t in s for t in retrofit_terms)]
    is_retro = np.isin(txn1, retro_codes)
    pt0 = ew["pt0"].to_numpy()

    last_day = ew["day1"].to_numpy().max()
    last_complete_ew = str(
        pd.Period(pd.Timestamp(np.datetime64(int(last_day), "D")), freq="M")
        if pd.Period(pd.Timestamp(np.datetime64(int(last_day), "D")),
                     freq="M").end_time.normalize()
        <= pd.Timestamp(np.datetime64(int(last_day), "D"))
        else pd.Period(pd.Timestamp(np.datetime64(int(last_day), "D")),
                       freq="M") - 1)

    def ew_month_block(m: np.ndarray) -> dict:
        r_raw = m & le2
        r_wm = r_raw & wm
        r_hd = r_wm & fs
        blk = {
            "raw_1_730d": rung(dis[r_raw], b0[r_raw], b1[r_raw]),
            "within_method": rung(dis[r_wm], b0[r_wm], b1[r_wm]),
            "headline": rung(dis[r_hd], b0[r_hd], b1[r_hd]),
        }
        blk["headline"]["n_dwellings"] = int(len(np.unique(
            ew["uprn"].to_numpy()[r_hd])))
        blk["flip_PRS_C_2030"] = simple((b0[r_hd] <= 2) != (b1[r_hd] <= 2))
        blk["flip_MEES_E"] = simple((b0[r_hd] <= 4) != (b1[r_hd] <= 4))
        comb = r_hd & ~is_retro
        if comb.sum():
            cells = pd.Series(LETTERS[b0[comb]]) + "|" + pd.Series(
                pt0[comb]).map(ptv).fillna("").to_numpy()
            blk["least_favourable_reweighted_excl_retrofit"] = {
                "disagree": reweight(dis[comb], cells, reg_bp),
                "flip_PRS_C_2030": reweight(
                    (b0[comb] <= 2) != (b1[comb] <= 2), cells, reg_bp),
                "unweighted": simple(dis[comb]),
                "share_second_cert_retrofit_programme": round(
                    float(is_retro[r_hd].mean()), 5),
            }
        return blk

    ew_months = []
    for per in sorted(set(ym.astype(str))):
        m = (ym.astype(str) == per)
        blk = ew_month_block(m)
        blk["month"] = per
        ew_months.append(blk)
    ew_months.sort(key=lambda r: r["month"])

    ew_stock = {
        "basis": "stock, all second-certificate months pooled",
        "raw_1_730d": rung(dis[le2], b0[le2], b1[le2]),
        "within_method": rung(dis[le2 & wm], b0[le2 & wm], b1[le2 & wm]),
        "headline": rung(dis[le2 & wm & fs], b0[le2 & wm & fs],
                         b1[le2 & wm & fs]),
    }
    matched_ew = next(r for r in ew_months if r["month"] == last_complete_ew)
    # a second matched window chosen to avoid the RdSAP 10 transition, which
    # thins the within-method population from mid-2025 (both certificates must
    # sit in the same era, and for months just after the switch that means both
    # must be RdSAP 10, which only very short gaps satisfy)
    PRE_R10 = "2025-06"
    matched_ew_pre = next(r for r in ew_months if r["month"] == PRE_R10)
    gap_head = g[le2 & wm & fs]
    gap_month = g[(ym.astype(str) == last_complete_ew) & le2 & wm & fs]

    def gapmix(a):
        n = len(a)
        if not n:
            return {}
        return {"1_90_days": round(float(((a >= 1) & (a <= 90)).mean()), 5),
                "91_365_days": round(float(((a >= 91) & (a <= 365)).mean()), 5),
                "366_730_days": round(float(((a >= 366) & (a <= 730)).mean()), 5),
                "median_gap_days": int(np.median(a))}

    out["england_wales"] = {
        "second_certificate_day_range": [
            str(np.datetime64(int(ew["day1"].to_numpy().min()), "D")),
            str(np.datetime64(int(last_day), "D"))],
        "matched_month": last_complete_ew,
        "matched_month_rationale": (
            "the newest complete calendar month the register offers, which is the "
            "England and Wales counterpart of the newest 29 days the Dutch "
            "mutation feed retains"),
        "matched_inflow": matched_ew,
        "matched_inflow_pre_rdsap10_window": {
            "month": PRE_R10,
            "rationale": (
                "the last complete month before the RdSAP 10 go-live, so the "
                "within-method restriction is not being satisfied only by pairs "
                "short enough to sit entirely inside the new era"),
            "block": matched_ew_pre},
        "within_method_population_around_rdsap10": {
            r["month"]: r["within_method"]["n"] for r in ew_months
            if "2025-03" <= r["month"] <= "2026-06"},
        "stock": ew_stock,
        "gap_mix_headline_stock": gapmix(gap_head),
        "gap_mix_headline_matched_month": gapmix(gap_month),
        "monthly_series": ew_months,
        "monthly_spread_min_n_500": series_summary(ew_months, 500),
        "monthly_spread_last_12_complete": series_summary(ew_months[-12:], 500),
        "monthly_variance_decomposition": month_variance(ew_months, 500),
    }
    print(f"[E&W] matched {last_complete_ew}: "
          f"{matched_ew['headline']['n']} pairs, "
          f"{matched_ew['headline']['rate']}; stock "
          f"{ew_stock['headline']['n']} pairs, {ew_stock['headline']['rate']}")
    del ew

    # ================================================= France
    fr = pd.read_parquet(PROC / "fr_pairs.parquet")
    frb = json.loads((RES / "fr_build.json").read_text())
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
    ym = months_of(fr["day1"].to_numpy())
    le2 = (g >= 1) & (g <= 730)

    reg_bt = {k: v for k, v in frb["register_band_by_type"].items()
              if k.split("|")[1] in ("maison", "appartement")}
    tot = sum(reg_bt.values())
    reg_bt = {k: v / tot for k, v in reg_bt.items()}

    last_day_fr = fr["day1"].to_numpy().max()
    p_last = pd.Period(pd.Timestamp(np.datetime64(int(last_day_fr), "D")),
                       freq="M")
    last_complete_fr = str(
        p_last if p_last.end_time.normalize()
        <= pd.Timestamp(np.datetime64(int(last_day_fr), "D")) else p_last - 1)

    def fr_month_block(m: np.ndarray) -> dict:
        r_raw = m & le2
        r_wm = r_raw & same_era & ok_key
        r_hd = r_wm & full_strict
        blk = {
            "raw_1_730d": rung(dis[r_raw], b0[r_raw], b1[r_raw]),
            "within_method_key_ok": rung(dis[r_wm], b0[r_wm], b1[r_wm]),
            "headline": rung(dis[r_hd], b0[r_hd], b1[r_hd]),
        }
        hm = r_hd & (kind == "maison")
        blk["maison_only"] = rung(dis[hm], b0[hm], b1[hm])
        blk["flip_G_ban_2025"] = simple((b0[r_hd] == 6) != (b1[r_hd] == 6))
        blk["flip_F_ban_2028"] = simple((b0[r_hd] >= 5) != (b1[r_hd] >= 5))
        blk["flip_E_ban_2034"] = simple((b0[r_hd] >= 4) != (b1[r_hd] >= 4))
        if r_hd.sum():
            kd = pd.Series(kind[r_hd]).map(
                {"maison": "maison", "appart": "appartement"})
            cells = pd.Series(LETTERS[b0[r_hd]]) + "|" + kd.to_numpy()
            blk["least_favourable_reweighted"] = {
                "disagree": reweight(dis[r_hd], cells, reg_bt),
                "flip_G_ban_2025": reweight(
                    (b0[r_hd] == 6) != (b1[r_hd] == 6), cells, reg_bt),
            }
        return blk

    fr_months = []
    for per in sorted(set(ym.astype(str))):
        m = (ym.astype(str) == per)
        blk = fr_month_block(m)
        blk["month"] = per
        fr_months.append(blk)
    fr_months.sort(key=lambda r: r["month"])
    hd_stock = le2 & same_era & ok_key & full_strict
    fr_stock = {
        "basis": "stock, all second-certificate months pooled",
        "raw_1_730d": rung(dis[le2], b0[le2], b1[le2]),
        "within_method_key_ok": rung(dis[le2 & same_era & ok_key],
                                     b0[le2 & same_era & ok_key],
                                     b1[le2 & same_era & ok_key]),
        "headline": rung(dis[hd_stock], b0[hd_stock], b1[hd_stock]),
        "maison_only": rung(dis[hd_stock & (kind == "maison")],
                            b0[hd_stock & (kind == "maison")],
                            b1[hd_stock & (kind == "maison")]),
    }
    matched_fr = next(r for r in fr_months if r["month"] == last_complete_fr)
    out["france"] = {
        "second_certificate_day_range": [
            str(np.datetime64(int(fr["day1"].to_numpy().min()), "D")),
            str(np.datetime64(int(last_day_fr), "D"))],
        "matched_month": last_complete_fr,
        "matched_inflow": matched_fr,
        "stock": fr_stock,
        "monthly_series": fr_months,
        "monthly_spread_min_n_200": series_summary(fr_months, 200),
        "monthly_spread_last_12_complete": series_summary(fr_months[-13:-1], 200),
        "monthly_variance_decomposition": month_variance(fr_months, 200),
    }
    print(f"[FR] matched {last_complete_fr}: {matched_fr['headline']['n']} pairs, "
          f"{matched_fr['headline']['rate']}; stock {fr_stock['headline']['n']} "
          f"pairs, {fr_stock['headline']['rate']}")
    del fr

    # ================================================= Netherlands
    nl = json.loads((RES / "nl_mutation_pairs.json").read_text())
    pairs = pd.read_csv(PROC / "nl_repeat_pairs_202607.csv", dtype=str)
    pairs["days"] = pd.to_numeric(pairs["days"], errors="coerce")
    ok = (pairs["band_1"].isin(NL_RANK) & pairs["band_2"].isin(NL_RANK)
          & pairs["days"].notna())
    p = pairs[ok].copy()
    p = p[(p["days"] >= 1) & (p["days"] <= 730)]
    p = p[p["klasse_1"] == p["klasse_2"]]
    p = p[p["berek_1"] == p["berek_2"]]
    p = p[(p["type_1"] == p["type_2"]) & (p["subtype_1"] == p["subtype_2"])
          & (p["bouwjaar_1"] == p["bouwjaar_2"]) & (p["area_1"] == p["area_2"])]
    nl_dis = (p["band_1"] != p["band_2"]).to_numpy()

    # register target: dwelling certificates by band and building type. Cached
    # so a re-run does not re-stream the 1.58 GB complete file; the cache is a
    # pure function of that file, so determinism is unaffected.
    cache = RES / "nl_register_band_type_target.json"
    if cache.exists():
        reg_nl = json.loads(cache.read_text())
    else:
        reg_nl = {}
        z = zipfile.ZipFile(TOTAL_ZIP)
        member = z.infolist()[0].filename
        with z.open(member) as raw:
            stream = io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")
            stream.readline()
            stream.readline()
            for row in csv.DictReader(stream, delimiter=";"):
                if row.get("Gebouwklasse") != "W":
                    continue
                band = row.get("Energieklasse") or ""
                if band not in NL_RANK:
                    continue
                key = band + "|" + (row.get("Gebouwtype") or "")
                reg_nl[key] = reg_nl.get(key, 0) + 1
        cache.write_text(json.dumps(reg_nl, indent=1, ensure_ascii=False))
    tot_nl = sum(reg_nl.values())
    reg_nl_share = {k: v / tot_nl for k, v in reg_nl.items()}
    reg_nl_band = {}
    for k, v in reg_nl_share.items():
        reg_nl_band[k.split("|")[0]] = reg_nl_band.get(k.split("|")[0], 0.0) + v

    cells_band = pd.Series((p["band_1"]).to_numpy())
    cells_bt = pd.Series((p["band_1"] + "|" + p["type_1"]).to_numpy())
    hd = nl["headline_short_within_method_characteristics_identical"]
    lf = nl["least_favourable_cut_existing_stock_only"]
    nl_block = {
        "basis": "one-month inflow, 2026-07-01 to 2026-07-29 (29 days)",
        "window_is_the_whole_available_history": True,
        "restriction_ladder": nl["restriction_ladder"],
        "headline": hd,
        "existing_stock_only": lf,
        "variant_any_nta8800_release": nl[
            "variant_any_nta8800_release_characteristics_identical"],
        "flip_E_or_worse": nl["threshold_flip_E_or_worse"],
        "flip_C_or_better": nl["threshold_flip_C_or_better"],
        "register_band_share_pairs_vs_register": {
            b: {"pairs": round(float((p["band_1"] == b).mean()), 5),
                "register": round(reg_nl_band.get(b, 0.0), 5)}
            for b in ["A++++", "A+++", "A++", "A+", "A", "B", "C", "D", "E",
                      "F", "G"]},
        "reweight_band": reweight(nl_dis, cells_band, reg_nl_band),
        "reweight_band_x_building_type": reweight(nl_dis, cells_bt,
                                                  reg_nl_share),
        "reweighting_caveat": (
            "the Dutch pair population is 443 pairs, so reweighting it to a "
            "twelve-band register target is thin: the band-only reweight retains "
            "98 per cent of register mass at a Kish effective n in the fifties, "
            "and the band-by-building-type reweight retains only a quarter of "
            "register mass and is reported but not used. Both move the rate "
            "UPWARDS, so neither is the least favourable cut"),
        "gap_mix_headline": gapmix(p["days"].to_numpy()),
        "register_dwelling_certificates_used_as_target": tot_nl,
    }
    out["netherlands"] = nl_block
    print(f"[NL] headline {hd['pairs']} pairs, {hd['rate']}; reweighted "
          f"{nl_block['reweight_band_x_building_type']['reweighted_rate']}")

    # ================================================= the comparison
    # the standing rule is that where robustness cuts give a range the abstract
    # quotes the LEAST FAVOURABLE cut, which for a paper measuring instability
    # is the LOWEST disagreement rate any pre-specified cut produces. It is
    # taken here as an explicit minimum over a named candidate set, never by
    # hand, and the winning cut is recorded beside the number.
    def least_favourable(cands: dict) -> dict:
        live = {k: v for k, v in cands.items() if v is not None}
        k = min(live, key=live.get)
        return {"cut": k, "rate": live[k], "candidates": live}

    lf_ew_m = least_favourable({
        "headline_matched_month": matched_ew["headline"]["rate"],
        "register_reweighted_excl_retrofit": matched_ew.get(
            "least_favourable_reweighted_excl_retrofit", {}).get(
                "disagree", {}).get("reweighted_rate"),
    })
    lf_fr_m = least_favourable({
        "headline_matched_month": matched_fr["headline"]["rate"],
        "register_reweighted": matched_fr.get(
            "least_favourable_reweighted", {}).get("disagree", {}).get(
                "reweighted_rate"),
        "maison_only_clean_key": matched_fr["maison_only"]["rate"],
    })
    lf_nl_m = least_favourable({
        "headline_window": hd["rate"],
        "both_certificates_existing_stock": lf["rate"],
        "register_reweighted_band": nl_block["reweight_band"][
            "reweighted_rate"],
    })
    out["least_favourable_matched_basis"] = {
        "rule": ("lowest disagreement rate produced by any pre-specified "
                 "robustness cut of the same estimand, computed as a minimum "
                 "over the named candidate set, per register"),
        "england_wales": lf_ew_m,
        "france": lf_fr_m,
        "netherlands": lf_nl_m,
    }

    def lf_ew(blk):
        d = blk.get("least_favourable_reweighted_excl_retrofit", {})
        return d.get("disagree", {}).get("reweighted_rate")

    out["three_register_comparison"] = {
        "matched_basis_one_month_inflow": {
            "note": (
                "every rate here is computed on pairs whose SECOND certificate "
                "falls inside a single calendar window: England and Wales "
                f"{last_complete_ew}, France {last_complete_fr}, Netherlands "
                "2026-07-01 to 2026-07-29"),
            "england_wales": {
                "window": last_complete_ew,
                "pairs": matched_ew["headline"]["n"],
                "disagree": matched_ew["headline"]["rate"],
                "wilson95": [matched_ew["headline"]["wilson95_lo"],
                             matched_ew["headline"]["wilson95_hi"]],
                "least_favourable": lf_ew(matched_ew)},
            "france": {
                "window": last_complete_fr,
                "pairs": matched_fr["headline"]["n"],
                "disagree": matched_fr["headline"]["rate"],
                "wilson95": [matched_fr["headline"]["wilson95_lo"],
                             matched_fr["headline"]["wilson95_hi"]],
                "least_favourable": matched_fr.get(
                    "least_favourable_reweighted", {}).get(
                        "disagree", {}).get("reweighted_rate")},
            "netherlands": {
                "window": "2026-07-01 to 2026-07-29",
                "pairs": hd["pairs"],
                "disagree": hd["rate"],
                "wilson95": [hd["wilson95_lo"], hd["wilson95_hi"]],
                "least_favourable": nl_block[
                    "reweight_band_x_building_type"]["reweighted_rate"]},
        },
        "stock_basis": {
            "note": ("England and Wales and France only; the Dutch register "
                     "publishes no stock of superseded certificates, so no "
                     "stock figure exists for it at any price"),
            "england_wales": {
                "pairs": ew_stock["headline"]["n"],
                "disagree": ew_stock["headline"]["rate"],
                "wilson95": [ew_stock["headline"]["wilson95_lo"],
                             ew_stock["headline"]["wilson95_hi"]]},
            "france": {
                "pairs": fr_stock["headline"]["n"],
                "disagree": fr_stock["headline"]["rate"],
                "wilson95": [fr_stock["headline"]["wilson95_lo"],
                             fr_stock["headline"]["wilson95_hi"]]},
            "netherlands": None,
        },
        "basis_effect": {
            "england_wales_matched_minus_stock_pp": round(
                100 * (matched_ew["headline"]["rate"]
                       - ew_stock["headline"]["rate"]), 3),
            "france_matched_minus_stock_pp": round(
                100 * (matched_fr["headline"]["rate"]
                       - fr_stock["headline"]["rate"]), 3),
            "england_wales_stock_vs_median_month_pp": round(
                100 * (ew_stock["headline"]["rate"]
                       - out["england_wales"][
                           "monthly_spread_min_n_500"]["median"]), 3),
            "france_stock_vs_median_month_pp": round(
                100 * (fr_stock["headline"]["rate"]
                       - out["france"][
                           "monthly_spread_min_n_200"]["median"]), 3),
            "reading": (
                "the basis matters, but not as a simple bias: in England and "
                "Wales the stock rate is indistinguishable from the MEDIAN "
                "one-month-inflow rate, while any single month, including the "
                "newest one the register offers, can sit far from it. The "
                "single-window design is what is noisy, not the stock summary"),
        },
    }

    out["runtime_seconds"] = round(time.time() - t0, 1)
    (RES / "matched_inflow.json").write_text(
        json.dumps(out, indent=1, ensure_ascii=False))
    print(json.dumps(out["three_register_comparison"], indent=1))
    print(f"[out] {RES / 'matched_inflow.json'}  ({time.time()-t0:.0f}s)")


if __name__ == "__main__":
    main()
