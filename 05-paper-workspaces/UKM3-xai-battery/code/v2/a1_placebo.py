"""A1. CALM PLACEBO BOUNDARY. Targets C1.

Reruns the released regime pipeline unchanged except for the two vintage blocks.
Candidate space DERIVED from orig_year in the pre_gfc parquet parts.
"""
import json
import time

import numpy as np
import pandas as pd

import common as C

t0 = time.time()
B = C.B_RETRAIN                       # released B = 8
D_CRISIS = {"scorecard": 0.429, "gbm": 0.180, "mlp": 0.266}   # published raw drops
COLS = C.FEATURES + ["default", "default_period", "date", "regime", "orig_year"]


def load_all():
    df = pd.concat([pd.read_parquet(p, columns=COLS)
                    for p in sorted(C.PARTS.glob("*.parquet"))], ignore_index=True)
    df["mtd"] = C.T.yyyymm_diff(df["default_period"], df["date"])
    cutoff = C.T.add_months(C.T.LATEST, -C.T.K_HORIZON)
    df = df[df["date"] <= cutoff].copy()
    df["y"] = ((df["default"] == 1) & (df["mtd"] >= 0) &
               (df["mtd"] <= C.T.K_HORIZON)).astype(int)
    return df


def one_run(Xtr, ytr, Xev, yev, Xrt, yrt, tag):
    """Released construction: base zoo on train block, retrain on Xrt, B boots."""
    base = C.build_base_zoo(Xtr, ytr, Xev, yev)
    out = {}
    for name in C.MODELS:
        z_rt = C.fit_single_zoo(name, Xrt, yrt, base, seed=C.SEED)
        z_boot = C.bootstrap_zoos(name, base, B, seed0=1000)
        Xr, cf, flipped, level, cfv = C.recourse_pack(base, name)
        if len(cfv) == 0:
            out[name] = {"drop": float("nan")}
            continue
        reg = C.survival(z_rt, name, cfv, z_rt.thresholds[name])
        boot = [C.survival(zb, name, cfv, zb.thresholds[name]) for zb in z_boot]
        out[name] = {"validity": float(np.mean(flipped)),
                     "n_valid": int(len(cfv)),
                     "regime": reg, "boot_mean": float(np.mean(boot)),
                     "boot_std": float(np.std(boot)),
                     "drop": float(np.mean(boot) - reg)}
    print(f"  [{tag}] " + "  ".join(
        f"{m}:D={out[m]['drop']:+.4f}" for m in C.MODELS), flush=True)
    return out


def blocks_from_years(df, train_years, retrain_years):
    tr = df[df["orig_year"].isin(train_years)].sample(frac=1.0, random_state=C.SEED)
    rt = df[df["orig_year"].isin(retrain_years)].sample(frac=1.0, random_state=C.SEED)
    Xa = tr[C.FEATURES].to_numpy(float); ya = tr["y"].to_numpy(int)
    Xb = rt[C.FEATURES].to_numpy(float); yb = rt["y"].to_numpy(int)
    Xtr, ytr = Xa[:C.N_TRAIN], ya[:C.N_TRAIN]
    Xev = Xa[C.N_TRAIN:C.N_TRAIN + C.N_EVAL_POOL]
    yev = ya[C.N_TRAIN:C.N_TRAIN + C.N_EVAL_POOL]
    Xrt, yrt = Xb[:C.N_TRAIN], yb[:C.N_TRAIN]
    imp = C.impute_fn(Xtr)
    return imp(Xtr), ytr, imp(Xev), yev, imp(Xrt), yrt


def verdict(dmax):
    v = {}
    for m in C.MODELS:
        d = dmax[m]
        if d >= 0.50 * D_CRISIS[m]:
            v[m] = "OVERTURNED"
        elif d >= 0.25 * D_CRISIS[m]:
            v[m] = "WEAKENED"
        else:
            v[m] = "SURVIVES"
    return v


