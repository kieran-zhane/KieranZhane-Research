"""A1 on C1: is the never-committed stratum a recording artefact.

Registered computation, ATTACK-REGISTER-V2.md Part 2 A1. commit_flag is
ia_date not null; the known-positive class is q_status == operational; fn is
the share of operational cohort rows carrying no ia_date; the flag is then
corrected per region at SEED=0 and pi, A_never, A_comm recomputed.

OVERTURNED if fn > 0.20 or A_never_corr < 0.75 or pi_corr < 0.60.
WEAKENED if fn in [0.10, 0.20] or A_never_corr in [0.75, 0.85].
SURVIVES otherwise.

Both positive controls run first and unchanged; the real result is not
admissible unless the claim-false control returns OVERTURNED and the
claim-true control returns SURVIVES.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2_lib import V2, jdump, load_us_cohort, r4  # noqa: E402

SEED = 0


def a1_attack(coh):
    """The attack, unchanged, on whatever cohort frame is handed to it."""
    commit = coh["ia_date"].notna()
    wd = coh["q_status"].eq("withdrawn")
    op = coh["q_status"].eq("operational")

    fn = float((~commit & op).sum() / op.sum()) if op.sum() else float("nan")
    fn_by_region = {}
    for reg in sorted(coh["region"].dropna().unique()):
        m = coh["region"].eq(reg)
        n_op = int((m & op).sum())
        fn_by_region[reg] = (float((m & op & ~commit).sum() / n_op)
                             if n_op else None)

    # correction: within each region draw fn_r of the uncommitted rows to 1
    gen = np.random.default_rng(SEED)
    corrected = commit.to_numpy().copy()
    idx = np.arange(len(coh))
    for reg in sorted(coh["region"].dropna().unique()):
        m = (coh["region"].eq(reg) & ~commit).to_numpy()
        pool = idx[m]
        f = fn_by_region.get(reg)
        f = fn if f is None else f
        if not np.isfinite(f) or len(pool) == 0:
            continue
        k = int(round(f * len(pool)))
        if k <= 0:
            continue
        pick = gen.choice(pool, size=min(k, len(pool)), replace=False)
        corrected[pick] = True

    wdv = wd.to_numpy()
    n_never = int((~corrected).sum())
    n_comm = int(corrected.sum())
    pi_corr = n_never / len(coh)
    a_never = float(wdv[~corrected].mean()) if n_never else float("nan")
    a_comm = float(wdv[corrected].mean()) if n_comm else float("nan")

    # uncorrected reference under the registered flag
    pi_raw = float((~commit).mean())
    a_never_raw = float(wdv[~commit.to_numpy()].mean())
    a_comm_raw = float(wdv[commit.to_numpy()].mean())

    if fn > 0.20 or a_never < 0.75 or pi_corr < 0.60:
        verdict = "OVERTURNED"
    elif (0.10 <= fn <= 0.20) or (0.75 <= a_never <= 0.85):
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"

    return {"n": int(len(coh)), "fn": r4(fn),
            "fn_by_region": {k: r4(v) for k, v in fn_by_region.items()},
            "pi_corr": r4(pi_corr), "A_never_corr": r4(a_never),
            "A_comm_corr": r4(a_comm), "pi_raw": r4(pi_raw),
            "A_never_raw": r4(a_never_raw), "A_comm_raw": r4(a_comm_raw),
            "verdict": verdict}


def ctrl_false(coh):
    """Claim false: blank ia_date on a SEED=0 random 40 pc of all rows that
    carry it, operational rows included. Under-recording is then 40 pc by
    construction and the attack must return OVERTURNED."""
    c = coh.copy()
    has = np.flatnonzero(c["ia_date"].notna().to_numpy())
    gen = np.random.default_rng(SEED)
    pick = gen.choice(has, size=int(round(0.40 * len(has))), replace=False)
    c.loc[c.index[pick], "ia_date"] = pd.NaT
    return c


def ctrl_true(coh):
    """Claim true: for every operational row with ia_date null set ia_date to
    q_date plus one day. fn is 0 by construction and the attack must return
    SURVIVES."""
    c = coh.copy()
    m = c["q_status"].eq("operational") & c["ia_date"].isna()
    c.loc[m, "ia_date"] = c.loc[m, "q_date"] + pd.Timedelta(days=1)
    return c


if __name__ == "__main__":
    coh = load_us_cohort()
    assert len(coh) == 22279, f"cohort n={len(coh)} not 22279"
    print(f"A1 cohort n={len(coh)} confirmed")

    out = {"attack": "A1", "claim": "C1", "cohort_n": int(len(coh))}
    print("-- controls first, before the real data --")
    cf = a1_attack(ctrl_false(coh))
    print(f"A1 control claim-false: fn={cf['fn']} pi={cf['pi_corr']} "
          f"A_never={cf['A_never_corr']} -> {cf['verdict']} (required OVERTURNED)")
    ct = a1_attack(ctrl_true(coh))
    print(f"A1 control claim-true : fn={ct['fn']} pi={ct['pi_corr']} "
          f"A_never={ct['A_never_corr']} -> {ct['verdict']} (required SURVIVES)")
    out["control_claim_false"] = cf
    out["control_claim_true"] = ct
    admissible = (cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES")
    out["admissible"] = bool(admissible)

    real = a1_attack(coh)
    out["real"] = real
    print(f"A1 REAL: fn={real['fn']} thresholds fn>0.20 | A_never<0.75 | "
          f"pi<0.60 ; pi_corr={real['pi_corr']} A_never_corr={real['A_never_corr']} "
          f"A_comm_corr={real['A_comm_corr']} -> {real['verdict']}")
    out["reported_verdict"] = real["verdict"] if admissible else "INADMISSIBLE"

    # supplementary, not verdict bearing: the flag that actually produced the
    # paper's 0.716 / 0.906 / 0.211 is ia_date notna OR q_status operational.
    paper = coh["ia_date"].notna() | coh["q_status"].eq("operational")
    wdv = coh["q_status"].eq("withdrawn").to_numpy()
    out["supplementary_paper_flag"] = {
        "definition": "ia_date notna OR q_status == operational (code/05_headline_attacks.py)",
        "pi": r4(float((~paper).mean())),
        "A_never": r4(float(wdv[~paper.to_numpy()].mean())),
        "A_comm": r4(float(wdv[paper.to_numpy()].mean())),
        "note": "registered commit_flag is ia_date notna only; see deviations",
    }
    print("supplementary (paper flag):", out["supplementary_paper_flag"])
    jdump(out, V2 / "a1.json")
