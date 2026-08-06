"""A5 attacks K5 (ES ordinal fact). Three legs, all required. Registered:
OVERTURNED if ES is not strictly lowest on the absolute count in (a), OR
q < 0.50 in (b), OR ES fails to be lowest in any cell of (c).
WEAKENED if (a) and (c) hold but q is in [0.50, 0.70). Otherwise SURVIVES.

Deviation, declared: the register does not name a date basis. Under
as-recorded, DE carries zero dated crisis-window events, which makes DE tie ES
at zero in the claim-true control and the control's own stated outcome
("ES strictly lowest") unreachable. The primary basis is therefore
undated_in, as in A2 and A4. Both bases are computed and printed.
"""
from __future__ import annotations

import itertools
import re

import pandas as pd

import common as C

DATE_BASIS = "undated_in"


def cnmc_ceses_2021() -> int:
    """ES calendar-2021 cessations, re-derived from the CNMC informe on disk."""
    import fitz
    txt = "\n".join(p.get_text()
                    for p in fitz.open(C.RAW / "cnmc_minorista_2021_informe.pdf"))
    txt = re.sub(r"\s+", " ", txt)
    m = re.search(r"(\d{2}) ceses \((\d) por inhabilitaci", txt)
    if not m:
        raise RuntimeError("CNMC cessation count not found on disk")
    return int(m.group(1))


def _es_fuel_sets(reg: pd.DataFrame) -> list:
    fuels = sorted(reg["fuel"].dropna().unique())
    out = []
    for r in range(1, len(fuels) + 1):
        out.extend([list(c) for c in itertools.combinations(fuels, r)])
    return out


def run_attack(bundle: dict) -> dict:
    reg, den = bundle["registry"], bundle["den"]
    N = C.denominator(den, "active")
    res = {}
    for basis in ("undated_in", "as_recorded"):
        F = C.failure_counts(reg, event_def="narrow", date_basis=basis)

        # (a) absolute
        es_abs = int(F["ES"])
        others = {j: int(F[j]) for j in C.REGIMES if j != "ES"}
        a_pass = all(es_abs < v for v in others.values())

        # (b) denominator permutation over all 720 assignments
        Nvals = [float(N[j]) for j in C.REGIMES]
        Fvals = [float(F[j]) for j in C.REGIMES]
        es_i = C.REGIMES.index("ES")
        hits = 0
        for perm in itertools.permutations(range(6)):
            inc = [Fvals[k] / Nvals[perm[k]] for k in range(6)]
            if all(inc[es_i] < inc[k] for k in range(6) if k != es_i):
                hits += 1
        q = hits / 720.0

        # (c) parsing grid: ES numerator source x ES fuel restriction
        base_inc = {j: float(F[j]) / float(N[j]) for j in C.REGIMES if j != "ES"}
        cells = []
        rows = C.crisis_rows(reg, basis)
        emap = C.event_definition_map(reg)
        rows = rows[rows["event_type"].map(
            lambda e: emap.get(e, {}).get("narrow", False))]
        es_rows = rows[rows["jurisdiction"] == "ES"]
        for fs in _es_fuel_sets(reg):
            cnt = int((es_rows["fuel"].isin(fs)).sum())
            inc = cnt / float(N["ES"])
            cells.append({"source": "registry_gazette",
                          "fuel": "{" + ", ".join(fs) + "}",
                          "es_count": cnt, "es_incidence": round(inc, 6),
                          "es_lowest": bool(all(inc < v
                                                for v in base_inc.values()))})
        cn = bundle.get("es_ceses_2021")
        if cn is None:
            cn = cnmc_ceses_2021()
        inc = float(cn) / float(N["ES"])
        cells.append({"source": "cnmc_ceses_cal2021", "fuel": "any",
                      "es_count": int(cn), "es_incidence": round(inc, 6),
                      "es_lowest": bool(all(inc < v for v in base_inc.values()))})
        c_pass = all(c["es_lowest"] for c in cells)

        res[basis] = {"absolute_counts": {j: int(F[j]) for j in C.REGIMES},
                      "a_es_strictly_lowest": bool(a_pass),
                      "q": round(q, 4), "b_pass": bool(q >= 0.50),
                      "c_cells": cells, "c_pass": bool(c_pass),
                      "cnmc_ceses_2021": int(cn)}

    m = res[DATE_BASIS]
    overturned = (not m["a_es_strictly_lowest"]) or (m["q"] < 0.50) or (not m["c_pass"])
    weakened = (m["a_es_strictly_lowest"] and m["c_pass"]
                and 0.50 <= m["q"] < 0.70)
    return {"attack": "A5", "claim": "K5", "date_basis": DATE_BASIS,
            "leg_a_es_strictly_lowest": m["a_es_strictly_lowest"],
            "absolute_counts": m["absolute_counts"],
            "leg_b_q": m["q"],
            "leg_c_all_cells_es_lowest": m["c_pass"],
            "leg_c_cells": m["c_cells"],
            "cnmc_ceses_2021": m["cnmc_ceses_2021"],
            "by_basis": {k: {kk: vv for kk, vv in v.items() if kk != "c_cells"}
                         for k, v in res.items()},
            "verdict": C.verdict_from(overturned, weakened)}


# ------------------------------------------------------------- controls -----
def _set_es_count(bundle: dict, n: int, actives: dict | None = None,
                  ceses: int | None = None) -> dict:
    b = {k: (v.copy() if isinstance(v, pd.DataFrame) else v)
         for k, v in bundle.items()}
    reg = b["registry"]
    keep = reg[reg["jurisdiction"] != "ES"]
    rows = [{"jurisdiction": "ES", "supplier": f"ES-synth-{i}",
             "event_date": pd.Timestamp("2021-12-01"),
             "event_type": "disqualification_transfer", "fuel": "gas",
             "customers": None, "customers_source": None,
             "date_semantics": "BOE publication date",
             "source_file": "positive control", "source": "positive control",
             "confidence": "gazette"} for i in range(n)]
    b["registry"] = pd.concat([keep, pd.DataFrame(rows)], ignore_index=True)
    if actives is not None:
        den = b["den"].copy()
        for j, v in actives.items():
            sel = (den["jurisdiction"] == j) & (den["definition"] == "active")
            den.loc[sel, "value"] = v
        b["den"] = den
    if ceses is not None:
        b["es_ceses_2021"] = ceses
    return b


def control_claim_false(bundle: dict) -> dict:
    """ES crisis-window narrow count set to 40, all else unchanged."""
    return _set_es_count(bundle, 40)


def control_claim_true(bundle: dict) -> dict:
    """ES count 0, other five observed, all six active counts 100. The
    register's stated outcome is 'lowest in every parsing cell', which requires
    the alternative ES numerator source to carry the same zero; it is set to 0
    here for that reason and the substitution is declared."""
    return _set_es_count(bundle, 0, {j: 100 for j in C.REGIMES}, ceses=0)
