"""UK-40 adversarial protocol v2, PASS 2: shared library for attacks A1 to A6.

Binding register: attacks/ATTACK-REGISTER-V2.md (pass 2). Nothing here reads
pass-1 code. Prep logic mirrors code/03_g1_panel.py so that panels rebuilt at
other geographies, windows and cell minima are constructed identically.

SEED = 0 everywhere, numpy.random.default_rng(0). Deterministic.
"""

from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
WS = Path(__file__).resolve().parents[2]
PROC = WS / "data" / "processed" / "g1"
P2 = WS / "data" / "processed" / "v2p2"
RESULTS = WS / "results"
P2.mkdir(parents=True, exist_ok=True)

RR2 = "RE"
LEGACY = set("123456789") | set("ABEFGPQRSTW")
CORE = ["FL", "NC", "SC"]

POL_COLS = ["propertyState", "censusGeoid", "rateMethod",
            "totalInsurancePremiumOfThePolicy", "policyEffectiveDate",
            "policyTerminationDate", "cancellationDateOfFloodPolicy",
            "totalBuildingInsuranceCoverage", "totalContentsInsuranceCoverage",
            "ratedFloodZone", "occupancyType", "originalConstructionDate",
            "policyCount", "policyTermIndicator"]
CLM_COLS = ["state", "censusGeoid", "rateMethod", "dateOfLoss", "yearOfLoss",
            "amountPaidOnBuildingClaim", "amountPaidOnContentsClaim",
            "floodEvent", "ratedFloodZone", "occupancyType",
            "originalConstructionDate", "totalBuildingInsuranceCoverage",
            "totalContentsInsuranceCoverage", "policyCount"]


# ------------------------------------------------------------------ prep
def zonegroup(z):
    z = z.fillna("O").astype(str).str.upper()
    return np.select([z.str.startswith("V").to_numpy(bool),
                      z.str.startswith("A").to_numpy(bool),
                      z.str.startswith(("X", "B", "C")).to_numpy(bool)],
                     ["V", "A", "X"], default="O")


def era(dates):
    y = pd.to_datetime(dates, errors="coerce", utc=True).dt.year
    yv = np.asarray(pd.to_numeric(y, errors="coerce"), dtype="float64")
    return np.select([yv < 1975, yv < 2000, yv >= 2000],
                     ["pre75", "c7599", "c2000"], default="unk")


def overlap_years(eff, end, a, b):
    lo = eff.clip(lower=a)
    hi = end.clip(upper=b)
    return ((hi - lo).dt.days.clip(lower=0)) / 365.25


def _read_state(st, kind):
    cols = POL_COLS if kind == "pol" else CLM_COLS
    parts = []
    for p in sorted(PROC.glob(f"{kind}_{st}_*.parquet")):
        df = pd.read_parquet(p)
        if len(df):
            parts.append(df)
    return (pd.concat(parts, ignore_index=True) if parts
            else pd.DataFrame(columns=cols))


def _prep_pol(st):
    df = _read_state(st, "pol")
    rm = df["rateMethod"].astype("string").fillna("")
    is_rr2 = (rm == RR2).to_numpy(bool)
    is_leg = rm.isin(list(LEGACY)).to_numpy(bool)
    df["regime"] = np.where(is_rr2, "RR2", np.where(is_leg, "legacy", "drop"))
    df["premium"] = pd.to_numeric(df["totalInsurancePremiumOfThePolicy"],
                                  errors="coerce")
    bld = pd.to_numeric(df["totalBuildingInsuranceCoverage"],
                        errors="coerce").fillna(0)
    con = pd.to_numeric(df["totalContentsInsuranceCoverage"],
                        errors="coerce").fillna(0)
    df["cov"], df["cov_bld"] = bld + con, bld
    geo = df["censusGeoid"].astype("string")
    df["tract"], df["bg"] = geo.str[:11], geo
    df["zg"] = zonegroup(df["ratedFloodZone"].astype("string"))
    df["era"] = era(df["originalConstructionDate"])
    eff = pd.to_datetime(df["policyEffectiveDate"], errors="coerce",
                         utc=True).dt.tz_localize(None)
    term = pd.to_datetime(df["policyTerminationDate"], errors="coerce",
                          utc=True).dt.tz_localize(None)
    canc = pd.to_datetime(df["cancellationDateOfFloodPolicy"], errors="coerce",
                          utc=True).dt.tz_localize(None)
    term = term.fillna(eff + pd.Timedelta(days=365))
    end = term.where(~(canc.notna() & (canc > eff) & (canc < term)), canc)
    df["eff"], df["end"] = eff, end
    keep = ((df["regime"] != "drop") & (df["premium"] > 0) & (df["cov"] > 0)
            & df["tract"].notna() & eff.notna() & end.notna() & (end > eff))
    df = df[keep].copy()
    df["prem_rate"] = df["premium"] / df["cov"]
    df["state"] = df["propertyState"].astype(str)
    return df[["state", "regime", "premium", "cov", "cov_bld", "prem_rate",
               "tract", "bg", "zg", "era", "eff", "end"]]


