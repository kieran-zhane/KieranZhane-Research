#!/usr/bin/env python3
"""
v2common.py - shared machinery for the UK-15 adversarial protocol v2 run.

Reuses the paper's own estimator (code/common.py: concentration_index,
ci_bootstrap) so that what is attacked is the paper as it stands. Adds:

  * boot_draws            the paper's bootstrap, returning the replicate draws
  * PoissonFit            fast IRLS with optional absorbed group fixed effects,
                          validated against statsmodels on the paper's own rows
  * make_world            the register's synthetic generator (section 2.0)
  * covariate_pool/lattice  the A4 candidate space, derived from the parquet
                          schema at run time, never from a typed list

SEED = 0 throughout, no network, no pip installs.
"""

from __future__ import annotations

import itertools
import sys
from pathlib import Path

import numpy as np
import pandas as pd

WS = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WS / "code"))
PROC = WS / "data" / "processed"
RES = WS / "results"

from common import SEED, ci_bootstrap, concentration_index  # noqa: E402

B = 1000


# --------------------------------------------------------------- bootstrap
def boot_draws(n, pop, rank_var, reps: int = B, seed: int = SEED):
    """Identical resampling sequence to common.ci_bootstrap, but returns the
    replicate draws so that arbitrary percentiles can be read off."""
    n = np.asarray(n, dtype=float)
    pop = np.asarray(pop, dtype=float)
    rank_var = np.asarray(rank_var, dtype=float)
    ok = (np.isfinite(n) & np.isfinite(pop) & np.isfinite(rank_var)
          & (pop > 0))
    n, pop, rank_var = n[ok], pop[ok], rank_var[ok]
    point = concentration_index(n, pop, rank_var)
    rng = np.random.default_rng(seed)
    m = len(n)
    draws = np.empty(reps)
    for b in range(reps):
        idx = rng.integers(0, m, m)
        draws[b] = concentration_index(n[idx], pop[idx], rank_var[idx])
    return point, draws


