"""UK-33 adversarial protocol v2: shared machinery for attacks A1 to A6.

Public data only. Deterministic. SEED = 0 is set but no stochastic operation is
performed anywhere: every permutation reference distribution is exhaustive over
the 720 assignments of six regime labels.

Nothing in this module hard-codes a candidate list. Every grid dimension is read
at runtime from the distinct values present in the processed CSVs.
"""
from __future__ import annotations

import itertools
import json
import math
import re
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

ROOT = Path(__file__).resolve().parents[2]
PROC = ROOT / "data" / "processed"
RAW = ROOT / "data" / "raw"
RESULTS = ROOT / "results"

# Crisis window, binding on every attack (register, Part 3 common conventions).
W0 = pd.Timestamp("2021-09-01")
W1 = pd.Timestamp("2022-06-30")

# The six census regimes. Fixed by the SPEC's design, not by any attack.
REGIMES = ["CZ", "DE", "ES", "FR", "GB", "NL"]  # alphabetical order


# --------------------------------------------------------------- loaders ----
def load_bundle() -> dict:
    reg = pd.read_csv(PROC / "registry_g1.csv")
    reg["event_date"] = pd.to_datetime(reg["event_date"], errors="coerce")
    den = pd.read_csv(PROC / "denominators.csv")
    exp = pd.read_csv(PROC / "exposure_g1.csv")
    rgc = pd.read_csv(PROC / "regime_coding.csv")
    return {"registry": reg, "den": den, "exp": exp, "regime": rgc}


# ---------------------------------------------- event definition mapping ----
# The register requires narrow/broad membership to be produced by an explicit
# printed rule over the distinct event_type values, never by a hand-written
# list of jurisdictions. The rule:
#
#   BROAD  = every distinct event_type in the registry. All record an
#            involuntary supplier exit under an authority's action or a court's.
#   NARROW = the subset that terminates the supplier's authorisation or its
#            supply relationship, so the customers must be reassigned to
#            another supplier (SoLR / DPI / secours / Ersatzversorgung /
#            vangnetregeling). Excluded from NARROW are the event types under
#            which the authorisation and the supply relationship continue:
#            an insolvency filing on its own, and a special administration
#            in which the licensed entity keeps supplying.
#
# Operationalised mechanically: an event_type is NARROW unless its token set
# is a subset of the "authorisation continues" markers below.
CONTINUES_MARKERS = {"insolvency", "special", "administration"}


def event_definition_map(reg: pd.DataFrame) -> dict:
    """Return {event_type: {'narrow': bool, 'broad': bool}} for every distinct
    event_type present, computed by the printed rule above."""
    out = {}
    for et in sorted(reg["event_type"].dropna().unique()):
        toks = set(re.split(r"[^A-Za-z]+", et.lower())) - {""}
        continues = toks.issubset(CONTINUES_MARKERS)
        out[et] = {"narrow": not continues, "broad": True}
    return out


# ------------------------------------------------------- confidence order ---
# Total order printed by the attack, derived from the distinct values present.
# owned_census is the strongest grade on record and press the weakest; the
# intermediate grades are ordered by whether the row rests on a statutory
# register, an official gazette, an official list, or a regulator news item.
CONF_RANK_RULE = [
    "owned_census",          # 0 strongest: owned licence-level census
    "register",              # 1 statutory register, live
    "register_snapshot",     # 2 statutory register, archived snapshot
    "gazette",               # 3 official gazette order
    "official_list+press",   # 4 official list corroborated by press
    "regulator_news",        # 5 regulator news item
    "press",                 # 6 weakest: press compilation only
]


def confidence_order(reg: pd.DataFrame) -> list:
    """Distinct confidence values present, in the printed total order."""
    present = set(reg["confidence"].dropna().unique())
    ordered = [c for c in CONF_RANK_RULE if c in present]
    missing = sorted(present - set(ordered))
    if missing:
        raise ValueError(f"confidence grades not in printed order: {missing}")
    return ordered


# ------------------------------------------------------------- statistics ---
def kendall_tau_b(x, y) -> float:
    """Kendall tau-b, computed directly so ties are handled explicitly."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    n = len(x)
    C = D = tx = ty = 0
    for i, j in itertools.combinations(range(n), 2):
        dx = x[i] - x[j]
        dy = y[i] - y[j]
        if dx == 0 and dy == 0:
            tx += 1
            ty += 1
        elif dx == 0:
            tx += 1
        elif dy == 0:
            ty += 1
        elif dx * dy > 0:
            C += 1
        else:
            D += 1
    n0 = n * (n - 1) / 2
    denom = math.sqrt((n0 - tx) * (n0 - ty))
    if denom == 0:
        return float("nan")
    return (C - D) / denom


def exact_perm_p_upper(x, y) -> float:
    """One-sided exact permutation p (upper tail) over all 720 assignments of
    the six y labels to the six x values. Exhaustive, so deterministic."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    obs = kendall_tau_b(x, y)
    if math.isnan(obs):
        return float("nan")
    hits = tot = 0
    for perm in itertools.permutations(range(len(y))):
        t = kendall_tau_b(x, y[list(perm)])
        tot += 1
        if not math.isnan(t) and t >= obs - 1e-12:
            hits += 1
    return hits / tot