def _prep_clm(st):
    df = _read_state(st, "clm")
    rm = df["rateMethod"].astype("string").fillna("")
    is_rr2 = (rm == RR2).to_numpy(bool)
    is_leg = rm.isin(list(LEGACY)).to_numpy(bool)
    df["regime"] = np.where(is_rr2, "RR2", np.where(is_leg, "legacy", "drop"))
    geo = df["censusGeoid"].astype("string")
    df["tract"], df["bg"] = geo.str[:11], geo
    df["zg"] = zonegroup(df["ratedFloodZone"].astype("string"))
    df["era"] = era(df["originalConstructionDate"])
    df["paid"] = (pd.to_numeric(df["amountPaidOnBuildingClaim"],
                                errors="coerce").fillna(0)
                  + pd.to_numeric(df["amountPaidOnContentsClaim"],
                                  errors="coerce").fillna(0))
    df["dol"] = pd.to_datetime(df["dateOfLoss"], errors="coerce",
                               utc=True).dt.tz_localize(None)
    df["yol"] = pd.to_numeric(df["yearOfLoss"], errors="coerce")
    fe = df["floodEvent"].astype("string")
    df["event"] = fe
    blank = fe.isna() | (fe.fillna("").str.strip() == "")
    df["named"] = ~blank.to_numpy(bool)
    df["attritional"] = blank.to_numpy(bool)
    df["is_ian"] = fe.str.contains("Ian", na=False).to_numpy(bool)
    df["state"] = df["state"].astype(str)
    return df[["state", "regime", "tract", "bg", "zg", "era", "paid", "dol",
               "yol", "event", "named", "attritional", "is_ian"]]


def build_cache(force=False):
    """Prep every state once and cache. Claims keep the unattributed rows
    (regime == 'drop'), which attack A1 variant V3 needs."""
    fp, fc = P2 / "pol.parquet", P2 / "clm.parquet"
    if fp.exists() and fc.exists() and not force:
        return fp, fc
    states = ["FL", "NC", "SC", "TX", "MS", "PR"]
    pol = pd.concat([_prep_pol(s) for s in states], ignore_index=True)
    clm = pd.concat([_prep_clm(s) for s in states], ignore_index=True)
    pol.to_parquet(fp, index=False)
    clm.to_parquet(fc, index=False)
    return fp, fc


def load(cols_pol=None, cols_clm=None):
    fp, fc = build_cache()
    return (pd.read_parquet(fp, columns=cols_pol),
            pd.read_parquet(fc, columns=cols_clm))


