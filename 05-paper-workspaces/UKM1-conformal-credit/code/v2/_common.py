"""Shared helpers for the UK-M1 protocol-v2 attack runs.

Panel loading, derived candidate spaces (never typed out), and verdict helpers.
Reuses the shared conformal machinery the paper itself uses.
"""
from __future__ import annotations

import glob
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
            "Portfolio/Summer 2026 Research")
SHARED = ROOT / "05-paper-workspaces/_shared-credit-data"
PAPER = ROOT / "05-paper-workspaces/UKM1-conformal-credit"
PARTS = SHARED / "data/processed/freddie_sample_parts"
SCRATCH = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-"
               "MacBook-Air-Portfolio-Summer-2026-Research/"
               "a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/ukm1v2")
SCRATCH.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(SHARED / "code"))
import conformal as cp        # noqa: E402
import metrics as mx          # noqa: E402

SEED = 0
FEATURES = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
            "original_dti", "original_upb", "original_ltv",
            "original_interest_rate", "original_loan_term", "number_of_borrowers"]
KEEP = FEATURES + ["default", "date", "regime", "orig_year", "orig_quarter",
                   "default_period"]


# --------------------------------------------------------------------------- #
# Derived candidate spaces: read off artefacts, never transcribed              #
# --------------------------------------------------------------------------- #
def derive_scores() -> list[str]:
    """Nonconformity scores the shared conformal module exposes, by reflection."""
    names = sorted({n[1:].split("_")[0] for n in dir(cp)
                    if n.startswith("_") and n.endswith("_true_scores")})
    return names


def derive_alphas() -> list[float]:
    """Alpha levels the paper's own pipeline exposes, read from its source."""
    vals: set[float] = set()
    pat = re.compile(r"for alpha in \(([^)]*)\)")
    for p in sorted((PAPER / "code").glob("run_*.py")):
        for m in pat.finditer(p.read_text()):
            for tok in m.group(1).split(","):
                tok = tok.strip()
                try:
                    vals.add(float(tok))
                except ValueError:
                    pass
    return sorted(vals)


def derive_horizons() -> list[int]:
    """Fixed MONTH horizons the paper's own cross-sectional pipeline computes,
    read from its source. Annual survival periods (``run_survival*``) are a
    different unit and are excluded by the month test."""
    vals: set[int] = set()
    for p in sorted((PAPER / "code").glob("run_*.py")):
        t = p.read_text()
        for m in re.finditer(r"^H = (\d+)\s*(?:#.*)?$", t, re.M):
            v = int(m.group(1))
            if "month" in t.lower().split("H = ")[0][-400:] or v >= 12:
                vals.add(v)
        for m in re.finditer(r"for H in \(([^)]*)\)", t):
            for tok in m.group(1).split(","):
                tok = tok.strip()
                if tok.isdigit() and int(tok) >= 12:
                    vals.add(int(tok))
    return sorted(v for v in vals if v >= 12)


def derive_part_files() -> list[Path]:
    return sorted(PARTS.glob("*.parquet"))


# --------------------------------------------------------------------------- #
# Panel                                                                        #
# --------------------------------------------------------------------------- #
def yyyymm_diff(a, b):
    a = pd.to_numeric(a, errors="coerce")
    b = pd.to_numeric(b, errors="coerce")
    return (a // 100 - b // 100) * 12 + (a % 100 - b % 100)


def add_months(yyyymm: int, delta: int) -> int:
    m = (yyyymm // 100) * 12 + (yyyymm % 100) - 1 + delta
    return (m // 12) * 100 + (m % 12) + 1


_PANEL = {}


def load_panel() -> pd.DataFrame:
    """The shared Freddie sample panel, cached to scratchpad for rerun speed."""
    if "df" in _PANEL:
        return _PANEL["df"]
    cache = SCRATCH / "panel.parquet"
    if cache.exists():
        df = pd.read_parquet(cache)
    else:
        df = pd.concat([pd.read_parquet(p, columns=KEEP) for p in derive_part_files()],
                       ignore_index=True)
        df.to_parquet(cache, index=False)
    df["reg"] = df["regime"].astype(str)
    df["mtd"] = yyyymm_diff(df["default_period"], df["date"])
    _PANEL["df"] = df
    return df


def label_at(df: pd.DataFrame, H: int) -> pd.Series:
    return ((df["default"] == 1) & (df["mtd"] >= 0) & (df["mtd"] <= H)).astype(int)


def observed_cutoff(H: int, latest: int = 202509) -> int:
    return add_months(latest, -H)


# --------------------------------------------------------------------------- #
# Conformal helpers, same construction as the paper's pipeline                 #
# --------------------------------------------------------------------------- #
def per_class_qhat(P_cal, y_cal, alpha, score="lac", rng=None):
    if score == "lac":
        return {k: cp.conformal_quantile(1.0 - P_cal[y_cal == k, k], alpha) for k in (0, 1)}
    q = {}
    for k in (0, 1):
        m = y_cal == k
        s = cp._aps_true_scores(P_cal[m], y_cal[m], rng or np.random.default_rng(SEED))
        q[k] = cp.conformal_quantile(s, alpha)
    return q


def cc_set(Pt, qk):
    S = np.zeros_like(Pt, bool)
    for k in (0, 1):
        S[:, k] = (1.0 - Pt[:, k]) <= qk[k]
    return S


def split_qhat(P_cal, y_cal, alpha, score="lac", rng=None):
    if score == "lac":
        s = cp._lac_true_scores(P_cal, y_cal)
    else:
        s = cp._aps_true_scores(P_cal, y_cal, rng or np.random.default_rng(SEED))
    return cp.conformal_quantile(s, alpha)


def split_set(P_t, qhat, score="lac", rng=None):
    if score == "lac":
        return cp._lac_membership(P_t, qhat)
    return cp._aps_membership(P_t, qhat, rng or np.random.default_rng(SEED))


def wilson(k: int, n: int, z: float = 1.96):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return float((c - h) / d), float((c + h) / d)


def worst(verdicts: list[str]) -> str:
    order = {"OVERTURNED": 3, "WEAKENED": 2, "SURVIVES": 1}
    return max(verdicts, key=lambda v: order[v])


def dump(name: str, obj) -> None:
    (SCRATCH / f"{name}.json").write_text(json.dumps(obj, indent=2, default=float))
