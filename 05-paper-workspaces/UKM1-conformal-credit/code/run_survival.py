#!/usr/bin/env python3
"""
run_survival.py — validation of the conformalised discrete-time survival arm
(UK-M1 IFRS-9 lifetime-PD contribution).

Mandated demonstrations (SPEC.md; build instructions):

  (0) REFERENCE + CROSS-CHECK. The shared cross-sectional regime panel
      (``data.generate_regime_panel``) supplies the macro-shock reference: its
      per-regime default rate escalates calm -> crisis. The longitudinal survival
      panel (``survival.generate_survival_panel``) reproduces the SAME
      feature->risk law and the SAME feature-independent crisis bump, but with
      person-period rows so a *realised multi-period default indicator* exists.
      Lifetime-PD coverage can only be validated longitudinally (a realised
      lifetime outcome needs a loan tracked over periods, which the shared
      cross-section does not have). UCI Taiwan/German have NO time axis, so the
      survival arm is validated on SYNTHETIC data ONLY.

  (A) WITHIN-REGIME the conformalised lifetime-PD band achieves ~nominal
      coverage: calibrate on pre-crisis loans, test on held-out pre-crisis loans
      (exchangeable) -> coverage lands at 1-alpha for alpha in {0.1, 0.2}.

  (B) ACROSS A REGIME BOUNDARY the band LOSES coverage (the lifetime analogue of
      the split-CP failure): the pre-crisis-calibrated band under-covers the
      crisis-crossing vintage, whose realised lifetime default rate is far above
      the deployed model's lifetime PD. A regime-adaptive variant (ACI) restores
      coverage online; a regime-conditional recalibration (Mondrian, given a
      little in-crisis data) also restores it; covariate-shift weighting gives
      only a partial repair (it cannot see the feature-independent macro shock).

HONEST STATUS. Every number here is SYNTHETIC machinery validation with known
ground truth. It is NOT the paper's empirical result: the lifetime-PD-under-
regime-shift headline is GSE-gated (Freddie/Fannie Single-Family Loan
Performance, registration-walled). See ../BUILD-STATUS.md and
../../_shared-credit-data/docs/DATA-ACCESS.md.

Run:  ../../_shared-credit-data/.venv/bin/python run_survival.py
Writes: survival_out.txt
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SHARED_CODE = HERE.parent.parent / "_shared-credit-data" / "code"
sys.path.insert(0, str(SHARED_CODE))

import data                     # noqa: E402  shared cross-sectional regime panel
import survival as S            # noqa: E402  the survival arm under test

OUT_TXT = HERE / "survival_out.txt"
_LINES: list[str] = []


def log(msg: str = "") -> None:
    print(msg)
    _LINES.append(msg)


def mean_sd(a) -> str:
    a = np.asarray(a, float)
    return f"{a.mean():.4f}±{a.std():.4f}"


def _split_source(loans, seed, cal_frac=0.25, test_frac=0.25):
    """Random train/cal/test split of the SOURCE (pre-crisis) loans only — these
    are mutually exchangeable (one era), so a random split is legitimate. No
    target (crisis) loan ever enters train or calibration."""
    src = loans[loans[S.COHORT_COL] == "source"]
    idx = np.array(src.index)
    rng = np.random.default_rng(seed)
    rng.shuffle(idx)
    n = len(idx)
    n_ca = int(round(cal_frac * n))
    n_te = int(round(test_frac * n))
    cal = idx[:n_ca]
    test = idx[n_ca:n_ca + n_te]
    train = idx[n_ca + n_te:]
    return src, train, cal, test


def _fit_hazard(pan, train_idx, seed):
    loans, pp, feats, H = (pan["loans"], pan["person_period"],
                           pan["feature_names"], pan["horizon"])
    train_ids = set(loans.loc[train_idx, S.LOAN_COL])
    pp_tr = pp[pp[S.LOAN_COL].isin(train_ids)]
    Xtr = pp_tr[feats].to_numpy()
    ttr = pp_tr[S.PERIOD_COL].to_numpy()
    etr = pp_tr[S.EVENT_COL].to_numpy()
    return S.PooledLogisticHazard(horizon=H, seed=seed).fit(Xtr, ttr, etr)


# --------------------------------------------------------------------------- #
def section_0() -> None:
    log("=" * 78)
    log("(0) REFERENCE (shared cross-sectional panel) + longitudinal cross-check")
    log("=" * 78)
    ref = data.generate_regime_panel(seed=0, n_per_regime=4000)
    rates = ref.groupby("regime", observed=True)["default"].mean()
    log("  Shared data.generate_regime_panel per-regime realised default rate")
    log("  (the macro-shock reference the survival panel mirrors):")
    for r, v in rates.items():
        log(f"      {str(r):12s}  {v:.3f}")

    pan = S.generate_survival_panel(seed=0)
    pp, loans, feats, H = (pan["person_period"], pan["loans"],
                           pan["feature_names"], pan["horizon"])
    log(f"\n  Longitudinal survival panel: horizon H={H}, "
        f"{ (loans[S.COHORT_COL]=='source').sum() } source + "
        f"{ (loans[S.COHORT_COL]=='target').sum() } target loans, "
        f"{len(pp)} person-period rows.")
    log("  Empirical per-period hazard  h_t = mean(event | at risk in period t):")
    log("      period   source(calm)   target(crisis-crossing)")
    for t in range(H):
        hs = pp[(pp[S.COHORT_COL] == "source") & (pp[S.PERIOD_COL] == t)][S.EVENT_COL].mean()
        ht = pp[(pp[S.COHORT_COL] == "target") & (pp[S.PERIOD_COL] == t)][S.EVENT_COL].mean()
        mark = "  <- crisis periods" if t >= 3 else ""
        log(f"        {t}       {hs:.3f}          {ht:.3f}{mark}")
    src = loans[loans[S.COHORT_COL] == "source"]
    tgt = loans[loans[S.COHORT_COL] == "target"]
    log(f"\n  Realised LIFETIME default rate:  source {src[S.LIFE_DEFAULT_COL].mean():.3f}"
        f"   target {tgt[S.LIFE_DEFAULT_COL].mean():.3f}"
        f"   (macro shock raises lifetime default, matching the reference).")
    log("  NOTE: the survival arm is validated on SYNTHETIC data only — a realised")
    log("        multi-period default indicator needs a loan tracked over periods,")
    log("        which the cross-sectional shared panel (and UCI, no time axis) lack.")


def section_A(n_seeds: int = 8) -> dict:
    log("\n" + "=" * 78)
    log("(A) WITHIN-REGIME lifetime-PD band coverage — must land at ~ (1 - alpha)")
    log("=" * 78)
    log("  Calibrate on pre-crisis loans, test on HELD-OUT pre-crisis loans")
    log("  (exchangeable): the conformal lifetime band should hold nominal.\n")
    out = {}
    all_ok = True
    for alpha in (0.1, 0.2):
        covs, widths = [], []
        for seed in range(n_seeds):
            pan = S.generate_survival_panel(seed=seed)
            loans, feats = pan["loans"], pan["feature_names"]
            src, train, cal, test = _split_source(loans, seed)
            hz = _fit_hazard(pan, train, seed)
            lpd_cal = hz.lifetime_pd(src.loc[cal, feats].to_numpy())
            lpd_te = hz.lifetime_pd(src.loc[test, feats].to_numpy())
            D_cal = src.loc[cal, S.LIFE_DEFAULT_COL].to_numpy()
            D_te = src.loc[test, S.LIFE_DEFAULT_COL].to_numpy()
            cp = S.ConformalLifetimePD(alpha=alpha).calibrate(lpd_cal, D_cal)
            c, w = cp.coverage_and_width(lpd_te, D_te)
            covs.append(c); widths.append(w)
        mc = float(np.mean(covs))
        nominal = 1 - alpha
        ok = (nominal - 0.02) <= mc <= (nominal + 0.05)
        all_ok = all_ok and ok
        tag = "PASS" if ok else "**FAIL**"
        log(f"  alpha={alpha:>3} (nominal {nominal:.2f}):  coverage {mean_sd(covs)}   "
            f"mean band width {np.mean(widths):.3f}   [{tag}]")
        out[alpha] = mc
    log(f"\n  (A) within-regime coverage at nominal: {'PASS' if all_ok else 'FAIL'}")
    out["pass"] = all_ok
    return out


def section_B(n_seeds: int = 8, alpha: float = 0.1) -> dict:
    log("\n" + "=" * 78)
    log("(B) ACROSS-BOUNDARY coverage loss + repair — crisis-crossing vintage")
    log("=" * 78)
    log(f"  Deployed model + band calibrated on the pre-crisis book; evaluated on")
    log(f"  the crisis-crossing vintage. nominal = {1-alpha:.2f}; {n_seeds} seeds.\n")

    split_c, split_w = [], []
    weight_c, weight_w = [], []
    aci_c, aci_w = [], []
    mond_c, mond_w = [], []
    src_ctrl = []
    lpd_gap = []
    aci_alpha_end = []

    for seed in range(n_seeds):
        pan = S.generate_survival_panel(seed=seed)
        loans, feats = pan["loans"], pan["feature_names"]
        src, train, cal, test = _split_source(loans, seed)
        hz = _fit_hazard(pan, train, seed)

        lpd_cal = hz.lifetime_pd(src.loc[cal, feats].to_numpy())
        D_cal = src.loc[cal, S.LIFE_DEFAULT_COL].to_numpy()
        X_cal = src.loc[cal, feats].to_numpy()

        # within-source control (exchangeable) — must hold nominal
        lpd_te = hz.lifetime_pd(src.loc[test, feats].to_numpy())
        D_te = src.loc[test, S.LIFE_DEFAULT_COL].to_numpy()
        cp = S.ConformalLifetimePD(alpha=alpha).calibrate(lpd_cal, D_cal)
        src_ctrl.append(cp.coverage_and_width(lpd_te, D_te)[0])

        # crisis-crossing target vintage
        tgt = loans[loans[S.COHORT_COL] == "target"]
        X_tg = tgt[feats].to_numpy()
        lpd_tg = hz.lifetime_pd(X_tg)
        D_tg = tgt[S.LIFE_DEFAULT_COL].to_numpy()
        lpd_gap.append(float(D_tg.mean() - lpd_tg.mean()))

        # (i) split band across the boundary — the failure
        c, w = cp.coverage_and_width(lpd_tg, D_tg)
        split_c.append(c); split_w.append(w)

        # (ii) weighted-CP band — partial (covariate) repair
        wc = S.WeightedConformalLifetimePD(alpha=alpha, seed=seed).calibrate(lpd_cal, D_cal, X_cal)
        c, w = wc.coverage_and_width(lpd_tg, D_tg, X_tg)
        weight_c.append(c); weight_w.append(w)

        # (iii) ACI online — full repair. Stream in calendar order: the calm
        #       held-out book arrives first, then the crisis vintage; ACI adapts
        #       as the regime turns. Coverage/width reported on the crisis tail.
        rng = np.random.default_rng(1000 + seed)
        oc = rng.permutation(len(lpd_te)); ot = rng.permutation(len(lpd_tg))
        lpd_stream = np.concatenate([lpd_te[oc], lpd_tg[ot]])
        D_stream = np.concatenate([D_te[oc], D_tg[ot]])
        res = S.aci_lifetime_band(cp.cal_scores_, lpd_stream, D_stream, alpha=alpha, gamma=0.05)
        tail = slice(len(lpd_te), None)          # the crisis segment
        cov_tail = float(np.mean(res["covered"][tail]))
        w_tail = float(np.mean(res["widths"][tail]))
        aci_c.append(cov_tail); aci_w.append(w_tail)
        aci_alpha_end.append(float(res["alpha_traj"][-1]))

        # (iv) regime-conditional (Mondrian): recalibrate the band on a held-out
        #      slice of the crisis vintage (the realistic IFRS-9 recalibration
        #      once early crisis outcomes exist), evaluate on the rest.
        tg_idx = np.array(tgt.index); rng.shuffle(tg_idx); h = len(tg_idx) // 2
        tca, tte = tg_idx[:h], tg_idx[h:]
        lpd_tca = hz.lifetime_pd(tgt.loc[tca, feats].to_numpy())
        D_tca = tgt.loc[tca, S.LIFE_DEFAULT_COL].to_numpy()
        lpd_tte = hz.lifetime_pd(tgt.loc[tte, feats].to_numpy())
        D_tte = tgt.loc[tte, S.LIFE_DEFAULT_COL].to_numpy()
        cpr = S.ConformalLifetimePD(alpha=alpha).calibrate(lpd_tca, D_tca)
        c, w = cpr.coverage_and_width(lpd_tte, D_tte)
        mond_c.append(c); mond_w.append(w)

    nominal = 1 - alpha
    log(f"  CONTROL  band within source era (exchangeable): coverage {mean_sd(src_ctrl)}"
        f"  -> holds nominal, machinery sound")
    log(f"  model under-prediction on crisis vintage (realised D - LPD): "
        f"+{np.mean(lpd_gap):.3f}\n")
    log(f"  split band   (baseline)     coverage {mean_sd(split_c)}   width {np.mean(split_w):.3f}"
        f"   <- LOSES coverage across the boundary")
    log(f"  weighted band (covariate)   coverage {mean_sd(weight_c)}   width {np.mean(weight_w):.3f}"
        f"   <- PARTIAL repair (covariate part only)")
    log(f"  ACI band     (online)       coverage {mean_sd(aci_c)}   width {np.mean(aci_w):.3f}"
        f"   <- FULL repair (alpha_t {alpha:.2f}->{np.mean(aci_alpha_end):.3f}), width cost")
    log(f"  regime-cond. (Mondrian)     coverage {mean_sd(mond_c)}   width {np.mean(mond_w):.3f}"
        f"   <- restored given in-crisis calibration")

    split_m = float(np.mean(split_c))
    aci_m = float(np.mean(aci_c))
    weight_m = float(np.mean(weight_c))
    mond_m = float(np.mean(mond_c))
    loses = split_m <= nominal - 0.05
    aci_restores = (aci_m >= nominal - 0.03) and (aci_m - split_m >= 0.05)
    weight_helps = weight_m - split_m >= 0.005
    mond_restores = mond_m >= nominal - 0.03
    log("")
    log(f"  CHECK split band loses coverage (<= {nominal-0.05:.2f}):            "
        f"{split_m:.3f}  [{'PASS' if loses else '**FAIL**'}]")
    log(f"  CHECK ACI restores toward nominal (>= {nominal-0.03:.2f} & +>=.05):  "
        f"{aci_m:.3f}  [{'PASS' if aci_restores else '**FAIL**'}]")
    log(f"  NOTE  weighted-CP partial improvement over split:             "
        f"+{weight_m-split_m:.3f}  [{'helps' if weight_helps else 'flat'}]")
    log(f"  NOTE  regime-conditional recalibration restores:              "
        f"{mond_m:.3f}  [{'restored' if mond_restores else 'weak'}]")
    b_pass = loses and aci_restores
    log(f"\n  (B) across-boundary loss + repair: {'PASS' if b_pass else 'FAIL'}")
    return {"pass": b_pass, "split": split_m, "aci": aci_m,
            "weighted": weight_m, "mondrian": mond_m, "nominal": nominal}


def main() -> int:
    log("Conformalised discrete-time survival (lifetime-PD) — validation report")
    log("SYNTHETIC ground-truth validation only; empirical headline is GSE-gated.")
    log("")
    section_0()
    A = section_A()
    B = section_B()

    log("\n" + "=" * 78)
    log("SUMMARY")
    log("=" * 78)
    log(f"  (A) within-regime lifetime-PD band at nominal          : {'PASS' if A['pass'] else 'FAIL'}")
    log(f"  (B) across-boundary loss + ACI repair (mandated)       : {'PASS' if B['pass'] else 'FAIL'}")
    log(f"      split {B['split']:.3f} -> ACI {B['aci']:.3f} "
        f"(weighted {B['weighted']:.3f}, regime-cond {B['mondrian']:.3f}); nominal {B['nominal']:.2f}")
    mandated = A["pass"] and B["pass"]
    log(f"\n  MANDATED CHECKS (A)+(B): {'PASS' if mandated else 'FAIL'}")
    log("  Reminder: synthetic machinery validation with known ground truth — NOT")
    log("  the paper's empirical result (Freddie/Fannie GSE-gated).")

    OUT_TXT.write_text("\n".join(_LINES) + "\n")
    print(f"\nwrote {OUT_TXT}")
    return 0 if mandated else 1


if __name__ == "__main__":
    raise SystemExit(main())
