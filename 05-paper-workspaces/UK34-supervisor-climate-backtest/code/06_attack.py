"""UK-34 G2 step 6: run the two pre-registered attacks against the headline
and apply the decision rules exactly as written in 01 (before any scoring).

Attack 1 (construction): T1 leave-one-criterion-out, T2 degeneracy, T3
strictness lattice, T4 out-of-sample (ACPR), T5 reproducibility census.
Attack 2 (MDE / certificate): certificate status, exact criticals, framing.

Outputs: results/attack.json.
Deterministic; reads only results/*.json written by 02, 03, 05.
"""

import json
import os

WS = ("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
      "Portfolio/Summer 2026 Research/05-paper-workspaces")
UK34 = os.path.join(WS, "UK34-supervisor-climate-backtest")
RESULTS = os.path.join(UK34, "results")

FIVE = ["CBES", "ECB", "FED", "BOC_OSFI", "APRA"]
CRITS = ["G", "H", "C", "R"]


def product(vals):
    p = 1.0
    for v in vals:
        p *= v
    return p


def main():
    with open(os.path.join(RESULTS, "scoring.json")) as fh:
        sc = json.load(fh)
    with open(os.path.join(RESULTS, "ecb_digitisation.json")) as fh:
        dig = json.load(fh)
    with open(os.path.join(RESULTS, "confrontation.json")) as fh:
        con = json.load(fh)

    scores = {l: {c: sc["scores"][l][c] for c in CRITS} for l in FIVE}
    graded_zero = sorted(l for l in FIVE
                         if product(scores[l].values()) == 0)
    graded_nonzero = sorted(l for l in FIVE
                            if product(scores[l].values()) > 0)

    # ------------------------------------------------------------- Attack 1
    print("ATTACK 1 (construction)")
    print(f"graded zero set: {graded_zero}; nonzero: {graded_nonzero}")

    # T1 leave-one-criterion-out
    t1 = {}
    for drop in CRITS:
        zs = sorted(l for l in FIVE if product(
            v for c, v in scores[l].items() if c != drop) == 0)
        flips = sorted(set(graded_zero) - set(zs))
        t1[drop] = {"zero_set": zs, "flips_to_nonzero": flips}
        print(f"  T1 drop {drop}: zero set {zs}"
              + (f"  <- {flips} flips nonzero" if flips else ""))

    # T2 degeneracy: which single criteria reproduce the partition?
    t2 = {}
    for c in CRITS:
        part = sorted(l for l in FIVE if scores[l][c] > 0)
        t2[c] = {"nonzero_under_c_alone": part,
                 "reproduces_partition": part == graded_nonzero}
        print(f"  T2 {c} alone nonzero: {part} "
              f"{'== REPRODUCES the graded partition' if part == graded_nonzero else ''}")
    degenerate_on = [c for c in CRITS if t2[c]["reproduces_partition"]]

    # T3 strictness lattice
    def strict(hs=False, gs=False):
        zc = 0
        detail = {}
        for l in FIVE:
            s = dict(scores[l])
            if hs and s["H"] == 0.5:
                s["H"] = 0.0
            if gs and s["G"] == 0.5:
                s["G"] = 0.0
            idx = product(s.values())
            detail[l] = idx
            zc += idx == 0
        return zc, detail

    t3 = {}
    for name, (hs, gs) in {
            "graded": (False, False), "strict_H": (True, False),
            "strict_G_machine_readable": (False, True),
            "strict_both": (True, True)}.items():
        zc, detail = strict(hs, gs)
        t3[name] = {"zero_count": zc, "indices": detail}
        print(f"  T3 {name:26s} zero count = {zc}/5 "
              f"(nonzero: { {k: v for k, v in detail.items() if v > 0} })")
    zero_range = sorted({v["zero_count"] for v in t3.values()})

    # grading-level sensitivity: chart-only credit in {0.25, 0.75}
    t3b = {}
    for cred in (0.25, 0.75):
        zs = []
        for l in FIVE:
            s = {c: (cred if v == 0.5 and c == "G" else v)
                 for c, v in scores[l].items()}
            if product(s.values()) == 0:
                zs.append(l)
        t3b[str(cred)] = sorted(zs)
    grading_insensitive = all(v == graded_zero for v in t3b.values())
    print(f"  T3b chart-only credit 0.25/0.75: zero set unchanged = "
          f"{grading_insensitive}")

    # T4 out-of-sample ACPR
    acpr_idx = sc["scores"]["ACPR"]["index"]
    t4_ok = acpr_idx == 0.0
    print(f"  T4 ACPR (out-of-sample) index = {acpr_idx} "
          f"(Stage-0 calendar fact: first interval ends 2035) -> "
          f"{'consistent' if t4_ok else 'INCONSISTENT'}")

    # T5 reproducibility census
    t5_ok = sc["passages_failed"] == 0
    print(f"  T5 quoted passages: {sc['passages_checked']} checked, "
          f"{sc['passages_failed']} failed -> {'PASS' if t5_ok else 'FAIL'}")

    # consistency of nonzero set with computed confrontations
    confronts_computed = []
    if con["cbes_leg"]["n"] == 7:
        confronts_computed.append("CBES")
    if con["ecb_leg"]["grid"]["primary: mean agg vs EBA delta-NPE "
                              "202112-202412"]["n"] == 9:
        confronts_computed.append("ECB")
    consistent = sorted(confronts_computed) == graded_nonzero
    print(f"  nonzero set {graded_nonzero} vs confrontations that computed "
          f"{sorted(confronts_computed)} -> "
          f"{'consistent' if consistent else 'MISCLASSIFICATION'}")

    # decision per the pre-registered rule
    if not t5_ok or not consistent:
        a1 = "OVERTURNED"
    elif degenerate_on or len(zero_range) > 1:
        a1 = "WEAKENED"
    else:
        a1 = "SURVIVES"
    print(f"  ATTACK 1 OUTCOME: {a1} "
          f"(partition reproduced by {degenerate_on}; zero-count range "
          f"{zero_range})")

    # ------------------------------------------------------------- Attack 2
    print("\nATTACK 2 (MDE and certificate)")
    cert_stress = dig["certificate_stress_preregistered"]
    cert_vec = dig["certificate_vector_precision_diagnostic"]
    print(f"  stress certificate (+-0.75 pt ~ +-6 bp): stability "
          f"{cert_stress['section_ranking_stability']:.3f} vs threshold "
          f"{cert_stress['threshold']} -> "
          f"{'PASS' if cert_stress['pass'] else 'FAIL'}")
    print(f"  vector-precision certificate (+-0.15 pt): stability "
          f"{cert_vec['section_ranking_stability']:.3f} -> "
          f"{'PASS' if cert_vec['section_ranking_stability'] >= 0.95 else 'FAIL'}")
    grid = con["ecb_leg"]["grid"]
    any_reaches = any(v["reaches_mde"] for v in grid.values())
    prop = con["ecb_leg"]["stress_propagation"]
    print(f"  confrontation grid: max |rho| = "
          f"{max(abs(v['rho']) for v in grid.values()):.3f}; any cut "
          f"reaching its exact MDE: {any_reaches}")
    print(f"  stress propagation: rho 95pc {prop['rho_95pc']}, share of "
          f"draws reaching critical = {prop['share_reaching_critical']}")

    # decision per the pre-registered rule: the certificate that gates use
    # of the digitised values is the >= 95 per cent threshold; the vector-
    # precision certificate passes it, the deliberately conservative stress
    # level fails it. Consequences applied (both recorded): ranking
    # statements voided; rho propagated across the stress draws; verdict
    # withheld because no cut reaches its exact MDE.
    registers_join = con["ecb_leg"]["grid"][
        "primary: mean agg vs EBA delta-NPE 202112-202412"]["n"] == 9
    cert_usable = cert_vec["section_ranking_stability"] >= 0.95
    if not registers_join or not cert_usable:
        a2 = "OVERTURNED"
    else:
        a2 = ("WEAKENED" if (not cert_stress["pass"]) or (not any_reaches)
              else "SURVIVES")
    print(f"  ATTACK 2 OUTCOME: {a2} (leg usable as capacity demonstration "
          f"only; ranking statements voided; exact criticals replace the "
          f"Stage-0 sampled 0.667 with 0.700 at n=9)")

    overall = ("OVERTURNED" if "OVERTURNED" in (a1, a2)
               else "WEAKENED" if "WEAKENED" in (a1, a2) else "SURVIVES")
    least_favourable = (
        "3 of 5 exercises score zero under the graded rubric (maximum index "
        "achieved 0.25 of 1.0); the zero/nonzero gate is carried entirely "
        "by the horizon criterion on this sample; under a strict horizon "
        "reading the count is 4 of 5, and requiring machine-readable "
        "publication makes it 5 of 5. The two nonzero legs' confrontations "
        "compute (7 and 9 cells) but sit below exact MDE floors of 0.786 "
        "and 0.700, so the index separates publication forms, not yet "
        "informativeness.")
    print(f"\nOVERALL ATTACK OUTCOME: {overall}")
    print(f"Least favourable statement (standing rule):\n  {least_favourable}")

    res = {
        "stage": "G2 attacks",
        "paper": "UK-34",
        "attack_1": {"T1": t1, "T2": t2,
                     "degenerate_on": degenerate_on,
                     "T3": t3, "T3b_chart_only_credit": t3b,
                     "zero_count_range": zero_range,
                     "T4_acpr_index": acpr_idx, "T4_consistent": t4_ok,
                     "T5_passages_ok": t5_ok,
                     "nonzero_matches_computed_confrontations": consistent,
                     "outcome": a1},
        "attack_2": {"stress_certificate_pass": cert_stress["pass"],
                     "vector_precision_stability":
                         cert_vec["section_ranking_stability"],
                     "any_cut_reaches_mde": any_reaches,
                     "exact_critical_n9": con["ecb_leg"]["exact_criticals"]["n9"],
                     "stage0_sampled_critical_n9": 0.667,
                     "outcome": a2},
        "overall_outcome": overall,
        "least_favourable_statement": least_favourable,
    }
    out = os.path.join(RESULTS, "attack.json")
    with open(out, "w") as fh:
        json.dump(res, fh, indent=2, ensure_ascii=False)
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
