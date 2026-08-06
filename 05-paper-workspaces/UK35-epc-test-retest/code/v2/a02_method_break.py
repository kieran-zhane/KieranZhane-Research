#!/usr/bin/env python3
"""A2 for K2. England and Wales and French method-break contrasts as era-composition
artefacts. Falsification condition as amended (amendment 2): this attack's two
registers only.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2lib import (PROC, SEED, admissible, crude_rr, dump, strata_mh,
                   synth_pairs)


def gapband(g):
    return np.where(g <= 90, "1_90", np.where(g <= 365, "91_365", "366_730"))


def one_register(exposed, outcome, gap_band, band0, quarter, label):
    sk = np.array([f"{a}|{b}" for a, b in zip(gap_band, band0)])
    pooled = strata_mh(exposed, outcome, sk)
    qs = set(np.asarray(quarter)[np.asarray(exposed, bool)].tolist())
    keep = np.asarray(exposed, bool) | np.isin(quarter, list(qs))
    restr = strata_mh(np.asarray(exposed)[keep], np.asarray(outcome)[keep],
                      sk[keep])
    return {"register": label, "n": int(len(exposed)),
            "n_cross_era": int(np.asarray(exposed).sum()),
            "crude_rr": crude_rr(exposed, outcome),
            "mh_pooled": pooled,
            "calendar_restricted_quarters": sorted(qs)[:8],
            "n_calendar_restricted": int(keep.sum()),
            "mh_calendar_restricted": restr,
            "clears_1": bool(restr["lo"] is not None and restr["lo"] > 1.00)}


def verdict(res_ew, res_fr):
    k = int(res_ew["clears_1"]) + int(res_fr["clears_1"])
    return {0: "OVERTURNED", 1: "WEAKENED", 2: "SURVIVES"}[k]


def load_ew():
    ew = pd.read_parquet(PROC / "ew_pairs.parquet",
                         columns=["gap", "band0", "band1", "era0", "era1",
                                  "fabric_strict", "day1"])
    g = ew["gap"].to_numpy()
    m = (g >= 1) & (g <= 730) & ew["fabric_strict"].to_numpy()
    d = ew[m]
    q = pd.PeriodIndex(pd.to_datetime(d["day1"].to_numpy()
                                      .astype("datetime64[D]")),
                       freq="Q").astype(str).to_numpy()
    return {"exposed": (d["era0"].to_numpy() != d["era1"].to_numpy()),
            "outcome": (d["band0"].to_numpy() != d["band1"].to_numpy()),
            "gap_band": gapband(d["gap"].to_numpy()),
            "band0": d["band0"].to_numpy(), "quarter": q,
            "era0": d["era0"].to_numpy(), "era1": d["era1"].to_numpy(),
            "top_era": 3}


def load_fr():
    fr = pd.read_parquet(PROC / "fr_pairs.parquet")
    g = fr["gap"].to_numpy()
    s0, s1 = fr["surf0"].to_numpy(), fr["surf1"].to_numpy()
    s_ok = ~np.isnan(s0) & ~np.isnan(s1)
    chr_ok = np.ones(len(fr), bool)
    for c in ("per", "hen"):
        c0, c1 = fr[f"{c}0"].to_numpy(), fr[f"{c}1"].to_numpy()
        chr_ok &= (c0 == c1) & (c0 != 0)
    hg0, hg1 = fr["hgen0"].to_numpy(), fr["hgen1"].to_numpy()
    hgen_soft = (hg0 == hg1) | (hg0 == 0) | (hg1 == 0)
    full_strict = (s_ok & (s0 == s1)) & chr_ok & hgen_soft
    ok_key = ~fr["key_conflict"].to_numpy()
    m = (g >= 1) & (g <= 730) & full_strict & ok_key
    d = fr[m]
    q = pd.PeriodIndex(pd.to_datetime(d["day1"].to_numpy()
                                      .astype("datetime64[D]")),
                       freq="Q").astype(str).to_numpy()
    return {"exposed": (d["era0"].to_numpy() != d["era1"].to_numpy()),
            "outcome": (d["band0"].to_numpy() != d["band1"].to_numpy()),
            "gap_band": gapband(d["gap"].to_numpy()),
            "band0": d["band0"].to_numpy(), "quarter": q,
            "era0": d["era0"].to_numpy(), "era1": d["era1"].to_numpy(),
            "top_era": 1}


def run(ew, fr, label):
    a = one_register(ew["exposed"], ew["outcome"], ew["gap_band"], ew["band0"],
                     ew["quarter"], "england_wales")
    b = one_register(fr["exposed"], fr["outcome"], fr["gap_band"], fr["band0"],
                     fr["quarter"], "france")
    return {"label": label, "england_wales": a, "france": b,
            "verdict": verdict(a, b)}


def permute_era(d, seed):
    rng = np.random.default_rng(seed)
    o = dict(d)
    o["exposed"] = d["exposed"][rng.permutation(len(d["exposed"]))]
    return o


def synth_register(n, n_cross, seed, quarters):
    sp = synth_pairs(n=n, seed=seed, cross_frac=n_cross / n,
                     p_disagree=0.30, p_disagree_cross=0.50,
                     gap_dist=(0.0, 0.40, 0.35, 0.25), arms_matched=True)
    gb = np.array(["1_90", "91_365", "366_730"])[np.clip(sp["gap_band"] - 1, 0, 2)]
    rng = np.random.default_rng(seed + 7)
    q = rng.choice(quarters, size=n)
    return {"exposed": sp["cross"], "outcome": sp["disagree"], "gap_band": gb,
            "band0": sp["band_1"], "quarter": q}


def main():
    ew, fr = load_ew(), load_fr()
    out = {"attack": "A2", "claim": "K2", "seed": SEED,
           "amendment": "falsification condition per Amendment 2, two registers",
           "population": {
               "england_wales": {"restriction": "fabric_strict, gap 1-730d",
                                 "pairs": int(len(ew["exposed"])),
                                 "cross_era": int(ew["exposed"].sum())},
               "france": {"restriction": "characteristics strict, valid key, "
                                         "gap 1-730d",
                          "pairs": int(len(fr["exposed"])),
                          "cross_era": int(fr["exposed"].sum())}}}

    cf = run(permute_era(ew, SEED), permute_era(fr, SEED), "control_false")
    ct = run(synth_register(len(ew["exposed"]), int(ew["exposed"].sum()), SEED,
                            sorted(set(ew["quarter"].tolist()))),
             synth_register(len(fr["exposed"]), int(fr["exposed"].sum()), SEED,
                            sorted(set(fr["quarter"].tolist()))),
             "control_true")
    out["control_false"] = cf
    out["control_true"] = ct
    out["control_false_verdict"] = cf["verdict"]
    out["control_true_verdict"] = ct["verdict"]
    out["attack_admissible"] = admissible(cf["verdict"], ct["verdict"])
    real = run(ew, fr, "real")
    out["real"] = real
    # diagnostic only, does not enter the verdict: the single boundary K2 names
    diag = {}
    for nm, d, lab in (("england_wales_rdsap10", ew, "RdSAP 10, 2025-06-15"),
                       ("france_july_2024", fr, "DPE sub-era, 2024-07-01")):
        top = d["top_era"]
        cross_top = (d["era1"] == top) & (d["era0"] < top)
        keep = cross_top | (d["era0"] == d["era1"])
        diag[nm] = {"boundary": lab,
                    **one_register(cross_top[keep], d["outcome"][keep],
                                   d["gap_band"][keep], d["band0"][keep],
                                   d["quarter"][keep], nm)}
    out["diagnostic_single_boundary"] = diag
    out["verdict"] = real["verdict"] if out["attack_admissible"] else "INADMISSIBLE"
    print(dump("a02_method_break", out))
    print("CF", cf["verdict"], "CT", ct["verdict"], "ADM",
          out["attack_admissible"], "REAL", out["verdict"],
          "EW", real["england_wales"]["mh_calendar_restricted"]["rr"],
          real["england_wales"]["mh_calendar_restricted"]["lo"],
          "FR", real["france"]["mh_calendar_restricted"]["rr"],
          real["france"]["mh_calendar_restricted"]["lo"])


if __name__ == "__main__":
    main()
