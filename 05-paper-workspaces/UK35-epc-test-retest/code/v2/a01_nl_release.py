#!/usr/bin/env python3
"""A1 for K1. The Dutch release-boundary contrast is a gap and composition artefact.

Registered computation, ATTACK-REGISTER-V2.md section 5, A1. Run unchanged on
CONTROL-FALSE, CONTROL-TRUE and the real population.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2lib import (PROC, SEED, crude_rr, cluster_bootstrap_mh, dump, modal,
                   strata_mh, synth_pairs, admissible)

RANK12 = {c: i for i, c in enumerate(
    ["A+++++", "A++++", "A+++", "A++", "A+", "A", "B", "C", "D", "E", "F", "G"])}
SEVEN = {**{c: 0 for c in ["A+++++", "A++++", "A+++", "A++", "A+", "A"]},
         **{c: i for i, c in enumerate("BCDEFG", start=1)}}


def verdict(mh_lo, boot_lo):
    if mh_lo is None or boot_lo is None:
        return "OVERTURNED"
    if mh_lo <= 1.00 or boot_lo <= 1.00:
        return "OVERTURNED"
    if mh_lo <= 1.50:
        return "WEAKENED"
    return "SURVIVES"


def attack(exposed, outcome, gap_band, gtype, band0, cluster, reps=4000,
           seed=SEED, label=""):
    sk = np.array([f"{g}|{t}|{b}" for g, t, b in zip(gap_band, gtype, band0)])
    mh = strata_mh(exposed, outcome, sk)
    boot = cluster_bootstrap_mh(exposed, outcome, sk, cluster, reps=reps,
                                seed=seed)
    v = verdict(mh["lo"], boot["p2_5"])
    return {"label": label, "n": int(len(exposed)),
            "crude_rr": crude_rr(exposed, outcome),
            "rate_cross": round(float(np.asarray(outcome)[np.asarray(exposed, bool)].mean()), 6),
            "rate_within": round(float(np.asarray(outcome)[~np.asarray(exposed, bool)].mean()), 6),
            "mh": mh, "cluster_bootstrap": boot, "verdict": v}


def load_real():
    f = PROC / "nl_repeat_pairs_2026-07-01_2026-07-29.csv"
    d = pd.read_csv(f, dtype=str, keep_default_na=False)
    d["days"] = pd.to_numeric(d["days"], errors="coerce")
    ok = d["band_1"].isin(RANK12) & d["band_2"].isin(RANK12)
    m = (ok & (d["days"] >= 1) & (d["days"] <= 730)
         & (d["klasse_1"] == d["klasse_2"])
         & d["berek_1"].str.startswith("NTA 8800")
         & d["berek_2"].str.startswith("NTA 8800")
         & (d["type_1"] == d["type_2"]) & (d["subtype_1"] == d["subtype_2"])
         & (d["bouwjaar_1"] == d["bouwjaar_2"]) & (d["area_1"] == d["area_2"]))
    p = d[m].reset_index(drop=True)
    g = p["days"].to_numpy()
    gb = np.where(g <= 90, "1_90", np.where(g <= 365, "91_365", "366_730"))
    b0 = p["band_1"].map(SEVEN).to_numpy()
    b1 = p["band_2"].map(SEVEN).to_numpy()
    return {"exposed": (p["berek_1"] != p["berek_2"]).to_numpy(),
            "outcome": (b0 != b1), "gap_band": gb,
            "gtype": p["type_1"].to_numpy(), "band0": b0,
            "cluster": p["pc4"].to_numpy(), "n": len(p)}


def main():
    real = load_real()
    out = {"attack": "A1", "claim": "K1", "seed": SEED,
           "population": {
               "source": "nl_repeat_pairs_2026-07-01_2026-07-29.csv",
               "restriction": "short interval 1-730d, same building class, "
                              "both NTA 8800 (any release), characteristics "
                              "identical",
               "pairs": real["n"],
               "cross_release_share": round(float(real["exposed"].mean()), 6),
               "outcome_scale": "seven categories A to G, A-family collapsed"}}

    # ---- CONTROL-FALSE: permute release_id_2, so no true release effect
    cf = []
    for s in range(21):
        rng = np.random.default_rng(s)
        perm = rng.permutation(real["n"])
        ex = (real["exposed"][perm])
        r = attack(ex, real["outcome"], real["gap_band"], real["gtype"],
                   real["band0"], real["cluster"], reps=4000, seed=s,
                   label=f"control_false_seed{s}")
        cf.append(r)
    cf_verdicts = [r["verdict"] for r in cf]
    out["control_false"] = {"construction": "cross-release exposure permuted "
                                            "across pairs, which preserves the "
                                            "exposure marginal exactly",
                            "per_seed_verdicts": cf_verdicts,
                            "modal_verdict": modal(cf_verdicts),
                            "seed0": cf[0]}

    # ---- CONTROL-TRUE: synthetic panel, claim true by construction
    cl = pd.Series(real["cluster"]).value_counts().to_numpy()
    sp = synth_pairs(n=real["n"], seed=SEED, cross_frac=0.666,
                     p_disagree=0.25, p_disagree_cross=0.60,
                     gap_dist=(0.0, 0.40, 0.35, 0.25), cluster_sizes=cl,
                     n_types=7, arms_matched=True)
    ct = attack(sp["cross"], sp["disagree"],
                np.array(["1_90", "91_365", "366_730"])[
                    np.clip(sp["gap_band"] - 1, 0, 2)],
                sp["prop_type"], sp["band_1"], sp["cluster_id"],
                reps=4000, seed=SEED, label="control_true")
    out["control_true"] = {"construction": "synth_pairs n=%d, cross 0.666, "
                                           "p_dis 0.60 cross vs 0.25 within, "
                                           "arms matched on gap/type/band"
                                           % real["n"], **ct}

    out["control_false_verdict"] = out["control_false"]["modal_verdict"]
    out["control_true_verdict"] = ct["verdict"]
    out["attack_admissible"] = admissible(out["control_false_verdict"],
                                          out["control_true_verdict"])

    # ---- REAL
    rr = attack(real["exposed"], real["outcome"], real["gap_band"],
                real["gtype"], real["band0"], real["cluster"], reps=4000,
                seed=SEED, label="real")
    out["real"] = rr
    out["verdict"] = rr["verdict"] if out["attack_admissible"] else "INADMISSIBLE"
    print(dump("a01_nl_release", out))
    print("CF", out["control_false_verdict"], "CT", out["control_true_verdict"],
          "ADM", out["attack_admissible"], "REAL", out["verdict"],
          "mh", rr["mh"]["rr"], rr["mh"]["lo"], "boot", rr["cluster_bootstrap"]["p2_5"])


if __name__ == "__main__":
    main()
