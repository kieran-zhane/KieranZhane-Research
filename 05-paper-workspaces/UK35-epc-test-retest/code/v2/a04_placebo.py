#!/usr/bin/env python3
"""A4 for K4. The restriction effect is not renovation, it is the restriction.

r = R_zero / R_short, ordering rebuilt on the certificate hash (section 2.3).
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2lib import PROC, SEED, admissible, dump, synth_pairs

REPS = 4000


def cellmat(dwelling, zero, short, restr, dis):
    """Per-dwelling counts for the eight quantities the statistic needs.

    Dwellings with identical count vectors are exchangeable under the
    dwelling bootstrap, so the D x 8 matrix is collapsed to its distinct
    signatures with multiplicities. The resampling distribution is unchanged.
    """
    live = zero | short
    dwl = dwelling[live]
    d, inv = np.unique(dwl, return_inverse=True)
    D = len(d)
    M = np.zeros((D, 8), np.int32)
    allm = np.ones(live.sum(), bool)
    for j, (arm, sel) in enumerate([(zero[live], allm), (zero[live], restr[live]),
                                    (short[live], allm),
                                    (short[live], restr[live])]):
        m = arm & sel
        np.add.at(M[:, 2 * j], inv[m], 1)
        np.add.at(M[:, 2 * j + 1], inv[m & dis[live]], 1)
    sig, mult = np.unique(M, axis=0, return_counts=True)
    return sig.astype(float), mult.astype(float), D


def stat_from_sums(s):
    n_z, k_z, n_zr, k_zr, n_s, k_s, n_sr, k_sr = s
    if min(n_z, n_zr, n_s, n_sr) == 0 or k_z == 0 or k_s == 0:
        return None
    R_zero = 1.0 - (k_zr / n_zr) / (k_z / n_z)
    R_short = 1.0 - (k_sr / n_sr) / (k_s / n_s)
    if R_short == 0:
        return None
    return R_zero / R_short, R_zero, R_short


def attack(dwelling, zero, short, restr, dis, reps=REPS, seed=SEED, label=""):
    sig, mult, D = cellmat(dwelling, zero, short, restr, dis)
    s = mult @ sig
    got = stat_from_sums(s)
    if got is None:
        return {"label": label, "r": None, "verdict": "OVERTURNED"}
    r, Rz, Rs = got
    rng = np.random.default_rng(seed)
    p = mult / mult.sum()
    vals = []
    block = 500
    for _ in range(0, reps, block):
        W = rng.multinomial(D, p, size=block).astype(float)
        for row in W @ sig:
            g = stat_from_sums(row)
            if g is not None and np.isfinite(g[0]):
                vals.append(g[0])
    vals = np.array(vals, float)
    lo = float(np.percentile(vals, 2.5)) if len(vals) else None
    hi = float(np.percentile(vals, 97.5)) if len(vals) else None
    if r >= 0.50:
        v = "OVERTURNED"
    elif r > 0.35:
        v = "WEAKENED"
    else:
        v = "SURVIVES" if (hi is not None and hi < 0.50) else "WEAKENED"
    return {"label": label, "r": round(float(r), 6),
            "R_zero": round(float(Rz), 6), "R_short": round(float(Rs), 6),
            "n_zero_unrestricted": int(s[0]), "n_zero_restricted": int(s[2]),
            "n_short_unrestricted": int(s[4]), "n_short_restricted": int(s[6]),
            "rate_zero_unrestricted": round(float(s[1] / s[0]), 6),
            "rate_zero_restricted": round(float(s[3] / s[2]), 6),
            "rate_short_unrestricted": round(float(s[5] / s[4]), 6),
            "rate_short_restricted": round(float(s[7] / s[6]), 6),
            "boot_lo": round(lo, 6) if lo is not None else None,
            "boot_hi": round(hi, 6) if hi is not None else None,
            "boot_reps_valid": int(len(vals)), "dwellings": int(D),
            "distinct_signatures": int(sig.shape[0]),
            "verdict": v}


def real_panel(path, char_col="fabric_strict"):
    ew = pd.read_parquet(path)
    g = ew["gap"].to_numpy()
    i0, i1 = ew["insp0"].to_numpy(), ew["insp1"].to_numpy()
    wm = (ew["same_era"] & ew["same_rt"]).to_numpy()
    ok_insp = (i0 >= 0) & (i1 >= 0)
    zero = (g == 0) & ok_insp & (np.abs(i1 - i0) >= 1) & wm
    short = (g >= 1) & (g <= 730) & wm
    return {"dwelling": ew["uprn"].to_numpy(), "zero": zero, "short": short,
            "restr": ew[char_col].to_numpy(),
            "dis": (ew["band0"].to_numpy() != ew["band1"].to_numpy())}


def control(kind, n=400000, seed=SEED):
    """CONTROL-FALSE: the restriction bites identically at zero and short
    elapsed time (r = 1). CONTROL-TRUE: all short-interval excess is renovation
    that does not exist at zero elapsed time (R_zero = 0, r = 0)."""
    sp = synth_pairs(n=n, seed=seed, gap_dist=(0.35, 0.25, 0.25, 0.15))
    rng = np.random.default_rng(seed + 1)
    gap = sp["gap"]
    zero = gap == 0
    short = (gap >= 1) & (gap <= 730)
    restr = rng.random(n) < 0.55
    if kind == "false":
        p = np.where(restr, 0.15, 0.30)          # no dependence on elapsed time
    else:
        reno = (~zero) & (rng.random(n) < 0.40)
        restr = np.where(zero, restr, restr & ~reno)
        p = np.where(zero, 0.20, np.where(reno, 0.50, 0.20))
    dis = rng.random(n) < p
    return {"dwelling": sp["dwelling_key"], "zero": zero, "short": short,
            "restr": restr, "dis": dis}


def main():
    out = {"attack": "A4", "claim": "K4", "seed": SEED,
           "ordering": "certificate-hash tie-break, ew_pairs_hash.parquet",
           "threshold_note": "0.50 retained from the round-two response"}
    cf = attack(**control("false"), label="control_false")
    ct = attack(**control("true"), label="control_true")
    out["control_false"] = cf
    out["control_true"] = ct
    out["control_false_verdict"] = cf["verdict"]
    out["control_true_verdict"] = ct["verdict"]
    out["attack_admissible"] = admissible(cf["verdict"], ct["verdict"])

    real = attack(**real_panel(PROC / "ew_pairs_hash.parquet"), label="real")
    out["real_england_wales"] = real
    out["diagnostic_original_ordering"] = attack(
        **real_panel(PROC / "ew_pairs.parquet"), label="original_sort_key")
    out["verdict"] = real["verdict"] if out["attack_admissible"] else "INADMISSIBLE"
    print(dump("a04_placebo", out))
    print("CF", cf["verdict"], cf["r"], "CT", ct["verdict"], ct["r"], "ADM",
          out["attack_admissible"], "REAL", out["verdict"], "r", real["r"],
          "Rzero", real["R_zero"], "Rshort", real["R_short"],
          "boot", real["boot_lo"], real["boot_hi"])


if __name__ == "__main__":
    main()
