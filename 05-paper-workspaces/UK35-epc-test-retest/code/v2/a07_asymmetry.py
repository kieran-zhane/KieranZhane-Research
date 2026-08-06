#!/usr/bin/env python3
"""A7 for K7. The upward asymmetry is an ordering artefact, not a property of
the process. Ordering rebuilt on the certificate hash, strictly positive survey
gap, Bowker and Stuart-Maxwell.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2lib import PROC, SEED, admissible, bowker_stuart, dump, synth_pairs


def attack(b0, b1, label=""):
    bs = bowker_stuart(b0, b1)
    M = np.array(bs["matrix"], float)
    dc = M[3, 2]; cd = M[2, 3]
    ratio = float(dc / cd) if cd > 0 else float("inf")
    dis = b0 != b1
    one = float((np.abs(b1 - b0)[dis] == 1).mean()) if dis.sum() else 0.0
    p = bs["stuart_maxwell_p"]
    if p > 0.001 or ratio < 2.0 or one < 0.75:
        v = "OVERTURNED"
    elif p < 1e-6 and ratio >= 4.0 and one >= 0.85:
        v = "SURVIVES"
    else:
        v = "WEAKENED"
    return {"label": label, "n": int(len(b0)),
            "disagreements": int(dis.sum()),
            "rate": round(float(dis.mean()), 6),
            "share_towards_A": round(float((b1 < b0).mean()), 6),
            "share_towards_G": round(float((b1 > b0).mean()), 6),
            "count_D_to_C": int(dc), "count_C_to_D": int(cd),
            "ratio_D_to_C_over_C_to_D": round(ratio, 6),
            "one_band_share_of_disagreements": round(one, 6),
            **bs, "verdict": v}


def load(path):
    ew = pd.read_parquet(path, columns=["gap", "band0", "band1", "same_era",
                                        "same_rt", "fabric_strict", "insp0",
                                        "insp1"])
    g = ew["gap"].to_numpy()
    head = ((g >= 1) & (g <= 730) & ew["same_era"].to_numpy()
            & ew["same_rt"].to_numpy() & ew["fabric_strict"].to_numpy())
    i0, i1 = ew["insp0"].to_numpy(), ew["insp1"].to_numpy()
    pos = head & (i0 >= 0) & (i1 >= 0) & ((i1 - i0) >= 1)
    return (ew["band0"].to_numpy()[pos], ew["band1"].to_numpy()[pos],
            int(head.sum()), int(pos.sum()))


def main():
    b0, b1, n_head, n_pos = load(PROC / "ew_pairs_hash.parquet")
    out = {"attack": "A7", "claim": "K7", "seed": SEED,
           "population": {"headline_pairs_hash_ordering": n_head,
                          "strictly_positive_survey_gap": n_pos}}

    rng = np.random.default_rng(SEED)
    sw = rng.random(len(b0)) < 0.5
    cf = attack(np.where(sw, b1, b0), np.where(sw, b0, b1), "control_false")
    sp = synth_pairs(n=200000, seed=SEED, up_down_odds=6.0, p_two_plus=0.10,
                     p_disagree=0.31)
    ct = attack(sp["band_1"], sp["band_2"], "control_true")
    out["control_false"] = {"construction": "certificate order swapped with "
                                            "probability 0.5", **cf}
    out["control_true"] = {"construction": "synth_pairs, 6 to 1 up-down odds, "
                                           "one-band steps at 0.90", **ct}
    out["control_false_verdict"] = cf["verdict"]
    out["control_true_verdict"] = ct["verdict"]
    out["attack_admissible"] = admissible(cf["verdict"], ct["verdict"])

    real = attack(b0, b1, "real")
    out["real"] = real
    ob0, ob1, on, op = load(PROC / "ew_pairs.parquet")
    out["diagnostic_original_ordering"] = attack(ob0, ob1, "original_sort_key")
    out["verdict"] = real["verdict"] if out["attack_admissible"] else "INADMISSIBLE"
    print(dump("a07_asymmetry", out))
    print("CF", cf["verdict"], "p", cf["stuart_maxwell_p"], "ratio",
          cf["ratio_D_to_C_over_C_to_D"], "| CT", ct["verdict"], "| ADM",
          out["attack_admissible"], "REAL", out["verdict"],
          "p", real["stuart_maxwell_p"], "ratio",
          real["ratio_D_to_C_over_C_to_D"], "oneband",
          real["one_band_share_of_disagreements"])


if __name__ == "__main__":
    main()
