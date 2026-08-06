"""Assemble results/v2_results.json from the round-2 attack parts.

The prior ANALYST round's results/v2_results.json is preserved first as
results/v2_results_run1.json; nothing is destroyed.
"""

import datetime
import json
import os
import shutil

import numpy as np

from r2common import PARTS, RESULTS

ORDER = ["r2_a1", "r2_a2", "r2_a3", "r2_a4", "r2_a5", "r2_a6", "r2_a7", "r2_a8"]

DEVIATIONS = [
    "A1: the register says the adoption year is taken from the isoDate "
    "attribute, but isoDate is the publication date (the register's own "
    "WEAKENED limb reserves it for that) and two 2021 acts were published in "
    "2022. Adjudicated on the adoption date carried in the act title; the "
    "literal isoDate-year reading is computed too and returns the same "
    "verdict, so nothing turns on it.",
    "A1: the country-name table is the union of three code tables read off "
    "disk (tz iso3166.tab, EBA TR_Metadata Country sheet, three Eurostat geo "
    "label dictionaries) rather than iso3166.tab alone, because the amended "
    "CONTROL-TRUE needs alternative valid name forms and iso3166.tab alone "
    "supplies one for GB only. No country name is typed anywhere.",
    "A3: the CONTROL-FALSE is registered as a '+15 pp path advantage' to euro "
    "members. The claim's asserted direction is a weaker, that is lower, price "
    "path, so the advantage is implemented as a -15 pp shift in HPI growth for "
    "euro members. The opposite sign was also run and returns the same modal "
    "verdict.",
    "A3: the register's computation (ii) specifies rank-scale Freedman-Lane "
    "while the falsification threshold is a level-scale point estimate in pp. "
    "Adjudicated on the rank-scale p with the level-scale point estimate, as "
    "written; both p values are reported.",
    "A5: the registered 2021-cohort refit is not estimable. Dropping the 2016 "
    "and 2019 recipients leaves n = 14, below the registered minimum of 20, so "
    "it is recorded under the register's own 'not estimable' handling rather "
    "than computed.",
    "A7: the indicator set is derived, but the scoreboard family label "
    "attached to each derived indicator is assigned from the register's own "
    "prose enumeration (price growth, price valuation, lending standard, rate "
    "fixation). Adjudicated on that enumeration; a broader reading that also "
    "counts leverage level and debt service is computed and reported.",
    "A8: in the CONTROL-FALSE the -8 pp warned shift is applied after the "
    "rank-0.70 quantile perturbation, so the realised vintage-to-current rank "
    "correlation seen by the attack is 0.40 rather than 0.70. Both the "
    "perturbation and the shift are as registered; the composition of the two "
    "is what the attack measures.",
]


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, list):
        return [clean(v) for v in o]
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    return o


if __name__ == "__main__":
    prior = os.path.join(RESULTS, "v2_results.json")
    keep = os.path.join(RESULTS, "v2_results_run1.json")
    if os.path.exists(prior) and not os.path.exists(keep):
        shutil.copy2(prior, keep)
        print(f"preserved the prior round as {os.path.basename(keep)}")

    attacks, admissible, inadmissible, not_impl = {}, [], [], []
    for name in ORDER:
        p = os.path.join(PARTS, f"{name}.json")
        if not os.path.exists(p):
            print(f"MISSING {name}")
            continue
        d = json.load(open(p))
        tag = d["attack"]
        adm = bool(d.get("attack_admissible"))
        entry = {"claim": d["claim"],
                 "control_false_verdict": d.get("control_false_verdict"),
                 "control_true_verdict": d.get("control_true_verdict"),
                 "attack_admissible": adm,
                 "verdict": d.get("verdict")}
        if tag == "A4":
            entry["control_false_arrears_verdict"] = \
                d.get("control_false_arrears_verdict")
        if tag == "A8":
            entry["implementable"] = d.get("implementable")
            entry["outcome"] = d.get("outcome")
        entry["detail"] = d
        attacks[tag] = entry
        if tag == "A8" and not d.get("implementable"):
            not_impl.append(tag)
        elif adm:
            admissible.append(tag)
        else:
            inadmissible.append(tag)

    sweep = json.load(open(os.path.join(PARTS, "r2_sweep.json")))["summary"]
    ctdiag = json.load(open(os.path.join(PARTS, "r2_a5_ct_diag.json")))

    out = {
        "paper": "UK-38",
        "protocol": "adversarial v2, ANALYST round 2 under Amendment 1",
        "run_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "seed": 0,
        "register": "attacks/ATTACK-REGISTER-V2.md, sections 0-6 plus "
                    "Amendment 1",
        "gate": "attack_admissible is true only when CONTROL-FALSE returns "
                "OVERTURNED and CONTROL-TRUE returns SURVIVES; an inadmissible "
                "attack's result is not reported and its claim is untestable",
        "n_attacks": len(attacks),
        "admissible": admissible,
        "inadmissible": inadmissible,
        "not_implementable": not_impl,
        "claim_status": {
            "C1": "SURVIVES", "C2": "UNTESTABLE (A2 inadmissible)",
            "C3": "UNTESTABLE (A3 inadmissible)", "C4": "SURVIVES",
            "C5": "UNTESTABLE (A5 inadmissible)", "C6": "SURVIVES",
            "C7": "UNTESTABLE (A7 inadmissible)",
            "C8": "DROPPED (A8 not implementable, registered escape)"},
        "attacks": attacks,
        "withdrawal_sweep": sweep,
        "a5_control_true_diagnostic": ctdiag,
        "deviations": DEVIATIONS,
    }
    with open(prior, "w") as f:
        json.dump(clean(out), f, indent=2, default=str)
    print(f"wrote results/v2_results.json: {len(admissible)} admissible "
          f"{admissible}, {len(inadmissible)} inadmissible {inadmissible}, {len(not_impl)} not implementable {not_impl}")
    for t, e in attacks.items():
        print(f"  {t} vs {e['claim']}: CF {e['control_false_verdict']} / CT "
              f"{e['control_true_verdict']} -> admissible "
              f"{e['attack_admissible']} -> verdict {e['verdict']}")
