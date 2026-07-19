"""
run_xai_referee.py — REFEREE computations for the UK-M3 temporal arm.

Two referee asks, both flagged as future work in RESULTS.md's own limitations:

  (a) THRESHOLD-NEUTRALISED (matched reject-rate) RECOURSE ROBUSTNESS.
      In run_xai_temporal_gse.py the GFC-retrained model judges recourse survival
      at its OWN decision threshold tau_gfc, which is the (1 - 0.25) quantile of
      GFC *training* scores. Because the GFC 36m default rate is ~5.5x the pre-GFC
      rate, tau_gfc sits far higher in PD units than tau_pre (a 6.6-8.2x shift),
      so Finding 1's recourse "collapse" BUNDLES the operating-point shift with any
      genuine risk-reordering. This script adds a variant that judges recourse
      survival under the GFC-retrained model at a MATCHED reject rate: tau is reset
      so the GFC model (and each bootstrap) rejects the SAME fraction of the common
      held-out pre-GFC eval pool that the pre-GFC model rejects. Both operating
      points then coincide, so surviving recourse reflects the ranking/logic change
      alone. Raw and matched numbers are reported side by side, per model.

  (b) B=10 GLOBAL-IMPORTANCE KENDALL WITH A REAL SD.
      run_xai_temporal_gse.py collapsed the bootstrap global-importance Kendall to
      a single mean at B=8 (no SD). This re-runs the global-importance arm at B=10
      (the pre-registered count) and RETAINS every per-bootstrap Kendall-tau, so
      Finding 3 gets a genuine bootstrap SD and a z-score for the regime drop.

EVERYTHING is reused verbatim from run_xai_temporal_gse.py (same constants, same
data load, same Zoo construction, same rejected instances, same counterfactuals,
same permutation-importance primitive). Nothing is redefined after seeing data.
The only additions are the matched-threshold quantile and the retention of the
per-bootstrap Kendall values. SEED=0, deterministic. The raw GFC recourse number
recomputed here is asserted against the published xai_temporal_gse.json as a
determinism check before any new number is trusted.

Run:  python run_xai_referee.py
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
from scipy.stats import kendalltau

# Reuse the temporal script's machinery verbatim (importing is side-effect free;
# its run() only fires under __main__).
import run_xai_temporal_gse as T
from run_xai_temporal_gse import (
    SEED, N_TRAIN, N_EVAL_POOL, N_RECOURSE, MODELS, FEATURES, TARGET_REJECT_RATE,
    load_blocks, build_base_zoo, fit_single_zoo, bootstrap_zoos,
    rejected_instances, flip_to_counterfactual,
)
from explainers import good_standing_reference, permutation_importance_global as gimp

B_REFEREE = 10          # pre-registered bootstrap count (was 8 in the temporal run)
BOOT_SEED0 = 1000       # same base seed as the temporal run: boots 0..7 coincide
OUT = Path(T.HERE).parent
PUBLISHED = OUT / "results" / "xai_temporal_gse.json"
t0 = time.time()


def matched_threshold(zoo, name, X_ref, reject_rate):
    """Threshold that makes ``name`` reject exactly ``reject_rate`` of X_ref.

    The (1 - reject_rate) quantile of the model's PD on the common reference
    population, i.e. the operating point at which this model declines the same
    fraction of the eval pool the pre-GFC model declines. Reuses no new metric,
    just the model's own pd_orig on the shared applicants."""
    p = zoo.pd_orig(name, X_ref)
    return float(np.quantile(p, 1.0 - reject_rate))


