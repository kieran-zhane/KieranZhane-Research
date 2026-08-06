"""UK-22 protocol-v2 reverification: shared detector engine.

Rebuilds the group-affiliation detector of code/02_build_panel.py as an explicit
parametric family so the candidate space can be enumerated programmatically:

  D1 K          address concentration cap (n_at_addr <= K)
  D2 stem_on    name-stem signal on or off
  D3 stem_hi    stem frequency upper bound
  D4 stem_lo    stem frequency lower bound
  D5 L1, L2     first-stem and joint-stem minimum character lengths
  D6 bigset     membership of the capitalised-evidence set big()

The pipeline's published detectors are grid points of this family:
  strict  = (K=50,  stem off, base big set)
  primary = (K=50,  stem on, lo=2, hi=500, L1=3, L2=8, base big set)
  maximal = (K=inf, stem on, lo=2, hi=500, L1=3, L2=8, base big set)

Deterministic, SEED=0, no network, no pip installs.
"""
from __future__ import annotations

import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, CODE)

from common import (AS_AT, BIG_ACCOUNTS, CH_PARQUET, PROC, RAW, RESULTS,  # noqa: E402
                    SEED, THIN, TIER_A, addr_key, norm_series)

V2DIR = HERE
CACHE = os.path.join(PROC, "v2_dev_detector_inputs.parquet")

GROUP_EVIDENCE = {"GROUP", "AUDIT EXEMPTION SUBSIDIARY"}

# D6: the capitalised-evidence set, base plus the three registered extensions.
BIGSETS = {
    "base": frozenset(BIG_ACCOUNTS),
    "plus_tef": frozenset(BIG_ACCOUNTS | {"TOTAL EXEMPTION FULL"}),
    "plus_small": frozenset(BIG_ACCOUNTS | {"SMALL"}),
    "plus_both": frozenset(BIG_ACCOUNTS | {"TOTAL EXEMPTION FULL", "SMALL"}),
}

# Registered grid values (a floor; every dimension the code exposes is present).
D1_K = [10, 20, 50, 100, 250, 1000, 10 ** 4, 10 ** 5, np.inf]
D2_STEM = [True, False]
D3_HI = [100, 500, 2000, 10 ** 4, np.inf]
D4_LO = [2, 3, 5]
D5_LEN = [(a, b) for a in (3, 4, 5) for b in (6, 8, 10)]
D6_BIG = list(BIGSETS)

PRIMARY = dict(K=50, stem_on=True, lo=2, hi=500, L1=3, L2=8, bigset="base")
MAXIMAL = dict(K=np.inf, stem_on=True, lo=2, hi=500, L1=3, L2=8, bigset="base")
STRICT = dict(K=50, stem_on=False, lo=2, hi=500, L1=3, L2=8, bigset="base")


