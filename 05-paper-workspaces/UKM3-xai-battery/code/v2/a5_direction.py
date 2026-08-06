"""A5. MATCHED-THRESHOLD DIRECTION CHECK. Targets C6, and through it C2."""
import json
import time

import numpy as np

import common as C

t0 = time.time()
ref = json.loads((C.OUT / "xai_referee.json").read_text())["models"]


def jaccard(a, b):
    a, b = set(np.where(a)[0].tolist()), set(np.where(b)[0].tolist())
    return len(a & b) / len(a | b) if (a | b) else float("nan")


def main():
    st = C.base_state()
    base = st["base"]
    res = {"tolerance_matched": 0.002, "tolerance_ctrl2": 0.0005, "models": {}}
    for name in C.MODELS:
        z_gfc = C.fit_single_zoo(name, st["Xtr_gfc"], st["ytr_gfc"], base, seed=C.SEED)
        pool = base.X_test_orig
        r_pre = float(base.decision(name, pool).mean())
        p_gfc_pool = z_gfc.pd_orig(name, pool)
        q = float(np.quantile(p_gfc_pool, 1.0 - r_pre))
        p_gfc_train = z_gfc.pd_orig(name, st["Xtr_gfc"])
        q_raw = float(np.quantile(p_gfc_train, 1.0 - C.TARGET_REJECT_RATE))

        pub = ref[name]["recourse_robustness"]
        pub_matched = pub["tau_gfc_matched"]
        pub_raw = pub["tau_gfc_raw"]
        pub_taupre = pub["tau_pre_gfc"]

        dec_pre = base.decision(name, pool).astype(bool)
        dec_gfc_matched = (p_gfc_pool >= q)
        jac = jaccard(dec_pre, dec_gfc_matched)

        # CONTROL 1 (claim FALSE): reject-rate argument inverted.
        q_inv = float(np.quantile(p_gfc_pool, r_pre))
        c1_flag = abs(q_inv - pub_matched) > 0.002
        # CONTROL 2 (claim TRUE): pre-crisis model's own quantile at 1 - r_pre.
        q_pre = float(np.quantile(base.pd_orig(name, pool), 1.0 - r_pre))
        c2_ok = abs(q_pre - pub_taupre) <= 0.0005

        res["models"][name] = {
            "r_pre": r_pre, "q_matched_recomputed": q,
            "published_matched": pub_matched,
            "abs_diff_matched": abs(q - pub_matched),
            "q_raw_recomputed": q_raw, "published_raw": pub_raw,
            "abs_diff_raw": abs(q_raw - pub_raw),
            "sign_matched_minus_raw_recomputed": int(np.sign(q - q_raw)),
            "sign_matched_minus_raw_published": int(np.sign(pub_matched - pub_raw)),
            "jaccard_declined_sets": jac,
            "control1_q_inverted": q_inv,
            "control1_flags_mismatch": bool(c1_flag),
            "control2_q_pre": q_pre, "control2_published_tau_pre": pub_taupre,
            "control2_within_tol": bool(c2_ok)}
        print(f"{name:10s} q={q:.6f} pub_matched={pub_matched:.6f} "
              f"|d|={abs(q-pub_matched):.2e}  q_raw={q_raw:.6f} pub_raw={pub_raw:.6f} "
              f" sign_rec={np.sign(q-q_raw):+.0f} sign_pub={np.sign(pub_matched-pub_raw):+.0f}"
              f"  jaccard={jac:.4f}", flush=True)
        print(f"           CTRL1 q_inv={q_inv:.6f} flags={c1_flag}   "
              f"CTRL2 q_pre={q_pre:.6f} vs tau_pre={pub_taupre:.6f} ok={c2_ok}")

    m = res["models"]
    res["control1_pass"] = all(m[n]["control1_flags_mismatch"] for n in C.MODELS)
    res["control2_pass"] = all(m[n]["control2_within_tol"] for n in C.MODELS)
    res["admissible"] = bool(res["control1_pass"] and res["control2_pass"])
    print("CONTROL1 pass:", res["control1_pass"], " CONTROL2 pass:", res["control2_pass"])
    if res["admissible"]:
        bad_val = any(m[n]["abs_diff_matched"] > 0.002 for n in C.MODELS)
        bad_sign = any(m[n]["sign_matched_minus_raw_recomputed"] !=
                       m[n]["sign_matched_minus_raw_published"] for n in C.MODELS)
        jmin = min(m[n]["jaccard_declined_sets"] for n in C.MODELS)
        res["jaccard_min"] = jmin
        res["verdict"] = ("OVERTURNED" if (bad_val or bad_sign)
                          else ("WEAKENED" if jmin < 0.90 else "SURVIVES"))
        print("A5 VERDICT:", res["verdict"], "jaccard_min", round(jmin, 4))
    else:
        res["verdict"] = "INADMISSIBLE"
        print("A5 INADMISSIBLE")
    (C.ATT / "out").mkdir(exist_ok=True)
    (C.ATT / "out" / "a5.json").write_text(json.dumps(res, indent=2, default=float))
    print(f"done {round(time.time()-t0,1)}s")


if __name__ == "__main__":
    main()
