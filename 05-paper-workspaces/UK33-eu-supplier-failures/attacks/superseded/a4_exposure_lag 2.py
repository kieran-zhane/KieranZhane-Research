"""A4 attacks K4 (exposure is a relabelling of the lag code). Registered:
OVERTURNED if tau_EL < 0.60. If n_withinpairs = 0 the claim is UNTESTABLE and
K4 is DROPPED. WEAKENED if tau_EL in [0.60, 0.85). Otherwise SURVIVES.
"""
from __future__ import annotations

import itertools
import math

import numpy as np
import pandas as pd

import common as C

DATE_BASIS = "undated_in"   # see a2 header; DE carries no dated crisis event


def run_attack(bundle: dict) -> dict:
    exp, rgc, den, reg = (bundle["exp"], bundle["regime"], bundle["den"],
                          bundle["registry"])
    E = C.exposure(exp, "momentum_gap_lag")
    L = rgc.set_index("jurisdiction")["reset_lag_months"].reindex(
        C.REGIMES).astype(float)
    L_exp = exp.set_index("jurisdiction")["reset_lag_months"].reindex(
        C.REGIMES).astype(float)
    coding_agrees = bool((L == L_exp).all())

    tau_EL = C.kendall_tau_b(E.values, L.values)

    sizes = L.value_counts().sort_index()
    g = int(len(sizes))
    pfloor = float(np.prod([math.factorial(int(n)) for n in sizes]) / 720.0)

    N = C.denominator(den, "active")
    F = C.failure_counts(reg, event_def="narrow", date_basis=DATE_BASIS)
    inc = (F.astype(float) / N)

    Cc = D = 0
    pairs = []
    for a, b in itertools.combinations(C.REGIMES, 2):
        if L[a] != L[b]:
            continue
        de, di = E[a] - E[b], inc[a] - inc[b]
        if de == 0 or di == 0:
            pairs.append((a, b, "tied"))
            continue
        if de * di > 0:
            Cc += 1
            pairs.append((a, b, "C"))
        else:
            D += 1
            pairs.append((a, b, "D"))
    n_within = Cc + D
    tau_within = (Cc - D) / n_within if n_within else None

    if n_within == 0:
        verdict = "DROPPED (untestable)"
    else:
        overturned = tau_EL < 0.60
        weakened = 0.60 <= tau_EL < 0.85
        verdict = C.verdict_from(overturned, weakened)

    return {"attack": "A4", "claim": "K4",
            "tau_EL": round(float(tau_EL), 4),
            "reset_lag_groups": g,
            "group_sizes": {str(k): int(v) for k, v in sizes.items()},
            "p_floor_true": round(pfloor, 6),
            "p_floor_reported_in_record": 0.00139,
            "tau_within": None if tau_within is None else round(tau_within, 4),
            "n_withinpairs": n_within, "within_pairs": pairs,
            "exposure": {k: float(v) for k, v in E.items()},
            "reset_lag_months": {k: float(v) for k, v in L.items()},
            "regime_coding_matches_exposure_file": coding_agrees,
            "verdict": verdict}


# ------------------------------------------------------------- controls -----
def _sub_exposure(bundle: dict, values: dict) -> dict:
    b = {k: (v.copy() if isinstance(v, pd.DataFrame) else v)
         for k, v in bundle.items()}
    e = b["exp"].set_index("jurisdiction")
    for j, v in values.items():
        e.loc[j, "momentum_gap_lag"] = v
    b["exp"] = e.reset_index()
    return b


def control_claim_false(bundle: dict) -> dict:
    """Apply the permutation (3, 5, 1, 6, 2, 4) to the observed exposure values
    in alphabetical regime order."""
    E = C.exposure(bundle["exp"], "momentum_gap_lag")
    perm = [3, 5, 1, 6, 2, 4]
    vals = {j: float(E.iloc[perm[i] - 1]) for i, j in enumerate(C.REGIMES)}
    b = _sub_exposure(bundle, vals)
    tau = C.kendall_tau_b(C.exposure(b["exp"], "momentum_gap_lag").values,
                          b["regime"].set_index("jurisdiction")[
                              "reset_lag_months"].reindex(C.REGIMES).values)
    assert tau <= 0.10, f"claim-false control failed its own assertion: {tau}"
    return b


def control_claim_true(bundle: dict) -> dict:
    """exposure = reset_lag_months + 0.01 * (regime index, alphabetical)."""
    L = bundle["regime"].set_index("jurisdiction")["reset_lag_months"]
    vals = {j: float(L[j]) + 0.01 * i for i, j in enumerate(C.REGIMES)}
    return _sub_exposure(bundle, vals)