def main():
    df = load_all()
    pre = df[df["regime"] == "pre_gfc"]
    years = sorted(pre["orig_year"].unique().tolist())
    first_crisis = int(df[df["regime"] == "gfc"]["orig_year"].min())
    # DERIVED candidate space
    cands = []
    for c in years:
        train_years = [y for y in years if y < c]
        if len(train_years) < 2:
            continue
        for w in range(1, len(years) + 1):
            rt_years = [y for y in range(c, c + w)]
            if not all(y in years for y in rt_years):
                continue
            if any(y >= first_crisis for y in rt_years):
                continue
            cands.append((int(c), int(w), train_years, rt_years))
    print(f"pre_gfc vintages {years}; first crisis vintage {first_crisis}")
    print(f"DERIVED candidate space, {len(cands)} boundaries:")
    for c, w, ty, ry in cands:
        print(f"   c={c} w={w} train={ty} retrain={ry}")

    res = {"candidate_space": [{"c": c, "w": w, "train_years": ty,
                                "retrain_years": ry} for c, w, ty, ry in cands],
           "B": B, "D_crisis_published": D_CRISIS, "runs": {}}

    # ---- released base state, reused by both controls --------------------- #
    st = C.base_state()

    # CONTROL 2 (claim TRUE): retrain block = bootstrap resample of pre rows.
    rng = np.random.default_rng(C.SEED)
    n = len(st["ytr_pre"])
    bidx = rng.integers(0, n, size=n)
    ctrl2 = one_run(st["Xtr_pre"], st["ytr_pre"], st["Xev"], st["yev"],
                    st["Xtr_pre"][bidx], st["ytr_pre"][bidx], "CTRL2 claim-TRUE")
    res["control2_claim_true"] = ctrl2
    c2max = {m: ctrl2[m]["drop"] for m in C.MODELS}
    res["control2_verdict"] = verdict(c2max)
    res["control2_pass"] = all(v == "SURVIVES" for v in res["control2_verdict"].values())

    # CONTROL 1 (claim FALSE): pseudo-crisis block, pre-crisis rows reweighted
    # to the published crisis 36m rate (base-rate jump, no regime).
    preS = st["pre"]
    spare = preS.iloc[C.N_TRAIN + C.N_EVAL_POOL:]
    Xsp = st["impute"](spare[C.FEATURES].to_numpy(float))
    ysp = spare["y"].to_numpy(int)
    target = 0.03301995872505159
    d_idx = np.where(ysp == 1)[0]
    nd_idx = np.where(ysp == 0)[0]
    n_d = int(round(target * C.N_TRAIN))
    n_nd = C.N_TRAIN - n_d
    r2 = np.random.default_rng(C.SEED)
    take_d = r2.choice(d_idx, size=n_d, replace=n_d > len(d_idx))
    take_nd = r2.choice(nd_idx, size=n_nd, replace=n_nd > len(nd_idx))
    sel = np.concatenate([take_d, take_nd])
    r2.shuffle(sel)
    Xps, yps = Xsp[sel], ysp[sel]
    print(f"CTRL1 pseudo-crisis block: n={len(yps)} rate={yps.mean():.5f} "
          f"(target {target:.5f}, |diff|={abs(yps.mean()-target)*100:.4f}pp)")
    ctrl1 = one_run(st["Xtr_pre"], st["ytr_pre"], st["Xev"], st["yev"],
                    Xps, yps, "CTRL1 claim-FALSE")
    res["control1_claim_false"] = ctrl1
    res["control1_block_rate"] = float(yps.mean())
    c1max = {m: ctrl1[m]["drop"] for m in C.MODELS}
    res["control1_verdict"] = verdict(c1max)
    res["control1_pass"] = res["control1_verdict"]["scorecard"] == "OVERTURNED"

    print(f"CONTROL1 pass={res['control1_pass']} {res['control1_verdict']}")
    print(f"CONTROL2 pass={res['control2_pass']} {res['control2_verdict']}")
    admissible = res["control1_pass"] and res["control2_pass"]
    res["admissible"] = bool(admissible)
    (C.CACHE / "a1_controls.json").write_text(json.dumps(res, indent=2, default=float))
    if not admissible:
        print("A1 INADMISSIBLE -- controls failed; attack not reported.")
        res["runs"] = {}
        (C.ATT / "out").mkdir(exist_ok=True)
        (C.ATT / "out" / "a1.json").write_text(json.dumps(res, indent=2, default=float))
        return

    # ---- the attack itself -------------------------------------------------
    for c, w, ty, ry in cands:
        Xtr, ytr, Xev, yev, Xrt, yrt = blocks_from_years(df, ty, ry)
        tag = f"c={c},w={w}"
        res["runs"][tag] = one_run(Xtr, ytr, Xev, yev, Xrt, yrt, tag)
        (C.CACHE / "a1_partial.json").write_text(json.dumps(res, indent=2, default=float))

    dmax, argmax = {}, {}
    for m in C.MODELS:
        vals = {t: res["runs"][t][m]["drop"] for t in res["runs"]}
        best = max(vals, key=lambda t: vals[t])
        dmax[m], argmax[m] = vals[best], best
    res["D_placebo_max"] = dmax
    res["D_placebo_argmax"] = argmax
    res["verdict_per_model"] = verdict(dmax)
    res["verdict"] = ("OVERTURNED"
                      if any(res["verdict_per_model"][m] == "OVERTURNED"
                             for m in ("scorecard", "mlp"))
                      else ("WEAKENED"
                            if any(v == "WEAKENED"
                                   for v in res["verdict_per_model"].values())
                            else "SURVIVES"))
    for m in C.MODELS:
        print(f"{m}: D_placebo_max={dmax[m]:+.4f} at {argmax[m]}  "
              f"(0.25x={0.25*D_CRISIS[m]:.4f} 0.50x={0.50*D_CRISIS[m]:.4f}) "
              f"-> {res['verdict_per_model'][m]}")
    print("A1 VERDICT:", res["verdict"], f"({round(time.time()-t0,1)}s)")
    (C.ATT / "out").mkdir(exist_ok=True)
    (C.ATT / "out" / "a1.json").write_text(json.dumps(res, indent=2, default=float))


if __name__ == "__main__":
    main()
