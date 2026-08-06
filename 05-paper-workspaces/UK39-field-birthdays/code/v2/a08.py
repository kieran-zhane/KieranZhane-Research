"""A8 against C8 (null). Confound: the null is uninformative, the design underpowered.

Registered condition: OVERTURNED if DM >= 1.645 OR MDE_pc > 40.0; WEAKENED if
25.0 < MDE_pc <= 40.0 and DM < 1.645; SURVIVES if MDE_pc <= 25.0 and DM < 1.645.
Rebuild: 15 per cent trimming in the real-time monitor, reset acted on at the
first admissible origin, h = 1, estimation start 2011-01, evaluation
2014-02 to 2019-12. DM with Newey-West lag 4. MDE by stationary bootstrap,
block 6, 10,000 draws, SEED 0.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

START, HEV_LO, HEV_HI, H = "201101", "201402", "201912", 1
NW_LAG = 4
BLOCK = 6
NDRAW = 10_000

d = json.loads((lib.RES / "freddie_monthly.json").read_text())
m = d["monthly"]
months = sorted(m["total"])
idx = {k: i for i, k in enumerate(months)}
d90 = np.array([100.0 * m["d90"][k] / m["total"][k] for k in months])
assist = np.array([100.0 * m["assist_active"][k] / m["total"][k] for k in months])


def fit_direct(y, p, h):
    n = len(y)
    rows, ys = [], []
    for t in range(p - 1, n - h):
        rows.append([1.0] + [y[t - j] for j in range(p)])
        ys.append(y[t + h])
    X, Y = np.array(rows), np.array(ys)
    beta, *_ = np.linalg.lstsq(X, Y, rcond=None)
    resid = Y - X @ beta
    sigma2 = (resid ** 2).sum() / len(Y)
    aic = len(Y) * np.log(sigma2 + 1e-18) + 2 * X.shape[1]
    xlast = np.array([1.0] + [y[n - 1 - j] for j in range(p)])
    return float(xlast @ beta), aic


def forecast_aic(y, h, pmax=4):
    best = None
    for p in range(1, pmax + 1):
        if len(y) < p + h + 5:
            continue
        f, aic = fit_direct(y, p, h)
        if best is None or aic < best[1]:
            best = (f, aic, p)
    if best is None:
        return fit_direct(y, 1, h)[0], 1
    return best[0], best[2]


def monitor_argmax(y, trim=0.15, min_seg=6):
    n = len(y)
    lo = max(min_seg, int(np.floor(trim * n)))
    hi = n - lo
    if hi <= lo:
        return -1, -1.0
    rss_r = ((y - y.mean()) ** 2).sum()
    best = (-1, -1.0)
    for b in range(lo, hi):
        y1, y2 = y[:b], y[b:]
        rss_u = ((y1 - y1.mean()) ** 2).sum() + ((y2 - y2.mean()) ** 2).sum()
        F = 1e18 if rss_u <= 0 else ((rss_r - rss_u)) / (rss_u / (n - 2))
        if F > best[1]:
            best = (b, F)
    return best


def dm_stat(dloss, lag=NW_LAG):
    dloss = np.asarray(dloss, float)
    nT = len(dloss)
    dbar = dloss.mean()
    var = ((dloss - dbar) ** 2).mean()
    for l in range(1, lag + 1):
        if l >= nT:
            break
        c = ((dloss[l:] - dbar) * (dloss[:-l] - dbar)).mean()
        var += 2 * (1 - l / (lag + 1)) * c
    if var <= 0:
        return 0.0 if abs(dbar) < 1e-15 else float(np.sign(dbar) * np.inf)
    return float(dbar / np.sqrt(var / nT))


def stationary_bootstrap_power(dl_centred, c, rng, ndraw=NDRAW, block=BLOCK):
    T = len(dl_centred)
    p = 1.0 / block
    starts = rng.integers(0, T, size=(ndraw, T))
    jumps = rng.random((ndraw, T)) < p
    idxs = np.empty((ndraw, T), dtype=np.int64)
    idxs[:, 0] = starts[:, 0]
    for t in range(1, T):
        prev = (idxs[:, t - 1] + 1) % T
        idxs[:, t] = np.where(jumps[:, t], starts[:, t], prev)
    samp = dl_centred[idxs] + c
    hits = 0
    for r in range(ndraw):
        if dm_stat(samp[r]) >= 1.645:
            hits += 1
    return hits / ndraw


def pipeline(reset_fires=True):
    """Real-time loop. Identical code path for controls and real data."""
    s0 = idx[START]
    el, eh = idx[HEV_LO], idx[HEV_HI]
    pred_start = idx["200001"]
    scan = {}
    act_origin, reset_month = None, None
    for o in range(el, eh + 1):
        b, F = monitor_argmax(assist[pred_start:o + 1])
        am = months[pred_start + b] if b >= 0 else None
        scan[months[o]] = {"argmax": am, "F": round(float(F), 1)}
        if act_origin is None and am in ("201401", "201402"):
            act_origin, reset_month = months[o], am
    ea, en, dts = [], [], []
    for o in range(el, eh - H + 1):
        tgt = o + H
        if tgt < el or tgt > eh:
            continue
        y_aware = d90[s0:o + 1]
        if (reset_fires and act_origin is not None
                and months[o] >= act_origin):
            y_naive = d90[max(s0, idx[reset_month]):o + 1]
        else:
            y_naive = d90[s0:o + 1]
        if len(y_naive) < 1 + H + 5:
            continue
        fa, _ = forecast_aic(y_aware, H)
        fn, _ = forecast_aic(y_naive, H)
        a = d90[tgt]
        ea.append(a - fa)
        en.append(a - fn)
        dts.append(months[tgt])
    return (np.array(ea), np.array(en), dts,
            {"first_admissible_origin": act_origin, "reset_month": reset_month,
             "monitor_scan_origins": len(scan),
             "origins_picking_2014": sum(1 for v in scan.values()
                                         if v["argmax"] in ("201401", "201402"))})


def attack(ea, en, dts, meta):
    """The registered statistic and falsification condition."""
    dloss = en ** 2 - ea ** 2
    dm = dm_stat(dloss)
    mse_a = float((ea ** 2).mean())
    rmse_a, rmse_n = float(np.sqrt(mse_a)), float(np.sqrt((en ** 2).mean()))
    mafe_a, mafe_n = float(np.abs(ea).mean()), float(np.abs(en).mean())
    rng = np.random.default_rng(lib.SEED)
    dl_c = dloss - dloss.mean()
    grid = np.concatenate([np.array([0.0]),
                           np.geomspace(1e-7, 1.0, 60)])
    mde_c, power_at, lo_c = None, None, 0.0
    for c in grid:
        pw = stationary_bootstrap_power(dl_c, c, np.random.default_rng(lib.SEED))
        if pw >= 0.80:
            mde_c, power_at = float(c), pw
            break
        lo_c = float(c)
    if mde_c is not None:                      # bisect to the smallest such c
        hi_c = mde_c
        for _ in range(14):
            mid = 0.5 * (lo_c + hi_c)
            pw = stationary_bootstrap_power(dl_c, mid,
                                            np.random.default_rng(lib.SEED))
            if pw >= 0.80:
                hi_c, mde_c, power_at = mid, mid, pw
            else:
                lo_c = mid
    if mde_c is None:
        mde_pc = float("inf")
    else:
        mde_pc = 100.0 * (np.sqrt(mse_a + mde_c) / np.sqrt(mse_a) - 1.0)
    if dm >= 1.645 or mde_pc > 40.0:
        v = lib.OVERTURNED
    elif mde_pc > 25.0:
        v = lib.WEAKENED
    else:
        v = lib.SURVIVES
    return v, {
        "n_forecasts": len(dts), "eval": [dts[0], dts[-1]] if dts else None,
        "rmsfe_aware": round(rmse_a, 5), "rmsfe_naive": round(rmse_n, 5),
        "rmsfe_pct_increase": round(100 * (rmse_n / rmse_a - 1), 3),
        "mafe_pct_increase": round(100 * (mafe_n / mafe_a - 1), 3),
        "dm_newey_west_lag4": round(dm, 4),
        "mde_constant_on_squared_error": mde_c,
        "mde_bootstrap_power": power_at,
        "MDE_pc": round(mde_pc, 3) if np.isfinite(mde_pc) else None,
        **meta}


ea, en, dts, meta = pipeline(reset_fires=True)

# CONTROL-FALSE: 0.006 added to the naive pipeline's absolute forecast error.
en_cf = np.sign(en) * (np.abs(en) + 0.006)
cf_v, cf_d = attack(ea, en_cf, dts, meta)

# CONTROL-TRUE: the reset never fires, so the pipelines are identical.
ea_ct, en_ct, dts_ct, meta_ct = pipeline(reset_fires=False)
ct_v, ct_d = attack(ea_ct, en_ct, dts_ct, meta_ct)

real_v, real_d = attack(ea, en, dts, meta)
lib.report("A8", "C8", cf_v, ct_v, real_d, real_v,
           {"control_false": cf_d, "control_true": ct_d,
            "mde_convention": "noise from the stationary bootstrap of the demeaned "
                              "loss differential, effect supplied as the added constant"})
