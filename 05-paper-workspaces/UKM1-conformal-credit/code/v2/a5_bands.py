"""A5: the equal-reliability spread is a max-minus-min over four groups.

Registered condition (A5):
  OVERTURNED if the observed pooled spread sits below the 95th percentile of its
    permutation null, OR the observed reduction ratio sits below the 95th
    percentile of its permutation null.
  WEAKENED   if either percentile lies in [90, 95).
  SURVIVES   if both exceed the 95th percentile.
B >= 1000 permutations of the band labels holding the four band sizes fixed.
Band edges are read from the paper's own banding rule, not retyped.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import (FEATURES, PAPER, SEED, cp, dump, label_at, load_panel, mx,
                     worst)  # noqa: E402

H = 60
B = 1000
SEEDS = list(range(1000, 1000 + B))


def derive_bands():
    """Credit-score band edges read from the paper's own fairness script."""
    t = (PAPER / "code/run_m1_repair_fairness.py").read_text()
    m = re.search(r"bands = \[([^\]]*)\]", t)
    return [tuple(int(x) for x in p) for p in re.findall(r"\((\d+), (\d+)\)", m.group(1))]


def band_of(scores, bands):
    b = np.full(len(scores), None, dtype=object)
    for lo, hi in bands:
        b = np.where((scores >= lo) & (scores < hi), f"{lo}-{hi}", b)
    return b


def spreads(p1_c, y_c, band_c, p1_t, y_t, band_t, alpha=0.1):
    """Identical code path: pooled per-class threshold versus Mondrian per-band
    per-class thresholds, then the max-minus-min default-class spread."""
    def qk(p, y):
        return {0: cp.conformal_quantile(p[y == 0], alpha),
                1: cp.conformal_quantile(1.0 - p[y == 1], alpha)}
    qp = qk(p1_c, y_c)
    cov_pool, cov_mond = {}, {}
    for b in np.unique(band_t):
        mt = band_t == b
        dd = mt & (y_t == 1)
        if dd.sum() == 0:
            continue
        s = 1.0 - p1_t[dd]
        cov_pool[b] = float(np.mean(s <= qp[1]))
        mc = band_c == b
        qb = qk(p1_c[mc], y_c[mc]) if mc.sum() > 0 else qp
        cov_mond[b] = float(np.mean(s <= qb[1]))
    vp, vm = list(cov_pool.values()), list(cov_mond.values())
    sp = max(vp) - min(vp)
    sm = max(vm) - min(vm)
    return sp, sm, (sp / sm if sm > 0 else np.inf), cov_pool, cov_mond


def a5_run(p1_c, y_c, band_c, p1_t, y_t, band_t, alpha=0.1):
    sp, sm, ratio, cp_, cm_ = spreads(p1_c, y_c, band_c, p1_t, y_t, band_t, alpha)
    null_sp, null_ratio = [], []
    n_c, n_t = len(band_c), len(band_t)
    allb = np.concatenate([band_c, band_t])
    for sd in SEEDS:
        rs = np.random.default_rng(sd)
        perm = rs.permutation(allb)
        bc, bt = perm[:n_c], perm[n_c:]
        s1, s2, r, _, _ = spreads(p1_c, y_c, bc, p1_t, y_t, bt, alpha)
        null_sp.append(s1)
        null_ratio.append(r)
    null_sp = np.array(null_sp)
    null_ratio = np.array(null_ratio, dtype=float)
    pct_sp = 100.0 * float(np.mean(null_sp <= sp))
    pct_r = 100.0 * float(np.mean(null_ratio <= ratio))
    v = []
    if pct_sp < 95.0 or pct_r < 95.0:
        v.append("OVERTURNED")
    if 90.0 <= pct_sp < 95.0 or 90.0 <= pct_r < 95.0:
        v.append("WEAKENED")
    if pct_sp > 95.0 and pct_r > 95.0:
        v.append("SURVIVES")
    if not v:
        v.append("WEAKENED")
    return {"verdict": worst(v), "B": B, "pooled_spread": sp, "mondrian_spread": sm,
            "reduction_ratio": float(ratio), "pct_pooled_spread": pct_sp,
            "pct_ratio": pct_r, "null_spread_p95": float(np.percentile(null_sp, 95)),
            "null_ratio_p95": float(np.percentile(null_ratio, 95)),
            "cov_pooled": cp_, "cov_mondrian": cm_}


