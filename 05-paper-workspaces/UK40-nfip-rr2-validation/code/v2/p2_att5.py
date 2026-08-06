"""A5, attacking C5: is the pooled positive delta_AUC an aggregation artefact?

Register A5. D = delta_AUC(pooled) - sum_s v(s) delta_AUC(s), v(s) the state's
share of pooled exposure-days, delta_AUC(s) computed entirely within state s.
Bootstrap by resampling tract clusters within state (B=1000, rng(0)). Also D
with states weighted by legacy claim count, and with any state carrying fewer
than 100 legacy claims dropped. OVERTURNED if the 95 per cent interval for D
includes zero in the exposure-weighted specification, or if D < 0.010 in any of
the three weighting specifications. Otherwise SURVIVES. Controls run first.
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
MIN_POL = 20
W1A, W1B = pd.Timestamp("2022-01-01"), pd.Timestamp("2023-01-01")


class Panel:
    def __init__(self, df):
        d = df[(df["n_pol"] >= MIN_POL) & np.isfinite(df["score"])]
        d = d.reset_index(drop=True)
        self.state = d["state"].to_numpy().astype(str)
        self.rr2 = (d["regime"].to_numpy() == "RR2")
        self.expo = d["expo"].to_numpy(float)
        self.clm = d["clm_n"].to_numpy(float)
        s = d["score"].to_numpy(float)
        u, self.code = np.unique(s, return_inverse=True)
        self.K = len(u)
        self.states = list(np.unique(self.state))
        tr = (d["state"].astype(str) + "|" + d["tract"].astype(str)).to_numpy()
        tu, inv = np.unique(tr, return_inverse=True)
        o = np.argsort(inv, kind="mergesort")
        b = np.searchsorted(inv[o], np.arange(len(tu) + 1))
        self.rows = [o[b[i]:b[i + 1]] for i in range(len(tu))]
        st_of_tract = np.array([self.state[r[0]] for r in self.rows])
        self.tr_by_state = {s: np.flatnonzero(st_of_tract == s)
                            for s in self.states}

    def draw(self, rng):
        out = []
        for s in self.states:
            t = self.tr_by_state[s]
            pick = t[rng.integers(0, len(t), len(t))]
            out.append(np.concatenate([self.rows[i] for i in pick]))
        return np.concatenate(out)


def _delta(P, idx, mask=None):
    c, r, e, n = P.code[idx], P.rr2[idx], P.expo[idx], P.clm[idx]
    if mask is not None:
        m = mask[idx]
        c, r, e, n = c[m], r[m], e[m], n[m]
    a = L.auc_codes(c[r], n[r], e[r], P.K)
    b = L.auc_codes(c[~r], n[~r], e[~r], P.K)
    return (a - b) if (np.isfinite(a) and np.isfinite(b)) else np.nan


def gap(P, idx, weights):
    """D for one weighting scheme. weights maps state -> weight."""
    pooled = _delta(P, idx)
    tot, wsum, used = 0.0, 0.0, []
    for s in P.states:
        w = weights.get(s, 0.0)
        if w <= 0:
            continue
        d = _delta(P, idx, P.state == s)
        if np.isfinite(d):
            tot += w * d
            wsum += w
            used.append(s)
    if wsum <= 0:
        return np.nan, pooled, used
    return pooled - tot / wsum, pooled, used


def weightings(P, idx):
    e, n = {}, {}
    for s in P.states:
        m = P.state[idx] == s
        e[s] = float(P.expo[idx][m].sum())
        n[s] = float(P.clm[idx][m][~P.rr2[idx][m]].sum())
    drop = {s: (e[s] if n[s] >= 100 else 0.0) for s in P.states}
    return {"exposure": e, "legacy_claims": n, "drop_thin_states": drop}


def evaluate(P, seed=SEED):
    idx0 = np.arange(len(P.state))
    W = weightings(P, idx0)
    point = {k: gap(P, idx0, w) for k, w in W.items()}
    rng = np.random.default_rng(seed)
    acc = []
    for _ in range(B):
        idx = P.draw(rng)
        w = weightings(P, idx)["exposure"]
        acc.append(gap(P, idx, w)[0])
    v = np.asarray(acc, float)
    v = v[np.isfinite(v)]
    ci = [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
    D_exp = point["exposure"][0]
    inc_zero = ci[0] <= 0 <= ci[1]
    any_small = any((not np.isfinite(point[k][0])) or point[k][0] < 0.010
                    for k in point)
    verdict = "OVERTURNED" if (inc_zero or any_small) else "SURVIVES"
    return {"D": {k: (None if not np.isfinite(v0[0]) else float(v0[0]))
                  for k, v0 in point.items()},
            "pooled_delta_auc": float(point["exposure"][1]),
            "states_used": point["exposure"][2],
            "ci_exposure": ci, "interval_includes_zero": bool(inc_zero),
            "any_spec_below_0.010": bool(any_small),
            "D_exposure": None if not np.isfinite(D_exp) else float(D_exp),
            "verdict": verdict}


def real_panel():
    pol, clm = L.load()
    book = pol[(pol["eff"] >= pd.Timestamp("2021-01-01"))
               & (pol["eff"] < W1B)]
    return L.cell_panel(book, clm, "tract", W1A, W1B)


def synth(df, mode, seed=SEED):
    """mode 'flat': one score distribution and one base rate in every state.
    mode 'simpson': state score levels and base rates rise sharply together
    for the RR2.0 book while the legacy book's frequency is flat across states,
    so only RR2.0 earns the between-state signal. Both regimes share one score
    distribution and one score-to-claim link inside every state, so the
    within-state delta_AUC is exactly zero by construction."""
    rng = np.random.default_rng(seed)
    d = df[(df["n_pol"] >= MIN_POL)].reset_index(drop=True).copy()
    st = d["state"].to_numpy().astype(str)
    states = list(np.unique(st))
    rr2 = (d["regime"].to_numpy() == "RR2")
    eps = rng.normal(0, 1, len(d))
    if mode == "flat":
        mu = {s: 0.0 for s in states}
        b_rr2 = {s: 0.02 for s in states}
        b_leg = {s: 0.02 for s in states}
    else:
        order = sorted(states)
        mu = {s: 1.0 * i for i, s in enumerate(order)}
        b_rr2 = {s: 0.004 * (3.0 ** i) for i, s in enumerate(order)}
        b_leg = {s: 0.004 * (3.0 ** 2.5) for s in order}
    d["score"] = np.array([mu[s] for s in st]) + eps
    base = np.where(rr2, np.array([b_rr2[s] for s in st]),
                    np.array([b_leg[s] for s in st]))
    lam = (d["expo"].to_numpy(float) * base * np.exp(0.8 * eps))
    d["clm_n"] = rng.poisson(np.clip(lam, 0, None)).astype(float)
    d["clm_paid"] = d["clm_n"] * 1000.0
    return d


def main():
    print("=" * 74)
    print("A5 on C5  -  controls first")
    print("=" * 74)
    df = real_panel()
    res = {"attack": "A5", "claim": "C5"}
    cf = evaluate(Panel(synth(df, "flat")))
    print(f"  CLAIM-FALSE control (one score law and base rate everywhere): "
          f"D={cf['D_exposure']:+.4f} CI [{cf['ci_exposure'][0]:+.4f}, "
          f"{cf['ci_exposure'][1]:+.4f}] -> {cf['verdict']}")
    ct = evaluate(Panel(synth(df, "simpson")))
    print(f"  CLAIM-TRUE  control (state base rates and score scales differ, "
          f"zero within-state contrast): D={ct['D_exposure']:+.4f} "
          f"CI [{ct['ci_exposure'][0]:+.4f}, {ct['ci_exposure'][1]:+.4f}] "
          f"-> {ct['verdict']}")
    res["control_false"], res["control_true"] = cf, ct
    ok = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    res["admissible"] = bool(ok)
    if not ok:
        res["verdict"] = "INADMISSIBLE"
        print("\n  ADMISSIBILITY FAILED - real data not touched.")
    else:
        r = evaluate(Panel(df))
        res["real"] = r
        res["verdict"] = r["verdict"]
        print(f"\n  REAL: pooled delta_AUC={r['pooled_delta_auc']:+.4f}; "
              + " ".join(f"D[{k}]={v:+.4f}" for k, v in r["D"].items()
                         if v is not None)
              + f"; CI [{r['ci_exposure'][0]:+.4f}, "
                f"{r['ci_exposure'][1]:+.4f}] -> {r['verdict']}")
    (L.RESULTS / "v2p2_att5.json").write_text(
        json.dumps(res, indent=2, default=float))
    return res


if __name__ == "__main__":
    main()
