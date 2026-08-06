"""A2. Rule fidelity: does the shipped recipe rebuild the folds the paper used.

Controls run FIRST, unchanged comparator:
  PC1a shuffle seed 0 -> 1 on a temp rule copy      (claim false, must OVERTURN)
  PC1b train 300000 -> 299999 on a temp rule copy   (claim false, must OVERTURN)
  PC2  pipeline compared against a second run of itself (claim true, must SURVIVE)

Loan identifiers live only in the scratch directory and are deleted at the end.
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v2_common as C  # noqa: E402
import a2_reimplement as R  # noqa: E402

SCR = C.SCRATCH / "a2"
SCR.mkdir(parents=True, exist_ok=True)
RULE = C.WS / "data" / "processed" / "SPLIT_RULE.json"


def comparator(A: dict[str, list[str]], B: dict[str, list[str]]) -> dict:
    """A = doc-derived folds, B = pipeline folds. Registered statistics J and ORD."""
    names = sorted(set(A) | set(B))
    per = {}
    for k in names:
        a, b = A.get(k, []), B.get(k, [])
        sa, sb = set(a), set(b)
        inter = len(sa & sb)
        union = len(sa | sb)
        J = (inter / union) if union else 0.0
        ORD = 1 if list(a) == list(b) else 0
        per[k] = {"J": J, "ORD": ORD, "n_doc": len(a), "n_pipe": len(b)}
    minJ = min(v["J"] for v in per.values()) if per else 0.0
    minORD = min(v["ORD"] for v in per.values()) if per else 0
    if minJ < 1.0:
        verdict = "OVERTURNED"
    elif minORD == 0:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    return {"per_fold": per, "min_J": minJ, "min_ORD": minORD, "verdict": verdict}


def pipeline_folds(mod) -> dict[str, list[str]]:
    out = {"train": mod.train["loan_sequence_number"].tolist(),
           "calib": mod.calib["loan_sequence_number"].tolist(),
           "control": mod.control["loan_sequence_number"].tolist()}
    for r, d in mod.test_sets.items():
        out[r] = d["loan_sequence_number"].tolist()
    return out


def perturbed_rule(path: Path, mutate) -> Path:
    obj = json.loads(RULE.read_text())
    mutate(obj["rule"])
    path.write_text(json.dumps(obj, indent=2))
    return path


def main() -> int:
    res = {}

    print("A2 stage 2: running the pipeline (run 1) ...", flush=True)
    m1 = C.load_pipeline()
    B1 = pipeline_folds(m1)
    del m1

    print("A2 PC2: running the pipeline (run 2) ...", flush=True)
    m2 = C.load_pipeline()
    B2 = pipeline_folds(m2)
    del m2

    pc2 = comparator(B1, B2)
    res["PC2_pipeline_vs_itself"] = {"verdict": pc2["verdict"], "min_J": pc2["min_J"],
                                     "min_ORD": pc2["min_ORD"]}
    print("PC2 (claim true):", pc2["verdict"], pc2["min_J"], pc2["min_ORD"], flush=True)

    print("A2 PC1a: doc rebuild from a seed-perturbed rule copy ...", flush=True)
    p_a = perturbed_rule(SCR / "rule_seed1.json",
                         lambda r: r["calm_partition"].__setitem__("shuffle_seed", 1))
    A_a = R.build_all(rule_path=p_a)
    pc1a = comparator(A_a, B1)
    res["PC1a_shuffle_seed_0_to_1"] = {"verdict": pc1a["verdict"], "min_J": pc1a["min_J"],
                                       "min_ORD": pc1a["min_ORD"]}
    print("PC1a (claim false):", pc1a["verdict"], pc1a["min_J"], flush=True)
    del A_a

    print("A2 PC1b: doc rebuild from a train-size-perturbed rule copy ...", flush=True)
    p_b = perturbed_rule(SCR / "rule_train299999.json",
                         lambda r: r["calm_partition"].__setitem__("train", 299999))
    A_b = R.build_all(rule_path=p_b)
    pc1b = comparator(A_b, B1)
    res["PC1b_train_300000_to_299999"] = {"verdict": pc1b["verdict"], "min_J": pc1b["min_J"],
                                          "min_ORD": pc1b["min_ORD"]}
    print("PC1b (claim false):", pc1b["verdict"], pc1b["min_J"], flush=True)
    del A_b

    admissible = (res["PC2_pipeline_vs_itself"]["verdict"] == "SURVIVES"
                  and res["PC1a_shuffle_seed_0_to_1"]["verdict"] == "OVERTURNED"
                  and res["PC1b_train_300000_to_299999"]["verdict"] == "OVERTURNED")
    res["admissible"] = bool(admissible)

    if admissible:
        print("A2 real run: doc-derived folds vs pipeline folds ...", flush=True)
        A = R.build_all()
        real = comparator(A, B1)
        res["real"] = real
        print("A2 REAL:", real["verdict"], "min_J", real["min_J"],
              "min_ORD", real["min_ORD"], flush=True)
        for k, v in real["per_fold"].items():
            print(f"   fold {k}: J={v['J']:.6f} ORD={v['ORD']} "
                  f"n_doc={v['n_doc']} n_pipe={v['n_pipe']}", flush=True)
    else:
        res["real"] = {"verdict": "NOT RUN, attack inadmissible"}

    (C.SCRATCH / "a2_result.json").write_text(json.dumps(res, indent=2))
    shutil.rmtree(SCR, ignore_errors=True)
    print("scratch identifiers deleted", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
