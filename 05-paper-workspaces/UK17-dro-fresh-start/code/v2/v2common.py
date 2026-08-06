"""UK-17 protocol v2 verification: shared machinery.

Reuses the paper's own estimator (code/common.py) so that what is tested is the
paper as it stands. Adds only what the register requires: a polynomial trend
order, a movable COVID drop block, a movable HAC lag length, a movable dated
step subset and a switchable seasonality parameterisation, plus the synthetic
generators used for the mandated positive controls.

SEED = 0 everywhere, deterministic.
"""

import ast
import inspect
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

BASE = Path(__file__).resolve().parents[2]
CODE = BASE / "code"
PROC = BASE / "data" / "processed"
RESULTS = BASE / "results"
sys.path.insert(0, str(CODE))

import common as C  # noqa: E402

SEED = 0
T0 = pd.Period("2015-01", "M")
PRE_END = pd.Period("2024-03", "M")
POST12 = (pd.Period("2024-04", "M"), pd.Period("2025-03", "M"))
ALL_STEPS = {"step_2021_06": C.REFORMS["criteria_2021_06"],
             "step_2023_02": C.REFORMS["hubs_2023_02"],
             "step_2023_10": C.REFORMS["packager_ban_2023_10"]}
PRIMARY = dict(fit_start=pd.Period("2015-01", "M"), order=1, seasonality="month",
               use_workdays=True, covid=C.COVID_BLOCK, hac_lags=6,
               steps=("step_2021_06", "step_2023_02", "step_2023_10"),
               announce=True, ycol="DRO_NSA")


def load():
    ew = C.load_ew(PROC)
    ew["announce_2024_03"] = (ew["period_m"] == C.ANNOUNCE).astype(float)
    ew["debtor_initiated_NSA"] = (ew["DRO_NSA"].fillna(0)
                                  + ew["debtor_bankrupt_NSA"] + ew["IVA_NSA"])
    return ew


def win(s, a, b):
    return (s >= a) & (s <= b)


# --------------------------------------------------------------------------
# design matrix: common.design with a polynomial trend and switchable pieces
# --------------------------------------------------------------------------
def design_v2(df, order, seasonality, use_workdays, steps, announce, t0=T0):
    X = pd.DataFrame(index=df.index)
    X["const"] = 1.0
    t = np.array([(p - t0).n for p in df["period_m"]], dtype=float)
    for k in range(1, order + 1):
        X[f"t{k}"] = t ** k
    if seasonality == "month":
        m = df["period_m"].dt.month
        for k in range(2, 13):
            X[f"m{k:02d}"] = (m == k).astype(float)
    elif seasonality.startswith("harm"):
        h_n = int(seasonality[4:])
        m = df["period_m"].dt.month.to_numpy()
        for h in range(1, h_n + 1):
            X[f"sin{h}"] = np.sin(2 * np.pi * h * m / 12)
            X[f"cos{h}"] = np.cos(2 * np.pi * h * m / 12)
    if use_workdays:
        X["log_wd"] = np.log(df["working_days"].to_numpy(dtype=float))
    for nm in steps:
        X[nm] = (df["period_m"] >= ALL_STEPS[nm]).astype(float)
    if announce:
        X["announce_2024_03"] = df["announce_2024_03"].to_numpy(dtype=float)
    return X


