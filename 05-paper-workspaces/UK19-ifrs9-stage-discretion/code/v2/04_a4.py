"""A4: the predictive null and the "costs discrimination" claim.

Part a: attenuation-corrected minimum detectable effect.
Part b: bank-clustered bootstrap of the area-under-the-curve delta.

FALSIFICATION (register, verbatim).
  Part a: OVERTURNED if MDE_corrected exceeds 0.50 of the outcome's own standard
    deviation; WEAKENED in (0.35, 0.50]; SURVIVES at most 0.35.
  Part b: OVERTURNED if the 95 per cent bootstrap interval contains zero and its
    width exceeds 0.05; WEAKENED if it contains zero with width at most 0.05;
    SURVIVES if it excludes zero.
  Overall verdict is the worse of the two parts.

Controls first, unchanged. Deterministic, SEED = 0.
"""

import json
import os
import sys
import time

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E  # noqa: E402
import v2common as V  # noqa: E402
from a1lib import full_design  # noqa: E402
sys.path.insert(0, V.CODE)
from common import qshift  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
p = V.load_panel()
MIX, QUALITY = V.control_blocks(p)
PERIODS = sorted(p.Period.unique())
MID = PERIODS[len(PERIODS) // 2]
out = {"attack": "A4", "seed": V.SEED}

# --------------------------------------------- rebuild the evaluation sample
h1 = p[p.Period < MID].reset_index(drop=True)
h2 = p[p.Period >= MID].reset_index(drop=True)
r1, beta_ctl, spec, med, xl, _ = V.fit_half(h1, "s2_share", MIX + QUALITY, None, p)
r_pool, k_pool, _ = V.residualise(p, "s2_share", MIX + QUALITY)
pp = p.copy()
pp["s2_resid_pooled"] = r_pool
idx = p.set_index(["LEI_Code", "Period"])
fut = {}
for lei, per in idx.index:
    tgt = qshift(per, 4)
    if (lei, tgt) in idx.index:
        fut[(lei, per)] = (float(idx.loc[(lei, tgt), "s3_share"])
                           - float(idx.loc[(lei, per), "s3_share"]))
pp["d_s3_4q"] = [fut.get((l, q), np.nan) for l, q in zip(pp.LEI_Code, pp.Period)]
st = pp[pp.Period < MID].groupby("LEI_Code")["s2_resid_pooled"].agg(["mean", "size"])
st = st[st["size"] >= 3]["mean"].rename("style_h1")
d = pp.merge(st, on="LEI_Code", how="left")
d["s2_dev"] = d["s2_resid_pooled"] - d["style_h1"]
ev = d[d.Period >= MID].dropna(subset=["d_s3_4q", "style_h1", "s2_dev"]).copy()
sd_out = float(ev["d_s3_4q"].std(ddof=1))
print(f"evaluation sample rebuilt: {len(ev)} bank-quarters, {ev.LEI_Code.nunique()} banks, "
      f"outcome sd {100*sd_out:.3f} pp")


def design(dfr, cols):
    X = [np.ones((len(dfr), 1))]
    names = ["const"]
    qd = pd.get_dummies(dfr["Period"], drop_first=True).astype(float)
    X.append(qd.to_numpy())
    names += [f"Q_{c}" for c in qd.columns]
    for c in cols:
        v = dfr[c].to_numpy(float)
        miss = ~np.isfinite(v)
        if miss.all():
            continue
        mm = float(np.nanmedian(v[np.isfinite(v)]))
        X.append(np.where(miss, mm, v)[:, None])
        names.append(c)
        if miss.any():
            X.append(miss.astype(float)[:, None])
            names.append(c + "_missing")
    return np.hstack(X), names


def ols_cluster_p(y, X, clusters, j):
    XtXi = np.linalg.pinv(X.T @ X)
    beta = XtXi @ (X.T @ y)
    u = y - X @ beta
    meat = np.zeros((X.shape[1], X.shape[1]))
    cl = pd.Series(clusters)
    for _, ix in cl.groupby(cl).indices.items():
        s = X[ix].T @ u[ix]
        meat += np.outer(s, s)
    G, (n, k) = cl.nunique(), X.shape
    scale = (G / max(G - 1, 1)) * ((n - 1) / max(n - k, 1))
    Vm = XtXi @ (scale * meat) @ XtXi
    se = float(np.sqrt(max(Vm[j, j], 0.0)))
    t = beta[j] / se if se > 0 else 0.0
    return float(beta[j]), se, float(2 * (1 - stats.t.cdf(abs(t), df=max(G - 1, 1))))


# =============================================== PART A: reliability of style
print("\n== part a: reliability of the first-half style estimate")
codes1, banks1 = pd.factorize(h1.LEI_Code)
Qh1 = E.basis(full_design(h1, MIX + QUALITY))
res1, k1 = E.resid_on_basis(Qh1, h1.s2_share.to_numpy(float))
rho_an = {}
for min_obs in (3, 4):
    vc = E.vc_fast(codes1, res1, k1, min_obs=min_obs)
    cnt = np.bincount(codes1)
    Tk = cnt[cnt >= min_obs]
    Tbar = float(len(Tk) / np.sum(1.0 / Tk))
    rho = Tbar * vc["sigma2_mu"] / (Tbar * vc["sigma2_mu"] + vc["sigma2_eps"])
    rho_an[min_obs] = {"T_bar_harmonic": Tbar, "sigma2_mu": vc["sigma2_mu"],
                       "sigma2_eps": vc["sigma2_eps"], "rho": float(rho),
                       "n_banks": vc["n_banks"]}
    print(f"  analytic (min {min_obs} quarters): T_bar {Tbar:.2f}, "
          f"sigma_mu {100*np.sqrt(vc['sigma2_mu']):.2f} pp, "
          f"sigma_eps {100*np.sqrt(vc['sigma2_eps']):.2f} pp, rho = {rho:.4f}")

qs1 = sorted(h1.Period.unique())
A_q, B_q = qs1[0:5], qs1[6:11]
per = h1.Period.to_numpy()
mA, mB = np.isin(per, A_q), np.isin(per, B_q)
ma, oka, _ = E.bank_means(codes1[mA], res1[mA], 3)
mb, okb, _ = E.bank_means(codes1[mB], res1[mB], 3)
ok = oka & okb
r_ab = E.pearson(ma[ok], mb[ok])
rho_sb = 2 * r_ab / (1 + r_ab)
print(f"  empirical: quarters {A_q[0]}..{A_q[-1]} vs {B_q[0]}..{B_q[-1]} on "
      f"{int(ok.sum())} banks, r = {r_ab:.4f}, Spearman-Brown rho = {rho_sb:.4f}")
rho_best = max(max(v["rho"] for v in rho_an.values()), rho_sb)
mde_corr = 0.26 / rho_best
print(f"  larger reliability = {rho_best:.4f}; MDE_corrected = 0.26 / rho = "
      f"{mde_corr:.4f} outcome SD")

# ---- positive controls, part a
NDRAW = 200
Xc_base = ["style_h1", "s2_dev"] + QUALITY + ["w_dilutive", "log_assets"]
Xfull, names = design(ev, Xc_base)
j_style = names.index("style_h1")
ev_codes, _ = pd.factorize(ev.LEI_Code)
nb_ev = ev_codes.max() + 1
clusters = ev.LEI_Code.to_numpy()


def power_sim(effect_sd, reliability, ndraw=NDRAW):
    """Fraction of draws reaching 5 per cent significance on the style term."""
    sig = 0
    for j in range(ndraw):
        rs = np.random.default_rng(7000 + j)
        z = rs.normal(size=nb_ev)
        zr = z[ev_codes]
        y = effect_sd * sd_out * zr + rs.normal(0, sd_out * np.sqrt(max(1 - effect_sd ** 2, 0.01)),
                                                size=len(ev))
        if reliability >= 1.0:
            x = zr
        else:
            x = zr + rs.normal(0, np.sqrt((1 - reliability) / reliability), size=nb_ev)[ev_codes]
        Xs = Xfull.copy()
        Xs[:, j_style] = x
        _, _, pv = ols_cluster_p(y, Xs, clusters, j_style)
        sig += int(pv < 0.05)
    return sig / ndraw


t0 = time.time()
pw_false = power_sim(0.30, rho_best)
v_a_false = "OVERTURNED" if mde_corr > 0.50 else ("WEAKENED" if mde_corr > 0.35 else "SURVIVES")
print(f"\n  control a, CLAIM FALSE (true effect 0.30 SD, regressor at the observed "
      f"reliability {rho_best:.3f}): significant in {100*pw_false:.1f} per cent of "
      f"{NDRAW} draws [{time.time()-t0:.0f}s]")
print(f"    a majority miss it: {pw_false < 0.5}; attack verdict on this construction: "
      f"{v_a_false} (must be OVERTURNED)")
pw_true = power_sim(0.0, 1.0)
mde_true = 0.26 / 1.0
v_a_true = "SURVIVES" if mde_true <= 0.35 else "fails"
print(f"  control a, CLAIM TRUE (true effect zero, regressor without error): "
      f"non-significant in {100*(1-pw_true):.1f} per cent of {NDRAW} draws; "
      f"MDE_corrected = {mde_true:.3f} -> {v_a_true} (must be SURVIVES)")
ctrl_a_false_ok = bool(pw_false < 0.5 and v_a_false == "OVERTURNED")
ctrl_a_true_ok = bool((1 - pw_true) >= 0.95 and v_a_true == "SURVIVES")
verdict_a = "OVERTURNED" if mde_corr > 0.50 else ("WEAKENED" if mde_corr > 0.35 else "SURVIVES")
out["part_a"] = {"analytic": rho_an, "empirical_split_r": float(r_ab),
                 "empirical_spearman_brown_rho": float(rho_sb),
                 "rho_used": float(rho_best), "mde_corrected": float(mde_corr),
                 "control_claim_false": {"power": pw_false, "verdict": v_a_false,
                                         "passes": ctrl_a_false_ok},
                 "control_claim_true": {"non_significant_share": 1 - pw_true,
                                        "verdict": v_a_true, "passes": ctrl_a_true_ok},
                 "verdict": verdict_a if (ctrl_a_false_ok and ctrl_a_true_ok) else "INADMISSIBLE"}
print(f"  PART A verdict: {out['part_a']['verdict']}")

# =========================================== PART B: bootstrap of the AUC delta
print("\n== part b: bank-clustered bootstrap of the area-under-the-curve delta")
ev["event"] = (ev["d_s3_4q"] > 0.005).astype(int)
BASE_COLS = QUALITY + ["w_dilutive", "w_nfc", "w_households", "log_assets", "irb_share"]


def auc(score, label):
    r = stats.rankdata(score)
    n1 = float(label.sum())
    n0 = float(len(label) - n1)
    if n1 == 0 or n0 == 0:
        return np.nan
    return float((r[label == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def cv_delta(dd, gid, extra, destroy=False, dnoise=1.0, seed=0):
    """Grouped five-fold cross-validated AUC delta, exactly the paper's routine."""
    y = dd["event"].to_numpy()
    if y.sum() < 10:
        return np.nan
    Xb = np.column_stack([np.nan_to_num(dd[c].to_numpy(float),
                                        nan=float(np.nanmedian(dd[c].to_numpy(float))))
                          for c in BASE_COLS])
    Xe = np.column_stack([np.nan_to_num(dd[c].to_numpy(float),
                                        nan=float(np.nanmedian(dd[c].to_numpy(float))))
                          for c in extra]) if extra else None
    fb, fe = [], []
    for tr, te in GroupKFold(n_splits=5).split(Xb, y, groups=gid):
        if y[te].sum() < 3 or y[te].sum() == len(te):
            continue
        for X, store in ((Xb, fb), (np.column_stack([Xb, Xe]) if Xe is not None else Xb, fe)):
            if destroy and store is fe:
                sign = np.ones(len(y))
                sign[te] = -1.0
                rr = np.random.default_rng(seed)
                X = np.column_stack([Xb, sign * (2 * y - 1)
                                     + rr.normal(0, dnoise, size=len(y))])
            sc = StandardScaler().fit(X[tr])
            m = LogisticRegression(max_iter=2000, C=1.0, random_state=V.SEED)
            m.fit(sc.transform(X[tr]), y[tr])
            store.append(auc(m.predict_proba(sc.transform(X[te]))[:, 1], y[te]))
    if not fb or not fe:
        return np.nan
    return float(np.mean(fe) - np.mean(fb))


def boot(extra, destroy=False, reps=1000, tag="", dnoise=1.0):
    banks = ev.LEI_Code.unique()
    pos = {b: np.flatnonzero((ev.LEI_Code == b).to_numpy()) for b in banks}
    rs = np.random.default_rng(V.SEED)
    vals = []
    t0 = time.time()
    for i in range(reps):
        pick = rs.choice(len(banks), size=len(banks), replace=True)
        rows, gid = [], []
        for j, bi in enumerate(pick):
            ix = pos[banks[bi]]
            rows.append(ix)
            gid.append(np.full(len(ix), j))
        dd = ev.iloc[np.concatenate(rows)].reset_index(drop=True)
        v = cv_delta(dd, np.concatenate(gid), extra, destroy, dnoise, seed=i)
        if np.isfinite(v):
            vals.append(v)
    v = np.array(vals)
    lo, hi = float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))
    point = cv_delta(ev, ev.LEI_Code.to_numpy(), extra, destroy, dnoise)
    print(f"  {tag}: point {point:+.4f}, "
          f"bootstrap {len(v)} draws, 95 per cent [{lo:+.4f}, {hi:+.4f}], "
          f"width {hi-lo:.4f}, share negative {(v<0).mean():.3f} [{time.time()-t0:.0f}s]")
    return {"reps": int(len(v)), "point": float(point), "lo": lo, "hi": hi, "width": hi - lo,
            "share_negative": float((v < 0).mean()), "median": float(np.median(v))}


def verdict_b(bb):
    contains0 = bb["lo"] <= 0 <= bb["hi"]
    if contains0 and bb["width"] > 0.05:
        return "OVERTURNED"
    if contains0:
        return "WEAKENED"
    return "SURVIVES"


ev["noise_feature"] = np.random.default_rng(V.SEED).normal(size=len(ev))
b_false = boot(["noise_feature"], tag="control b, CLAIM FALSE (pure noise feature)")
v_b_false = verdict_b(b_false)
print(f"    verdict {v_b_false} (must be OVERTURNED)")
cal = [(abs(cv_delta(ev, ev.LEI_Code.to_numpy(), None, True, sn) + 0.10), sn)
       for sn in (0.5, 1.0, 2.0, 3.0, 5.0, 8.0)]
sn_best = min(cal)[1]
print(f"  claim-true destruction calibrated to a delta near -0.10 at noise "
      f"{sn_best} (grid {[ (round(c,4), s) for c, s in cal ]})")
b_true = boot(None, destroy=True, dnoise=sn_best,
              tag="control b, CLAIM TRUE (feature reversed out of fold)")
v_b_true = verdict_b(b_true)
print(f"    verdict {v_b_true} (must be SURVIVES)")
ctrl_b_false_ok = v_b_false == "OVERTURNED"
ctrl_b_true_ok = v_b_true == "SURVIVES"

b_obs = boot(["style_h1", "s2_dev"], tag="OBSERVED (style and deviation added)")
v_b = verdict_b(b_obs)
out["part_b"] = {"control_claim_false": {**b_false, "verdict": v_b_false,
                                         "passes": ctrl_b_false_ok},
                 "control_claim_true": {**b_true, "verdict": v_b_true,
                                        "passes": ctrl_b_true_ok},
                 "observed": {**b_obs, "verdict": v_b},
                 "verdict": v_b if (ctrl_b_false_ok and ctrl_b_true_ok) else "INADMISSIBLE"}
print(f"  PART B verdict: {out['part_b']['verdict']}")

order = {"SURVIVES": 0, "WEAKENED": 1, "OVERTURNED": 2, "INADMISSIBLE": 3}
va, vb = out["part_a"]["verdict"], out["part_b"]["verdict"]
out["verdict"] = va if order[va] >= order[vb] else vb
print(f"\nA4 VERDICT (worse of the two parts): {out['verdict']}")
with open(os.path.join(HERE, "a4_results.json"), "w") as f:
    json.dump(out, f, indent=2, default=float)
print("wrote a4_results.json")
