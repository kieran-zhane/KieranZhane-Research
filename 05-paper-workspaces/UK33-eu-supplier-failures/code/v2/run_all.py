"""UK-33 v2 runner. MANDATORY ORDER: for every registered attack, both positive
controls are built and run on the unchanged attack code BEFORE the real data is
touched. An attack whose claim-false control does not return OVERTURNED, or
whose claim-true control does not return SURVIVES, is INADMISSIBLE and its real
result is not reported.
"""
from __future__ import annotations

import datetime as _dt
import traceback

import numpy as np

import common as C
import a1_census as A1
import a2_denominator as A2
import a3_gridmax as A3
import a4_exposure_lag as A4
import a5_es_ordinal as A5
import a6_date_semantics as A6

ATTACKS = [("A1", "K1", A1), ("A2", "K2", A2), ("A3", "K3", A3),
           ("A4", "K4", A4), ("A5", "K5", A5), ("A6", "K6", A6)]

SUMMARY_KEYS = {
    "A1": ["pooled_recall", "press_share", "named_share_DE"],
    "A2": ["s_P", "margin", "tau_RP", "tau_RE"],
    "A3": ["max_tau", "p_at_max_tau", "sign_constancy", "n_admissible"],
    "A4": ["tau_EL", "p_floor_true", "tau_within", "n_withinpairs"],
    "A5": ["leg_a_es_strictly_lowest", "leg_b_q", "leg_c_all_cells_es_lowest"],
    "A6": ["n_sensitive", "min_tau_rank", "S_j"],
}


def main() -> None:
    base = C.load_bundle()
    out = {"paper": "UK-33", "protocol": "adversarial v2", "seed": C.SEED,
           "run_date": _dt.date.today().isoformat(),
           "crisis_window": [str(C.W0.date()), str(C.W1.date())],
           "regimes": C.REGIMES, "attacks": {}}

    for name, claim, mod in ATTACKS:
        rec = {"attack": name, "claim": claim}
        print(f"\n{'=' * 72}\n{name} -> {claim}\n{'=' * 72}")

        # ---- controls first, always, on the unchanged attack code ----------
        for label, builder, required in (
                ("claim_false", mod.control_claim_false, "OVERTURNED"),
                ("claim_true", mod.control_claim_true, "SURVIVES")):
            try:
                b = builder(base)
                r = mod.run_attack(b)
                got = r["verdict"]
                rec[f"control_{label}"] = {
                    "required": required, "returned": got,
                    "passes": got == required,
                    "evidence": {k: r.get(k) for k in SUMMARY_KEYS[name]}}
            except Exception as exc:            # noqa: BLE001
                rec[f"control_{label}"] = {
                    "required": required, "returned": f"ERROR: {exc}",
                    "passes": False, "traceback": traceback.format_exc()[-800:]}
            print(f"  control {label:11s} required {required:11s} "
                  f"returned {rec[f'control_{label}']['returned']}")

        # A3's claim-true construction is underdetermined by the register:
        # record both readings so the failure is attributable to the rule, not
        # to a choice of vector.
        if name == "A3":
            alt = {}
            for tag in A3.CLAIM_TRUE_READINGS:
                v = A3.claim_true_vector(base, tag)
                r = A3.run_attack(A3._synth(base, v,
                                            {j: 1000 for j in C.REGIMES}))
                alt[tag] = {"rank_vector": v, "verdict": r["verdict"],
                            "max_tau": r["max_tau"],
                            "p_at_max_tau": r["p_at_max_tau"],
                            "sign_constancy": r["sign_constancy"]}
            rec["control_claim_true"]["all_readings"] = alt
            rec["control_claim_true"]["reading_used"] = "k3_true_both_conjuncts"
            rec["control_claim_true"]["reading_note"] = (
                "DEVIATION. The register's claim-true construction is "
                "underdetermined and, as literally written, does not build a "
                "world in which K3 is true. K3 is a conjunction: (i) the "
                "association is not specification robust in either direction, "
                "and (ii) no admissible specification reaches tau 0.600. The "
                "register fixes only the magnitude side, tau against exposure "
                "= +0.067 and grid max tau = 0.067, and names no vector. Every "
                "vector meeting those two properties alone leaves the sign "
                "constant across cells, which makes conjunct (i) FALSE, so "
                "those readings are not claim-true worlds and their WEAKENED "
                "return is correct behaviour by the attack rather than a "
                "failure of it. The closest faithful version adds the one "
                "property the register omits: the rank association changes "
                "sign between the two exposure operationalisations the grid "
                "varies. That is a property of the constructed world, fixed "
                "before the verdict is seen. All four readings are reported.")

        # A2's claim-true control carries its own registered assertion.
        if name == "A2":
            r = A2.run_attack(A2.control_claim_true(base))
            rec["control_claim_true"]["registered_assertion_abs_tau_RE_le_0.60"] = {
                "tau_RE": r["tau_RE"], "holds": abs(r["tau_RE"]) <= 0.60}

        admissible = (rec["control_claim_false"]["passes"]
                      and rec["control_claim_true"]["passes"])
        rec["admissible"] = admissible

        if not admissible:
            rec["result"] = None
            rec["status"] = "INADMISSIBLE"
            print(f"  -> INADMISSIBLE, real data NOT run for {name}")
        else:
            r = mod.run_attack(base)
            rec["result"] = r
            rec["status"] = r["verdict"]
            print(f"  -> ADMISSIBLE. real-data verdict: {r['verdict']}")
            for k in SUMMARY_KEYS[name]:
                print(f"     {k} = {r.get(k)}")

        out["attacks"][name] = rec

    # ------------------------------------------------------- printed rules --
    reg = base["registry"]
    out["printed_rules"] = {
        "event_definition_map": C.event_definition_map(reg),
        "confidence_total_order": C.confidence_order(reg),
        "narrow_rule": ("NARROW = event types terminating the supplier's "
                        "authorisation or supply relationship, so customers "
                        "must be reassigned. BROAD = every distinct "
                        "event_type. Excluded from NARROW: types whose token "
                        "set lies inside {insolvency, special, "
                        "administration}, under which the authorisation "
                        "continues."),
        "date_bases": {"as_recorded": "dated rows inside the window",
                       "undated_in": ("as_recorded plus rows with no "
                                      "event_date whose date_semantics states "
                                      "the crisis window")},
    }
    n_adm = sum(1 for v in out["attacks"].values() if v["admissible"])
    out["tally"] = {
        "admissible": n_adm, "inadmissible": 6 - n_adm,
        "verdicts": {k: v["status"] for k, v in out["attacks"].items()}}

    C.dump(C.RESULTS / "v2_results.json", out)
    print("\n" + "=" * 72)
    print("TALLY", out["tally"])
    print("written:", C.RESULTS / "v2_results.json")


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
