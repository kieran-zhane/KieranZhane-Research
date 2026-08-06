"""A2. MATCHED-THRESHOLD VERDICT PER MODEL, against the paper's own 2-sigma bar.

Targets C2.
"""
import json
import time

import numpy as np
from scipy.stats import beta

import common as C

t0 = time.time()
B = C.B_REFEREE          # pre-registered B = 10


def clopper_pearson(k, n, alpha=0.05):
    lo = beta.ppf(alpha / 2, k, n - k + 1) if k > 0 else 0.0
    hi = beta.ppf(1 - alpha / 2, k + 1, n - k) if k < n else 1.0
    lo1 = beta.ppf(alpha, k, n - k + 1) if k > 0 else 0.0     # one-sided lower
    return float(lo), float(hi), float(lo1)


def matched_arm(base, z_regime, name, cfv, r_pre, z_boot):
    """Matched-threshold survivals for one regime model and the B bootstraps."""
    tau_m = C.matched_threshold(z_regime, name, base.X_test_orig, r_pre)
    reg = C.survival(z_regime, name, cfv, tau_m)
    boot = [C.survival(zb, name, cfv,
                       C.matched_threshold(zb, name, base.X_test_orig, r_pre))
            for zb in z_boot]
    mean, sd = float(np.mean(boot)), float(np.std(boot))
    drop = mean - reg
    z = drop / sd if sd > 0 else float("inf")
    n = len(cfv)
    k = int(round(reg * n))
    lo, hi, lo1 = clopper_pearson(k, n)
    return {"tau_matched": tau_m, "regime_matched": reg,
            "boot_matched_values": boot, "boot_matched_mean": mean,
            "boot_matched_sd": sd, "matched_drop": drop, "z_matched": float(z),
            "n_valid": n, "k_survivors": k,
            "cp95_lo": lo, "cp95_hi": hi, "cp95_one_sided_lo": lo1,
            "drop_interval": [mean - hi, mean - lo],
            "drop_interval_includes_zero": bool(mean - hi <= 0 <= mean - lo),
            "exceedance_rank": int(sum(1 for b in boot if b <= reg))}


def rank_reverse(X, j):
    x = X[:, j].copy()
    order = np.argsort(np.argsort(x, kind="stable"), kind="stable")
    sv = np.sort(x)
    Y = X.copy()
    Y[:, j] = sv[len(x) - 1 - order]
    return Y


def verdict(zs, incl_zero):
    if any(z < 2.0 for z in zs.values()):
        return "OVERTURNED"
    if min(zs.values()) < 3.0 or any(incl_zero.values()):
        return "WEAKENED"
    return "SURVIVES"


def main():
    st = C.base_state()
    base = st["base"]
    res = {"B": B, "models_from_released_zoo": list(C.MODELS), "attack": {},
           "control1_claim_false": {}, "control2_claim_true": {}}
    zs_a, iz_a, zs_1, iz_1, zs_2, iz_2 = {}, {}, {}, {}, {}, {}
    for name in C.MODELS:
        z_gfc = C.fit_single_zoo(name, st["Xtr_gfc"], st["ytr_gfc"], base, seed=C.SEED)
        z_boot = C.bootstrap_zoos(name, base, B, seed0=C.BOOT_SEED0)
        Xr, cf, flipped, level, cfv = C.recourse_pack(base, name)
        r_pre = float(base.decision(name, base.X_test_orig).mean())

        a = matched_arm(base, z_gfc, name, cfv, r_pre, z_boot)
        res["attack"][name] = a
        zs_a[name] = a["z_matched"]; iz_a[name] = a["drop_interval_includes_zero"]

        # CONTROL 1 (claim FALSE): regime model := the pre-crisis model itself.
        z_id = C.fit_single_zoo(name, st["Xtr_pre"], st["ytr_pre"], base, seed=C.SEED)
        c1 = matched_arm(base, z_id, name, cfv, r_pre, z_boot)
        res["control1_claim_false"][name] = c1
        zs_1[name] = c1["z_matched"]; iz_1[name] = c1["drop_interval_includes_zero"]

        # CONTROL 2 (claim TRUE): same class refit with credit_score rank-reversed.
        Xrev = rank_reverse(st["Xtr_pre"], base.idx("credit_score"))
        z_rev = C.fit_single_zoo(name, Xrev, st["ytr_pre"], base, seed=C.SEED)
        c2 = matched_arm(base, z_rev, name, cfv, r_pre, z_boot)
        res["control2_claim_true"][name] = c2
        zs_2[name] = c2["z_matched"]; iz_2[name] = c2["drop_interval_includes_zero"]

        print(f"{name:10s} ATTACK drop={a['matched_drop']:+.4f} sd={a['boot_matched_sd']:.4f} "
              f"z={a['z_matched']:.2f} n={a['n_valid']} CP95=[{a['cp95_lo']:.3f},"
              f"{a['cp95_hi']:.3f}] dropCI={np.round(a['drop_interval'],4).tolist()} "
              f"rank={a['exceedance_rank']}/{B}", flush=True)
        print(f"           CTRL1 z={c1['z_matched']:+.2f} drop={c1['matched_drop']:+.4f}"
              f"   CTRL2 z={c2['z_matched']:+.2f} drop={c2['matched_drop']:+.4f}")

    res["control1_verdict"] = verdict(zs_1, iz_1)
    res["control2_verdict"] = verdict(zs_2, iz_2)
    res["control1_pass"] = res["control1_verdict"] == "OVERTURNED"
    res["control2_pass"] = res["control2_verdict"] == "SURVIVES"
    res["admissible"] = bool(res["control1_pass"] and res["control2_pass"])
    print(f"CONTROL1 (claim-false) -> {res['control1_verdict']} pass={res['control1_pass']}")
    print(f"CONTROL2 (claim-true)  -> {res['control2_verdict']} pass={res['control2_pass']}")
    res["verdict"] = verdict(zs_a, iz_a) if res["admissible"] else "INADMISSIBLE"
    res["z_matched"] = zs_a
    print("A2 VERDICT:", res["verdict"], {k: round(v, 2) for k, v in zs_a.items()})
    (C.ATT / "out").mkdir(exist_ok=True)
    (C.ATT / "out" / "a2.json").write_text(json.dumps(res, indent=2, default=float))
    print(f"done {round(time.time()-t0,1)}s")


if __name__ == "__main__":
    main()
