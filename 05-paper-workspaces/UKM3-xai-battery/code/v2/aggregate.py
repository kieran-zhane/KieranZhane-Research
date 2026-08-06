"""aggregate.py -- collect attacks/out/*.json into results/v2_results.json."""
import json

import common as C

CLAIM = {"a1": "C1", "a2": "C2", "a3": "C1", "a4": "C3",
         "a5": "C6", "a6": "C4", "a7": "C5", "a8": "C7"}
TITLE = {
    "a1": "Calm placebo boundary (is the crisis doing the work?)",
    "a2": "Matched-threshold verdict per model against the paper's 2-sigma bar",
    "a3": "Sigma denominator stability across a derived B grid",
    "a4": "Rank-one adverse-action reason change rate",
    "a5": "Matched-threshold direction and declined-set check",
    "a6": "Top-driver flip under permutation noise",
    "a7": "Cross-model ordering on a common applicant set",
    "a8": "Verbatim regulatory quotation at the cited anchor",
}


def main():
    out = {"paper": "UK-M3 (UKM3-xai-battery)", "protocol": "adversarial v2",
           "register": "attacks/ATTACK-REGISTER-V2.md",
           "reproduction": json.loads((C.CACHE / "reproduce.json").read_text()),
           "attacks": {}}
    for a in sorted(CLAIM):
        p = C.ATT / "out" / f"{a}.json"
        if not p.exists():
            out["attacks"][a] = {"status": "NOT RUN"}
            continue
        d = json.loads(p.read_text())
        if "verdict" not in d:
            d["verdict"] = ("INADMISSIBLE" if d.get("admissible") is False
                            else "NOT RUN")
        out["attacks"][a] = {
            "title": TITLE[a], "target_claim": CLAIM[a],
            "control1_claim_false_pass": d.get("control1_pass"),
            "control2_claim_true_pass": d.get("control2_pass"),
            "admissible": d.get("admissible"),
            "verdict": d.get("verdict"),
            "detail": d}
    adm = [a for a in out["attacks"]
           if out["attacks"][a].get("admissible") is True]
    inadm = [a for a in out["attacks"]
             if out["attacks"][a].get("admissible") is False]
    out["summary"] = {
        "n_admissible": len(adm), "admissible": adm,
        "n_inadmissible": len(inadm), "inadmissible": inadm,
        "verdicts": {a: out["attacks"][a].get("verdict") for a in sorted(CLAIM)}}
    out["diagnostics"] = {}
    for d in ("a2_ctrl_diag", "a6_ctrl_diag", "withdrawal_sweep"):
        p = C.ATT / "out" / f"{d}.json"
        if p.exists():
            out["diagnostics"][d] = json.loads(p.read_text())
    (C.OUT / "v2_results.json").write_text(json.dumps(out, indent=2, default=float))
    print(json.dumps(out["summary"], indent=2))


if __name__ == "__main__":
    main()
