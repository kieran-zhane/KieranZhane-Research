"""A2. The minimum detectable effect quoted in the abstract.

Registered in attacks/ATTACK-REGISTER-V2.md Part 3 A2.
"""

import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import binom

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WS / "code"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import SEED, sign_mde                             # noqa: E402
from prep import load_prep                                    # noqa: E402
from cells import corporate_groups, event_rows                # noqa: E402

ALPHA = 0.05
POWER = 0.80


def rejection_region(n, alpha=ALPHA, p0=0.5):
    """Exact two-sided binomial rejection region, the paper's own p-value rule
    (sum of outcomes as or less likely than the observed)."""
    pmf = binom.pmf(np.arange(n + 1), n, p0)
    pvals = np.array([pmf[pmf <= pmf[k] * (1 + 1e-9)].sum()
                      for k in range(n + 1)])
    reject = pvals <= alpha
    ks = np.flatnonzero(reject)
    lo = ks[ks < n * p0].max() if (ks < n * p0).any() else -1
    hi = ks[ks > n * p0].min() if (ks > n * p0).any() else n + 1
    return reject, int(lo), int(hi), float(pmf[reject].sum())


def exact_power(n, p, reject):
    return float(binom.pmf(np.arange(n + 1), n, p)[reject].sum())


def exact_mde(n, alpha=ALPHA, power=POWER):
    reject, _, _, _ = rejection_region(n, alpha)
    grid = np.arange(0.500, 0.9001, 0.0005)
    for p in grid:
        if exact_power(n, p, reject) >= power:
            return float(p)
    return float("nan")


res = {}
print("=" * 70)
print("A2 positive controls")
print("=" * 70)
# OVERTURNED control: the claim is false by construction at test size 0.01
rej01, lo01, hi01, size01 = rejection_region(55, alpha=0.01)
pw01 = exact_power(55, 0.685, rej01)
ctrl_over = pw01 < 0.80
print(f"OVERTURNED control (n=55, size 0.01): power at 0.685 = {pw01:.4f} "
      f"< 0.80 -> {ctrl_over}")
# SURVIVES control: the claim is true by construction at a quoted MDE of 0.70
rej05, lo05, hi05, size05 = rejection_region(55, alpha=ALPHA)
pw070 = exact_power(55, 0.70, rej05)
ctrl_surv = pw070 >= 0.80
print(f"SURVIVES control (n=55, quoted MDE 0.70): power = {pw070:.4f} "
      f">= 0.80 -> {ctrl_surv}")
ADMISSIBLE = ctrl_over and ctrl_surv
print(f"A2 admissible: {ADMISSIBLE}")

print()
print("=" * 70)
print("A2 (i) exact two-sided binomial power")
print("=" * 70)
for n in (55, 49):
    rej, lo, hi, size = rejection_region(n)
    pw = exact_power(n, 0.685 if n == 55 else 0.695, rej)
    mde = exact_mde(n)
    res[f"n{n}"] = {"critical_region": f"k <= {lo} or k >= {hi}",
                    "actual_size": size,
                    "quoted_mde": 0.685 if n == 55 else 0.695,
                    "quoted_mde_normal_fixed_point": 0.5 + sign_mde(n),
                    "exact_power_at_quoted_mde": pw,
                    "exact_mde_at_80pct": mde}
    print(f"  n = {n}: reject k <= {lo} or k >= {hi}, actual size {size:.4f}; "
          f"exact power at the quoted MDE = {pw:.4f}; exact 80 per cent MDE "
          f"= {mde:.3f} (paper's normal fixed point {0.5 + sign_mde(n):.4f})")

print()
print("=" * 70)
print("A2 (ii) effective sample size")
print("=" * 70)
prep = load_prep()
groups, evd, _ = corporate_groups(prep)
base = dict(metric="avg_days", cutoff="last_filing", demeaned=False,
            pool="poolC_repaired", validity="presence", dedup="entity",
            matching="cohort_sector", activity="all")