# ---------------------------------------------------------------------------
# Build the per-developer detector inputs from the whole Companies House register
# ---------------------------------------------------------------------------
def build_dev_inputs(force: bool = False) -> pd.DataFrame:
    """One row per normalised company name, carrying every quantity the
    detector reads, for all four candidate big() sets."""
    if os.path.exists(CACHE) and not force:
        return pd.read_parquet(CACHE)

    ch = pd.read_parquet(CH_PARQUET, columns=[
        "company_name", "company_number", "company_status", "company_category",
        "incorporation_date", "address_line1", "postcode", "accounts_category"])
    ch["norm"] = norm_series(ch["company_name"])
    ch = ch.dropna(subset=["norm"]).copy()
    ch["addr_key"] = addr_key(ch)
    ch["is_group_evidence"] = ch["accounts_category"].isin(GROUP_EVIDENCE)
    plc = (ch["company_category"].astype("string")
             .str.contains("Public Limited", case=False, na=False))

    toks = ch["norm"].str.split(" ")
    ch["stem1"] = toks.str[0]
    ch["stem2"] = toks.str[:2].str.join(" ")
    ch["stem1_len"] = ch["stem1"].str.len().fillna(0).astype(int)
    ch["stem2_len"] = ch["stem2"].str.len().fillna(0).astype(int)

    # factorise the three grouping keys once; every aggregate below is a
    # bincount over the codes, which is what makes the 5.7M-row build tractable
    a_code, a_uniq = pd.factorize(ch["addr_key"], use_na_sentinel=True)
    s1_code, s1_uniq = pd.factorize(ch["stem1"], use_na_sentinel=True)
    s2_code, s2_uniq = pd.factorize(ch["stem2"], use_na_sentinel=True)

    def cnt(code, nu):
        m = code >= 0
        return np.bincount(code[m], minlength=nu).astype("float64")

    def wsum(code, nu, w):
        m = code >= 0
        return np.bincount(code[m], weights=w[m], minlength=nu).astype("float64")

    na_, n1_, n2_ = len(a_uniq), len(s1_uniq), len(s2_uniq)
    addr_n = pd.Series(cnt(a_code, na_), index=a_uniq)
    addr_grp = pd.Series(
        wsum(a_code, na_, ch["is_group_evidence"].to_numpy(float)), index=a_uniq)
    stem1_n = pd.Series(cnt(s1_code, n1_), index=s1_uniq)
    stem2_n = pd.Series(cnt(s2_code, n2_), index=s2_uniq)

    ch["_active"] = (ch["company_status"] == "Active").astype(int)
    ch["_inc"] = pd.to_datetime(ch["incorporation_date"], format="%d/%m/%Y",
                                errors="coerce")
    look = (ch.sort_values(["norm", "_active", "_inc"],
                           ascending=[True, False, True])
              .drop_duplicates("norm").set_index("norm"))

    out = pd.DataFrame(index=look.index)
    out["company_number"] = look["company_number"]
    out["company_status"] = look["company_status"]
    out["accounts_category"] = look["accounts_category"]
    out["incorporation_date"] = look["_inc"]
    out["addr_key"] = look["addr_key"]
    out["stem1"] = look["stem1"]
    out["stem2"] = look["stem2"]
    out["stem1_len"] = look["stem1_len"]
    out["stem2_len"] = look["stem2_len"]
    out["n_at_addr"] = look["addr_key"].map(addr_n).astype("float64")
    out["group_at_addr"] = look["addr_key"].map(addr_grp).astype("float64")
    out["n_at_stem1"] = look["stem1"].map(stem1_n).astype("float64")
    out["n_at_stem2"] = look["stem2"].map(stem2_n).astype("float64")
    look_plc = (look["company_category"].astype("string")
                .str.contains("Public Limited", case=False, na=False))
    for name, s in BIGSETS.items():
        big = (ch["accounts_category"].isin(s) | plc).to_numpy(float)
        ab = pd.Series(wsum(a_code, na_, big), index=a_uniq)
        s1b = pd.Series(wsum(s1_code, n1_, big), index=s1_uniq)
        s2b = pd.Series(wsum(s2_code, n2_, big), index=s2_uniq)
        out[f"big_at_addr__{name}"] = look["addr_key"].map(ab).astype("float64")
        out[f"big_at_stem1__{name}"] = look["stem1"].map(s1b).astype("float64")
        out[f"big_at_stem2__{name}"] = look["stem2"].map(s2b).astype("float64")
        out[f"self_big__{name}"] = (
            look["accounts_category"].isin(s) | look_plc).astype(int)

    out = out.reset_index()
    out.to_parquet(CACHE, index=False)
    return out


# ---------------------------------------------------------------------------
# The detector, as a pure function of the developer-attribute frame
# ---------------------------------------------------------------------------
def detect(D: pd.DataFrame, K, stem_on, lo, hi, L1, L2, bigset) -> np.ndarray:
    """Return the group-affiliation flag for each row of D (developer level)."""
    n_addr = D["n_at_addr"].fillna(1e18).to_numpy(float)
    self_big = D[f"self_big__{bigset}"].to_numpy(float)
    big_addr_ex = D[f"big_at_addr__{bigset}"].fillna(0).to_numpy(float) - self_big
    grp_addr_ev = D["group_at_addr"].fillna(0).to_numpy(float)
    small = n_addr <= K
    flag = small & ((big_addr_ex >= 1) | (grp_addr_ev >= 1))
    if not stem_on:
        return flag
    n1 = D["n_at_stem1"].fillna(0).to_numpy(float)
    n2 = D["n_at_stem2"].fillna(0).to_numpy(float)
    b1 = D[f"big_at_stem1__{bigset}"].fillna(0).to_numpy(float) - self_big
    b2 = D[f"big_at_stem2__{bigset}"].fillna(0).to_numpy(float) - self_big
    l1 = D["stem1_len"].to_numpy(float)
    l2 = D["stem2_len"].to_numpy(float)
    ok1 = (l1 >= L1) & (n1 >= lo) & (n1 <= hi) & (b1 >= 1)
    ok2 = (l2 >= L2) & (n2 >= lo) & (n2 <= hi) & (b2 >= 1)
    return flag | ok1 | ok2


