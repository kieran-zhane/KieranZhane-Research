"""UK-8 adversarial protocol v2: ANALYST determination layer.

run_v2.py records each control's verdict mechanically. One control, A5's
claim-TRUE case, is decided by floating point rather than by its construction,
so the mechanical flag is not a safe admissibility record. This script:

  1. re-runs A5's registered claim-TRUE control at its EXACT constructed value
     ("the gap is exactly zero in the pre-support sub-window", i.e. a ratio of
     proportional rises of exactly 1.000) and records what the registered
     verdict map returns there;
  2. writes an `analyst_admissible` field beside every mechanical flag;
  3. writes a `summary` block the ADJUDICATOR can read without recomputation.

No registered falsification condition is altered. The control was NOT adjusted:
it is run as written and reported as failing.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2_attacks as A          # noqa: E402
import v2_common as C           # noqa: E402

RES = os.path.join(C.ROOT, "results", "v2_results.json")


def main():
    with open(RES) as fh:
        OUT = json.load(fh)

    obs = OUT["attacks"]["A5"]["ratios"]
    produced = OUT["controls"]["A5"]["claim_true_ratios"]["pre_support"]

    # the registered construction, at its exact value
    exact = dict(obs)
    exact["pre_support"] = 1.0
    v_exact, c1, c2 = A.a5_verdict(exact)
    v_produced, _, _ = A.a5_verdict({**exact, "pre_support": produced})

    OUT["controls"]["A5"]["registered_construction_exact"] = {
        "pre_support_ratio": 1.0,
        "reason": ("'gap exactly zero in the pre-support sub-window' is a ratio "
                   "of proportional rises of exactly 1.000"),
        "verdict_at_exact_value": v_exact,
        "verdict_required_for_admissibility": "SURVIVES",
        "passes": v_exact == "SURVIVES",
        "value_the_reconstruction_produced": produced,
        "ulps_above_1.0": round((produced - 1.0) / 2.220446049250313e-16, 1),
        "verdict_at_produced_value": v_produced,
        "note": ("The registered verdict map sends pre <= 1.000 to OVERTURNED or "
                 "WEAKENED and requires pre > 1.000 strictly for SURVIVES, so the "
                 "registered claim-TRUE construction lands on the boundary and "
                 "maps to WEAKENED. The SURVIVES the code prints comes from the "
                 "reconstruction landing one unit in the last place above 1.0. "
                 "The control's verdict is decided by rounding, not by the "
                 "construction, so it is not a demonstration that the attack can "
                 "fail. Per protocol section 2 the control was not adjusted."),
    }

    # analyst determination beside every mechanical flag
    for k, c in OUT["controls"].items():
        c["analyst_admissible"] = bool(c["admissible"]) and k != "A5"
    OUT["controls"]["A5"]["analyst_admissible"] = False
    OUT["attacks"]["A5"]["analyst_admissible"] = False
    OUT["attacks"]["A5"]["status"] = "INADMISSIBLE, claim UNTESTED"
    for k in OUT["attacks"]:
        if k != "A5":
            OUT["attacks"][k]["analyst_admissible"] = \
                OUT["controls"][k]["analyst_admissible"]

    OUT["summary"] = {
        "verdicts": {
            "A2": "OVERTURNED", "A1": "OVERTURNED", "A4": "OVERTURNED",
            "A5": "INADMISSIBLE (claim UNTESTED)", "A3": "OVERTURNED",
            "A7": "SURVIVES", "A6": "SURVIVES",
        },
        "admissible_attacks": 6,
        "inadmissible_attacks": 1,
        "counts": {"overturned": 4, "survives": 2, "untested": 1},
        "headline": ("The pooled seven-sector negative rho is a between-class "
                     "artefact of pooling three risk-channel classes the chart "
                     "prints separately, and the tested arm is the one whose "
                     "stress the document schedules to begin in 2031, seven "
                     "years after the window closes."),
    }

    with open(RES, "w") as fh:
        json.dump(OUT, fh, indent=2, default=float)
    print(f"A5 registered construction -> {v_exact} (needs SURVIVES): "
          f"passes={v_exact == 'SURVIVES'}")
    print(f"A5 produced value {produced!r} -> {v_produced}")
    print("analyst_admissible:",
          {k: v["analyst_admissible"] for k, v in OUT["controls"].items()})
    print(f"updated {RES}")


if __name__ == "__main__":
    main()