sc, blk = {}, {}
rows = event_rows(prep, base, sc, blk)
elig = [r["num_norm"] for r in rows]
root = {}
for r_, members in groups.items():
    for m in members:
        root[m] = r_
n_groups_elig = len({root[e] for e in elig})
# distinct change vectors among the eligible events
vecs = set()
for ev in prep.events:
    if ev["num_norm"] not in elig:
        continue
    b = blk[("presence", "last_filing", ev["num_norm"])]["failed"]
    vecs.add((round(b["D_avg_days"], 6), round(b["D_pct_late"], 6)))
n_distinct = len(vecs)
res["effective_n"] = {
    "events": len(elig), "independent_groups": n_groups_elig,
    "distinct_change_vectors": n_distinct,
    "exact_mde_at_events": exact_mde(len(elig)),
    "exact_mde_at_groups": exact_mde(n_groups_elig),
    "exact_mde_at_distinct_vectors": exact_mde(n_distinct),
}
print(f"  eligible events {len(elig)}; independent groups {n_groups_elig}; "
      f"distinct change vectors {n_distinct}")
print(f"  exact 80 per cent MDE: events {exact_mde(len(elig)):.3f}, "
      f"groups {exact_mde(n_groups_elig):.3f}, "
      f"distinct vectors {exact_mde(n_distinct):.3f}")

print()
print("=" * 70)
print("A2 (iii) seeded group-block permutation MDE")
print("=" * 70)
block_ids = np.array([root[e] for e in elig])
_, block_idx = np.unique(block_ids, return_inverse=True)
n_blocks = block_idx.max() + 1
rng = np.random.default_rng(SEED)
N_DRAW = 10000


def block_draw(p, n_draw=N_DRAW, rng=None):
    """Each corporate group draws one exchangeable label; its entities inherit
    it, which is the dependence the McColl block makes concrete."""
    u = rng.random((n_draw, n_blocks)) < p
    return u[:, block_idx].sum(axis=1)


null = block_draw(0.5, rng=np.random.default_rng(SEED))
lo_c, hi_c = np.quantile(null, [0.025, 0.975])
perm_mde = float("nan")
for p in np.arange(0.500, 0.9501, 0.005):
    d = block_draw(p, rng=np.random.default_rng(SEED))
    rej = float(((d > hi_c) | (d < lo_c)).mean())
    if rej >= POWER:
        perm_mde = float(p)
        break
res["group_block_permutation"] = {
    "n_blocks": int(n_blocks), "n_events": len(elig),
    "null_critical_counts": [float(lo_c), float(hi_c)],
    "mde_at_80pct_power": perm_mde, "n_draws": N_DRAW}
print(f"  {n_blocks} blocks over {len(elig)} events; null 2.5/97.5 counts "
      f"{lo_c:.0f}/{hi_c:.0f}; group-block MDE at 80 per cent power "
      f"= {perm_mde:.3f}")

fire_over = res["n55"]["exact_power_at_quoted_mde"] < 0.80
fire_weak = perm_mde > 0.71
verdict = "OVERTURNED" if fire_over else ("WEAKENED" if fire_weak else "SURVIVES")
print()
print(f"A2 exact power at 0.685, n = 55: "
      f"{res['n55']['exact_power_at_quoted_mde']:.4f} (< 0.80 -> {fire_over})")
print(f"A2 group-block MDE {perm_mde:.3f} (> 0.71 -> {fire_weak})")
print(f"A2 VERDICT: {verdict}")

res.update({"admissible": ADMISSIBLE,
            "controls": {"overturned_power_at_0.685_size_0.01": pw01,
                         "survives_power_at_0.70_size_0.05": pw070},
            "falsification_fired": {"exact_power_below_0.80": bool(fire_over),
                                    "group_block_mde_above_0.71": bool(fire_weak)},
            "verdict": verdict})
json.dump(res, open(Path(__file__).resolve().parent / "_a2.json", "w"),
          indent=2, default=str)