def grid_points():
    """Enumerate the full detector candidate space, programmatically."""
    for bs in D6_BIG:
        for K in D1_K:
            for stem_on in D2_STEM:
                for hi in D3_HI:
                    for lo in D4_LO:
                        for (L1, L2) in D5_LEN:
                            yield dict(K=K, stem_on=stem_on, lo=lo, hi=hi,
                                       L1=L1, L2=L2, bigset=bs)


# ---------------------------------------------------------------------------
# Panel loading: current register projects joined to developer attributes
# ---------------------------------------------------------------------------
def load_current(dev: pd.DataFrame | None = None):
    """Return (proj, dev) where proj is the 2026-07-17 register with a dev_idx
    pointing into dev (the per-developer detector-input frame, restricted to the
    developer names actually present)."""
    if dev is None:
        dev = build_dev_inputs()
    tec = pd.read_parquet(os.path.join(PROC, "queue_panel.parquet"))
    cur = tec[tec.snapshot == "2026-07-17"].copy()
    d = dev.set_index("norm")
    names = pd.Index(sorted(cur["norm"].dropna().unique()))
    devsub = d.reindex(names)
    devsub = devsub[devsub["company_number"].notna()].copy()
    devsub = devsub.reset_index().rename(columns={"index": "norm"})
    pos = pd.Series(np.arange(len(devsub)), index=devsub["norm"])
    cur["dev_idx"] = cur["norm"].map(pos).astype("Int64")
    return cur.reset_index(drop=True), devsub


def thin_mask(dev: pd.DataFrame) -> np.ndarray:
    return dev["accounts_category"].isin(THIN).to_numpy(bool)


def tierA_mask(dev: pd.DataFrame) -> np.ndarray:
    return dev["accounts_category"].isin(TIER_A).to_numpy(bool)


def theta_res(proj: pd.DataFrame, dev: pd.DataFrame, params: dict,
              thin_sel: np.ndarray | None = None,
              cap: np.ndarray | None = None,
              keep: np.ndarray | None = None) -> float:
    """Residual standalone thin share of register capacity, per cent."""
    if thin_sel is None:
        thin_sel = thin_mask(dev)
    flag = detect(dev, **params)
    resid_dev = thin_sel & ~flag
    idx = proj["dev_idx"].to_numpy()
    has = ~pd.isna(idx)
    ii = np.where(has, np.nan_to_num(idx.astype(float), nan=0).astype(int), 0)
    p_resid = has & resid_dev[ii]
    c = proj["cap_mw"].to_numpy(float) if cap is None else cap
    if keep is not None:
        c = np.where(keep, c, 0.0)
    den = c.sum()
    if den <= 0:
        return float("nan")
    return 100.0 * c[p_resid].sum() / den


def verdict3(value: float, ov: float, wk_hi: float) -> str:
    """OVERTURNED below ov, WEAKENED in [ov, wk_hi), SURVIVES at or above."""
    if value < ov:
        return "OVERTURNED"
    if value < wk_hi:
        return "WEAKENED"
    return "SURVIVES"


def jload(path):
    import json
    with open(path) as f:
        return json.load(f)


def jdump(obj, path):
    import json

    def default(o):
        if isinstance(o, (np.integer,)):
            return int(o)
        if isinstance(o, (np.floating,)):
            return float(o)
        if isinstance(o, (np.bool_,)):
            return bool(o)
        if isinstance(o, float) and (np.isinf(o) or np.isnan(o)):
            return str(o)
        return str(o)
    with open(path, "w") as f:
        json.dump(obj, f, indent=2, default=default)
