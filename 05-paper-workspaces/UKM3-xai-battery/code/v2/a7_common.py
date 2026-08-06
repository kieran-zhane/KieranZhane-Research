"""A7. CROSS-MODEL ORDERING ON A COMMON APPLICANT SET. Targets C5."""
import json
import time

import numpy as np

import common as C
from explainers import good_standing_reference

t0 = time.time()
B = C.B_REFEREE           # pre-registered B = 10 (the arm that defines the matched rule)


def arm(base, base_models, regime_models, boot_models, taus_pre, pool):
    """base_models/regime_models/boot_models are dicts arm-> zoo(-list).

    Returns per-arm drops under the raw and matched rules on the COMMON set.
    """
    good_ref = good_standing_reference(base)
    # declined by every arm's base model
    dec = None
    for a, (zb, nm) in base_models.items():
        d = zb.decision(nm, pool).astype(bool)
        dec = d if dec is None else (dec & d)
    idx_dec = np.where(dec)[0]
    Xd = pool[idx_dec]
    cfs, flips = {}, None
    for a, (zb, nm) in base_models.items():
        cf, fl, _ = C.T.flip_to_counterfactual(zb, nm, Xd, good_ref)
        cfs[a] = cf
        flips = fl if flips is None else (flips & fl)
    common = np.where(flips)[0]
    out = {"n_declined_all": int(len(idx_dec)), "n_common": int(len(common)),
           "arms": {}}
    for a, (zb, nm) in base_models.items():
        cfv = cfs[a][common]
        zr, nr = regime_models[a]
        r_pre = float(zb.decision(nm, pool).mean())
        tau_raw = zr.thresholds[nr]
        tau_m = C.matched_threshold(zr, nr, pool, r_pre)
        reg_raw = C.survival(zr, nr, cfv, tau_raw)
        reg_m = C.survival(zr, nr, cfv, tau_m)
        braw, bm = [], []
        for zbo, nbo in boot_models[a]:
            braw.append(C.survival(zbo, nbo, cfv, zbo.thresholds[nbo]))
            bm.append(C.survival(zbo, nbo, cfv,
                                 C.matched_threshold(zbo, nbo, pool, r_pre)))
        out["arms"][a] = {"drop_raw": float(np.mean(braw) - reg_raw),
                          "drop_matched": float(np.mean(bm) - reg_m),
                          "regime_raw": reg_raw, "regime_matched": reg_m,
                          "boot_raw_mean": float(np.mean(braw)),
                          "boot_matched_mean": float(np.mean(bm))}
    return out


def gap(res, key):
    d = {a: res["arms"][a][key] for a in res["arms"]}
    others = [v for a, v in d.items() if a != "scorecard"]
    return float(d["scorecard"] - max(others)), d


def verdict(g_raw, g_m):
    if g_raw <= 0 or g_m <= 0:
        return "OVERTURNED"
    if g_raw < 0.05 or g_m < 0.05:
        return "WEAKENED"
    return "SURVIVES"


def main():
    st = C.base_state()
    base = st["base"]
    pool = base.X_test_orig
    res = {"B": B}

    # ------------------------- the attack ---------------------------------- #
    bm = {n: (base, n) for n in C.MODELS}
    rm, bo = {}, {}
    for n in C.MODELS:
        rm[n] = (C.fit_single_zoo(n, st["Xtr_gfc"], st["ytr_gfc"], base, seed=C.SEED), n)
        bo[n] = [(z, n) for z in C.bootstrap_zoos(n, base, B, seed0=C.BOOT_SEED0)]
    a = arm(base, bm, rm, bo, None, pool)
    g_raw, d_raw = gap(a, "drop_raw")
    g_m, d_m = gap(a, "drop_matched")
    res["attack"] = a
    res["G_raw"], res["G_matched"] = g_raw, g_m
    print(f"ATTACK n_declined_all={a['n_declined_all']} n_common={a['n_common']}")
    print(f"  drops raw     {({k: round(v,4) for k,v in d_raw.items()})}  G={g_raw:+.4f}")
    print(f"  drops matched {({k: round(v,4) for k,v in d_m.items()})}  G={g_m:+.4f}",
          flush=True)

    # ---- CONTROL 1 (claim FALSE): gbm and mlp -> two more scorecards -------- #
    bm1, rm1, bo1 = {}, {}, {}
    rng = np.random.default_rng(C.SEED)
    n_tr = len(st["ytr_pre"])
    for i, a_name in enumerate(["scorecard", "sc_b1", "sc_b2"]):
        if i == 0:
            z0 = base
        else:
            idx = rng.integers(0, n_tr, size=n_tr)
            z0 = C.fit_single_zoo("scorecard", st["Xtr_pre"][idx], st["ytr_pre"][idx],
                                  base, seed=C.SEED + i)
        bm1[a_name] = (z0, "scorecard")
        rm1[a_name] = (C.fit_single_zoo("scorecard", st["Xtr_gfc"], st["ytr_gfc"],
                                        base, seed=C.SEED + i), "scorecard")
        bo1[a_name] = [(z, "scorecard")
                       for z in C.bootstrap_zoos("scorecard", z0, B, seed0=C.BOOT_SEED0)]
    c1 = arm(base, bm1, rm1, bo1, None, pool)
    g1r, d1r = gap(c1, "drop_raw")
    g1m, d1m = gap(c1, "drop_matched")
    res["control1_claim_false"] = {"detail": c1, "G_raw": g1r, "G_matched": g1m,
                                   "verdict": verdict(g1r, g1m)}
    res["control1_pass"] = res["control1_claim_false"]["verdict"] == "OVERTURNED"
    print(f"CTRL1 n_common={c1['n_common']} raw {({k: round(v,4) for k,v in d1r.items()})}"
          f" G={g1r:+.4f}  matched G={g1m:+.4f} -> "
          f"{res['control1_claim_false']['verdict']}", flush=True)

    # ---- CONTROL 2 (claim TRUE): gbm/mlp crisis models -> their own pre models #
    rm2 = dict(rm)
    for n in ("gbm", "mlp"):
        rm2[n] = (base, n)
    c2 = arm(base, bm, rm2, bo, None, pool)
    g2r, d2r = gap(c2, "drop_raw")
    g2m, d2m = gap(c2, "drop_matched")
    res["control2_claim_true"] = {"detail": c2, "G_raw": g2r, "G_matched": g2m,
                                  "verdict": verdict(g2r, g2m)}
    res["control2_pass"] = res["control2_claim_true"]["verdict"] == "SURVIVES"
    print(f"CTRL2 raw {({k: round(v,4) for k,v in d2r.items()})} G={g2r:+.4f}  "
          f"matched G={g2m:+.4f} -> {res['control2_claim_true']['verdict']}")

    res["admissible"] = bool(res["control1_pass"] and res["control2_pass"])
    print(f"CONTROL1 pass={res['control1_pass']}  CONTROL2 pass={res['control2_pass']}")
    res["verdict"] = verdict(g_raw, g_m) if res["admissible"] else "INADMISSIBLE"
    print("A7 VERDICT:", res["verdict"])
    (C.ATT / "out").mkdir(exist_ok=True)
    (C.ATT / "out" / "a7.json").write_text(json.dumps(res, indent=2, default=float))
    print(f"done {round(time.time()-t0,1)}s")


if __name__ == "__main__":
    main()
