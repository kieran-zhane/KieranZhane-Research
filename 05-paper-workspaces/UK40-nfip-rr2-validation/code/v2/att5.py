"""ATT-5, for K6: is the claims-side regime marker in force at loss, or
back-filled?

No RR2.0-rated policy can exist before 1 October 2021.  Compute the RE share
among regime-coded claims whose dateOfLoss precedes that date, on the six-state
2015-2021 supplementary pull.  OVERTURNED if that share exceeds 2.0 per cent on
2015-2021 or on 2015-2019; SURVIVES if it is at or below 0.5 per cent on both.
"""

import numpy as np
import pandas as pd

from v2lib import PROC, PROC_V2, SEED

LEGACY = set("123456789") | set("ABEFGPQRSTW")
RR2 = "RE"
REFORM = pd.Timestamp("2021-10-01")
OVERTURN_AT = 2.0
SURVIVE_AT = 0.5


def load():
    d = pd.read_parquet(PROC_V2 / "att5_claims_2015_2021.parquet")
    d["dol"] = pd.to_datetime(d["dateOfLoss"], errors="coerce", utc=True
                              ).dt.tz_localize(None)
    d["yol"] = pd.to_numeric(d["yearOfLoss"], errors="coerce")
    d["rm"] = d["rateMethod"].astype("string").fillna("")
    return d[d["dol"].notna()].reset_index(drop=True)


def inforce_share_by_month():
    """In-force RR2.0 exposure share by calendar month, computed on the pulled
    six-state policy book by the same day-count exposure construction as
    03_g1_panel.py.  Zero for every month before 2021-10 by construction."""
    parts = [pd.read_parquet(p, columns=["rateMethod", "policyEffectiveDate",
                                         "policyTerminationDate",
                                         "cancellationDateOfFloodPolicy"])
             for p in sorted(PROC.glob("pol_*.parquet"))]
    p = pd.concat(parts, ignore_index=True)
    eff = pd.to_datetime(p["policyEffectiveDate"], errors="coerce", utc=True
                         ).dt.tz_localize(None)
    term = pd.to_datetime(p["policyTerminationDate"], errors="coerce", utc=True
                          ).dt.tz_localize(None).fillna(eff + pd.Timedelta(days=365))
    canc = pd.to_datetime(p["cancellationDateOfFloodPolicy"], errors="coerce",
                          utc=True).dt.tz_localize(None)
    end = term.where(~(canc.notna() & (canc > eff) & (canc < term)), canc)
    rm = p["rateMethod"].astype("string").fillna("")
    is_rr2 = (rm == RR2).to_numpy(bool)
    is_leg = rm.isin(list(LEGACY)).to_numpy(bool)
    share = {}
    for m0 in pd.date_range("2015-01-01", "2021-12-01", freq="MS"):
        m1 = m0 + pd.offsets.MonthBegin(1)
        lo = eff.clip(lower=m0)
        hi = end.clip(upper=m1)
        ex = (hi - lo).dt.days.clip(lower=0).to_numpy(float)
        a, b = ex[is_rr2].sum(), ex[is_leg].sum()
        share[str(m0)[:7]] = float(a / (a + b)) if (a + b) > 0 else 0.0
    return share


def pre_share(rm, dol, mask=None):
    pre = dol < REFORM
    if mask is not None:
        pre = pre & mask
    is_rr2 = (rm == RR2)
    is_leg = rm.isin(list(LEGACY))
    den = int((pre & (is_rr2 | is_leg)).sum())
    num = int((pre & is_rr2).sum())
    return {"n_regime_coded": den, "n_RE": num,
            "pre_pct": (100.0 * num / den) if den else None}


