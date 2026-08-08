"""placebo_vintage.py -- REPAIR-stage MEASUREMENT for UK-M3 (2026-08-07).

Runs the within-calm vintage-displacement placebo over the ten (cutpoint,
window) boundaries DERIVED programmatically by a1_placebo.py from orig_year on
the pre_gfc parts (recorded in attacks/out/a1.json). This is a measurement, not
an adjudicated attack: A1's registered controls failed (V2-RUN.md section 2), so
no registered falsification condition is applied here and no attack verdict is
issued. What is measured is the paper's own headline statistic, the recourse
regime-effect drop D = (mean B=8 bootstrap-retrain survival) minus (retrain
survival), computed by the RELEASED construction (common.py -> released
pipeline), at boundaries that lie wholly inside the calm 1999-2004 block and
carry no crisis vintage. The matched-reject-rate variant (run_xai_referee.py
rule, r_base measured per model on the boundary's own eval pool) is recorded
beside it; both use the released cap-2 escalation.

Anchor: before any placebo boundary is run, the crisis boundary itself is
recomputed from the released base state and asserted against the published
results/xai_temporal_gse.json raw drops and the envelope's matched B=8 cells
(attacks/out/envelope.json) to 1e-9. The placebo numbers are therefore on the
identical pipeline as the published 0.429.

Output: results/placebo_within_regime.json. Sequential, SEED=0, no installs.
"""
from __future__ import annotations

import json
import time

import numpy as np
import pandas as pd

import common as C

t0 = time.time()
B = C.B_RETRAIN                    # released headline bootstrap count, 8
TOL = 1e-9
COLS = C.FEATURES + ["default", "default_period", "date", "regime", "orig_year"]
A1 = json.loads((C.ATT / "out" / "a1.json").read_text())
ENV = json.loads((C.ATT / "out" / "envelope.json").read_text())


def env_cell(model, rule, cap, b):
    for row in ENV["per_cell"]:
        c = row["cell"]
        if (c["D_model"], c["D_tau_rule"], c["D_action_cap"], c["D_B"]) == \
                (model, rule, cap, b):
            return row
    raise KeyError((model, rule, cap, b))


def load_all():
    df = pd.concat([pd.read_parquet(p, columns=COLS)
                    for p in sorted(C.PARTS.glob("*.parquet"))],
                   ignore_index=True)
    df["mtd"] = C.T.yyyymm_diff(df["default_period"], df["date"])
    cutoff = C.T.add_months(C.T.LATEST, -C.T.K_HORIZON)
    df = df[df["date"] <= cutoff].copy()
    df["y"] = ((df["default"] == 1) & (df["mtd"] >= 0) &
               (df["mtd"] <= C.T.K_HORIZON)).astype(int)
    return df


def derive_space(df):
    """Identical derivation to a1_placebo.py; asserted equal to a1.json."""
    pre = df[df["regime"] == "pre_gfc"]
    years = sorted(pre["orig_year"].unique().tolist())
    first_crisis = int(df[df["regime"] == "gfc"]["orig_year"].min())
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
    recorded = [(r["c"], r["w"], r["train_years"], r["retrain_years"])
                for r in A1["candidate_space"]]
    assert [(c, w, ty, ry) for c, w, ty, ry in cands] == recorded, \
        "derived boundary space does not match attacks/out/a1.json"
    return cands


def blocks_from_years(df, train_years, retrain_years):
    tr = df[df["orig_year"].isin(train_years)].sample(frac=1.0,
                                                      random_state=C.SEED)
    rt = df[df["orig_year"].isin(retrain_years)].sample(frac=1.0,
                                                        random_state=C.SEED)
    Xa = tr[C.FEATURES].to_numpy(float); ya = tr["y"].to_numpy(int)
    Xb = rt[C.FEATURES].to_numpy(float); yb = rt["y"].to_numpy(int)
    Xtr, ytr = Xa[:C.N_TRAIN], ya[:C.N_TRAIN]
    Xev = Xa[C.N_TRAIN:C.N_TRAIN + C.N_EVAL_POOL]
    yev = ya[C.N_TRAIN:C.N_TRAIN + C.N_EVAL_POOL]
    Xrt, yrt = Xb[:C.N_TRAIN], yb[:C.N_TRAIN]
    imp = C.impute_fn(Xtr)
    return imp(Xtr), ytr, imp(Xev), yev, imp(Xrt), yrt