# ------------------------------------------------------------------ panels
def cell_panel(pol, clm, geo, wa, wb, claim_mask=None, extra=(),
               score_kind="rate"):
    """Aggregate a policy book to (state, geo, regime[, extra]) cells over
    window [wa, wb) and attach claim counts and paid. Mirrors 03_g1_panel."""
    keys = ["state", geo, "regime"] + list(extra)
    p = pol.copy()
    p["expo"] = overlap_years(p["eff"], p["end"], wa, wb)
    p = p[p["expo"] > 0]
    term_years = ((p["end"] - p["eff"]).dt.days.clip(lower=1)) / 365.25
    p["earned"] = p["premium"] * (p["expo"] / term_years)
    p["rate_x_expo"] = p["prem_rate"] * p["expo"]
    p["prem_x_expo"] = p["premium"] * p["expo"]
    p["cov_x_expo"] = p["cov"] * p["expo"]
    p["covb_x_expo"] = p["cov_bld"] * p["expo"]
    g = (p.groupby(keys, observed=True)
         .agg(n_pol=("premium", "size"), expo=("expo", "sum"),
              earned=("earned", "sum"), rate_x_expo=("rate_x_expo", "sum"),
              prem_x_expo=("prem_x_expo", "sum"),
              cov_x_expo=("cov_x_expo", "sum"),
              covb_x_expo=("covb_x_expo", "sum"))
         .reset_index())
    c = clm if claim_mask is None else clm[claim_mask]
    c = c[(c["dol"] >= wa) & (c["dol"] < wb) & (c["regime"] != "drop")]
    ck = keys if geo in c.columns else keys
    ca = (c.groupby(ck, observed=True)
          .agg(clm_n=("paid", "size"), clm_paid=("paid", "sum"))
          .reset_index())
    g = g.merge(ca, on=keys, how="left")
    g["clm_n"] = g["clm_n"].fillna(0.0)
    g["clm_paid"] = g["clm_paid"].fillna(0.0)
    g["tract"] = g[geo].astype(str).str[:11]
    return add_scores(g, score_kind)


def add_scores(g, kind="rate"):
    """Four premium normalisations, all exposure-weighted cell means."""
    e = g["expo"].to_numpy(float)
    g["s_rate"] = g["rate_x_expo"].to_numpy(float) / e
    g["s_prem"] = g["prem_x_expo"].to_numpy(float) / e
    covb = g["covb_x_expo"].to_numpy(float) / e
    g["s_bldrate"] = np.where(covb > 0,
                              1000.0 * (g["prem_x_expo"].to_numpy(float) / e)
                              / np.where(covb > 0, covb, 1.0), np.nan)
    cov = g["cov_x_expo"].to_numpy(float) / e
    lp = np.log(np.clip(g["s_prem"].to_numpy(float), 1e-9, None))
    lc = np.log(np.clip(cov, 1e-9, None))
    ok = np.isfinite(lp) & np.isfinite(lc) & (e > 0)
    if ok.sum() > 10:
        w = e[ok]
        X = np.column_stack([np.ones(ok.sum()), lc[ok]])
        WX = X * w[:, None]
        beta = np.linalg.lstsq(X.T @ WX, WX.T @ lp[ok], rcond=None)[0]
        resid = np.full(len(g), np.nan)
        resid[ok] = lp[ok] - (beta[0] + beta[1] * lc[ok])
        g["s_resid"] = resid
    else:
        g["s_resid"] = np.nan
    g["score"] = g[{"rate": "s_rate", "prem": "s_prem",
                    "bldrate": "s_bldrate", "resid": "s_resid"}[kind]]
    return g


# ------------------------------------------------------- fast AUC machinery
class Arrays:
    """Column store for one cell panel with pre-ranked scores and a tract
    clustering index. Scores are ranked once; bootstrap replicates only
    change row multiplicities, so AUC is O(n) per replicate."""

    def __init__(self, df, score_col="score", min_pol=20, cluster="tract"):
        d = df[(df["n_pol"] >= min_pol) & np.isfinite(df[score_col])]
        d = d.reset_index(drop=True)
        self.n = len(d)
        self.df = d
        self.rr2 = (d["regime"].to_numpy() == "RR2")
        self.leg = (d["regime"].to_numpy() == "legacy")
        s = d[score_col].to_numpy(float)
        u, self.code = np.unique(s, return_inverse=True)
        self.K = len(u)
        self.score = s
        self.expo = d["expo"].to_numpy(float)
        self.earned = d["earned"].to_numpy(float)
        self.clm_n = d["clm_n"].to_numpy(float)
        self.clm_paid = d["clm_paid"].to_numpy(float)
        self.state = d["state"].to_numpy()
        tr, inv = np.unique(d[cluster].to_numpy(), return_inverse=True)
        order = np.argsort(inv, kind="mergesort")
        b = np.searchsorted(inv[order], np.arange(len(tr) + 1))
        self.tract_rows = [order[b[i]:b[i + 1]] for i in range(len(tr))]
        self.n_tracts = len(tr)

    def draw(self, rng):
        pick = rng.integers(0, self.n_tracts, self.n_tracts)
        return np.concatenate([self.tract_rows[t] for t in pick])


