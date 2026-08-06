"""A2 attacks K2 (denominator dominance). Registered condition:
OVERTURNED if s_P < 0.50 or margin < 0.40.
WEAKENED if s_P in [0.50, 0.65) or margin in [0.40, 0.60). Otherwise SURVIVES.

Deviation, declared: the register writes F as "crisis-window narrow failure
count" without naming a date basis. Under the as-recorded basis DE carries no
dated crisis-window event, F_DE = 0 and ln(F) is undefined, so the identity the
attack asserts cannot be evaluated. The basis used is therefore the one under
which all six regimes carry a positive count: DE's thirteen rows are recorded
with date_semantics stating the crisis window explicitly, and are counted in
window. Both bases are printed.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import common as C

DATE_BASIS = "undated_in"


def _legs(F: pd.Series, N: pd.Series, E: pd.Series) -> dict:
    L = np.log(F.astype(float).values)
    P = np.log(N.astype(float).values)
    R = L - P
    varL, varP, varR = L.var(ddof=0), P.var(ddof=0), R.var(ddof=0)
    cov = float(np.cov(L, P, ddof=0)[0, 1])
    ident = abs(varR - (varL + varP - 2 * cov))
    assert ident < 1e-12, f"variance identity violated by {ident}"
    s_P = (varP - cov) / varR
    s_L = (varL - cov) / varR
    tau_RP = C.kendall_tau_b(R, P.tolist())
    tau_RE = C.kendall_tau_b(R, E.astype(float).values)
    margin = abs(tau_RP) - abs(tau_RE)
    return {"var_L": varL, "var_P": varP, "var_R": varR, "cov_LP": cov,
            "s_P": s_P, "s_L": s_L, "s_sum": s_P + s_L,
            "tau_RP": tau_RP, "tau_RE": tau_RE, "margin": margin,
            "F": {k: int(v) for k, v in F.items()},
            "N": {k: float(v) for k, v in N.items()}}


def run_attack(bundle: dict) -> dict:
    reg, den, exp = bundle["registry"], bundle["den"], bundle["exp"]
    N = C.denominator(den, "active")
    E = C.exposure(exp, "momentum_gap_lag")

    out = {}
    for basis in ("undated_in", "as_recorded"):
        F = C.failure_counts(reg, event_def="narrow", date_basis=basis)
        if (F <= 0).any():
            out[basis] = {"computable": False,
                          "F": {k: int(v) for k, v in F.items()},
                          "reason": "ln(F) undefined for at least one regime"}
        else:
            out[basis] = {"computable": True, **_legs(F, N, E)}

    m = out[DATE_BASIS]
    if not m["computable"]:
        raise RuntimeError("primary basis not computable")
    s_P, margin = m["s_P"], m["margin"]
    overturned = (s_P < 0.50) or (margin < 0.40)
    weakened = (0.50 <= s_P < 0.65) or (0.40 <= margin < 0.60)
    return {"attack": "A2", "claim": "K2", "date_basis": DATE_BASIS,
            "s_P": round(s_P, 4), "s_L": round(m["s_L"], 4),
            "s_sum": round(m["s_sum"], 12),
            "tau_RP": round(m["tau_RP"], 4), "tau_RE": round(m["tau_RE"], 4),
            "margin": round(margin, 4),
            "var_L": round(m["var_L"], 6), "var_P": round(m["var_P"], 6),
            "var_R": round(m["var_R"], 6), "cov_LP": round(m["cov_LP"], 6),
            "F": m["F"], "N": m["N"], "by_basis": out,
            "verdict": C.verdict_from(overturned, weakened)}


# ------------------------------------------------------------- controls -----
def _synth_bundle(bundle: dict, counts: dict, actives: dict) -> dict:
    """Substitute the registry and denominator tables with six synthetic
    regimes carrying the given counts and active-supplier populations."""
    b = {k: (v.copy() if isinstance(v, pd.DataFrame) else v)
         for k, v in bundle.items()}
    rows = []
    for j, n in counts.items():
        for i in range(int(n)):
            rows.append({"jurisdiction": j, "supplier": f"{j}-synth-{i}",
                         "event_date": pd.Timestamp("2021-12-01"),
                         "event_type": "SoLR", "fuel": "electricity+gas",
                         "customers": None, "customers_source": None,
                         "date_semantics": "failure date",
                         "source_file": "positive control",
                         "source": "positive control",
                         "confidence": "owned_census"})
    b["registry"] = pd.DataFrame(rows)
    den = []
    for j, n in actives.items():
        for d in ("active", "registered"):
            den.append({"jurisdiction": j, "definition": d, "value": n,
                        "asof": "control", "source": "positive control",
                        "note": "positive control"})
    b["den"] = pd.DataFrame(den)
    return b


def control_claim_false(bundle: dict) -> dict:
    """N = 100 for all six (var P = 0); F = (1, 3, 7, 12, 25, 38) assigned in
    ascending exposure order."""
    E = C.exposure(bundle["exp"], "momentum_gap_lag").sort_values()
    scale = [1, 3, 7, 12, 25, 38]
    counts = {j: scale[i] for i, j in enumerate(E.index)}
    return _synth_bundle(bundle, counts, {j: 100 for j in C.REGIMES})


def control_claim_true(bundle: dict) -> dict:
    """N = observed active counts; F = 10 for all six (var L = 0, cov = 0)."""
    N = C.denominator(bundle["den"], "active")
    return _synth_bundle(bundle, {j: 10 for j in C.REGIMES},
                         {j: int(N[j]) for j in C.REGIMES})