def fit_cell(df, post_a, post_b, fit_start=PRIMARY["fit_start"], fit_end=PRE_END,
             order=1, seasonality="month", use_workdays=True,
             covid=C.COVID_BLOCK, hac_lags=6,
             steps=PRIMARY["steps"], announce=True, ycol="DRO_NSA",
             n_boot=4000, seed=SEED, want_interval=True, extra_steps=None):
    """One specification cell. Returns point excess, interval, diagnostics."""
    d = df
    steps_in = tuple(s for s in steps if fit_start <= ALL_STEPS[s] <= fit_end)
    X = design_v2(d, order, seasonality, use_workdays, steps_in, announce)
    if extra_steps:
        for nm, p in extra_steps.items():
            X[nm] = (d["period_m"] >= p).astype(float)
    y = d[ycol].to_numpy(dtype=float)
    m = win(d["period_m"], fit_start, fit_end) & d[ycol].notna()
    if covid is not None:
        m &= ~win(d["period_m"], *covid)
    ok = m.to_numpy()
    keep = [c for c in X.columns if X.loc[ok, c].nunique() > 1 or c == "const"]
    Xf = X.loc[ok, keep].to_numpy(dtype=float)
    p = len(keep)
    n = int(ok.sum())
    cond = float(np.linalg.cond(Xf)) if n > p else np.inf
    rec = {"n_fit": n, "n_params": p, "resid_dof": n - p, "cond": cond}
    if n - p < p or not np.isfinite(cond) or cond >= 1e12:
        rec.update({"admissible": False, "reason": ("dof" if n - p < p else "cond"),
                    "excess_point": np.nan, "excess_lo95": np.nan,
                    "excess_hi95": np.nan, "pct_excess_point": np.nan})
        return rec
    res = sm.GLM(y[ok], Xf, family=sm.families.Poisson()).fit(
        cov_type="HAC", cov_kwds={"maxlags": hac_lags})
    mu = res.fittedvalues
    pear = (y[ok] - mu) / np.sqrt(mu)
    phi = float(max((pear ** 2).sum() / (n - p), 1.0))
    F = {"res": res, "cols": keep, "X_full": X[keep], "phi": phi}
    rows = win(d["period_m"], post_a, post_b).to_numpy()
    actual = float(np.nansum(y[rows]))
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        point = float(C.predict(F, rows).sum())
    rec.update({"phi": phi, "actual": actual, "counterfactual_point": point,
                "excess_point": actual - point})
    # registered retention rule: dof >= p, cond < 1e12, forward projection finite
    if not np.isfinite(point) or point <= 0:
        rec.update({"admissible": False, "reason": "projection",
                    "excess_lo95": np.nan, "excess_hi95": np.nan,
                    "pct_excess_point": np.nan})
        return rec
    rec["pct_excess_point"] = float(100 * (actual / point - 1))
    rec["admissible"] = True
    rec["reason"] = ""
    if want_interval:
        try:
            with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
                s = C.cf_summary(F, rows, actual, n_boot=n_boot, seed=seed)
            for k in ("excess_lo95", "excess_hi95", "pct_excess_lo95",
                      "pct_excess_hi95", "excess_se", "mde_95",
                      "counterfactual_lo95", "counterfactual_hi95"):
                rec[k] = float(s[k])
            rec["interval_estimable"] = bool(np.isfinite(s["excess_lo95"]))
        except (ValueError, OverflowError, FloatingPointError):
            rec.update({"excess_lo95": np.nan, "excess_hi95": np.nan,
                        "interval_estimable": False})
    rec["_res"] = res
    rec["_keep"] = keep
    return rec


# --------------------------------------------------------------------------
# derivation of the dimension set (A1 step 1), by introspection not by hand
# --------------------------------------------------------------------------
def derive_dimensions():
    """Enumerate the estimator's free choices from code, not from a hand list."""
    found = {}
    for fn in (C.fit_its, C.design):
        for nm, prm in inspect.signature(fn).parameters.items():
            if prm.default is not inspect.Parameter.empty:
                found.setdefault(nm, set()).add(_lit(prm.default))
    loops = {}
    for f in ("03_attack.py", "9x_redteam_fixes.py"):
        tree = ast.parse((CODE / f).read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) \
                    and node.func.id in ("fit_and_excess", "fit_excess"):
                for kw in node.keywords:
                    try:
                        v = ast.literal_eval(kw.value)
                    except Exception:
                        continue
                    found.setdefault(kw.arg, set()).add(_lit(v))
                for a in node.args:
                    try:
                        v = ast.literal_eval(a)
                    except Exception:
                        continue
                    if isinstance(v, str) and v.endswith(("_NSA", "_SA")):
                        found.setdefault("ycol", set()).add(v)
            if isinstance(node, (ast.Assign, ast.For)):
                tgt = (node.targets[0] if isinstance(node, ast.Assign) else node.target)
                src = (node.value if isinstance(node, ast.Assign) else node.iter)
                try:
                    v = ast.literal_eval(src)
                except Exception:
                    continue
                if isinstance(v, (list, tuple)) and v:
                    nm = getattr(tgt, "id", None) or "tuple"
                    loops.setdefault(nm, []).append(v)
    dims = {
        "fit_window_start": "derived from the DRO series by the dof rule",
        "trend_order": "derived to the condition-number limit",
        "covid_block": "derived cross of contiguous 2020/2021 blocks plus no-drop",
        "hac_lags": "derived 0 to 2x Newey-West automatic bandwidth",
        "step_subset": "all 2^k subsets of the k dated steps in the code",
        "announcement": sorted(found.get("extra_cols", {"()"}) | {"('announce_2024_03',)"}),
        "workday_term": sorted(found.get("use_workdays", set())),
        "seasonality": sorted(found.get("month_dummies", set())
                              | found.get("n_harmonics", set())
                              | found.get("n_harm", set())),
        "outcome_series": sorted(found.get("ycol", set())),
    }
    return dims, {k: sorted(v, key=str) for k, v in found.items()}, loops


def _lit(v):
    return str(v)


