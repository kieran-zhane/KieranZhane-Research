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

    # DESCRIPTIVE ONLY, not adjudicated. The registered rule admits any cell
    # leaving all six regimes with a defined incidence, and zero is defined, so
    # the argmax may sit on a cell where most regimes are tied at zero and
    # tau-b is inflated by the tie correction. The same maximum restricted to
    # cells where every regime carries a non-zero count is printed beside it.
    nz = [c for c in adm if all(v > 0 for v in c["F"].values())]
    best_nz = max(nz, key=lambda c: (c["tau"], -c["p_exact"])) if nz else None
    ties = {}
    for c in adm:
        z = sum(1 for v in c["F"].values() if v == 0)
        ties[str(z)] = ties.get(str(z), 0) + 1

    return {"attack": "A3", "claim": "K3",
            "n_cells": len(cells), "n_admissible": admissible,
            "max_tau": max_tau, "p_at_max_tau": p_at_max,
            "argmax_cell": {k: best[k] for k in
                            ("denominator", "event_def", "confidence_floor",
                             "fuel", "exposure", "date_basis", "F")},
            "min_tau": min(c["tau"] for c in adm),
            "descriptive_not_adjudicated": {
                "n_cells_all_six_nonzero": len(nz),
                "max_tau_all_six_nonzero": None if best_nz is None else best_nz["tau"],
                "p_at_max_tau_all_six_nonzero": None if best_nz is None else best_nz["p_exact"],
                "argmax_cell_all_six_nonzero": None if best_nz is None else
                {k: best_nz[k] for k in ("denominator", "event_def",
                                         "confidence_floor", "fuel",
                                         "exposure", "date_basis", "F")},
                "admissible_cells_by_n_zero_regimes": ties},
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


CLAIM_TRUE_READINGS = ("k3_true_both_conjuncts", "both_and_max",
                       "every_exposure", "primary_only")


def claim_true_vector(bundle: dict,
                      reading: str = "k3_true_both_conjuncts") -> dict:
    """Rank vector for the registered claim-true control of A3.

    The register states TWO properties of the construction and does not name a
    vector, so the construction is underdetermined and the reading must be
    declared:
      P1  "a fixed vector whose tau-b against exposure is +0.067", where
          `exposure` is the register's primary column `momentum_gap_lag`
          (fixed by A2's own definition of exposure);
      P2  the stated grid outcome "max tau = 0.067", a maximum taken over the
          whole grid, which varies the exposure column.

    K3 is a CONJUNCTION: (i) the association is not specification robust in
    either direction, and (ii) no admissible specification reaches tau 0.600.
    A case "built so the claim is TRUE" must make both conjuncts true. P1 and
    P2 fix only the magnitude side, conjunct (ii). Conjunct (i) requires the
    rank association to change sign between the two exposure operationalisations
    the grid varies. That is a property of the constructed world, not of the
    verdict, and it is what the register's construction omits.

    reading = "k3_true_both_conjuncts"  imposes P1, P2 AND the sign flip, so
        K3 holds in full by construction. PRIMARY.
    reading = "both_and_max"  imposes P1 and P2 only. Reported for the record.
    reading = "every_exposure"  imposes tau = +0.067 on every exposure column.
        Satisfies P2 but makes the association perfectly sign robust, so
        conjunct (i) of K3 is FALSE in it. Reported for the record.
    reading = "primary_only"  imposes P1 alone and lets the grid maximum fall
        where it may, violating P2. Reported for the record.

    Selection within a reading is the lexicographically first permutation of
    the ranks 1..6 over the six regimes in alphabetical order. The rule is
    mechanical and no property of the resulting verdict enters it.
    """
    if reading not in CLAIM_TRUE_READINGS:
        raise ValueError(reading)
    cols = [c for c in ("momentum_gap_lag", "momentum_gap_12m")
            if c in bundle["exp"].columns]
    E_primary = C.exposure(bundle["exp"], "momentum_gap_lag").values
    Es = [C.exposure(bundle["exp"], c).values for c in cols]
    target = 1.0 / 15.0
    for perm in itertools.permutations(range(1, 7)):
        v = np.array(perm, float)
        taus = [C.kendall_tau_b(E, v) for E in Es]
        p1 = abs(C.kendall_tau_b(E_primary, v) - target) < 1e-9
        p2 = abs(max(taus) - target) < 1e-9
        flip = len({np.sign(t) for t in taus}) > 1
        if reading == "every_exposure":
            ok = all(abs(t - target) < 1e-9 for t in taus)
        elif reading == "primary_only":
            ok = p1
        elif reading == "both_and_max":
            ok = p1 and p2
        else:
            ok = p1 and p2 and flip
        if ok:
            return {j: perm[i] for i, j in enumerate(C.REGIMES)}
    raise RuntimeError(f"no rank vector satisfies reading {reading}")


def control_claim_true(bundle: dict) -> dict:
    """Incidence fixed at the vector above in every cell: all denominators set
    to 1000 and F_j equal to the regime's rank."""
    v = claim_true_vector(bundle, "k3_true_both_conjuncts")
    return _synth(bundle, v, {j: 1000 for j in C.REGIMES})
