#!/usr/bin/env python3
"""A7 (C7, inherited): the attrition evidence is inherited and its builder disclaims it.

Registered computation. From gazette_events_linked.parquet take every notice
with an extracted number that did not link. Classify each number as well formed
or malformed against the register's own format rules, with the valid prefix set
and length enumerated from the observed company numbers in the snapshot rather
than asserted. Report the malformed share overall and by event type, and the
linked share among the well-formed remainder by event type.

Falsification: OVERTURNED if the malformed share among extracted-but-unlinked
numbers exceeds 20 per cent overall, or differs by more than 10 percentage
points across the four event types. WEAKENED if the well-formed-only link rate
differential between winding-up and CVL narrows by more than 10 percentage
points relative to 79.51 against 31.52. SURVIVES if the malformed share is
below 5 per cent in every event type and the differential narrows by less than
5 percentage points.

Controls. FALSE: corrupt 30 per cent of one event type's numbers by dropping a
digit, SEED=0; the classifier must flag them and the attack must return
OVERTURNED. TRUE: 20,000 register numbers must return a malformed share below
1 per cent.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import PROC, RESULTS, dump, rng  # noqa: E402

SHARED = Path(__file__).resolve().parents[3] / "_shared-infrastructure" / "data" / "processed"
REPORTED_WU, REPORTED_CVL = 79.5052, 31.5224


def derive_rules(numbers: pd.Series) -> dict:
    n = numbers.dropna().astype(str).str.strip().str.upper()
    lengths = n.str.len().value_counts()
    pref = n.str.extract(r"^([A-Z]{1,2})", expand=False).dropna()
    prefixes = sorted(pref.value_counts()[lambda s: s >= 10].index)
    return {"lengths": {int(k): int(v) for k, v in lengths.items()},
            "modal_length": int(lengths.idxmax()),
            "prefixes": prefixes,
            "prefix_counts": {p: int(pref.value_counts()[p]) for p in prefixes}}


def make_classifier(rules: dict):
    L = rules["modal_length"]
    pset = set(rules["prefixes"])
    digits = re.compile(r"^\d+$")
    def well_formed(x: object) -> bool:
        if not isinstance(x, str):
            return False
        s = x.strip().upper()
        if len(s) != L:
            return False
        if digits.match(s):
            return True
        m = re.match(r"^([A-Z]{1,2})(\d+)$", s)
        return bool(m and m.group(1) in pset and len(m.group(1)) + len(m.group(2)) == L)
    return well_formed


def summarise(gz: pd.DataFrame, wf) -> dict:
    ex = gz[gz["company_number"].notna()].copy()
    ex["well_formed"] = [wf(x) for x in ex["company_number"]]
    unlinked = ex[~ex["matched_register"]]
    out = {"extracted": int(len(ex)), "unlinked": int(len(unlinked)),
           "malformed_share_overall": round(
               float((~unlinked["well_formed"]).mean() * 100), 4),
           "by_event_type": {}}
    for et, sub in ex.groupby("event_type"):
        un = sub[~sub["matched_register"]]
        wfo = sub[sub["well_formed"]]
        out["by_event_type"][str(et)] = {
            "extracted": int(len(sub)),
            "unlinked": int(len(un)),
            "malformed_share_of_unlinked_pct": round(
                float((~un["well_formed"]).mean() * 100), 4) if len(un) else None,
            "link_rate_given_number_pct": round(
                float(sub["matched_register"].mean() * 100), 4),
            "link_rate_well_formed_only_pct": round(
                float(wfo["matched_register"].mean() * 100), 4) if len(wfo) else None,
            "well_formed_n": int(len(wfo)),
        }
    v = [r["malformed_share_of_unlinked_pct"] for r in out["by_event_type"].values()
         if r["malformed_share_of_unlinked_pct"] is not None]
    out["malformed_spread_pp"] = round(float(max(v) - min(v)), 4) if v else None
    wu = out["by_event_type"].get("winding_up_order", {})
    cvl = out["by_event_type"].get("cvl_liquidator_appointment", {})
    if wu and cvl:
        out["differential_reported_pp"] = round(REPORTED_WU - REPORTED_CVL, 4)
        out["differential_well_formed_pp"] = round(
            wu["link_rate_well_formed_only_pct"] - cvl["link_rate_well_formed_only_pct"], 4)
        out["narrowing_pp"] = round(out["differential_reported_pp"]
                                    - out["differential_well_formed_pp"], 4)
    return out


def verdict(s: dict) -> str:
    if s["malformed_share_overall"] > 20 or (s["malformed_spread_pp"] or 0) > 10:
        return "OVERTURNED"
    worst = max(r["malformed_share_of_unlinked_pct"] or 0
                for r in s["by_event_type"].values())
    if s.get("narrowing_pp", 0) > 10:
        return "WEAKENED"
    if worst < 5 and abs(s.get("narrowing_pp", 0)) < 5:
        return "SURVIVES"
    return "WEAKENED"


def main() -> None:
    ch = pd.read_parquet(PROC / "ch_addresses.parquet", columns=["company_number"])
    rules = derive_rules(ch["company_number"])
    wf = make_classifier(rules)
    gz = pd.read_parquet(SHARED / "gazette_events_linked.parquet",
                         columns=["event_type", "company_number", "matched_register"])
    gz["company_number"] = gz["company_number"].astype("string").str.strip().str.upper()
    out = {"attack": "A7", "claim": "C7", "derived_rules": rules}

    # ---------------------------------------------------------- CONTROL TRUE
    samp = ch["company_number"].dropna().sample(20000, random_state=0)
    mal = float(np.mean([not wf(x) for x in samp]) * 100)
    out["control_true"] = {"n": 20000, "malformed_pct": round(mal, 4),
                           "required": "< 1 per cent",
                           "passes": bool(mal < 1.0)}
    print(f"CONTROL TRUE malformed={mal:.4f}% pass={out['control_true']['passes']}",
          flush=True)

    # ---------------------------------------------------------- CONTROL FALSE
    gzc = gz.copy()
    r = rng(80)
    idx = gzc.index[(gzc["event_type"] == "winding_up_order")
                    & gzc["company_number"].notna()].to_numpy()
    pick = r.choice(idx, size=int(0.30 * len(idx)), replace=False)
    gzc.loc[pick, "company_number"] = gzc.loc[pick, "company_number"].str[:-1]
    gzc.loc[pick, "matched_register"] = False
    cf = summarise(gzc, wf)
    flagged = float(np.mean([not wf(x) for x in gzc.loc[pick, "company_number"]]) * 100)
    out["control_false"] = {"corrupted": int(len(pick)),
                            "corrupted_flagged_pct": round(flagged, 4),
                            "summary": cf, "verdict": verdict(cf),
                            "required": "corrupted numbers flagged and OVERTURNED",
                            "passes": bool(flagged > 99 and verdict(cf) == "OVERTURNED")}
    print(f"CONTROL FALSE flagged={flagged:.2f}% verdict={verdict(cf)} "
          f"pass={out['control_false']['passes']}", flush=True)

    out["admissible"] = bool(out["control_true"]["passes"]
                             and out["control_false"]["passes"])
    if out["admissible"]:
        s = summarise(gz, wf)
        s["verdict"] = verdict(s)
        out["real"] = s
        print("REAL:", {k: v for k, v in s.items() if k != "by_event_type"}, flush=True)
        for k, v in s["by_event_type"].items():
            print(" ", k, v, flush=True)
    else:
        out["real"] = {"skipped": "attack inadmissible; claim C7 UNTESTED by A7"}
    dump(out, RESULTS / "v2_a7.json")


if __name__ == "__main__":
    main()