def auc_codes(code, pos, neg, K):
    p = np.bincount(code, weights=pos, minlength=K)
    n = np.bincount(code, weights=neg, minlength=K)
    den = p.sum() * n.sum()
    if den <= 0:
        return np.nan
    below = np.concatenate(([0.0], np.cumsum(n)[:-1]))
    return float((p * (below + 0.5 * n)).sum() / den)


def delta_auc(A, idx=None, weighting="expo", disc="auc"):
    """delta_AUC = AUC(RR2) - AUC(legacy) on one of three discriminands,
    all standardised to the AUC scale."""
    if idx is None:
        idx = slice(None)
    code, sc = A.code[idx], A.score[idx]
    rr2, leg = A.rr2[idx], A.leg[idx]
    ex, cn = A.expo[idx], A.clm_n[idx]
    if weighting == "expo":
        pos, neg = cn, ex
    else:  # unweighted: cells count equally, positive = cell with a claim
        pos, neg = (cn > 0).astype(float), (cn == 0).astype(float)
    out = {}
    for name, m in (("RR2", rr2), ("legacy", leg)):
        p, n, c, s = pos[m], neg[m], code[m], sc[m]
        if disc == "auc":
            out[name] = auc_codes(c, p, n, A.K)
        elif disc == "pauc":
            tot = (p + n)
            if tot.sum() <= 0:
                out[name] = np.nan
                continue
            o = np.argsort(s, kind="mergesort")
            cum = np.cumsum(tot[o])
            thr = 0.9 * cum[-1]
            keep = np.zeros(len(s), bool)
            keep[o[cum > thr]] = True
            out[name] = (auc_codes(c[keep], p[keep], n[keep], A.K)
                         if keep.sum() > 1 else np.nan)
        else:  # lift at top decile, mapped to the AUC scale
            tot = (p + n)
            if tot.sum() <= 0 or p.sum() <= 0 or n.sum() <= 0:
                out[name] = np.nan
                continue
            o = np.argsort(s, kind="mergesort")
            cum = np.cumsum(tot[o])
            thr = 0.9 * cum[-1]
            keep = np.zeros(len(s), bool)
            keep[o[cum > thr]] = True
            qp = p[keep].sum() / p.sum()
            qn = n[keep].sum() / n.sum()
            out[name] = qp * (1 - qn) + 0.5 * (qp * qn + (1 - qp) * (1 - qn))
    a, b = out["RR2"], out["legacy"]
    d = (a - b) if (np.isfinite(a) and np.isfinite(b)) else np.nan
    return d, a, b


def boot_delta(A, B=1000, seed=SEED, weighting="expo", disc="auc"):
    rng = np.random.default_rng(seed)
    v = np.empty(B)
    for i in range(B):
        idx = A.draw(rng)
        v[i], _, _ = delta_auc(A, idx, weighting, disc)
    v = v[np.isfinite(v)]
    if len(v) < 20:
        return {"se": np.nan, "lo": np.nan, "hi": np.nan, "n": int(len(v))}
    return {"se": float(v.std(ddof=1)), "lo": float(np.percentile(v, 2.5)),
            "hi": float(np.percentile(v, 97.5)), "n": int(len(v))}


def quintile_lr(score, expo, earned, paid, q=5):
    o = np.argsort(score, kind="mergesort")
    e, ea, pa = expo[o], earned[o], paid[o]
    ce = np.cumsum(e)
    if not len(ce) or ce[-1] <= 0:
        return None
    edges = np.searchsorted(ce, np.linspace(0, ce[-1], q + 1)[1:-1],
                            side="left")
    out = []
    for idx in np.split(np.arange(len(e)), edges):
        sea, spa = ea[idx].sum(), pa[idx].sum()
        out.append(spa / sea if sea > 0 else np.nan)
    return np.asarray(out, float)


def verdict_str(v):
    return v