# ----------------------------------------------------------- name matching --
LEGAL_FORMS = {
    "bv", "nv", "sas", "sa", "sl", "sarl", "gmbh", "ag", "kg", "sro",
    "s r o", "as", "a s", "ltd", "plc", "limited", "energie", "energy",
}
# Multi-token forms in the set, longest first.
MULTI_FORMS = [tuple(f.split()) for f in LEGAL_FORMS if " " in f]
MULTI_FORMS.sort(key=len, reverse=True)
SINGLE_FORMS = {f for f in LEGAL_FORMS if " " not in f}


def norm_name(s: str) -> str:
    """NFKD accent strip, casefold, remove punctuation, strip trailing legal
    forms, collapse whitespace. Trailing forms are stripped repeatedly: the
    register's wording is 'remove trailing legal forms', plural, and a single
    pass would leave 'welkom energie' against 'welkom' on the two sides of the
    same name. The rule is applied identically to both sides."""
    s = unicodedata.normalize("NFKD", str(s))
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.casefold()
    s = re.sub(r"[^\w\s]", "", s)          # punctuation deleted, B.V. -> bv
    toks = [t for t in s.split() if t]
    changed = True
    while changed and toks:
        changed = False
        for mf in MULTI_FORMS:
            k = len(mf)
            if len(toks) > k and tuple(toks[-k:]) == mf:
                toks = toks[:-k]
                changed = True
                break
        if changed:
            continue
        if len(toks) > 1 and toks[-1] in SINGLE_FORMS:
            toks = toks[:-1]
            changed = True
    return " ".join(toks)


# ----------------------------------------------------------- incidence ------
def crisis_rows(reg: pd.DataFrame, date_basis: str = "as_recorded") -> pd.DataFrame:
    """Rows falling in the crisis window under the given date basis.

    as_recorded  : dated rows with W0 <= event_date <= W1.
    undated_in   : as_recorded plus rows with no event_date whose
                   date_semantics states the event falls in the crisis window.
    """
    dated = reg["event_date"].notna()
    inwin = dated & (reg["event_date"] >= W0) & (reg["event_date"] <= W1)
    if date_basis == "as_recorded":
        return reg[inwin]
    if date_basis == "undated_in":
        undated = (~dated) & reg["date_semantics"].astype(str).str.contains(
            "window", case=False, na=False)
        return reg[inwin | undated]
    raise ValueError(date_basis)


def failure_counts(reg: pd.DataFrame, *, event_def: str, date_basis: str,
                   fuel: str = "any", conf_floor: str | None = None,
                   conf_order: list | None = None,
                   regimes: list | None = None) -> pd.Series:
    """Per-regime crisis-window failure count under one specification cell."""
    regimes = regimes or REGIMES
    emap = event_definition_map(reg)
    rows = crisis_rows(reg, date_basis)
    keep = rows["event_type"].map(lambda e: emap.get(e, {}).get(event_def, False))
    rows = rows[keep]
    if fuel != "any":
        rows = rows[rows["fuel"] == fuel]
    if conf_floor is not None:
        order = conf_order or confidence_order(reg)
        maxrank = order.index(conf_floor)
        rk = rows["confidence"].map({c: i for i, c in enumerate(order)})
        rows = rows[rk <= maxrank]
    c = rows[rows["jurisdiction"].isin(regimes)].groupby("jurisdiction").size()
    return c.reindex(regimes).fillna(0).astype(int)


def denominator(den: pd.DataFrame, definition: str,
                regimes: list | None = None) -> pd.Series:
    regimes = regimes or REGIMES
    s = den[den["definition"] == definition].set_index("jurisdiction")["value"]
    return s.reindex(regimes).astype(float)


def exposure(exp: pd.DataFrame, col: str = "momentum_gap_lag",
             regimes: list | None = None) -> pd.Series:
    regimes = regimes or REGIMES
    return exp.set_index("jurisdiction")[col].reindex(regimes).astype(float)


def dump(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, default=str), encoding="utf-8")


def verdict_from(overturned: bool, weakened: bool) -> str:
    if overturned:
        return "OVERTURNED"
    if weakened:
        return "WEAKENED"
    return "SURVIVES"
