"""A5 on C5: is the GB exit rate a snapshot artefact.

Registered computation, ATTACK-REGISTER-V2.md Part 2 A5. rho is the range,
across first-seen cohorts of at least 50 projects, of the exit-without-Built
share at a common queue age of 2.0 years. tau is the largest absolute change in
the December 2023 cohort's exit share to the final snapshot when one
intermediate snapshot is removed and the first-seen assignment and exit rule
are rebuilt.

OVERTURNED if rho > 0.05 or tau > 0.02. WEAKENED if 0.03 < rho <= 0.05 or
0.01 < tau <= 0.02. SURVIVES otherwise.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2_lib import V2, jdump, load_gb, r4  # noqa: E402

SEED = 0
H_COMMON = 2.0
MIN_COHORT = 50
GB_COHORT = "2023-12-08"


def presence(panel):
    """Return snapshots, presence matrix (pid x snapshot), ever_built series."""
    snaps = sorted(panel["snapshot"].unique())
    pres = (panel.assign(one=1)
            .pivot_table(index="pid", columns="snapshot", values="one",
                         aggfunc="max", fill_value=0)
            .reindex(columns=snaps, fill_value=0)
            .astype(bool))
    built = (panel.assign(b=panel["status"].eq("Built")
                          | (panel["mw_connected"].fillna(0) > 0))
             .groupby("pid")["b"].any().reindex(pres.index).fillna(False))
    return snaps, pres, built


def exit_structure(pres, snaps):
    """First-seen index, first-absent-after-entry index (or -1), reappearance."""
    M = pres.to_numpy()
    n, s = M.shape
    first = M.argmax(axis=1)
    first_absent = np.full(n, -1)
    reappear = np.zeros(n, bool)
    for i in range(n):
        seen = False
        gap = -1
        for j in range(first[i], s):
            if M[i, j]:
                if gap >= 0:
                    reappear[i] = True
                seen = True
            elif seen and gap < 0:
                gap = j
        first_absent[i] = gap
    return first, first_absent, reappear


def a5_attack(panel):
    snaps, pres, built = presence(panel)
    dts = [pd.Timestamp(s) for s in snaps]
    first, first_absent, reappear = exit_structure(pres, snaps)
    b = built.to_numpy()
    idx = pres.index

    cohorts, excluded = {}, {}
    for j, s in enumerate(snaps[:-1]):
        sel = first == j
        n = int(sel.sum())
        if n < MIN_COHORT:
            excluded[s] = n
            continue
        fa = first_absent[sel]
        ages = np.array([(dts[k] - dts[j]).days / 365.25 if k >= 0 else np.inf
                         for k in fa])
        exited = (ages <= H_COMMON) & ~b[sel]
        span = (dts[-1] - dts[j]).days / 365.25
        cohorts[s] = {"n": n, "exit_share_h2": r4(float(exited.mean())),
                      "followup_years": r4(span),
                      "detections_within_h2": int(sum(
                          1 for k in range(j + 1, len(snaps))
                          if (dts[k] - dts[j]).days / 365.25 <= H_COMMON))}
    rates = [c["exit_share_h2"] for c in cohorts.values()]
    rho = float(max(rates) - min(rates)) if len(rates) > 1 else float("nan")

    # tau: December 2023 cohort exit share to the final snapshot, leave one
    # intermediate snapshot out, rebuilding first-seen and the exit rule.
    def exit_to_final(pnl):
        sn, pr, bt = presence(pnl)
        f, _, _ = exit_structure(pr, sn)
        try:
            j = sn.index(GB_COHORT)
        except ValueError:
            return None, 0
        sel = f == j
        if sel.sum() == 0:
            return None, 0
        absent_final = ~pr.to_numpy()[:, -1]
        ex = absent_final[sel] & ~bt.to_numpy()[sel]
        return float(ex.mean()), int(sel.sum())

    base, base_n = exit_to_final(panel)
    loo, undefined = {}, []
    for s in snaps[1:-1]:
        v, nn = exit_to_final(panel[panel["snapshot"] != s])
        if v is None or nn < MIN_COHORT:
            undefined.append(s)
            continue
        loo[s] = {"exit_share": r4(v), "n": nn,
                  "abs_change": r4(abs(v - base)) if base is not None else None}
    tau = max((d["abs_change"] for d in loo.values()), default=float("nan"))

    if (np.isfinite(rho) and rho > 0.05) or (np.isfinite(tau) and tau > 0.02):
        verdict = "OVERTURNED"
    elif (np.isfinite(rho) and rho > 0.03) or (np.isfinite(tau) and tau > 0.01):
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"

    return {"snapshots": [str(s) for s in snaps], "cohorts": cohorts,
            "excluded_cohorts_lt50": excluded, "rho": r4(rho),
            "dec2023_base_exit_share": r4(base), "dec2023_base_n": base_n,
            "leave_one_out": loo, "loo_undefined": undefined, "tau": r4(tau),
            "n_reappearing": int(reappear.sum()),
            "share_reappearing": r4(float(reappear.mean())),
            "verdict": verdict}


def ctrl_false(panel, snap):
    """Claim false: one intermediate snapshot loses a SEED=0 random 25 pc of
    its rows, simulating a publication that omitted part of the register."""
    gen = np.random.default_rng(SEED)
    rows = np.flatnonzero(panel["snapshot"].eq(snap).to_numpy())
    drop = gen.choice(rows, size=int(round(0.25 * len(rows))), replace=False)
    keep = np.ones(len(panel), bool)
    keep[drop] = False
    return panel[keep].copy()


def ctrl_true(snaps):
    """Claim true: a synthetic 7-snapshot panel of 1,000 projects, entry
    snapshot uniform at SEED=0, no reappearance, exit after entry with fixed
    probability 0.086 independent of entry snapshot."""
    gen = np.random.default_rng(SEED)
    n = 1000
    entry = gen.integers(0, len(snaps), size=n)
    exits = gen.random(n) < 0.086
    rows = []
    for i in range(n):
        last = entry[i] if exits[i] else len(snaps) - 1
        for j in range(entry[i], last + 1):
            rows.append({"pid": f"S{i:04d}", "snapshot": snaps[j],
                         "status": "Scoping", "mw_connected": 0.0})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    gb = load_gb()
    snaps = sorted(gb["snapshot"].unique())
    print(f"A5 GB panel: rows={len(gb)}, pids={gb['pid'].nunique()}, "
          f"snapshots={snaps}")
    out = {"attack": "A5", "claim": "C5", "snapshots": [str(s) for s in snaps]}

    print("-- controls first, before the real data --")
    inter = snaps[1:-1]
    primary = inter[len(inter) // 2]      # deterministic median intermediate
    cf = a5_attack(ctrl_false(gb, primary))
    print(f"A5 control claim-false (25 pc of {primary} deleted): "
          f"rho={cf['rho']} tau={cf['tau']} -> {cf['verdict']} "
          f"(required OVERTURNED)")
    cf_all = {}
    for s in inter:
        r = a5_attack(ctrl_false(gb, s))
        cf_all[s] = {"rho": r["rho"], "tau": r["tau"], "verdict": r["verdict"]}
    print("A5 control claim-false, every intermediate snapshot:", cf_all)
    ct = a5_attack(ctrl_true(snaps))
    print(f"A5 control claim-true (synthetic 7-snapshot panel): rho={ct['rho']} "
          f"tau={ct['tau']} -> {ct['verdict']} (required SURVIVES)")
    out["control_claim_false"] = {"damaged_snapshot": primary, **cf}
    out["control_claim_false_all_snapshots"] = cf_all
    out["control_claim_true"] = ct
    admissible = (cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES")
    out["admissible"] = bool(admissible)

    real = a5_attack(gb)
    out["real"] = real
    print(f"A5 REAL: rho={real['rho']} (threshold 0.05), tau={real['tau']} "
          f"(threshold 0.02) -> {real['verdict']}")
    print("A5 cohort rates at h=2.0:",
          {k: (v["exit_share_h2"], v["n"], v["followup_years"])
           for k, v in real["cohorts"].items()})
    print(f"A5 Dec-2023 base exit share to final = "
          f"{real['dec2023_base_exit_share']} (n={real['dec2023_base_n']}); "
          f"leave-one-out {real['leave_one_out']}; undefined {real['loo_undefined']}")
    print(f"A5 reappearances: {real['n_reappearing']} pids "
          f"({real['share_reappearing']})")
    out["reported_verdict"] = real["verdict"] if admissible else "INADMISSIBLE"
    jdump(out, V2 / "a5.json")
