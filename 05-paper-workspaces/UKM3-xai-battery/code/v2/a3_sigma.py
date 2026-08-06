"""A3. SIGMA DENOMINATOR STABILITY. Targets C1's sigma multiples."""
import json
import time

import numpy as np
from scipy.stats import chi2

import common as C

t0 = time.time()
B0 = C.B_RETRAIN                       # released B0 = 8
BMAX = 64
GRID = sorted(set([B0 * (2 ** i) for i in range(0, 4)] + [C.B_REFEREE]))
PUB_Z_SCORECARD = 17.9


def sd_interval_chi2(sd, n, alpha=0.05):
    lo = sd * np.sqrt((n - 1) / chi2.ppf(1 - alpha / 2, n - 1))
    hi = sd * np.sqrt((n - 1) / chi2.ppf(alpha / 2, n - 1))
    return float(lo), float(hi)


def sd_interval_resample(vals, seed=0, R=2000, alpha=0.05):
    rng = np.random.default_rng(seed)
    v = np.asarray(vals, float)
    s = [np.std(v[rng.integers(0, len(v), len(v))]) for _ in range(R)]
    return float(np.quantile(s, alpha / 2)), float(np.quantile(s, 1 - alpha / 2))


def labels(z):
    return {"scorecard_ge6": z["scorecard"] >= 6.0,
            "mlp_ge2": z["mlp"] >= 2.0,
            "gbm_lt2": z["gbm"] < 2.0}


def main():
    st = C.base_state()
    base = st["base"]
    res = {"B_grid_derived": GRID, "B0_released": B0, "models": {}}
    boot_vals, regime_vals = {}, {}
    for name in C.MODELS:
        z_gfc = C.fit_single_zoo(name, st["Xtr_gfc"], st["ytr_gfc"], base, seed=C.SEED)
        Xr, cf, flipped, level, cfv = C.recourse_pack(base, name)
        regime = C.survival(z_gfc, name, cfv, z_gfc.thresholds[name])
        zb = C.bootstrap_zoos(name, base, BMAX, seed0=C.BOOT_SEED0)
        vals = [C.survival(b, name, cfv, b.thresholds[name]) for b in zb]
        boot_vals[name], regime_vals[name] = vals, regime
        per_B = {}
        for B in GRID:
            v = np.asarray(vals[:B])
            m, s = float(v.mean()), float(v.std())
            per_B[str(B)] = {"mean": m, "sd": s, "drop": m - regime,
                             "z": float((m - regime) / s) if s > 0 else float("inf")}
        vmax = np.asarray(vals[:BMAX])
        lo_c, hi_c = sd_interval_chi2(float(vmax.std(ddof=1)), BMAX)
        lo_r, hi_r = sd_interval_resample(vmax, seed=C.SEED)
        res["models"][name] = {
            "regime_survival": regime, "per_B": per_B,
            "sd_at_Bmax": float(vmax.std()),
            "sd_ci_chi2": [lo_c, hi_c], "sd_ci_chi2_factor": hi_c / lo_c,
            "sd_ci_resample": [lo_r, hi_r],
            "sd_ci_resample_factor": hi_r / lo_r if lo_r > 0 else float("inf"),
            "boot_values_Bmax": vals}
        print(f"{name:10s} regime={regime:.4f} " + " ".join(
            f"B{B}:z={per_B[str(B)]['z']:.2f}(sd={per_B[str(B)]['sd']:.4f})"
            for B in GRID), flush=True)
        print(f"           sd@{BMAX}={vmax.std():.4f} chi2CI=[{lo_c:.4f},{hi_c:.4f}]"
              f" x{hi_c/lo_c:.2f}  resampCI=[{lo_r:.4f},{hi_r:.4f}] x{hi_r/max(lo_r,1e-12):.2f}")

    # ---------------- CONTROL 1 (claim FALSE): leave-one-draw-out ----------- #
    c1 = {}
    for name in C.MODELS:
        v = np.asarray(boot_vals[name][:BMAX])
        zs = []
        for i in range(len(v)):
            rest = np.delete(v, i)
            s = rest.std()
            zs.append(abs((rest.mean() - v[i]) / s) if s > 0 else np.inf)
        c1[name] = {"max_abs_z": float(np.max(zs)),
                    "argmax_draw": int(np.argmax(zs)),
                    "max_abs_z_at_B8": float(np.max([
                        abs((np.delete(v[:8], i).mean() - v[i])
                            / np.delete(v[:8], i).std()) for i in range(8)]))}
    res["control1_claim_false"] = c1
    res["control1_pass"] = bool(c1["scorecard"]["max_abs_z"] < 2.0)
    print(f"CTRL1 LOO max|z| scorecard={c1['scorecard']['max_abs_z']:.2f} "
          f"(B={BMAX}), at B=8 {c1['scorecard']['max_abs_z_at_B8']:.2f} "
          f"-> pass={res['control1_pass']}")

    # ---------------- CONTROL 2 (claim TRUE): permuted-label regime --------- #
    c2, z2 = {}, {}
    rngp = np.random.default_rng(C.SEED)
    yperm = rngp.permutation(st["ytr_pre"])
    for name in C.MODELS:
        z_perm = C.fit_single_zoo(name, st["Xtr_pre"], yperm, base, seed=C.SEED)
        Xr, cf, flipped, level, cfv = C.recourse_pack(base, name)
        reg = C.survival(z_perm, name, cfv, z_perm.thresholds[name])
        v = np.asarray(boot_vals[name][:BMAX])
        s = float(v.std())
        z2[name] = float((v.mean() - reg) / s) if s > 0 else float("inf")
        c2[name] = {"regime_survival_permuted": reg, "z": z2[name]}
        print(f"CTRL2 permuted-label {name:10s} survival={reg:.4f} z={z2[name]:.2f}")
    res["control2_claim_true"] = c2
    res["control2_pass"] = bool(z2["scorecard"] >= 6.0)
    res["admissible"] = bool(res["control1_pass"] and res["control2_pass"])
    print(f"CONTROL1 pass={res['control1_pass']}  CONTROL2 pass={res['control2_pass']}")

    if res["admissible"]:
        zmax = {n: res["models"][n]["per_B"][str(BMAX)]["z"] for n in C.MODELS}
        lab = labels(zmax)
        res["z_at_Bmax"] = zmax
        res["labels_hold"] = lab
        moved = abs(zmax["scorecard"] - PUB_Z_SCORECARD) / PUB_Z_SCORECARD > 0.50
        spans2 = any(res["models"][n]["sd_ci_chi2_factor"] >= 2.0
                     or res["models"][n]["sd_ci_resample_factor"] >= 2.0
                     for n in C.MODELS)
        if not all(lab.values()):
            res["verdict"] = "OVERTURNED"
        elif moved or spans2:
            res["verdict"] = "WEAKENED"
        else:
            res["verdict"] = "SURVIVES"
        res["scorecard_z_moved_gt50pct"] = bool(moved)
        res["any_sd_ci_spans_factor2"] = bool(spans2)
        print("A3 VERDICT:", res["verdict"], {k: round(v, 2) for k, v in zmax.items()})
    else:
        res["verdict"] = "INADMISSIBLE"
        print("A3 INADMISSIBLE")
    (C.ATT / "out").mkdir(exist_ok=True)
    (C.ATT / "out" / "a3.json").write_text(json.dumps(res, indent=2, default=float))
    print(f"done {round(time.time()-t0,1)}s")


if __name__ == "__main__":
    main()
