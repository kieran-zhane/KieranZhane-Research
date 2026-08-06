"""A2, attacking C2: is the 48-fold frequency gap composition or excess risk?

Register A2. Direct standardisation of the RR2.0 to legacy claim-frequency
ratio on tract x loss-month x flood-zone-group strata holding at least 20
contracts of each regime; weights are the pooled exposure-day distribution over
retained strata. OVERTURNED if R_std > 10 or S < 0.30; WEAKENED if
3 < R_std <= 10 with S >= 0.30; SURVIVES only if R_std <= 3 and S >= 0.30.
Controls run first.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p2lib as L  # noqa: E402

SEED = 0
B = 1000
MONTHS = pd.date_range("2022-01-01", "2023-01-01", freq="MS")
MB = np.array([(m - pd.Timestamp("1970-01-01")).days for m in MONTHS])
ZG = {"A": 0, "V": 1, "X": 2, "O": 3}


def build_strata():
    """Per (tract, loss month, zone group, regime): exposure-days, contract
    count, claim count, on the W1 book and calendar-2022 losses."""
    pol, clm = L.load()
    ep = pd.Timestamp("1970-01-01")
    p = pol[(pol["eff"] >= pd.Timestamp("2021-01-01"))
            & (pol["eff"] < pd.Timestamp("2023-01-01"))]
    tr_u, tr_i = np.unique(p["tract"].to_numpy().astype(str),
                           return_inverse=True)
    zi = np.array([ZG[z] for z in p["zg"].to_numpy().astype(str)])
    ri = (p["regime"].to_numpy() == "RR2").astype(int)
    eff = ((p["eff"] - ep).dt.days).to_numpy()
    end = ((p["end"] - ep).dt.days).to_numpy()
    nT, W = len(tr_u), 12 * 4 * 2
    expo = np.zeros(nT * W)
    ncon = np.zeros(nT * W)
    for m in range(12):
        d = np.clip(np.minimum(end, MB[m + 1]) - np.maximum(eff, MB[m]), 0,
                    None).astype(float)
        s = d > 0
        code = tr_i[s] * W + m * 8 + zi[s] * 2 + ri[s]
        expo += np.bincount(code, weights=d[s] / 365.25, minlength=nT * W)
        ncon += np.bincount(code, minlength=nT * W)
    c = clm[(clm["dol"] >= MONTHS[0]) & (clm["dol"] < MONTHS[-1])
            & (clm["regime"] != "drop")]
    ct = c["tract"].to_numpy().astype(str)
    pos = np.clip(np.searchsorted(tr_u, ct), 0, nT - 1)
    ok = tr_u[pos] == ct
    cm = ((c["dol"].dt.month - 1).to_numpy())[ok]
    cz = np.array([ZG[z] for z in c["zg"].to_numpy().astype(str)])[ok]
    cr = (c["regime"].to_numpy() == "RR2").astype(int)[ok]
    code = pos[ok] * W + cm * 8 + cz * 2 + cr
    clmn = np.bincount(code, minlength=nT * W)
    keep = (expo.reshape(-1, 2).sum(axis=1) > 0)
    idx = np.flatnonzero(keep)
    e = expo.reshape(-1, 2)[idx]
    n = ncon.reshape(-1, 2)[idx]
    cn = clmn.reshape(-1, 2)[idx].astype(float)
    tract = idx // (W // 2)
    return dict(e_leg=e[:, 0], e_rr2=e[:, 1], n_leg=n[:, 0], n_rr2=n[:, 1],
                c_leg=cn[:, 0], c_rr2=cn[:, 1], tract=tract, n_tracts=nT,
                claims_joined=int(ok.sum()), claims_total=int(len(c)))


def standardise(S, boot=True, seed=SEED):
    """Direct standardisation on retained strata; tract-clustered bootstrap."""
    ret = (S["n_rr2"] >= 20) & (S["n_leg"] >= 20)
    er, el = S["e_rr2"][ret], S["e_leg"][ret]
    cr, cl = S["c_rr2"][ret], S["c_leg"][ret]
    W = er + el
    f_rr2 = np.where(er > 0, cr / np.maximum(er, 1e-12), 0.0)
    f_leg = np.where(el > 0, cl / np.maximum(el, 1e-12), 0.0)
    num_t = np.bincount(S["tract"][ret], weights=W * f_rr2,
                        minlength=S["n_tracts"])
    den_t = np.bincount(S["tract"][ret], weights=W * f_leg,
                        minlength=S["n_tracts"])
    num, den = num_t.sum(), den_t.sum()
    R = float(num / den) if den > 0 else np.nan
    share = float(er.sum() / max(S["e_rr2"].sum(), 1e-12))
    crude = float((S["c_rr2"].sum() / max(S["e_rr2"].sum(), 1e-12))
                  / max(S["c_leg"].sum() / max(S["e_leg"].sum(), 1e-12), 1e-12))
    out = {"R_std": R, "S": share, "crude_ratio": crude,
           "strata_total": int(len(S["e_rr2"])), "strata_retained": int(ret.sum()),
           "claims_rr2_retained": float(cr.sum()),
           "claims_leg_retained": float(cl.sum())}
    if boot:
        rng = np.random.default_rng(seed)
        act = np.flatnonzero((num_t != 0) | (den_t != 0))
        v = np.empty(B)
        for i in range(B):
            pick = rng.integers(0, len(act), len(act))
            d = den_t[act][pick].sum()
            v[i] = num_t[act][pick].sum() / d if d > 0 else np.nan
        v = v[np.isfinite(v)]
        out["ci"] = [float(np.percentile(v, 2.5)),
                     float(np.percentile(v, 97.5))]
    out["verdict"] = ("OVERTURNED" if (not np.isfinite(R) or R > 10
                                       or share < 0.30)
                      else ("WEAKENED" if R > 3 else "SURVIVES"))
    return out


def control_false(S):
    """RR2.0 carries 48x the legacy hazard inside every stratum; real exposure
    and real contract counts, so retention is the real retention."""
    rng = np.random.default_rng(SEED)
    C = S["c_rr2"] + S["c_leg"]
    g = C / np.maximum(S["e_leg"] + 48.0 * S["e_rr2"], 1e-12)
    T = dict(S)
    T["c_leg"] = rng.poisson(g * S["e_leg"]).astype(float)
    T["c_rr2"] = rng.poisson(48.0 * g * S["e_rr2"]).astype(float)
    return standardise(T)


def control_true(S):
    """Hazard depends only on the stratum and is identical across regimes, but
    RR2.0 exposure is tilted into the high-hazard strata until the crude ratio
    is about 48. Contract counts follow the exposure split."""
    rng = np.random.default_rng(SEED)
    E = S["e_rr2"] + S["e_leg"]
    N = S["n_rr2"] + S["n_leg"]
    h = (S["c_rr2"] + S["c_leg"]) / np.maximum(E, 1e-12)
    o = np.argsort(h, kind="mergesort")
    cw = np.cumsum(E[o])
    u = np.empty(len(h))
    u[o] = cw / cw[-1]                       # exposure-weighted rank of hazard
    best = None
    for lo in (0.125, 0.05, 0.02, 0.005):
        for d in np.linspace(0.05, 8.0, 120):
            s = np.clip(0.5 + d * (2 * u - 1), lo, 1 - lo)
            er, el = s * E, (1 - s) * E
            cr = (h * er).sum() / max(er.sum(), 1e-12)
            cl = (h * el).sum() / max(el.sum(), 1e-12)
            r = cr / max(cl, 1e-12)
            if best is None or abs(r - 48.0) < abs(best[1] - 48.0):
                best = (d, r, s)
    d, crude_target, s = best
    T = dict(S)
    T["e_rr2"], T["e_leg"] = s * E, (1 - s) * E
    T["n_rr2"] = np.round(s * N)
    T["n_leg"] = N - T["n_rr2"]
    T["c_rr2"] = rng.poisson(h * T["e_rr2"]).astype(float)
    T["c_leg"] = rng.poisson(h * T["e_leg"]).astype(float)
    out = standardise(T)
    out["tilt_d"] = float(d)
    out["crude_target"] = float(crude_target)
    return out


def main():
    print("=" * 74)
    print("A2 on C2  -  controls first")
    print("=" * 74)
    S = build_strata()
    print(f"  strata frame: {len(S['e_rr2']):,} tract x month x zone strata, "
          f"{S['claims_joined']:,}/{S['claims_total']:,} 2022 claims joined")
    res = {"attack": "A2", "claim": "C2",
           "strata_frame": {"strata": int(len(S["e_rr2"])),
                            "claims_joined": S["claims_joined"],
                            "claims_total": S["claims_total"]}}
    cf = control_false(S)
    print(f"  CLAIM-FALSE control (48x within stratum): R_std={cf['R_std']:.2f} "
          f"S={cf['S']:.3f} -> {cf['verdict']}")
    ct = control_true(S)
    print(f"  CLAIM-TRUE  control (pure composition, crude "
          f"{ct['crude_ratio']:.1f}): R_std={ct['R_std']:.2f} S={ct['S']:.3f} "
          f"-> {ct['verdict']}")
    res["control_false"], res["control_true"] = cf, ct
    ok = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    res["admissible"] = bool(ok)
    if not ok:
        res["verdict"] = "INADMISSIBLE"
        print("\n  ADMISSIBILITY FAILED - real data not touched.")
    else:
        r = standardise(S)
        res["real"] = r
        res["verdict"] = r["verdict"]
        print(f"\n  REAL: R_std={r['R_std']:.3f} CI [{r['ci'][0]:.3f}, "
              f"{r['ci'][1]:.3f}] S={r['S']:.3f} crude={r['crude_ratio']:.1f} "
              f"retained {r['strata_retained']:,}/{r['strata_total']:,} strata "
              f"-> {r['verdict']}")
    (L.RESULTS / "v2p2_att2.json").write_text(
        json.dumps(res, indent=2, default=float))
    return res


if __name__ == "__main__":
    main()
