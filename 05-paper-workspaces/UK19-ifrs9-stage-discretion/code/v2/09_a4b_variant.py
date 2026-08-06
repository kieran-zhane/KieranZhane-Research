"""A4 part b, secondary reading, not adjudicated.

The registered claim-false control adds ONE pure noise feature; the published
comparison adds TWO features (style and deviation). This runs the two-noise
variant so that the control's failure cannot be put down to the feature count.
"""

import json
import os
import sys
import time

import numpy as np
from scipy import stats
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2common as V  # noqa: E402
sys.path.insert(0, V.CODE)
from common import qshift  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
p = V.load_panel()
MIX, QUALITY = V.control_blocks(p)
PERIODS = sorted(p.Period.unique())
MID = PERIODS[len(PERIODS) // 2]
r_pool, _, _ = V.residualise(p, "s2_share", MIX + QUALITY)
pp = p.copy()
pp["s2_resid_pooled"] = r_pool
idx = p.set_index(["LEI_Code", "Period"])
fut = {}
for lei, per in idx.index:
    t = qshift(per, 4)
    if (lei, t) in idx.index:
        fut[(lei, per)] = (float(idx.loc[(lei, t), "s3_share"])
                           - float(idx.loc[(lei, per), "s3_share"]))
pp["d_s3_4q"] = [fut.get((l, q), np.nan) for l, q in zip(pp.LEI_Code, pp.Period)]
st = pp[pp.Period < MID].groupby("LEI_Code")["s2_resid_pooled"].agg(["mean", "size"])
st = st[st["size"] >= 3]["mean"].rename("style_h1")
d = pp.merge(st, on="LEI_Code", how="left")
d["s2_dev"] = d["s2_resid_pooled"] - d["style_h1"]
ev = d[d.Period >= MID].dropna(subset=["d_s3_4q", "style_h1", "s2_dev"]).copy()
ev["event"] = (ev["d_s3_4q"] > 0.005).astype(int)
rs0 = np.random.default_rng(V.SEED)
ev["noise1"] = rs0.normal(size=len(ev))
ev["noise2"] = rs0.normal(size=len(ev))
BASE = QUALITY + ["w_dilutive", "w_nfc", "w_households", "log_assets", "irb_share"]


def auc(s, y):
    r = stats.rankdata(s)
    n1 = float(y.sum())
    n0 = float(len(y) - n1)
    return float((r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)) if n1 and n0 else np.nan


def cv_delta(dd, gid, extra):
    y = dd["event"].to_numpy()
    Xb = np.column_stack([np.nan_to_num(dd[c].to_numpy(float),
                                        nan=float(np.nanmedian(dd[c].to_numpy(float))))
                          for c in BASE])
    Xe = np.column_stack([dd[c].to_numpy(float) for c in extra])
    fb, fe = [], []
    for tr, te in GroupKFold(n_splits=5).split(Xb, y, groups=gid):
        if y[te].sum() < 3 or y[te].sum() == len(te):
            continue
        for X, store in ((Xb, fb), (np.column_stack([Xb, Xe]), fe)):
            sc = StandardScaler().fit(X[tr])
            m = LogisticRegression(max_iter=2000, C=1.0, random_state=V.SEED)
            m.fit(sc.transform(X[tr]), y[tr])
            store.append(auc(m.predict_proba(sc.transform(X[te]))[:, 1], y[te]))
    return float(np.mean(fe) - np.mean(fb)) if fb and fe else np.nan


banks = ev.LEI_Code.unique()
pos = {b: np.flatnonzero((ev.LEI_Code == b).to_numpy()) for b in banks}
rs = np.random.default_rng(V.SEED)
vals = []
t0 = time.time()
for i in range(1000):
    pick = rs.choice(len(banks), size=len(banks), replace=True)
    rows, gid = [], []
    for j, bi in enumerate(pick):
        ix = pos[banks[bi]]
        rows.append(ix)
        gid.append(np.full(len(ix), j))
    v = cv_delta(ev.iloc[np.concatenate(rows)].reset_index(drop=True),
                 np.concatenate(gid), ["noise1", "noise2"])
    if np.isfinite(v):
        vals.append(v)
v = np.array(vals)
lo, hi = float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))
res = {"point": cv_delta(ev, ev.LEI_Code.to_numpy(), ["noise1", "noise2"]),
       "lo": lo, "hi": hi, "width": hi - lo, "reps": int(len(v))}
print(f"two pure noise features: point {res['point']:+.4f}, 95 per cent "
      f"[{lo:+.4f}, {hi:+.4f}], width {res['width']:.4f} [{time.time()-t0:.0f}s]")
print(f"registered claim-false condition needs width above 0.05: {res['width'] > 0.05}")
with open(os.path.join(HERE, "a4b_variant.json"), "w") as f:
    json.dump(res, f, indent=2, default=float)
