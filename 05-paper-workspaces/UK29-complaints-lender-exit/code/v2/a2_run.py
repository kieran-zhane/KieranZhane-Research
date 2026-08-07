"""A2: size-matched placebo null. Controls first, then the real panel."""

import json
import multiprocessing as mp
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import a2core as C  # noqa: E402
import v2lib as V  # noqa: E402

NREP = 200
NPROC = 4
OUT = os.path.join(V.RESULTS, "v2_a2.json")
_G = {}


def _init():
    cc = V.load_panel()
    B = C.Base(cc)
    ev, exrows, post = V.build_events(cc)
    _G["cc"] = cc
    _G["B"] = B
    _G["ev"] = ev
    _G["ev_rows"] = [int(v["pre_indices"][-1]) for v in ev.values()]
    _G["ev_keys"] = list(ev.keys())


def _lagz(B, r):
    f = B.nk[r]
    rr = B.firm_rows[f]
    k = B.pos[r] - C.LAG
    return B.z[rr[k]] if k >= 0 else B.z[rr[0]]


def _draw_events(B, rng, mode):
    """One event per real event period, from the stated control DGP."""
    ev_rows = []
    used = set()
    for r0 in _G["ev_rows"]:
        t = B.per[r0]
        rows = [int(x) for x in B.rows_in_period[t] if B.nk[x] not in used]
        if not rows:
            continue
        if mode == "F":       # lagged size alone
            eta = -6.0 + 3.0 * np.array([_lagz(B, x) for x in rows])
        else:                  # event-return covariate alone
            eta = -6.0 + 1.87 * B.z[rows]
        w = 1.0 / (1.0 + np.exp(-np.clip(eta, -30, 30)))
        w = w / w.sum()
        pick = int(rng.choice(rows, p=w))
        used.add(B.nk[pick])
        ev_rows.append(pick)
    return ev_rows


def _one(args):
    mode, rep, seed = args
    B = _G["B"]
    rng = np.random.default_rng(seed)
    ev_rows = _draw_events(B, rng, mode)
    if mode == "T":
        # lagged position broken: an independent draw per firm
        lag_override = {f: float(rng.random()) for f in B.firm_rows}
    else:
        lag_override = None
    bins, _ = C.build_bins(B, lag_override=lag_override)
    obs0, obs_auc0 = C.fit_h0_riskset(B, ev_rows)
    n0, n4, a0, a4, st = C.run_null(B, ev_rows, bins,
                                    np.random.default_rng(seed).integers(1e9))
    n0 = n0[np.isfinite(n0)]
    if not len(n0) or not np.isfinite(obs0):
        return {"rep": rep, "verdict": "NA"}
    med = float(np.median(n0))
    p = C.addone(int((n0 >= obs0).sum()), len(n0))
    return {"rep": rep, "obs_or0": float(obs0), "null_med0": med,
            "p0": float(p), "verdict": C.verdict(med, p, 2.25)}


def run(mode, seeds):
    with mp.Pool(NPROC, initializer=_init) as pool:
        return pool.map(_one, [(mode, i, int(seeds[i]))
                               for i in range(NREP)])


