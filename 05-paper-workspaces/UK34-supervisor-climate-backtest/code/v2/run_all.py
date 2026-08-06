"""UK-34 v2 driver. MANDATORY ORDER: both positive controls for every attack
first; only attacks whose claim-false control returns OVERTURNED and whose
claim-true control returns SURVIVES are run and reported on the real data.

Writes results/v2_results.json. SEED = 0, deterministic.
"""

import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import arm_table  # noqa: E402
import attacks as A  # noqa: E402
import lib  # noqa: E402


def main():
    out = {"paper": "UK-34", "protocol": "adversarial v2",
           "register": "attacks/ATTACK-REGISTER-V2.md", "seed": 0,
           "controls": {}, "admissible": {}, "results": {}}

    # ---------------------------------------------------------- shared object
    arm = arm_table.build()
    arm.to_csv(os.path.join(lib.PROC, "arm_table.csv"), index=False)
    out["arm_table"] = {
        "rows": int(len(arm)),
        "anchor_confirmed_E2": int(arm.anchor_confirmed_E2.sum()),
        "extractor_build": "E1 fitz_blocks", "extractor_anchor": "E2 char_geom",
        "per_exercise_min_node_sector_or_finer": {
            ex: (None if g.dropna().empty else int(g.min())) for ex, g in
            arm[arm.anchor_confirmed_E2 & (arm.resolution_rank <= 1)]
            .groupby("exercise_id")["earliest_numeric_node_year"]},
    }
    page_cache = {ex: lib.extract_E1(os.path.join(lib.RAW, lib.PDFS[ex]))
                  for ex in ["FED", "BOC_OSFI", "APRA"]}
    vocab = A._vocab()
    pt = A._prop_table(arm)
    pt.to_csv(os.path.join(lib.PROC, "a2_property_table.csv"))
    c14 = pd.read_csv(os.path.join(lib.PROC, "ecb_chart14_sectoral.csv"))
    codes = pd.Categorical(c14["nace_section"],
                           categories=A.SECTIONS).codes
    resid, g = A._chart14_geometry()

    # ------------------------------------------------------ CONTROLS FIRST
    ctl = {}
    ctl["A1"] = A.a1_controls(arm)
    ctl["A2"] = A.a2_controls(pt, "threshold")
    ctl["A2_binary_split_reading"] = A.a2_controls(pt, "binary_split")
    ctl["A3"] = A.a3_controls(vocab)
    ctl["A4"] = A.a4_controls(codes, len(A.SECTIONS), resid, g,
                              c14["loss_bp_rea"].values)
    ctl["A5"] = A.a5_controls()
    ctl["A6"] = (A.a6(True, "control_claim_false"),
                 A.a6(False, "control_claim_true"))
    ctl["A7"] = A.a7_controls(arm, page_cache)

    for k, (cf, ct) in ctl.items():
        ok = (cf.get("verdict") == "OVERTURNED" and
              ct.get("verdict") == "SURVIVES")
        out["controls"][k] = {"claim_false": cf, "claim_true": ct,
                              "admissible": bool(ok)}
        out["admissible"][k] = bool(ok)
        print(f"{k}: claim_false={cf.get('verdict')} "
              f"claim_true={ct.get('verdict')} -> "
              f"{'ADMISSIBLE' if ok else 'INADMISSIBLE'}")

    # --------------------------------------------- REAL RUNS, ADMISSIBLE ONLY
    if out["admissible"].get("A2"):
        out["results"]["A2"] = A.a2(pt, "threshold")
    if out["admissible"].get("A3"):
        docs = [(ex, os.path.join(lib.RAW, fn), ex)
                for ex, fn in lib.PDFS.items()]
        out["results"]["A3"] = A.a3(docs, vocab, True)
    if out["admissible"].get("A6"):
        out["results"]["A6"] = A.a6(False, "real")

    for k, v in out["results"].items():
        print(f"REAL {k}: {v['verdict']}")

    p = os.path.join(lib.RESULTS, "v2_results.json")
    with open(p, "w") as fh:
        json.dump(out, fh, indent=2, ensure_ascii=False, default=str)
    print("wrote", p)


if __name__ == "__main__":
    main()
