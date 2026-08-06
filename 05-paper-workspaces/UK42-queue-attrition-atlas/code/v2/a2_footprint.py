"""A2 on C2: is the date-complete footprint a selected subpopulation.

Registered computation, ATTACK-REGISTER-V2.md Part 2 A2. Lifetime status is
complete in every region, so the lifetime withdrawn share is the instrument.
delta = w_in - w_out on the project basis; the capacity basis is printed
alongside. The membership mask is a parameter so both controls are drop-in.

OVERTURNED if |delta| > 0.05. WEAKENED if 0.02 < |delta| <= 0.05.
SURVIVES if |delta| <= 0.02.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2_lib import V2, jdump, load_us_cohort, pipeline_constant, r4  # noqa: E402

SEED = 0


def a2_attack(coh, mask):
    """mask is a boolean numpy array over cohort rows."""
    wd = coh["q_status"].eq("withdrawn").to_numpy()
    mw = coh["mw"].to_numpy(dtype=float)
    n_in, n_out = int(mask.sum()), int((~mask).sum())
    w_in = float(wd[mask].mean()) if n_in else float("nan")
    w_out = float(wd[~mask].mean()) if n_out else float("nan")
    delta = w_in - w_out

    def capshare(sel):
        tot = np.nansum(mw[sel])
        return float(np.nansum(mw[sel & wd]) / tot) if tot else float("nan")

    c_in, c_out = capshare(mask), capshare(~mask)
    if abs(delta) > 0.05:
        verdict = "OVERTURNED"
    elif abs(delta) > 0.02:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    return {"w_in": r4(w_in), "w_out": r4(w_out), "delta": r4(delta),
            "n_in": n_in, "n_out": n_out,
            "cap_in": r4(c_in), "cap_out": r4(c_out),
            "cap_delta": r4(c_in - c_out), "verdict": verdict}


def mask_real(coh):
    iso = pipeline_constant("ISO_COMPLETE")
    return coh["region"].isin(iso).to_numpy(), iso


def mask_ctrl_false(coh):
    """Claim false: the four regions with the highest lifetime withdrawn share,
    derived from the data and not listed."""
    sh = coh.groupby("region")["q_status"].apply(lambda s: (s == "withdrawn").mean())
    top4 = list(sh.sort_values(ascending=False).index[:4])
    return coh["region"].isin(top4).to_numpy(), top4


def mask_ctrl_true(coh, size):
    """Claim true: a SEED=0 uniform random subset of cohort rows of the same
    size as the real footprint, drawn without regard to region or status."""
    gen = np.random.default_rng(SEED)
    pick = gen.choice(len(coh), size=size, replace=False)
    m = np.zeros(len(coh), bool)
    m[pick] = True
    return m


if __name__ == "__main__":
    coh = load_us_cohort()
    assert len(coh) == 22279, f"cohort n={len(coh)} not 22279"
    print(f"A2 cohort n={len(coh)} confirmed")
    m_real, iso = mask_real(coh)
    out = {"attack": "A2", "claim": "C2", "cohort_n": int(len(coh)),
           "footprint": iso, "footprint_n": int(m_real.sum())}

    print("-- controls first, before the real data --")
    m_f, top4 = mask_ctrl_false(coh)
    cf = a2_attack(coh, m_f)
    cf["mask_regions"] = top4
    print(f"A2 control claim-false (top-4 withdrawn regions {top4}): "
          f"delta={cf['delta']} -> {cf['verdict']} (required OVERTURNED)")
    ct = a2_attack(coh, mask_ctrl_true(coh, int(m_real.sum())))
    print(f"A2 control claim-true (random rows n={int(m_real.sum())}): "
          f"delta={ct['delta']} -> {ct['verdict']} (required SURVIVES)")
    out["control_claim_false"] = cf
    out["control_claim_true"] = ct
    admissible = (cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES")
    out["admissible"] = bool(admissible)

    real = a2_attack(coh, m_real)
    out["real"] = real
    print(f"A2 REAL: w_in={real['w_in']} (n={real['n_in']}) "
          f"w_out={real['w_out']} (n={real['n_out']}) delta={real['delta']} "
          f"threshold |delta|>0.05 -> {real['verdict']}; capacity basis "
          f"cap_in={real['cap_in']} cap_out={real['cap_out']} "
          f"cap_delta={real['cap_delta']}")
    out["reported_verdict"] = real["verdict"] if admissible else "INADMISSIBLE"
    jdump(out, V2 / "a2.json")
