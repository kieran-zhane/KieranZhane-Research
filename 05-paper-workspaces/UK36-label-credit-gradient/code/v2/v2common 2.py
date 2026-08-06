# UK-36 v2 shared machinery for the ADVERSARIAL-PROTOCOL-V2 attack run.
# The estimator and the rung definitions are transcribed from
# attacks/ATTACK-REGISTER-V2.md section 3 (points 2 and 3) and NOT inherited
# from code/g2_common.py, exactly as that section requires. SEED=0.

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

SEED = 0
W = Path(__file__).resolve().parent.parent.parent
PROC = W / "data" / "processed"
ATT = W / "attacks"
RES = W / "results"
CTRL = ATT / "controls"
PARTS = ATT / "parts"
for p in (CTRL, PARTS):
    p.mkdir(parents=True, exist_ok=True)

DELTA = 0.1          # ten percentage points, share_efg stored on 0-1 (verified)
EXPO_MULT = 1.0 / DELTA


def rng():
    return np.random.default_rng(SEED)


# ---------------------------------------------------------------- countries --
COUNTRIES = {
    "england_wales": dict(
        file="sample_ew.csv", y="mortgage_claims", off="households",
        cluster="la_code", expo="share_efg", gas_expo="share_efg_gas",
        ncerts="n_certs", ngas="n_certs_gas",
        depriv=["depriv_pctile", "nation", "depriv_x_nation"],
        dtype={"la_code": str}),
    "scotland": dict(
        file="sample_scotland.csv", y="insolvencies", off="adult_pop",
        cluster="la_name", expo="share_efg", gas_expo="share_efg_gas",
        ncerts="n_certs", ngas="n_certs_gas",
        depriv=["share_dz_most_deprived_quintile"], dtype={"la_name": str}),
    "france": dict(
        file="sample_france.csv", y="dossiers_implied", off="pop21",
        cluster="dep_code", expo="share_efg", gas_expo="share_efg_gas",
        ncerts="n_certs", ngas="n_certs_gas",
        depriv=["income_z", "poverty_z"], dtype={"dep_code": str}),
    "netherlands": dict(
        file="sample_netherlands.csv", y="wsnp_entries", off="households",
        cluster="gemeente_code", expo="share_efg", gas_expo=None,
        ncerts="certificates_woning", ngas=None,
        depriv=["income_z", "woz_z"], dtype={"gemeente_code": str}),
}


def load(country):
    s = COUNTRIES[country]
    df = pd.read_csv(PROC / s["file"], dtype=s["dtype"])
    if country == "england_wales":
        df["depriv_x_nation"] = df["depriv_pctile"] * df["nation"]
    return df


# ---------------------------------------------------------------- estimator --
def design(df, expo, controls, year_col="year"):
    X = pd.get_dummies(df[year_col].astype(str), prefix="yr",
                       drop_first=True, dtype=float)
    X.index = df.index
    for c in controls:
        X[c] = df[c].astype(float)
    if expo is not None:
        X.insert(0, "expo10", df[expo].astype(float) * EXPO_MULT)
    X = sm.add_constant(X, has_constant="add")
    return X


def fit_gradient(df, y, off, expo, controls, cluster, year_col="year",
                 robust=True):
    """Register section 3.2 estimator. Returns rate ratio per +10pp."""
    need = [c for c in [y, off, expo] + list(controls) if c is not None]
    d = df.dropna(subset=need).copy()
    d = d[d[off] > 0]
    if len(d) < 5:
        return None
    X = design(d, expo, controls, year_col)
    keep = X.columns[(X.std(axis=0) > 0) | (X.columns == "const")]
    X = X[keep]
    if "expo10" not in X.columns:
        return None
    m = sm.GLM(d[y].astype(float), X, family=sm.families.Poisson(),
               offset=np.log(d[off].astype(float)))
    try:
        r = m.fit(cov_type="cluster", cov_kwds={"groups": d[cluster]}) if robust \
            else m.fit()
    except Exception:
        return None
    b = float(r.params["expo10"])
    se = float(r.bse["expo10"])
    return {"beta_per10pp": b, "se": se, "rr": float(np.exp(b)),
            "ci95": [float(np.exp(b - 1.96 * se)), float(np.exp(b + 1.96 * se))],
            "p": float(r.pvalues["expo10"]),
            "mde_rr_80pct": float(np.exp(2.8 * se)),
            "n_obs": int(len(d)), "n_areas": int(d[cluster].nunique()),
            "controls": list(controls)}


def rr_only(df, y, off, expo, controls, cluster, year_col="year"):
    """Point estimate only; identical to fit_gradient's rr, no robust vcov."""
    r = fit_gradient(df, y, off, expo, controls, cluster, year_col, robust=False)
    return None if r is None else r["rr"]


# ------------------------------------------------------------------- rungs ---
def rungs_for(country, gas=False):
    s = COUNTRIES[country]
    expo = s["gas_expo"] if gas else s["expo"]
    dep = list(s["depriv"])
    return {
        "S0": (expo, []),
        "A1": (expo, ["offgas_share"]),
        "A2": (expo, dep),
        "S3": (expo, ["offgas_share"] + dep),
    }


def gas_restrict(country, df):
    s = COUNTRIES[country]
    if s["gas_expo"] is None:
        return None
    return df[df[s["gas_expo"]].notna() & (df[s["ngas"]] >= 100)]


# ------------------------------------------------------- synthetic outcomes --
def year_effects(df, y, off, year_col="year"):
    """Intercept + year dummies from a year-FE-only Poisson fit of the real
    outcome, used as the baseline level of every synthetic outcome."""
    d = df.dropna(subset=[y, off]).copy()
    d = d[d[off] > 0]
    X = design(d, None, [], year_col)
    r = sm.GLM(d[y].astype(float), X, family=sm.families.Poisson(),
               offset=np.log(d[off].astype(float))).fit()
    return np.asarray(r.fittedvalues / d[off].astype(float).values)  # rate


def poisson_draw(mu, g):
    return g.poisson(np.maximum(mu, 1e-9)).astype(float)


def verdict_obj(aid, claim, statistic, threshold, verdict, cf, ct, extra=None,
                cf_built=True, ct_built=True):
    o = {"attack": aid, "claim": claim, "statistic": statistic,
         "registered_threshold": threshold, "verdict_real": verdict,
         "control_false_verdict": cf, "control_true_verdict": ct,
         "control_false_built_as_registered": bool(cf_built),
         "control_true_built_as_registered": bool(ct_built),
         "admissible": bool(cf == "OVERTURNED" and ct == "SURVIVES"
                            and cf_built and ct_built)}
    if extra:
        o["detail"] = extra
    return o


def write_part(aid, obj):
    (PARTS / f"{aid}.json").write_text(json.dumps(obj, indent=1,
                                                  ensure_ascii=False,
                                                  default=str))
    print(f"[{aid}] verdict={obj['verdict_real']} CF={obj['control_false_verdict']} "
          f"CT={obj['control_true_verdict']} admissible={obj['admissible']}")