# --------------------------------------------------------------------------
# derived candidate values
# --------------------------------------------------------------------------
def derive_fit_starts(ew, ycol="DRO_NSA", fit_end=PRE_END, **cellkw):
    """Every month whose fit sample leaves n_F >= 2p under the primary spec."""
    have = ew.loc[ew[ycol].notna(), "period_m"]
    starts, dropped = [], {}
    for s in pd.period_range(have.min(), fit_end, freq="M"):
        r = fit_cell(ew, *POST12, fit_start=s, fit_end=fit_end, ycol=ycol,
                     want_interval=False, **cellkw)
        if r["n_fit"] >= 2 * r["n_params"] and r["admissible"]:
            starts.append(s)
        else:
            dropped[str(s)] = r.get("reason") or "dof"
    return starts, dropped


def derive_trend_orders(ew, ycol="DRO_NSA", limit=1e12):
    orders = []
    for o in range(1, 11):
        r = fit_cell(ew, *POST12, order=o, ycol=ycol, want_interval=False)
        if np.isfinite(r["cond"]) and r["cond"] < limit and r["resid_dof"] >= r["n_params"]:
            orders.append(o)
        else:
            break
    return orders


def derive_covid_blocks(max_len=24):
    blocks = [None]
    m2020 = list(pd.period_range("2020-01", "2020-12", freq="M"))
    ends = list(pd.period_range("2020-01", "2021-12", freq="M"))
    for a in m2020:
        for b in ends:
            if b >= a and (b - a).n + 1 <= max_len:
                blocks.append((a, b))
    return blocks


def derive_hac_lags(n_fit):
    bw = int(np.floor(4 * (n_fit / 100.0) ** (2.0 / 9.0)))
    return list(range(0, 2 * bw + 1))


def derive_step_subsets():
    keys = tuple(sorted(ALL_STEPS))
    subs = []
    for mask in range(2 ** len(keys)):
        subs.append(tuple(k for i, k in enumerate(keys) if mask >> i & 1))
    return subs


# --------------------------------------------------------------------------
# synthetic generators for the mandated positive controls
# --------------------------------------------------------------------------
def _fitted_path(ew, ycol, fit_start, fit_end, **kw):
    """Fit the primary specification and return (mean path over all rows, phi)."""
    d = ew
    steps = tuple(s for s in PRIMARY["steps"] if fit_start <= ALL_STEPS[s] <= fit_end)
    X = design_v2(d, kw.get("order", 1), kw.get("seasonality", "month"),
                  kw.get("use_workdays", True), steps, kw.get("announce", True))
    y = d[ycol].to_numpy(dtype=float)
    m = win(d["period_m"], fit_start, fit_end) & d[ycol].notna()
    covid = kw.get("covid", C.COVID_BLOCK)
    if covid is not None:
        m &= ~win(d["period_m"], *covid)
    ok = m.to_numpy()
    keep = [c for c in X.columns if X.loc[ok, c].nunique() > 1 or c == "const"]
    res = sm.GLM(y[ok], X.loc[ok, keep].to_numpy(dtype=float),
                 family=sm.families.Poisson()).fit(
        cov_type="HAC", cov_kwds={"maxlags": kw.get("hac_lags", 6)})
    mu_all = np.exp(X[keep].to_numpy(dtype=float) @ res.params)
    pear = (y[ok] - res.fittedvalues) / np.sqrt(res.fittedvalues)
    phi = float(max((pear ** 2).sum() / (ok.sum() - len(keep)), 1.0))
    seas = np.ones(len(d))
    for c in keep:
        if c.startswith("m") and c[1:].isdigit() or c in ("log_wd",) \
                or c.startswith(("sin", "cos")):
            j = keep.index(c)
            seas *= np.exp(X[c].to_numpy(dtype=float) * res.params[j])
    return mu_all, phi, seas / np.mean(seas), keep, res


def synth_series(ew, mult=None, seed=SEED, ycol="DRO_NSA",
                 fit_start=pd.Period("2015-01", "M"),
                 fit_end=pd.Period("2026-06", "M"), extra=None, **pathkw):
    """Synthetic series drawn from the fitted mean path.

    mult: dict period -> multiplier applied to the mean before drawing.
    extra: array added to the mean path (used for the pull-forward control).
    """
    mu, phi, seas, keep, res = _fitted_path(ew, ycol, fit_start, fit_end, **pathkw)
    mu = mu.copy()
    if mult is not None:
        for i, p in enumerate(ew["period_m"]):
            if p in mult:
                mu[i] *= mult[p]
    if extra is not None:
        mu = mu + extra
    mu = np.clip(mu, 1e-6, None)
    rng = np.random.default_rng(seed)
    y = C._gamma_poisson(rng, mu, phi).astype(float)
    y[~ew[ycol].notna().to_numpy()] = np.nan
    out = ew.copy()
    out[ycol] = y
    if ycol == "DRO_NSA":
        sa = y / seas
        out["DRO_SA"] = np.round(sa)
    return out, {"phi": phi, "mu": mu}


def step_mult(start, factor, ew):
    return {p: factor for p in ew["period_m"] if p >= start}