def build_real():
    df0 = load_panel()
    df = df0[df0["date"] <= 202009].copy()
    df["y"] = label_at(df, H)
    pre = df[df["reg"] == "pre_gfc"].sample(frac=1.0, random_state=SEED)
    train = pre.iloc[:300_000]
    model = HistGradientBoostingClassifier(random_state=SEED, max_iter=300).fit(
        train[FEATURES], train["y"])
    bands = derive_bands()
    fs = pre.iloc[360_000:520_000].copy()
    fs = fs[fs["credit_score"].notna()]
    fs["band"] = band_of(fs["credit_score"].values, bands)
    fs = fs[fs["band"].notna()]
    fs["p1"] = model.predict_proba(fs[FEATURES])[:, 1]
    fc, ft = fs.iloc[:80_000], fs.iloc[80_000:]
    return (fc["p1"].values, fc["y"].values, fc["band"].values,
            ft["p1"].values, ft["y"].values, ft["band"].values, bands)


def constructed_groups(p1, y, q1, sizes, targets, seed):
    """CONTROL, CLAIM TRUE: groups defined by binning the loan's own LAC
    nonconformity score relative to the pooled quantile, so that default-class
    coverage is the target by construction, at the same four sizes."""
    n = len(y)
    s = 1.0 - p1
    d_idx = np.where(y == 1)[0]
    cov = s[d_idx] <= q1
    cov_sorted = d_idx[cov][np.argsort(s[d_idx[cov]])]            # ascending score
    unc_sorted = d_idx[~cov][np.argsort(-s[d_idx[~cov]])]         # descending score
    g = np.full(n, None, dtype=object)
    names = [f"g{i}" for i in range(len(targets))]
    nd = len(d_idx)
    share = np.array(sizes, float) / np.sum(sizes)
    ci = ui = 0
    for name, tgt, sh in zip(names, targets, share):
        want = int(nd * sh)
        k = min(int(round(tgt * want)), len(cov_sorted) - ci)
        m = min(want - k, len(unc_sorted) - ui)
        g[cov_sorted[ci:ci + k]] = name
        g[unc_sorted[ui:ui + m]] = name
        ci += k
        ui += m
    rs = np.random.default_rng(seed)
    rest = np.where(g == None)[0]  # noqa: E711
    rs.shuffle(rest)
    cuts = np.cumsum((share * len(rest)).astype(int))[:-1]
    for name, blk in zip(names, np.split(rest, cuts)):
        g[blk] = name
    return g


def main():
    out = {"horizon": H, "B": B, "controls": {}, "real": {}}
    p1c, yc, bc, p1t, yt, bt, bands = build_real()
    out["bands"] = [list(b) for b in bands]
    sizes = [int(np.sum(bc == b)) for b in sorted(set(bc))]

    # CONTROL, CLAIM FALSE: groups assigned at random once, same four sizes.
    rs = np.random.default_rng(555)
    allb = np.concatenate([bc, bt])
    rnd = rs.permutation(allb)
    out["controls"]["claim_false"] = a5_run(p1c, yc, rnd[:len(bc)], p1t, yt, rnd[len(bc):])

    # CONTROL, CLAIM TRUE: score-binned groups with coverages 0.98/0.90/0.70/0.55.
    q1 = cp.conformal_quantile(1.0 - p1c[yc == 1], 0.1)
    tg = [0.98, 0.90, 0.70, 0.55]
    gc = constructed_groups(p1c, yc, q1, sizes, tg, 777)
    gt = constructed_groups(p1t, yt, q1, sizes, tg, 778)
    out["controls"]["claim_true"] = a5_run(p1c, yc, gc, p1t, yt, gt)
    out["controls"]["claim_true"]["targets"] = tg

    ok = (out["controls"]["claim_true"]["verdict"] == "SURVIVES"
          and out["controls"]["claim_false"]["verdict"] == "OVERTURNED")
    out["admissible"] = bool(ok)
    if ok:
        out["real"] = a5_run(p1c, yc, bc, p1t, yt, bt)
    dump("a5", out)
    ct, cf = out["controls"]["claim_true"], out["controls"]["claim_false"]
    print(f"A5 admissible={out['admissible']} true={ct['verdict']} "
          f"(pct_sp={ct['pct_pooled_spread']:.1f} pct_r={ct['pct_ratio']:.1f}) "
          f"false={cf['verdict']} (pct_sp={cf['pct_pooled_spread']:.1f} "
          f"pct_r={cf['pct_ratio']:.1f})")
    if out["real"]:
        r = out["real"]
        print(f"  REAL pooled={r['pooled_spread']:.3f} mond={r['mondrian_spread']:.3f} "
              f"ratio={r['reduction_ratio']:.2f} pct_sp={r['pct_pooled_spread']:.1f} "
              f"pct_r={r['pct_ratio']:.1f} nullp95_sp={r['null_spread_p95']:.3f} "
              f"nullp95_r={r['null_ratio_p95']:.2f} -> {r['verdict']}")


if __name__ == "__main__":
    main()
