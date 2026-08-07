#!/usr/bin/env python3
"""Consolidate the nine per-attack artefacts into results/v2_results.json.

Reads only what the attack scripts wrote. Every verdict below is the registered
falsification condition applied mechanically to a computed number; no attack is
re-run and no threshold is re-read. An attack whose two controls did not both
return as registered is recorded UNTESTED, which is not the same as true.
"""
from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import RESULTS  # noqa: E402

COND = {
    "A1": "OVERTURNED if joint clustered Wald p > 0.05; WEAKENED if p < 0.05 but the "
          "band A x S or band F x S interval covers 1.0; SURVIVES if p < 0.01 and both "
          "exclude 1.0",
    "A2": "OVERTURNED if M1 monotone probability < 0.50 or fewer than 2 of 5 adjacent "
          "contrasts significant; WEAKENED if 0.50 to 0.80; SURVIVES if >= 0.80 and >= 3 "
          "adjacent significant",
    "A3": "OVERTURNED if leave-self-out band A stays above 1.50 at every k, or if at the k "
          "removing the fewest firms the movement lies inside the central 90 per cent of "
          "the placebo; WEAKENED if band A falls below 1.50 but stays above 1.00 at every "
          "k; SURVIVES if at some k band A < 1.00 and outside the placebo interval",
    "A4": "OVERTURNED if no top-30 token by lift denotes insolvency practice; WEAKENED if "
          "1 to 4 do; SURVIVES if at least 5 do and at least half the flagged addresses "
          "host one",
    "A5": "OVERTURNED if band F's clustered interval covers 1.0 in any of (a),(b),(c); "
          "WEAKENED if band F < 1.380 in any of them or the band-by-decade joint p < 0.01; "
          "SURVIVES if band F > 1.380 with p < 0.05 in all three",
    "A6": "OVERTURNED if band F clustered p > 0.05 at any ladder level with >= 50 clusters "
          "or the refiltered band F < 1.380; WEAKENED if p > 0.01 at any such level, or "
          "the refilter loses > 20 per cent of firms and band F leaves 1.380 to 2.999; "
          "SURVIVES otherwise",
    "A7": "OVERTURNED if the malformed share among extracted-but-unlinked numbers exceeds "
          "20 per cent overall or differs by more than 10 points across event types; "
          "WEAKENED if the well-formed-only differential narrows by more than 10 points; "
          "SURVIVES if malformed < 5 per cent everywhere and narrowing < 5 points",
    "A8": "OVERTURNED if the minimum detectable band F x intensity odds ratio exceeds 2.00; "
          "WEAKENED between 1.50 and 2.00; SURVIVES below 1.50",
    "A9": "OVERTURNED if at any integer N <= 5 band A's clustered p > 0.05 or band F < 1.380; "
          "WEAKENED if band A first loses significance at N = 6 or 7; SURVIVES if band A "
          "holds p < 0.05 for every N <= 5 and the first loss is at N >= 8",
}
CLAIM = {"A1": "C1", "A2": "C2", "A3": "C3", "A4": "C3 (the label)", "A5": "C5",
         "A6": "C4, C5", "A7": "C7", "A8": "C8", "A9": "C6"}


def load(a: str) -> dict | None:
    p = RESULTS / f"v2_{a.lower()}.json"
    return json.load(open(p)) if p.exists() else None


def a2_verdict(m1: dict) -> str:
    pr, ns = m1["monotone_prob"], m1["adjacent"]["n_significant"]
    if pr < 0.50 or ns < 2:
        return "OVERTURNED"
    if pr < 0.80:
        return "WEAKENED"
    return "SURVIVES" if ns >= 3 else "WEAKENED"


def a4_verdict(d: dict) -> str:
    n = d["n_insolvency_tokens"]
    if n == 0:
        return "OVERTURNED"
    if n < 5:
        return "WEAKENED"
    return ("SURVIVES" if d["share_flagged_addresses_hosting_insolvency_token"] >= 0.5
            else "WEAKENED")