def one_run(Xtr, ytr, Xev, yev, Xrt, yrt, tag):
    """Released construction: base zoo on the train block, one retrain on the
    displaced block, B=8 bootstraps of the base; raw and matched survival."""
    base = C.build_base_zoo(Xtr, ytr, Xev, yev)
    out = {}
    for name in C.MODELS:
        z_rt = C.fit_single_zoo(name, Xrt, yrt, base, seed=C.SEED)
        z_boot = C.bootstrap_zoos(name, base, B, seed0=C.BOOT_SEED0)
        Xr, cf, flipped, level, cfv = C.recourse_pack(base, name)
        if len(cfv) == 0:
            out[name] = {"raw_drop": float("nan")}
            continue
        # raw rule: each zoo's own training-quantile threshold
        reg = C.survival(z_rt, name, cfv, z_rt.thresholds[name])
        boot = [C.survival(zb, name, cfv, zb.thresholds[name]) for zb in z_boot]
        # matched rule (run_xai_referee.py): every zoo re-thresholded to reject
        # the base model's realised fraction of the common eval pool
        r_base = float(base.decision(name, base.X_test_orig).mean())
        reg_m = C.survival(z_rt, name, cfv,
                           C.matched_threshold(z_rt, name, base.X_test_orig,
                                               r_base))
        boot_m = [C.survival(zb, name, cfv,
                             C.matched_threshold(zb, name, base.X_test_orig,
                                                 r_base)) for zb in z_boot]
        out[name] = {
            "validity": float(np.mean(flipped)), "n_valid": int(len(cfv)),
            "eval_pool_reject_rate": r_base,
            "raw": {"retrain_survival": reg,
                    "boot_mean": float(np.mean(boot)),
                    "boot_std": float(np.std(boot))},
            "matched": {"retrain_survival": reg_m,
                        "boot_mean": float(np.mean(boot_m)),
                        "boot_std": float(np.std(boot_m))},
            "raw_drop": float(np.mean(boot) - reg),
            "matched_drop": float(np.mean(boot_m) - reg_m),
        }
    print(f"  [{tag}] " + "  ".join(
        f"{m}:Draw={out[m]['raw_drop']:+.4f}/Dmat={out[m].get('matched_drop', float('nan')):+.4f}"
        for m in C.MODELS), flush=True)
    return out


def main():
    df = load_all()
    cands = derive_space(df)
    print(f"derived space asserted equal to a1.json: {len(cands)} boundaries",
          flush=True)

    res = {"generated_by": "code/v2/placebo_vintage.py",
           "role": "repair-stage measurement; A1 attack remains inadmissible "
                   "(V2-RUN.md section 2) and no attack verdict is issued here",
           "statistic": "recourse regime-effect drop, released construction, "
                        "B=8 bootstrap baseline, cap-2 escalation; matched "
                        "variant per run_xai_referee.py rule",
           "seed": C.SEED, "B": B,
           "candidate_space": A1["candidate_space"], "runs": {}}

    # ---- crisis anchor from the released base state ------------------------ #
    st = C.base_state()
    anchor = one_run(st["Xtr_pre"], st["ytr_pre"], st["Xev"], st["yev"],
                     st["Xtr_gfc"], st["ytr_gfc"], "CRISIS-ANCHOR")
    pub = json.loads((C.OUT / "xai_temporal_gse.json").read_text())["models"]
    for m in C.MODELS:
        want_raw = pub[m]["recourse_robustness"]["regime_effect_robustness_drop"]
        got_raw = anchor[m]["raw_drop"]
        assert abs(got_raw - want_raw) < TOL, (m, "raw", got_raw, want_raw)
        want_mat = env_cell(m, "matched", 2, 8)["drop"]
        got_mat = anchor[m]["matched_drop"]
        assert abs(got_mat - want_mat) < TOL, (m, "matched", got_mat, want_mat)
    print("crisis anchor reproduces published raw drops and envelope matched "
          "B=8 cells to 1e-9 for all three models", flush=True)
    res["crisis_anchor"] = anchor

    # ---- the ten within-calm boundaries ------------------------------------ #
    for c, w, ty, ry in cands:
        Xtr, ytr, Xev, yev, Xrt, yrt = blocks_from_years(df, ty, ry)
        tag = f"c={c},w={w}"
        res["runs"][tag] = one_run(Xtr, ytr, Xev, yev, Xrt, yrt, tag)
        (C.CACHE / "placebo_partial.json").write_text(
            json.dumps(res, indent=2, default=float))

    # ---- summary ----------------------------------------------------------- #
    summ = {}
    for m in C.MODELS:
        for rule in ("raw", "matched"):
            key = f"{rule}_drop"
            vals = {t: res["runs"][t][m][key] for t in res["runs"]}
            lo, hi = min(vals, key=vals.get), max(vals, key=vals.get)
            summ[f"{m}_{rule}"] = {
                "min_drop": vals[lo], "min_at": lo,
                "max_drop": vals[hi], "max_at": hi,
                "crisis_drop": anchor[m][key],
                "n_boundaries_exceeding_crisis":
                    int(sum(v > anchor[m][key] for v in vals.values())),
                "n_boundaries": len(vals)}
    res["summary"] = summ
    res["runtime_s"] = round(time.time() - t0, 1)
    (C.OUT / "placebo_within_regime.json").write_text(
        json.dumps(res, indent=2, default=float))
    for k, v in summ.items():
        print(f"{k}: placebo D in [{v['min_drop']:+.4f} @ {v['min_at']}, "
              f"{v['max_drop']:+.4f} @ {v['max_at']}]  crisis {v['crisis_drop']:+.4f}  "
              f"exceed {v['n_boundaries_exceeding_crisis']}/{v['n_boundaries']}",
              flush=True)
    print(f"placebo_vintage done in {res['runtime_s']}s")


if __name__ == "__main__":
    main()
