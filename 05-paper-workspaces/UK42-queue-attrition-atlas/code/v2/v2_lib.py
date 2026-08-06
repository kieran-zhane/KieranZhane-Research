"""UK-42 adversarial protocol v2: shared helpers for the five registered attacks.

SEED=0, deterministic, no randomness outside numpy default_rng(0).
Loaders return the registers as delivered. Nothing here computes a verdict;
verdicts live in the attack scripts beside the registered thresholds.
"""
from __future__ import annotations

import ast
import json
import math
import re
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces")
HERE = WS / "UK42-queue-attrition-atlas"
PROC = HERE / "data" / "processed"
RES = HERE / "results"
V2 = RES / "v2"
CODE = HERE / "code"
UK22 = WS / "UK22-zombie-queue" / "data" / "processed"
V2.mkdir(parents=True, exist_ok=True)

Z95 = 1.959963984540054
US_DOCUMENTED = {"withdrawn", "operational", "active", "suspended"}
US_RESIDUAL = {"unknown", "nan", "None", ""}
LEXICON = ["withdraw", "terminat", "cancel", "laps", "remov", "expire",
           "relinquish", "surrender", "revoke"]


def wilson(k, n, z=Z95):
    """Wilson score 95 per cent interval, returns (p, lo, hi) unrounded."""
    if n == 0:
        return (float("nan"), float("nan"), float("nan"))
    p = k / n
    d = 1.0 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = (z / d) * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (p, max(0.0, c - h), min(1.0, c + h))


def load_us_cohort():
    """US 2000-2020 Generation entry cohort, as persisted by 01_us_panel.py."""
    us = pd.read_parquet(PROC / "us_events.parquet")
    coh = us[(us["q_year"] >= 2000) & (us["q_year"] <= 2020)].copy()
    return coh.reset_index(drop=True)


def load_us_full():
    return pd.read_parquet(PROC / "us_events.parquet")


def load_gb():
    return pd.read_parquet(UK22 / "tec_panel.parquet")


def load_ie():
    return pd.read_csv(PROC / "ie_ecp22_status.csv")


def pipeline_constant(name, script="01_us_panel.py"):
    """Read a list constant out of the panel builder, so grid dimensions are
    discovered by inspecting the code rather than written out by hand."""
    src = (CODE / script).read_text()
    m = re.search(name + r"\s*=\s*(\[[^\]]*\])", src)
    if not m:
        raise KeyError(name)
    return ast.literal_eval(m.group(1))


def string_columns(df):
    return [c for c in df.columns
            if pd.api.types.is_string_dtype(df[c]) or df[c].dtype == object]


def r4(x):
    try:
        return round(float(x), 4)
    except (TypeError, ValueError):
        return None


def jdump(obj, path):
    with open(path, "w") as f:
        json.dump(obj, f, indent=2, default=str)
    print("written:", path)


def rng():
    return np.random.default_rng(SEED)
