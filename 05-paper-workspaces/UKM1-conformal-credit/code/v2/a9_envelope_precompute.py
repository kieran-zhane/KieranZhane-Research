"""A9 stage 1. Precompute default-class coverage over the paper's full product
space, so candidate_space.py can evaluate the abstract statistic per cell.

Dimensions realised here (levels are derived in a9_envelope_space.py by AST from
the paper's own sources; this stage just runs the pipeline over them):
  seed    0..7   from run_referee_response.py `seeds = list(range(8))`
  H       36,60  from run_multiregime_coverage.py `for H in (36, 60)`
  alpha   .1,.2  from all three sources' `for alpha in (...)`
  regime  four   from TEST_REGIMES / REGIMES module literals
  score   lac,aps from run_gse_coverage.py `for score in ("lac", "aps")`

Design per cell: the paper's HEADLINE design (run_multiregime_coverage.py):
pre_gfc shuffle(random_state=seed) -> train 300k / calib 60k / control 50k,
HistGradientBoostingClassifier(random_state=seed, max_iter=300), test draws
sample(60k, random_state=seed + i + 1) exactly as the pipeline writes
`random_state=SEED + i + 1`. seed=0 therefore reproduces the paper's own
headline cells bit for bit. The multi-seed arm's lighter refit (150k train,
max_iter=200) is NOT used; the envelope evaluates the headline estimator at
every seed. Statistic downstream: gap_pp = 100*((1-alpha) - cov_default).
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, str(Path(__file__).parent))
from _common import (PAPER, FEATURES, load_panel, label_at,  # noqa: E402
                     observed_cutoff, per_class_qhat, cc_set)
import conformal as cp  # noqa: E402
import metrics as mx    # noqa: E402

t0 = time.time()
SEEDS = list(range(8))
HORIZONS = (36, 60)
ALPHAS = (0.1, 0.2)
SCORES = ("lac", "aps")
TEST_REGIMES = ["gfc", "post_gfc_calm", "covid_forbearance", "rate_shock"]

df = load_panel()


def aps_class_scores(P, rng):
    """APS score of EVERY class for each row, one shared u per row (mirrors
    cp._aps_membership's randomisation exactly)."""
    P = np.asarray(P, float)
    n, K = P.shape
    order = np.argsort(-P, axis=1)
    sorted_P = np.take_along_axis(P, order, axis=1)
    cum = np.cumsum(sorted_P, axis=1)
    u = rng.uniform(size=(n, 1))
    rank_scores = cum - u * sorted_P          # score at each descending rank
    ranks = np.argsort(order, axis=1)         # ranks[i, class] = position
    return np.take_along_axis(rank_scores, ranks, axis=1)


table = {}
for H in HORIZONS:
    cutoff = observed_cutoff(H)
    dh = df[df["date"] <= cutoff].copy()
    dh["y"] = label_at(dh, H)
    obs = [r for r in TEST_REGIMES
           if (dh["reg"] == r).sum() > 2000]
    print(f"[H={H}] cutoff {cutoff}; observable test regimes {obs}", flush=True)

    for sd in SEEDS:
        pre = dh[dh["reg"] == "pre_gfc"].sample(frac=1.0, random_state=sd)
        train = pre.iloc[:300_000]
        calib = pre.iloc[300_000:360_000]
        control = pre.iloc[360_000:410_000]
        model = HistGradientBoostingClassifier(random_state=sd, max_iter=300)
        model.fit(train[FEATURES], train["y"])

        def P(d):
            p1 = model.predict_proba(d[FEATURES])[:, 1]
            return np.column_stack([1.0 - p1, p1])

        Pc, yc = P(calib), calib["y"].values
        cells = {"pre_gfc_control": (P(control), control["y"].values)}
        for i, r in enumerate(TEST_REGIMES):
            if r not in obs:
                continue
            d = dh[dh["reg"] == r].sample(
                min(60_000, int((dh["reg"] == r).sum())), random_state=sd + i + 1)
            cells[r] = (P(d), d["y"].values)

        for score in SCORES:
            for alpha in ALPHAS:
                rngq = np.random.default_rng(sd)
                qk = per_class_qhat(Pc, yc, alpha, score=score, rng=rngq)
                for name, (Pt, y) in cells.items():
                    if score == "lac":
                        S = cc_set(Pt, qk)
                    else:
                        sc = aps_class_scores(Pt, np.random.default_rng(sd))
                        S = np.zeros_like(Pt, bool)
                        for k in (0, 1):
                            S[:, k] = sc[:, k] <= qk[k]
                    cc = mx.group_coverage(S, y, y)
                    key = f"{sd}|{H}|{alpha}|{score}|{name}"
                    table[key] = {
                        "n": int(len(y)), "n_def": int(y.sum()),
                        "cov_default": cc.get(1, {}).get("coverage"),
                        "cov_nondefault": cc.get(0, {}).get("coverage"),
                        "marginal": mx.marginal_coverage(S, y)}
        gfc_key = f"{sd}|{H}|0.1|lac|gfc"
        ctl_key = f"{sd}|{H}|0.1|lac|pre_gfc_control"
        print(f"  seed {sd}: ctrl covD={table[ctl_key]['cov_default']:.3f} "
              f"gfc covD={table[gfc_key]['cov_default']:.3f}", flush=True)
    del dh

out = {"seeds": SEEDS, "horizons": list(HORIZONS), "alphas": list(ALPHAS),
       "scores": list(SCORES), "regimes": TEST_REGIMES, "table": table}
with open(PAPER / "results/envelope_cov_table.json", "w") as f:
    json.dump(out, f, indent=1, default=float)
print(f"DONE in {round(time.time() - t0, 1)}s; {len(table)} cell records "
      f"-> results/envelope_cov_table.json", flush=True)
