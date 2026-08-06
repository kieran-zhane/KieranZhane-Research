#!/usr/bin/env python3
"""A5 for K5. The candidate space is truncated, so the minimum is not a minimum.

(a) ast-derive every cut-defining parameter from code/, (b) full Cartesian
product under the pipeline's own defensibility floors, (c) dimension audit by
set difference against code/ and RESULTS.md, (d) enumerated versus reported.

CONTROL-TRUE is the frozen toy pipeline of Amendment 1. CONTROL-FALSE injects a
window into that pipeline that the enumerator must discover by parsing.
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from enumerate_cuts import enumerate_code, windows_in_text
from v2lib import PROC, RES, RESV2, SEED, admissible, dump, wilson

WS = Path(__file__).resolve().parent.parent.parent
MIN_NEFF, MIN_MASS = 200, 0.90
LETTERS = np.array(list("ABCDEFG"))
NL_BANDS = ["A+++++", "A++++", "A+++", "A++", "A+", "A", "B", "C", "D", "E",
            "F", "G"]
NL_RANK = {b: i for i, b in enumerate(NL_BANDS)}
NL_TO_SEVEN = {b: ("A" if b.startswith("A") else b) for b in NL_BANDS}
SEVEN_RANK = {c: i for i, c in enumerate("ABCDEFG")}

REPORTED = {   # RESULTS.md C3 table, tier 1 minima, per cent
    "england_wales|stock": 25.60,
    "france|stock": 15.06,
    "england_wales|matched_2026-06": 44.12,
    "france|matched_2026-06": 28.24,
    "netherlands|matched": 24.15,
}


def reweight(dis, cells, target):
    tab = pd.DataFrame({"cell": np.asarray(cells), "dis": np.asarray(dis)})
    if not len(tab):
        return None
    ps = tab["cell"].value_counts(normalize=True)
    tgt = pd.Series(target, dtype=float)
    tgt = tgt[tgt.index.isin(ps.index)]
    covered = float(tgt.sum())
    if tgt.sum() == 0:
        return None
    tgt = tgt / tgt.sum()
    w = (tgt / ps[tgt.index]).to_dict()
    ww = tab["cell"].map(w).fillna(0.0).to_numpy()
    if ww.sum() == 0:
        return None
    rate = float((ww * tab["dis"]).sum() / ww.sum())
    neff = float(ww.sum() ** 2 / (ww ** 2).sum())
    return {"rate": rate, "kish_neff": int(neff),
            "register_mass_covered": round(covered, 4)}


def best(rows, tier=1):
    live = [r for r in rows if r["tier"] == tier
            and r["register_mass_covered"] >= MIN_MASS
            and r["kish_neff"] >= MIN_NEFF]
    if not live:
        return None
    w = min(live, key=lambda r: r["rate"])
    return {"winning_cut": w["cut"], "value_pp": round(w["rate"] * 100, 4),
            "n": w["n"], "kish_neff": w["kish_neff"],
            "register_mass_covered": w["register_mass_covered"],
            "candidates_considered": len(live)}


# ------------------------------------------------------------------ REAL
def build_rows(windows):
    ewb = json.loads((RES / "ew_build.json").read_text())
    frb = json.loads((RES / "fr_build.json").read_text())
    rows = {}

    # ---------------------------------------------------- England and Wales
    ew = pd.read_parquet(PROC / "ew_pairs.parquet")
    g = ew["gap"].to_numpy()
    wm = (ew["same_era"] & ew["same_rt"]).to_numpy()
    fs = ew["fabric_strict"].to_numpy(); ft = ew["fabric_tol"].to_numpy()
    cs = ew["core_strict"].to_numpy()
    b0 = ew["band0"].to_numpy(); b1 = ew["band1"].to_numpy()
    dis = b0 != b1
    pt0 = ew["pt0"].to_numpy(); txn1 = ew["txn1"].to_numpy()
    ym = pd.PeriodIndex(pd.to_datetime(ew["day1"].to_numpy()
                                       .astype("datetime64[D]")),
                        freq="M").astype(str).to_numpy()
    tv = {v: k for k, v in ewb["vocab"]["transaction_type"].items()}
    ptv = {v: k for k, v in ewb["vocab"]["property_type"].items()}
    rt_terms = ("green deal", "eco assessment", "rhi application",
                "fit application", "grant scheme", "stock condition survey")
    codes = {c: tv[c].strip().lower() for c in np.unique(txn1)}
    is_retro = np.isin(txn1, [c for c, s in codes.items()
                              if any(t in s for t in rt_terms)])
    is_rent = np.isin(txn1, [c for c, s in codes.items() if "rental" in s])
    is_sale = np.isin(txn1, [c for c, s in codes.items()
                             if "marketed sale" in s])
    reg = {}
    for k, v in ewb["register_band_property_counts"].items():
        reg[k] = reg.get(k, 0) + v
    tot = sum(reg.values())
    reg_bp = {k: v / tot for k, v in reg.items()}
    reg_b = {}
    for k, v in reg_bp.items():
        reg_b[k.split("|")[0]] = reg_b.get(k.split("|")[0], 0.0) + v

    def ew_fact(wmask, tag):
        out = []
        for (lo, hi) in windows:
            iv = (g >= lo) & (g <= hi)
            for ch_name, ch in (("fabric_strict", fs), ("fabric_tolerant", ft),
                                ("coarse_geometry_only", cs),
                                ("no_characteristics_match",
                                 np.ones(len(fs), bool))):
                for tx_name, tx in (("all_transaction_types",
                                     np.ones(len(fs), bool)),
                                    ("excl_retrofit_programme", ~is_retro),
                                    ("rental_second_cert_only", is_rent),
                                    ("marketed_sale_second_cert_only", is_sale)):
                    tier = 1 if (ch_name in ("fabric_strict", "fabric_tolerant")
                                 and tx_name == "all_transaction_types") else 2
                    m = wmask & iv & wm & ch & tx
                    n = int(m.sum())
                    if n < 30:
                        continue
                    cb = LETTERS[b0[m]]
                    cbp = np.char.add(np.char.add(LETTERS[b0[m]], "|"),
                                      pd.Series(pt0[m]).map(ptv).fillna("")
                                      .to_numpy().astype(str))
                    for rw_name, r in (("unweighted", None),
                                       ("reweight_band",
                                        reweight(dis[m], cb, reg_b)),
                                       ("reweight_band_x_property_type",
                                        reweight(dis[m], cbp, reg_bp))):
                        if rw_name == "unweighted":
                            rec = {"rate": float(dis[m].mean()),
                                   "kish_neff": n, "register_mass_covered": 1.0}
                        elif r is None:
                            continue
                        else:
                            rec = r
                        out.append({"cut": f"interval_{lo}_{hi}d|{ch_name}|"
                                           f"{tx_name}|{rw_name}",
                                    "tier": tier, "n": n, "basis": tag, **rec})
        return out

    rows["england_wales|stock"] = ew_fact(np.ones(len(g), bool), "stock")
    for win in ("2026-06", "2025-06"):
        rows[f"england_wales|matched_{win}"] = ew_fact(ym == win, f"m{win}")

    # ------------------------------------------------------------- France
    fr = pd.read_parquet(PROC / "fr_pairs.parquet")
    gf = fr["gap"].to_numpy()
    same_era = (fr["era0"] == fr["era1"]).to_numpy()
    s0, s1 = fr["surf0"].to_numpy(), fr["surf1"].to_numpy()
    s_ok = ~np.isnan(s0) & ~np.isnan(s1)
    surf_strict = s_ok & (s0 == s1)
    surf_tol = s_ok & (np.abs(s0 - s1) <= 1.0)
    chr_ok = np.ones(len(fr), bool)
    for c in ("per", "hen"):
        c0, c1 = fr[f"{c}0"].to_numpy(), fr[f"{c}1"].to_numpy()
        chr_ok &= (c0 == c1) & (c0 != 0)
    hg0, hg1 = fr["hgen0"].to_numpy(), fr["hgen1"].to_numpy()
    hgen_soft = (hg0 == hg1) | (hg0 == 0) | (hg1 == 0)
    hgen_strict = (hg0 == hg1) & (hg0 != 0)
    full_strict = surf_strict & chr_ok & hgen_soft
    full_tol = surf_tol & chr_ok & hgen_soft
    ver_same = ((fr["ver0"].to_numpy() == fr["ver1"].to_numpy())
                & (fr["ver0"].to_numpy() != 0))
    ok_key = ~fr["key_conflict"].to_numpy()
    fb0, fb1 = fr["band0"].to_numpy(), fr["band1"].to_numpy()
    fdis = fb0 != fb1
    kind = fr["kind"].to_numpy()
    ymf = pd.PeriodIndex(pd.to_datetime(fr["day1"].to_numpy()
                                        .astype("datetime64[D]")),
                         freq="M").astype(str).to_numpy()
    reg_bt = {k: v for k, v in frb["register_band_by_type"].items()
              if not k.startswith("nan")}
    tf = sum(reg_bt.values())
    reg_bt = {k: v / tf for k, v in reg_bt.items()}
    reg_bf = {}
    for k, v in reg_bt.items():
        reg_bf[k.split("|")[0]] = reg_bf.get(k.split("|")[0], 0.0) + v

    def fr_fact(wmask, tag):
        out = []
        for (lo, hi) in windows:
            iv = (gf >= lo) & (gf <= hi)
            for ch_name, ch in (
                    ("characteristics_strict", full_strict),
                    ("characteristics_tolerant", full_tol),
                    ("surface_only", surf_strict),
                    ("characteristics_plus_generator", full_strict & hgen_strict),
                    ("characteristics_plus_same_version", full_strict & ver_same),
                    ("no_characteristics_match", np.ones(len(gf), bool))):
                for ky_name, ky in (("all_keys", np.ones(len(gf), bool)),
                                    ("maison_only", kind == "maison"),
                                    ("appartement_only", kind != "maison")):
                    tier = 1 if (ch_name in (
                        "characteristics_strict", "characteristics_tolerant",
                        "characteristics_plus_generator",
                        "characteristics_plus_same_version")
                        and ky_name == "all_keys") else 2
                    m = wmask & iv & same_era & ok_key & ch & ky
                    n = int(m.sum())
                    if n < 30:
                        continue
                    cb = LETTERS[fb0[m]]
                    kd = np.where(kind[m] == "maison", "maison", "appartement")
                    cbt = np.char.add(np.char.add(LETTERS[fb0[m]], "|"), kd)
                    for rw_name, r in (("unweighted", None),
                                       ("reweight_band",
                                        reweight(fdis[m], cb, reg_bf)),
                                       ("reweight_band_x_type",
                                        reweight(fdis[m], cbt, reg_bt))):
                        if rw_name == "unweighted":
                            rec = {"rate": float(fdis[m].mean()),
                                   "kish_neff": n, "register_mass_covered": 1.0}
                        elif r is None:
                            continue
                        else:
                            rec = r
                        out.append({"cut": f"interval_{lo}_{hi}d|{ch_name}|"
                                           f"{ky_name}|{rw_name}",
                                    "tier": tier, "n": n, "basis": tag, **rec})
        return out

    rows["france|stock"] = fr_fact(np.ones(len(gf), bool), "stock")
    for win in ("2026-06", "2024-06"):
        rows[f"france|matched_{win}"] = fr_fact(ymf == win, f"m{win}")

    # -------------------------------------------------------- Netherlands
    raw = pd.read_csv(PROC / "nl_repeat_pairs_202607.csv", dtype=str).fillna("")
    raw["days"] = pd.to_numeric(raw["days"], errors="coerce")
    p = raw[raw["band_1"].isin(NL_RANK) & raw["band_2"].isin(NL_RANK)
            & raw["days"].notna()]
    p = p[(p["klasse_1"] == p["klasse_2"]) & (p["berek_1"] == p["berek_2"])
          & (p["type_1"] == p["type_2"]) & (p["subtype_1"] == p["subtype_2"])
          & (p["bouwjaar_1"] == p["bouwjaar_2"]) & (p["area_1"] == p["area_2"])]
    p = p.reset_index(drop=True)
    days = p["days"].to_numpy()
    d12 = (p["band_1"] != p["band_2"]).to_numpy()
    s70, s71 = p["band_1"].map(NL_TO_SEVEN), p["band_2"].map(NL_TO_SEVEN)
    d7 = (s70 != s71).to_numpy()
    es = ((p["status_1"] == "Bestaand") & (p["status_2"] == "Bestaand")).to_numpy()
    reg_nl = json.loads((RES / "nl_register_band_type_target.json").read_text())
    t = sum(reg_nl.values())
    reg_nl_share = {k: v / t for k, v in reg_nl.items()}
    reg_nl_band = {}
    for k, v in reg_nl_share.items():
        reg_nl_band[k.split("|")[0]] = reg_nl_band.get(k.split("|")[0], 0.0) + v
    reg_nl7_share, reg_nl7_band = {}, {}
    for k, v in reg_nl_share.items():
        b, ty = k.split("|", 1)
        kk = NL_TO_SEVEN[b] + "|" + ty
        reg_nl7_share[kk] = reg_nl7_share.get(kk, 0.0) + v
    for k, v in reg_nl7_share.items():
        reg_nl7_band[k.split("|")[0]] = reg_nl7_band.get(k.split("|")[0], 0.0) + v
    cb12 = p["band_1"].to_numpy()
    cbt12 = (p["band_1"] + "|" + p["type_1"]).to_numpy()
    cb7 = s70.to_numpy(); cbt7 = (s70 + "|" + p["type_1"]).to_numpy()

    nl = []
    for (lo, hi) in windows:
        iv = (days >= lo) & (days <= hi)
        for sc_name, dd, rb, rbt, tb, tbt in (
                ("twelve_category", d12, cb12, cbt12, reg_nl_band, reg_nl_share),
                ("seven_category", d7, cb7, cbt7, reg_nl7_band, reg_nl7_share)):
            for st_name, st in (("all_statuses", np.ones(len(p), bool)),
                                ("existing_stock_only", es)):
                m = iv & st
                n = int(m.sum())
                if n < 30:
                    continue
                for rw_name, r in (("unweighted", None),
                                   ("reweight_band", reweight(dd[m], rb[m], tb)),
                                   ("reweight_band_x_building_type",
                                    reweight(dd[m], rbt[m], tbt))):
                    if rw_name == "unweighted":
                        rec = {"rate": float(dd[m].mean()), "kish_neff": n,
                               "register_mass_covered": 1.0}
                    elif r is None:
                        continue
                    else:
                        rec = r
                    nl.append({"cut": f"interval_{lo}_{hi}d|{sc_name}|"
                                      f"{st_name}|{rw_name}",
                               "tier": 1 if st_name == "all_statuses" else 2,
                               "n": n, "basis": "matched", **rec})
    rows["netherlands|matched"] = nl
    return rows


# ------------------------------------------------------- toy control path
def toy_rows(windows, dims):
    """Closed-form toy factorial: rate = 30 - 0.004*(hi-lo) - ch - rw."""
    ch = sorted(dims["ch"]); rw = sorted(dims["rw"])
    ch_off = {c: o for c, o in zip(ch, [0.0, 1.5, 3.0])}
    rw_off = {r: o for r, o in zip(rw, [0.0, 0.5])}
    out = []
    for (lo, hi) in windows:
        for c in ch:
            for r in rw:
                rate = (30.0 - 0.004 * (hi - lo) - ch_off[c] - rw_off[r]) / 100.0
                out.append({"cut": f"interval_{lo}_{hi}d|{c}|{r}", "tier": 1,
                            "n": 1000, "kish_neff": 1000,
                            "register_mass_covered": 1.0, "rate": rate,
                            "basis": "toy"})
    return out


def run_toy(root: Path, results_text: Path, reference_pp: float):
    e = enumerate_code(root, skip=())
    wins = [(lo, hi) for lo, hi in e["interval_windows"]]
    dims = {"ch": set(), "rw": set()}
    for k, v in e["dimension_values"].items():
        if k.split(":")[1].startswith("ch_name"):
            dims["ch"] |= set(v)
        if k.split(":")[1].startswith("rw_name"):
            dims["rw"] |= set(v)
    rows = toy_rows(wins, dims)
    b = best(rows, tier=1)
    audit = sorted(set(windows_in_text(results_text)) - set(wins))
    gap = reference_pp - b["value_pp"]
    v = "OVERTURNED" if (gap > 0.50 or audit) else (
        "WEAKENED" if gap >= 0.05 else "SURVIVES")
    return {"enumerated_windows": wins, "dimensions": {k: sorted(x)
                                                       for k, x in dims.items()},
            "cells": len(rows), "enumerated_minimum_pp": b["value_pp"],
            "winning_cut": b["winning_cut"], "reference_pp": reference_pp,
            "shortfall_pp": round(gap, 4), "dimension_audit": audit,
            "verdict": v}


def main():
    out = {"attack": "A5", "claim": "K5", "seed": SEED,
           "floors": {"min_kish_neff": MIN_NEFF, "min_register_mass": MIN_MASS}}

    toy = WS / "05-paper-workspaces" / "UK35-epc-test-retest" / "attacks" / "toy_pipeline"
    if not toy.exists():
        toy = Path(__file__).resolve().parent.parent.parent / "attacks" / "toy_pipeline"
    # analytic toy minimum: 30 - 0.004*(730-1) - 3.0 - 0.5
    analytic = round(30.0 - 0.004 * 729 - 3.0 - 0.5, 4)
    ct = run_toy(toy, toy / "TOY-RESULTS.md", analytic)
    out["control_true"] = {"construction": "frozen toy pipeline, Amendment 1; "
                                           "analytic minimum %.4f pp" % analytic,
                           **ct}

    inj = RESV2 / "toy_pipeline_injected"
    if inj.exists():
        shutil.rmtree(inj)
    shutil.copytree(toy, inj)
    (inj / "t4_injected.py").write_text(
        '"""Injected cut, CONTROL-FALSE for A5. The enumerator is not told about\n'
        'this file; it must find the window by parsing it."""\n\n\n'
        'def injected(g):\n'
        '    return (g >= 1) & (g <= 1480)\n')
    cf = run_toy(inj, inj / "TOY-RESULTS.md", analytic)
    out["control_false"] = {"construction": "one additional interval window "
                                            "injected into the toy pipeline, "
                                            "worth 3.00 pp below the minimum",
                            **cf}
    out["control_false_verdict"] = cf["verdict"]
    out["control_true_verdict"] = ct["verdict"]
    out["attack_admissible"] = admissible(cf["verdict"], ct["verdict"])

    # ------------------------------------------------------------- real
    code = Path(__file__).resolve().parent.parent
    e = enumerate_code(code)
    wins = [tuple(w) for w in e["interval_windows"]]
    res_windows = windows_in_text(code.parent / "RESULTS.md")
    audit = sorted(set(res_windows) - set(wins))
    rows = build_rows(wins)
    per = {}
    worst = 0.0
    for key, rr in rows.items():
        b1 = best(rr, 1); b2 = best(rr, 2)
        rep = REPORTED.get(key)
        d = None
        if rep is not None and b1 is not None:
            d = round(rep - b1["value_pp"], 4)
            worst = max(worst, d)
        per[key] = {"cells": len(rr), "tier1_minimum": b1,
                    "tier2_minimum": b2, "reported_tier1_pp": rep,
                    "shortfall_pp": d}
    v = "OVERTURNED" if (worst > 0.50 or audit) else (
        "WEAKENED" if worst >= 0.05 else "SURVIVES")
    out["real"] = {
        "enumerated_interval_windows": wins,
        "windows_named_in_RESULTS_md": res_windows,
        "dimension_audit_set_difference": audit,
        "dimensions_by_script": e["dimension_values"],
        "per_register_basis": per,
        "largest_shortfall_pp": round(worst, 4),
        "verdict": v}
    out["verdict"] = v if out["attack_admissible"] else "INADMISSIBLE"
    print(dump("a05_least_favourable", out))
    print("CF", cf["verdict"], "CT", ct["verdict"], "ADM",
          out["attack_admissible"], "REAL", out["verdict"],
          "worst shortfall", worst, "audit", audit)
    for k, p in per.items():
        if p["reported_tier1_pp"] is not None:
            print(" ", k, "reported", p["reported_tier1_pp"], "enumerated",
                  p["tier1_minimum"]["value_pp"], "cut",
                  p["tier1_minimum"]["winning_cut"])


if __name__ == "__main__":
    main()
