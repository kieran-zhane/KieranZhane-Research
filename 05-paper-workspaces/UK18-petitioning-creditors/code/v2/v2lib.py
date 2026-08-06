#!/usr/bin/env python3
"""UK-18 protocol v2 reverification: shared helpers.

Reuses the paper's own estimators from code/uk18lib.py wherever the register
calls for the paper as it stands. Nothing here alters a falsification
condition; the conditions live in the attack scripts beside the numbers.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
import uk18lib as L  # noqa: E402

PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
SHARED = ROOT.parents[0] / "_shared-infrastructure"
SCRATCH = Path("/private/tmp/claude-501/"
               "-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-"
               "Portfolio-Summer-2026-Research/"
               "a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/uk18v2")
SEED = 0
YEARS = ["2022", "2023", "2024", "2025", "2026"]
RESIDUAL = "other_trade_landlord_individual"


def load_census() -> pd.DataFrame:
    return pd.read_parquet(PROC / "census_petitions.parquet")


def load_labelled(core_only: bool = True, parsed_only: bool = True) -> pd.DataFrame:
    lab = pd.read_parquet(PROC / "labelled_sample.parquet")
    if core_only:
        lab = lab[~lab.stratum.str.contains("backfill")].copy()
    if parsed_only:
        lab = lab[lab.pet_v2.notna()].copy()
    return lab


# --------------------------------------------------------------- estimators
def pool_share(lab: pd.DataFrame, col: str) -> tuple[int, int]:
    """Unweighted in-window pool: (k, n)."""
    return int(lab[col].sum()), int(len(lab))


def strat_cells(lab: pd.DataFrame, cen: pd.DataFrame, by: str, col: str):
    """(N_h, k_h, n_h) cells for stratifier `by` ('year' or 'template')."""
    N = cen[by].value_counts()
    cells = []
    for h in sorted(N.index):
        g = lab[lab[by] == h]
        cells.append((int(N[h]), int(g[col].sum()), int(len(g))))
    return cells


def strat_point(cells) -> float:
    N = sum(c[0] for c in cells)
    return sum((c[0] / N) * (c[1] / c[2]) for c in cells if c[2] > 0)


def strat_se(cells) -> float:
    """Design SE, identical formula to uk18lib.strat_estimate."""
    return L.strat_estimate(cells)[1]


def wilson_pair(k, n, z=1.96):
    return L.wilson(k, n, z)


# ---------------------------------------------------- rate-homogeneity band
def homogeneity_band(cen_sub: pd.DataFrame, lab: pd.DataFrame, col: str):
    """Pooled Wilson box over all nine template strata, mapped onto the census
    template mix of `cen_sub`. Returns (point, band_lo, band_hi)."""
    mix = cen_sub.template.value_counts(normalize=True)
    pt = lo = hi = 0.0
    for t, w in mix.items():
        g = lab[lab.template == t]
        if len(g) == 0:            # no labelled notice: Manski, 0 to 1
            lo += 0.0
            hi += w
            continue
        k, n = int(g[col].sum()), int(len(g))
        wl, wh = L.wilson(k, n)
        pt += w * (k / n)
        lo += w * wl
        hi += w * wh
    return pt, lo, hi


# ------------------------------------------------------------ delta method
def ratio_delta_lo(p1, p2, v1, v2, cov, z=1.96):
    """2.5th percentile of R = p1/p2 by the delta method on log R."""
    if p1 <= 0 or p2 <= 0:
        return 0.0
    var_log = v1 / p1 ** 2 + v2 / p2 ** 2 - 2 * cov / (p1 * p2)
    var_log = max(var_log, 0.0)
    return float((p1 / p2) * np.exp(-z * np.sqrt(var_log)))


def multinomial_cells(lab, cen, by, c1, c2):
    """Per-stratum (W, p1, p2, n) for a two-category multinomial."""
    N = cen[by].value_counts()
    tot = int(N.sum())
    out = []
    for h in sorted(N.index):
        g = lab[lab[by] == h]
        n = int(len(g))
        if n == 0:
            continue
        out.append((int(N[h]) / tot, float(g[c1].mean()), float(g[c2].mean()), n,
                    int(N[h])))
    return out


def strat_multinomial_moments(cells):
    """Point estimates and design (co)variances for two shares under
    stratified sampling with finite-population correction, matching the
    Agresti-Coull-floored within-stratum variance of uk18lib.strat_estimate."""
    p1 = p2 = v1 = v2 = cov = 0.0
    for W, a, b, n, N_h in cells:
        fpc = max(0.0, 1.0 - n / N_h) if N_h > 1 else 0.0
        p1 += W * a
        p2 += W * b
        a_ac = (a * n + 2) / (n + 4)
        b_ac = (b * n + 2) / (n + 4)
        v1 += W ** 2 * fpc * a_ac * (1 - a_ac) / n
        v2 += W ** 2 * fpc * b_ac * (1 - b_ac) / n
        cov += W ** 2 * fpc * (-a_ac * b_ac) / n
    return p1, p2, v1, v2, cov


# ------------------------------------------------------------ name matching
def norm_name(s) -> str:
    return L.norm_coname(s)


TOKEN_STRIP = re.compile(r"[^A-Z0-9 ]")
SUFFIX = re.compile(r"\b(LIMITED|LTD|PLC|LLP|LP|COMPANY|CO|THE|AND|GROUP|UK|"
                    r"HOLDINGS|SERVICES)\b")


def norm_pet(s) -> str:
    """Normalise a petitioner string for register matching."""
    s = re.sub(r"&amp;", "&", str(s)).upper()
    s = re.sub(r"\s+", " ", s).strip()
    return s


def key_pet(s) -> str:
    return L.norm_coname(s)


def tokens(s) -> list[str]:
    s = TOKEN_STRIP.sub(" ", re.sub(r"&amp;", "&", str(s)).upper())
    return [t for t in s.split() if len(t) >= 3 and not SUFFIX.fullmatch(t)]


def rng(seed=SEED):
    return np.random.default_rng(seed)