def main() -> None:
    out = {
        "paper": "UK-1a registered-office artefact",
        "protocol": "ADVERSARIAL-PROTOCOL-V2.md, blind register attacks/ATTACK-REGISTER-V2.md",
        "role": "ANALYST",
        "run_date": str(date.today()),
        "environment": {"python": "_shared-credit-data/.venv/bin/python", "seed": 0,
                        "estimator": "code/03_analysis.py::fit_logit and its rebuilt design"},
        "rule": ("an attack whose two positive controls did not both return as registered "
                 "is INADMISSIBLE and its claim is UNTESTED, not true"),
        "attacks": {},
    }
    for a in ["A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9"]:
        d = load(a)
        rec = {"claim": CLAIM[a], "registered_condition": COND[a]}
        if d is None:
            rec.update({"status": "NOT RUN", "verdict": "UNTESTED"})
            out["attacks"][a] = rec
            continue
        cf, ct = d.get("control_false", {}), d.get("control_true", {})
        rec["control_false_passes"] = bool(cf.get("passes"))
        rec["control_true_passes"] = bool(ct.get("passes"))
        rec["admissible"] = bool(d.get("admissible"))
        real = d.get("real", {})
        if a == "A1":
            rec["statistic"] = {
                "joint_clustered_wald_p": real.get("joint_wald_p"),
                "band_A_x_S": real.get("interactions", {}).get("band_A_x_S"),
                "band_F_x_S": real.get("interactions", {}).get("band_F_x_S"),
                "n": real.get("n"), "events": real.get("events"),
                "clusters": real.get("n_clusters")}
            rec["verdict"] = real.get("verdict")
        elif a == "A2":
            m1 = real.get("M1", {})
            rec["statistic"] = {
                "M1_monotone_prob": m1.get("monotone_prob"),
                "M1_adjacent_significant": m1.get("adjacent", {}).get("n_significant"),
                "M1s_monotone_prob": real.get("M1s", {}).get("monotone_prob"),
                "M1x_monotone_prob": real.get("M1x", {}).get("monotone_prob"),
                "M1x_adjacent_significant": real.get("M1x", {})
                .get("adjacent", {}).get("n_significant")}
            rec["verdict"] = a2_verdict(m1) if m1 else "UNTESTED"
        elif a == "A3":
            rv = d.get("real_verdict", {})
            rec["statistic"] = {
                "k_grid": d.get("k_grid", {}).get("grid"),
                "min_band_A_over_sweep": rv.get("min_band_A_over_sweep"),
                "k_at_min": rv.get("k_at_min"),
                "k_fewest_removed": rv.get("k_fewest_removed"),
                "placebo": {k: {kk: v[kk] for kk in
                                ("k", "p05", "p95", "observed_band_A", "inside_central_90")}
                            for k, v in (d.get("placebo") or {}).items()},
                "baseline_band_A": d.get("baseline", {}).get("band_A_or")}
            rec["verdict"] = rv.get("verdict", "UNTESTED")
        elif a == "A4":
            rec["statistic"] = {
                "flagged_addresses": d.get("flagged_addresses"),
                "insolvency_tokens_in_top30": d.get("insolvency_tokens_in_top30"),
                "share_flagged_hosting_insolvency_token":
                    d.get("share_flagged_addresses_hosting_insolvency_token"),
                "control_true_top30_head": [t["token"] for t in
                                            (ct.get("top30") or [])[:8]]}
            rec["verdict"] = "UNTESTED" if not rec["admissible"] else a4_verdict(d)
        elif a == "A5":
            rec["statistic"] = {
                "a_year_FE_band_F": real.get("a_lodgement_year_FE", {}).get("F"),
                "b_2019on_band_F": real.get("b_2019_onward", {}).get("F"),
                "c_txn_FE_band_F": real.get("c_transaction_type_FE", {}).get("F"),
                "band_x_decade_p": real.get("band_x_decade", {}).get("p")}
            rec["verdict"] = real.get("verdict")
        elif a == "A6":
            lv = real.get("ladder", {}).get("levels", {})
            rec["statistic"] = {
                "band_F_p_by_level": {k: v.get("F", {}).get("p") for k, v in lv.items()},
                "band_F_or_by_level": {k: v.get("F", {}).get("or") for k, v in lv.items()},
                "clusters_by_level": {k: v.get("n_clusters") for k, v in lv.items()},
                "refiltered_band_F": real.get("refiltered_band_F"),
                "refiltered_n": real.get("refilter", {}).get("fit", {}).get("n"),
                "firms_lost_pct": real.get("refilter", {}).get("firms_lost_pct"),
                "control_false_building_level": d.get("building_level_selection", {})
                .get("chosen")}
            rec["verdict"] = real.get("verdict")
        elif a == "A7":
            rec["statistic"] = {
                "malformed_share_overall_pct": real.get("malformed_share_overall"),
                "malformed_spread_pp": real.get("malformed_spread_pp"),
                "differential_reported_pp": real.get("differential_reported_pp"),
                "differential_well_formed_pp": real.get("differential_well_formed_pp"),
                "narrowing_pp": real.get("narrowing_pp")}
            rec["verdict"] = real.get("verdict")
        elif a == "A8":
            rec["statistic"] = {"mde": d.get("mde"),
                                "control_false_mde": cf.get("mde_or"),
                                "control_false_band_F_events": cf.get("band_F_events")}
            rec["verdict"] = "UNTESTED" if not rec["admissible"] else d.get("verdict")
        elif a == "A9":
            rows = real.get("rows", [])
            rec["statistic"] = {
                "grid_points": len(rows),
                "N_le5_band_A_p": {r["N"]: r.get("band_A_p_clustered")
                                   for r in rows if r["N"] <= 5},
                "N_le5_band_F_or": {r["N"]: r.get("band_F_or")
                                    for r in rows if r["N"] <= 5},
                "first_N_losing_band_A_significance":
                    real.get("first_N_losing_band_A_significance"),
                "least_favourable_N_in_claimed_region":
                    real.get("least_favourable_N_in_claimed_region"),
                "least_favourable_band_A_p": real.get("least_favourable_band_A_p"),
                "band_F_min_in_claimed_region": real.get("band_F_min_in_claimed_region"),
                "N_with_max_band_F": real.get("N_with_max_band_F")}
            rec["verdict"] = real.get("verdict", "UNTESTED")
        if not rec["admissible"]:
            rec["verdict"] = "UNTESTED (attack inadmissible)"
        out["attacks"][a] = rec

    v = {a: r["verdict"] for a, r in out["attacks"].items()}
    out["summary"] = {
        "admissible": sorted(a for a, r in out["attacks"].items() if r.get("admissible")),
        "inadmissible": sorted(a for a, r in out["attacks"].items()
                               if not r.get("admissible")),
        "verdicts": v,
        "counts": {k: sum(1 for x in v.values() if x.startswith(k))
                   for k in ("SURVIVES", "WEAKENED", "OVERTURNED", "UNTESTED")},
    }
    with open(RESULTS / "v2_results.json", "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print(json.dumps(out["summary"], indent=1))


if __name__ == "__main__":
    main()
