"""A6 vs C6: injection-recovery detectability, replacing the algebraic MDE.

OVERTURNED if the level-scale rejection rate at d = 0.58 pp falls below 0.70, or
if the rejection rate at d = 0.00 exceeds 0.075. WEAKENED if the rate at 0.58
lies in [0.70, 0.80).
"""

import numpy as np
from scipy import stats

from r2common import (OVER, SEED, SURV, WEAK, admissibility, banner,
                      fl_permutation_p, load_panel, ols, write_part)

Y = "d_share_pp"
S3 = ["boom_hpi_15_21", "d_hh_debt_15_21", "eba_t0_share_pct"]
GRID = [0.00, 0.25, 0.50, 0.58, 0.75, 1.00, 1.50]
REPS = 1000
NPERM = 2000


def run_a6(panel, wcol="warned", reps=REPS, n_perm=NPERM, seed=SEED, label=""):
    d = panel[[Y, wcol] + S3].dropna()
    y = d[Y].to_numpy(float)
    w = d[wcol].to_numpy(float)
    Z = d[S3].to_numpy(float)
    Zr = np.column_stack([stats.rankdata(Z[:, j]) for j in range(Z.shape[1])])
    X = np.column_stack([np.ones(len(d)), Z])
    _, _, _, resid, fitted = ols(y, X)
    rng = np.random.default_rng(seed)
    n = len(d)
    rates = {}
    for dd in GRID:
        rl = rr = 0
        for _ in range(reps):
            ystar = fitted + resid[rng.permutation(n)] + dd * w
            s1 = int(rng.integers(0, 2 ** 31 - 1))
            _, _, _, p = fl_permutation_p(ystar, w, Z, n_perm=n_perm, seed=s1)
            _, _, _, pr = fl_permutation_p(stats.rankdata(ystar), w, Zr,
                                           n_perm=n_perm, seed=s1)
            rl += p < 0.05
            rr += pr < 0.05
        rates[f"{dd:.2f}"] = {"level": rl / reps, "rank": rr / reps}
        print(f"    {label} d {dd:.2f}: level {rl / reps:.3f} rank {rr / reps:.3f}")
    lev = {float(k): v["level"] for k, v in rates.items()}
    d80 = next((k for k in GRID if lev[k] >= 0.80), None)
    r058, r000 = lev[0.58], lev[0.00]
    trig, weak = [], []
    if r058 < 0.70:
        trig.append(f"power at 0.58 pp is {r058:.3f} < 0.70")
    if r000 > 0.075:
        trig.append(f"size at d = 0 is {r000:.3f} > 0.075")
    if 0.70 <= r058 < 0.80:
        weak.append(f"power at 0.58 pp is {r058:.3f} in [0.70, 0.80)")
    verdict = OVER if trig else (WEAK if weak else SURV)
    return {"verdict": verdict, "triggers": trig, "weak_flags": weak,
            "n": int(n), "reps": reps, "n_perm": n_perm, "rates": rates,
            "d80_pp": d80, "power_at_058": r058, "size_at_0": r000}


def replicate_panel(panel, times=10, seed=SEED):
    """CONTROL-TRUE: 240 countries, each real country replicated ten times with
    independent residual draws."""
    d = panel[[Y, "warned"] + S3].dropna()
    y = d[Y].to_numpy(float)
    Z = d[S3].to_numpy(float)
    X = np.column_stack([np.ones(len(d)), Z])
    _, _, _, resid, fitted = ols(y, X)
    rng = np.random.default_rng(seed)
    big = d.loc[d.index.repeat(times)].copy()
    tf, tr = np.repeat(fitted, times), np.repeat(resid, times)
    big[Y] = tf + tr[rng.permutation(len(tr))]
    big.index = [f"rep{i:04d}" for i in range(len(big))]
    return big


if __name__ == "__main__":
    banner("A6 vs C6: injection-recovery detectability")
    panel = load_panel()
    d = panel[panel[Y].notna()].copy()
    d["warned"] = d["warned"].astype(float)

    print("  CONTROL-FALSE: pseudo-indicator = 1[2021Q4 starting share below "
          "the sample median], near-collinear with the conditioner set")
    cfp = d.copy()
    cfp["pseudo"] = (cfp["eba_t0_share_pct"]
                     < cfp["eba_t0_share_pct"].median()).astype(float)
    r2 = np.corrcoef(cfp["pseudo"], cfp["eba_t0_share_pct"])[0, 1] ** 2
    print(f"    pseudo vs starting share: R2 = {r2:.3f}, "
          f"n1 = {int(cfp['pseudo'].sum())}")
    cf = run_a6(cfp, "pseudo", label="CF")
    print(f"  CONTROL-FALSE {cf['verdict']} {cf['triggers']}")

    print("  CONTROL-TRUE: 240-country replicated panel")
    big = replicate_panel(d)
    big["warned"] = big["warned"].astype(float)
    ct = run_a6(big, "warned", label="CT")
    print(f"  CONTROL-TRUE {ct['verdict']} {ct['triggers']}")

    adm = admissibility(cf["verdict"], ct["verdict"])
    print("  REAL")
    real = run_a6(d, "warned", label="REAL")
    print(f"  REAL d80 {real['d80_pp']} power@0.58 {real['power_at_058']:.3f} "
          f"size@0 {real['size_at_0']:.3f}")
    print(f"  REAL verdict {real['verdict']} {real['triggers']} "
          f"{real['weak_flags']}")
    print(f"  attack_admissible = {adm}")
    write_part("r2_a6", {"attack": "A6", "claim": "C6",
                         "control_false_verdict": cf["verdict"],
                         "control_false": cf,
                         "control_false_pseudo_r2_vs_conditioner": round(float(r2), 4),
                         "control_true_verdict": ct["verdict"],
                         "control_true": ct,
                         "attack_admissible": adm,
                         "verdict": real["verdict"] if adm else None,
                         "real": real})