def main():
    _init()
    ss = np.random.SeedSequence(0)
    seeds = ss.generate_state(2 * NREP)
    out = {"seed": 0, "nrep": NREP, "ndraw": C.NDRAW}

    print("CONTROL-F (exit from lagged size alone)")
    rf = run("F", seeds[:NREP])
    nF = sum(1 for r in rf if r["verdict"] == "OVERTURNED")
    print(f"  OVERTURNED on {nF}/200 (need >=190)")
    out["control_F"] = {"overturned": nF, "need": 190,
                        "median_null_med": float(np.median(
                            [r["null_med0"] for r in rf
                             if r["verdict"] != "NA"])),
                        "passes": bool(nF >= 190)}

    print("CONTROL-T (exit from the event-return covariate, lag broken)")
    rt = run("T", seeds[NREP:])
    nT = sum(1 for r in rt if r["verdict"] == "SURVIVES")
    print(f"  SURVIVES on {nT}/200 (need >=190)")
    from collections import Counter
    ctT = Counter(r["verdict"] for r in rt)
    ctF = Counter(r["verdict"] for r in rf)
    miss = [{"rep": r["rep"], "verdict": r["verdict"],
             "null_med0": r.get("null_med0"), "p0": r.get("p0"),
             "obs_or0": r.get("obs_or0")}
            for r in rt if r["verdict"] != "SURVIVES"]
    print("  control-T verdict counts:", dict(ctT))
    print("  control-T misses:", miss)
    out["control_F"]["verdict_counts"] = dict(ctF)
    out["control_T"] = {"survives": nT, "need": 190,
                        "median_null_med": float(np.median(
                            [r["null_med0"] for r in rt
                             if r["verdict"] != "NA"])),
                        "verdict_counts": dict(ctT), "misses": miss,
                        "passes": bool(nT >= 190)}
    out["admissible"] = bool(out["control_F"]["passes"]
                             and out["control_T"]["passes"])
    print(f"ADMISSIBLE: {out['admissible']}")

    # ------------------------------------------------------- the real panel
    B = _G["B"]
    ev_rows = _G["ev_rows"]
    bins, widths = C.build_bins(B)
    lagged = {}
    for k, r in zip(_G["ev_keys"], ev_rows):
        v, full = B.lagged_pctl_row(r)
        lagged[k] = {"lagged_pctl": round(float(v), 4),
                     "full_five_returns": bool(full),
                     "bin": int(bins[B.per[r]][int(r)]),
                     "nbins_in_period": widths[B.per[r]]["nbins"],
                     "active_firms": widths[B.per[r]]["active"]}
    obs0, obsauc0 = C.fit_h0_riskset(B, ev_rows)
    obs4, obsauc4, n4 = C.fit_h_casecontrol(B, ev_rows, 4)
    n0v, n4v, a0v, a4v, st = C.run_null(B, ev_rows, bins, 0)
    res = {}
    for tag, nullv, obs, floor, aull, aobs in (
            ("h0", n0v, obs0, 2.25, a0v, obsauc0),
            ("h4", n4v, obs4, 2.33, a4v, obsauc4)):
        nv = nullv[np.isfinite(nullv)]
        av = aull[np.isfinite(aull)]
        med = float(np.median(nv))
        p = C.addone(int((nv >= obs).sum()), len(nv))
        pa = C.addone(int((av >= aobs).sum()), len(av))
        res[tag] = {"observed_or": float(obs), "null_median": med,
                    "null_p95": float(np.percentile(nv, 95)),
                    "null_max": float(nv.max()),
                    "matched_p": float(p), "draws": int(len(nv)),
                    "observed_auc": float(aobs),
                    "null_auc_median": float(np.median(av)),
                    "null_auc_p95": float(np.percentile(av, 95)),
                    "matched_auc_p": float(pa),
                    "verdict": C.verdict(med, p, floor)}
        print(f"  {tag}: obs {obs:.3f} null med {med:.3f} p {p:.4f} "
              f"-> {res[tag]['verdict']}")
    # The paper's own risk set differs from the pseudo-exiter rule by one row
    # (a roster row that is post-onset but not after its event return), so the
    # paper-convention observed value is recorded beside the internal one.
    cc0 = _G["cc"]
    ev0, exr0, post0 = V.build_events(cc0)
    risk = cc0.drop(index=post0).copy()
    risk["event"] = 0
    risk.loc[risk.index.isin(ev_rows), "event"] = 1
    Xp, yp, gp, ngp = V.design(risk[risk["z"].notna()], ["z"])
    res["h0"]["observed_or_paper_riskset"] = float(
        V.fit_or(Xp, yp, gp, ngp, col=1)[0])
    nvv = n0v[np.isfinite(n0v)]
    res["h0"]["matched_p_paper_riskset"] = float(C.addone(
        int((nvv >= res["h0"]["observed_or_paper_riskset"]).sum()), len(nvv)))
    out["real"] = res
    out["real"]["event_lagged_bins"] = lagged
    out["real"]["bin_widths"] = {str(t): widths[t] for t in widths}
    out["real"]["widen_events"] = int(st["widened"])
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=2, default=str)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    mp.set_start_method("fork")
    main()