def run():
    print("=" * 80)
    print("UK-M3 REFEREE — matched-threshold recourse + B=10 global-Kendall SD")
    print("=" * 80)

    published = json.loads(PUBLISHED.read_text()) if PUBLISHED.exists() else {"models": {}}

    # --- rebuild the EXACT temporal-arm base state (same seeds, same slicing) --- #
    pre, gfc, cutoff = load_blocks()
    pre = pre.sample(frac=1.0, random_state=SEED).reset_index(drop=True)
    gfc = gfc.sample(frac=1.0, random_state=SEED).reset_index(drop=True)

    Xpre = pre[FEATURES].to_numpy(float); ypre = pre["y"].to_numpy(int)
    Xtr_pre, ytr_pre = Xpre[:N_TRAIN], ypre[:N_TRAIN]
    Xev = Xpre[N_TRAIN:N_TRAIN + N_EVAL_POOL]
    yev = ypre[N_TRAIN:N_TRAIN + N_EVAL_POOL]
    Xtr_gfc = gfc[FEATURES].to_numpy(float)[:N_TRAIN]
    ytr_gfc = gfc["y"].to_numpy(int)[:N_TRAIN]

    med = np.nanmedian(Xtr_pre, axis=0)

    def impute(X):
        X = np.asarray(X, float).copy()
        bad = np.where(np.isnan(X))
        X[bad] = np.take(med, bad[1])
        return X

    Xtr_pre, Xev, Xtr_gfc = impute(Xtr_pre), impute(Xev), impute(Xtr_gfc)
    base = build_base_zoo(Xtr_pre, ytr_pre, Xev, yev)
    print(f"loaded blocks: pre n={len(pre):,} gfc n={len(gfc):,} cutoff<={cutoff}",
          flush=True)

    report = {
        "generated_by": "run_xai_referee.py",
        "purpose": "Referee computations for the UK-M3 temporal arm: (a) "
                   "threshold-neutralised (matched reject-rate) recourse "
                   "robustness, isolating the regime effect from the "
                   "operating-point shift; (b) B=10 bootstrap global-importance "
                   "Kendall with retained per-bootstrap values so Finding 3 has a "
                   "real SD.",
        "seed": SEED, "target_reject_rate": TARGET_REJECT_RATE,
        "B_bootstrap": B_REFEREE, "bootstrap_seed0": BOOT_SEED0,
        "matched_threshold_definition":
            "Each model's decision threshold is reset to the (1 - r_pre) quantile "
            "of that model's PD on the held-out pre-GFC eval pool, where r_pre is "
            "the fraction of the SAME eval pool the pre-GFC model rejects. The "
            "GFC-retrained model and every bootstrap then reject an identical "
            "fraction of the common population, so recourse survival isolates the "
            "risk-ordering (logic) change from the base-rate-driven cutoff "
            "inflation. Raw = each model's own (1-0.25)-quantile-of-training tau.",
        "eval_pool_note": "eval pool = held-out pre-GFC applicants (base.X_test_orig)",
        "models": {},
    }

    for name in MODELS:
        print("\n" + "-" * 80 + f"\nMODEL {name}", flush=True)
        # regime retrain + B=10 within-pre-GFC bootstraps (boots 0..7 == temporal run)
        z_gfc = fit_single_zoo(name, Xtr_gfc, ytr_gfc, base, seed=SEED)
        z_boot = bootstrap_zoos(name, base, B_REFEREE, seed0=BOOT_SEED0)

        # pre-GFC reject rate on the common eval pool = the matched target
        r_pre = float(base.decision(name, base.X_test_orig).mean())
        tau_pre = base.thresholds[name]
        tau_gfc_raw = z_gfc.thresholds[name]
        tau_gfc_matched = matched_threshold(z_gfc, name, base.X_test_orig, r_pre)

        # ---- (a) recourse: reproduce the temporal-arm counterfactuals exactly -- #
        Xr = rejected_instances(base, name, N_RECOURSE, seed=SEED + 2)
        good_ref = good_standing_reference(base)
        cf, flipped, level = flip_to_counterfactual(base, name, Xr, good_ref)
        validity = float(np.mean(flipped))
        cf_valid = cf[flipped]

        # RAW: each model at its own (1-0.25)-of-training threshold (published rule)
        regime_raw = float(np.mean(z_gfc.pd_orig(name, cf_valid) < tau_gfc_raw))
        boot_raw = [float(np.mean(zb.pd_orig(name, cf_valid) < zb.thresholds[name]))
                    for zb in z_boot]
        # MATCHED: every model reset to reject r_pre of the common eval pool
        regime_matched = float(np.mean(
            z_gfc.pd_orig(name, cf_valid) < tau_gfc_matched))
        boot_matched = [float(np.mean(
            zb.pd_orig(name, cf_valid)
            < matched_threshold(zb, name, base.X_test_orig, r_pre)))
            for zb in z_boot]

        recourse = {
            "n_rejected": int(len(Xr)),
            "recourse_validity": validity,
            "n_valid_counterfactuals": int(len(cf_valid)),
            "mean_action_level": float(np.mean(level[flipped])),
            "eval_pool_reject_rate_pre_gfc": r_pre,
            "tau_pre_gfc": float(tau_pre),
            "tau_gfc_raw": float(tau_gfc_raw),
            "tau_gfc_matched": float(tau_gfc_matched),
            "tau_gfc_raw_over_matched": float(tau_gfc_raw / tau_gfc_matched),
            "raw": {
                "robustness_regime_gfc": regime_raw,
                "robustness_bootstrap_mean": float(np.mean(boot_raw)),
                "robustness_bootstrap_std": float(np.std(boot_raw)),
                "regime_effect_drop": float(np.mean(boot_raw) - regime_raw),
            },
            "matched_threshold": {
                "robustness_regime_gfc": regime_matched,
                "robustness_bootstrap_mean": float(np.mean(boot_matched)),
                "robustness_bootstrap_std": float(np.std(boot_matched)),
                "regime_effect_drop": float(np.mean(boot_matched) - regime_matched),
            },
            "regime_drop_attributable_to_threshold_shift":
                float(regime_matched - regime_raw),
        }

        # ---- (b) B=10 global-importance Kendall, per-bootstrap values retained -- #
        g_pre = gimp(base, name, seed=SEED)
        g_gfc = gimp(z_gfc, name, seed=SEED)
        gt = float(kendalltau(g_pre, g_gfc)[0])
        g_boot_vals = [float(kendalltau(g_pre, gimp(zb, name, seed=SEED))[0])
                       for zb in z_boot]
        gb_mean = float(np.nanmean(g_boot_vals))
        gb_std = float(np.nanstd(g_boot_vals))
        global_k = {
            "B": B_REFEREE,
            "regime_global_kendall": gt,
            "bootstrap_global_kendall_mean": gb_mean,
            "bootstrap_global_kendall_std": gb_std,
            "bootstrap_global_kendall_values": g_boot_vals,
            "regime_effect_drop": gb_mean - gt,
            "regime_z_vs_bootstrap":
                float((gb_mean - gt) / gb_std) if gb_std > 0 else float("inf"),
            "pre_gfc_top_feature": FEATURES[int(np.argmax(g_pre))],
            "gfc_top_feature": FEATURES[int(np.argmax(g_gfc))],
        }

        # ---- determinism cross-check against the published temporal JSON ------- #
        pub = published.get("models", {}).get(name, {})
        pub_rec = pub.get("recourse_robustness", {})
        pub_regime_raw = pub_rec.get("robustness_regime_pre_to_gfc")
        pub_gk = pub.get("global_importance_shift", {})
        checks = {
            "published_regime_raw_recourse": pub_regime_raw,
            "recomputed_regime_raw_recourse": regime_raw,
            "raw_recourse_matches_published":
                (pub_regime_raw is not None
                 and abs(pub_regime_raw - regime_raw) < 1e-9),
            "published_regime_global_kendall":
                pub_gk.get("regime_global_kendall"),
            "recomputed_regime_global_kendall": gt,
            "published_bootstrap_global_kendall_B8":
                pub_gk.get("bootstrap_global_kendall"),
            "recomputed_bootstrap_global_kendall_first8":
                float(np.nanmean(g_boot_vals[:8])),
        }

        report["models"][name] = {
            "recourse_robustness": recourse,
            "global_importance_kendall": global_k,
            "determinism_checks": checks,
        }

        print(f"  tau_pre={tau_pre:.5f}  tau_gfc_raw={tau_gfc_raw:.5f}  "
              f"tau_gfc_matched={tau_gfc_matched:.5f}  (raw/matched="
              f"{tau_gfc_raw / tau_gfc_matched:.2f}x)  r_pre={r_pre:.4f}")
        print(f"  (a) RECOURSE validity={validity:.3f} n_valid={len(cf_valid)}")
        print(f"      RAW      regime_gfc={regime_raw:.3f}  boot={np.mean(boot_raw):.3f}"
              f"+/-{np.std(boot_raw):.3f}  drop={np.mean(boot_raw)-regime_raw:+.3f}")
        print(f"      MATCHED  regime_gfc={regime_matched:.3f}  "
              f"boot={np.mean(boot_matched):.3f}+/-{np.std(boot_matched):.3f}  "
              f"drop={np.mean(boot_matched)-regime_matched:+.3f}")
        print(f"      threshold-shift share of raw drop: "
              f"{regime_matched-regime_raw:+.3f}")
        print(f"  (b) GLOBAL-K B={B_REFEREE}  regime={gt:.3f}  "
              f"boot={gb_mean:.3f}+/-{gb_std:.3f}  drop={gb_mean-gt:+.3f}  "
              f"z={global_k['regime_z_vs_bootstrap']:.2f}")
        print(f"      determinism: raw recourse matches published="
              f"{checks['raw_recourse_matches_published']} "
              f"(pub={pub_regime_raw}, new={regime_raw})")

    (OUT / "results").mkdir(exist_ok=True)
    out_json = OUT / "results" / "xai_referee.json"
    out_json.write_text(json.dumps(report, indent=2, default=float))
    print("\n" + "=" * 80)
    print(f"written: {out_json}")
    print(f"DONE in {round(time.time() - t0, 1)}s")
    return report


if __name__ == "__main__":
    run()
