"""A6 attacks K6 (date-semantics heterogeneity). Registered:
OVERTURNED if n_sensitive < 3, or if min_tau_rank = 1.00.
WEAKENED if n_sensitive is 3 or 4 and min_tau_rank >= 0.87. Otherwise SURVIVES.

Deviation, declared: the register does not name a date basis for the counts.
Under as-recorded, DE's as-recorded count is zero and S_DE = 0 / 0 is
undefined. The primary basis is undated_in, as in A2, A4 and A5.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import common as C

ADMIN_SEMANTICS = ["ACM withdrawal date", "BOE publication date",
                   "licence cancellation date"]
DATE_BASIS = "undated_in"
WIDE = (pd.Timestamp("2021-06-01"), pd.Timestamp("2022-12-31"))
NARROW_W = (pd.Timestamp("2021-10-01"), pd.Timestamp("2022-03-31"))


def _counts(reg: pd.DataFrame, w0, w1) -> pd.Series:
    emap = C.event_definition_map(reg)
    dated = reg["event_date"].notna()
    inwin = dated & (reg["event_date"] >= w0) & (reg["event_date"] <= w1)
    undated = (~dated) & reg["date_semantics"].astype(str).str.contains(
        "window", case=False, na=False)
    rows = reg[inwin | undated]
    rows = rows[rows["event_type"].map(
        lambda e: emap.get(e, {}).get("narrow", False))]
    c = rows[rows["jurisdiction"].isin(C.REGIMES)].groupby("jurisdiction").size()
    return c.reindex(C.REGIMES).fillna(0).astype(int)


def _admin_shift(reg: pd.DataFrame) -> tuple:
    """Per-jurisdiction median gap in days between administrative dates and the
    jurisdiction's own non-administrative dated events for the same supplier."""
    shifts, notes = {}, {}
    for j in C.REGIMES:
        sub = reg[reg["jurisdiction"] == j]
        admin = sub[sub["date_semantics"].isin(ADMIN_SEMANTICS)]
        nonadmin = sub[~sub["date_semantics"].isin(ADMIN_SEMANTICS)
                       & sub["event_date"].notna()]
        if admin.empty:
            shifts[j], notes[j] = 0, "no administrative semantics"
            continue
        key = {C.norm_name(s): d for s, d in
               zip(nonadmin["supplier"], nonadmin["event_date"])}
        gaps = []
        for s, d in zip(admin["supplier"], admin["event_date"]):
            k = C.norm_name(s)
            if k in key and pd.notna(d):
                gaps.append((d - key[k]).days)
        if gaps:
            shifts[j], notes[j] = int(np.median(gaps)), f"median of {len(gaps)} pairs"
        else:
            shifts[j], notes[j] = 0, "unshifted"
    return shifts, notes


def run_attack(bundle: dict) -> dict:
    reg, den = bundle["registry"], bundle["den"]
    N = C.denominator(den, "active")

    shifts, notes = _admin_shift(reg)
    reg_ii = reg.copy()
    for j, s in shifts.items():
        if s:
            sel = ((reg_ii["jurisdiction"] == j)
                   & reg_ii["date_semantics"].isin(ADMIN_SEMANTICS))
            reg_ii.loc[sel, "event_date"] = (reg_ii.loc[sel, "event_date"]
                                             - pd.Timedelta(days=s))

    treat = {
        "i_as_recorded": _counts(reg, C.W0, C.W1),
        "ii_admin_lag": _counts(reg_ii, C.W0, C.W1),
        "iii_widened": _counts(reg, *WIDE),
        "iv_narrowed": _counts(reg, *NARROW_W),
    }
    base = treat["i_as_recorded"]
    mat = pd.DataFrame(treat)
    S, n_sens = {}, 0
    for j in C.REGIMES:
        b = float(base[j])
        if b == 0:
            S[j] = None
            continue
        s = (float(mat.loc[j].max()) - float(mat.loc[j].min())) / b
        S[j] = round(s, 4)
        if s >= 0.25:
            n_sens += 1

    inc_base = (base.astype(float) / N).values
    taus = {}
    for k, v in treat.items():
        if k == "i_as_recorded":
            continue
        taus[k] = round(float(C.kendall_tau_b(inc_base,
                                              (v.astype(float) / N).values)), 4)
    min_tau_rank = min(taus.values())

    overturned = (n_sens < 3) or (min_tau_rank == 1.00)
    weakened = (n_sens in (3, 4)) and (min_tau_rank >= 0.87)
    return {"attack": "A6", "claim": "K6", "date_basis": DATE_BASIS,
            "counts": {k: {j: int(v[j]) for j in C.REGIMES}
                       for k, v in treat.items()},
            "admin_shift_days": shifts, "admin_shift_notes": notes,
            "S_j": S, "n_sensitive": n_sens,
            "tau_rank_vs_as_recorded": taus,
            "min_tau_rank": min_tau_rank,
            "verdict": C.verdict_from(overturned, weakened)}


# ------------------------------------------------------------- controls -----
def control_claim_false(bundle: dict) -> dict:
    """Every row same semantics and same date."""
    b = {k: (v.copy() if isinstance(v, pd.DataFrame) else v)
         for k, v in bundle.items()}
    reg = b["registry"]
    reg["date_semantics"] = "failure date"
    reg["event_date"] = pd.Timestamp("2021-12-01")
    b["registry"] = reg
    return b


def control_claim_true(bundle: dict) -> dict:
    """Shift every NL, ES and CZ event_date forward by 120 days."""
    b = {k: (v.copy() if isinstance(v, pd.DataFrame) else v)
         for k, v in bundle.items()}
    reg = b["registry"]
    sel = reg["jurisdiction"].isin(["NL", "ES", "CZ"]) & reg["event_date"].notna()
    reg.loc[sel, "event_date"] = reg.loc[sel, "event_date"] + pd.Timedelta(days=120)
    b["registry"] = reg
    return b
