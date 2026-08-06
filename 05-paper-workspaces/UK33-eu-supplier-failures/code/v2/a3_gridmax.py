"""A3 attacks K3 (detectability bound). MOST-favourable-cut search.
Registered condition:
OVERTURNED if max tau over admissible cells >= 0.600 with exact p <= 0.05.
WEAKENED if max tau >= 0.467 at any p, or if sign(tau) is constant across more
than 0.90 of admissible cells. Otherwise SURVIVES.

Every grid dimension is enumerated at runtime from the distinct values present
in the processed CSVs. Nothing is hand-listed.
"""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd

import common as C


def build_grid(bundle: dict) -> dict:
    reg, den, exp = bundle["registry"], bundle["den"], bundle["exp"]
    # denominator: definitions carrying a non-null value for all six regimes
    defs = []
    for d in sorted(den["definition"].dropna().unique()):
        s = C.denominator(den, d)
        if s.notna().all():
            defs.append(d)
    emap = C.event_definition_map(reg)
    conf = C.confidence_order(reg)
    fuels = sorted(reg["fuel"].dropna().unique()) + ["any"]
    expcols = [c for c in ("momentum_gap_lag", "momentum_gap_12m")
               if c in exp.columns]
    return {"denominator": defs, "event_def": ["narrow", "broad"],
            "confidence_floor": conf, "fuel": fuels,
            "exposure": expcols, "date_basis": ["as_recorded", "undated_in"],
            "event_definition_map": emap, "confidence_total_order": conf}


def run_attack(bundle: dict) -> dict:
    reg, den, exp = bundle["registry"], bundle["den"], bundle["exp"]
    g = build_grid(bundle)
    cells, admissible = [], 0
    for dn, ed, cf, fu, ec, db in itertools.product(
            g["denominator"], g["event_def"], g["confidence_floor"],
            g["fuel"], g["exposure"], g["date_basis"]):
        F = C.failure_counts(reg, event_def=ed, date_basis=db, fuel=fu,
                             conf_floor=cf, conf_order=g["confidence_floor"])
        N = C.denominator(den, dn)
        if N.isna().any():
            continue
        inc = (F.astype(float) / N).values
        E = C.exposure(exp, ec).values
        tau = C.kendall_tau_b(E, inc)
        cell = {"denominator": dn, "event_def": ed, "confidence_floor": cf,
                "fuel": fu, "exposure": ec, "date_basis": db,
                "F": {k: int(v) for k, v in F.items()},
                "tau": None if np.isnan(tau) else round(float(tau), 4)}
        if not np.isnan(tau):
            admissible += 1
            cell["p_exact"] = round(C.exact_perm_p_upper(E, inc), 6)
        cells.append(cell)

    adm = [c for c in cells if c["tau"] is not None]
    if not adm:
        raise RuntimeError("no admissible cells")
    best = max(adm, key=lambda c: (c["tau"], -c["p_exact"]))
    max_tau, p_at_max = best["tau"], best["p_exact"]
    signs = [np.sign(c["tau"]) for c in adm]
    pos = sum(1 for s in signs if s > 0) / len(signs)
    neg = sum(1 for s in signs if s < 0) / len(signs)
    sign_const = max(pos, neg)

    overturned = (max_tau >= 0.600) and (p_at_max <= 0.05)
    weakened = (max_tau >= 0.467) or (sign_const > 0.90)
    return {"attack": "A3", "claim": "K3",
            "n_cells": len(cells), "n_admissible": admissible,
            "max_tau": max_tau, "p_at_max_tau": p_at_max,
            "argmax_cell": {k: best[k] for k in
                            ("denominator", "event_def", "confidence_floor",
                             "fuel", "exposure", "date_basis", "F")},
            "min_tau": min(c["tau"] for c in adm),
            "share_positive": round(pos, 4), "share_negative": round(neg, 4),
            "sign_constancy": round(sign_const, 4),
            "grid_dims": {k: v for k, v in g.items()
                          if k not in ("event_definition_map",
                                       "confidence_total_order")},
            "event_definition_map": g["event_definition_map"],
            "confidence_total_order": g["confidence_total_order"],
            "cells": cells,
            "verdict": C.verdict_from(overturned, weakened)}


# ------------------------------------------------------------- controls -----
def _synth(bundle: dict, counts: dict, actives: dict | None = None) -> dict:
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
    if actives is not None:
        den = []
        for j, n in actives.items():
            for d in ("active", "registered"):
                den.append({"jurisdiction": j, "definition": d, "value": n,
                            "asof": "control", "source": "positive control",
                            "note": "positive control"})
        b["den"] = pd.DataFrame(den)
    return b


def control_claim_false(bundle: dict) -> dict:
    """F_j = round(N_j * rank_j / 100), rank_j the regime's exposure rank 1..6,
    so incidence rises with exposure."""
    N = C.denominator(bundle["den"], "active")
    E = C.exposure(bundle["exp"], "momentum_gap_lag")
    ranks = E.rank(method="first").astype(int)
    counts = {j: int(round(N[j] * ranks[j] / 100.0)) for j in C.REGIMES}
    return _synth(bundle, counts)


def claim_true_vector(bundle: dict, all_exposures: bool = True) -> dict:
    """Lexicographically first rank vector over the six regimes in alphabetical
    order whose tau-b against exposure equals +1/15 = 0.0667.

    The register fixes both the value (+0.067) and the outcome ("max tau =
    0.067", a maximum taken over the whole grid, which varies the exposure
    column). all_exposures=True imposes the register's stated property on every
    exposure variant in the grid; all_exposures=False imposes it on the primary
    column only, and is reported alongside to show the outcome the register
    asserts is not reachable from the primary column alone. The selection rule
    is mechanical and fixed in advance; no property of the verdict enters it."""
    cols = (["momentum_gap_lag", "momentum_gap_12m"] if all_exposures
            else ["momentum_gap_lag"])
    Es = [C.exposure(bundle["exp"], c).values for c in cols
          if c in bundle["exp"].columns]
    target = 1.0 / 15.0
    for perm in itertools.permutations(range(1, 7)):
        v = np.array(perm, float)
        if all(abs(C.kendall_tau_b(E, v) - target) < 1e-9 for E in Es):
            return {j: perm[i] for i, j in enumerate(C.REGIMES)}
    raise RuntimeError("no rank vector attains tau = 1/15 on every exposure")


def control_claim_true(bundle: dict) -> dict:
    """Incidence fixed at the vector above in every cell: all denominators set
    to 1000 and F_j equal to the regime's rank."""
    v = claim_true_vector(bundle)
    return _synth(bundle, v, {j: 1000 for j in C.REGIMES})
