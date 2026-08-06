#!/usr/bin/env python3
"""A6 for K6. The band-C line is exposed only because band D is modal."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2lib import PROC, RES, SEED, admissible, dump, synth_pairs, wilson

CUTS = ["A|B", "B|C", "C|D", "D|E", "E|F", "F|G"]


def reweight(dis, cells, target):
    tab = pd.DataFrame({"cell": np.asarray(cells), "dis": np.asarray(dis)})
    pair_share = tab["cell"].value_counts(normalize=True)
    tgt = pd.Series(target, dtype=float)
    tgt = tgt[tgt.index.isin(pair_share.index)]
    if tgt.sum() == 0:
        return None
    tgt = tgt / tgt.sum()
    w = (tgt / pair_share[tgt.index]).to_dict()
    ww = tab["cell"].map(w).fillna(0.0).to_numpy()
    return float((ww * tab["dis"]).sum() / ww.sum())


def flip_profile(b0, b1, weights_cells=None, target=None):
    out = {}
    for i, name in enumerate(CUTS):
        f = (b0 <= i) != (b1 <= i)
        n = len(b0)
        lo, hi = wilson(int(f.sum()), n)
        share = float(f.mean()) if weights_cells is None else \
            reweight(f, weights_cells, target)
        out[name] = {"flip_share": round(float(share), 6),
                     "raw_share": round(float(f.mean()), 6),
                     "wilson95_lo": lo, "wilson95_hi": hi, "n": int(n)}
    vals = {k: v["flip_share"] for k, v in out.items()}
    largest = max(vals, key=vals.get)
    others = [v for k, v in vals.items() if k != "C|D"]
    E = vals["C|D"] / (sum(others) / len(others))
    return {"cuts": out, "ranking": sorted(vals, key=vals.get, reverse=True),
            "largest": largest, "excess_exposure_E": round(float(E), 6)}


def verdict(prof):
    if prof["largest"] != "C|D":
        return "OVERTURNED"
    E = prof["excess_exposure_E"]
    if E < 1.50:
        return "OVERTURNED"
    if E < 2.00:
        return "WEAKENED"
    return "SURVIVES"


def main():
    ew = pd.read_parquet(PROC / "ew_pairs.parquet",
                         columns=["gap", "band0", "band1", "same_era",
                                  "same_rt", "fabric_strict", "pt0"])
    g = ew["gap"].to_numpy()
    head = ((g >= 1) & (g <= 730) & ew["same_era"].to_numpy()
            & ew["same_rt"].to_numpy() & ew["fabric_strict"].to_numpy())
    d = ew[head]
    b0, b1 = d["band0"].to_numpy(), d["band1"].to_numpy()

    ewb = json.loads((RES / "ew_build.json").read_text())
    ptv = {v: k for k, v in ewb["vocab"]["property_type"].items()}
    reg = {}
    for k, v in ewb["register_band_property_counts"].items():
        reg[k] = reg.get(k, 0) + v
    tot = sum(reg.values())
    reg_bp = {k: v / tot for k, v in reg.items()}
    L = np.array(list("ABCDEFG"))
    cells = np.char.add(np.char.add(L[b0], "|"),
                        pd.Series(d["pt0"].to_numpy()).map(ptv)
                        .fillna("").to_numpy().astype(str))

    out = {"attack": "A6", "claim": "K6", "seed": SEED,
           "population": {"restriction": "gap 1-730d, within method, fabric "
                                         "strict", "pairs": int(head.sum())},
           "adjudicated_on": "unweighted headline population; the "
                             "register-reweighted profile is reported beside it"}

    cf = synth_pairs(n=200000, seed=SEED,
                     band_marginal=np.ones(7) / 7.0, p_disagree=0.30,
                     p_two_plus=0.0, up_down_odds=1.0)
    cfp = flip_profile(cf["band_1"], cf["band_2"])
    ct = synth_pairs(n=200000, seed=SEED,
                     band_marginal=np.array([0, 0, .5, .5, 0, 0, 0]),
                     p_disagree=0.30, p_two_plus=0.0, up_down_odds=1.0)
    ctp = flip_profile(ct["band_1"], ct["band_2"])
    out["control_false"] = {"construction": "uniform band marginal, symmetric "
                                            "one-band noise", **cfp,
                            "verdict": verdict(cfp)}
    out["control_true"] = {"construction": "all mass on C and D, one-band noise",
                           **ctp, "verdict": verdict(ctp)}
    out["control_false_verdict"] = verdict(cfp)
    out["control_true_verdict"] = verdict(ctp)
    out["attack_admissible"] = admissible(verdict(cfp), verdict(ctp))

    real = flip_profile(b0, b1)
    rw = flip_profile(b0, b1, weights_cells=cells, target=reg_bp)
    out["real_unweighted"] = {**real, "verdict": verdict(real)}
    out["real_register_reweighted"] = {**rw, "verdict": verdict(rw)}
    out["band_marginal_first_certificate"] = {
        c: round(float((b0 == i).mean()), 5) for i, c in enumerate("ABCDEFG")}
    out["verdict"] = verdict(real) if out["attack_admissible"] else "INADMISSIBLE"
    print(dump("a06_bandc", out))
    print("CF", out["control_false_verdict"], "CT", out["control_true_verdict"],
          "ADM", out["attack_admissible"], "REAL", out["verdict"],
          "largest", real["largest"], "E", real["excess_exposure_E"],
          "| rw largest", rw["largest"], "E", rw["excess_exposure_E"])


if __name__ == "__main__":
    main()