def run(d, rm, tag):
    dol = d["dol"]
    pooled = pre_share(rm, dol)
    early = pre_share(rm, dol, mask=d["yol"].between(2015, 2019))
    by_year = {str(int(y)): pre_share(rm, dol, mask=d["yol"] == y)
               for y in range(2015, 2022)}
    by_state = {s: pre_share(rm, dol, mask=d["state"] == s)
                for s in sorted(d["state"].dropna().unique())}
    print(f"  [{tag}] pooled 2015-2021 pre-reform losses: "
          f"{pooled['n_RE']:,}/{pooled['n_regime_coded']:,} RE = "
          f"{pooled['pre_pct']:.4f} per cent")
    print(f"  [{tag}] 2015-2019 only: {early['n_RE']:,}/"
          f"{early['n_regime_coded']:,} = {early['pre_pct']:.4f} per cent")
    print("      by loss year: " + "  ".join(
        f"{y}={v['pre_pct']:.3f}" for y, v in by_year.items()
        if v["pre_pct"] is not None))
    print("      by state:     " + "  ".join(
        f"{s}={v['pre_pct']:.3f}" for s, v in by_state.items()
        if v["pre_pct"] is not None))
    p1, p2 = pooled["pre_pct"], early["pre_pct"]
    if (p1 is not None and p1 > OVERTURN_AT) or (p2 is not None
                                                 and p2 > OVERTURN_AT):
        v = "OVERTURNED"
    elif (p1 is not None and p1 <= SURVIVE_AT and p2 is not None
          and p2 <= SURVIVE_AT):
        v = "SURVIVES"
    else:
        v = "WEAKENED"
    print(f"  [{tag}] VERDICT {v}")
    return {"tag": tag, "pooled_2015_2021": pooled, "y2015_2019": early,
            "by_loss_year": by_year, "by_state": by_state, "verdict": v}


def overwrite(d, probs, strip=False):
    """Overwrite rateMethod with RE independently at the given per-row
    probability.  With strip=True the rows not drawn are assigned a legacy code
    as well, which is the only construction in which the marker is in force at
    loss by construction."""
    rng = np.random.default_rng(SEED)
    u = rng.random(len(d))
    rm = d["rm"].copy()
    if strip:
        rm = pd.Series(np.where(rm.isin(list(LEGACY)), rm, "1"), index=rm.index,
                       dtype="string")
    rm = pd.Series(np.where(u < probs, RR2, rm), index=rm.index, dtype="string")
    return rm


def main():
    d = load()
    print(f"ATT-5 (K6) back-fill test; {len(d):,} supplementary claim rows, "
          f"loss years 2015-2021, six states")
    share = inforce_share_by_month()
    ym = d["dol"].dt.to_period("M").astype(str)
    p_month = ym.map(share).fillna(0.0).to_numpy(float)
    print(f"  in-force RR2.0 exposure share: max over months before 2021-10 = "
          f"{max(v for k, v in share.items() if k < '2021-10'):.6f}; "
          f"2021-10 = {share['2021-10']:.6f}, 2021-12 = {share['2021-12']:.6f}")
    print(" CONTROL-FALSE: RE assigned at 0.82 irrespective of loss date "
          "(must OVERTURN)")
    cf = run(d, overwrite(d, np.full(len(d), 0.82)), "control_false")
    print(" CONTROL-TRUE: RE assigned at the loss month's in-force share "
          "(must SURVIVE)")
    ct = run(d, overwrite(d, p_month), "control_true")
    print(" CONTROL-TRUE variant, strip-and-assign (diagnostic only)")
    ctv = run(d, overwrite(d, p_month, strip=True), "control_true_strip")
    admissible = (cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES")
    print(f" ADMISSIBLE: {admissible}")
    out = {"attack": "ATT-5", "claim": "K6",
           "n_rows": int(len(d)),
           "control_false_verdict": cf["verdict"],
           "control_true_verdict": ct["verdict"],
           "control_true_strip_verdict": ctv["verdict"],
           "attack_admissible": admissible,
           "control_false": cf, "control_true": ct, "control_true_strip": ctv}
    if admissible:
        print(" REAL RUN")
        out["real"] = run(d, d["rm"], "real")
        out["verdict"] = out["real"]["verdict"]
    else:
        out["real"] = None
        out["verdict"] = "INADMISSIBLE"
    return out


if __name__ == "__main__":
    main()
