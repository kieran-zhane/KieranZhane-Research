"""UK-7 protocol v2 attacks: shared loaders.

House rules: shared venv, SEED=0, public data only, real computed numbers only.
Reads data/raw and data/processed from the paper's own pipeline so that what is
tested is the paper as it stands.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
ANL = PROC / "analysis"
RES = ROOT / "results"
ATT = ROOT / "attacks"

SNAPSHOT = pd.Timestamp("2026-07-16")

# The paper's own AR3 project table (code/03_analysis.py AR3_PROJECTS), reused
# unchanged so the attacks test the pipeline as it stands.
AR3_PROJECTS = {
    "Sofia": dict(strike_2012=39.650, delivery_year=2023, contract_MW=1400.0,
                  nameplate_MW=1400.0, repd_status="Under Construction"),
    "Dogger Bank A": dict(strike_2012=39.650, delivery_year=2023, contract_MW=1200.0,
                          nameplate_MW=1200.0, repd_status="Under Construction"),
    "Dogger Bank B": dict(strike_2012=41.611, delivery_year=2024, contract_MW=1200.0,
                          nameplate_MW=1200.0, repd_status="Under Construction"),
    "Seagreen": dict(strike_2012=41.611, delivery_year=2024, contract_MW=454.0,
                     nameplate_MW=1075.0, repd_status="Operational"),
}
DEFLATOR_2024_TO_2012 = (65.45 / 91.20 + 64.23 / 89.49) / 2.0  # 0.717694


def load_b1610() -> pd.DataFrame:
    b = pd.read_csv(RAW / "elexon_b1610_ar3.csv", parse_dates=["settlementDate"])
    b["q"] = pd.to_numeric(b["quantity"], errors="coerce")
    b = b.dropna(subset=["q"])
    b["hour_idx"] = ((b["settlementPeriod"] - 1) // 2) + 1
    return b


def load_settlement() -> pd.DataFrame:
    return pd.read_csv(RAW / "lccc_actual_cfd_generation.csv",
                       parse_dates=["Settlement_Date"])


def load_register() -> pd.DataFrame:
    return pd.read_csv(RAW / "lccc_cfd_contract_portfolio_status.csv")


def load_imrp_sp() -> pd.DataFrame:
    return pd.read_parquet(PROC / "imrp_sp.parquet")


def load_mid_sp() -> pd.DataFrame:
    return pd.read_parquet(PROC / "mid_sp.parquet")


def load_indexation() -> pd.DataFrame:
    return pd.read_parquet(PROC / "indexation_path.parquet")


def load_bmu_registry() -> pd.DataFrame:
    bm = pd.json_normalize(json.load(open(RAW / "elexon_bmunits_all.json")))
    bm["gc"] = pd.to_numeric(bm["generationCapacity"], errors="coerce")
    return bm


def hours_in_year(y: int) -> int:
    return 8784 if y % 4 == 0 else 8760


def jdump(obj):
    """JSON-safe conversion of numpy scalars."""
    if isinstance(obj, dict):
        return {str(k): jdump(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [jdump(v) for v in obj]
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.floating,)):
        return float(obj)
    if isinstance(obj, (np.bool_,)):
        return bool(obj)
    if isinstance(obj, (pd.Timestamp,)):
        return str(obj.date())
    return obj
