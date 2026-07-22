"""UK-19 shared constants and helpers. Deterministic; SEED=0 everywhere."""

import os

import numpy as np
import pandas as pd

SEED = 0

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, "data", "raw")
INTERIM = os.path.join(BASE, "data", "interim")
RESULTS = os.path.join(BASE, "results")
for _d in (INTERIM, RESULTS):
    os.makedirs(_d, exist_ok=True)

# tag -> (tr_cre relative path, tr_oth relative path, item prefix)
VINTAGES = [
    ("TE2020A", "TE2020_autumn/tr_cre_2.csv", "TE2020_autumn/tr_oth_2.csv", "20"),
    ("TE2021", "TE2021/tr_cre.csv", "TE2021/tr_oth.csv", "21"),
    ("TE2022", "TE2022/tr_cre.csv", "TE2022/tr_oth.csv", "22"),
    ("TE2023", "TE2023/tr_cre.csv", "TE2023/tr_oth.csv", "23"),
    ("TE2024", "TE2024/tr_cre.csv", "TE2024/tr_oth.csv", "24"),
    ("TE2025", "TE2025/tr_cre.csv", "TE2025/tr_oth.csv", "25"),
]

# ---- item suffixes (last five digits; the SDD concordance keeps these stable
# ---- across every exercise from TR2019 onwards, audited in 01_ingest.py)
OTH_ITEMS = {
    "21019": "gca_loans_ac",          # GCA financial assets at amortised cost, loans and advances
    "21029": "imp_loans_ac",          # accumulated impairment, same
    "21017": "gca_loans_fvoci",       # GCA FVOCI loans and advances
    "21027": "imp_loans_fvoci",       # accumulated impairment, FVOCI loans
    "21018": "gca_debtsec_ac",        # GCA amortised-cost debt securities
    "21006": "fin_assets_ac_total",   # financial assets at amortised cost (carrying)
    "21010": "total_assets",
    "20102": "cet1_capital",
    "20138": "trea",
    "20140": "cet1_ratio_trans",
    "20146": "cet1_ratio_fl",
    "20147": "cet1_ifrs9_adj",
    "20326": "pl_impairment_ac",      # P&L impairment on financial assets at amortised cost
    "20335": "pl_profit_year",
    "20905": "leverage_ratio_trans",
}

CRE_ITEMS = {
    "20603": "npe_loans_total",       # GCA loans and advances, bank total, by Perf_Status
    "20605": "npe_loans_byexp",       # same, by exposure class
    "20613": "imp_loans_total",       # impairment on loans and advances, by Perf_Status
    "20703": "forb_loans_total",      # forborne loans and advances GCA
    "21301": "nace_loans",            # GCA loans to non-financial corporations by NACE
    "20502": "orig_exp_byctry",       # original exposure by country x exposure class x SA/IRB
}

# Perf_Status codes (TR_Metadata "Perf_status" sheet)
PS_TOTAL = "0"
PS_PERFORMING = "1"
PS_PERF_STAGE2 = "12"
PS_NONPERF = "2"
PS_NP_STAGE2 = "222"
PS_NP_STAGE3 = "23"
PS_PASTDUE_30_90 = "3"
PS_NP_DEFAULTED = "4"

# Exposure classes present on item *20605 (loans and advances by exposure class).
# 101/102/201/202/301/401 partition the book; 311/312/431/432 are "of which" legs.
EXP_TOP = ["101", "102", "201", "202", "301", "401"]
EXP_OFWHICH = ["311", "312", "431", "432"]
EXP_LABELS = {
    "101": "central_banks", "102": "general_governments", "201": "credit_institutions",
    "202": "other_financial_corps", "301": "nfc", "311": "nfc_sme", "312": "nfc_cre",
    "401": "households", "431": "hh_rre", "432": "hh_consumer",
}
# Counterparties that carry near-zero credit risk and mechanically dilute a
# stage-2 share computed on the whole loans-and-advances denominator.
EXP_DILUTIVE = ["101", "102", "201", "202"]
EXP_CORE = ["301", "401"]

NACE_LABELS = {
    "1": "A_agriculture", "2": "B_mining", "3": "C_manufacturing", "4": "D_energy",
    "5": "E_water", "6": "F_construction", "7": "G_trade", "8": "H_transport",
    "9": "I_accommodation", "10": "J_info_comm", "11": "K_financial",
    "12": "L_real_estate", "13": "M_professional", "14": "N_admin_support",
    "15": "O_public_admin", "16": "P_education", "17": "Q_health",
    "18": "R_arts", "19": "S_other",
}

# Regime windows, fixed ex ante from the SPEC (RQ3). Reference-date based.
REGIMES = {
    "covid": ["202003", "202006", "202009", "202012", "202103", "202106"],
    "reopening": ["202109", "202112", "202203"],
    "rate_shock": ["202206", "202209", "202212", "202303"],
    "bank_stress_2023": ["202306", "202309", "202312"],
    "post": ["202403", "202406", "202409", "202412", "202503", "202506"],
}


def read_eba_csv(path, usecols=None):
    """Read an EBA transparency CSV, tolerating mixed encodings across vintages."""
    last = None
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            return pd.read_csv(path, dtype=str, encoding=enc, usecols=usecols)
        except UnicodeDecodeError as e:
            last = e
            continue
    raise last


def qshift(period, k):
    """Shift a YYYYMM quarter-end period string by k quarters."""
    y, m = int(period[:4]), int(period[4:])
    idx = y * 4 + (m // 3 - 1) + k
    return f"{idx // 4}{(idx % 4 + 1) * 3:02d}"


def qindex(period):
    y, m = int(period[:4]), int(period[4:])
    return y * 4 + (m // 3 - 1)


def regime_of(period):
    for r, ps in REGIMES.items():
        if period in ps:
            return r
    return "unassigned"


def wls_r2(y, X, w=None):
    """OLS/WLS R-squared and adjusted R-squared for a design matrix with intercept."""
    y = np.asarray(y, dtype=float)
    X = np.asarray(X, dtype=float)
    n, k = X.shape
    if w is None:
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        resid = y - X @ beta
        sse = float(resid @ resid)
        sst = float(((y - y.mean()) ** 2).sum())
    else:
        w = np.asarray(w, dtype=float)
        sw = np.sqrt(w)
        beta, *_ = np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None)
        resid = y - X @ beta
        sse = float((w * resid ** 2).sum())
        ybar = float((w * y).sum() / w.sum())
        sst = float((w * (y - ybar) ** 2).sum())
    rank = int(np.linalg.matrix_rank(X))
    r2 = 1.0 - sse / sst
    adj = 1.0 - (1.0 - r2) * (n - 1) / max(n - rank, 1)
    return {"r2": r2, "adj_r2": adj, "sse": sse, "sst": sst, "n": n, "rank": rank}


def dummies(series, drop_first=True):
    d = pd.get_dummies(series.astype(str), prefix=str(series.name), drop_first=drop_first)
    return d.astype(float)
