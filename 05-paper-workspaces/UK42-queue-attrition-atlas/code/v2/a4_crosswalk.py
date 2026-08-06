"""A4 on C4: crosswalk fidelity against the registers as delivered.

Registered computation, ATTACK-REGISTER-V2.md Part 2 A4. Every string column of
every register is enumerated with counts, a fixed lexicon is applied
case-insensitively, and g is the share of GB project-snapshot rows matching in
any string column. The Irish status set must have exactly 5 members and the US
q_status set exactly the 4 documented values after the unknown residual is
dropped.

OVERTURNED if g > 0.005, or the Irish set is not 5, or the US set is not the 4.
No WEAKENED band.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2_lib import (LEXICON, US_DOCUMENTED, US_RESIDUAL, V2, jdump, load_gb,  # noqa: E402
                    load_ie, load_us_full, r4, string_columns)

SEED = 0


def scan(df, label):
    """Enumerate distinct values of every string column with counts, apply the
    lexicon, return the row-level match share and the matching values."""
    cols = string_columns(df)
    hit = np.zeros(len(df), bool)
    matched, distinct = {}, {}
    for c in cols:
        s = df[c].astype("string")
        vc = s.value_counts(dropna=True)
        distinct[c] = int(len(vc))
        low = s.str.lower()
        m = np.zeros(len(df), bool)
        for term in LEXICON:
            m |= low.str.contains(term, na=False, regex=False).to_numpy()
        if m.any():
            matched[c] = {str(k): int(v) for k, v in
                          s[m].value_counts().head(20).items()}
        hit |= m
    return {"register": label, "n_rows": int(len(df)), "string_columns": cols,
            "distinct_values_per_column": distinct,
            "g": r4(float(hit.mean())), "matched_values": matched,
            "n_matched_rows": int(hit.sum())}


def a4_attack(gb_df, ie_df, us_df):
    gb = scan(gb_df, "GB")
    ie_scan = scan(ie_df, "IE")
    us_scan = scan(us_df, "US")
    ie_set = sorted(set(ie_df["status"].dropna().astype(str)))
    us_set_all = sorted(set(us_df["q_status"].dropna().astype(str)))
    us_set = sorted(set(us_set_all) - US_RESIDUAL)
    g = gb["g"]
    fails = []
    if g > 0.005:
        fails.append(f"g={g} above 0.005")
    if len(ie_set) != 5:
        fails.append(f"IE status set has {len(ie_set)} members")
    if set(us_set) != US_DOCUMENTED:
        fails.append(f"US q_status set {us_set} not the 4 documented")
    verdict = "OVERTURNED" if fails else "SURVIVES"
    return {"g": g, "gb_scan": gb, "ie_scan": ie_scan, "us_scan": us_scan,
            "ie_status_set": ie_set, "us_q_status_set_all": us_set_all,
            "us_q_status_set_ex_residual": us_set, "failures": fails,
            "verdict": verdict}


def neutralise(df):
    """Claim true: replace every string cell by one of three neutral tokens
    assigned at SEED=0."""
    c = df.copy()
    gen = np.random.default_rng(SEED)
    for col in string_columns(c):
        c[col] = pd.Series(gen.choice(["alpha", "beta", "gamma"], size=len(c)),
                           index=c.index).astype("string")
    return c


if __name__ == "__main__":
    gb, ie, us = load_gb(), load_ie(), load_us_full()
    print(f"A4 registers: GB rows={len(gb)}, IE rows={len(ie)}, US rows={len(us)}")
    out = {"attack": "A4", "claim": "C4", "lexicon": LEXICON}

    print("-- controls first, before the real data --")
    cf = a4_attack(us, ie, us)   # US panel substituted for GB
    print(f"A4 control claim-false (US panel in the GB slot): g={cf['g']} "
          f"-> {cf['verdict']} (required OVERTURNED)")
    ct = a4_attack(neutralise(gb), ie, us)
    print(f"A4 control claim-true (GB strings neutralised): g={ct['g']} "
          f"-> {ct['verdict']} (required SURVIVES)")
    out["control_claim_false"] = {"g": cf["g"], "verdict": cf["verdict"],
                                  "failures": cf["failures"]}
    out["control_claim_true"] = {"g": ct["g"], "verdict": ct["verdict"],
                                 "failures": ct["failures"]}
    admissible = (cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES")
    out["admissible"] = bool(admissible)

    real = a4_attack(gb, ie, us)
    out["real"] = real
    print(f"A4 REAL: g={real['g']} ({real['gb_scan']['n_matched_rows']} of "
          f"{real['gb_scan']['n_rows']} GB rows) threshold g>0.005; "
          f"IE status set {real['ie_status_set']}; US q_status "
          f"{real['us_q_status_set_ex_residual']} -> {real['verdict']}")
    if real["gb_scan"]["matched_values"]:
        print("A4 GB lexicon matches:", real["gb_scan"]["matched_values"])
    out["reported_verdict"] = real["verdict"] if admissible else "INADMISSIBLE"
    jdump(out, V2 / "a4.json")