# --------------------------------------------------------- Poisson fitter
def _zscore(X: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    mu = X.mean(axis=0)
    sd = X.std(axis=0)
    sd[sd == 0] = 1.0
    return (X - mu) / sd, mu, sd


def poisson_expected(y: np.ndarray, X: np.ndarray | None,
                     offset: np.ndarray, groups: np.ndarray | None = None,
                     maxit: int = 60, tol: float = 1e-10) -> np.ndarray:
    """Fitted means of a Poisson log-link GLM with an offset, optionally with
    an absorbed categorical (group fixed effects) via weighted FWL inside the
    IRLS step. Returns mu; that is all indirect standardisation needs."""
    y = np.asarray(y, dtype=float)
    off = np.asarray(offset, dtype=float)
    nobs = len(y)
    if X is None or X.shape[1] == 0:
        Z = np.empty((nobs, 0))
    else:
        Z, _, _ = _zscore(np.asarray(X, dtype=float))
    p = Z.shape[1]
    if groups is None:
        Z = np.column_stack([np.ones(nobs), Z])
        p += 1
        g = None
        ng = 0
    else:
        g = np.asarray(groups, dtype=np.int64)
        ng = int(g.max()) + 1
    beta = np.zeros(p)
    alpha = np.zeros(ng) if g is not None else None
    eta = off.copy()
    if g is not None:
        # start alpha at the group log mean rate
        num = np.bincount(g, weights=y, minlength=ng)
        den = np.bincount(g, weights=np.exp(off), minlength=ng)
        alpha = np.log(np.maximum(num, 1e-12) / np.maximum(den, 1e-12))
        eta = off + alpha[g]
    dev_old = np.inf
    for _ in range(maxit):
        mu = np.exp(np.clip(eta, -50, 50))
        mu = np.maximum(mu, 1e-12)
        w = mu
        z = eta - off + (y - mu) / mu          # working response, offset out
        if g is None:
            WZ = Z * w[:, None]
            A = Z.T @ WZ
            b = Z.T @ (w * z)
            beta = np.linalg.solve(A + 1e-10 * np.eye(p), b)
            eta = off + Z @ beta
        else:
            wsum = np.bincount(g, weights=w, minlength=ng)
            wsum = np.maximum(wsum, 1e-12)
            if p > 0:
                Zg = np.column_stack(
                    [np.bincount(g, weights=w * Z[:, j], minlength=ng) / wsum
                     for j in range(p)])
                Zd = Z - Zg[g]
            else:
                Zd = Z
            zg = np.bincount(g, weights=w * z, minlength=ng) / wsum
            zd = z - zg[g]
            if p > 0:
                A = Zd.T @ (Zd * w[:, None])
                bvec = Zd.T @ (w * zd)
                beta = np.linalg.solve(A + 1e-10 * np.eye(p), bvec)
                alpha = zg - Zg @ beta
                eta = off + alpha[g] + Z @ beta
            else:
                alpha = zg
                eta = off + alpha[g]
        mu = np.exp(np.clip(eta, -50, 50))
        dev = 2.0 * np.sum(np.where(y > 0, y * np.log(np.maximum(y, 1e-12) / mu),
                                    0.0) - (y - mu))
        if abs(dev_old - dev) < tol * (abs(dev) + 1e-8):
            break
        dev_old = dev
    return np.exp(np.clip(eta, -50, 50))


def dev_explained(y, mu, offset) -> float:
    y = np.asarray(y, float)
    mu = np.asarray(mu, float)
    off = np.exp(np.asarray(offset, float))
    mu0 = off * (y.sum() / off.sum())

    def dv(m):
        return 2.0 * np.sum(np.where(y > 0,
                                     y * np.log(np.maximum(y, 1e-12) / m), 0.0)
                            - (y - m))
    return float(1.0 - dv(mu) / dv(mu0))


# ------------------------------------------------------------- frame load
def load_frame() -> pd.DataFrame:
    return pd.read_parquet(PROC / "lsoa_analysis_plus.parquet")


def load_installs() -> pd.DataFrame:
    """The 69,259 English BUS-window adoptions with tenure, rural flag and the
    prior-certificate linkage, assembled exactly as 05_attack.py does."""
    f = load_frame()
    eng = set(f["lsoa11cd"])
    inst = pd.read_parquet(PROC / "bus_installs.parquet")
    prior = pd.read_parquet(PROC / "prior_cert.parquet").rename(
        columns={"uprn_i": "uprn_key"})
    inst["uprn_key"] = pd.to_numeric(inst["uprn"], errors="coerce")
    m = inst.merge(prior[["uprn_key", "prior_date", "prior_is_hp"]],
                   on="uprn_key", how="left")
    m = m[m["lsoa11cd"].isin(eng)].copy()
    m["prior_is_hp_b"] = m["prior_is_hp"].astype("object")
    m["ten"] = m["tenure"].fillna("unknown").str.lower()
    return m


NUMERATOR_KEYS = ["all_detected", "observed_switchers_only",
                  "excluding_prior_heat_pump", "no_prior_certificate_only"]


def numerator_masks(m: pd.DataFrame) -> dict:
    return {
        "all_detected": np.ones(len(m), dtype=bool),
        "observed_switchers_only": (m["prior_is_hp_b"] == False).values,  # noqa
        "excluding_prior_heat_pump": (m["prior_is_hp_b"] != True).values,  # noqa
        "no_prior_certificate_only": m["prior_date"].isna().values,
    }


def per_lsoa(f: pd.DataFrame, m: pd.DataFrame, mask, col: str) -> np.ndarray:
    c = m.loc[mask].groupby("lsoa11cd").size().rename(col)
    g = f[["lsoa11cd"]].merge(c, on="lsoa11cd", how="left")
    return g[col].fillna(0).to_numpy(dtype=float)


# --------------------------------------------------- A4 candidate lattice
EXCLUDE_OUTCOME = {"installs"}
EXCLUDE_DENOM = {"households", "n_uprn_distinct", "n_cert_bus", "n_cert_all",
                 "n_fuel_known", "n_mainsgas", "n_eco_bus", "n_price_txn"}
EXCLUDE_RANK = {"imd_rank", "imd_decile", "median_price"}
EXCLUDE_ID = {"lsoa11cd", "country_code"}
EXCLUDE_STRATUM = {"gas_q", "rural", "gas_rural"}


def covariate_pool() -> list[str]:
    """Derived from the parquet schema at run time, never from a typed list."""
    import pyarrow.parquet as pq
    sch = pq.read_schema(PROC / "lsoa_analysis_plus.parquet")
    drop = (EXCLUDE_OUTCOME | EXCLUDE_DENOM | EXCLUDE_RANK | EXCLUDE_ID
            | EXCLUDE_STRATUM)
    pool = []
    for name, typ in zip(sch.names, sch.types):
        if name in drop:
            continue
        if name == "lad19cd":
            pool.append(name)                      # enters as an LA-dummy block
            continue
        if str(typ) in ("double", "float", "int64", "int32"):
            pool.append(name)
    return pool


def covariate_lattice(pool: list[str]) -> list[tuple]:
    """Every non-empty subset of the pool, with gas_share2 admissible only in
    company with gas_share. The empty set is excluded: it is the raw index,
    the baseline the attack compares against, not a standardisation."""
    out = []
    for k in range(1, len(pool) + 1):
        for s in itertools.combinations(pool, k):
            if "gas_share2" in s and "gas_share" not in s:
                continue
            out.append(s)
    return out


def build_design(d: pd.DataFrame, covs) -> tuple:
    """Returns (X, groups) for a covariate set; lad19cd is absorbed."""
    num = [c for c in covs if c != "lad19cd"]
    X = d[num].to_numpy(dtype=float) if num else np.empty((len(d), 0))
    groups = None
    if "lad19cd" in covs:
        groups = pd.factorize(d["lad19cd"].astype(str))[0]
    return X, groups


def standardised_index(d: pd.DataFrame, ycol: str, popcol: str, rankcol: str,
                       covs, boot: bool = False) -> dict:
    """The paper's indirect standardisation (05_attack.standardised), with the
    Poisson refitted by v2common.poisson_expected."""
    need = [c for c in covs if c != "lad19cd"] + [ycol, popcol, rankcol]
    if "lad19cd" in covs:
        need = need + ["lad19cd"]
    dd = d.dropna(subset=need).copy()
    dd = dd[dd[popcol] > 0]
    X, groups = build_design(dd, covs)
    off = np.log(dd[popcol].to_numpy(dtype=float))
    mu = poisson_expected(dd[ycol].to_numpy(dtype=float), X, off, groups)
    keep = mu > 0
    dd = dd[keep]
    mu = mu[keep]
    res = {"covariates": list(covs), "lsoas": int(len(dd)),
           "C": round(float(concentration_index(dd[ycol].to_numpy(), mu,
                                                dd[rankcol].to_numpy())), 4)}
    if boot:
        res["boot"] = ci_bootstrap(dd[ycol].to_numpy(), mu,
                                   dd[rankcol].to_numpy(), reps=B, seed=SEED)
        res["dev_explained"] = round(
            dev_explained(dd[ycol].to_numpy(), mu, off[keep]), 4)
    return res


# ------------------------------------------------------- synthetic worlds
def _z(x: np.ndarray) -> np.ndarray:
    x = np.asarray(x, dtype=float)
    med = np.nanmedian(x)
    x = np.where(np.isfinite(x), x, med)
    sd = x.std()
    return (x - x.mean()) / (sd if sd > 0 else 1.0)


def _pop_index(lam, pop, rank):
    return concentration_index(lam, pop, rank)


def _solve_scale(f: pd.DataFrame, xmat: np.ndarray, direction: np.ndarray,
                 stat, target: float, tol: float = 5e-4,
                 lo: float = -6.0, hi: float = 6.0) -> float:
    """Bisect one scalar multiplier on a fixed coefficient direction so that a
    stated population statistic hits `target`. Nothing is typed in."""
    h = f["households"].to_numpy(dtype=float)

    def lam_of(s):
        eta = xmat @ (direction * s)
        lam = h * np.exp(eta)
        return lam * (69259.0 / lam.sum())

    def g(s):
        return stat(lam_of(s)) - target
    grid = np.linspace(lo, hi, 121)
    vals = np.array([g(s) for s in grid])
    sign = np.sign(vals)
    idx = np.where(np.diff(sign) != 0)[0]
    if len(idx) == 0:
        j = int(np.argmin(np.abs(vals)))
        return float(grid[j])
    a, b = grid[idx[0]], grid[idx[0] + 1]
    for _ in range(80):
        mid = 0.5 * (a + b)
        if abs(g(mid)) < tol:
            return float(mid)
        if np.sign(g(a)) == np.sign(g(mid)):
            a = mid
        else:
            b = mid
    return float(0.5 * (a + b))


def _purged_gas(f: pd.DataFrame) -> pd.DataFrame:
    """G0/F0: LSOA mains-gas prevalence with every heat-pump certificate
    removed from both counts (shared by A3 and by WORLD-GAS)."""
    hp = pd.read_parquet(PROC / "hp_lodgements.parquet",
                         columns=["postcode", "main_fuel", "mains_gas_flag"])
    pcl = pd.read_parquet(PROC / "postcode_lookup.parquet",
                          columns=["postcode", "lsoa11cd"])
    hp = hp.merge(pcl, on="postcode", how="left")
    fuel = hp["main_fuel"].fillna("")
    hp["fk"] = (fuel != "").astype(int)
    hp["mg"] = fuel.str.contains("mains gas", case=False,
                                 regex=True).astype(int)
    gf = hp["mains_gas_flag"].fillna("")
    hp["gk"] = gf.isin(["Y", "N"]).astype(int)
    hp["gy"] = (gf == "Y").astype(int)
    g = hp.groupby("lsoa11cd")[["fk", "mg", "gk", "gy"]].sum().reset_index()
    out = f[["lsoa11cd", "n_fuel_known", "n_mainsgas", "gasflag_share",
             "gas_share"]].merge(g, on="lsoa11cd", how="left")
    for c in ["fk", "mg", "gk", "gy"]:
        out[c] = out[c].fillna(0.0)
    out["F0"] = out["n_fuel_known"] - out["fk"]
    out["G0"] = out["n_mainsgas"] - out["mg"]
    out["gas_share_purged"] = np.where(out["F0"] > 0, out["G0"] / out["F0"],
                                       np.nan)
    return out


def make_world(name: str, f: pd.DataFrame, target: float = 0.16,
               seed: int = SEED) -> dict:
    """Register section 2.0. Returns the synthetic frame with `installs`
    replaced by a Poisson draw, plus the population (true) indices."""
    f = f.copy()
    h = f["households"].to_numpy(dtype=float)
    rank_i = f["imd_rank"].to_numpy(dtype=float)
    vmask = f["median_price"].notna().to_numpy()
    price = f["median_price"].to_numpy(dtype=float)

    def stat_imd(lam):
        return _pop_index(lam, h, rank_i)

    def stat_val(lam):
        return _pop_index(lam[vmask], h[vmask], price[vmask])

    pg = _purged_gas(f)
    gas_true = pg["gas_share_purged"].to_numpy(dtype=float)

    if name == "WORLD-NULL":
        X = np.zeros((len(f), 1))
        d = np.array([0.0])
        s = 0.0
    elif name == "WORLD-D":
        X = _z(rank_i)[:, None]
        d = np.array([1.0])
        s = _solve_scale(f, X, d, stat_imd, target)
    elif name == "WORLD-GAS":
        X = np.column_stack([_z(gas_true), f["rural_share"].to_numpy(float)])
        d = np.array([-1.0, 1.0])
        s = _solve_scale(f, X, d, stat_val, target)
    elif name == "WORLD-PRICE":
        X = _z(np.log(np.where(price > 0, price, np.nan)))[:, None]
        d = np.array([1.0])
        s = _solve_scale(f, X, d, stat_val, target)
    elif name == "WORLD-SIZE":
        X = _z(f["mean_floor_area"].to_numpy(float))[:, None]
        d = np.array([1.0])
        s = _solve_scale(f, X, d, stat_val, target)
    elif name == "WORLD-PPSM":
        ppsm = price / f["mean_floor_area"].to_numpy(float)
        X = _z(np.log(np.where(ppsm > 0, ppsm, np.nan)))[:, None]
        d = np.array([1.0])
        s = _solve_scale(f, X, d, stat_val, target)
    elif name == "WORLD-LODGE":
        lod = f["n_cert_bus"].to_numpy(float) / np.maximum(h, 1.0)
        X = _z(np.log(np.where(lod > 0, lod, np.nan)))[:, None]
        d = np.array([1.0])

        def gap(lam):
            cb = f["n_cert_bus"].to_numpy(float)
            return abs(_pop_index(lam, cb, rank_i) - _pop_index(lam, h, rank_i))
        s = _solve_scale(f, X, d, gap, 0.25)
    else:
        raise ValueError(name)

    lam = h * np.exp(X @ (d * s))
    lam = lam * (69259.0 / lam.sum())
    rng = np.random.default_rng(seed)
    f["installs"] = rng.poisson(lam).astype(float)
    f["_lambda"] = lam
    f["gas_share_purged_true"] = gas_true
    # observed, outcome-contaminated gas measure: every adoption is removed
    # from its own LSOA's gas denominator, at the real contamination scale
    scale = float(pg["fk"].sum() / 69259.0)
    F = pg["F0"].to_numpy(float) + scale * f["installs"].to_numpy(float)
    f["gas_share"] = np.where(F > 0, pg["G0"].to_numpy(float) / F, np.nan)
    f["gas_share2"] = f["gas_share"] ** 2
    gk = pg["gk"].to_numpy(float)
    f["gasflag_share"] = f["gasflag_share"]  # left as observed (see A3)
    return {"name": name, "frame": f, "scale": float(s),
            "pop_C_IMD": round(float(stat_imd(lam)), 4),
            "pop_C_value": round(float(stat_val(lam)), 4),
            "events": int(f["installs"].sum()),
            "_gk": gk}


def verdict(x: float, surv_hi: float, over_hi: float) -> str:
    """Generic three-band adjudication for 'higher is worse' statistics."""
    if x > over_hi:
        return "OVERTURNED"
    if x > surv_hi:
        return "WEAKENED"
    return "SURVIVES"
